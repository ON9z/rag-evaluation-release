import hashlib,pathlib,json
files=['p2r35_prereg.md','advisor_prompt_p2r35.md','advisor_reply_p2r35.md','worker_p2r35_design_audit.md','worker_p2r35_stats_audit.md','p2r35_fetch_meta.json','p2r35_parse_docs.py','p2r35_corpus_docs.json','build_p2r35_db.py','p2r35_corpus_db_meta.json','p2r35_pairs20.json','build_p2r35_author.py','p2r35_author_batches.json','p2r35_author_prompt_meta.json','p2r35_author_preflight.py','p2r35_author_preflight.json','run_p2r35_author.py','p2r35_author_driver.log','p2r35_author_run_log.json','p2r35_author_answers.json','p2r35_deterministic_gate.py','p2r35_deterministic_gate.json','p2r35_stop_report.md','p2r35_manifest.py','rag_p2r35_corpus_bge.db']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r35_raw/*.xml','p2r35_author_prompts/*.md','p2r35_author_reply_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r35_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
