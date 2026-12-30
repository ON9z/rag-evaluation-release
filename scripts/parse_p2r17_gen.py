# -*- coding: utf-8 -*-
import json,re,pathlib
bank=json.load(open('p2r10_bank.json',encoding='utf-8'))
pids=[q['pid'] for q in bank]
def extract(txt):
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',txt,flags=re.S)
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and isinstance(v[0],dict) and 'pid' in v[0] and 'answer' in v[0]: return v
        except Exception: pass
    raise SystemExit('parse fail')
out={}; issues=[]
for arm in ['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']:
    recs={}
    for b in [1,2]:
        t=pathlib.Path(f'p2r17_gen_reply_{arm}_{b}.md').read_text(encoding='utf-8')
        if '## 顾问答复' in t: t=t.split('## 顾问答复',1)[1]
        arr=extract(t)
        for x in arr:
            p=x.get('pid'); assert p not in recs,(arm,p)
            recs[p]=x
        expected=pids[:12] if b==1 else pids[12:]
        assert [x['pid'] for x in arr]==expected,(arm,b,[x['pid'] for x in arr])
    assert list(recs.keys())==pids
    out[arm]={}
    for q in bank:
        p=q['pid']; ans=str(recs[p].get('answer','')).strip()
        assert ans, (arm,p)
        out[arm][p]={'query':q['query'],'answer':ans}
        if len(ans)<5: issues.append((arm,p,'short'))
json.dump(out,open('p2r17_answers.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('parsed 5 arms x24; issues',issues)
for arm in out:
    print(arm, 'sample len', len(out[arm][pids[0]]['answer']), out[arm][pids[0]]['answer'][:80].replace('\n',' '))
