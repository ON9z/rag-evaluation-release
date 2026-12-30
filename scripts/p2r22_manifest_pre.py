import hashlib,pathlib,json
files=['p2r22_prereg.md','advisor_prompt_p2r22.md','advisor_reply_p2r22.md','worker_p2r22_design_audit.md','worker_p2r22_stats_audit.md','p2r22_preflight.py','p2r22_preflight.json','p2r17c_answers.json','p2r17c_judge_batches.json','p2r17_contexts.json','p2r10_bank.json','p2r11_gold_units.json','p2r21_results.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r21_judge_prompts/*.md','p2r21_judge_reply_D1_*.md','p2r21_judge_reply_D2_*.md','p2r21_judge_reply_H1_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r22_manifest_pre.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest_pre',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
