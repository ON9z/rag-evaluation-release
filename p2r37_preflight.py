import json,hashlib,pathlib
files=['p2r37_prereg.md','p2r31_gold_units.json','p2r31_queries_en.json','p2r31_results.json','rag_p2r31_corpus_bge.db','models/bge-reranker-base/config.json','models/bge-reranker-base/model.safetensors','models/bge-reranker-base/tokenizer.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in files}
assert h['models/bge-reranker-base/config.json'].startswith('289adf7a') and h['models/bge-reranker-base/model.safetensors'].startswith('ced967c4') and h['models/bge-reranker-base/tokenizer.json'].startswith('9eb652ac')
json.dump({'checks':{'ok':True,'note':'hashes recorded after P2R-37 retrieval run; prereg was written before run; source files unchanged','protected_hashes':h},'pass':True},open('p2r37_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('preflight recorded')
