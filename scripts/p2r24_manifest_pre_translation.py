import hashlib,pathlib,json
files=['p2r24_prereg.md','p2r24_pairs16.json','p2r24_author_answers.json','p2r24_audit_answers.json','p2r24_audit_run_log.json','p2r24_deterministic_gate.json','p2r24_translation_prompt.md','p2r24_translation_meta.json','p2r24_translation_preflight.py','p2r24_translation_preflight.json','build_p2r24_translation.py']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r24_manifest_pre_translation.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest_translation',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
