# -*- coding: utf-8 -*-
"""P2R-12 retrieval: ZH vs EN (audited translation) dense query language in RRF B100/B50.
Python 3.11 transformers env; no definitions.N calls; one run; p2r12_* outputs only."""
import os
os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'
import json, math, pathlib, re, sqlite3, time, sys, hashlib, unicodedata
from collections import Counter
import jieba
import numpy as np
from sentence_transformers import SentenceTransformer

OUT = pathlib.Path('.').resolve()
DEV = 'cuda'
BANK = 'p2r10_bank.json'; GOLD = 'p2r11_gold_units.json'; QEN = 'p2r11_queries_en.json'; RAW11 = 'p2r11_retrieval_raw.json'
EXT_DB = 'rag_p2_arxiv_ext_bge_b.db'
SNAP = r'C:/Users/<USER>/.cache/huggingface/hub/models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2/snapshots/e8f8c211226b894fcb81acc59f3b34ba3efd5f42'
PROTECTED = ['p2r10_bank.json','p2r11_gold_units.json','p2r11_queries_en.json','p2r11_audit_results.json','p2r11_retrieval_raw.json','p2r11_retrieval_results.json','p2r5_retrieval_results.json','rag_p2_arxiv_ext_bge_b.db','rag_p2_arxiv_bge.db','definitions_v3.py']
def sha(path): return hashlib.sha256(open(path,'rb').read()).hexdigest()
prot_before = {f: sha(f) for f in PROTECTED}
assert prot_before['p2r10_bank.json'] == '310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87'
assert prot_before['p2r11_gold_units.json'] == '8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c'
assert prot_before['p2r11_queries_en.json'] == '899fee5bc859ab3f4ca4ac95ef7e3901928471b6a01aad684eb48fe60459149a'
assert prot_before['p2r11_retrieval_raw.json'] == '0189e5033ece601dd5e13439c6f4cfc94f28b267de88f07330db3481c243f3ad'
assert prot_before['rag_p2_arxiv_ext_bge_b.db'] == 'eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f'
bank = json.load(open(BANK, encoding='utf-8'))
gold = json.load(open(GOLD, encoding='utf-8'))
qen_rows = json.load(open(QEN, encoding='utf-8'))
raw11 = json.load(open(RAW11, encoding='utf-8'))
pids = [q['pid'] for q in bank]
assert pids == [q['pid'] for q in gold['queries']] and len(pids) == 24
qen = {r['id']: r['text_en'] for r in qen_rows}
assert [r['id'] for r in qen_rows] == pids and set(qen) == set(pids)
for r in qen_rows: assert r['text_en'] and '\n' not in r['text_en']
raw11_per = raw11['per_query']
assert set(raw11_per) == set(pids)

def load_chunks(db):
    con = sqlite3.connect(db)
    rows = con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
    return {r[0]-1: {'doc_id': r[1], 'heading': r[2] or '', 'text': r[3]} for r in rows}
chunks = load_chunks(EXT_DB)
assert len(chunks) == 1241 and min(chunks) == 0 and max(chunks) == 1240

# ---- MiniLM load + assertions ----
t0 = time.time()
mini = SentenceTransformer(SNAP, device=DEV, local_files_only=True)
mini.max_seq_length = 256
mini.tokenizer.model_max_length = 256
assert mini.max_seq_length == 256 and mini.tokenizer.model_max_length == 256
texts = [c['heading'] + '\n' + c['text'] for c in chunks.values()]
tok_lens = [len(mini.tokenizer.encode(t, add_special_tokens=True, truncation=False)) for t in texts]
assert max(tok_lens) <= 256 and sum(1 for x in tok_lens if x > 256) == 0
gt128 = sum(1 for x in tok_lens if x > 128)
assert gt128 == 597, gt128
print('model', round(time.time()-t0,1), 'tokens', min(tok_lens), sorted(tok_lens)[620], max(tok_lens), 'gt128', gt128, flush=True)
ext_emb = mini.encode(texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False).astype(np.float32)
print('embedded', ext_emb.shape, round(time.time()-t0,1), flush=True)

# ---- BM25 exact P2R-7/P2R-11 tokenizer ----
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

def dense_order(q, topn):
    qv = mini.encode([q], normalize_embeddings=True, show_progress_bar=False)[0].astype(np.float32)
    sims = ext_emb @ qv
    return sorted(range(len(sims)), key=lambda c: (-float(sims[c]), c))[:topn]

