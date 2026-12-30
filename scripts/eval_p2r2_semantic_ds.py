# -*- coding: utf-8 -*-
import json, re, pathlib, glob
val = json.load(open('p2r2_pilot_validation.json', encoding='utf-8'))
ids = [x['pid'] for x in val['valid']]
hy = json.load(open('p2r2_semantic_audit_results.json', encoding='utf-8'))['items']

def b(v):
    if isinstance(v, bool): return v
    if isinstance(v, str): return v.strip().lower() == 'true'
    return bool(v)

res = {}
for f in sorted(glob.glob('p2r2_semantic_ds_reply_*.md')):
    s = pathlib.Path(f).read_text(encoding='utf-8', errors='replace')
    if '## 顾问答复' in s: s = s.split('## 顾问答复', 1)[1]
    cands = re.findall(r'```(?:json)?\s*(\[.*?\])\s*```', s, flags=re.S) + re.findall(r'\[\s*\{.*?\}\s*\]', s, flags=re.S)
    arr = []
    for x in reversed(cands):
        try:
            v = json.loads(x)
            if isinstance(v, list) and v and isinstance(v[0], dict) and 'pid' in v[0]:
                arr = v; break
        except Exception: pass
    print(f, 'parsed', len(arr))
    for x in arr:
        pid = str(x.get('pid', '')).strip()
        if pid in ids:
            res[pid] = {'natural': b(x.get('natural')), 'one_question': b(x.get('one_question')),
                        'mechanical_parallel': b(x.get('mechanical_parallel')),
                        'text1_only_can_answer': b(x.get('text1_only_can_answer')),
                        'text2_only_can_answer': b(x.get('text2_only_can_answer')),
                        'other_text_role': str(x.get('other_text_role', '')),
                        'both_required': b(x.get('both_required')),
                        'leakage': b(x.get('leakage')), 'leakage_type': str(x.get('leakage_type', '')),
                        'reason': str(x.get('reason', '')), 'source': f}
missing = [p for p in ids if p not in res]
print('parsed', len(res), 'missing', missing)
if res:
    print('natural', sum(v['natural'] for v in res.values()), 'one_q', sum(v['one_question'] for v in res.values()),
          'both', sum(v['both_required'] for v in res.values()), 'leak', sum(v['leakage'] for v in res.values()),
          'mech', sum(v['mechanical_parallel'] for v in res.values()))
    print('both_false', [p for p in res if not res[p]['both_required']])
    print('leak_true', [p for p in res if res[p]['leakage']])
    disagree = [p for p in res if p in hy and (res[p]['both_required'] != hy[p]['both_required'] or res[p]['leakage'] != hy[p]['leakage'])]
    print('disagree with Hy4.1', disagree)
json.dump({'n': len(res), 'missing': missing, 'items': res}, open('p2r2_semantic_ds_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
