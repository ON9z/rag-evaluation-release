# -*- coding: utf-8 -*-
import json,hashlib,pathlib
from collections import Counter
jb=json.load(open('p2r23c_judge_batches.json',encoding='utf-8'))['batches']; jmap={x['jid']:x for x in json.load(open('p2r23c_jid_map.json',encoding='utf-8'))['mapping']}
ans=json.load(open('p2r23c_answers.json',encoding='utf-8'))['answers']; val={q['pid']:q for q in json.load(open('p2r10_pilot_validation.json',encoding='utf-8'))['valid']}
gb=json.load(open('p2r23_gen_batches.json',encoding='utf-8'))['batches']; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
ctx={}
for arm in ARMS:
    for bi,b in enumerate(gb[arm],1):
        arr=json.loads(pathlib.Path(f'p2r23c_gen_prompts/p2r23c_gen_{arm}_{bi}.md').read_text(encoding='utf-8').split('待回答条目：',1)[1])
        for it in arr: ctx[(arm,it['pid'])]=it.get('ref',[])
pairs=[]
for b in jb:
    assert len(b)==4 and len({x['pid'] for x in b})==4 and len({x['arm'] for x in b})==4
    for x in b: pairs.append((x['pid'],x['arm']))
assert len(jb)==10 and len(set(pairs))==40 and len(set(jmap))==40
for p in ['HQ32','HQ33','HQ34','HQ35','HQ36','HQ38','HQ39','HQ40']: assert {x['arm'] for x in jmap.values() if x['pid']==p}==set(ARMS)
for bi,b in enumerate(jb,1):
    t=pathlib.Path(f'p2r23c_judge_prompts/p2r23c_judge_{bi}.md').read_text(encoding='utf-8')
    arr=json.loads(t.split('待判条目：',1)[1]); assert [x['jid'] for x in arr]==[x['jid'] for x in b]
    for x,bb in zip(arr,b):
        assert list(x.keys())==['jid','question','gold_answer','context','candidate_answer']
        assert x['context']==ctx[(bb['arm'],bb['pid'])] and x['candidate_answer']==ans[bb['arm']][bb['pid']]['answer'] and x['gold_answer']==val[bb['pid']]['answer'] and x['question']==val[bb['pid']]['query']
    ht=t.split('待判条目：',1)[0]
    for bad in ['ORACLE2','BASE5','RERANK5','FUSE5','NO_CONTEXT','P2R-1','hy4.1','deepseek']: assert bad.lower() not in ht.lower()
assert not list(pathlib.Path('.').glob('p2r23c_judge_reply_*.md'))
prot=['p2r23c_answers.json','p2r23c_exposure_flags.json','p2r23_gen_batches.json','p2r23c_judge_batches.json','p2r23c_jid_map.json','p2r23c_answers.json','p2r10_pilot_validation.json','p2r10_bank.json','p2r16_results.json','p2r16_gold_units.json','p2r23c_prereg.md','p2r23c_gen_preflight.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'batch_design_ok':True,'prompts_ok':True,'protected_hashes':h},'pass':True},open('p2r23c_judge_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('judge preflight ok')
