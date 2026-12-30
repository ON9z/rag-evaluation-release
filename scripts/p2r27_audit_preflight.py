import json,hashlib,pathlib
meta=json.load(open('p2r27_audit_prompt_meta.json',encoding='utf-8'))['prompts']
assert len(meta)==3 and sum(len(v['pids']) for v in meta.values())==12
assert not list(pathlib.Path('.').glob('p2r27_audit_reply_*.md'))
prot=['p2r27_prereg.md','p2r27_pairs20.json','p2r27_deterministic_gate.json','p2r27_author_answers.json','p2r27_author_run_log.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'prompts_ok':True,'protected_hashes':h},'pass':True},open('p2r27_audit_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('audit preflight ok')
