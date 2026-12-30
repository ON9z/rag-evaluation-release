# -*- coding: utf-8 -*-
"""P2R-11 retrieval (Python 3.11 transformers env; no definitions.N calls). One run, frozen prereg."""
import json, math, os, pathlib, re, sqlite3, time, sys, hashlib, unicodedata
from collections import Counter
import jieba
import numpy as np
from sentence_transformers import SentenceTransformer

os.environ.setdefault('HF_HUB_OFFLINE', '1')
os.environ.setdefault('TRANSFORMERS_OFFLINE', '1')
OUT = pathlib.Path('.').resolve()
DEV = 'cuda'
BANK = 'p2r10_bank.json'; EXT_DB = 'rag_p2_arxiv_ext_bge_b.db'; OLD_DB = 'rag_p2_arxiv_bge.db'
SNAP = r'C:/Users/<USER>/.cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
assert hashlib.sha256(open(BANK,'rb').read()).hexdigest() == '310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87'
assert hashlib.sha256(open(EXT_DB,'rb').read()).hexdigest() == 'eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f'
bank = json.load(open(BANK, encoding='utf-8'))
gold = json.load(open('p2r11_gold_units.json', encoding='utf-8'))
assert [q['pid'] for q in bank] == [q['pid'] for q in gold['queries']]
for q in bank:
    assert q['pid'] in {x['pid'] for x in gold['queries']}
decomp = {r['pid']: r for r in json.load(open('p2r11_decomp.json', encoding='utf-8'))}
qen = {r['id']: r['text_en'] for r in json.load(open('p2r11_queries_en.json', encoding='utf-8'))}
subq_en = {r['id']: r['text_en'] for r in json.load(open('p2r11_subq_en.json', encoding='utf-8'))}
assert len(decomp) == 24 and len(qen) == 24 and len(subq_en) == 48

def load_chunks(db):
    con = sqlite3.connect(db)
    rows = con.execute('select id,doc_id,heading,text from chunks order by id').fetchall()
    con.close()
    chunks = {}
    for cid, doc, heading, text in rows:
        chunks[cid-1] = {'doc_id': doc, 'heading': heading or '', 'text': text}
    assert sorted(chunks) == list(range(len(chunks)))
    return chunks

ext_chunks = load_chunks(EXT_DB)
old_chunks = load_chunks(OLD_DB)
assert len(ext_chunks) == 1241 and len(old_chunks) == 1524
print('chunks ext/old', len(ext_chunks), len(old_chunks), flush=True)

