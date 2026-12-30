# -*- coding: utf-8 -*-
"""P2R-4 exploratory retrieval pilot on P2R-3 final24 (frozen baseline, one run)."""
import json, math, os, pathlib, re, sqlite3, time
from collections import Counter
import jieba
import numpy as np
from sentence_transformers import SentenceTransformer, CrossEncoder
from definitions_v3 import N

OUT = pathlib.Path('.')
DB = OUT / 'rag_p2_arxiv_bge.db'
PREFIX = '为这个句子生成表示以用于检索相关文章：'
B = 50
RRF_K = 60
DEV = 'cuda'

queries = json.load(open('p2r3_final24.json', encoding='utf-8'))
con = sqlite3.connect(DB)
rows = con.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall()
con.close()
chunks = {}; embs = []
for cid, doc, heading, text, blob in rows:
    chunks[cid - 1] = {'doc_id': doc, 'heading': heading, 'text': text}
    embs.append(np.frombuffer(blob, dtype=np.float32))
emb_mat = np.stack(embs).astype(np.float32)
emb_mat /= np.maximum(np.linalg.norm(emb_mat, axis=1, keepdims=True), 1e-9)
print('chunks', len(chunks), 'queries', len(queries), 'emb', emb_mat.shape)

# Build required units from canonical N and verify stored acc ids
recs = []
mismatch = []
for q in queries:
    units = []
    for label, quote, doc, acc_key in [('A', q['quote1'], q['A_doc'], 'acc1'), ('B', q['quote2'], q['B_doc'], 'acc2')]:
        nq = N(quote)
        acc = sorted(cid for cid, c in chunks.items() if c['doc_id'] == doc and nq in N(c['text']))
        stored = sorted(int(x) for x in q[acc_key])
        if acc != stored:
            mismatch.append({'pid': q['pid'], 'unit': label, 'recomputed': acc, 'stored': stored})
        if not acc:
            raise SystemExit(f'empty acceptable unit {q["pid"]} {label}')
        units.append({'label': label, 'doc_id': doc, 'quote': quote, 'acceptable': acc})
    recs.append({'pid': q['pid'], 'query': q['query'], 'units': units})
