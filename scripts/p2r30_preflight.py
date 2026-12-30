import json,hashlib,pathlib
files=['p2r30_prereg.md','p2r13_rerank_raw.json','p2r11_gold_units.json','p2r16_retrieval_raw.json','p2r16_gold_units.json','rag_p2_arxiv_ext_bge_b.db','models/bge-reranker-base/config.json','models/bge-reranker-base/model.safetensors','models/bge-reranker-base/tokenizer.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in files}
assert h['models/bge-reranker-base/config.json'].startswith('289adf7a') and h['models/bge-reranker-base/model.safetensors'].startswith('ced967c4') and h['models/bge-reranker-base/tokenizer.json'].startswith('9eb652ac')
assert not pathlib.Path('p2r30_results.json').exists()
json.dump({'checks':{'ok':True,'protected_hashes':h},'pass':True},open('p2r30_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('preflight ok')
