import hashlib,pathlib,json
files=['p2r24_prereg.md','advisor_prompt_p2r24.md','advisor_reply_p2r24.md','worker_p2r24_design_audit.md','worker_p2r24_stats_audit.md','p2r24_pairs16.json','p2r24_candidate_pairs.json','p2r24_author_batches.json','p2r24_author_prompt_meta.json','build_p2r24_author.py','p2r24_author_preflight.py','p2r24_author_preflight.json','p2r9b_ext_docs.json','p2r10_pairs40.json','p2r10_bank.json','rag_p2_arxiv_ext_bge_b.db']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} if p.exists() else {'missing':True}
for p in sorted(pathlib.Path('p2r24_author_prompts').glob('*.md')): out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r24_manifest_pre_author.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest_author',len(out),'missing',[k for k,v in out.items() if 'missing' in v])
