import hashlib,pathlib,json
files=['p2r26_prereg.md','advisor_prompt_p2r26.md','advisor_reply_p2r26.md','worker_p2r26_design_audit.md','worker_p2r26_stats_audit.md','p2r26_preflight.py','p2r26_preflight.json','eval_p2r26.py','p2r26_results.json','p2r26_report_check.py','p2r26_report_check.json','p2r26_selfcheck.py','p2r26_selfcheck.json','p2r26_report.md','p2r26_manifest.py','p2r22_results.json','p2r23c_results.json','p2r25_results.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r26_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
