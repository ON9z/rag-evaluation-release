# -*- coding: utf-8 -*-
"""P2R-7 comparison-side decomposition diagnostic on frozen P2R-6B bank (exploratory, one run)."""
import json, math, os, pathlib, re, sqlite3, time
from collections import Counter
import jieba
import numpy as np
from sentence_transformers import SentenceTransformer
from definitions_v3 import N

OUT = pathlib.Path('.')
DB = OUT / 'rag_p2_arxiv_bge.db'
DEV = 'cuda'
bank = json.load(open('p2r6b_bank.json', encoding='utf-8'))
queries_en = {x['pid']: x['query_en'] for x in json.load(open('p2r7_queries_en.json', encoding='utf-8'))}
decomp = {x['pid']: x for x in json.load(open('p2r7_decomp.json', encoding='utf-8'))}
subq_en = {x['pid']: x for x in json.load(open('p2r7_subq_en.json', encoding='utf-8'))}
final24 = json.load(open('p2r3_final24.json', encoding='utf-8'))
final24_en = {x['pid']: x['query_en'] for x in json.load(open('p2r5_queries_en.json', encoding='utf-8'))}
p2r5_res = json.load(open('p2r5_retrieval_results.json', encoding='utf-8'))['methods']['xl_rrf']['details']
p2r5_map = {x['pid']: x for x in p2r5_res}

con = sqlite3.connect(DB)
rows = con.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall()
con.close()
chunks = {}
for cid, doc, heading, text, blob in rows:
    chunks[cid - 1] = {'doc_id': doc, 'heading': heading or '', 'text': text}
print('chunks', len(chunks), 'bank', len(bank))

# 0-based gold verification for bank (negative control 1-based expected fail)
def build_units(items):
    recs = []
    for q in items:
        units = []
        for label, quote, doc, acc_key in [('A', q['quote1'], q['A_doc'], 'acc1'), ('B', q['quote2'], q['B_doc'], 'acc2')]:
            nq = N(quote)
            acc0 = sorted(cid for cid, c in chunks.items() if c['doc_id'] == doc and nq in N(c['text']))
            acc1 = sorted(cid + 1 for cid in acc0)
            stored = sorted(int(x) for x in q[acc_key])
            if acc0 != stored or not acc0:
                raise SystemExit(f'gold mismatch {q["pid"]} {label} rec0={acc0} stored={stored}')
            units.append({'label': label, 'doc_id': doc, 'acceptable': acc0})
        recs.append({'pid': q['pid'], 'query': q['query'], 'units': units})
    return recs
bank_recs = build_units(bank)
# negative control: 1-based stored vs recomputed 0-based must not match
neg1 = sum(1 for q in bank if sorted(int(x) for x in q['acc1']) == sorted(cid + 1 for cid, c in chunks.items() if c['doc_id'] == q['A_doc'] and N(q['quote1']) in N(c['text'])))
print('gold verify ok; 1-based negative control matches', neg1, '/24 (expect 0)')

# Embedding (MiniLM max_seq 256, same as P2R-5)
mini = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2', device=DEV)
mini.max_seq_length = 256; mini.tokenizer.model_max_length = 256
texts = [c['heading'] + '\n' + c['text'] for c in chunks.values()]
emb = mini.encode(texts, batch_size=64, normalize_embeddings=True, show_progress_bar=False).astype(np.float32)
print('embedding shape', emb.shape)

# BM25 heading+text, jieba frozen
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
        out.sort(key=lambda x: (-x[1], x[0])); return out[:k]
bm25 = BM25(texts)

def dense_scores(q_zh):
    qv = mini.encode([q_zh], normalize_embeddings=True, show_progress_bar=False)[0].astype(np.float32)
    sims = emb @ qv
    order = sorted(range(len(sims)), key=lambda c: (-float(sims[c]), c))
    return order, {c: float(sims[c]) for c in range(len(sims))}

def rrf_from_lists(lists, k=60, depth=50):
    sc = {}
    for lst in lists:
        for rank, idx in enumerate(lst, 1):
            sc[idx] = sc.get(idx, 0.0) + 1.0 / (k + rank)
    return sorted(sc.items(), key=lambda x: (-x[1], x[0]))[:depth]

# Reproduction check: P2R-5 D on final24 must match saved top5/top50 exactly
rep_mismatch = []
for q in final24:
    pid = q['pid']
    d_order, _ = dense_scores(q['query'])
    d50 = d_order[:50]
    b50 = [i for i, _ in bm25.top(final24_en[pid], 50)]
    rrf = [i for i, _ in rrf_from_lists([d50, b50], 60, 50)]
    saved = p2r5_map[pid]
    if rrf[:5] != saved['top5_ids'] or rrf[:50] != saved['top50_ids']:
        rep_mismatch.append(pid)
print('reproduction mismatch', len(rep_mismatch), rep_mismatch[:5])
if rep_mismatch:
    raise SystemExit('reproduction check failed -> STOP')

