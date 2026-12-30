import json,hashlib,pathlib
m=json.load(open('p2r24_translation_meta.json',encoding='utf-8')); assert len(m['pids'])==10
assert not list(pathlib.Path('.').glob('p2r24_translation_reply*.md'))
prot=['p2r24_prereg.md','p2r24_pairs16.json','p2r24_author_answers.json','p2r24_audit_answers.json','p2r24_audit_run_log.json','p2r24_audit_driver.log','p2r24_deterministic_gate.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'translation_prompt_ok':True,'protected_hashes':h},'pass':True},open('p2r24_translation_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('translation preflight ok')
