# -*- coding: utf-8 -*-
"""Re-score retrieval result files against per-corpus annotations (0-based ids).

Canonical primary metric: `gold_doc_keyword_chunk_hit@k`
= 1[top-k chunk ids intersect acceptable_chunks(corpus,query) != empty],
where acceptable_chunks = chunks of gold_doc containing the gold keyword substring.
This is a keyword-anchored operational hit, NOT semantic evidence recall and NOT
answer accuracy.

Also reports:
- doc_first_occ_hit@5: gold_doc rank <=5 among distinct docs ordered by first
  occurrence in the full top-50 chunk candidate list (not top-5-chunk doc hit).
- keyword_in_top5: legacy keyword containment anywhere in top-5 chunks.
- redundancy: unique docs in top5, repeat slot rate, and number of acceptable
  gold chunks occupying top5 slots (near-duplicate/overlap evidence slots).
- paired comparisons: bootstrap 95% CI + exact McNemar p + BH q across all
  exploratory comparisons (uncorrected p also kept).
"""
import json, pathlib, math, random

OUT = pathlib.Path(__file__).resolve().parent

RUNS = [
    ('old55', 'orig28', 'results_500_bge.json'),
    ('old55', 'orig28', 'results_500_bge_bgererank.json'),
    ('old55', 'paraphrase28', 'results_500_bge_paraphrase.json'),
    ('old55', 'paraphrase28', 'results_500_bge_bgererank_paraphrase.json'),
    ('old55', 'new22', 'results_new22_mmarco.json'),
    ('old55', 'new22', 'results_new22_bgererank.json'),
    ('old77', 'expanded22', 'results_expanded22_mmarco.json'),
    ('old77', 'orig28', 'results_expanded_original28_mmarco.json'),
    ('v2_55', 'orig28', 'results_v2_55_orig28_mmarco.json'),
    ('v2_55', 'orig28', 'results_v2_55_orig28_bgererank.json'),
    ('v2_55', 'paraphrase28', 'results_v2_55_para28_mmarco.json'),
    ('v2_55', 'new22', 'results_v2_55_new22_mmarco.json'),
    ('v2_77', 'expanded22', 'results_v2_77_expanded22_mmarco.json'),
    ('v2_77', 'orig28', 'results_v2_77_orig28_mmarco.json'),
    ('c300_55', 'orig28', 'results_300_orig28_mmarco.json'),
    ('c800_55', 'orig28', 'results_800_orig28_mmarco.json'),
    ('ov0_55', 'orig28', 'results_ov0_orig28_mmarco.json'),
    ('ov0_55', 'paraphrase28', 'results_ov0_para28_mmarco.json'),
]

CORPUS_DB = {
    'old55': 'rag_500_bge.db', 'v2_55': 'rag_500_bge_v2.db',
    'old77': 'rag_expanded_bge.db', 'v2_77': 'rag_expanded_bge_v2.db',
    'c300_55': 'rag_300_bge_v2.db', 'c800_55': 'rag_800_bge_v2.db',
    'ov0_55': 'rag_500_ov0_bge_v2.db',
}

ann = {}
for line in (OUT / 'queries_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if not line.strip():
        continue
    r = json.loads(line)
    ann[(r['corpus'], r['set'], r['id'])] = r

_docmaps = {}
def docmap(corpus):
    if corpus in _docmaps:
        return _docmaps[corpus]
    import sqlite3
    p = OUT / CORPUS_DB[corpus]
    if not p.exists():
        _docmaps[corpus] = {}
        return {}
    con = sqlite3.connect(p)
    m = {cid - 1: doc for cid, doc in con.execute('select id,doc_id from chunks')}
    con.close()
    _docmaps[corpus] = m
    return m


def hit_vectors(details, corpus, aset):
    ids=[]; k1=[]; k5=[]; d5=[]; kw5=[]; excluded=[]
    uniq=[]; rep=[]; goldslots=[]
    dm = docmap(corpus)
    for d in details:
        a = ann.get((corpus, aset, d['id']))
        if not a or not a['acceptable_chunks']:
            excluded.append(d['id']); continue
        acc = set(a['acceptable_chunks'])
        top5 = list(d.get('top5_ids', []))
        ids.append(d['id'])
        k1.append(int(bool(top5) and top5[0] in acc))
        k5.append(int(bool(set(top5) & acc)))
        rank = d.get('first_gold_rank', d.get('doc_first_occ_rank', 0))
        d5.append(int(bool(rank) and rank <= 5))
        kw5.append(int(bool(d.get('keyword_in_top5', d.get('evidence_hit@5')))))
        docs = [dm.get(i) for i in top5 if dm.get(i) is not None]
        u = len(set(docs))
        uniq.append(u)
        rep.append((len(docs) - u) / len(docs) if docs else 0.0)
        goldslots.append(sum(1 for i in top5 if i in acc))
    return dict(ids=ids, k1=k1, k5=k5, d5=d5, kw5=kw5, excluded=excluded,
                uniq=uniq, rep=rep, goldslots=goldslots)

def mcnemar_exact(a_only, b_only):
    n = a_only + b_only
    if n == 0:
        return 1.0
    k = min(a_only, b_only)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n)
    return min(1.0, 2 * tail)

