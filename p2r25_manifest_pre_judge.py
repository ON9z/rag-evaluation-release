import hashlib,pathlib,json
files=['p2r25_prereg.md','advisor_prompt_p2r25.md','advisor_reply_p2r25.md','worker_p2r25_design_audit.md','worker_p2r25_stats_audit.md','build_p2r25_gen.py','p2r25_gen_preflight.py','p2r25_gen_preflight.json','p2r25_gen_batches.json','p2r25_gen_prompt_meta.json','p2r25_contexts_meta.json','run_p2r25_gen.py','p2r25_gen_driver.log','finalize_p2r25_gen.py','p2r25_answers.json','p2r25_exposure_flags.json','build_p2r25_judge.py','p2r25_judge_batches.json','p2r25_jid_map.json','p2r25_judge_prompt_meta.json','p2r25_judge_preflight.py','p2r25_judge_preflight.json','p2r24_gold_units.json','p2r24_author_answers.json','p2r24_retrieval_raw.json','p2r25_manifest_pre_gen.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for pat in ['p2r25_gen_prompts/*.md','p2r25_gen_reply_*.md','p2r25_judge_prompts/*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r25_manifest_pre_judge.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('manifest_judge',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