# ---- MiniLM load + assertions ----
t0 = time.time()
mini = SentenceTransformer(SNAP, device=DEV, local_files_only=True)
mini.max_seq_length = 256
mini.tokenizer.model_max_length = 256
assert mini.max_seq_length == 256 and mini.tokenizer.model_max_length == 256
print('model loaded', round(time.time()-t0,1), 'tok name', getattr(mini.tokenizer, 'name_or_path', ''), flush=True)
# token length audit on ext combined text (offline)
ext_texts = [c['heading'] + '\n' + c['text'] for c in ext_chunks.values()]
tok_lens = [len(mini.tokenizer.encode(t, add_special_tokens=True, truncation=False)) for t in ext_texts]
assert max(tok_lens) <= 256 and sum(1 for x in tok_lens if x > 256) == 0
print('ext token min/med/max', min(tok_lens), sorted(tok_lens)[len(tok_lens)//2], max(tok_lens), '>256', sum(1 for x in tok_lens if x > 256), flush=True)

# ---- BM25 (exact P2R-7 tokenizer) ----
STOP = set('的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它'.split())
def tokenize(s):
    s = (s or '').lower(); toks = []
    for t in jieba.lcut(s):
        t = t.strip()
        if not t or t in STOP: continue
        if re.fullmatch(r'[0-9a-z_./%]+', t): toks.append(t)
        elif len(t) >= 2: toks.append(t)
    return toks or [s]
class BM25:
    def __init__(self, texts, k1=1.5, b=0.75):
        self.docs = [tokenize(t) for t in texts]; self.k1, self.b = k1, b; self.N = len(self.docs)
        self.df = Counter(); self.tfs = []
        for toks in self.docs:
            c = Counter(toks); self.tfs.append(c)
            for w in c: self.df[w] += 1
        self.avgdl = sum(len(t) for t in self.docs) / max(self.N, 1)
        self.idf = {w: math.log(1 + (self.N - n + 0.5) / (n + 0.5)) for w, n in self.df.items()}
    def top(self, query, k):
        qt = tokenize(query); out = []
        for i, tf in enumerate(self.tfs):
            dl = len(self.docs[i]); s = 0.0
            for w in qt:
                f = tf.get(w, 0)
                if not f: continue
                s += self.idf.get(w, 0.0) * (f * (self.k1 + 1)) / (f + self.k1 * (1 - self.b + self.b * dl / max(self.avgdl, 1e-9)))
            if s > 0: out.append((i, s))
        out.sort(key=lambda x: (-x[1], x[0])); return [i for i, _ in out[:k]]

def rrf_from_lists(lists, k=60, depth=50):
    sc = {}
    for lst in lists:
        for rank, idx in enumerate(lst, 1):
            sc[idx] = sc.get(idx, 0.0) + 1.0 / (k + rank)
    return [i for i, _ in sorted(sc.items(), key=lambda x: (-x[1], x[0]))[:depth]]

# ---- embeddings ----
t0 = time.time()
ext_emb = mini.encode(ext_texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False).astype(np.float32)
old_texts = [c['heading'] + '\n' + c['text'] for c in old_chunks.values()]
old_emb = mini.encode(old_texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False).astype(np.float32)
print('embedded ext/old', ext_emb.shape, old_emb.shape, 'sec', round(time.time()-t0,1), flush=True)

def dense_order(emb, q, topn):
    qv = mini.encode([q], normalize_embeddings=True, show_progress_bar=False)[0].astype(np.float32)
    sims = emb @ qv
    return sorted(range(len(sims)), key=lambda c: (-float(sims[c]), c))[:topn]

# ---- preflight: old baseline code reproduction ----
pre = {}
p2r5 = json.load(open('p2r5_retrieval_results.json', encoding='utf-8'))['methods']['xl_rrf']['details']
p2r5_map = {x['pid']: x for x in p2r5}
final24 = json.load(open('p2r3_final24.json', encoding='utf-8'))
p2r5_en = {r['pid']: r['query_en'] for r in json.load(open('p2r5_queries_en.json', encoding='utf-8'))}
old_bm25 = BM25(old_texts)
mm = []
for q in final24:
    pid = q['pid']
    d = dense_order(old_emb, q['query'], 50)
    b = old_bm25.top(p2r5_en[pid], 50)
    r = rrf_from_lists([d, b], 60, 50)
    if r[:5] != p2r5_map[pid]['top5_ids'] or r[:50] != p2r5_map[pid]['top50_ids']:
        mm.append(pid)
pre['p2r5_final24_D_mismatch'] = mm
pre['p2r5_final24_D_n'] = len(final24)
# P2R-7 D_B50/D_B100 reproduction on old P2R-6B bank
p2r7c = json.load(open('p2r7_retrieval_results_corrected.json', encoding='utf-8'))['arms']
p2r7_d = {a: {x['pid']: x for x in p2r7c[a]['details']} for a in ('D_B50', 'D_B100')}
p2r6b = json.load(open('p2r6b_bank.json', encoding='utf-8'))
p2r7_en = {r['pid']: r['query_en'] for r in json.load(open('p2r7_queries_en.json', encoding='utf-8'))}
mm50 = []; mm100 = []
for q in p2r6b:
    pid = q['pid']
    d100 = dense_order(old_emb, q['query'], 100)
    b50 = old_bm25.top(p2r7_en[pid], 50); b100 = old_bm25.top(p2r7_en[pid], 100)
    r50 = rrf_from_lists([d100[:50], b50], 60, 50)
    r100 = rrf_from_lists([d100[:100], b100], 60, 100)
    s50 = p2r7_d['D_B50'][pid]; s100 = p2r7_d['D_B100'][pid]
    if r50[:5] != s50['top5_ids'] or r50[:10] != s50['top10_ids'] or r50[:50] != s50['top50_ids']:
        mm50.append(pid)
    if r100[:5] != s100['top5_ids'] or r100[:10] != s100['top10_ids'] or r100[:50] != s100['top50_ids']:
        mm100.append(pid)
pre['p2r7_D_B50_mismatch'] = mm50; pre['p2r7_D_B100_mismatch'] = mm100; pre['p2r7_n'] = len(p2r6b)
print('preflight repro', pre, flush=True)
if mm or mm50 or mm100:
    raise SystemExit('preflight reproduction mismatch -> STOP')

# ---- merge functions ----
def merge_a2_standard(S1, S2, D50):
    top5 = []; fill5 = 0
    for side, r in [('S1',1),('S2',1),('S1',2),('S2',2),('S1',3)]:
        c = (S1 if side == 'S1' else S2)[r-1]
        if c not in top5: top5.append(c)
    for c in D50[:5]:
        if len(top5) >= 5: break
        if c not in top5: top5.append(c); fill5 += 1
    top10 = []; fill10 = 0
    for r in range(1, 6):
        for side in ('S1', 'S2'):
            c = (S1 if side == 'S1' else S2)[r-1]
            if c not in top10: top10.append(c)
            if len(top10) == 10: break
        if len(top10) == 10: break
    for c in D50[:10]:
        if len(top10) >= 10: break
        if c not in top10: top10.append(c); fill10 += 1
    top50 = []; fill50 = 0
    for r in range(1, 26):
        for side in ('S1', 'S2'):
            c = (S1 if side == 'S1' else S2)[r-1]
            if c not in top50: top50.append(c)
            if len(top50) == 50: break
        if len(top50) == 50: break
    for c in D50[:50]:
        if len(top50) >= 50: break
        if c not in top50: top50.append(c); fill50 += 1
    assert len(top5) == 5 and len(set(top5)) == 5 and len(top10) == 10 and len(set(top10)) == 10 and len(top50) == 50 and len(set(top50)) == 50
    return {'top5': top5, 'top10': top10, 'top50': top50, 'fill5': fill5, 'fill10': fill10, 'fill50': fill50}

def interleave_P(S1, S2):
    P = []; seen = set()
    for r in range(1, 26):
        for c in (S1[r-1], S2[r-1]):
            if c not in seen:
                seen.add(c); P.append(c)
    return P

def merge_interleave_P50(S1, S2, D50):
    P = interleave_P(S1, S2)
    L = list(P); fill = 0
    for c in D50[:50]:
        if len(L) >= 50: break
        if c not in set(L):
            L.append(c); fill += 1
    assert len(L) == 50 and len(set(L)) == 50
    return {'top5': L[:5], 'top10': L[:10], 'top50': L, 'fill50': fill, 'P_len': len(P)}

def div_greedy_order(A, B, ch_doc, novelty=True):
    """Generic greedy over A/B (already restricted lists). Returns ordered chunk ids."""
    i = j = 0; picked = []; seen_chunks = set(); seen_docs = set()
    while len(picked) < len(set(A) | set(B)):
        while i < len(A) and A[i] in seen_chunks: i += 1
        while j < len(B) and B[j] in seen_chunks: j += 1
        cands = []
        if i < len(A): cands.append((0, i + 1, 0, A[i]))
        if j < len(B): cands.append((1, j + 1, 1, B[j]))
        if not cands: break
        def key(t):
            old, rank, side, c = t
            return ((1 if (novelty and ch_doc[c] in seen_docs) else 0), rank, side)
        chosen = min(cands, key=key)
        old, rank, side, c = chosen
        picked.append(c); seen_chunks.add(c); seen_docs.add(ch_doc[c])
        if side == 0: i += 1
        else: j += 1
    return picked

def merge_div_docgreedy(S1, S2, D50, ch_doc, novelty=True):
    order = div_greedy_order(S1[:25], S2[:25], ch_doc, novelty=novelty)
    L = list(order); fill = 0; seen = set(L)
    for c in D50[:50]:
        if len(L) >= 50: break
        if c not in seen:
            L.append(c); seen.add(c); fill += 1
    assert len(L) == 50 and len(set(L)) == 50
    return {'top5': L[:5], 'top10': L[:10], 'top50': L, 'fill50': fill, 'order_len': len(order)}

# ---- synthetic fixture (hand-computed) ----
syn_docs = {1:'X', 2:'X', 3:'Y', 4:'Z', 5:'Y', 6:'W', 7:'X', 8:'W', 9:'X', 10:'Y'}
syn_A = [1,3,5,7]; syn_B = [2,4,6,8,9,10]
syn_expected = [1,3,2,4,6,5,7,8,9,10]
syn_got = div_greedy_order(syn_A, syn_B, syn_docs, novelty=True)
syn_noval = div_greedy_order(syn_A, syn_B, syn_docs, novelty=False)
assert syn_got == syn_expected, (syn_got, syn_expected)
assert syn_noval == [1,2,3,4,5,6,7,8,9,10], syn_noval
pre['synthetic_div_expected_match'] = True
pre['synthetic_novelty_off_match_interleave'] = True

# ---- old P2R-7 slot_audit replay (C5) + separate-depth regression (C11) ----
corr = json.load(open('p2r7_retrieval_results_corrected.json', encoding='utf-8'))
slot = corr['slot_audit']
p2r7_d50 = {x['pid']: x for x in corr['arms']['D_B50']['details']}
rep5 = []; rep10 = []
def replay_top5_top10(S1, S2, D50):
    top5 = []
    for side, r in [('S1',1),('S2',1),('S1',2),('S2',2),('S1',3)]:
        c = (S1 if side == 'S1' else S2)[r-1]
        if c not in top5: top5.append(c)
    for c in D50[:5]:
        if len(top5) >= 5: break
        if c not in top5: top5.append(c)
    top10 = []
    for r in range(1, 6):
        for side in ('S1', 'S2'):
            c = (S1 if side == 'S1' else S2)[r-1]
            if c not in top10: top10.append(c)
            if len(top10) == 10: break
        if len(top10) == 10: break
    for c in D50[:10]:
        if len(top10) >= 10: break
        if c not in top10: top10.append(c)
    return top5, top10
for it in slot:
    pid = it['pid']
    D50 = p2r7_d50[pid]['top50_ids']
    t5, t10 = replay_top5_top10(it['decomp_s1'], it['decomp_s2'], D50)
    if t5 != it['top5']: rep5.append(pid)
    if t10 != it['top10']: rep10.append(pid)
pre['p2r7_slot_replay_top5_mismatch'] = rep5; pre['p2r7_slot_replay_top10_mismatch'] = rep10
# C11 regression: compute P2R-7 A2 all@10 from stored top10 vs concat list
p2r6b_map = {q['pid']: q for q in p2r6b}
def all_cov(q, ids):
    t = set(ids)
    return int(bool(t & set(q['acc1'])) and bool(t & set(q['acc2'])))
sep10 = sum(all_cov(p2r6b_map[it['pid']], it['top10']) for it in slot)
concat10 = sum(all_cov(p2r6b_map[it['pid']], it['top5'] + it['top10'][5:] + it['top50'][10:]) for it in slot)
pre['p2r7_sep_all10'] = sep10; pre['p2r7_concat_all10'] = concat10
print('slot replay', len(slot), 'mismatch5', rep5, 'mismatch10', rep10, 'sep10', sep10, 'concat10', concat10, flush=True)
if rep5 or rep10 or sep10 != 20:
    raise SystemExit('C5/C11 replay mismatch -> STOP')

# ---- ext corpus BM25 + D ----
t0 = time.time()
ext_bm25 = BM25(ext_texts)
print('ext bm25 built', round(time.time()-t0,1), flush=True)
ch_doc = {cid: c['doc_id'] for cid, c in ext_chunks.items()}
per = {}
for q in bank:
    pid = q['pid']
    d_ord = dense_order(ext_emb, q['query'], 100)
    b50 = ext_bm25.top(qen[pid], 50); b100 = ext_bm25.top(qen[pid], 100)
    r50 = rrf_from_lists([d_ord[:50], b50], 60, 50)
    r100 = rrf_from_lists([d_ord[:100], b100], 60, 100)
    S1 = []; S2 = []; sub_info = {}
    for side, zh, en in [('S1', decomp[pid]['s1'], subq_en[pid + '-S1']), ('S2', decomp[pid]['s2'], subq_en[pid + '-S2'])]:
        ds = dense_order(ext_emb, zh, 50)
        bs = ext_bm25.top(en, 50)
        rs = rrf_from_lists([ds[:50], bs], 60, 50)
        sub_info[side] = {'dense_n': len(ds), 'bm25_n': len(bs), 'rrf_n': len(rs)}
        if side == 'S1': S1 = rs
        else: S2 = rs
    m_std = merge_a2_standard(S1, S2, r50)
    m_int = merge_interleave_P50(S1, S2, r50)
    m_div = merge_div_docgreedy(S1, S2, r50, ch_doc, novelty=True)
    m_div_off = merge_div_docgreedy(S1, S2, r50, ch_doc, novelty=False)
    assert m_div_off['top50'] == m_int['top50'] and m_div_off['top5'] == m_int['top5'] and m_div_off['top10'] == m_int['top10'], ('novelty_off != interleave', pid)
    m_swap = merge_a2_standard(S2, S1, r50)
    union = []
    for c in S1 + S2:
        if c not in set(union): union.append(c)
    assert S1 == S1 and S2 == S2
    # D_dup sanity: S1=S2=r50
    for name, fn in [('std', lambda a,b,d: merge_a2_standard(a,b,d)), ('int', lambda a,b,d: merge_interleave_P50(a,b,d)), ('div', lambda a,b,d: merge_div_docgreedy(a,b,d,ch_doc,True))]:
        dup = fn(r50, r50, r50)
        assert dup['top5'] == r50[:5] and dup['top10'] == r50[:10] and dup['top50'] == r50[:50], ('D_dup fail', pid, name)
    # prefixes for A2 div/interleave
    assert m_div['top5'] == m_div['top50'][:5] and m_div['top10'] == m_div['top50'][:10]
    assert m_int['top5'] == m_int['top50'][:5] and m_int['top10'] == m_int['top50'][:10]
    per[pid] = {
        'query': q['query'], 'query_en': qen[pid],
        'full': {'dense_n': len(d_ord), 'bm25_top50_n': len(b50), 'bm25_top100_n': len(b100), 'dense_top100': d_ord[:100], 'bm25_50': b50, 'bm25_100': b100},
        'D_B50': r50, 'D_B100': r100,
        'sub': {'S1': S1, 'S2': S2, 'S1_info': sub_info['S1'], 'S2_info': sub_info['S2']},
        'A2_standard': m_std, 'A2_interleave_P50': m_int, 'A2_div_docgreedy': m_div, 'A2_swap': m_swap,
        'union': union,
        's1_s2_same': S1 == S2,
    }
    print(pid, 'lens', len(r50), len(r100), 'bm25', len(b50), len(b100), 'fill std', m_std['fill5'], m_std['fill10'], m_std['fill50'], 'P', m_int['P_len'], 'divfill', m_div['fill50'], 'union', len(union), flush=True)

# ---- global preflight assertions ----
pre['all_len_ok'] = True
for pid, x in per.items():
    for k in ['top5', 'top10', 'top50']:
        for arm in ['A2_standard', 'A2_interleave_P50', 'A2_div_docgreedy', 'A2_swap']:
            lst = x[arm][k]; assert len(lst) == int(k[3:]) and len(set(lst)) == len(lst), (pid, arm, k)
        for arm in ['D_B50', 'D_B100']:
            pass
    assert len(x['D_B50']) == 50 and len(x['D_B100']) == 100
    assert all(0 <= c <= 1240 for c in x['D_B50'] + x['D_B100'])
    for arm in ['A2_standard', 'A2_interleave_P50', 'A2_div_docgreedy', 'A2_swap']:
        assert all(0 <= c <= 1240 for c in x[arm]['top50'])

out = {
    'meta': {
        'prereg': 'p2r11_prereg.md', 'bank_sha256': hashlib.sha256(open(BANK,'rb').read()).hexdigest(),
        'ext_db_sha256': hashlib.sha256(open(EXT_DB,'rb').read()).hexdigest(),
        'old_db_sha256': hashlib.sha256(open(OLD_DB,'rb').read()).hexdigest(),
        'gold_sha256': hashlib.sha256(open('p2r11_gold_units.json','rb').read()).hexdigest(),
        'minilm_snapshot': 'e8f8c211226b894fcb81acc59f3b34ba3efd5f42',
        'minilm_max_seq_length': int(mini.max_seq_length), 'tokenizer_model_max_length': int(mini.tokenizer.model_max_length),
        'python': sys.version.split()[0], 'unicodedata': unicodedata.unidata_version,
        'jieba': getattr(jieba, '__version__', 'unknown'),
        'device': DEV, 'dtype': 'float32', 'rrf_k': 60,
        'ext_token_min_med_max': [min(tok_lens), sorted(tok_lens)[len(tok_lens)//2], max(tok_lens)],
        'ext_token_gt256': sum(1 for x in tok_lens if x > 256),
        's1_s2_same_n': sum(1 for x in per.values() if x['s1_s2_same']),
    },
    'preflight': pre,
    'per_query': per,
}
json.dump(out, open('p2r11_retrieval_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote p2r11_retrieval_raw.json', flush=True)