def paired(a, b, seed=20261223, B=5000):
    n = len(a); assert len(b) == n
    a_only = sum(1 for x, y in zip(a, b) if x == 1 and y == 0)
    b_only = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    diffs = [a[i] - b[i] for i in range(n)]
    rng = random.Random(seed)
    boots = []
    for _ in range(B):
        s = 0.0
        for _ in range(n):
            s += diffs[rng.randrange(n)]
        boots.append(s / n)
    boots.sort()
    lo = boots[int(0.025 * (B - 1))]; hi = boots[int(0.975 * (B - 1))]
    return {'n': n, 'a_rate': round(sum(a)/n*100, 2), 'b_rate': round(sum(b)/n*100, 2),
            'diff_pp': round((sum(a)-sum(b))/n*100, 2),
            'ci95_low_pp': round(lo*100, 2), 'ci95_high_pp': round(hi*100, 2),
            'a_only': a_only, 'b_only': b_only, 'mcnemar_exact_p': round(mcnemar_exact(a_only, b_only), 4)}

def bh_adjust(ps):
    n = len(ps)
    if n == 0:
        return []
    order = sorted(range(n), key=lambda i: ps[i])
    q = [1.0] * n
    prev = 1.0
    for rank_idx in range(n - 1, -1, -1):
        i = order[rank_idx]
        val = min(prev, ps[i] * n / (rank_idx + 1))
        q[i] = round(val, 4)
        prev = val
    return q

out = {}; lines = ['# 检索结果评估（canonical: gold_doc_keyword_chunk_hit；0-based ids）', '',
                   '主指标 `gold_doc_keyword_chunk_hit@k` = top-k chunk 是否命中 gold_doc 内含 gold_keyword 的 acceptable chunk；是 keyword-anchored 操作性命中，不是 semantic evidence recall / answer accuracy。',
                   '',
                   '| corpus | set | result file | method | n | excl | kwd_chunk_hit@1 | kwd_chunk_hit@5 | doc_first_occ_hit@5 | keyword@5 | top5_unique_docs | gold_chunk_slots@5 |',
                   '|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|']
vecs = {}
for corpus, aset, rf in RUNS:
    p = OUT / rf
    if not p.exists():
        continue
    data = json.loads(p.read_text(encoding='utf-8'))
    out[rf] = {}
    for method in ['dense', 'bm25', 'hybrid_rrf', 'hybrid_rerank']:
        if method not in data:
            continue
        details = data[method]['details']
        hv = hit_vectors(details, corpus, aset)
        ids = hv['ids']; n = len(ids)
        m = {'n': n, 'excluded': hv['excluded'],
             'gold_doc_keyword_chunk_hit@1': round(sum(hv['k1'])/n*100, 2) if n else None,
             'gold_doc_keyword_chunk_hit@5': round(sum(hv['k5'])/n*100, 2) if n else None,
             'doc_first_occ_hit@5': round(sum(hv['d5'])/n*100, 2) if n else None,
             'keyword_in_top5': round(sum(hv['kw5'])/n*100, 2) if n else None,
             'top5_unique_docs_mean': round(sum(hv['uniq'])/n, 2) if n else None,
             'top5_repeat_slot_rate_pct': round(sum(hv['rep'])/n*100, 2) if n else None,
             'top5_gold_acceptable_slots_mean': round(sum(hv['goldslots'])/n, 2) if n else None}
        out[rf][method] = m
        vecs[(corpus, aset, rf, method)] = hv
        lines.append(f"| {corpus} | {aset} | {rf} | {method} | {n} | {','.join(hv['excluded']) or '-'} | "
                     f"{m['gold_doc_keyword_chunk_hit@1']}% | {m['gold_doc_keyword_chunk_hit@5']}% | "
                     f"{m['doc_first_occ_hit@5']}% | {m['keyword_in_top5']}% | "
                     f"{m['top5_unique_docs_mean']} | {m['top5_gold_acceptable_slots_mean']} |")

