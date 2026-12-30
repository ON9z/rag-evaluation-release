import hashlib,pathlib,json
files=['p2r23b_prereg.md','p2r23_stop_report.md','p2r23_prereg.md','advisor_prompt_p2r23.md','advisor_reply_p2r23.md','worker_p2r23_design_audit.md','worker_p2r23_stats_audit.md','build_p2r23b_gen.py','p2r23b_gen_preflight.py','p2r23b_gen_preflight.json','p2r23_gen_batches.json','p2r23b_gen_prompt_meta.json','p2r16_results.json','p2r16_gold_units.json','p2r10_bank.json','p2r10_pilot_validation.json','rag_p2_arxiv_ext_bge_b.db']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for p in sorted(pathlib.Path('p2r23b_gen_prompts').glob('*.md')): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r23b_manifest_pre_gen.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest_gen',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
