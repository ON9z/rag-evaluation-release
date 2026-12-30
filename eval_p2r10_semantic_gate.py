# -*- coding: utf-8 -*-
"""P2R-3 two-denominator gate: attempt batch N=36 -> deterministic valid -> independent audit -> first 24 clean final set."""
import json, pathlib, re, glob
val = json.load(open('p2r10_pilot_validation.json', encoding='utf-8'))
valid = val['valid']; valid_ids = [x['pid'] for x in valid]
res = {}

def b(v):
    if isinstance(v, bool): return v
    if isinstance(v, str): return v.strip().lower() == 'true'
    return bool(v)

files = sorted(f for f in glob.glob('p2r10_semantic_reply_*.md') if re.fullmatch(r'p2r10_semantic_reply_\d+\.md', pathlib.Path(f).name))
assert len(files) == 9, files
for f in files:
    s = pathlib.Path(f).read_text(encoding='utf-8', errors='replace')
    # model provenance gate: only genuine Hy4.1 flash replies are admissible
    foots = re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)', s)
    assert foots, f
    label = foots[-1][1].strip()
    assert re.search(r'hy4\.1[\s-]*flash', label, re.I), (f, label)
    assert 'minimax' not in label.lower() and '均衡' not in label, (f, label)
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
                'natural': b(x.get('natural')), 'one_question': b(x.get('one_question')),
                'mechanical_parallel': b(x.get('mechanical_parallel')),
                'text1_only_can_answer': b(x.get('text1_only_can_answer')),
                'text2_only_can_answer': b(x.get('text2_only_can_answer')),
                'other_text_role': str(x.get('other_text_role', '')),
                'both_required': b(x.get('both_required')),
                'leakage': b(x.get('leakage')),
                'leakage_type': str(x.get('leakage_type', '')),
                'leakage_evidence': str(x.get('leakage_evidence', '')),
                'reason': str(x.get('reason', '')), 'source': f,
            }
missing = [p for p in valid_ids if p not in res]
clean = []
for p in valid_ids:
    x = res.get(p)
    if not x: continue
    ok = (x['natural'] and x['one_question'] and not x['mechanical_parallel']
          and not x['text1_only_can_answer'] and not x['text2_only_can_answer']
          and x['other_text_role'] == 'required_fact' and x['both_required'] and not x['leakage'])
    if ok: clean.append(p)
clean = sorted(clean)  # deterministic attempt order RP01..RP36
final = clean[:24]
reason_bad = {p: [] for p in valid_ids}
for p in valid_ids:
    x = res.get(p, {})
    if not res.get(p): continue
    if not x['natural']: reason_bad[p].append('not_natural')
    if not x['one_question']: reason_bad[p].append('not_one_question')
    if x['mechanical_parallel']: reason_bad[p].append('mechanical')
    if x['text1_only_can_answer']: reason_bad[p].append('text1_only')
    if x['text2_only_can_answer']: reason_bad[p].append('text2_only')
    if x['other_text_role'] != 'required_fact': reason_bad[p].append('role_' + x['other_text_role'])
    if not x['both_required']: reason_bad[p].append('both_false')
    if x['leakage']: reason_bad[p].append('leakage_' + x['leakage_type'])
gate = {
    'attempt_n': val['n_candidates'], 'attempt_valid_det_n': len(valid_ids),
    'attempt_invalid_det_n': val['invalid_n'], 'attempt_invalid_rate_pct': val['invalid_rate_pct'],
    'attempt_unusable_author_n': val['unusable_n'],
    'audit_expected_n': len(valid_ids), 'audit_completed_n': len(res), 'audit_missing': missing,
    'audit_completion_100pct': len(missing) == 0 and len(valid_ids) > 0,
    'clean_n': len(clean), 'clean_ids': clean,
    'final_set_n': len(final), 'final_set_ids': final,
    'final_set_complete': len(final) == 24,
    'unclean_valid': {p: reason_bad[p] for p in valid_ids if p in res and reason_bad[p]},
    'final_natural_ok': all(res[p]['natural'] for p in final),
    'final_one_question_ok': all(res[p]['one_question'] for p in final),
    'final_hard_clean': all(not reason_bad[p] for p in final),
}
gate['pilot_gate_pass'] = bool(gate['audit_completion_100pct'] and gate['final_set_complete']
                               and gate['final_natural_ok'] and gate['final_one_question_ok']
                               and gate['final_hard_clean'])
print(json.dumps(gate, ensure_ascii=False, indent=2))
out = {'gate': gate, 'items': res, 'missing': missing}
json.dump(out, open('p2r10_semantic_audit_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
byv = {x['pid']: x for x in valid}
json.dump([{**byv[p], 'audit': res[p]} for p in final], open('p2r10_bank.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
