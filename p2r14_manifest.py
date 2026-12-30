# -*- coding: utf-8 -*-
import hashlib, pathlib, json
files=['p2r14_prereg.md','p2r14_proposal.md','advisor_prompt_p2r14.md','advisor_reply_p2r14.md',
 'worker_p2r14_design_audit.md','worker_p2r14_stats_audit.md','build_p2r14_gold.py','p2r14_gold_units.json',
 'eval_p2r14_rerank.py','p2r14_rerank_run.log','p2r14_retrieval_raw.json','eval_p2r14_metrics.py',
 'p2r14_rerank_results.json','p2r14_selfcheck.py','p2r14_selfcheck.json','p2r14_report_check.py','p2r14_report_check.json','p2r14_report.md','p2r14_manifest.py',
 'p2r6b_bank.json','p2r7_queries_en.json','p2r7_retrieval_results_corrected.json','p2r7_audit_results.json','rag_p2_arxiv_bge.db',
 'p2r10_bank.json','p2r11_gold_units.json','p2r11_queries_en.json','p2r12_retrieval_raw.json',
 'p2r13_rerank_raw.json','p2r13_rerank_results.json','p2r13_manifest.json','definitions_spec.md','metric_registry.md','definitions_v3.py',
 'models/bge-reranker-base/config.json','models/bge-reranker-base/model.safetensors','models/bge-reranker-base/tokenizer.json','models/bge-reranker-base/tokenizer_config.json']
out={}
for f in files:
    p=pathlib.Path(f)
    if p.exists(): out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'resolved':str(p.resolve())}
    else: out[f]={'missing':True}
json.dump(out,open('p2r14_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
