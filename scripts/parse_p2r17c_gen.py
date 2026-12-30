# -*- coding: utf-8 -*-
import json,re,pathlib
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
gb=json.load(open('p2r17c_gen_batches.json',encoding='utf-8'))
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
def extract(txt):
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',txt,flags=re.S)
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and isinstance(v[0],dict) and 'pid' in v[0] and 'answer' in v[0]: return v
        except Exception: pass
    raise SystemExit('parse fail')
out={}; flags={}
expose_re=re.compile(r'无材料|未提供材料|没有材料|检索材料|给定材料|根据材料|提供的材料|passages|资料不足|无法判断')
for arm,batches in gb['batches'].items():
    recs={}
    for bi,b in enumerate(batches,1):
        t=pathlib.Path(f'p2r17c_gen_reply_{arm}_{bi}.md').read_text(encoding='utf-8')
        if '## 顾问答复' in t: t=t.split('## 顾问答复',1)[1]
        arr=extract(t); assert [x['pid'] for x in arr]==b,(arm,bi,[x['pid'] for x in arr],b)
        for x in arr:
            assert x['pid'] not in recs; recs[x['pid']]=x
    assert list(recs.keys())==pids or sorted(recs)==sorted(pids)
    out[arm]={}; flags[arm]={}
    for p in pids:
        ans=str(recs[p].get('answer','')).strip(); assert ans,(arm,p)
        hits=sorted(set(expose_re.findall(ans)))
        flags[arm][p]=hits
        out[arm][p]={'query':bank[p]['query'],'answer':ans}
    print(arm,'n',len(out[arm]),'expose_flags',sum(1 for v in flags[arm].values() if v),'all_flag',all(flags[arm][p] for p in pids))
json.dump(out,open('p2r17c_answers.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump(flags,open('p2r17c_exposure_flags.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('sample NO:',out['NO_CONTEXT'][pids[0]]['answer'][:100].replace('\n',' '))
