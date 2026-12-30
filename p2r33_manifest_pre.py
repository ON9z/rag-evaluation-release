import hashlib,pathlib,json
files=['p2r33_prereg.md','advisor_prompt_p2r33.md','advisor_reply_p2r33.md','worker_p2r33_design_audit.md','worker_p2r33_stats_audit.md','p2r33_preflight.py','p2r33_preflight.json','p2r21_results.json','p2r23c_results.json','p2r25_results.json','p2r17c_jid_map.json','p2r23c_jid_map.json','p2r25_jid_map.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r21_judge_prompts/p2r21_judge_ctx_new_*.md','p2r23c_judge_prompts/p2r23c_judge_*.md','p2r25_judge_prompts/p2r25_judge_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r33_manifest_pre.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest_pre',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