pairs = []
for corpus, aset, rf in RUNS:
    if not (OUT / rf).exists():
        continue
    for a_m, b_m in [('hybrid_rerank', 'hybrid_rrf'), ('hybrid_rerank', 'bm25'),
                     ('bm25', 'dense'), ('hybrid_rrf', 'dense')]:
        ka = (corpus, aset, rf, a_m); kb = (corpus, aset, rf, b_m)
        if ka in vecs and kb in vecs:
            ia = vecs[ka]['ids']; ib = vecs[kb]['ids']
            assert ia == ib, (rf, a_m, b_m)
            r = paired(vecs[ka]['k5'], vecs[kb]['k5'])
            pairs.append({'comparison': f'{a_m} vs {b_m}', 'corpus': corpus, 'set': aset,
                          'file_a': rf, 'file_b': rf, **r})

keys = sorted({(c, s) for (c, s, f, m) in vecs if m == 'hybrid_rerank'})
for c, s in keys:
    fs = [f for (cc, ss, f, m) in vecs if cc == c and ss == s and m == 'hybrid_rerank']
    for i in range(len(fs)):
        for j in range(i + 1, len(fs)):
            fa, fb = fs[i], fs[j]
            ia = vecs[(c, s, fa, 'hybrid_rerank')]['ids']
            ib = vecs[(c, s, fb, 'hybrid_rerank')]['ids']
            if ia != ib:
                continue
            pairs.append({'comparison': 'hybrid_rerank (file A vs file B)', 'corpus': c, 'set': s,
                          'file_a': fa, 'file_b': fb,
                          **paired(vecs[(c, s, fa, 'hybrid_rerank')]['k5'], vecs[(c, s, fb, 'hybrid_rerank')]['k5'])})

qs = bh_adjust([r['mcnemar_exact_p'] for r in pairs])
for r, q in zip(pairs, qs):
    r['bh_q_all_exploratory'] = q

(OUT / 'annotation_eval.json').write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8')
(OUT / 'annotation_eval.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
(OUT / 'paired_comparisons.json').write_text(json.dumps(pairs, ensure_ascii=False, indent=2), encoding='utf-8')
plines = ['# 配对比较（gold_doc_keyword_chunk_hit@5，bootstrap 5000 次，McNemar exact）', '',
          '> 所有比较均为探索性：未按 fact-family 聚类（orig28 与 paraphrase28 共享事实）、未做独立盲测；`q_BH(all)` 是对本表所有比较的 BH 校正，不能替代预注册。',
          '',
          '| corpus | set | comparison | file A | file B | n | A% | B% | diff pp | 95% CI | a_only/b_only | McNemar p | q_BH(all) |',
          '|---|---|---|---|---|---:|---:|---:|---:|---|---|---:|---:|']
for r in pairs:
    plines.append(f"| {r['corpus']} | {r['set']} | {r['comparison']} | {r['file_a']} | {r['file_b']} | {r['n']} | "
                  f"{r['a_rate']}% | {r['b_rate']}% | {r['diff_pp']:+} | [{r['ci95_low_pp']:+}, {r['ci95_high_pp']:+}] | "
                  f"{r['a_only']}/{r['b_only']} | {r['mcnemar_exact_p']} | {r['bh_q_all_exploratory']} |")
(OUT / 'paired_comparisons.md').write_text('\n'.join(plines) + '\n', encoding='utf-8')
print('\n'.join(lines))
print('\n'.join(plines[:1]))
