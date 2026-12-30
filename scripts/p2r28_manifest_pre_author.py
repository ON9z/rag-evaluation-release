import hashlib,pathlib,json
files=['p2r28_prereg.md','advisor_prompt_p2r28.md','advisor_reply_p2r28.md','worker_p2r28_design_audit.md','worker_p2r28_stats_audit.md','p2r28_fetch_meta.json','p2r28_corpus_docs.json','p2r28_corpus_db_meta.json','p2r28_parse_docs.py','build_p2r28_db.py','p2r28_pairs20.json','p2r28_author_batches.json','p2r28_author_prompt_meta.json','build_p2r28_author.py','p2r28_author_preflight.py','p2r28_author_preflight.json','rag_p2r28_corpus_bge.db','rag_p2_arxiv_ext_bge_b.db','p2r9b_ext_docs.json','p2r9_ext_docs.json','arxiv_public_docs.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r28_raw/*.xml','p2r28_author_prompts/*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r28_manifest_pre_author.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest_author',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
