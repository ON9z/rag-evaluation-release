# -*- coding: utf-8 -*-
import json,hashlib,pathlib
from collections import Counter
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
pairs=[]; jids=[]
for b in jb:
    assert len(b)==6 and len({x['pid'] for x in b})==6 and len({x['jid'] for x in b})==6
    c=Counter(x['arm'] for x in b); assert c['ORACLE2']==3 and c['ORACLE_DOCS']==3
    for x in b: pairs.append((x['pid'],x['arm'])); jids.append(x['jid'])
assert len(set(pairs))==48 and len(set(jids))==48
for bi in range(1,9):
    t=pathlib.Path(f'p2r19_judge_prompts/p2r19_judge_{bi}.md').read_text(encoding='utf-8')
    assert 'ORACLE_DOCS' not in t and 'ORACLE2' not in t
prot=['p2r17c_answers.json','p2r18_answers_docs.json','p2r10_bank.json','p2r11_gold_units.json','p2r18b_judge_batches.json','p2r18b_jid_map.json','p2r18b_results.json','p2r19_prereg.md']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
assert not list(pathlib.Path('.').glob('p2r19_judge_reply_*.md'))
json.dump({'checks':{'batch_design_ok':True,'no_arm_labels':True,'protected_hashes':h},'pass':True},open('p2r19_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('preflight ok')
