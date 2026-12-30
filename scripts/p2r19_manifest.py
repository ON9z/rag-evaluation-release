import hashlib,pathlib,json
files=['p2r19_prereg.md','advisor_prompt_p2r19.md','advisor_reply_p2r19.md','build_p2r19_pkg.py','p2r19_preflight.py','p2r19_preflight.json',
 'p2r19_manifest_pre.py','p2r19_manifest_pre.json','p2r18b_judge_batches.json','p2r18b_jid_map.json','eval_p2r19.py',
 'p2r19_results.json','p2r19_report_check.py','p2r19_report_check.json','p2r19_selfcheck.py','p2r19_selfcheck.json','p2r19_report.md','p2r19_manifest.py',
 'p2r18b_results.json','p2r18b_judge_batches.json','p2r18b_jid_map.json','p2r18_answers_docs.json','p2r17c_answers.json','p2r10_bank.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r19_judge_prompts/*.md','p2r19_judge_reply_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r19_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
