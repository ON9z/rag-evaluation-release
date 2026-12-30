# -*- coding: utf-8 -*-
"""P2R-5 exploratory cross-lingual retrieval diagnostic on final24 (fixed panel, one run)."""
import json, math, os, pathlib, re, sqlite3, time
from collections import Counter
import jieba
import numpy as np
from sentence_transformers import SentenceTransformer, CrossEncoder
from definitions_v3 import N

OUT = pathlib.Path('.')
DB = OUT / 'rag_p2_arxiv_bge.db'
B = 50; RRF_K = 60; DEV = 'cuda'
queries = json.load(open('p2r3_final24.json', encoding='utf-8'))
trans = {x['pid']: x['query_en'] for x in json.load(open('p2r5_queries_en.json', encoding='utf-8'))}
assert set(trans) == {q['pid'] for q in queries}

con = sqlite3.connect(DB)
rows = con.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall()
con.close()
chunks = {}
for cid, doc, heading, text, blob in rows:
    chunks[cid - 1] = {'doc_id': doc, 'heading': heading or '', 'text': text}
print('chunks', len(chunks), 'queries', len(queries))

# gold mapping verify
recs = []
for q in queries:
    units = []
    for label, quote, doc, acc_key in [('A', q['quote1'], q['A_doc'], 'acc1'), ('B', q['quote2'], q['B_doc'], 'acc2')]:
        nq = N(quote)
        acc = sorted(cid for cid, c in chunks.items() if c['doc_id'] == doc and nq in N(c['text']))
        stored = sorted(int(x) for x in q[acc_key])
        if acc != stored or not acc:
            raise SystemExit(f'gold mismatch {q["pid"]} {label} {acc} {stored}')
        units.append({'label': label, 'doc_id': doc, 'acceptable': acc})
    recs.append({'pid': q['pid'], 'query_zh': q['query'], 'query_en': trans[q['pid']], 'units': units})
print('gold verification ok')

# A: multilingual MiniLM dense (re-embed heading+text, max_seq 256)
t0 = time.time()
mini = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2', device=DEV)
mini.max_seq_length = 256; mini.tokenizer.model_max_length = 256
texts = [c['heading'] + '\n' + c['text'] for c in chunks.values()]
tok_lens = [len(mini.tokenizer(x, truncation=False, add_special_tokens=False)['input_ids']) for x in texts]
emb_xl = mini.encode(texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False)
emb_xl = np.asarray(emb_xl, dtype=np.float32)
q_zh = mini.encode([r['query_zh'] for r in recs], batch_size=32, normalize_embeddings=True, show_progress_bar=False)
q_zh = np.asarray(q_zh, dtype=np.float32)
print('mini emb', emb_xl.shape, 'tok max', max(tok_lens), 'gt256', sum(x > 256 for x in tok_lens), 'sec', round(time.time() - t0, 1))
xl_dense = []
for i in range(len(recs)):
    sims = emb_xl @ q_zh[i]
    order = sorted(range(len(sims)), key=lambda c: (-float(sims[c]), c))[:B]
    xl_dense.append(order)

# C: BM25 heading+text on translated English query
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
        qt = tokenize(query); out = []
        for i, tf in enumerate(self.tfs):
            dl = len(self.docs[i]); s = 0.0
            for w in qt:
                f = tf.get(w, 0)
                if not f: continue
                s += self.idf.get(w, 0.0) * (f * (self.k1 + 1)) / (f + self.k1 * (1 - self.b + self.b * dl / max(self.avgdl, 1e-9)))
            if s > 0: out.append((i, s))
        out.sort(key=lambda x: (-x[1], x[0])); return out[:k]
t0 = time.time(); bm25 = BM25([c['heading'] + '\n' + c['text'] for c in chunks.values()]); print('bm25', round(time.time() - t0, 1))
bm25_res = []; bm25_nonempty = []
for r in recs:
    res = bm25.top(r['query_en'], B)
    bm25_res.append([int(i) for i, _ in res]); bm25_nonempty.append(bool(res))
print('bm25 nonempty', sum(bm25_nonempty), '/', len(recs))

# D: RRF A + C
rrf = []
for a, c in zip(xl_dense, bm25_res):
    sc = {}
    for rank, idx in enumerate(a, 1): sc[idx] = sc.get(idx, 0.0) + 1.0 / (RRF_K + rank)
    for rank, idx in enumerate(c, 1): sc[idx] = sc.get(idx, 0.0) + 1.0 / (RRF_K + rank)
    rrf.append([int(i) for i, _ in sorted(sc.items(), key=lambda x: (-x[1], x[0]))[:B]])

# E: rerank D top50 with bge-reranker-base, translated query + chunk text
t0 = time.time(); ce = CrossEncoder(str(OUT / 'models' / 'bge-reranker-base'), device=DEV); print('reranker', round(time.time() - t0, 1))
rerank = []
for r, cands in zip(recs, rrf):
    pairs = [(r['query_en'], chunks[c]['text']) for c in cands]
    scores = ce.predict(pairs, batch_size=32, max_length=512, show_progress_bar=False)
    order = sorted(zip(cands, [float(x) for x in scores]), key=lambda x: (-x[1], x[0]))
    rerank.append([int(c) for c, _ in order])

