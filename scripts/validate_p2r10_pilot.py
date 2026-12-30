# -*- coding: utf-8 -*-
"""Validate P2R-3 author outputs (prompt v4.1) deterministically.
v4.1 fixes: quote N20-80 & raw<=100 + chunk binding; entity-aware masking (title head + identifier tokens);
masked LCS<=15 vs body and quotes + >=4 token run fail; title-only/boilerplate hard fail.
"""
import json, pathlib, re, sqlite3
from definitions_v3 import N

OUT = pathlib.Path('.')
pairs = {p['pid']: p for p in json.loads((OUT / 'p2r10_pairs40.json').read_text(encoding='utf-8'))}
_fin = json.loads((OUT / 'p2r3_final24.json').read_text(encoding='utf-8'))
_fin_q = {N(x['query']) for x in _fin}
_fin_quotes = {N(x['quote1']) for x in _fin} | {N(x['quote2']) for x in _fin}
con = sqlite3.connect('rag_p2_arxiv_ext_bge_b.db')
rows = con.execute('select id,doc_id,text from chunks').fetchall()
con.close()
chunks = [(i - 1, d, t, N(t)) for i, d, t in rows]
KEYS = {'pid', 'usable', 'query', 'answer', 'quote1', 'quote2', 'note'}


def parse(fn):
    s = (OUT / fn).read_text(encoding='utf-8')
    if '## 顾问答复' in s:
        s = s.split('## 顾问答复', 1)[1]
    blocks = re.findall(r'```(?:json)?\s*(\[.*?\])\s*```', s, flags=re.S)
    cands = blocks + re.findall(r'\[\s*\{.*?\}\s*\]', s, flags=re.S)
    for b in reversed(cands):
        try:
            v = json.loads(b)
            if isinstance(v, list) and v and isinstance(v[0], dict) and 'pid' in v[0]:
                return v
        except Exception:
            pass
    return []


def lcs(a, b):
    a = N(a); b = N(b); m = 0
    for i in range(len(a)):
        for j in range(i + m + 1, len(a) + 1):
            if a[i:j] in b:
                m = j - i
            else:
                break
    return m


def title_head(text):
    line = text.split('\n', 1)[0].strip()
    for sep in [':', '：']:
        if sep in line:
            return line.split(sep, 1)[0].strip()
    return line


def mask_query(q, t1, t2):
    """Mask title-head proper names and identifier tokens present in sources; return (masked_N, spans)."""
    nq = N(q)
    spans = []
    # 1) title heads
    for t in (t1, t2):
        th = title_head(t)
        nth = N(th)
        if len(nth) >= 4 and nth in nq:
            spans.append(th)
    # 2) identifier tokens in raw query that appear in sources
    st = N(t1) + ' ' + N(t2)
    for tok in re.findall(r'[A-Za-z][A-Za-z0-9]*(?:[-_][A-Za-z0-9]+)*', q):
        ntok = N(tok)
        if len(ntok) >= 4 and (any(c.isupper() for c in tok) or '-' in tok or '_' in tok or any(c.isdigit() for c in tok)) and ntok in st:
            spans.append(tok)
    # 2b) short Latin technical phrases (<=3 tokens) that appear in sources (method/descriptor names)
    for m in re.finditer(r'[A-Za-z][A-Za-z0-9\-\.]*(?:\s+[A-Za-z][A-Za-z0-9\-\.]*){0,2}', q):
        phrase = m.group(0).strip(); nph = N(phrase)
        if len(nph) >= 4 and nph in st: spans.append(phrase)
    # unique longest first, cap total masked <=25% of N(q)
    spans = sorted(set(spans), key=lambda x: len(N(x)), reverse=True)
    used = set(); kept = []
    for s in spans:
        ns = N(s)
        if ns in used: continue
        if ns in nq and len(N(s)) <= 40:
            kept.append(s); used.add(ns)
    m = nq
    for s in kept:
        ns = N(s)
        if ns:
            m = m.replace(ns, '§')
    return m, kept


def max_token_run(q, t, spans=None):
    toks = re.findall(r'[A-Za-z][A-Za-z0-9\-\.]*', q)
    if spans:
        spn = [N(x) for x in spans]
        toks = [x for x in toks if not any(N(x) in z or z in N(x) for z in spn)]
    nt = N(t)
    best = 0
    for i in range(len(toks)):
        for j in range(i + best + 1, len(toks) + 1):
            s = ''.join(x.lower() for x in toks[i:j])
            if s in nt:
                best = j - i
            else:
                break
    return best


