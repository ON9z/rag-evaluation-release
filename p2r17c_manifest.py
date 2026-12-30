# -*- coding: utf-8 -*-
import hashlib,pathlib,json
files=['p2r17c_prereg.md','p2r17b_prereg.md','p2r17b_proposal.md','p2r17b_stop_report.md','p2r17_stop_report.md',
 'advisor_prompt_p2r17b.md','advisor_reply_p2r17b.md','worker_p2r17b_design_audit.md','worker_p2r17b_stats_audit.md',
 'p2r17c_preflight.py','p2r17c_preflight.json','p2r17c_manifest_pre.py','p2r17c_manifest_pre.json','p2r17c_manifest_pre_amendment.json',
 'build_p2r17c_pkg.py','p2r17c_gen_batches.json','p2r17c_judge_batches.json','p2r17c_jid_map.json','p2r17_contexts.json',
 'parse_p2r17c_gen.py','p2r17c_answers.json','p2r17c_exposure_flags.json','build_p2r17c_judge.py','parse_p2r17c_judge.py',
 'p2r17c_judge_results.json','eval_p2r17c_metrics.py','p2r17c_results.json','p2r17c_report_check.py','p2r17c_report_check.json',
 'p2r17c_selfcheck.py','p2r17c_selfcheck.json','p2r17c_report.md','p2r17c_manifest.py',
 'p2r10_bank.json','p2r11_gold_units.json','p2r13_rerank_raw.json','rag_p2_arxiv_ext_bge_b.db','definitions_spec.md','metric_registry.md','definitions_v3.py']
out={}
for f in files:
    p=pathlib.Path(f)
    out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r17c_gen_prompts/*.md','p2r17c_gen_reply_*.md','p2r17c_judge_prompts/*.md','p2r17c_judge_reply_*.md','p2r17b_pre_protocol_invalid/*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)):
        out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r17c_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
