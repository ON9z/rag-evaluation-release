# -*- coding: utf-8 -*-
import json,hashlib,pathlib
pids=['HQ32','HQ33','HQ34','HQ35','HQ36','HQ38','HQ39','HQ40']; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
gb=json.load(open('p2r23_gen_batches.json',encoding='utf-8'))['batches']; val={q['pid']:q for q in json.load(open('p2r10_pilot_validation.json',encoding='utf-8'))['valid']}
for arm in ARMS:
    assert sorted(sum(gb[arm],[]))==sorted(pids)
    for bi,b in enumerate(gb[arm],1):
        t=pathlib.Path(f'p2r23c_gen_prompts/p2r23c_gen_{arm}_{bi}.md').read_text(encoding='utf-8')
        arr=json.loads(t.split('待回答条目：',1)[1]); assert [x['pid'] for x in arr]==b
        for x in arr:
            assert x['question']==val[x['pid']]['query'] and val[x['pid']]['answer'] not in t
            if arm=='NO_CONTEXT': assert set(x)=={'pid','question'}
            else: assert set(x)=={'pid','question','ref'} and len(x['ref'])==(5 if arm!='ORACLE2' else 2)
        h=t.split('待回答条目：',1)[0]
        for w in ['材料','passages','passage','检索','系统提示','未提供']: assert w not in h
assert not list(pathlib.Path('.').glob('p2r23c_gen_reply_*.md'))
prot=['p2r16_results.json','p2r16_gold_units.json','p2r10_bank.json','p2r10_pilot_validation.json','p2r23_prereg.md','p2r23_stop_report.md','p2r23c_prereg.md','p2r23b_stop_report.md','p2r23_answers.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'gen_batches_ok':True,'prompts_ok':True,'protected_hashes':h},'pass':True},open('p2r23c_gen_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('gen preflight ok')
