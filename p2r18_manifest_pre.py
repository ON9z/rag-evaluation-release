import hashlib,pathlib,json
files=['p2r18_prereg.md','p2r18_proposal.md','advisor_prompt_p2r18.md','advisor_reply_p2r18.md','build_p2r18_pkg.py','p2r18_preflight.py','p2r18_preflight.json','p2r18_contexts.json','p2r18_gen_batches.json','p2r18_judge_batches.json','p2r18_jid_map.json','p2r17c_answers.json','p2r17c_judge_results.json','p2r10_bank.json','p2r11_gold_units.json','rag_p2_arxiv_ext_bge_b.db','definitions_v3.py']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
for pat in ['p2r18_gen_prompts/*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r18_manifest_pre.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest_pre',len(out))
