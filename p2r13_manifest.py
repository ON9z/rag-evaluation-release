# -*- coding: utf-8 -*-
import hashlib, pathlib, json
files=['p2r13_prereg.md','p2r13_proposal.md','advisor_prompt_p2r13.md','advisor_reply_p2r13.md',
 'worker_p2r13_design_audit.md','worker_p2r13_stats_audit.md','eval_p2r13_rerank.py','p2r13_rerank_run.log',
 'p2r13_rerank_raw.json','eval_p2r13_metrics.py','p2r13_rerank_results.json','p2r13_token_check.py','p2r13_token_check.json',
 'p2r13_selfcheck.py','p2r13_selfcheck.json','p2r13_report.md','p2r13_manifest.py',
 'p2r10_bank.json','p2r11_gold_units.json','p2r11_queries_en.json','p2r11_audit_results.json','p2r11_retrieval_raw.json',
 'p2r11_retrieval_results.json','p2r12_retrieval_raw.json','p2r12_retrieval_results.json','p2r12_manifest.json',
 'p2r5_retrieval_results.json','definitions_spec.md','metric_registry.md','definitions_v3.py',
 'rag_p2_arxiv_ext_bge_b.db','rag_p2_arxiv_bge.db',
 'models/bge-reranker-base/config.json','models/bge-reranker-base/model.safetensors',
 'models/bge-reranker-base/tokenizer.json','models/bge-reranker-base/tokenizer_config.json']
out={}
for f in files:
    p=pathlib.Path(f)
    if p.exists():
        out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'resolved':str(p.resolve())}
    else: out[f]={'missing':True}
json.dump(out,open('p2r13_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
