# -*- coding: utf-8 -*-
import json,hashlib,pathlib
from collections import Counter
bank_list=json.load(open('p2r10_bank.json',encoding='utf-8')); pids=[q['pid'] for q in bank_list]
ans_docs=json.load(open('p2r18_answers_docs.json',encoding='utf-8')); ans2=json.load(open('p2r17c_answers.json',encoding='utf-8'))['ORACLE2']
assert sorted(ans_docs)==sorted(pids) and sorted(ans2)==sorted(pids)
for a in [ans_docs,ans2]:
    for p in pids: assert str(a[p]['answer']).strip()
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']; pairs=[]; jids=[]
for b in jb:
    assert len(b)==6 and len({x['pid'] for x in b})==6 and len({x['jid'] for x in b})==6
    c=Counter(x['arm'] for x in b); assert c['ORACLE2']==3 and c['ORACLE_DOCS']==3
    for x in b: pairs.append((x['pid'],x['arm'])); jids.append(x['jid'])
assert len(set(pairs))==48 and len(set(jids))==48
for p in pids: assert sum(1 for q,a in pairs if q==p)==2 and {a for q,a in pairs if q==p}=={'ORACLE2','ORACLE_DOCS'}
for bi in range(1,9):
    txt=pathlib.Path(f'p2r18b_judge_prompts/p2r18b_judge_{bi}.md').read_text(encoding='utf-8')
    # ensure no arm labels in prompt
    assert 'ORACLE_DOCS' not in txt and 'ORACLE2' not in txt
assert not list(pathlib.Path('.').glob('p2r18b_judge_reply_*.md'))
prot=['p2r18_answers_docs.json','p2r17c_answers.json','p2r17c_judge_results.json','p2r10_bank.json','p2r11_gold_units.json','p2r18b_prereg.md','p2r18b_judge_batches.json','p2r18b_jid_map.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'answers_ok':True,'batch_design_ok':True,'no_arm_labels':True,'no_existing_replies':True,'protected_hashes':h},'pass':True},open('p2r18b_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('preflight ok')
