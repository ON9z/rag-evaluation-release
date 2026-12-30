import json,hashlib,pathlib
m=json.load(open('p2r28_translation_meta.json',encoding='utf-8')); assert len(m['pids'])==13
assert not list(pathlib.Path('.').glob('p2r28_translation_reply*.md'))
prot=['p2r28_prereg.md','p2r28_pairs20.json','p2r28_author_answers.json','p2r28_audit_answers.json','p2r28_audit_run_log.json','p2r28_audit_driver.log','p2r28_deterministic_gate.json','p2r28_gold_units.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'ok':True,'protected_hashes':h},'pass':True},open('p2r28_translation_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('translation preflight ok')
