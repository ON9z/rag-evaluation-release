import json,hashlib,pathlib
g=json.load(open('p2r36_gold_units.json',encoding='utf-8')); q=json.load(open('p2r36_queries_en.json',encoding='utf-8'))
assert len(g['pids'])==8 and len(g['units'])==16 and len(q)==8 and set(x['id'] for x in q)==set(g['pids'])
assert all(u['acceptable'] for u in g['units']) and not pathlib.Path('p2r36_results.json').exists()
prot=['p2r36_prereg.md','p2r36_gold_units.json','p2r36_queries_en.json','p2r36_selected9.json','p2r36_author_answers.json','p2r36_audit_answers.json','rag_p2r36_corpus_bge.db','models/bge-reranker-base/model.safetensors']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'ok':True,'protected_hashes':h},'pass':True},open('p2r36_retrieval_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('preflight ok')
