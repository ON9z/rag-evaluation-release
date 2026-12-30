# -*- coding: utf-8 -*-
import hashlib,pathlib,json
files=['p2r16_prereg.md','p2r16_proposal.md','advisor_prompt_p2r16.md','advisor_reply_p2r16.md',
 'worker_p2r16_design_audit.md','worker_p2r16_stats_audit.md','build_p2r16_gold.py','p2r16_gold_units.json',
 'build_p2r16_trans_prompt.py','p2r16_translation_prompt.md','p2r16_translation_reply.md','p2r16_queries_en.json',
 'build_p2r16_audit_prompt.py','p2r16_audit_prompt.md','p2r16_audit_reply.md','p2r16_audit_results.json',
 'eval_p2r16_heldout.py','p2r16_run.log','p2r16_retrieval_raw.json','eval_p2r16_metrics.py','p2r16_results.json',
 'p2r16_report_check.py','p2r16_report_check.json','p2r16_selfcheck.py','p2r16_selfcheck.json','p2r16_report.md','p2r16_manifest.py',
 'p2r10_pilot_validation.json','p2r10_semantic_audit_results.json','p2r10_bank.json','p2r9b_ext_docs.json','rag_p2_arxiv_ext_bge_b.db',
 'definitions_spec.md','metric_registry.md','definitions_v3.py',
 'models/bge-reranker-base/config.json','models/bge-reranker-base/model.safetensors','models/bge-reranker-base/tokenizer.json','models/bge-reranker-base/tokenizer_config.json']
out={}
for f in files:
    p=pathlib.Path(f)
    out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r16_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
