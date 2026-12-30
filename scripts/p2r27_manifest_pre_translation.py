import hashlib,pathlib,json
files=['p2r27_prereg.md','p2r27_pairs20.json','p2r27_author_answers.json','p2r27_audit_answers.json','p2r27_audit_run_log.json','p2r27_deterministic_gate.json','p2r27_gold_units.json','p2r27_translation_prompt.md','p2r27_translation_meta.json','p2r27_translation_preflight.py','p2r27_translation_preflight.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r27_manifest_pre_translation.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest_translation',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
