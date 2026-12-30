# -*- coding: utf-8 -*-
"""Parse + deterministic probes for P2R-11 decomposition (Hy4.1 replies)."""
import json, re, sys
from pathlib import Path
from definitions_v3 import N

bank = json.load(open('p2r10_bank.json', encoding='utf-8'))
gold = json.load(open('p2r11_gold_units.json', encoding='utf-8'))
expected = [q['pid'] for q in bank]

def extract(txt):
    blocks = re.findall(r'\[\s*\{.*?\}\s*\]', txt, flags=re.S)
    for b in reversed(blocks):
        try:
            v = json.loads(b)
            if isinstance(v, list) and v and all(k in v[0] for k in ('pid','s1','s2')):
                return v
        except Exception:
            pass
    return None

recs = {}
for f in ['p2r11_decomp_reply_1.md', 'p2r11_decomp_reply_2.md']:
    t = Path(f).read_text(encoding='utf-8')
    foots = re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)', t)
    assert foots and re.search(r'hy4\.1[\s-]*flash', foots[-1][1], re.I), (f, foots[-1:] if foots else None)
    arr = extract(t)
    assert arr, f
    for x in arr:
        pid = x.get('pid')
        assert pid not in recs, ('dup', pid)
        recs[pid] = x
assert list(recs.keys()) == expected, (list(recs.keys()), expected)
# check order in each batch / total
assert [x['pid'] for x in extract(Path('p2r11_decomp_reply_1.md').read_text(encoding='utf-8'))] == expected[:12]
assert [x['pid'] for x in extract(Path('p2r11_decomp_reply_2.md').read_text(encoding='utf-8'))] == expected[12:]

def toks(s):
    return re.findall(r'[A-Za-z0-9][A-Za-z0-9._\-/%]*', s)
def norm(t):
    return re.sub(r'[^a-z0-9]', '', t.casefold())

out = []
issues = []
for q in bank:
    x = recs[q['pid']]
    s1, s2 = str(x['s1']).strip(), str(x['s2']).strip()
    probe = {}
    for name, s in [('s1', s1), ('s2', s2)]:
        qm = [m.start() for m in re.finditer(r'[?？]', s)]
        probe[name] = {
            'len': len(s),
            'question_marks': len(qm),
            'ends_with_qmark': bool(s) and s[-1] in '?？',
            'forbidden_punct': [c for c in ['。','；',';','\n'] if c in s],
        }
    toks_q = toks(q['query']); toks_s = toks(s1) + toks(s2)
    qn = {norm(t) for t in toks_q if norm(t)}; sn = {norm(t) for t in toks_s if norm(t)}
    missing = sorted(t for t in toks_q if norm(t) and norm(t) not in sn)
    new = sorted(t for t in toks_s if norm(t) and norm(t) not in qn)
    nq, n1, n2 = N(q['query']), N(s1), N(s2)
    # 8-char literal leak hit from quote/answer
    hits = []
    for lab, txt in [('quote1', q['quote1']), ('quote2', q['quote2']), ('answer', q['answer'])]:
        nt = N(txt)
        for i in range(0, max(0, len(nt) - 7)):
            frag = nt[i:i+8]
            if frag in n1 or frag in n2:
                hits.append([lab, frag]); break
    probe.update({
        'missing_query_tokens': missing, 'new_tokens_not_in_query': new,
        's1_eq_s2': n1 == n2, 's1_eq_query': n1 == nq, 's2_eq_query': n2 == nq,
        'arxiv': ('arxiv:' in (s1+s2).lower()), 'quote_answer_8char_hits': hits,
        'soft_long': (len(s1) > 0.8*len(q['query']) or len(s2) > 0.8*len(q['query'])),
    })
    hard_bad = []
    for name in ('s1','s2'):
        p = probe[name]
        if not (p['len'] >= 4 and p['len'] <= 120 and p['question_marks'] == 1 and p['ends_with_qmark'] and not p['forbidden_punct']):
            hard_bad.append('format_' + name)
    if probe['s1_eq_s2'] or probe['s1_eq_query'] or probe['s2_eq_query'] or probe['arxiv']:
        hard_bad.append('identity_or_arxiv')
    probe['hard_bad'] = hard_bad
    if hard_bad or missing or new or hits:
        issues.append((q['pid'], hard_bad, missing, new, hits))
    out.append({'pid': q['pid'], 'query': q['query'], 's1': s1, 's2': s2, 'sid1': q['pid']+'-S1', 'sid2': q['pid']+'-S2', 'probe': probe})
json.dump(out, open('p2r11_decomp.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('parsed', len(out), 'issues', len(issues))
for it in issues: print(it)
print('hard_bad_n', sum(1 for x in out if x['probe']['hard_bad']))
