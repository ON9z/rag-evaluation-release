# -*- coding: utf-8 -*-
"""P2R-11 pre-flight gold/units builder. Run under Python 3.14 (Unicode 16) for definitions v3 N(). No retrieval."""
import json, sqlite3, hashlib, sys, unicodedata
from collections import Counter, defaultdict
from definitions_v3 import N

BANK = 'p2r10_bank.json'
DB = 'rag_p2_arxiv_ext_bge_b.db'
bank = json.load(open(BANK, encoding='utf-8'))
ext_docs = json.load(open('p2r9b_ext_docs.json', encoding='utf-8'))
doc2topic = {d['doc_id']: d['topic_batch'] for d in ext_docs}
bank_sha = hashlib.sha256(open(BANK, 'rb').read()).hexdigest()
assert bank_sha == '310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87', bank_sha
con = sqlite3.connect(DB)
rows = con.execute('select id, doc_id, heading, text from chunks order by id').fetchall()
con.close()
assert len(rows) == 1241 and len({r[1] for r in rows}) == 255
chunks = {r[0] - 1: {'doc_id': r[1], 'heading': r[2] or '', 'text': r[3]} for r in rows}
assert len(chunks) == 1241 and max(chunks) == 1240

units = []
for q in bank:
    for label, quote, doc, acc_key in [('A', q['quote1'], q['A_doc'], 'acc1'), ('B', q['quote2'], q['B_doc'], 'acc2')]:
        nq = N(quote)
        acc0 = sorted(cid for cid, c in chunks.items() if c['doc_id'] == doc and nq in N(c['text']))
        acc1 = sorted(cid for cid, c in chunks.items() if c['doc_id'] == doc and nq in N(chunks[cid]['heading'] + '\n' + c['text']))
        acc1plus = sorted(cid + 1 for cid, c in chunks.items() if c['doc_id'] == doc and nq in N(c['text']))
        stored = sorted(int(x) for x in q[acc_key])
        assert acc0 == stored and len(acc0) == 1, (q['pid'], label, acc0, stored)
        assert len(acc1plus) == 1 and acc1plus != acc0  # 1-based negative control
        units.append({'pid': q['pid'], 'label': label, 'doc_id': doc, 'quote': quote, 'acceptable': acc0,
                      'acceptable_if_heading_included': acc1, 'topic_batch': doc2topic[doc],
                      'query': q['query']})

assert len(units) == 48
assert all(x['acceptable'] for x in units)
assert all(q['A_doc'] != q['B_doc'] for q in bank)
acc_counter = Counter(x['acceptable'][0] for x in units)
shared_chunks = {str(k): v for k, v in acc_counter.items() if v > 1}
# map shared chunks to units
shared_chunk_units = defaultdict(list)
for x in units:
    if acc_counter[x['acceptable'][0]] > 1:
        shared_chunk_units[str(x['acceptable'][0])].append([x['pid'], x['label'], x['doc_id']])
doc_counter = Counter(d for q in bank for d in (q['A_doc'], q['B_doc']))
shared_docs = {d: c for d, c in doc_counter.items() if c > 1}
# query connected components by shared docs
parent = {q['pid']: q['pid'] for q in bank}
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb: parent[ra] = rb
for i, q1 in enumerate(bank):
    for q2 in bank[i+1:]:
        if {q1['A_doc'], q1['B_doc']} & {q2['A_doc'], q2['B_doc']}:
            union(q1['pid'], q2['pid'])
comps = Counter(find(q['pid']) for q in bank)
# nearest-old layers from p2r10_bank_checks.json
checks = json.load(open('p2r10_bank_checks.json', encoding='utf-8'))
nearest = checks['nearest_old']
g85 = {d for d, v in nearest.items() if v['cos'] >= 0.85}
g90 = {d for d, v in nearest.items() if v['cos'] >= 0.90}
layers = {}
for q in bank:
    cA, cB = nearest[q['A_doc']]['cos'], nearest[q['B_doc']]['cos']
    layers[q['pid']] = {
        'cos_A': cA, 'cos_B': cB, 'max_cos': max(cA, cB),
        'touch_085': (q['A_doc'] in g85 or q['B_doc'] in g85),
        'both_085': (q['A_doc'] in g85 and q['B_doc'] in g85),
        'touch_090': (q['A_doc'] in g90 or q['B_doc'] in g90),
        'touch_080': (cA >= 0.80 or cB >= 0.80),
        'both_080': (cA >= 0.80 and cB >= 0.80),
        'topic_batch': doc2topic[q['A_doc']],
        'shared_doc': (q['A_doc'] in shared_docs or q['B_doc'] in shared_docs),
        'shared_chunk': any(acc_counter[x['acceptable'][0]] > 1 for x in units if x['pid'] == q['pid']),
        'near_dup_quote': q['pid'] in ('HQ10', 'HQ21'),
    }
out = {
    'definition_version': 'rag-def-v3-20261224',
    'normalizer_id': getattr(__import__('definitions_v3'), 'NORMALIZER_ID', None),
    'unicode_version': unicodedata.unidata_version,
    'python': sys.version.split()[0],
    'bank_sha256': bank_sha,
    'db_sha256': hashlib.sha256(open(DB, 'rb').read()).hexdigest(),
    'ext_docs_sha256': hashlib.sha256(open('p2r9b_ext_docs.json', 'rb').read()).hexdigest(),
    'n_queries': len(bank), 'n_units': len(units),
    'gold_verify': '48/48; each len 1; 1-based negative 0/48',
    'shared_docs': shared_docs,
    'shared_acceptable_chunks': shared_chunk_units,
    'distinct_acceptable_chunks': len(acc_counter),
    'query_doc_connected_components': len(comps),
    'topics': dict(sorted(Counter(doc2topic[q['A_doc']] for q in bank).items())),
    'nearest_old_layers': layers,
    'nearest_old_ge085_docs': sorted(g85), 'nearest_old_ge090_docs': sorted(g90),
    'shared_doc_pairs': sorted([q['pid'] for q in bank if q['A_doc'] in shared_docs or q['B_doc'] in shared_docs]),
    'shared_chunk_pairs': sorted([q['pid'] for q in bank if any(acc_counter[x['acceptable'][0]] > 1 for x in units if x['pid'] == q['pid'])]),
    'units': units,
    'queries': [{'pid': q['pid'], 'query': q['query'], 'A_doc': q['A_doc'], 'B_doc': q['B_doc'], 'acc1': q['acc1'], 'acc2': q['acc2']} for q in bank],
}
json.dump(out, open('p2r11_gold_units.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('gold ok', len(units), 'shared_chunks', shared_chunk_units, 'shared_docs', shared_docs)
print('distinct acc chunks', len(acc_counter), 'components', len(comps), 'topics', out['topics'])
print('shared_doc_pairs', out['shared_doc_pairs'])
print('shared_chunk_pairs', out['shared_chunk_pairs'])
print('layers touch85', sum(1 for v in layers.values() if v['touch_085']), 'both85', sum(1 for v in layers.values() if v['both_085']), 'touch90', sum(1 for v in layers.values() if v['touch_090']), 'touch80', sum(1 for v in layers.values() if v['touch_080']))
