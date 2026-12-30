# -*- coding: utf-8 -*-
import hashlib,pathlib,json
files=['p2r10_prereg.md','advisor_prompt_p2r10.md','advisor_reply_p2r10.md','worker_p2r10_audit.md','p2r10_candidate_pool.json','p2r10_relation_results.json','p2r10_relation_prompts_meta.json','p2r10_pairs40.json','p2r10_pairs40_meta.json','p2r10_author_prompts_meta.json','p2r10_author_reply_1.md','p2r10_author_reply_2.md','p2r10_author_reply_3.md','p2r10_author_reply_4.md','p2r10_author_reply_5.md','p2r10_pilot_validation.json','p2r10_semantic_prompts_meta.json','p2r10_semantic_audit_results.json','p2r10_bank.json','p2r10_bank_checks.json','p2r10_report.md','validate_p2r10_pilot.py','build_p2r10_author_prompts.py','build_p2r10_semantic_audit.py','eval_p2r10_semantic_gate.py','check_p2r10_bank.py','wb_send_prompt.py']
out={}
for f in files:
 p=pathlib.Path(f)
 if not p.exists(): p=pathlib.Path('p2r10_author_prompts')/f
 if p.exists(): out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
for pat in ['p2r10_author_prompts/*.md','p2r10_semantic_prompts/*.md','p2r10_semantic_reply_*.md','p2r10_relation_prompt_*.md','p2r10_relation_reply_*.md']:
 for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r10_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out))
