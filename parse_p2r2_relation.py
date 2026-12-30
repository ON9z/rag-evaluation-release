# -*- coding: utf-8 -*-
import json, re, pathlib, collections
OUT = pathlib.Path('.')
sample = json.load(open('p2r2_relation_sample.json', encoding='utf-8'))
by_id = {x['pair_id']: x for x in sample['pairs']}

def parse_arr(path):
    s = path.read_text(encoding='utf-8')
    # drop advisor prompt duplicate section: take last ```json block or array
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
parsed_n = 0
for i in range(1, 17):
    p = OUT / f'p2r2_relation_reply_{i}.md'
    if not p.exists():
        print('missing', i); continue
    arr = parse_arr(p)
    print(i, len(arr))
    parsed_n += len(arr)
    for x in arr:
        pid = str(x.get('pair_id') or x.get('pid') or '').strip()
        if pid in by_id:
            rel = x.get('related')
            if isinstance(rel, str):
                rel = rel.strip().lower() == 'true'
            res[pid] = {'related': bool(rel), 'connection': str(x.get('connection', '')), 'reason': str(x.get('reason', '')), 'batch': i}

missing = sorted(set(by_id) - set(res))
print('parsed', len(res), 'missing', len(missing), missing[:20])
yes = [p for p in by_id if res.get(p, {}).get('related')]
no = [p for p in by_id if p in res and not res[p]['related']]
print('yes', len(yes), 'no', len(no))
json.dump({'meta': {'parsed_n': len(res), 'missing_n': len(missing), 'missing': missing,
                    'yes_n': len(yes), 'no_n': len(no), 'source_pool_sha256': sample['meta']['source_pool_sha256']},
           'results': res}, open('p2r2_relation_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
