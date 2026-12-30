# -*- coding: utf-8 -*-
import json,hashlib,pathlib
from collections import Counter
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))['batches']
# batches same
assert len(jb)==10 and all(len(b)==12 for b in jb)
jids=[x['jid'] for b in jb for x in b]; assert len(set(jids))==120
# prompts unchanged vs p2r21_manifest_pre
mp=json.load(open('p2r21_manifest_pre.json',encoding='utf-8'))
for cond,pat in [('ctx_new','p2r21_judge_prompts/p2r21_judge_ctx_new_{bi}.md'),('ctx_old','p2r21_judge_prompts/p2r21_judge_ctx_old_{bi}.md')]:
    for bi in range(1,11):
        f=pat.format(bi=bi); h=hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()
        assert h==mp[f]['sha256'],f
# frozen run1 replies exist & parse
import re
def pcheck(path,exp):
    t=pathlib.Path(path).read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    assert arr and [x['jid'] for x in arr]==exp,path
for cond in ['D2','D1','H1']:
    for bi,b in enumerate(jb,1): pcheck(f'p2r21_judge_reply_{cond}_{bi}.md',[x['jid'] for x in b])
assert not list(pathlib.Path('.').glob('p2r22_judge_reply_*.md'))
prot=['p2r17c_answers.json','p2r17c_judge_batches.json','p2r17_contexts.json','p2r10_bank.json','p2r11_gold_units.json','p2r21_results.json','p2r21_judge_reply_D1_1.md','p2r21_judge_reply_D2_1.md','p2r21_judge_reply_H1_1.md','p2r22_prereg.md']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'prompts_identical_to_p2r21':True,'batches_ok':True,'frozen_run1_ok':True,'protected_hashes':h},'pass':True},open('p2r22_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('preflight ok')
