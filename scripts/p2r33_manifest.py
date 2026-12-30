import hashlib,pathlib,json
files=['p2r33_prereg.md','advisor_prompt_p2r33.md','advisor_reply_p2r33.md','worker_p2r33_design_audit.md','worker_p2r33_stats_audit.md','p2r33_preflight.py','p2r33_preflight.json','p2r33_manifest_pre.py','p2r33_manifest_pre.json','run_p2r33_qwen.py','p2r33_qwen_driver.log','p2r33_qwen_scores.json','eval_p2r33.py','p2r33_results.json','p2r33_report_check.py','p2r33_report_check.json','p2r33_selfcheck.py','p2r33_selfcheck.json','p2r33_report.md','p2r33_manifest.py','p2r21_results.json','p2r23c_results.json','p2r25_results.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r33_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
