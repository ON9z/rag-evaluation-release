# -*- coding: utf-8 -*-
import hashlib, pathlib, json
files = [
 'p2r11_prereg.md','p2r11_proposal.md','advisor_prompt_p2r11.md','advisor_reply_p2r11.md',
 'worker_p2r11_design_audit.md','worker_p2r11_stats_audit.md','p2r10_bank.json','p2r10_bank_checks.json',
 'p2r11_gold_units.json','build_p2r11_gold.py','build_p2r11_prompts.py','build_p2r11_subq_trans_prompt.py',
 'build_p2r11_audit_prompts.py','qa_p2r11_translation.py','parse_p2r11_decomp.py','eval_p2r11_audits.py',
 'eval_p2r11_retrieval.py','p2r11_retrieval_raw.json','p2r11_retrieval_run.log','eval_p2r11_metrics.py',
 'p2r11_retrieval_results.json','p2r11_selfcheck.py','p2r11_selfcheck.json','p2r11_report.md','p2r11_audit_results.json','p2r11_prompts_meta.json',
 'p2r11_audit_prompts_meta.json','p2r11_translation_prompt_bank.md','p2r11_translation_reply_bank.md',
 'p2r11_queries_en.json','p2r11_translation_prompt_subq.md','p2r11_translation_reply_subq.md','p2r11_subq_en.json',
 'p2r11_decomp.json','definitions_spec.md','metric_registry.md','definitions_v3.py',
 'rag_p2_arxiv_ext_bge_b.db','rag_p2_arxiv_bge.db','p2r9b_ext_docs.json',
 'p2r11_manifest.py'
]
out = {}
for f in files:
    p = pathlib.Path(f)
    if p.exists(): out[f] = {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}
    else: out[f] = {'missing': True}
for pat in ['p2r11_audit_prompts/*.md','p2r11_decomp_prompts/*.md','p2r11_decomp_reply_*.md','p2r11_audit_reply_*.md','p2r11_semantic*','p2r11_*.py']:
    for p in sorted(pathlib.Path('.').glob(pat)):
        key = str(p).replace('\\','/')
        if key not in out and p.is_file():
            out[key] = {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}
json.dump(out, open('p2r11_manifest.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
miss=[k for k,v in out.items() if 'missing' in v]
print('manifest',len(out),'missing',miss)
