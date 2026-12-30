# -*- coding: utf-8 -*-
"""P2R-9B corrected deterministic audits (raw tokenization, full old quote/query/answer universe, positive control)."""
import json, re, sqlite3, collections, itertools, glob, hashlib, pathlib
import numpy as np
from definitions_v3 import N
OUT = pathlib.Path('.')
docs = json.load(open('p2r9b_ext_docs.json', encoding='utf-8'))
old_docs = json.load(open('arxiv_public_docs.json', encoding='utf-8'))
prev_ext = json.load(open('p2r9_ext_docs.json', encoding='utf-8'))
old_ids = {d['doc_id'] for d in old_docs} | {d['doc_id'] for d in prev_ext}
old_titles = {re.sub(r'[^a-z0-9]+', '', d['title'].lower()) for d in old_docs + prev_ext}
def load_db(path):
    con = sqlite3.connect(path); rows = con.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall(); con.close()
    return rows
new_rows = load_db('rag_p2_arxiv_ext_bge_b.db')
old_rows = load_db('rag_p2_arxiv_bge.db')
new_chunks = [(d, t) for _, d, h, t, _ in new_rows]
old_chunks = [(d, t) for _, d, h, t, _ in old_rows]
# full old quotes/queries/answers
quotes = set(); pairs = []
def add_quotes(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if 'quote' in k.lower() and isinstance(v, str) and len(v.strip()) >= 8: quotes.add(v.strip())
            else: add_quotes(v)
    elif isinstance(obj, list):
        for x in obj: add_quotes(x)
files = ['p2r3_final24.json', 'p2r6b_bank.json', 'p2r2_pilot_validation.json', 'sealed_b_queries.jsonl'] + sorted(glob.glob('queries_*.jsonl'))
for f in files:
    try:
        txt = open(f, encoding='utf-8').read()
        if f.endswith('.jsonl'):
            for l in txt.splitlines():
                if not l.strip(): continue
                x = json.loads(l); add_quotes(x)
                q = x.get('query'); a = x.get('gold_answer') or x.get('answer') or x.get('reference_answer')
                if isinstance(q, str) and isinstance(a, str): pairs.append((q, a))
        else:
            x = json.loads(txt); add_quotes(x)
            items = x if isinstance(x, list) else x.get('valid', [])
            for y in items:
                if isinstance(y, dict):
                    q = y.get('query'); a = y.get('answer') or y.get('gold_answer')
                    if isinstance(q, str) and isinstance(a, str): pairs.append((q, a))
    except Exception as e: print('skip', f, e)
# dedup pairs
seen = set(); upairs = []
for q, a in pairs:
    k = (q, a)
    if k in seen: continue
    seen.add(k); upairs.append((q, a))
print('universe quotes', len(quotes), 'qa_pairs', len(upairs), 'unique_queries', len({q for q, _ in upairs}))
# token helpers (raw, preserve spaces/order)
def toks(s): return re.findall(r'[a-z0-9]+', s.lower())
def shingles(ts, n):
    return {' '.join(ts[i:i+n]) for i in range(max(0, len(ts)-n+1))}
def stream_shingles(texts, n):
    out = set()
    for _, t in texts:
        ts = toks(t); out |= shingles(ts, n)
    return out
# exact N quote hits
new_all_n = '\n'.join(N(t) for _, t in new_chunks)
old_all_n = '\n'.join(N(t) for _, t in old_chunks)
q_exact_new = [q for q in quotes if len(N(q)) >= 8 and N(q) in new_all_n]
q_exact_old = [q for q in quotes if len(N(q)) >= 8 and N(q) in old_all_n]
# corrected 8-token shingle
new_sh8 = stream_shingles(new_chunks, 8); old_sh8 = stream_shingles(old_chunks, 8)
q_sh8_new = []; q_sh8_old = []
for q in quotes:
    ts = toks(q)
    if len(ts) >= 8:
        sh = shingles(ts, 8)
        if sh & new_sh8: q_sh8_new.append(q)
        if sh & old_sh8: q_sh8_old.append(q)
# old query/answer: ASCII 13-token shingles + CJK 13-char shingles
new_doc_text = '\n'.join(d['text'] for d in docs)
new_doc_tok_text = ' ' + ' '.join(toks(new_doc_text)) + ' '
old_doc_text = '\n'.join(d['text'] for d in old_docs)
old_doc_tok_text = ' ' + ' '.join(toks(old_doc_text)) + ' '
def cjk13_stream(texts):
    return ''.join(re.findall(r'[\u4e00-\u9fff]', ''.join(t for _, t in texts)))
new_cjk = cjk13_stream(new_chunks); old_cjk = cjk13_stream(old_chunks)
def count_13(texts):
    ascii_hits = []; cjk_hits = []
    for q, a in upairs:
        for item in (q, a):
            ts = toks(item)
            if len(ts) >= 13:
                for i in range(len(ts) - 12):
                    if ' ' + ' '.join(ts[i:i+13]) + ' ' in new_doc_tok_text:
                        ascii_hits.append((' '.join(ts[i:i+13]), item[:30])); break
            cs = re.sub(r'[^\u4e00-\u9fff]', '', item)
            if len(cs) >= 13:
                for i in range(len(cs) - 12):
                    if cs[i:i+13] in new_cjk:
                        cjk_hits.append((cs[i:i+13], item[:30])); break
    return ascii_hits, cjk_hits
ah, ch = count_13(new_chunks)
# positive control on old 330: ASCII 13-shingles of old answers/queries should hit old docs
old_ah = []; old_ch = []
for q, a in upairs:
    for item in (q, a):
        ts = toks(item)
        if len(ts) >= 13:
            for i in range(len(ts) - 12):
                if ' ' + ' '.join(ts[i:i+13]) + ' ' in old_doc_tok_text:
                    old_ah.append((' '.join(ts[i:i+13]), item[:30])); break
# duplicate / family
def sh8doc(t): return shingles(toks(t), 8)
shs = {d['doc_id']: sh8doc(d['text']) for d in docs}
dupj = []
for a, b in itertools.combinations(sorted(shs), 2):
    A, B = shs[a], shs[b]
    if A and B:
        j = len(A & B) / len(A | B)
        if j >= 0.8: dupj.append((a, b, round(j, 3)))
def doc_embs(db_path, id_filter=None):
    con = sqlite3.connect(db_path); d = collections.defaultdict(list)
    for doc_id, blob in con.execute('select doc_id,embedding from chunks'):
        if id_filter and doc_id not in id_filter: continue
        v = np.frombuffer(blob, dtype=np.float32).astype(np.float64); v /= (np.linalg.norm(v)+1e-12); d[doc_id].append(v)
    con.close()
    return {k: np.mean(v, axis=0)/(np.linalg.norm(np.mean(v, axis=0))+1e-12) for k, v in d.items()}
ext_e = doc_embs('rag_p2_arxiv_ext_bge_b.db'); old_e = doc_embs('rag_p2_arxiv_bge.db')
ids = sorted(ext_e); vals = []; edges = []
for a, b in itertools.combinations(ids, 2):
    s = float(ext_e[a] @ ext_e[b]); vals.append(s)
    if s >= 0.95: edges.append((a, b, round(s, 4)))
parent = {i: i for i in ids}
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
for a, b, _ in edges:
    ra, rb = find(a), find(b)
    if ra != rb: parent[ra] = rb
comp = collections.Counter(find(i) for i in ids)
cross = [float(ext_e[a] @ old_e[b]) for a in ids for b in old_e]
by_doc = collections.Counter(d for d, _ in new_chunks)
chunk_vals = sorted(by_doc.values())
# categories
cats = collections.Counter(c for d in docs for c in d.get('categories', []))
audit = {
 'n_docs': len(docs), 'n_chunks': len(new_chunks),
 'id_overlap_old_or_prev_ext': len({d['doc_id'] for d in docs} & old_ids),
 'title_overlap_old_or_prev_ext': len({re.sub(r'[^a-z0-9]+', '', d['title'].lower()) for d in docs} & old_titles),
 'old_quotes_n': len(quotes),
 'quote_exact_hits_new': len(q_exact_new), 'quote_exact_hits_old_positive_control': len(q_exact_old),
 'quote_8tok_hits_new': len(q_sh8_new), 'quote_8tok_hits_old_positive_control': len(q_sh8_old),
 'old_qa_pairs': len(upairs),
 'qa_ascii13_hits_new_n': len(ah), 'qa_ascii13_hits_new': ah[:10],
 'qa_cjk13_hits_new_n': len(ch), 'qa_cjk13_hits_new': ch[:10],
 'qa_ascii13_hits_old_positive_control_n': len(old_ah),
 'dup_8gram_jaccard_ge08_n': len(dupj), 'dup_examples': dupj[:10],
 'within_ext_cos_max': round(max(vals), 4) if vals else None,
 'within_ext_cos_q95': round(float(np.quantile(vals, .95)), 4) if vals else None,
 'family95_components': len(comp), 'family95_largest': max(comp.values()) if comp else 0,
 'cross_old_cos_max': round(max(cross), 4) if cross else None,
 'chunks_per_doc': {'min': min(chunk_vals), 'median': chunk_vals[len(chunk_vals)//2], 'max': max(chunk_vals)},
 'categories': dict(cats),
 'topics_lt10': [b for b in range(1, 21) if sum(1 for d in docs if d['topic_batch'] == b) < 10],
}
json.dump(audit, open('p2r9b_ext_audit.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps(audit, ensure_ascii=False, indent=1)[:3000])
