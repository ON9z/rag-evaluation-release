# -*- coding: utf-8 -*-
import json,pathlib,re,sqlite3
OUT=pathlib.Path('.')
ann={json.loads(l)['id']:json.loads(l) for l in open('queries_multi39_annotated.jsonl',encoding='utf-8') if l.strip()}
mp=json.loads((OUT/'answer_nr_mapping.json').read_text(encoding='utf-8')); anon2q=mp['anon_to_qid']
con=sqlite3.connect('rag_expanded_bge_v2.db'); texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}; con.close()
def parse(fn):
    s=(OUT/fn).read_text(encoding='utf-8'); tail=s.rsplit('已完成',1)[-1] if '已完成' in s else s
    best=None
    for m in re.finditer(r'\[\s*\{.*?\}\s*\]',s,flags=re.S):
        try:
            arr=json.loads(m.group(0))
        except Exception: continue
        if isinstance(arr,list) and arr and any(isinstance(x,dict) and 'answer' in x for x in arr):
            if best is None or len(arr)>len(best): best=arr
    return best or []
files={'oracle':['answer_hy41_m_oracle.md','answer_hy41_q_oracle_retry.md'],
       'retrieved':['answer_hy41_m_retrieved.md','answer_hy41_q_retrieved.md'],
       'parametric':['answer_hy41_nr_parametric_a.md','answer_hy41_nr_parametric_b.md'],
       'strict':['answer_hy41_nr_strict_a.md','answer_hy41_nr_strict_b.md']}
# existing context ids for oracle/retrieved M/Q
old_m=json.load(open('answer_pilot_results.json',encoding='utf-8')); old_q=json.load(open('answer_q_pilot_results.json',encoding='utf-8'))
ctx={}
for data,key in [(old_m,'oracle'),(old_m,'retrieved_bge_top5'),(old_q,'oracle'),(old_q,'retrieved_bge_top5')]:
    for x in data[key]['details']: ctx[(key,x['id'])]=set(x['context_ids'])
# For oracle/retrieved build from annotation/result top5 details; use above key old matches arm
res={}
for arm,fs in files.items():
    by={}
    for fn in fs:
        arr=parse(fn); print(arm,fn,'items',len(arr))
        for x in arr:
            q=x.get('id'); q=anon2q.get(q,q)
            if q not in ann: continue
            cites=x.get('cited_chunk_ids',[])
            if not isinstance(cites,list): cites=[]
            if arm in ('oracle','retrieved'):
                allowed=ctx[(('oracle' if arm=='oracle' else 'retrieved_bge_top5'),q)]
                invalid=[c for c in cites if c not in allowed]
            else: invalid=list(cites)
            by[q]={'id':q,'answer':str(x.get('answer','')),'cited_chunk_ids':cites,'abstain':bool(x.get('abstain',False)),'invalid_cited_ids':invalid}
    res[arm]={'n':len(by),'abstain_count':sum(v['abstain'] for v in by.values()),'abstain_rate':round(sum(v['abstain'] for v in by.values())/max(1,len(by))*100,2),'nonempty_count':sum(bool(v['answer'].strip()) for v in by.values()),'invalid_citations_count':sum(len(v['invalid_cited_ids']) for v in by.values()),'mean_answer_chars':round(sum(len(v['answer']) for v in by.values())/max(1,len(by)),1),'details':{q:by[q] for q in sorted(by)}}
(OUT/'answer_hy41_results.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
for arm in res: print(arm,'n',res[arm]['n'],'abstain',res[arm]['abstain_count'],'invalid',res[arm]['invalid_citations_count'],'len',res[arm]['mean_answer_chars'])