def cov(rec, ids):
    t = set(ids); u = [bool(t & set(x['acceptable'])) for x in rec['units']]
    docs_ret = {chunks[c]['doc_id'] for c in t}; gd = {x['doc_id'] for x in rec['units']}
    return {'all': int(all(u)), 'cov': sum(u), 'recall': sum(u)/len(u), 'any': int(any(u)), 'doc_rep': int(gd <= docs_ret)}

def first_rank(rec, ids, unit):
    s = set(unit['acceptable'])
    for i, cid in enumerate(ids, 1):
        if cid in s: return i
    return None

def eval_method(name, results):
    per = []
    for rec, ids in zip(recs, results):
        per.append({'pid': rec['pid'], 'top5': cov(rec, ids[:5]), 'top10': cov(rec, ids[:10]),
                    'top50': cov(rec, ids[:B]), 'unit_first_ranks': [first_rank(rec, ids, u) for u in rec['units']],
                    'top5_ids': ids[:5], 'top50_ids': ids[:B]})
    def agg(key, sub='top5'): return round(sum(x[sub][key] for x in per)/len(per)*100, 2)
    tot_u = sum(len(r['units']) for r in recs)
    m = {'name': name, 'n': len(per), 'B': B, 'metric_definition_version': 'rag-def-v3-20261224',
         'all_required_units@5;B=50': agg('all'), 'all_required_units@10;B=50': agg('all', 'top10'),
         'unit_recall_micro@5': round(sum(x['top5']['cov'] for x in per)/tot_u*100, 2),
         'unit_recall_macro@5': round(sum(x['top5']['recall'] for x in per)/len(per)*100, 2),
         'any_unit@5': agg('any'), 'doc_represented@5': agg('doc_rep'),
         'candidate_all_units@50;B=50': agg('all', 'top50'),
         'candidate_unit_recall_micro@50': round(sum(x['top50']['cov'] for x in per)/tot_u*100, 2),
         'candidate_unit_recall_macro@50': round(sum(x['top50']['recall'] for x in per)/len(per)*100, 2),
         'candidate_any_unit@50;B=50': agg('any', 'top50'),
         'doc_coverage@B=50': agg('doc_rep', 'top50'), 'n_units': tot_u,
         'all5_count': sum(x['top5']['all'] for x in per),
         'candidate_all50_count': sum(x['top50']['all'] for x in per)}
    return m, per

methods = [('xl_dense_minilm', xl_dense), ('en_bm25_heading', bm25_res), ('xl_rrf', rrf), ('xl_rerank', rerank)]
out = {}
for name, res in methods:
    m, per = eval_method(name, res); out[name] = {'metrics': m, 'details': per}; print(json.dumps(m, ensure_ascii=False))

diag = {}
for name, res in methods:
    per = out[name]['details']; n = len(per)
    miss_c = sum(1 for x in per for rk in x['unit_first_ranks'] if rk is None)
    rank_miss = sum(1 for x in per for rk in x['unit_first_ranks'] if rk is not None and rk > 5)
    cov5 = sum(1 for x in per for rk in x['unit_first_ranks'] if rk is not None and rk <= 5)
    diag[name] = {'all5_count': out[name]['metrics']['all5_count'], 'candidate_all50_count': out[name]['metrics']['candidate_all50_count'],
                  'unit_missing_by_50': miss_c, 'unit_rank_miss_gt5': rank_miss, 'unit_covered_top5': cov5,
                  'bm25_nonempty_n': sum(bm25_nonempty) if name in ('en_bm25_heading',) else None,
                  'actual_top50_len_min': min(len(x['top50_ids']) for x in per), 'actual_top50_len_max': max(len(x['top50_ids']) for x in per)}
diag['meta'] = {'mini_max_seq': 256, 'chunk_tokens_max': max(tok_lens), 'chunk_tokens_gt256': sum(x > 256 for x in tok_lens),
                'bm25_nonempty_n': sum(bm25_nonempty), 'bm25_index': 'heading+text',
                'translation_sha': __import__('hashlib').sha256(open('p2r5_queries_en.json','rb').read()).hexdigest()}
json.dump({'meta': diag['meta'], 'methods': out, 'diagnostics': diag}, open('p2r5_retrieval_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

lines = ['# P2R-5 跨语言检索配置诊断（final24；探索性，非 confirmatory）', '',
         '| arm | all_required_units@5 (x/24) | all@10 | candidate_all@50 (x/24) | unit_recall_micro@5 | any_unit@5 | doc_represented@5 |',
         '|---|---:|---:|---:|---:|---:|---:|']
for name in ['xl_dense_minilm', 'en_bm25_heading', 'xl_rrf', 'xl_rerank']:
    m = out[name]['metrics']
    lines.append(f"| {name} | {m['all5_count']}/24 = {m['all_required_units@5;B=50']}% | {m['all_required_units@10;B=50']}% | {m['candidate_all50_count']}/24 = {m['candidate_all_units@50;B=50']}% | {m['unit_recall_micro@5']}% | {m['any_unit@5']}% | {m['doc_represented@5']}% |")
lines += ['', '## Diagnostics', '', '```json', json.dumps(diag, ensure_ascii=False, indent=1), '```']
open('p2r5_retrieval_report.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
json.dump(diag, open('p2r5_retrieval_diagnostics.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote')
