# -*- coding: utf-8 -*-
"""P2R-12 old-panel hypothesis-generation pilot (old P2R-5 final24, old DB; no P2R-10 bank)."""
import json, sqlite3, hashlib, sys, unicodedata
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer
SNAP = r'C:/Users/<USER>/.cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
mini = SentenceTransformer(SNAP, device='cuda', local_files_only=True)
mini.max_seq_length = 256; mini.tokenizer.model_max_length = 256
assert mini.max_seq_length == 256 and mini.tokenizer.model_max_length == 256
DB = 'rag_p2_arxiv_bge.db'
con = sqlite3.connect(DB)
rows = con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
chunks = {r[0]-1: {'doc_id': r[1], 'heading': r[2] or '', 'text': r[3]} for r in rows}
texts = [c['heading'] + '\n' + c['text'] for c in chunks.values()]
tok_lens = [len(mini.tokenizer.encode(t, add_special_tokens=True, truncation=False)) for t in texts]
assert max(tok_lens) <= 256
emb = mini.encode(texts, batch_size=64, normalize_embeddings=True).astype(np.float32)
bank = json.load(open('p2r3_final24.json', encoding='utf-8'))
qen = {r['pid']: r['query_en'] for r in json.load(open('p2r5_queries_en.json', encoding='utf-8'))}
assert len(bank) == 24 and set(qen) == {q['pid'] for q in bank}
def dense(q):
    qv = mini.encode([q], normalize_embeddings=True)[0].astype(np.float32)
    sims = emb @ qv
    return sorted(range(len(sims)), key=lambda c: (-float(sims[c]), c))
res = {}
for arm in ['zh', 'en']:
    all5 = all10 = cand = any5 = 0; det = []
    for q in bank:
        ids = dense(q['query'] if arm == 'zh' else qen[q['pid']])[:50]
        acc = [set(int(x) for x in q[lab]) for lab in ('acc1', 'acc2')]
        u5 = [bool(set(ids[:5]) & a) for a in acc]; u10 = [bool(set(ids[:10]) & a) for a in acc]; uc = [bool(set(ids) & a) for a in acc]
        all5 += int(all(u5)); all10 += int(all(u10)); cand += int(all(uc)); any5 += int(any(u5))
        det.append({'pid': q['pid'], 'all5': int(all(u5)), 'all10': int(all(u10)), 'cand50': int(all(uc)),
                    'ranks': [next((i + 1 for i, c in enumerate(ids) if c in a), None) for a in acc]})
    res[arm] = {'all5': all5, 'all10': all10, 'cand_all50': cand, 'any5': any5, 'details': det}
out = {'meta': {'purpose': 'old-panel hypothesis generation only; NOT P2R-10 bank; not for confirmation',
                'db': DB, 'db_sha256': hashlib.sha256(open(DB, 'rb').read()).hexdigest(),
                'bank': 'p2r3_final24.json', 'bank_sha256': hashlib.sha256(open('p2r3_final24.json', 'rb').read()).hexdigest(),
                'queries_en': 'p2r5_queries_en.json', 'queries_en_sha256': hashlib.sha256(open('p2r5_queries_en.json', 'rb').read()).hexdigest(),
                'minilm_snapshot': 'e8f8c211226b894fcb81acc59f3b34ba3efd5f42', 'max_seq_length': 256,
                'token_min_med_max': [min(tok_lens), sorted(tok_lens)[len(tok_lens)//2], max(tok_lens)],
                'python': sys.version.split()[0], 'unicodedata': unicodedata.unidata_version}, 'zh': res['zh'], 'en': res['en']}
json.dump(out, open('p2r12_pilot_old_final24_dense_lang.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print({k: {kk: vv for kk, vv in res[k].items() if kk != 'details'} for k in res})
print('meta', out['meta'])
