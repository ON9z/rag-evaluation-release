# -*- coding: utf-8 -*-
import hashlib, pathlib, json
files=['p2r15_prereg.md','p2r15_proposal.md','advisor_prompt_p2r15.md','advisor_reply_p2r15.md',
 'worker_p2r15_design_audit.md','worker_p2r15_stats_audit.md','eval_p2r15_fusion.py','p2r15_fusion_results.json',
 'p2r15_report_check.py','p2r15_report_check.json','p2r15_report.md','p2r15_selfcheck.py','p2r15_selfcheck.json','p2r15_manifest.py',
 'p2r13_rerank_raw.json','p2r14_retrieval_raw.json','p2r11_gold_units.json','p2r14_gold_units.json','p2r10_bank.json','p2r6b_bank.json',
 'p2r13_manifest.json','p2r14_manifest.json','definitions_spec.md','metric_registry.md','definitions_v3.py']
out={}
for f in files:
    p=pathlib.Path(f)
    if p.exists(): out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
    else: out[f]={'missing':True}
json.dump(out,open('p2r15_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
