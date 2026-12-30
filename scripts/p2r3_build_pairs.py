# -*- coding: utf-8 -*-
"""P2R-3 attempt batch: 36 doc-disjoint pairs from relation-yes held-out (P2R-2 relation results minus old pilot pairs)."""
import json, random, hashlib
docs = {x['doc_id']: x for x in json.load(open('arxiv_public_docs.json', encoding='utf-8'))}
rel = json.load(open('p2r2_relation_results_all.json', encoding='utf-8'))
s1 = json.load(open('p2r2_relation_sample.json', encoding='utf-8'))['pairs']
s2 = json.load(open('p2r2_relation_sample_expand.json', encoding='utf-8'))['pairs']
by = {x['pair_id']: x for x in s1 + s2}
old = json.load(open('p2r2_pilot_pairs24.json', encoding='utf-8'))
oldpairs = {tuple(sorted([x['A_doc'], x['B_doc']])) for x in old}
olddocs = {x['A_doc'] for x in old} | {x['B_doc'] for x in old}
yes = [by[p] for p, v in rel['results'].items()
       if v.get('related') and tuple(sorted([by[p]['A_doc'], by[p]['B_doc']])) not in oldpairs]
print('remaining relation-yes', len(yes))
SEED = 20261231
N = 36
rng = random.Random(SEED)
order = yes[:]; rng.shuffle(order)
used = set(); chosen = []
for x in order:
    if x['A_doc'] in used or x['B_doc'] in used:
        continue
    chosen.append(x); used.update([x['A_doc'], x['B_doc']])
    if len(chosen) == N:
        break
if len(chosen) < N:
    raise SystemExit(f'ABORT doc-disjoint<{N}: {len(chosen)}')
out = []
for i, x in enumerate(chosen, 1):
    a, b = docs[x['A_doc']], docs[x['B_doc']]
    out.append({'pid': f'RP{i:02d}', 'pair_id': x['pair_id'], 'A_doc': x['A_doc'], 'B_doc': x['B_doc'],
                'topic_batches': x['topic_batches'], 'cos': x['cos'], 'shared_acronyms': x['shared_acronyms'],
                'prefilter_sources': x['prefilter_sources'],
                'relation_yes_connection': rel['results'][x['pair_id']].get('connection', ''),
                'A_text': a['text'], 'B_text': b['text']})
meta = {'seed': SEED, 'n': len(out), 'doc_disjoint': True, 'docs': len(used),
        'old_pilot_pair_overlap': 0, 'old_pilot_doc_overlap': len(used & olddocs),
        'source_relation_yes_remaining_n': len(yes),
        'pairs_sha256': hashlib.sha256(json.dumps(out, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()}
json.dump(out, open('p2r3_pairs36.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(meta, open('p2r3_pairs36_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('selected', len(out), 'docs', len(used), 'old_doc_overlap', len(used & olddocs), 'sha', meta['pairs_sha256'][:16])
for x in out:
    print(x['pid'], x['pair_id'], x['A_doc'], x['B_doc'])
