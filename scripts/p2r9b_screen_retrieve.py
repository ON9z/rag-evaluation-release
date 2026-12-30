# -*- coding: utf-8 -*-
"""P2R-9B audit-only retrieval: BGE-small-zh dense50 + BM25 heading+text50 -> RRF -> bge-reranker-base top10. Usage: python script.py <db> <out> [limit]"""
import sys, json, sqlite3, re, math
from collections import Counter
import jieba, numpy as np
from sentence_transformers import SentenceTransformer, CrossEncoder
db = sys.argv[1]; out = sys.argv[2]; limit = int(sys.argv[3]) if len(sys.argv) > 3 else None
import os
pairs = json.load(open(os.environ.get('P2R9B_QA_FILE','p2r9b_old_qa.json'), encoding='utf-8'))
if os.environ.get('P2R9B_QA_OFFSET'):
    off=int(os.environ['P2R9B_QA_OFFSET']); pairs=pairs[off:]
if limit: pairs = pairs[:limit]
con = sqlite3.connect(db); rows = con.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall(); con.close()
chunks = {i-1: {'doc_id': d, 'heading': h or '', 'text': t} for i, d, h, t, _ in rows}
emb = np.stack([np.frombuffer(x[4], dtype=np.float32) for x in rows]).astype(np.float32)
emb /= np.maximum(np.linalg.norm(emb, axis=1, keepdims=True), 1e-9)
bi = SentenceTransformer('models/bge-small-zh-v1.5', device='cuda'); bi.max_seq_length = 512
PREFIX = '为这个句子生成表示以用于检索相关文章：'
qvec = bi.encode([PREFIX + x['q'] for x in pairs], batch_size=32, normalize_embeddings=True, show_progress_bar=False).astype(np.float32)
STOP = set('的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它'.split())
def tokenize(s):
    s = (s or '').lower(); toks = []
    for t in jieba.lcut(s):
        t = t.strip()
        if not t or t in STOP: continue
        if re.fullmatch(r'[0-9a-z_./%]+', t): toks.append(t)
        elif len(t) >= 2: toks.append(t)
    return toks or [s]
docs = [tokenize(c['heading'] + '\n' + c['text']) for c in chunks.values()]
df = Counter(); tfs = []
for toks in docs:
    c = Counter(toks); tfs.append(c)
    for w in c: df[w] += 1
N = len(docs); avgdl = sum(len(t) for t in docs) / max(N, 1)
idf = {w: math.log(1 + (N - n + 0.5) / (n + 0.5)) for w, n in df.items()}
def bm25_top(q, k=50):
    qt = tokenize(q); sc = []
    for i, tf in enumerate(tfs):
        dl = len(docs[i]); s = 0.0
        for w in qt:
            f = tf.get(w, 0)
            if not f: continue
            s += idf.get(w, 0.0) * (f * 2.5) / (f + 1.5 * (1 - 0.75 + 0.75 * dl / max(avgdl, 1e-9)))
        if s > 0: sc.append((i, s))
    sc.sort(key=lambda x: (-x[1], x[0])); return [i for i, _ in sc[:k]]
ce = CrossEncoder('models/bge-reranker-base', device='cuda')
res = []
for i, x in enumerate(pairs):
    sims = emb @ qvec[i]; dense = sorted(range(len(sims)), key=lambda c: (-float(sims[c]), c))[:50]
    bm = bm25_top(x['q'], 50)
    rrf = {}
    for r, c in enumerate(dense, 1): rrf[c] = rrf.get(c, 0) + 1 / (60 + r)
    for r, c in enumerate(bm, 1): rrf[c] = rrf.get(c, 0) + 1 / (60 + r)
    cand = [c for c, _ in sorted(rrf.items(), key=lambda z: (-z[1], z[0]))[:50]]
    scores = ce.predict([(x['q'], chunks[c]['text']) for c in cand], batch_size=32, max_length=512, show_progress_bar=False)
    ranked = [c for c, _ in sorted(zip(cand, [float(s) for s in scores]), key=lambda z: (-z[1], z[0]))[:10]]
    res.append({'idx': i, 'q': x['q'], 'a': x['a'], 'source': x['source'],
                'top10': [{'cid': c, 'doc_id': chunks[c]['doc_id'], 'text': chunks[c]['text'][:400]} for c in ranked]})
json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('screened', len(res))
