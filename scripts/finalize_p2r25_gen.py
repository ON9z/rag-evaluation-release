# -*- coding: utf-8 -*-
import json,re,pathlib
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']; gb=json.load(open('p2r25_gen_batches.json',encoding='utf-8'))['batches']
ans={}
for arm in ARMS:
    ans[arm]={}
    for bi,b in enumerate(gb[arm],1):
        t=pathlib.Path(f'p2r25_gen_reply_{arm}_{bi}.md').read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); v=json.loads(bs[0])
        assert [x['pid'] for x in v]==b
        for x in v: ans[arm][x['pid']]=x['answer']
    assert len(ans[arm])==10
val=json.load(open('p2r24_author_answers.json',encoding='utf-8'))['answers']
allans={'arms':ARMS,'answers':{arm:{p:{'query':val[p]['query'],'answer':ans[arm][p]} for p in sorted(ans[arm])} for arm in ARMS}}
json.dump(allans,open('p2r25_answers.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
banned=['材料','passages','passage','检索','系统提示','未提供','arm','ORACLE','gold','rubric','score','judge','acceptable','正确答案']
flags={}
for arm in ARMS:
    for p,d in allans['answers'][arm].items():
        hit=[w for w in banned if w in d['answer']]
        if hit: flags.setdefault(arm,{})[p]=hit
json.dump({'banned':banned,'flags':flags,'n_hits':sum(len(v) for v in flags.values())},open('p2r25_exposure_flags.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('ok flags',flags)
