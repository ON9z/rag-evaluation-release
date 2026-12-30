import hashlib,pathlib,json
files=['p2r18b_prereg.md','advisor_prompt_p2r18b.md','advisor_reply_p2r18b.md','build_p2r18b_pkg.py','p2r18b_preflight.py',
 'p2r18b_preflight.json','p2r18b_manifest_pre.py','p2r18b_manifest_pre.json','p2r18b_judge_batches.json','p2r18b_jid_map.json',
 'run_p2r18b_judge.py','p2r18b_judge_driver.log','p2r18b_judge_run_log.json','eval_p2r18b.py','p2r18b_results.json',
 'p2r18b_report_check.py','p2r18b_report_check.json','p2r18b_selfcheck.py','p2r18b_selfcheck.json','p2r18b_report.md','p2r18b_manifest.py',
 'p2r18_answers_docs.json','p2r18_exposure_flags.json','p2r17c_answers.json','p2r17c_judge_results.json','p2r17c_results.json',
 'p2r10_bank.json','p2r11_gold_units.json','rag_p2_arxiv_ext_bge_b.db','definitions_v3.py']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r18b_judge_prompts/*.md','p2r18b_judge_reply_*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r18b_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
