# -*- coding: utf-8 -*-
import json,hashlib,pathlib
from collections import Counter
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))['batches']
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
ans=json.load(open('p2r17c_answers.json',encoding='utf-8'))
ctx=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
pairs=[]; jids=[]; pid_arms={}
for b in jb:
    assert len(b)==12 and len({x['pid'] for x in b})==12 and len({x['jid'] for x in b})==12
    c=Counter(x['arm'] for x in b); assert all(2<=c[a]<=3 for a in ['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']),c
    for x in b:
        pairs.append((x['pid'],x['arm'])); jids.append(x['jid']); pid_arms.setdefault(x['pid'],set()).add(x['arm'])
assert len(jb)==10 and len(set(pairs))==120 and len(set(jids))==120 and set(jids)=={f'J{i:03d}' for i in range(1,121)}
assert all(v=={'NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2'} for v in pid_arms.values())
arm_chars={}
for cond in ['ctx_old','ctx_new']:
    for bi,b in enumerate(jb,1):
        t=pathlib.Path(f'p2r21_judge_prompts/p2r21_judge_{cond}_{bi}.md').read_text(encoding='utf-8')
        arr=json.loads(t.split('待判条目：',1)[1])
        assert [x['jid'] for x in arr]==[x['jid'] for x in b]
        for x,bb in zip(arr,b):
            assert list(x.keys())==['jid','question','gold_answer','context','candidate_answer']
            p=bb['pid']; arm=bb['arm']
            exp=ctx[p][arm]['passages'] if arm!='NO_CONTEXT' else []
            assert x['context']==exp and x['gold_answer']==bank[p]['answer'] and x['question']==bank[p]['query'] and x['candidate_answer']==ans[arm][p]['answer']
            assert x['candidate_answer'] not in '\n'.join(x['context'])
            arm_chars.setdefault(arm,[]).append(sum(len(s) for s in exp)+max(0,len(exp)-1))
        head=t.split('待判条目：',1)[0]
        for bad in ['ORACLE2','BASE5','RERANK5','FUSE5','NO_CONTEXT','P2R-1','hy4.1','deepseek']:
            assert bad.lower() not in head.lower()
for bi in range(1,11): assert pathlib.Path(f'p2r17c_judge_prompts/p2r17c_judge_prompt_{bi}.md').exists()
assert not list(pathlib.Path('.').glob('p2r21_judge_reply_*.md'))
prot=['p2r17c_answers.json','p2r17c_judge_batches.json','p2r17c_judge_results.json','p2r17c_results.json','p2r17_contexts.json','p2r17c_jid_map.json','p2r10_bank.json','p2r11_gold_units.json','p2r21_prereg.md']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
for bi in range(1,11): h[f'p2r17c_judge_prompts/p2r17c_judge_prompt_{bi}.md']=hashlib.sha256(open(f'p2r17c_judge_prompts/p2r17c_judge_prompt_{bi}.md','rb').read()).hexdigest()
json.dump({'checks':{'batch_design_ok':True,'contexts_match_generation':True,'prompts_context_match':True,'no_arm_labels':True,'protected_hashes':h,'context_chars_by_arm':{a:[min(v),max(v),len(v)] for a,v in arm_chars.items()}},'pass':True},open('p2r21_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('preflight ok; arms chars',{a:[min(v),max(v)] for a,v in arm_chars.items()})
