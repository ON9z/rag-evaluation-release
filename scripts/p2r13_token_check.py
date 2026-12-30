# -*- coding: utf-8 -*-
"""Post-run tokenizer verification (Python 3.11): unique chunks >512 and pair stats. No model scoring."""
import os
os.environ['HF_HUB_OFFLINE'] = '1'; os.environ['TRANSFORMERS_OFFLINE'] = '1'
import json, pathlib, sqlite3, hashlib
from transformers import AutoTokenizer
MODEL = pathlib.Path('models/bge-reranker-base').resolve()
tok = AutoTokenizer.from_pretrained(str(MODEL), local_files_only=True)
raw12 = json.load(open('p2r12_retrieval_raw.json', encoding='utf-8'))
qen = {r['id']: r['text_en'] for r in json.load(open('p2r11_queries_en.json', encoding='utf-8'))}
con = sqlite3.connect('rag_p2_arxiv_ext_bge_b.db')
chunks = {cid-1: txt for cid, txt in con.execute('select id, text from chunks')}; con.close()
lens = []; unique = {}
for p, x in raw12['per_query'].items():
    for c in x['EN_RRF_B100'][:100]:
        if c not in unique:
            unique[c] = len(tok(qen[p], chunks[c], truncation=False, add_special_tokens=True)['input_ids'])
        lens.append(unique[c])
# per-pair lens may differ by query; recompute properly for lens
lens = []
for p, x in raw12['per_query'].items():
    for c in x['EN_RRF_B100'][:100]:
        lens.append(len(tok(qen[p], chunks[c], truncation=False, add_special_tokens=True)['input_ids']))
s = sorted(lens)
out = {'n_pairs': len(lens), 'min': min(lens), 'med': s[len(s)//2], 'p95': s[int(.95*(len(s)-1))], 'max': max(lens),
       'n_gt512': sum(1 for v in lens if v > 512), 'unique_chunks': len(unique),
       'unique_chunks_gt512': sum(1 for v in unique.values() if v > 512),
       'unique_chunks_max': max(unique.values()), 'tokenizer_model_max_length': int(tok.model_max_length),
       'tokenizer_json_sha256': hashlib.sha256(open(MODEL/'tokenizer.json','rb').read()).hexdigest()}
json.dump(out, open('p2r13_token_check.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps(out, ensure_ascii=False, indent=2))
