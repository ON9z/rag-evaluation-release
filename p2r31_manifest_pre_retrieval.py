import hashlib,pathlib,json
files=['p2r31_prereg.md','p2r31_fetch_meta.json','p2r31_corpus_docs.json','p2r31_corpus_db_meta.json','p2r31_pairs20.json','p2r31_author_answers.json','p2r31_audit_answers.json','p2r31_deterministic_gate.json','p2r31_translation_prompt.md','p2r31_translation_reply.md','p2r31_queries_en.json','p2r31_gold_units.json','p2r31_retrieval_preflight.py','p2r31_retrieval_preflight.json','rag_p2r31_corpus_bge.db','rag_p2_arxiv_ext_bge_b.db','p2r28_retrieval_raw.json','models/bge-reranker-base/config.json','models/bge-reranker-base/model.safetensors','models/bge-reranker-base/tokenizer.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r31_manifest_pre_retrieval.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest_retrieval',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
