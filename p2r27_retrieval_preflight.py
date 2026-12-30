import json,hashlib,pathlib
g=json.load(open('p2r27_gold_units.json',encoding='utf-8')); q=json.load(open('p2r27_queries_en.json',encoding='utf-8'))
assert len(g['pids'])==12 and len(g['units'])==24 and len(q)==12 and set(x['id'] for x in q)==set(g['pids'])
assert all(u['acceptable'] for u in g['units']) and not pathlib.Path('p2r27_retrieval_raw.json').exists()
prot=['p2r27_gold_units.json','p2r27_queries_en.json','p2r27_pairs20.json','p2r27_author_answers.json','p2r27_audit_answers.json','rag_p2_arxiv_ext_bge_b.db','models/bge-reranker-base/model.safetensors']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in prot}
json.dump({'checks':{'ok':True,'protected_hashes':h},'pass':True},open('p2r27_retrieval_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('retrieval preflight ok')
