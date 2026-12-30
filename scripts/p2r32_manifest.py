import hashlib,pathlib,json
files=['p2r32_prereg.md','advisor_prompt_p2r32.md','advisor_reply_p2r32.md','worker_p2r32_design_audit.md','worker_p2r32_stats_audit.md','eval_p2r32.py','p2r32_results.json','p2r32_report_check.py','p2r32_report_check.json','p2r32_selfcheck.py','p2r32_selfcheck.json','p2r32_report.md','p2r32_manifest.py','p2r21_results.json','p2r23c_results.json','p2r25_results.json','p2r29_results.json','p2r30_results.json','p2r31_results.json','p2r17_contexts.json','p2r16_results.json','p2r24_results.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r32_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
