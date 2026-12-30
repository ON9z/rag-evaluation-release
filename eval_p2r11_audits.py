# -*- coding: utf-8 -*-
"""Evaluate P2R-11 pre-retrieval audits (fail-closed) and save results."""
import json, re, pathlib, sys

def extract(path, key):
    t = pathlib.Path(path).read_text(encoding='utf-8')
    if '## 顾问答复' in t: t = t.split('## 顾问答复', 1)[1]
    blocks = re.findall(r'\[\s*\{.*?\}\s*\]', t, flags=re.S)
    for b in reversed(blocks):
        try:
            v = json.loads(b)
            if isinstance(v, list) and v and all(isinstance(x, dict) and key in x for x in v):
                return v
        except Exception:
            pass
    raise SystemExit('parse fail: ' + path)

def expected_ids(prompt_paths):
    ids = []
    for p in prompt_paths:
        t = pathlib.Path(p).read_text(encoding='utf-8')
        arr = None
        for b in reversed(re.findall(r'\[\s*\{.*?\}\s*\]', t, flags=re.S)):
            try:
                v = json.loads(b)
                if isinstance(v, list) and v and isinstance(v[0], dict) and ('id' in v[0] or 'pid' in v[0]):
                    arr = v; break
            except Exception:
                pass
        assert arr, p
        ids += [x['id'] if 'id' in x else x['pid'] for x in arr]
    return ids

def footer_model(path):
    t = pathlib.Path(path).read_text(encoding='utf-8')
    ms = re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)', t)
    return ms[-1][1].strip() if ms else None

def b(v):
    return v is True or (isinstance(v, str) and v.strip().lower() == 'true')

res = {'checks': {}, 'stopped': False, 'stop_reasons': []}

# ---- full-query translation audit (Hy4.1) ----
prompts = ['p2r11_audit_prompts/p2r11_trans_full_audit_prompt_1.md', 'p2r11_audit_prompts/p2r11_trans_full_audit_prompt_2.md']
replies = ['p2r11_audit_reply_trans_full_1.md', 'p2r11_audit_reply_trans_full_2.md']
exp = expected_ids(prompts); got = []
for f, p in [(r, prompts[i]) for i, r in enumerate(replies)]:
    m = footer_model(f); assert m and re.search(r'hy4\.1[\s-]*flash', m, re.I), (f, m)
    got += extract(f, 'critical_error')
assert [x['id'] for x in got] == exp and len(got) == 24, ([x['id'] for x in got], exp)
crit = []; fail = []
for x in got:
    c = b(x.get('critical_error')) or (not b(x.get('entities_ok'))) or (not b(x.get('negation_ok'))) or (not b(x.get('numbers_ok'))) or (not b(x.get('operator_relation_ok'))) or b(x.get('semantic_inversion')) or (not b(x.get('no_added_answer')))
    f = (not b(x.get('fidelity_ok'))) or (not b(x.get('no_expansion')))
    if c: crit.append(x)
    if f: fail.append(x)
res['checks']['trans_full'] = {'n': len(got), 'critical_n': len(crit), 'noncritical_fail_n': len(fail),
    'critical_ids': [x['id'] for x in crit], 'fail_ids': [x['id'] for x in fail],
    'footer_models': [footer_model(r) for r in replies]}
if crit: res['stop_reasons'].append('trans_full_critical'); res['stopped'] = True
if len(fail) >= 3: res['stop_reasons'].append('trans_full_noncritical_fail_ge3'); res['stopped'] = True

# ---- subquery translation audit (Hy4.1) ----
prompts = [f'p2r11_audit_prompts/p2r11_trans_subq_audit_prompt_{i}.md' for i in range(1, 5)]
replies = [f'p2r11_audit_reply_trans_subq_{i}.md' for i in range(1, 5)]
exp = expected_ids(prompts); got = []
for i, r in enumerate(replies):
    m = footer_model(r); assert m and re.search(r'hy4\.1[\s-]*flash', m, re.I), (r, m)
    got += extract(r, 'critical_error')
assert [x['id'] for x in got] == exp and len(got) == 48, ([x['id'] for x in got][:5], len(got))
crit = []; fail = []
for x in got:
    c = b(x.get('critical_error')) or (not b(x.get('entities_ok'))) or (not b(x.get('negation_ok'))) or (not b(x.get('numbers_ok'))) or (not b(x.get('operator_relation_ok'))) or b(x.get('semantic_inversion')) or (not b(x.get('no_added_answer')))
    f = (not b(x.get('fidelity_ok'))) or (not b(x.get('no_expansion')))
    if c: crit.append(x)
    if f: fail.append(x)
res['checks']['trans_subq'] = {'n': len(got), 'critical_n': len(crit), 'noncritical_fail_n': len(fail),
    'critical_ids': [x['id'] for x in crit], 'fail_ids': [x['id'] for x in fail],
    'footer_models': [footer_model(r) for r in replies]}
