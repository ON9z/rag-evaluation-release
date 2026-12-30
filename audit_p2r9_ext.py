# -*- coding: utf-8 -*-
"""P2R-9 ext corpus deterministic audits (leakage, duplicate/family, stats)."""
import json, re, sqlite3, collections, itertools, hashlib
import numpy as np
from definitions_v3 import N
OUT = __import__('pathlib').Path('.')
docs = json.load(open('p2r9_ext_docs.json', encoding='utf-8'))
old_docs = json.load(open('arxiv_public_docs.json', encoding='utf-8'))
old_ids = {d['doc_id'] for d in old_docs}
doc_ids = {d['doc_id'] for d in docs}
con = sqlite3.connect('rag_p2_arxiv_ext_bge.db')
rows = con.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall(); con.close()
chunks = {i-1: {'doc_id': d, 'heading': h or '', 'text': t} for i, d, h, t, _ in rows}
all_chunk_text = '\n'.join(N(c['text']) for c in chunks.values())

def load_old():
    quotes, qs, ans = [], [], []
    for f in ['p2r3_final24.json', 'p2r6b_bank.json']:
        for x in json.load(open(f, encoding='utf-8')):
            quotes += [x.get('quote1', ''), x.get('quote2', '')]
            qs.append(x.get('query', '')); ans.append(x.get('answer', ''))
    v = json.load(open('p2r2_pilot_validation.json', encoding='utf-8'))
    for x in v.get('valid', []):
        quotes += [x.get('quote1', ''), x.get('quote2', '')]
        qs.append(x.get('query', '')); ans.append(x.get('answer', ''))
    try:
        for line in open('sealed_b_queries.jsonl', encoding='utf-8'):
            x = json.loads(line)
            qs.append(x.get('query', '')); ans.append(x.get('gold_answer', ''))
    except Exception: pass
    return [x for x in quotes if x], [x for x in qs if x], [x for x in ans if x]
old_quotes, old_qs, old_ans = load_old()
audit = {'n_docs': len(docs), 'n_chunks': len(chunks),
         'id_overlap_old': len(doc_ids & old_ids),
         'title_overlap_old': len({re.sub(r'[^a-z0-9]+', '', d['title'].lower()) for d in docs} & {re.sub(r'[^a-z0-9]+', '', d['title'].lower()) for d in old_docs})}
# exact old quote / 8-token shingles in normalized chunks
quote_hits = []
for q in set(old_quotes):
    nq = N(q)
    if nq and nq in all_chunk_text: quote_hits.append(('exact_quote', q[:60]))
# 8-token shingles (English-like)
tok = lambda s: re.findall(r'[a-z0-9]+', s.lower())
chunk_tok_stream = ' ' + ' '.join(tok(' '.join(N(c['text']) for c in chunks.values()))) + ' '
qhit8 = []
for q in set(old_quotes):
    ts = tok(q)
    if len(ts) >= 8:
        for i in range(len(ts) - 7):
            if ' ' + ' '.join(ts[i:i+8]) + ' ' in chunk_tok_stream:
                qhit8.append((q[:40], ' '.join(ts[i:i+8]))); break
doc_tok_stream = ' ' + ' '.join(tok(' '.join(N(d['text']) for d in docs))) + ' '
# old query/answer exact + 13-token shingle
def check_13(items, kind):
    hits = []
    for s in set(items):
        ns = N(s)
        if ns and ns in doc_tok_stream.replace(' ', '') and len(ns) >= 8:
            hits.append((kind, 'exact_norm', s[:50]))
        ts = tok(s)
        if len(ts) >= 13:
            for i in range(len(ts) - 12):
                if ' ' + ' '.join(ts[i:i+13]) + ' ' in doc_tok_stream:
                    hits.append((kind, '13tok', ' '.join(ts[i:i+13]))); break
    return hits
qh = check_13(old_qs, 'old_query'); ah = check_13(old_ans, 'old_answer')
audit.update({'old_quotes_n': len(set(old_quotes)), 'old_quotes_exact_hits': quote_hits[:20],
              'old_quotes_8token_hits_n': len(qhit8), 'old_quotes_8token_hits': qhit8[:10],
              'old_query13_hits_n': len(qh), 'old_query13_hits': qh[:10],
              'old_answer13_hits_n': len(ah), 'old_answer13_hits': ah[:10]})
# per-doc chunks
by_doc = collections.Counter(c['doc_id'] for c in chunks.values())
vals = sorted(by_doc.values())
audit['chunks_per_doc'] = {'min': min(vals), 'median': vals[len(vals)//2], 'max': max(vals), 'n_docs_with_chunks': len(vals)}
# duplicate abstract 8-gram Jaccard >= .8
def sh8(t):
    ts = tok(t); return {' '.join(ts[i:i+8]) for i in range(max(0, len(ts)-7))}
shs = {d['doc_id']: sh8(d['text']) for d in docs}
pairs = []; dupj = []
ids = sorted(d['doc_id'] for d in docs)
for a, b in itertools.combinations(ids, 2):
    A, B = shs[a], shs[b]
    if not A or not B: continue
    j = len(A & B) / len(A | B)
    if j >= 0.8: dupj.append((a, b, round(j, 3)))
audit['dup_8gram_jaccard_ge08_n'] = len(dupj); audit['dup_8gram_examples'] = dupj[:10]
# BGE doc embedding cosine family within ext and cross-old
def doc_embs(db_path, id_filter=None):
    con = sqlite3.connect(db_path); d = collections.defaultdict(list)
    for doc_id, blob in con.execute('select doc_id,embedding from chunks'):
        if id_filter and doc_id not in id_filter: continue
        v = np.frombuffer(blob, dtype=np.float32).astype(np.float64)
        v /= (np.linalg.norm(v) + 1e-12); d[doc_id].append(v)
    con.close()
    return {k: np.mean(v, axis=0) / (np.linalg.norm(np.mean(v, axis=0)) + 1e-12) for k, v in d.items()}
ext_e = doc_embs('rag_p2_arxiv_ext_bge.db')
old_e = doc_embs('rag_p2_arxiv_bge.db')
# within ext sim distribution and components .95
ids = sorted(ext_e); vals = []
edges = []
for a, b in itertools.combinations(ids, 2):
    s = float(ext_e[a] @ ext_e[b]); vals.append(s)
    if s >= 0.95: edges.append((a, b, round(s, 4)))
# union-find components
parent = {i: i for i in ids}
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
for a, b, _ in edges:
    ra, rb = find(a), find(b)
    if ra != rb: parent[ra] = rb
comp = collections.Counter(find(i) for i in ids)
audit['ext_cos_quantiles'] = {str(q): round(float(np.quantile(vals, q)), 4) for q in [0, .5, .9, .95, .99, 1]}
audit['family95_components'] = len(comp); audit['family95_largest'] = max(comp.values()) if comp else 0
cross = [float(ext_e[a] @ old_e[b]) for a in ids for b in old_e]
audit['cross_old_cos_max'] = round(max(cross), 4) if cross else None
audit['per_topic_docs'] = dict(collections.Counter(d['topic_batch'] for d in docs))
audit['underpowered_topics_lt12'] = [b for b, n in audit['per_topic_docs'].items() if n < 12]
json.dump(audit, open('p2r9_ext_audit.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps(audit, ensure_ascii=False, indent=1)[:3000])
