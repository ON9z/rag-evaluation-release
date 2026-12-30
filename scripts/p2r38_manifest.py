import hashlib,pathlib,json
files=['p2r38_claims_audit.py','p2r38_claims_audit.json','p2r38_closure_report.md','p2r38_report_check.py','p2r38_report_check.json','p2r38_selfcheck.py','p2r38_selfcheck.json','advisor_prompt_p2r38.md','advisor_reply_p2r38.md','worker_p2r38_audit.md','p2r38_manifest.py']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r38_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
