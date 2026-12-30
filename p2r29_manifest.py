import hashlib,pathlib,json
files=['p2r29_prereg.md','advisor_prompt_p2r29.md','advisor_reply_p2r29.md','worker_p2r29_design_audit.md','worker_p2r29_stats_audit.md','p2r29_preflight.py','p2r29_preflight.json','p2r29_manifest_pre.py','p2r29_manifest_pre.json','run_p2r29_rerank_ablation.py','p2r29_results.json','p2r29_report_check.py','p2r29_report_check.json','p2r29_selfcheck.py','p2r29_selfcheck.json','p2r29_report.md','p2r29_manifest.py','p2r24_retrieval_raw.json','p2r24_gold_units.json','p2r27_retrieval_raw.json','p2r27_gold_units.json','p2r28_retrieval_raw.json','p2r28_gold_units.json','rag_p2_arxiv_ext_bge_b.db','rag_p2r28_corpus_bge.db']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r29_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
