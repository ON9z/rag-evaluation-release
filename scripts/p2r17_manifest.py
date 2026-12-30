# -*- coding: utf-8 -*-
import hashlib,pathlib,json
files=['p2r17_prereg.md','p2r17_proposal.md','advisor_prompt_p2r17.md','advisor_reply_p2r17.md',
 'worker_p2r17_design_audit.md','worker_p2r17_stats_audit.md','build_p2r17_prompts.py','p2r17_contexts.json',
 'build_p2r17_judge_prompts.py','p2r17_jid_map.json','parse_p2r17_gen.py','p2r17_answers.json','p2r17_stop_report.md','p2r17_manifest.py',
 'p2r10_bank.json','p2r11_gold_units.json','p2r13_rerank_raw.json','rag_p2_arxiv_ext_bge_b.db','definitions_spec.md','metric_registry.md','definitions_v3.py']
out={}
for f in files:
    p=pathlib.Path(f)
    out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r17_gen_prompts/*.md','p2r17_gen_reply_*.md','p2r17_judge_prompts/*.md','p2r17_judge_reply_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)):
        out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r17_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