# same question-form regexes as v4
CUE = r'(?:为什么|为何|如何|怎样|怎么|什么|哪(?:些|个|种|一)?|是否|能否|可否|多少|几|谁|何时|何处)'
PAR = r'(?:另外|此外|同时|并且|并|以及|再者|其次|and)'
CONN_TWO_Q = re.compile(rf'{CUE}[^。！？?；;\n]{{0,60}}{PAR}[^。！？?；;\n]{{0,80}}{CUE}', re.I)
PREMISE = re.compile(r'既然|鉴于|由于|在[^，。；?？]{0,40}背景下|当[^，。；?？]{0,40}时|面对[^，。；?？]{0,40}[，,]')
ENUM = re.compile(r'(?:^|[\s，。；：、])(?:[1-9]|[一二三四五六七八九十])[、.．)）]|(?:第一|第二|首先|其次|最后|一方面|另一方面)[，,：:]')
NUM = re.compile(r'(?<![A-Za-z0-9])\d+(?:\.\d+)?%?(?![A-Za-z0-9])')
LABEL = re.compile(
    r'HQ\d{2}|RP\d{2}|PP\d{2}|P2R2C\d{4}|AR\d{3}|B\d{3}|'
    r'文本\s*[12一二]|文段\s*[12一二]|材料\s*[12一二]|论文\s*[12一二]|摘要\s*[12一二]|'
    r'第[一二12](?:篇|段|部分)|[AB]\s*(?:篇|文|段|文本)|doc\s*[12]|source\s*[12]|'
    r'上述(?:文本|材料|摘要|论文|原文)|该摘要|原文中|本文中|文中'
)

items = {}
parse_issues = []
for i in [1, 2, 3, 4, 5]:
    if not (OUT / f'p2r10_author_reply_{i}.md').exists():
        print('batch', i, 'missing'); continue
    arr = parse(f'p2r10_author_reply_{i}.md')
    print('batch', i, 'parsed', len(arr))
    for x in arr:
        pid = str(x.get('pid') or x.get('id') or '').strip()
        if pid not in pairs:
            parse_issues.append(f'unknown_pid:{pid}'); continue
        if pid in items:
            parse_issues.append(f'duplicate_pid:{pid}'); continue
        items[pid] = x

