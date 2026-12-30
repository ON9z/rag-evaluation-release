import hashlib,pathlib,json
files=['p2r27_prereg.md','p2r27_pairs20.json','p2r27_author_answers.json','p2r27_audit_answers.json','p2r27_deterministic_gate.json','p2r27_translation_prompt.md','p2r27_translation_reply.md','p2r27_queries_en.json','p2r27_gold_units.json','p2r27_retrieval_preflight.py','p2r27_retrieval_preflight.json','eval_p2r27_retrieval.py','p2r9b_ext_docs.json','rag_p2_arxiv_ext_bge_b.db','definitions_v3.py','models/bge-reranker-base/config.json','models/bge-reranker-base/tokenizer.json','models/bge-reranker-base/model.safetensors']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r27_manifest_pre_retrieval.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest_retrieval',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
