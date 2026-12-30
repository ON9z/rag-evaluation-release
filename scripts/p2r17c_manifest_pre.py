# -*- coding: utf-8 -*-
import hashlib,pathlib,json
files=['p2r17c_prereg.md','p2r17c_preflight.py','p2r17c_preflight.json','build_p2r17c_pkg.py','p2r17_contexts.json',
 'p2r17c_gen_batches.json','p2r17c_judge_batches.json','p2r10_bank.json','p2r11_gold_units.json','p2r13_rerank_raw.json',
 'rag_p2_arxiv_ext_bge_b.db','definitions_spec.md','metric_registry.md','definitions_v3.py',
 'models/bge-reranker-base/config.json','models/bge-reranker-base/model.safetensors','models/bge-reranker-base/tokenizer.json']
out={}
for f in files:
    p=pathlib.Path(f); out[f]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
for pat in ['p2r17c_gen_prompts/*.md']:
    for p in sorted(pathlib.Path('.').glob(pat)):
        out[str(p).replace('\\','/')]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
json.dump(out,open('p2r17c_manifest_pre.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('manifest_pre',len(out))
