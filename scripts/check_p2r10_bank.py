# -*- coding: utf-8 -*-
import json, sqlite3, numpy as np, re, itertools, hashlib
from collections import Counter, defaultdict
from definitions_v3 import N

bank = json.load(open('p2r10_bank.json', encoding='utf-8'))
audit = json.load(open('p2r10_semantic_audit_results.json', encoding='utf-8'))
docs = json.load(open('p2r9b_ext_docs.json', encoding='utf-8'))
doc2topic = {d['doc_id']: d['topic_batch'] for d in docs}
PARTIAL = {'arxiv:2503.11127', 'arxiv:2601.23149'}

def mean_embs(db):
    con = sqlite3.connect(db)
    acc = defaultdict(list)
    for doc, blob in con.execute('select doc_id, embedding from chunks'):
        acc[doc].append(np.frombuffer(blob, dtype=np.float32))
    out = {}
    for doc, arrs in acc.items():
        v = np.mean(np.stack(arrs), axis=0)
        out[doc] = v / (np.linalg.norm(v) + 1e-12)
    return out

ext = mean_embs('rag_p2_arxiv_ext_bge_b.db')
old = mean_embs('rag_p2_arxiv_bge.db')
old_ids = list(old)
old_mat = np.stack([old[i] for i in old_ids])

def lcs_len(a, b):
    # longest common substring DP (N-normalized)
    a, b = N(a), N(b)
    if not a or not b: return 0
    prev = [0] * (len(b) + 1); best = 0
    for ca in a:
        cur = [0] * (len(b) + 1)
        for j, cb in enumerate(b, 1):
            if ca == cb:
                cur[j] = prev[j-1] + 1
                if cur[j] > best: best = cur[j]
        prev = cur
    return best

bank_docs = sorted({d for x in bank for d in (x['A_doc'], x['B_doc'])})
doc_reuse = Counter(d for x in bank for d in (x['A_doc'], x['B_doc']))
shared_bank_docs = {d: c for d, c in doc_reuse.items() if c > 1}
partial_hit = sorted(set(bank_docs) & PARTIAL)
old_id_hit = sorted(set(bank_docs) & set(old_ids))

# nearest-old cosine for each bank doc (same recipe as Worker15: per-doc mean chunk embedding, L2-normalized, max cosine)
nearest = {}
for d in bank_docs:
    sims = old_mat @ ext[d]
    j = int(np.argmax(sims))
    nearest[d] = {'old_doc': old_ids[j], 'cos': round(float(sims[j]), 6)}
cos_vals = [v['cos'] for v in nearest.values()]
ge85 = [d for d in bank_docs if nearest[d]['cos'] >= 0.85]
ge90 = [d for d in bank_docs if nearest[d]['cos'] >= 0.90]

# quotes near-duplicate scan
q = []
for x in bank:
    q.append((x['pid'], x['A_doc'], N(x['quote1'])))
    q.append((x['pid'], x['B_doc'], N(x['quote2'])))
exact_dup_quotes = []
near_dup_quotes = []
for (p1, d1, s1), (p2, d2, s2) in itertools.combinations(q, 2):
    if s1 == s2:
        exact_dup_quotes.append([p1, d1, p2, d2])
    l = lcs_len(s1, s2)
    if l >= 15:
        near_dup_quotes.append({'a': p1, 'a_doc': d1, 'b': p2, 'b_doc': d2, 'same_doc': d1 == d2, 'lcs': l})

topic_pair = Counter()
topic_docs = defaultdict(set)
for x in bank:
    ts = sorted({doc2topic[x['A_doc']], doc2topic[x['B_doc']]})
    topic_pair[tuple(ts)] += 1
    topic_docs[tuple(ts)].update([x['A_doc'], x['B_doc']])

gate = audit['gate']
checks = {
    'bank_n': len(bank),
    'bank_pids': [x['pid'] for x in bank],
    'audit_clean_n': gate['clean_n'],
    'unclean_valid': gate['unclean_valid'],
    'unique_docs': len(bank_docs),
    'doc_slots': sum(doc_reuse.values()),
    'shared_bank_docs': shared_bank_docs,
    'partial_docs_intersection': partial_hit,
    'partial_docs_assert_empty': len(partial_hit) == 0,
    'old_doc_id_intersection': old_id_hit,
    'old_doc_id_assert_empty': len(old_id_hit) == 0,
    'topics_n': len(topic_pair),
    'topic_pair_counts': {str(k): v for k, v in sorted(topic_pair.items())},
    'topics_in_bank': sorted(int(k[0]) for k in topic_pair),
    'nearest_old_cos_min_med_max': [round(min(cos_vals), 6), round(float(np.median(cos_vals)), 6), round(max(cos_vals), 6)],
    'nearest_old_ge085_n': len(ge85), 'nearest_old_ge085_docs': ge85,
    'nearest_old_ge090_n': len(ge90), 'nearest_old_ge090_docs': ge90,
    'nearest_old': nearest,
    'exact_dup_quotes': exact_dup_quotes,
    'near_dup_quotes_lcs_ge15': sorted(near_dup_quotes, key=lambda z: -z['lcs']),
    'bank_sha256': hashlib.sha256(open('p2r10_bank.json', 'rb').read()).hexdigest(),
}
json.dump(checks, open('p2r10_bank_checks.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps({k: v for k, v in checks.items() if k not in ('nearest_old', 'bank_pids', 'topic_pair_counts')}, ensure_ascii=False, indent=2))
print('topic_pair_counts', checks['topic_pair_counts'])