valid, invalid, unusable = [], [], []
for pid, p in pairs.items():
    x = items.get(pid)
    if not x:
        invalid.append((pid, 'missing')); continue
    ok = True; reasons = []; flags = []
    if set(x.keys()) != KEYS:
        ok = False; reasons.append('schema_keys:' + ','.join(sorted(set(x.keys()) ^ KEYS)))
    usable = x.get('usable')
    if not isinstance(usable, bool):
        ok = False; reasons.append('usable_not_bool')
    for k in ['pid', 'query', 'answer', 'quote1', 'quote2', 'note']:
        if not isinstance(x.get(k), str):
            ok = False; reasons.append(f'type_{k}')
    if not ok:
        invalid.append((pid, ','.join(reasons))); continue
    if usable is False:
        if x['query'] or x['answer'] or x['quote1'] or x['quote2'] or not x['note']:
            invalid.append((pid, 'unusable_schema')); continue
        unusable.append((pid, x['note'][:120])); continue
    if x['note'] != '':
        ok = False; reasons.append('note_nonempty_on_usable')
    q, ans, q1, q2 = x['query'].strip(), x['answer'].strip(), x['quote1'].strip(), x['quote2'].strip()
    t1, t2 = p['A_text'], p['B_text']
    n1, n2, nq = N(q1), N(q2), N(q)
    if not q: ok = False; reasons.append('empty_q')
    if not ans: ok = False; reasons.append('empty_answer')
    if q and ans == q: ok = False; reasons.append('answer_eq_query')
    if not n1 or n1 not in N(t1): ok = False; reasons.append('quote1_mismatch')
    if not n2 or n2 not in N(t2): ok = False; reasons.append('quote2_mismatch')
    if n1 and n1 in N(t2): flags.append('quote1_also_in_text2')
    if n2 and n2 in N(t1): flags.append('quote2_also_in_text1')
    if not (20 <= len(n1) <= 80): ok = False; reasons.append(f'len1={len(n1)}')
    if not (20 <= len(n2) <= 80): ok = False; reasons.append(f'len2={len(n2)}')
    if len(q1) > 100 or len(q2) > 100: ok = False; reasons.append(f'rawlen={len(q1)},{len(q2)}')
    th1 = N(title_head(t1)); th2 = N(title_head(t2))
    if n1 and th1 and len(th1) >= 4 and n1 in th1: ok = False; reasons.append('quote1_title_only')
    if n2 and th2 and len(th2) >= 4 and n2 in th2: ok = False; reasons.append('quote2_title_only')
    if n1 and n2 and (n1 in n2 or n2 in n1): ok = False; reasons.append('quotes_overlap')
    if re.search(r'https?://|code available|github|zenodo', q1 + ' ' + q2, re.I):
        ok = False; reasons.append('quote_boilerplate')
    if LABEL.search(q): ok = False; reasons.append('label')
    if re.search(r'(?:这|该|上述|前述)(?:两|二)(?:种|类|项|套|篇)', q): ok = False; reasons.append('generic_reference')
    nqmarks = q.count('？') + q.count('?')
    if nqmarks != 1: ok = False; reasons.append(f'question_marks={nqmarks}')
    if q and q.rstrip()[-1] not in '?？': ok = False; reasons.append('qmark_not_last')
    if re.search(r'[。！!；;\n]', q): ok = False; reasons.append('multi_sentence_punct')
    if ENUM.search(q): ok = False; reasons.append('enumeration')
    if CONN_TWO_Q.search(q): ok = False; reasons.append('conn_two_q')
    if PREMISE.search(q): flags.append('premise_bridge_suspect')
    if len(re.findall(CUE, q)) >= 2: flags.append('multi_interrogative_suspect')
    if n1 and n1 in nq: ok = False; reasons.append('q_contains_q1')
    if n2 and n2 in nq: ok = False; reasons.append('q_contains_q2')
    if nq and N(ans) in nq: ok = False; reasons.append('q_contains_answer')
    # v4.1 entity-aware LCS / token-run
    mq, spans = mask_query(q, t1, t2)
    b1 = t1.split('\n', 1)[1] if '\n' in t1 else t1
    b2 = t2.split('\n', 1)[1] if '\n' in t2 else t2
    raw_mx = max(lcs(q, t1), lcs(q, t2))
    mlcs = max(lcs(mq, b1), lcs(mq, b2), lcs(mq, q1), lcs(mq, q2))
    if mlcs > 15: ok = False; reasons.append(f'mlcs={mlcs}')
    trun = max(max_token_run(q, t1, spans), max_token_run(q, t2, spans), max_token_run(q, q1, spans), max_token_run(q, q2, spans))
    if trun >= 4: ok = False; reasons.append(f'token_run={trun}')
    nums_q = set(NUM.findall(q)); nums_q1 = set(NUM.findall(q1)); nums_q2 = set(NUM.findall(q2))
    if nums_q and (nums_q & (nums_q1 | nums_q2)):
        flags.append('numeric_leak_suspect:' + ','.join(sorted(nums_q & (nums_q1 | nums_q2))))
    if p['A_doc'] == p['B_doc']: ok = False; reasons.append('same_doc')
    if nq in _fin_q: ok = False; reasons.append('duplicate_final24_query')
    if n1 in _fin_quotes or n2 in _fin_quotes: ok = False; reasons.append('duplicate_final24_quote')
    acc1 = acc2 = []
    if ok:
        acc1 = sorted(cid for cid, d, t, nt in chunks if d == p['A_doc'] and n1 in nt)
        acc2 = sorted(cid for cid, d, t, nt in chunks if d == p['B_doc'] and n2 in nt)
        if not acc1 or not acc2: ok = False; reasons.append('quote_not_in_any_chunk')
    if ok:
        valid.append({**x, 'pid': pid, 'A_doc': p['A_doc'], 'B_doc': p['B_doc'],
                      'quote1': q1, 'quote2': q2, 'acc1': acc1, 'acc2': acc2,
                      'max_lcs': mlcs, 'raw_lcs': raw_mx, 'max_token_run': trun,
                      'masked_spans': spans, 'flags': flags})
    else:
        invalid.append((pid, ','.join(reasons)))

# Intra-bank duplicate guard (worker10): later item in fixed pid order fails on duplicate query/quote.
_seen_q = {}; _seen_qt = {}
_keep = []
for x in sorted(valid, key=lambda z: z['pid']):
    nq, n1, n2 = N(x['query']), N(x['quote1']), N(x['quote2'])
    bad = []
    if nq in _seen_q: bad.append('duplicate_bank_query')
    if n1 in _seen_qt or n2 in _seen_qt: bad.append('duplicate_bank_quote')
    if bad:
        invalid.append((x['pid'], ','.join(bad)))
    else:
        _seen_q[nq] = x['pid']; _seen_qt[n1] = x['pid']; _seen_qt[n2] = x['pid']; _keep.append(x)
valid = _keep
print('valid', len(valid), 'invalid', len(invalid), 'unusable', len(unusable),
      'usable_total', len(valid), 'invalid_rate', round(len(invalid) / max(1, len(pairs)) * 100, 1))
print('parse_issues', parse_issues)
print('invalid', invalid)
print('unusable', unusable)
for x in valid:
    print(x['pid'], '| mlcs', x['max_lcs'], 'raw_lcs', x['raw_lcs'], 'tokrun', x['max_token_run'],
          'masked', x['masked_spans'], '| flags', x['flags'], '|', x['query'])
json.dump({'n_candidates': len(pairs), 'parsed_n': len(items), 'parse_issues': parse_issues,
           'valid_n': len(valid), 'invalid_n': len(invalid), 'unusable_n': len(unusable),
           'invalid_rate_pct': round(len(invalid) / max(1, len(pairs)) * 100, 1),
           'valid': valid, 'invalid': invalid, 'unusable': unusable, 'semantic_audit': 'pending'},
          open('p2r10_pilot_validation.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