print('gold unit mismatch', mismatch)
if mismatch:
    json.dump(mismatch, open('p2r3_retrieval_gold_mismatch.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    raise SystemExit('gold mismatch -> stop')

STOP = set('的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它'.split())
def tokenize(s):
    s = (s or '').lower(); toks = []
    for t in jieba.lcut(s):
        t = t.strip()
        if not t or t in STOP: continue
        if re.fullmatch(r'[0-9a-z_./%]+', t): toks.append(t)
        elif len(t) >= 2: toks.append(t)
    return toks or [s]

class BM25:
    def __init__(self, texts, k1=1.5, b=0.75):
        self.docs = [tokenize(t) for t in texts]; self.k1, self.b = k1, b; self.N = len(self.docs)
        self.df = Counter(); self.tfs = []
        for toks in self.docs:
            c = Counter(toks); self.tfs.append(c)
            for w in c: self.df[w] += 1
        self.avgdl = sum(len(t) for t in self.docs) / max(self.N, 1)
        self.idf = {w: math.log(1 + (self.N - n + 0.5) / (n + 0.5)) for w, n in self.df.items()}
    def top(self, query, k=B):
        qt = tokenize(query); scores = []
        for i, tf in enumerate(self.tfs):
            dl = len(self.docs[i]); s = 0.0
            for w in qt:
                f = tf.get(w, 0)
                if not f: continue
                denom = f + self.k1 * (1 - self.b + self.b * dl / max(self.avgdl, 1e-9))
                s += self.idf.get(w, 0.0) * (f * (self.k1 + 1)) / denom
            if s > 0: scores.append((i, s))
        scores.sort(key=lambda x: -x[1]); return scores[:k]

# Dense
t0 = time.time()
bi = SentenceTransformer(str(OUT / 'models' / 'bge-small-zh-v1.5'), device=DEV)
bi.max_seq_length = 512
qvecs = bi.encode([PREFIX + r['query'] for r in recs], batch_size=32, normalize_embeddings=True, show_progress_bar=False)
qvecs = np.asarray(qvecs, dtype=np.float32)
print('loaded bi', round(time.time() - t0, 1))
dense_results = []
for i, r in enumerate(recs):
    sims = emb_mat @ qvecs[i]
    top = np.argsort(-sims)[:B]
    dense_results.append([int(x) for x in top])

# BM25
t0 = time.time(); bm25 = BM25([c['text'] for c in chunks.values()]); print('bm25', round(time.time() - t0, 1))
bm_results = []
for r in recs:
    bm_results.append([int(i) for i, _ in bm25.top(r['query'], B)])

# RRF
hybrid_results = []
for d, b in zip(dense_results, bm_results):
    score = {}
    for rank, idx in enumerate(d, 1): score[idx] = score.get(idx, 0.0) + 1.0 / (RRF_K + rank)
    for rank, idx in enumerate(b, 1): score[idx] = score.get(idx, 0.0) + 1.0 / (RRF_K + rank)
    ranked = sorted(score.items(), key=lambda x: (-x[1], x[0]))[:B]
    hybrid_results.append([int(i) for i, _ in ranked])

# Rerank
t0 = time.time()
ce = CrossEncoder(str(OUT / 'models' / 'bge-reranker-base'), device=DEV)
print('loaded reranker', round(time.time() - t0, 1))
rerank_results = []
for r, cands in zip(recs, hybrid_results):
    pairs = [(r['query'], chunks[c]['text']) for c in cands]
    scores = ce.predict(pairs, batch_size=32, show_progress_bar=False)
    ranked = sorted(zip(cands, [float(x) for x in scores]), key=lambda x: (-x[1], x[0]))
    rerank_results.append([int(c) for c, _ in ranked])

def cov(rec, ids):
    t = set(ids)
    u = [bool(t & set(x['acceptable'])) for x in rec['units']]
    docs_ret = {chunks[c]['doc_id'] for c in t}
    gold_docs = {x['doc_id'] for x in rec['units']}
    distinct = all(u) and ({chunks[c]['doc_id'] for c in (t & set(rec['units'][0]['acceptable']))} and
                          len({chunks[c]['doc_id'] for c in (t & set(rec['units'][0]['acceptable']))} |
                              {chunks[c]['doc_id'] for c in (t & set(rec['units'][1]['acceptable']))}) == 2)
    return {'all': int(all(u)), 'cov': sum(u), 'recall': sum(u) / len(u),
            'any': int(any(u)), 'doc_rep': int(gold_docs <= docs_ret), 'distinct_src': int(distinct)}

def first_rank(rec, ids, unit):
    for i, cid in enumerate(ids, 1):
        if cid in set(unit['acceptable']): return i
    return None

def eval_method(name, results):
    per = []
    for rec, ids in zip(recs, results):
        c5 = cov(rec, ids[:5]); c10 = cov(rec, ids[:10]); c50 = cov(rec, ids[:B])
        ranks = [first_rank(rec, ids, u) for u in rec['units']]
        per.append({'pid': rec['pid'], 'top5': c5, 'top10': c10, 'top50': c50,
                    'unit_first_ranks': ranks, 'top5_ids': ids[:5], 'top50_ids': ids[:B]})
    def agg(key, sub='top5'):
        return round(sum(x[sub][key] for x in per) / len(per) * 100, 2)
    covered_micro = sum(x['top5']['cov'] for x in per); total_units = sum(len(r['units']) for r in recs)
    m = {
        'name': name, 'n': len(per), 'B': B, 'metric_definition_version': 'definitions_v3',
        'primary_all_required_units@5;B=50': agg('all'),
        'all_required_units@10;B=50': agg('all', 'top10'),
        'unit_recall_micro@5': round(covered_micro / total_units * 100, 2),
        'unit_recall_macro@5': round(sum(x['top5']['recall'] for x in per) / len(per) * 100, 2),
        'any_unit@5': agg('any'),
        'doc_represented@5': agg('doc_rep'),
        'distinct_acceptable_source_all@5': agg('distinct_src'),
        'candidate_all_units@50': agg('all', 'top50'),
        'candidate_unit_recall_micro@50': round(sum(x['top50']['cov'] for x in per) / total_units * 100, 2),
        'candidate_any_unit@50': agg('any', 'top50'),
        'candidate_doc_represented@50': agg('doc_rep', 'top50'),
        'n_units': total_units,
        'units_missing_by_50': sum(1 for x in per for r in x['unit_first_ranks'] if r is None),
    }
    return m, per

methods = [('dense', dense_results), ('bm25', bm_results), ('hybrid_rrf', hybrid_results), ('hybrid_rerank', rerank_results)]
out = {}
for name, res in methods:
    m, per = eval_method(name, res)
    out[name] = {'metrics': m, 'details': per}
    print(json.dumps(m, ensure_ascii=False))
json.dump({'meta': {'queries': 'p2r3_final24.json', 'db': str(DB), 'prefix': PREFIX, 'B': B,
                    'reranker': 'models/bge-reranker-base', 'device': DEV, 'gold_mismatch': mismatch},
           'methods': out}, open('p2r3_retrieval_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# Markdown report table + per-query
lines = ['# P2R-4 检索 pilot 结果（final24；探索性，非 confirmatory）', '',
         '| method | all_required_units@5 | all@10 | unit_recall_micro@5 | unit_recall_macro@5 | any_unit@5 | doc_represented@5 | candidate_all@50 | candidate_recall_micro@50 |',
         '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
# extract keys safely
for name in ['dense', 'bm25', 'hybrid_rrf', 'hybrid_rerank']:
    m = out[name]['metrics']
    lines.append(f"| {name} | {m['primary_all_required_units@5;B=50']}% | {m['all_required_units@10;B=50']}% | {m['unit_recall_micro@5']}% | {m['unit_recall_macro@5']}% | {m['any_unit@5']}% | {m['doc_represented@5']}% | {m['candidate_all_units@50']}% | {m['candidate_unit_recall_micro@50']}% |")
lines += ['', '## 逐条（hybrid_rerank）', '', '| pid | top5 all | top5 unit ranks | top50 all |', '|---|---:|---|---:|']
for x in out['hybrid_rerank']['details']:
    lines.append(f"| {x['pid']} | {x['top5']['all']} | {x['unit_first_ranks']} | {x['top50']['all']} |")
open('p2r3_retrieval_report.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('wrote results/report')
