# -*- coding: utf-8 -*-
"""Parse independent semantic audit replies and compute P2R-2 pilot gate."""
import json, pathlib, re, glob
OUT = pathlib.Path('.')
val = json.load(open('p2r2_pilot_validation.json', encoding='utf-8'))
valid = val['valid']; valid_ids = [x['pid'] for x in valid]
res = {}

def b(v):
    if isinstance(v, bool): return v
    if isinstance(v, str): return v.strip().lower() == 'true'
    return bool(v)

for f in sorted(glob.glob('p2r2_semantic_reply_*.md')):
    s = pathlib.Path(f).read_text(encoding='utf-8', errors='replace')
    blocks = re.findall(r'```(?:json)?\s*(\[.*?\])\s*```', s, flags=re.S)
    cands = blocks + re.findall(r'\[\s*\{.*?\}\s*\]', s, flags=re.S)
    arr = []
    for x in reversed(cands):
        try:
            v = json.loads(x)
            if isinstance(v, list) and v and isinstance(v[0], dict) and 'pid' in v[0]:
                arr = v; break
        except Exception:
            pass
    print(f, 'parsed', len(arr))
    for x in arr:
        pid = str(x.get('pid') or '').strip()
        if pid in valid_ids:
            res[pid] = {
                'natural': b(x.get('natural')),
                'one_question': b(x.get('one_question')),
                'mechanical_parallel': b(x.get('mechanical_parallel')),
                'text1_only_can_answer': b(x.get('text1_only_can_answer')),
                'text2_only_can_answer': b(x.get('text2_only_can_answer')),
                'other_text_role': str(x.get('other_text_role', '')),
                'both_required': b(x.get('both_required')),
                'leakage': b(x.get('leakage')),
                'leakage_type': str(x.get('leakage_type', '')),
                'leakage_evidence': str(x.get('leakage_evidence', '')),
                'reason': str(x.get('reason', '')),
                'source': f,
            }
missing = [p for p in valid_ids if p not in res]
n = len(valid_ids)
cnt = lambda k: sum(1 for x in res.values() if x.get(k))
leak_ids = [p for p in valid_ids if p in res and res[p]['leakage']]
both_false = [p for p in valid_ids if p in res and not res[p]['both_required']]
mech_ids = [p for p in valid_ids if p in res and res[p]['mechanical_parallel']]
single_ids = [p for p in valid_ids if p in res and (res[p]['text1_only_can_answer'] or res[p]['text2_only_can_answer'])]
role_bad = [p for p in valid_ids if p in res and res[p]['other_text_role'] != 'required_fact']
nat_bad = [p for p in valid_ids if p in res and not res[p]['natural']]
one_bad = [p for p in valid_ids if p in res and not res[p]['one_question']]
gate = {
    'n_candidates': val['n_candidates'],
    'valid_n': n, 'invalid_n': val['invalid_n'], 'unusable_n': val.get('unusable_n', 0),
    'audit_expected_n': n, 'audit_completed_n': len(res), 'audit_missing': missing,
    'audit_completion_100pct': len(missing) == 0 and n > 0,
    'natural_true_n': cnt('natural'), 'one_question_true_n': cnt('one_question'),
    'both_required_true_n': cnt('both_required'), 'leakage_true_n': cnt('leakage'),
    'mechanical_parallel_true_n': cnt('mechanical_parallel'),
    'single_doc_sufficient_n': len(single_ids),
    'ids_leakage': leak_ids, 'ids_both_required_false': both_false,
    'ids_mechanical_parallel': mech_ids, 'ids_single_doc_sufficient': single_ids,
    'ids_role_not_required_fact': role_bad,
    'ids_not_natural': nat_bad, 'ids_not_one_question': one_bad,
}
gate['gate_usable_ge22'] = n >= 22
gate['gate_invalid_le2'] = val['invalid_n'] <= 2
gate['gate_natural_ge22'] = cnt('natural') >= 22
gate['gate_one_question_ge22'] = cnt('one_question') >= 22
gate['gate_both_required_ge22'] = cnt('both_required') >= 22
gate['gate_leakage_zero'] = cnt('leakage') == 0 and len(res) == n
gate['hard_veto_any_single_doc_or_mech'] = (len(single_ids) + len(mech_ids) + len(role_bad)) > 0
gate['hard_veto_any_leakage'] = len(leak_ids) > 0
gate['hard_veto_any_both_false'] = len(both_false) > 0
gate['pilot_gate_pass'] = all(gate[k] for k in ['gate_usable_ge22', 'gate_invalid_le2', 'gate_natural_ge22',
                                                  'gate_one_question_ge22', 'gate_both_required_ge22', 'gate_leakage_zero',
                                                  'audit_completion_100pct']) and not (
    gate['hard_veto_any_single_doc_or_mech'] or gate['hard_veto_any_leakage'] or gate['hard_veto_any_both_false'])
print(json.dumps(gate, ensure_ascii=False, indent=2))
json.dump({'gate': gate, 'items': res, 'missing': missing}, open('p2r2_semantic_audit_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
