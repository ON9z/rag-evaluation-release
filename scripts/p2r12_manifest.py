# -*- coding: utf-8 -*-
import hashlib, pathlib, json
files = ['p2r12_prereg.md','p2r12_proposal.md','advisor_prompt_p2r12.md','advisor_reply_p2r12.md',
 'worker_p2r12_design_audit.md','worker_p2r12_stats_audit.md','p2r12_pilot_old_final24_dense_lang.json',
 'p2r12_pilot_old_final24.py','p2r12_retrieval_run.log','eval_p2r12_retrieval.py','p2r12_retrieval_raw.json',
 'eval_p2r12_metrics.py','p2r12_retrieval_results.json','p2r12_selfcheck.py','p2r12_selfcheck.json','p2r12_report.md',
 'p2r12_manifest.py','p2r10_bank.json','p2r11_gold_units.json','p2r11_queries_en.json','p2r11_audit_results.json',
 'p2r11_retrieval_raw.json','p2r11_retrieval_results.json','p2r5_retrieval_results.json','definitions_spec.md',
 'metric_registry.md','definitions_v3.py','rag_p2_arxiv_ext_bge_b.db','rag_p2_arxiv_bge.db','p2r3_final24.json','p2r5_queries_en.json']
out={}
for f in files:
    p=pathlib.Path(f)
    out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r12_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
