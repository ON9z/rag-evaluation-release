# -*- coding: utf-8 -*-
"""Parse + deterministic QA for P2R-11 translation replies (full or subq)."""
import argparse, json, pathlib, re, sys

def extract_array(text):
    blocks = re.findall(r'\[\s*\{.*?\}\s*\]', text, flags=re.S)
    for b in reversed(blocks):
        try:
            v = json.loads(b)
            if isinstance(v, list) and v and isinstance(v[0], dict) and ('id' in v[0]) and ('text_en' in v[0]):
                return v
        except Exception:
            continue
    raise SystemExit('no parseable translation array')

def toks(s):
    return re.findall(r'[A-Za-z0-9][A-Za-z0-9._\-/%]*', s)

def norm(t):
    return re.sub(r'[^a-z0-9]', '', t.casefold())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prompt', required=True); ap.add_argument('--reply', required=True); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    prompt = pathlib.Path(a.prompt).read_text(encoding='utf-8')
    arr = json.loads(prompt[prompt.index('['):])
    expected = [x['id'] for x in arr]
    reply = pathlib.Path(a.reply).read_text(encoding='utf-8')
    if '## 顾问答复' in reply: reply = reply.split('## 顾问答复', 1)[1]
    got = extract_array(reply)
    ids = [x.get('id') for x in got]
    assert ids == expected, ('id order mismatch', len(ids), ids[:5])
    out = []
    issues = []
    for src, x in zip(arr, got):
        en = str(x.get('text_en', '')).strip()
        assert en and '\n' not in en, (src['id'], 'bad text_en')
        cjk = re.findall(r'[\u4e00-\u9fff]', en)
        st = toks(src['text']); et = toks(en)
        sn = {norm(t) for t in st if norm(t)}; enorms = {norm(t) for t in et if norm(t)}
        missing = sorted(t for t in st if norm(t) and norm(t) not in enorms)
        new_digits = sorted({t for t in et if re.search(r'\d', t) and norm(t) not in sn})
        rec = {'id': src['id'], 'text_zh': src['text'], 'text_en': en,
               'qa': {'cjk_hits': cjk, 'missing_tokens': missing, 'new_digit_tokens': new_digits}}
        out.append(rec)
        if cjk or missing or new_digits: issues.append(rec['id'])
    json.dump(out, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('parsed', len(out), 'issues', len(issues), issues)
    for r in out:
        if r['qa']['cjk_hits'] or r['qa']['missing_tokens'] or r['qa']['new_digit_tokens']:
            print(r['id'], r['qa'])
    print('sample', out[0]['id'], out[0]['text_en'][:120])
main()
