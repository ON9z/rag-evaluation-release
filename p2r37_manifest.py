import hashlib,pathlib,json
files=['p2r37_prereg.md','advisor_prompt_p2r37.md','advisor_reply_p2r37.md','worker_p2r37_design_audit.md','worker_p2r37_stats_audit.md','p2r37_preflight.py','p2r37_preflight.json','p2r37_manifest_pre.py','p2r37_manifest_pre.json','run_p2r37_p2r31.py','p2r37_results.json','p2r37_report_check.py','p2r37_report_check.json','p2r37_selfcheck.py','p2r37_selfcheck.json','p2r37_report.md','p2r37_manifest.py','p2r31_gold_units.json','p2r31_queries_en.json','p2r31_results.json','rag_p2r31_corpus_bge.db']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
json.dump(out,open('p2r37_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