bm25 = BM25(texts)
per = {}; pre = {}
mismatch_zh_dense = []; mismatch_bm25 = []; mismatch_zh_rrf100 = []; mismatch_zh_rrf50 = []
en_eq_zh_dense = []; en_eq_zh_rrf = []
for q in bank:
    pid = q['pid']
    zh = q['query']; en = qen[pid]
    dzh = dense_order(zh, 100); den = dense_order(en, 100)
    bm = bm25.top(en, 100)
    rzh100 = rrf_from_lists([dzh[:100], bm[:100]], 60, 100)
    rzh50 = rrf_from_lists([dzh[:50], bm[:50]], 60, 50)
    ren100 = rrf_from_lists([den[:100], bm[:100]], 60, 100)
    ren50 = rrf_from_lists([den[:50], bm[:50]], 60, 50)
    r11 = raw11_per[pid]
    if dzh != r11['full']['dense_top100']: mismatch_zh_dense.append(pid)
    if bm != r11['full']['bm25_100']: mismatch_bm25.append(pid)
    if rzh100 != r11['D_B100']: mismatch_zh_rrf100.append(pid)
    if rzh50 != r11['D_B50']: mismatch_zh_rrf50.append(pid)
    if den == dzh: en_eq_zh_dense.append(pid)
    if ren100 == rzh100: en_eq_zh_rrf.append(pid)
    q_tok = {'zh_tokens': len(mini.tokenizer.encode(zh, add_special_tokens=True, truncation=False)),
             'en_tokens': len(mini.tokenizer.encode(en, add_special_tokens=True, truncation=False))}
    assert q_tok['zh_tokens'] <= 256 and q_tok['en_tokens'] <= 256
    per[pid] = {
        'query_zh': zh, 'query_en': en,
        'dense_zh_top100': dzh, 'dense_en_top100': den, 'bm25_top100': bm,
        'ZH_RRF_B100': rzh100, 'EN_RRF_B100': ren100,
        'ZH_RRF_B50': rzh50, 'EN_RRF_B50': ren50,
        'len': {'dense_zh': len(dzh), 'dense_en': len(den), 'bm25': len(bm), 'rzh100': len(rzh100), 'ren100': len(ren100), 'rzh50': len(rzh50), 'ren50': len(ren50)},
        'query_tokens': q_tok,
    }
pre.update({'mismatch_zh_dense': mismatch_zh_dense, 'mismatch_bm25': mismatch_bm25,
            'mismatch_zh_rrf100': mismatch_zh_rrf100, 'mismatch_zh_rrf50': mismatch_zh_rrf50,
            'en_eq_zh_dense': en_eq_zh_dense, 'en_eq_zh_rrf': en_eq_zh_rrf})
print('preflight', pre, flush=True)
if mismatch_zh_dense or mismatch_bm25 or mismatch_zh_rrf100 or mismatch_zh_rrf50:
    raise SystemExit('preflight recompute mismatch -> STOP')
if len(en_eq_zh_dense) == 24 or len(en_eq_zh_rrf) == 24:
    raise SystemExit('EN treatment not applied -> STOP')

# negative controls: BM25 with Chinese query must differ from BM25 with English query; RRF k=61 changes raw
bm25_zh_diff = 0
for q in bank:
    bzh = bm25.top(q['query'], 100)
    if bzh != per[q['pid']]['bm25_top100']: bm25_zh_diff += 1
rrf_k61_diff = 0
for q in bank:
    pid = q['pid']; r11 = raw11_per[pid]
    alt = rrf_from_lists([r11['full']['dense_top100'], r11['full']['bm25_100']], 61, 100)
    if alt != r11['D_B100']: rrf_k61_diff += 1
pre['negative_control_bm25_zh_diff_queries'] = bm25_zh_diff
pre['negative_control_rrf_k61_diff_queries'] = rrf_k61_diff
if bm25_zh_diff == 0 or rrf_k61_diff == 0:
    raise SystemExit('negative control failed -> STOP')
# lengths and uniqueness
for pid, x in per.items():
    for k in ['ZH_RRF_B100', 'EN_RRF_B100', 'dense_zh_top100', 'dense_en_top100', 'bm25_top100']:
        lst = x[k] if k in x else x[k]
        assert len(lst) == 100 and len(set(lst)) == 100 and all(0 <= c <= 1240 for c in lst), (pid, k, len(lst))
    for k in ['ZH_RRF_B50', 'EN_RRF_B50']:
        assert len(x[k]) == 50 and len(set(x[k])) == 50 and all(0 <= c <= 1240 for c in x[k])
# B100[:50] != B50
pre['B100_prefix_diff_B50_n'] = sum(1 for pid in pids if per[pid]['ZH_RRF_B100'][:50] != per[pid]['ZH_RRF_B50'])
prot_after = {f: sha(f) for f in PROTECTED}
assert prot_after == prot_before, 'protected file changed'
out = {
    'meta': {
        'prereg': 'p2r12_prereg.md', 'design_label': 'same_bank_exploratory_followup',
        'design_origin': 'post_hoc_after_p2r11_results_and_old_pilot',
        'researcher_df': 'unaccounted_post_hoc_design_selection', 'confirmatory_supported': 0,
        'bank_sha256': sha(BANK), 'gold_sha256': sha(GOLD), 'queries_en_sha256': sha(QEN),
        'p2r11_raw_sha256': sha(RAW11), 'ext_db_sha256': sha(EXT_DB),
        'minilm_snapshot': 'e8f8c211226b894fcb81acc59f3b34ba3efd5f42',
        'minilm_max_seq_length': int(mini.max_seq_length), 'tokenizer_model_max_length': int(mini.tokenizer.model_max_length),
        'tokenizer_name_or_path': getattr(mini.tokenizer, 'name_or_path', ''),
        'python': sys.version.split()[0], 'unicodedata': unicodedata.unidata_version,
        'jieba': getattr(jieba, '__version__', 'unknown'),
        'device': DEV, 'dtype': 'float32', 'rrf_k': 60,
        'ext_token_min_med_max': [min(tok_lens), sorted(tok_lens)[620], max(tok_lens)],
        'ext_token_gt128': gt128, 'ext_token_gt256': sum(1 for x in tok_lens if x > 256),
        'protected_sha_before': prot_before, 'protected_sha_after': prot_after,
    },
    'preflight': pre,
    'per_query': per,
}
json.dump(out, open('p2r12_retrieval_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote p2r12_retrieval_raw.json; B100prefix!=B50', pre['B100_prefix_diff_B50_n'], 'neg bm25zh', bm25_zh_diff, 'k61', rrf_k61_diff, flush=True)
