# -*- coding: utf-8 -*-
import json, re, pathlib
OUT = pathlib.Path('.')
s1 = json.load(open('p2r2_relation_sample.json', encoding='utf-8'))
s2 = json.load(open('p2r2_relation_sample_expand.json', encoding='utf-8'))
by_id = {x['pair_id']: x for x in s1['pairs']}
by_id.update({x['pair_id']: x for x in s2['pairs']})

def parse_arr(path):
    s = path.read_text(encoding='utf-8')
    if '## 顾问答复' in s:
        s = s.split('## 顾问答复', 1)[1]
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

res = {}
counts = []
for i in range(1, 33):
    p = OUT / f'p2r2_relation_reply_{i}.md'
    if not p.exists():
        counts.append((i, 0)); continue
    arr = parse_arr(p)
    counts.append((i, len(arr)))
    for x in arr:
        pid = str(x.get('pair_id') or '').strip()
        if pid in by_id:
            rel = x.get('related')
            if isinstance(rel, str):
                rel = rel.strip().lower() == 'true'
            res[pid] = {'related': bool(rel), 'connection': str(x.get('connection', '')),
                        'reason': str(x.get('reason', '')), 'batch': i}
missing = sorted(set(by_id) - set(res))
yes = [p for p in by_id if res.get(p, {}).get('related')]
no = [p for p in by_id if p in res and not res[p]['related']]
print('counts', counts)
print('total expected', len(by_id), 'parsed', len(res), 'missing', len(missing), 'yes', len(yes), 'no', len(no))
print('initial yes', sum(1 for p in s1['pairs'] if res.get(p['pair_id'], {}).get('related')),
      'expand yes', sum(1 for p in s2['pairs'] if res.get(p['pair_id'], {}).get('related')))
json.dump({'meta': {'expected_n': len(by_id), 'parsed_n': len(res), 'missing_n': len(missing), 'missing': missing,
                    'yes_n': len(yes), 'no_n': len(no), 'initial_n': len(s1['pairs']), 'expand_n': len(s2['pairs']),
                    'source_pool_sha256': s1['meta']['source_pool_sha256']},
           'results': res}, open('p2r2_relation_results_all.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