if crit: res['stop_reasons'].append('trans_subq_critical'); res['stopped'] = True
if len(fail) >= 3: res['stop_reasons'].append('trans_subq_noncritical_fail_ge3'); res['stopped'] = True

# ---- decomp fidelity audit (DeepSeek, no gold) ----
prompts = ['p2r11_audit_prompts/p2r11_decomp_fidelity_audit_prompt_1.md', 'p2r11_audit_prompts/p2r11_decomp_fidelity_audit_prompt_2.md']
replies = ['p2r11_audit_reply_p2r11_decomp_fidelity_audit_prompt_1.md', 'p2r11_audit_reply_p2r11_decomp_fidelity_audit_prompt_2.md']
exp = expected_ids(prompts); got = []
for r in replies:
    got += extract(r, 'faithful_split')
assert [x['pid'] for x in got] == exp and len(got) == 24
crit = []; fail = []
for x in got:
    c = (b(x.get('critical_error')) or (not b(x.get('entities_ok'))) or (not b(x.get('numbers_ok'))) or
         (not b(x.get('negation_ok'))) or (not b(x.get('operator_relation_ok'))) or b(x.get('side_inversion')) or
         b(x.get('query_subquery_inversion')) or (not b(x.get('comparison_relation_preserved'))) or
         b(x.get('resolved_generic')) or bool(x.get('added_entities')) or b(x.get('added_facts_or_external_knowledge')) or
         (x.get('order_matches_mention') is False))
    f = ((not b(x.get('pass'))) or (not b(x.get('faithful_split'))) or (not b(x.get('complementary_cover'))) or
         bool(x.get('omitted_constraint')) or bool(x.get('added_constraints')) or b(x.get('near_duplicate')))
    if c: crit.append(x)
    if f: fail.append(x)
res['checks']['decomp_fidelity'] = {'n': len(got), 'critical_n': len(crit), 'noncritical_fail_n': len(fail),
    'critical_ids': [x['pid'] for x in crit], 'fail_ids': [x['pid'] for x in fail],
    'model_family': 'DeepSeek v4 flash (via _ask_advisor other)'}
if crit: res['stop_reasons'].append('decomp_fidelity_critical'); res['stopped'] = True
if len(fail) >= 3: res['stop_reasons'].append('decomp_fidelity_noncritical_fail_ge3'); res['stopped'] = True

# ---- decomp leakage audit (DeepSeek, gold only for Stop) ----
prompts = ['p2r11_audit_prompts/p2r11_decomp_leak_audit_prompt_1.md', 'p2r11_audit_prompts/p2r11_decomp_leak_audit_prompt_2.md']
replies = ['p2r11_audit_reply_p2r11_decomp_leak_audit_prompt_1.md', 'p2r11_audit_reply_p2r11_decomp_leak_audit_prompt_2.md']
exp = expected_ids(prompts); got = []
for r in replies:
    got += extract(r, 'answer_leak')
assert [x['pid'] for x in got] == exp and len(got) == 24
leak = [x for x in got if b(x.get('answer_leak')) or b(x.get('quote_leak')) or b(x.get('critical_error'))]
res['checks']['decomp_leakage'] = {'n': len(got), 'leak_n': len(leak), 'leak_ids': [x['pid'] for x in leak],
    'model_family': 'DeepSeek v4 flash (via _ask_advisor other)'}
if leak: res['stop_reasons'].append('decomp_leakage'); res['stopped'] = True

# deterministic 8-char flags from parse_p2r11_decomp (not automatically leaks; audit says none)
dec = json.load(open('p2r11_decomp.json', encoding='utf-8'))
flags = {x['pid']: x['probe']['quote_answer_8char_hits'] for x in dec if x['probe']['quote_answer_8char_hits']}
res['checks']['decomp_det_8char_flags'] = {'n_flagged': len(flags), 'flagged': flags, 'audit_leak_ids': [x['pid'] for x in leak]}
res['checks']['decomp_probe_hard_bad'] = [x['pid'] for x in dec if x['probe']['hard_bad']]
if res['checks']['decomp_probe_hard_bad']:
    res['stop_reasons'].append('decomp_probe_hard_bad'); res['stopped'] = True

res['thresholds'] = {'trans_full_critical_any_stop': True, 'trans_subq_critical_any_stop': True,
    'decomp_critical_any_stop': True, 'decomp_leak_any_stop': True,
    'noncritical_fail_ge3_stop': {'trans_full': '3/24', 'trans_subq': '3/48', 'decomp_fidelity': '3/24'}}
res['roles'] = {'DeepSeek': 'bank author + translator + decomp fidelity/leakage auditor (weak fidelity check; no gold)',
                'Hy4.1': 'bank clean-gate + decomp generator + translation auditor (cross-family guardrail; not independent human)',
                'human_blind': False, 'human_certified': False}
json.dump(res, open('p2r11_audit_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps(res, ensure_ascii=False, indent=2))
if res['stopped']:
    sys.exit(2)
