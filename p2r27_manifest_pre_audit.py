import hashlib,pathlib,json
files=['p2r27_prereg.md','p2r27_pairs20.json','p2r27_author_batches.json','p2r27_author_answers.json','p2r27_author_run_log.json','p2r27_author_driver.log','run_p2r27_author.py','p2r27_deterministic_gate.py','p2r27_deterministic_gate.json','p2r27_audit_prompt_meta.json','p2r27_audit_preflight.py','p2r27_audit_preflight.json','p2r9b_ext_docs.json','p2r10_bank.json','p2r10_pairs40.json','p2r24_pairs16.json','rag_p2_arxiv_ext_bge_b.db']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r27_author_prompts/*.md','p2r27_author_reply_*.md','p2r27_audit_prompts/*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r27_manifest_pre_audit.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest_audit',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
