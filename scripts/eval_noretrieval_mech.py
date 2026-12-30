# -*- coding: utf-8 -*-
import json,pathlib,re,collections
OUT=pathlib.Path('.')
mp=json.loads((OUT/'answer_nr_mapping.json').read_text(encoding='utf-8')); anon2q=mp['anon_to_qid']
def parse_file(fn):
    s=(OUT/fn).read_text(encoding='utf-8'); tail=s.rsplit('## 顾问答复',1)[-1]
    blocks=re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I)
    arr=None
    for b in blocks:
        try:
            v=json.loads(b)
            if isinstance(v,list): arr=v; break
        except Exception: pass
    if arr is None:
        m=re.search(r'\[\s*\{.*\}\s*\]',tail,flags=re.S)
        if m:
            try: arr=json.loads(m.group(0))
            except Exception as e: print('JSONERR',fn,e)
    return arr or []
for arm in ['parametric','strict']:
    rows=[]
    for part in ['a','b']:
        arr=parse_file(f'answer_reply_nr_{arm}_{part}.md'); print(arm,part,'items',len(arr))
        for x in arr: rows.append(x)
    by={}
    for x in rows:
        a=x.get('id'); q=anon2q.get(a); 
        if not q: print('BADID',arm,a); continue
        cites=x.get('cited_chunk_ids',[])
        if not isinstance(cites,list): cites=[]
        by[q]={'id':q,'anon_id':a,'answer':str(x.get('answer','')),'cited_chunk_ids':cites,'abstain':bool(x.get('abstain',False)),'invalid_cited_ids':cites if arm in ('parametric','strict') else []}
    out={'n':len(by),'abstain_count':sum(1 for v in by.values() if v['abstain']),'abstain_rate':round(sum(1 for v in by.values() if v['abstain'])/max(1,len(by))*100,2),
         'nonempty_answer_count':sum(1 for v in by.values() if v['answer'].strip()),'invalid_citations_count':sum(len(v['invalid_cited_ids']) for v in by.values()),
         'mean_answer_chars':round(sum(len(v['answer']) for v in by.values())/max(1,len(by)),1),'details':{q:by[q] for q in sorted(by)}}
    (OUT/f'answer_nr_{arm}_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
    print(arm,'n',out['n'],'abstain',out['abstain_count'],out['abstain_rate'],'invalid',out['invalid_citations_count'],'len',out['mean_answer_chars'])
