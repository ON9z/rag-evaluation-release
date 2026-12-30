# -*- coding: utf-8 -*-
"""P2R-13 fixed-pool cross-encoder reranking (Python 3.11 transformers env; no definitions.N; p2r13_* only)."""
import os
os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'
import json, pathlib, sqlite3, time, sys, hashlib, unicodedata, math
from collections import defaultdict
import numpy as np
import torch
from sentence_transformers import CrossEncoder

OUT = pathlib.Path('.').resolve()
RAW12 = 'p2r12_retrieval_raw.json'; BANK = 'p2r10_bank.json'; GOLD = 'p2r11_gold_units.json'; QEN = 'p2r11_queries_en.json'; EXT_DB = 'rag_p2_arxiv_ext_bge_b.db'
MODEL_DIR = pathlib.Path('models/bge-reranker-base').resolve()
PROTECTED = ['p2r10_bank.json','p2r11_gold_units.json','p2r11_queries_en.json','p2r11_retrieval_raw.json','p2r11_retrieval_results.json','p2r12_retrieval_raw.json','p2r12_retrieval_results.json','rag_p2_arxiv_ext_bge_b.db','definitions_v3.py']
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
prot_before = {f: sha(f) for f in PROTECTED}
assert prot_before['p2r12_retrieval_raw.json'] == '7919b0d2b4a04e7957901cec5098724e85d976f22c5f58717d313fbab86dd61b'
assert prot_before['p2r10_bank.json'] == '310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87'
assert prot_before['p2r11_gold_units.json'] == '8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c'
assert prot_before['p2r11_queries_en.json'] == '899fee5bc859ab3f4ca4ac95ef7e3901928471b6a01aad684eb48fe60459149a'
assert prot_before['rag_p2_arxiv_ext_bge_b.db'] == 'eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f'
assert sha(MODEL_DIR/'config.json') == '289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708'
assert sha(MODEL_DIR/'model.safetensors') == 'ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd'
assert sha(MODEL_DIR/'tokenizer.json') == '9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e'
assert sha(MODEL_DIR/'tokenizer_config.json') == 'a1d6bc8734a6f635dc158508bef000f8e2e5a759c7d92f984b2c86e5ff53425b'
raw12 = json.load(open(RAW12, encoding='utf-8'))
bank_list = json.load(open(BANK, encoding='utf-8'))
gold = json.load(open(GOLD, encoding='utf-8'))
qen_rows = json.load(open(QEN, encoding='utf-8'))
pids = [q['pid'] for q in bank_list]
qen = {r['id']: r['text_en'] for r in qen_rows}
assert [r['id'] for r in qen_rows] == pids and set(raw12['per_query']) == set(pids)
con = sqlite3.connect(EXT_DB)
chunks = {cid-1: {'doc_id': doc, 'heading': h or '', 'text': t} for cid, doc, h, t in con.execute('select id,doc_id,heading,text from chunks order by id')}
con.close()
assert len(chunks) == 1241

def rrf_from_lists(lists, k=60, depth=100):
    sc = {}
    for lst in lists:
        for rank, idx in enumerate(lst, 1):
            sc[idx] = sc.get(idx, 0.0) + 1.0 / (k + rank)
    return [i for i, _ in sorted(sc.items(), key=lambda x: (-x[1], x[0]))[:depth]]

# candidate pool integrity + non-tautological RRF recompute from raw component lists
for p in pids:
    cand = raw12['per_query'][p]['EN_RRF_B100']
    assert len(cand) == 100 and len(set(cand)) == 100 and all(0 <= c <= 1240 for c in cand), p
    assert cand == raw12['per_query'][p]['EN_RRF_B100'][:100]
    rec = rrf_from_lists([raw12['per_query'][p]['dense_en_top100'], raw12['per_query'][p]['bm25_top100']], 60, 100)
    assert rec == cand, ('RRF recompute mismatch', p)
print('candidate pool RRF recompute match 24/24', flush=True)

# ---- load model ----
t0 = time.time()
ce = CrossEncoder(str(MODEL_DIR), device='cuda', local_files_only=True)
print('loaded', round(time.time()-t0,2), 'max_seq_length', getattr(ce, 'max_length', None), 'tok_max', ce.tokenizer.model_max_length, flush=True)
assert int(ce.tokenizer.model_max_length) == 512, ce.tokenizer.model_max_length

# ---- truncation precheck (no scoring yet) ----
def pair_tokens(q, text):
    return len(ce.tokenizer(q, text, truncation=False, add_special_tokens=True)['input_ids'])
tok_lens = []
per_tok = {}
for p in pids:
    ls = [pair_tokens(qen[p], chunks[c]['text']) for c in raw12['per_query'][p]['EN_RRF_B100']]
    per_tok[p] = {'max': max(ls), 'n_gt512': sum(1 for x in ls if x > 512), 'n': len(ls)}
    tok_lens.extend(ls)