def make_arm(name, top_lists, B):
    per = []
    for rec, ids in zip(bank_recs, top_lists):
        covs = {}
        for k in (5, 10, 50):
            t = set(ids[:k]); u = [bool(t & set(x['acceptable'])) for x in rec['units']]
            docs_ret = {chunks[c]['doc_id'] for c in t}; gd = {x['doc_id'] for x in rec['units']}
            covs[k] = {'all': int(all(u)), 'cov': sum(u), 'recall': sum(u)/len(u), 'any': int(any(u)), 'doc_rep': int(gd <= docs_ret)}
        per.append({'pid': rec['pid'], 'cov': covs, 'top5_ids': ids[:5], 'top10_ids': ids[:10], 'top50_ids': ids[:50],
                    'unit_first_ranks': [next((i+1 for i, c in enumerate(ids[:B]) if c in set(u['acceptable'])), None) for u in rec['units']]})
    tot = sum(len(r['units']) for r in bank_recs)
    def agg(key, k): return round(sum(x['cov'][k][key] for x in per)/len(per)*100, 2)
    m = {'arm': name, 'n': len(per), 'B': B, 'definition_version': 'rag-def-v3-20261224',
         'all_required_units@5': sum(x['cov'][5]['all'] for x in per),
         'all_required_units@10': sum(x['cov'][10]['all'] for x in per),
         'unit_recall_micro@5': round(sum(x['cov'][5]['cov'] for x in per)/tot*100, 2),
         'unit_recall_macro@5': round(sum(x['cov'][5]['recall'] for x in per)/len(per)*100, 2),
         'any_unit@5': sum(x['cov'][5]['any'] for x in per),
         'doc_represented@5': sum(x['cov'][5]['doc_rep'] for x in per),
         'candidate_all_units@50': sum(x['cov'][50]['all'] for x in per),
         'candidate_unit_recall_micro@50': round(sum(x['cov'][50]['cov'] for x in per)/tot*100, 2),
         'candidate_any_unit@50': sum(x['cov'][50]['any'] for x in per),
         'doc_coverage@B': sum(x['cov'][50]['doc_rep'] for x in per)}
    return m, per

# Full-query D_B50 and D_B100 on bank
d_full = {}; bm_full = {}
for q in bank:
    pid = q['pid']
    d_order, _ = dense_scores(q['query']); d_full[pid] = d_order
    bm_full[pid] = [i for i, _ in bm25.top(queries_en[pid], 100)]
D_B50 = []
D_B100 = []
for q in bank:
    pid = q['pid']
    D_B50.append([i for i, _ in rrf_from_lists([d_full[pid][:50], bm_full[pid][:50]], 60, 50)])
    D_B100.append([i for i, _ in rrf_from_lists([d_full[pid][:100], bm_full[pid][:100]], 60, 100)])

# Subquery retrieval per pid
sub_lists = {}
for q in bank:
    pid = q['pid']; s = subq_en[pid]
    for which, zh, en in [('S1', decomp[pid]['s1'], s['s1_en']), ('S2', decomp[pid]['s2'], s['s2_en'])]:
        d_order, _ = dense_scores(zh)
        b = [i for i, _ in bm25.top(en, 50)]
        sub_lists[(pid, which)] = [i for i, _ in rrf_from_lists([d_order[:50], b], 60, 50)]

def merge_a2(l1, l2, fill5, fill10, fill50):
    top5 = []
    for seq in ['S1r1','S2r1','S1r2','S2r2','S1r3']:
        c = l1 if seq.startswith('S1') else l2
        rank = int(seq[-1])
        if rank <= len(c) and c[rank-1] not in top5: top5.append(c[rank-1])
        if len(top5) == 5: break
    for c in fill5:
        if len(top5) >= 5: break
        if c not in top5: top5.append(c)
    top10 = []
    for r in range(1, 6):
        for c in (l1, l2):
            if r <= len(c) and c[r-1] not in top10: top10.append(c[r-1])
            if len(top10) == 10: break
        if len(top10) == 10: break
    for c in fill10:
        if len(top10) >= 10: break
        if c not in top10: top10.append(c)
    top50 = []
    for r in range(1, 26):
        for c in (l1, l2):
            if r <= len(c) and c[r-1] not in top50: top50.append(c[r-1])
            if len(top50) == 50: break
        if len(top50) == 50: break
    for c in fill50:
        if len(top50) >= 50: break
        if c not in top50: top50.append(c)
    return top5, top10, top50

A2 = []; A2_swap = []; slot_audit = []
for i, q in enumerate(bank):
    pid = q['pid']; l1 = sub_lists[(pid, 'S1')]; l2 = sub_lists[(pid, 'S2')]
    fill5 = D_B50[i][:5]; fill10 = D_B50[i][:10]; fill50 = D_B50[i][:50]
    t5, t10, t50 = merge_a2(l1, l2, fill5, fill10, fill50)
    A2.append(t5 + t10[5:] + t50[10:])
    sw5, sw10, sw50 = merge_a2(l2, l1, fill5, fill10, fill50)
    A2_swap.append(sw5 + sw10[5:] + sw50[10:])
    slot_audit.append({'pid': pid, 'top5': t5, 'fill5_n': sum(1 for c in t5 if c not in (l1[:3]+l2[:2])), 'top10': t10, 'top50': t50,
                       'decomp_s1': l1[:5], 'decomp_s2': l2[:5], 'fill5_ids': fill5})
