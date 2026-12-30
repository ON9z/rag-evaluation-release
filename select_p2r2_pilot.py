# -*- coding: utf-8 -*-
"""Select 24 doc-disjoint P2R-2 pilot pairs from relation-yes pool (seed 20261227)."""
import json, hashlib, random
docs = {x['doc_id']: x for x in json.load(open('arxiv_public_docs.json', encoding='utf-8'))}
rel = json.load(open('p2r2_relation_results_all.json', encoding='utf-8'))
s1 = json.load(open('p2r2_relation_sample.json', encoding='utf-8'))
s2 = json.load(open('p2r2_relation_sample_expand.json', encoding='utf-8'))
by_id = {x['pair_id']: x for x in s1['pairs']}
by_id.update({x['pair_id']: x for x in s2['pairs']})
yes = sorted(pid for pid, v in rel['results'].items() if v.get('related'))
print('relation yes', len(yes), 'no', len(rel['results']) - len(yes), 'parsed', len(rel['results']))
if len(yes) < 96:
    print('ABORT: relation-yes pool <96'); raise SystemExit(2)
rng = random.Random(20261227)
order = yes[:]; rng.shuffle(order)
used = set(); chosen = []
for pid in order:
    x = by_id[pid]
    if x['A_doc'] in used or x['B_doc'] in used:
        continue
    chosen.append(x); used.update([x['A_doc'], x['B_doc']])
    if len(chosen) == 24:
        break
if len(chosen) < 24:
    print('ABORT: doc-disjoint selection <24:', len(chosen)); raise SystemExit(3)
out = []
for i, x in enumerate(chosen, 1):
    a, b = docs[x['A_doc']], docs[x['B_doc']]
    out.append({
        'pid': f'PP{i:02d}', 'pair_id': x['pair_id'], 'A_doc': x['A_doc'], 'B_doc': x['B_doc'],
        'topic_batches': x['topic_batches'], 'cos': x['cos'], 'shared_acronyms': x['shared_acronyms'],
        'prefilter_sources': x['prefilter_sources'],
        'relation_yes_reason': rel['results'][x['pair_id']].get('connection', ''),
        'A_text': a['text'], 'B_text': b['text'],
    })
meta = {'seed': 20261227, 'n': len(out), 'doc_disjoint': True,
        'relation_yes_pool_n': len(yes),
        'source_pool_sha256': s1['meta']['source_pool_sha256'],
        'pilot_pairs_sha256': hashlib.sha256(json.dumps(out, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()}
json.dump(out, open('p2r2_pilot_pairs24.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(meta, open('p2r2_pilot_pairs24_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('selected', len(out), 'docs', len(used), 'sha', meta['pilot_pairs_sha256'][:16])
for x in out:
    print(x['pid'], x['pair_id'], x['A_doc'], x['B_doc'], 'cos', x['cos'], 'conn:', x['relation_yes_reason'][:50])
