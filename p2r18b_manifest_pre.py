import hashlib,pathlib,json
files=['p2r18b_prereg.md','build_p2r18b_pkg.py','p2r18b_preflight.py','p2r18b_preflight.json','p2r18b_judge_batches.json','p2r18b_jid_map.json',
 'p2r18_answers_docs.json','p2r17c_answers.json','p2r17c_judge_results.json','p2r10_bank.json','p2r11_gold_units.json','rag_p2_arxiv_ext_bge_b.db','definitions_v3.py']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
for p in sorted(pathlib.Path('.').glob('p2r18b_judge_prompts/*.md')):
    out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r18b_manifest_pre.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest_pre',len(out))
