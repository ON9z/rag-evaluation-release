# -*- coding: utf-8 -*-
"""P2R-2 pair candidate pool (deterministic).
Prefilter (advisory): same query-batch topic only; union of:
  - within-batch BGE doc-embedding top-k (k=3) neighbours per doc (undirected)
  - same-batch pairs sharing >=1 normalized rare acronym entity (df>=2)
Mean of chunk embeddings (normalized) used as doc embedding.
Excludes old P2 560 pairs and old P2R pilot 24 pairs.
Outputs frozen candidate pool + 240-pair relation-judge sample.
"""
import json, sqlite3, re, glob, itertools, collections, hashlib, random, pathlib
import numpy as np

OUT = pathlib.Path('.')
K = 3
POOL_N = 240
SEED = 20261226

docs = {x['doc_id']: x for x in json.load(open('arxiv_public_docs.json', encoding='utf-8'))}
con = sqlite3.connect('rag_p2_arxiv_bge.db')
embs = collections.defaultdict(list)
for d, b in con.execute('select doc_id,embedding from chunks'):
    v = np.frombuffer(b, dtype=np.float32).astype(np.float64)
    v = v / (np.linalg.norm(v) + 1e-12)
    embs[d].append(v)
con.close()
dv = {d: np.mean(v, axis=0) for d, v in embs.items()}
for d in dv:
    dv[d] = dv[d] / (np.linalg.norm(dv[d]) + 1e-12)


def aid(u):
    m = re.search(r'arxiv\.org/abs/(\d{4}\.\d{4,5})', u or '')
    return m.group(1) if m else None


bmap = collections.defaultdict(set)
for f in glob.glob('ds_arxiv_batch_*.json'):
    b = int(f.split('_')[-1].split('.')[0])
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        a = aid(r.get('url'))
        if a:
            bmap['arxiv:' + a].add(b)

GEN = set('''llm llms rag ai nlp qa gpt bert llama api gpu cpu sota url urls cot icl mmlu gsm8k
bm25 trec github mteb ndcg kgs vlm vlms gpt-4 gpt-4o gpt-3 sft'''.split())


def acronyms(text):
    out = set()
    for m in re.findall(r'\b[A-Z][A-Za-z0-9\-]{2,}\b', text):
        if sum(c.isupper() for c in m) >= 2 or any(c.isdigit() for c in m):
            y = m.lower()
            if y not in GEN and len(y) >= 3:
                out.add(y)
    return out


acr = {d: acronyms(x['title'] + '\n' + x['text']) for d, x in docs.items()}
df = collections.Counter()
for d in docs:
    for e in acr[d]:
        df[e] += 1

old = set()
for p in json.load(open('arxiv_source_pairs_560.json', encoding='utf-8')):
    old.add(tuple(sorted([p['A_doc'], p['B_doc']])))
for p in json.load(open('p2r_pilot_pairs24.json', encoding='utf-8')):
    old.add(tuple(sorted([p['A_doc'], p['B_doc']])))

pairs = {}
for bi in range(1, 19):
    ds = sorted(d for d in docs if bi in bmap.get(d, set()))
    for a in ds:
        nbr = sorted([(float(dv[a] @ dv[b]), b) for b in ds if b != a], reverse=True)[:K]
        for sim, b in nbr:
            key = tuple(sorted([a, b]))
            e = pairs.setdefault(key, {'A_doc': key[0], 'B_doc': key[1], 'shared_batches': set(),
                                        'cos': float(dv[a] @ dv[b]), 'source': set()})
            e['shared_batches'].add(bi)
            e['source'].add('bge_topk')
    for a, b in itertools.combinations(ds, 2):
        sh = {e for e in acr[a] & acr[b] if df[e] >= 2}
        if sh:
            key = tuple(sorted([a, b]))
            e = pairs.setdefault(key, {'A_doc': key[0], 'B_doc': key[1], 'shared_batches': set(),
                                        'cos': float(dv[a] @ dv[b]), 'source': set()})
            e['shared_batches'].add(bi)
            e['source'].add('shared_acronym')

cand = []
for key in sorted(pairs):
    e = pairs[key]
    if key in old:
        continue
    # require same topic batch (by construction; keep shared batches)
    if not e['shared_batches']:
        continue
    sh = sorted({x for x in acr[e['A_doc']] & acr[e['B_doc']] if df[x] >= 2})
    cand.append({
        'A_doc': e['A_doc'], 'B_doc': e['B_doc'],
        'topic_batches': sorted(e['shared_batches']),
        'cos': round(e['cos'], 6),
        'shared_acronyms': sh,
        'prefilter_sources': sorted(e['source']),
    })
for i, x in enumerate(cand, 1):
    x['pair_id'] = f'P2R2C{i:04d}'
pool_meta = {
    'rule': 'same query-batch; union of BGE top-k per doc (k=3, mean chunk embedding) and shared rare acronym (df>=2); old P2-560 and P2R-pilot-24 excluded',
    'k': K, 'n_pool': len(cand),
    'pool_sha256': hashlib.sha256(json.dumps(cand, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest(),
    'n_old_excluded': len(old),
}
json.dump({'meta': pool_meta, 'pairs': cand}, open('p2r2_candidate_pool.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

rng = random.Random(SEED)
sample = rng.sample(cand, min(POOL_N, len(cand)))
# attach texts for judge
rel_items = []
for x in sample:
    a, b = docs[x['A_doc']], docs[x['B_doc']]
    rel_items.append({**x, 'A_title': a['title'], 'A_text': a['text'], 'B_title': b['title'], 'B_text': b['text']})
json.dump({'meta': {'seed': SEED, 'n': len(rel_items), 'source_pool_sha256': pool_meta['pool_sha256']}, 'pairs': rel_items},
          open('p2r2_relation_sample.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pool', len(cand), 'sources', collections.Counter(s for x in cand for s in x['prefilter_sources']))
print('sample', len(rel_items), 'pool_sha', pool_meta['pool_sha256'][:16])
