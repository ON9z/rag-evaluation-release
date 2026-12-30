# -*- coding: utf-8 -*-
"""Parse P2R-6B relation judge (394 outside-final24 unjudged pairs) and sample attempt 40."""
import json, re, pathlib, random, hashlib
OUT = pathlib.Path('.')
pool = json.load(open('p2r2_candidate_pool.json', encoding='utf-8'))['pairs']
rel_old = json.load(open('p2r2_relation_results_all.json', encoding='utf-8'))['results']
docs = {x['doc_id']: x for x in json.load(open('arxiv_public_docs.json', encoding='utf-8'))}
fin = json.load(open('p2r3_final24.json', encoding='utf-8'))
findocs = {x['A_doc'] for x in fin} | {x['B_doc'] for x in fin}
unjudged = sorted([x for x in pool if x['pair_id'] not in rel_old and x['A_doc'] not in findocs and x['B_doc'] not in findocs], key=lambda x: x['pair_id'])
by = {x['pair_id']: x for x in unjudged}

def parse_arr(path):
    s = path.read_text(encoding='utf-8')
    if '## 顾问答复' in s: s = s.split('## 顾问答复', 1)[1]
    blocks = re.findall(r'```(?:json)?\s*(\[.*?\])\s*```', s, flags=re.S)
    cands = blocks + re.findall(r'\[\s*\{.*?\}\s*\]', s, flags=re.S)
    for b in reversed(cands):
        try:
            v = json.loads(b)
            if isinstance(v, list) and v and isinstance(v[0], dict) and 'pair_id' in v[0]:
                return v
        except Exception:
            pass
    return []

res = {}; counts = []
for i in range(1, 28):
    p = OUT / f'p2r6b_relation_reply_{i}.md'
    if not p.exists(): counts.append((i, 0)); continue
    arr = parse_arr(p); counts.append((i, len(arr)))
    for x in arr:
        pid = str(x.get('pair_id') or '').strip()
        if pid in by:
            rel = x.get('related')
            if isinstance(rel, str): rel = rel.strip().lower() == 'true'
            res[pid] = {'related': bool(rel), 'connection': str(x.get('connection', '')), 'reason': str(x.get('reason', ''))}
missing = sorted(set(by) - set(res))
yes = sorted([by[p] for p, v in res.items() if v.get('related')], key=lambda x: x['pair_id'])
print('counts', counts)
print('expected', len(by), 'parsed', len(res), 'missing', len(missing), 'yes', len(yes))
json.dump({'meta': {'expected_n': len(by), 'parsed_n': len(res), 'missing_n': len(missing), 'missing': missing,
                    'yes_n': len(yes), 'input_ids_sha256': hashlib.sha256('\n'.join(by).encode()).hexdigest()},
           'results': res}, open('p2r6b_relation_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if len(missing) > 0:
    raise SystemExit('missing relation results; retry missing batches before sampling')
if len(yes) < 40:
    raise SystemExit(f'ABORT relation-yes <40: {len(yes)}')

SEED = 20261237
def sample_cap(cap, N=40):
    rng = random.Random(SEED); order = yes[:]; rng.shuffle(order)
    used = {}; chosen = []
    for x in order:
        if len(chosen) >= N: break
        if used.get(x['A_doc'], 0) >= cap or used.get(x['B_doc'], 0) >= cap: continue
        chosen.append(x); used[x['A_doc']] = used.get(x['A_doc'], 0) + 1; used[x['B_doc']] = used.get(x['B_doc'], 0) + 1
    return chosen, used

chosen, used = sample_cap(2)
cap_used = 2
if len(chosen) < 40:
    chosen, used = sample_cap(3); cap_used = 3
if len(chosen) < 40:
    raise SystemExit(f'ABORT doc cap3 <40: {len(chosen)}')
out = []
for i, x in enumerate(chosen, 1):
    a, b = docs[x['A_doc']], docs[x['B_doc']]
    out.append({'pid': f'HP{i:02d}', 'pair_id': x['pair_id'], 'A_doc': x['A_doc'], 'B_doc': x['B_doc'],
                'topic_batches': x['topic_batches'], 'cos': x['cos'], 'shared_acronyms': x['shared_acronyms'],
                'relation_yes_connection': res[x['pair_id']]['connection'],
                'A_text': a['text'], 'B_text': b['text']})
docs_used = {x['A_doc'] for x in out} | {x['B_doc'] for x in out}
meta = {'seed_relation': 20261236, 'seed_sample': SEED, 'n': len(out), 'doc_cap_used': cap_used,
        'max_doc_use': max(used.values()), 'docs': len(docs_used),
        'final24_doc_overlap': len(docs_used & findocs), 'relation_yes_total': len(yes),
        'pairs_sha256': hashlib.sha256(json.dumps(out, sort_keys=True, ensure_ascii=False).encode()).hexdigest()}
json.dump(out, open('p2r6b_pairs40.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(meta, open('p2r6b_pairs40_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('selected', len(out), meta)