# D_dup sanity: S1=S2=full-query D_B50 top50; A2 merge top5/top10 must equal D_B50
dup_ok = True
for i in range(len(bank)):
    f50 = D_B50[i]
    t5, t10, t50 = merge_a2(f50, f50, f50[:5], f50[:10], f50[:50])
    if t5 != f50[:5] or t10 != f50[:10]: dup_ok = False
print('D_dup sanity', dup_ok)

# Metrics
mD50, detD50 = make_arm('D_B50', D_B50, 50)
mD100, detD100 = make_arm('D_B100', D_B100, 100)
mA2, detA2 = make_arm('A2_decomp', A2, 50)
mSwap, detSwap = make_arm('A2_swap_sensitivity', A2_swap, 50)
# candidate@100 for D_B100 and A2 union
def candidate_all100(rec, ids):
    t = set(ids[:100]); return int(all(t & set(u['acceptable']) for u in rec['units']))
def union_all100(rec, l1, l2):
    t = set(l1[:50]) | set(l2[:50]); return int(all(t & set(u['acceptable']) for u in rec['units']))
mD100['candidate_all_units@100'] = sum(candidate_all100(r, ids) for r, ids in zip(bank_recs, D_B100))
union_all = [union_all100(r, sub_lists[(r['pid'],'S1')], sub_lists[(r['pid'],'S2')]) for r in bank_recs]
mA2['union_candidate_all_units@100'] = sum(union_all)
# primary comparison counts
primary_a2 = mD100 and mA2['all_required_units@5']
delta_D100 = [detA2[i]['cov'][5]['all'] - detD100[i]['cov'][5]['all'] for i in range(len(bank))]
delta_D50 = [detA2[i]['cov'][5]['all'] - detD50[i]['cov'][5]['all'] for i in range(len(bank))]
res = {'meta': {'bank': 'p2r6b_bank.json', 'n_bank': len(bank), 'units': 48,
                'D_dup_sanity': dup_ok, 'reproduction_mismatch': rep_mismatch,
                'neg_1based_matches': neg1, 'fallback_n': 0,
                'primary_contrast': 'A2 all_required_units@5 vs D_B100 all_required_units@5;B=100 (matched raw budget 200; query-side 2x disclosed)'},
       'arms': {'D_B50': {'metrics': mD50, 'details': detD50},
                'D_B100': {'metrics': mD100, 'details': detD100},
                'A2_decomp': {'metrics': mA2, 'details': detA2},
                'A2_swap_sensitivity': {'metrics': mSwap, 'details': detSwap}},
       'paired': {'A2_minus_D100_all5': {'delta_sum': sum(delta_D100), 'gained': sum(1 for d in delta_D100 if d==1), 'lost': sum(1 for d in delta_D100 if d==-1), 'tie': sum(1 for d in delta_D100 if d==0), 'per_item': delta_D100},
                  'A2_minus_D50_all5': {'delta_sum': sum(delta_D50), 'gained': sum(1 for d in delta_D50 if d==1), 'lost': sum(1 for d in delta_D50 if d==-1), 'tie': sum(1 for d in delta_D50 if d==0), 'per_item': delta_D50},
                  'union_all100_n': sum(union_all)},
       'slot_audit': slot_audit}
json.dump(res, open('p2r7_retrieval_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps({k: v['metrics'] for k,v in res['arms'].items()}, ensure_ascii=False, indent=1))
print('paired', res['paired'])

# markdown report
lines = ['# P2R-7 比较型分解检索诊断（P2R-6B bank；探索性，非 confirmatory）', '',
         '| arm | all_required_units@5 | all@10 | candidate_all@50 | candidate_unit_recall@50 | any_unit@5 | doc_represented@5 |',
         '|---|---:|---:|---:|---:|---:|---:|']
for name in ['D_B50','D_B100','A2_decomp','A2_swap_sensitivity']:
    m = res['arms'][name]['metrics']
    lines.append(f"| {name} | {m['all_required_units@5']}/24 | {m['all_required_units@10']}/24 | {m['candidate_all_units@50']}/24 | {m['candidate_unit_recall_micro@50']}% | {m['any_unit@5']}/24 | {m['doc_represented@5']}/24 |")
lines += ['', '## Paired', '', '```json', json.dumps(res['paired'], ensure_ascii=False, indent=1), '```', '', '## Meta', '', '```json', json.dumps(res['meta'], ensure_ascii=False, indent=1), '```']
open('p2r7_retrieval_report.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('wrote')