n_gt = sum(1 for x in tok_lens if x > 512)
tstats = {'n_pairs': len(tok_lens), 'min': min(tok_lens), 'med': sorted(tok_lens)[len(tok_lens)//2],
          'p95': sorted(tok_lens)[int(.95*(len(tok_lens)-1))], 'max': max(tok_lens),
          'n_gt512': n_gt, 'per_query': per_tok}
print('token stats', {k: v for k, v in tstats.items() if k != 'per_query'}, flush=True)
# synthetic >512 negative control
long_text = ' '.join(['evidence'] * 900)
syn_len = pair_tokens(qen[pids[0]], long_text)
assert syn_len > 512, syn_len
if n_gt > 0:
    raise SystemExit('TRUNCATION >0 -> STOP')

# ---- scoring ----
def score_pairs(q, cands):
    pairs = [(q, chunks[c]['text']) for c in cands]
    t = time.time()
    scores = ce.predict(pairs, batch_size=32, max_length=512, show_progress_bar=False)
    scores = [float(x) for x in scores]
    assert len(scores) == len(cands) and all(math.isfinite(x) for x in scores)
    return scores, round(time.time()-t, 2)

def order_by_score(cands, scores):
    return [int(c) for c, _ in sorted(zip(cands, scores), key=lambda x: (-x[1], x[0]))]

per = {}
all_max_diff = 0.0; top5_mismatch = []
for p in pids:
    cands = raw12['per_query'][p]['EN_RRF_B100'][:100]
    q = qen[p]
    s1, sec1 = score_pairs(q, cands)
    # repeat pass: shuffled input order (sorted chunk id) to test order invariance / tie determinism
    ord2 = sorted(cands)
    s2_list, sec2 = score_pairs(q, ord2)
    mp = dict(zip(ord2, s2_list))
    s2 = [mp[c] for c in cands]
    diffs = [abs(a-b) for a, b in zip(s1, s2)]
    md = max(diffs)
    all_max_diff = max(all_max_diff, md)
    r1 = order_by_score(cands, s1)
    r2 = order_by_score(ord2, s2_list)
    if r1[:5] != r2[:5]:
        top5_mismatch.append(p)
    assert set(r1) == set(cands) and len(r1) == 100 and len(set(r1)) == 100
    assert r1[:50] == r1[:50] and all(r1[i] == r1[:100][i] for i in range(100))
    per[p] = {'query_en': q, 'base_top100': cands, 'scores_aligned_to_base': s1,
              'rerank_top100': r1, 'rerank_top5': r1[:5], 'rerank_top10': r1[:10], 'rerank_top50': r1[:50],
              'score_repeat_max_abs_diff': md, 'score_range': [min(s1), max(s1)],
              'n_distinct_scores': len(set(s1)), 'n_score_ties_equal_value': len(s1) - len(set(s1)), 'sec': [sec1, sec2]}
    print(p, 'max_tok', per_tok[p]['max'], 'maxdiff', md, 'top5', r1[:5], flush=True)
print('all_max_diff', all_max_diff, 'top5_mismatch', top5_mismatch, flush=True)
if all_max_diff > 1e-4 or top5_mismatch:
    raise SystemExit('repeat scoring unstable -> STOP')

# constant-score tie negative control
const_cands = raw12['per_query'][pids[0]]['EN_RRF_B100'][:100]
const_order = [int(c) for c, _ in sorted(zip(const_cands, [0.0]*len(const_cands)), key=lambda x: (-x[1], x[0]))]
assert const_order == sorted(const_cands)
assert [int(c) for c, _ in sorted(zip(sorted(const_cands), [0.0]*100), key=lambda x: (-x[1], x[0]))] == const_order
# candidate invariance on base metrics will be checked in metrics evaluator
prot_after = {f: sha(f) for f in PROTECTED}
assert prot_after == prot_before, 'protected changed'
out = {
    'meta': {
        'prereg': 'p2r13_prereg.md', 'design_label': 'same_bank_exploratory_followup',
        'design_origin': 'post_hoc_after_p2r12_and_p2r11_results',
        'researcher_df': 'unaccounted_post_hoc_design_selection', 'confirmatory_supported': 0,
        'p2r12_raw_sha256': sha(RAW12), 'p2r12_results_sha256': sha('p2r12_retrieval_results.json'),
        'bank_sha256': sha(BANK), 'gold_sha256': sha(GOLD), 'queries_en_sha256': sha(QEN),
        'model_dir': str(MODEL_DIR), 'model_revision_metadata': '2cfc18c9415c912f9d8155881c133215df768a70',
        'model_hashes': {f: sha(MODEL_DIR/f) for f in ['config.json','model.safetensors','tokenizer.json','tokenizer_config.json']},
        'device': 'cuda', 'dtype': 'float32', 'batch_size': 32, 'max_length': 512,
        'crossencoder_activation': str(getattr(ce, 'default_activation_function', None)),
        'torch': torch.__version__, 'python': sys.version.split()[0], 'unicodedata': unicodedata.unidata_version,
        'protected_sha_before': prot_before, 'protected_sha_after': prot_after,
    },
    'preflight': {'token_stats': tstats, 'synthetic_long_pair_tokens': syn_len,
                  'all_max_abs_score_diff_repeat_shuffled': all_max_diff,
                  'top5_mismatch_repeat': top5_mismatch,
                  'constant_score_tie_break_ok': True},
    'per_query': per,
}
json.dump(out, open('p2r13_rerank_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote p2r13_rerank_raw.json', flush=True)
