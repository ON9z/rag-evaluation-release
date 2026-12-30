# -*- coding: utf-8 -*-
"""P2R-6 held-out attempt batch: 40 pairs from remaining relation-yes (pair-level held-out), doc cap<=2."""
import json, random, hashlib
docs = {x['doc_id']: x for x in json.load(open('arxiv_public_docs.json', encoding='utf-8'))}
rel = json.load(open('p2r2_relation_results_all.json', encoding='utf-8'))
s1 = json.load(open('p2r2_relation_sample.json', encoding='utf-8'))['pairs']
s2 = json.load(open('p2r2_relation_sample_expand.json', encoding='utf-8'))['pairs']
by = {x['pair_id']: x for x in s1 + s2}
used = set()
for f in ['p2r2_pilot_pairs24.json', 'p2r3_pairs36.json']:
    for x in json.load(open(f, encoding='utf-8')):
        used.add(tuple(sorted([x['A_doc'], x['B_doc']])))
fin = json.load(open('p2r3_final24.json', encoding='utf-8'))
findocs = {x['A_doc'] for x in fin} | {x['B_doc'] for x in fin}
yes = [by[p] for p, v in rel['results'].items() if v.get('related') and tuple(sorted([by[p]['A_doc'], by[p]['B_doc']])) not in used]
SEED = 20261234; N = 40
rng = random.Random(SEED); order = yes[:]; rng.shuffle(order)
chosen = []; cnt = {}
for x in order:
    if len(chosen) >= N: break
    if cnt.get(x['A_doc'], 0) >= 2 or cnt.get(x['B_doc'], 0) >= 2:
        continue
    chosen.append(x); cnt[x['A_doc']] = cnt.get(x['A_doc'], 0) + 1; cnt[x['B_doc']] = cnt.get(x['B_doc'], 0) + 1
if len(chosen) < N:
    raise SystemExit(f'ABORT chosen<{N}: {len(chosen)}')
out = []
for i, x in enumerate(chosen):
    pid = f'RP{37 + i:02d}'
    a, b = docs[x['A_doc']], docs[x['B_doc']]
    out.append({'pid': pid, 'pair_id': x['pair_id'], 'A_doc': x['A_doc'], 'B_doc': x['B_doc'],
                'topic_batches': x['topic_batches'], 'cos': x['cos'], 'shared_acronyms': x['shared_acronyms'],
                'relation_yes_connection': rel['results'][x['pair_id']].get('connection', ''),
                'A_text': a['text'], 'B_text': b['text']})
docs_used = {x['A_doc'] for x in out} | {x['B_doc'] for x in out}
meta = {'seed': SEED, 'n': len(out), 'pid_range': [out[0]['pid'], out[-1]['pid']],
        'doc_cap': 2, 'max_doc_use': max(cnt.values()), 'docs': len(docs_used),
        'final24_doc_overlap': len(docs_used & findocs),
        'remaining_relation_yes_n': len(yes), 'pair_overlap_with_prior': 0,
        'pairs_sha256': hashlib.sha256(json.dumps(out, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()}
json.dump(out, open('p2r6_pairs40.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(meta, open('p2r6_pairs40_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('selected', len(out), meta)
print(out[0]['pid'], out[0]['A_doc'], out[-1]['pid'], out[-1]['B_doc'])
