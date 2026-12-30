# -*- coding: utf-8 -*-
"""P2R-14 external-bank metrics (old P2R-6B bank; Python 3.14; exploratory)."""
import json, random, hashlib, sqlite3
from collections import Counter, defaultdict
from definitions_v3 import N

raw = json.load(open('p2r14_retrieval_raw.json', encoding='utf-8'))
gold = json.load(open('p2r14_gold_units.json', encoding='utf-8'))
bank_list = json.load(open('p2r6b_bank.json', encoding='utf-8'))
bank = {q['pid']: q for q in bank_list}
per = raw['per_query']; PIDS = [q['pid'] for q in bank_list]
assert sorted(per.keys()) == sorted(PIDS) and len(PIDS) == 24
units_by_pid = defaultdict(list)
for u in gold['units']: units_by_pid[u['pid']].append(u)
for p in PIDS: assert len(units_by_pid[p]) == 2
all_docs = sorted({d for q in bank.values() for d in (q['A_doc'], q['B_doc'])})
assert len(all_docs) == 46
shared_docs = set(gold['shared_docs']); shared_doc_pairs = {p for p in PIDS if bank[p]['A_doc'] in shared_docs or bank[p]['B_doc'] in shared_docs}
# shared acceptable chunks -> queries
acc_to_units = defaultdict(list)
for u in gold['units']:
    for c in u['acceptable']: acc_to_units[c].append(u['pid'])
shared_chunks = {c: sorted(set(ps)) for c, ps in acc_to_units.items() if len(set(ps)) > 1}
shared_chunk_pairs = {p for ps in shared_chunks.values() for p in ps}
multi_units_pids = sorted({u['pid'] for u in gold['units'] if len(u['acceptable']) > 1})
con = sqlite3.connect('rag_p2_arxiv_bge.db')
ch_doc = {cid-1: (doc, txt) for cid, doc, txt in con.execute('select id, doc_id, text from chunks')}; con.close()

def acc_set(p): return set(c for u in units_by_pid[p] for c in u['acceptable'])
def gold_docs(p): return {u['doc_id'] for u in units_by_pid[p]}
def unit_cov(ids, p):
    t = set(ids); return [bool(t & set(u['acceptable'])) for u in units_by_pid[p]]

# actual gold recompute + cross-check gold vs bank (not self-referential)
gold_ok = 0; gold_1based_match = 0; gold_bank_match = 0
for p in PIDS:
    for u in units_by_pid[p]:
        q = bank[p]
        bq = q['quote1'] if u['label'] == 'A' else q['quote2']
        bd = q['A_doc'] if u['label'] == 'A' else q['B_doc']
        ba = sorted(int(x) for x in (q['acc1'] if u['label'] == 'A' else q['acc2']))
        assert u['quote'] == bq and u['doc_id'] == bd and sorted(u['acceptable']) == ba
        gold_bank_match += 1
        acc0 = sorted(c for c, (d, txt) in ch_doc.items() if d == u['doc_id'] and N(u['quote']) in N(txt))
        acc1 = sorted(c+1 for c, (d, txt) in ch_doc.items() if d == u['doc_id'] and N(u['quote']) in N(txt))
        assert acc0 == sorted(u['acceptable']) and acc0
        gold_ok += 1
        if acc1 == ba: gold_1based_match += 1
assert gold_ok == 48 and gold_bank_match == 48 and gold_1based_match == 0, (gold_ok, gold_bank_match, gold_1based_match)

ARMS = ['EN_RRF_B100', 'EN_RRF_rerank_B100', 'ZH_RRF_B100', 'BM25_only_B100']
arm_lists = {a: {} for a in ARMS}
for p in PIDS:
    x = per[p]
    assert x['EN_RRF_B100'] == x['EN_RRF_B100'][:100] and len(x['EN_RRF_B100']) == 100
    assert x['rerank_top100'] == x['rerank_top100'][:100] and len(x['rerank_top100']) == 100
    assert set(x['EN_RRF_B100']) == set(x['rerank_top100'])
    arm_lists['EN_RRF_B100'][p] = x['EN_RRF_B100'][:100]
    arm_lists['EN_RRF_rerank_B100'][p] = x['rerank_top100'][:100]
    arm_lists['ZH_RRF_B100'][p] = x['ZH_RRF_B100'][:100]
    arm_lists['BM25_only_B100'][p] = x['bm25_top100'][:100]

def eval_arm(arm):
    rows = {}
    for p in PIDS:
        ids = arm_lists[arm][p]; cand = ids
        u5 = unit_cov(ids[:5], p); u10 = unit_cov(ids[:10], p); uc = unit_cov(cand, p)
        gd = gold_docs(p); acc = acc_set(p); docs5 = {ch_doc[c][0] for c in ids[:5]}
        rows[p] = {
            'all5': int(all(u5)), 'all10': int(all(u10)), 'cov5': sum(u5), 'recall5': sum(u5)/2,
            'cov10': sum(u10), 'recall10': sum(u10)/2, 'any5': int(any(u5)), 'any10': int(any(u10)),
            'doc_represented5': int(gd <= docs5), 'doc_represented10': int(gd <= {ch_doc[c][0] for c in ids[:10]}),
            'doc_coverage_cand': int(gd <= {ch_doc[c][0] for c in cand}),
            'candidate_all': int(all(uc)), 'candidate_cov': sum(uc), 'candidate_recall': sum(uc)/2,
            'unit_first_rank_top50': [next((i+1 for i, c in enumerate(ids[:50]) if c in set(u['acceptable'])), None) for u in units_by_pid[p]],
            'unit_first_rank_top100': [next((i+1 for i, c in enumerate(ids[:100]) if c in set(u['acceptable'])), None) for u in units_by_pid[p]],
            'top5_unique_docs': len(docs5), 'repeat_slot_rate': 1 - len(docs5)/5,
            'gold_acceptable_slots': sum(1 for c in ids[:5] if c in acc),
            'non_gold_doc_slots': sum(1 for c in ids[:5] if ch_doc[c][0] not in gd),
        }
    return rows

arm_rows = {a: eval_arm(a) for a in ARMS}

def summarize(arm):
    rows = arm_rows[arm]; n = 24
    def mean(k): return round(sum(rows[p][k] for p in PIDS)/n, 4)
    return {'arm': arm, 'n': n, 'units': 48, 'candidate_pool_label': 'B=100',
            'all_required_units@5': sum(rows[p]['all5'] for p in PIDS),
            'all_required_units@5_pct': round(100*sum(rows[p]['all5'] for p in PIDS)/n, 2),
            'all_required_units@10': sum(rows[p]['all10'] for p in PIDS),
            'all_required_units@10_pct': round(100*sum(rows[p]['all10'] for p in PIDS)/n, 2),
            'unit_recall_micro@5_pct': round(100*sum(rows[p]['cov5'] for p in PIDS)/48, 2),
            'unit_recall_macro@5_pct': round(100*sum(rows[p]['recall5'] for p in PIDS)/n, 2),
            'unit_recall_micro@10_pct': round(100*sum(rows[p]['cov10'] for p in PIDS)/48, 2),
            'any_unit@5': sum(rows[p]['any5'] for p in PIDS), 'any_unit@10': sum(rows[p]['any10'] for p in PIDS),
            'doc_represented@5': sum(rows[p]['doc_represented5'] for p in PIDS),
            'doc_represented@10': sum(rows[p]['doc_represented10'] for p in PIDS),
            'candidate_all_units': sum(rows[p]['candidate_all'] for p in PIDS),
            'candidate_unit_recall_micro_pct': round(100*sum(rows[p]['candidate_cov'] for p in PIDS)/48, 2),
            'doc_coverage_candidate_pool': sum(rows[p]['doc_coverage_cand'] for p in PIDS),
            'unit_first_rank_top50_none_n': sum(1 for p in PIDS for x in rows[p]['unit_first_rank_top50'] if x is None),
            'unit_first_rank_top100_none_n': sum(1 for p in PIDS for x in rows[p]['unit_first_rank_top100'] if x is None),
            'top5_unique_docs_mean': mean('top5_unique_docs'), 'top5_repeat_slot_rate_mean': mean('repeat_slot_rate'),
            'top5_gold_acceptable_slots_mean': mean('gold_acceptable_slots'), 'non_gold_doc_slots_mean': mean('non_gold_doc_slots')}

B = 5000; SEED = 20261241
def percentile(v, q): return v[int(q*(len(v)-1))]

def contrast_stats(arm, ref, metric):
    diffs = []; ya = {}; yr = {}
    for p in PIDS:
        ya[p] = arm_rows[arm][p][metric]; yr[p] = arm_rows[ref][p][metric]; diffs.append(ya[p]-yr[p])
    a = sum(1 for p in PIDS if ya[p] == 1 and yr[p] == 1); b = sum(1 for p in PIDS if ya[p] == 1 and yr[p] == 0)
    c = sum(1 for p in PIDS if ya[p] == 0 and yr[p] == 1); d = sum(1 for p in PIDS if ya[p] == 0 and yr[p] == 0)
    assert a+b+c+d == 24
    bq = [p for p in PIDS if ya[p] == 1 and yr[p] == 0]; cq = [p for p in PIDS if ya[p] == 0 and yr[p] == 1]
    delta0 = sum(diffs)/24
    rng = random.Random(SEED); qboot = [sum(diffs[rng.randrange(24)] for _ in range(24))/24 for _ in range(B)]; qboot.sort()
    rng = random.Random(SEED); ph = []; phden = []; zph = 0
    for _ in range(B):
        wa = Counter(rng.choice(all_docs) for _ in range(len(all_docs))); wb = Counter(rng.choice(all_docs) for _ in range(len(all_docs)))
        num = den = 0.0
        for p in PIDS:
            w = wa[bank[p]['A_doc']] * wb[bank[p]['B_doc']]
            if w: num += w*(ya[p]-yr[p]); den += w
        if den == 0: zph += 1
        else: ph.append(num/den); phden.append(den)
    ph.sort()
    rng = random.Random(SEED); nd = []; ndden = []; znd = 0
    for _ in range(B):
        wd = Counter(rng.choice(all_docs) for _ in range(len(all_docs)))
        num = den = 0.0
        for p in PIDS:
            w = wd[bank[p]['A_doc']] * wd[bank[p]['B_doc']]
            if w: num += w*(ya[p]-yr[p]); den += w
        if den == 0: znd += 1
        else: nd.append(num/den); ndden.append(den)
    nd.sort()
    def lodo_doc():
        vals = []
        for u in all_docs:
            rem = [p for p in PIDS if bank[p]['A_doc'] != u and bank[p]['B_doc'] != u]
            if rem: vals.append((round(sum(ya[p]-yr[p] for p in rem)/len(rem)*100, 2), len(rem), u))
        vals.sort(key=lambda z: z[0]); lo, hi = vals[0], vals[-1]
        sf = (lo[0] < 0) if delta0 > 0 else ((hi[0] > 0) if delta0 < 0 else any(z[0] != 0 for z in vals))
        return {'min': list(lo), 'max': list(hi), 'n_docs': len(vals), 'sign_flip': bool(sf), 'hit_zero': any(z[0] == 0 for z in vals),
                'n_rem_dist': {str(k): sum(1 for z in vals if z[1] == k) for k in sorted(set(z[1] for z in vals))}, 'full': [list(z) for z in vals]}
    lodo_d = lodo_doc()
    dq = bq + cq; parent = {p: p for p in dq}
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry: parent[rx] = ry
    for i, p1 in enumerate(dq):
        for p2 in dq[i+1:]:
            if {bank[p1]['A_doc'], bank[p1]['B_doc']} & {bank[p2]['A_doc'], bank[p2]['B_doc']}: union(p1, p2)
    comps = len({find(p) for p in dq})
    udocs = set()
    for p in dq: udocs |= {bank[p]['A_doc'], bank[p]['B_doc']}
    eff = comps
    return {
        'arm': arm, 'ref': ref, 'metric': metric, 'n': 24, 'a': a, 'b': b, 'c': c, 'd': d, 'tie': a+d,
        'delta_sum': sum(diffs), 'delta_pp': round(delta0*100, 2),
        'b_queries': [{'pid': p, 'A_doc': bank[p]['A_doc'], 'B_doc': bank[p]['B_doc']} for p in bq],
        'c_queries': [{'pid': p, 'A_doc': bank[p]['A_doc'], 'B_doc': bank[p]['B_doc']} for p in cq],
        'per_query_delta': {p: ya[p]-yr[p] for p in PIDS},
        'mcnemar_p': None, 'mcnemar_reason': 'not_computed_by_design',
        'query_bootstrap_CI_unclustered_display': {
            'ci95_pp': [round(percentile(qboot, .025)*100, 2), round(percentile(qboot, .975)*100, 2)],
            'mean_pp': round(sum(qboot)/len(qboot)*100, 2), 'frac_positive': round(sum(x > 0 for x in qboot)/len(qboot), 3),
            'B': B, 'seed': SEED, 'tag': 'unclustered_display', 'all_zero': all(x == 0 for x in diffs)},
        'pigeonhole_CI_doc_cluster_sensitivity_posthoc': {
            'weighted_diff_pp': round(sum(ph)/len(ph)*100, 2) if ph else None,
            'ci95_pp': [round(percentile(ph, .025)*100, 2), round(percentile(ph, .975)*100, 2)] if ph else None,
            'frac_positive': round(sum(x > 0 for x in ph)/len(ph), 3) if ph else None,
            'zero_weight_draws': zph, 'B': B, 'seed': SEED, 'support': f'all {len(all_docs)} unique docs (A/B each 46 draws)',
            'denom_min_med_max': [round(min(phden), 2), round(sorted(phden)[len(phden)//2], 2), round(max(phden), 2)] if phden else None,
            'tag': 'posthoc_exploratory_sensitivity'},
        'node_single_weight_CI_doc_cluster_sensitivity_posthoc': {
            'weighted_diff_pp': round(sum(nd)/len(nd)*100, 2) if nd else None,
            'ci95_pp': [round(percentile(nd, .025)*100, 2), round(percentile(nd, .975)*100, 2)] if nd else None,
            'frac_positive': round(sum(x > 0 for x in nd)/len(nd), 3) if nd else None,
            'zero_weight_draws': znd, 'B': B, 'seed': SEED, 'support': f'single weight per {len(all_docs)} docs',
            'denom_min_med_max': [round(min(ndden), 2), round(sorted(ndden)[len(ndden)//2], 2), round(max(ndden), 2)] if ndden else None,
            'tag': 'posthoc_exploratory_sensitivity'},
        'topic_cluster_CI_posthoc': {'status': 'topic_cluster_unavailable', 'reason': 'old P2R-6B bank has no topic_batch mapping'},
        'LODO_range_pp': {'doc': lodo_d}, 'discordant': {
            'n_discordant_queries': len(dq), 'b_queries': bq, 'c_queries': cq, 'discordant_unique_docs': len(udocs),
            'discordant_doc_components': comps, 'discordant_shared_docs': len(udocs & shared_docs),
            'discordant_queries_using_reused_doc': sum(1 for p in dq if bank[p]['A_doc'] in shared_docs or bank[p]['B_doc'] in shared_docs),
            'discordant_shared_chunk_queries': sum(1 for p in dq if p in shared_chunk_pairs)},
        'effective_clusters': eff, 'cluster_inference_status': 'exploratory_only',
        'tags': ['external_bank_exploratory_validation', 'exploratory_only', 'descriptive_unclustered']}

contrast = {'all5': contrast_stats('EN_RRF_rerank_B100', 'EN_RRF_B100', 'all5'),
            'all10': contrast_stats('EN_RRF_rerank_B100', 'EN_RRF_B100', 'all10')}

# churn
churn = {}
for p in PIDS:
    b = per[p]['EN_RRF_B100']; r = per[p]['rerank_top100']
    b5, r5 = b[:5], r[:5]
    ulab = {u['label']: u['acceptable'] for u in units_by_pid[p]}
    def first(ids, acc):
        return next((i+1 for i, c in enumerate(ids) if c in set(acc)), None)
    rb = {lab: first(b, ulab[lab]) for lab in ('A', 'B')}; rr = {lab: first(r, ulab[lab]) for lab in ('A', 'B')}
    churn[p] = {'top5_set_churn': len(set(r5)-set(b5)), 'top5_order_churn': sum(1 for x,y in zip(b5,r5) if x!=y),
                'unit_rank_base_top100': rb, 'unit_rank_rerank_top100': rr,
                'unit_rank_delta': {lab: (rr[lab]-rb[lab]) if rb[lab] and rr[lab] else None for lab in ('A','B')}}
churn_summary = {'mean_top5_set_churn': round(sum(v['top5_set_churn'] for v in churn.values())/24,3),
                 'queries_with_top5_set_churn': sum(1 for v in churn.values() if v['top5_set_churn']>0),
                 'mean_top5_order_churn': round(sum(v['top5_order_churn'] for v in churn.values())/24,3),
                 'unit_rank_delta_counts': Counter(d for v in churn.values() for d in v['unit_rank_delta'].values() if d is not None)}

def subset_contrast(arm, ref, subset, metric='all5'):
    ss = [p for p in PIDS if p in subset]; n = len(ss)
    if n == 0: return {'n':0,'arm_hits':None,'ref_hits':None,'b':None,'c':None,'tie':None,'delta':None,'delta_pp':None,'evaluable':False}
    ah = sum(arm_rows[arm][p][metric] for p in ss); rh = sum(arm_rows[ref][p][metric] for p in ss)
    b = sum(1 for p in ss if arm_rows[arm][p][metric]==1 and arm_rows[ref][p][metric]==0)
    c = sum(1 for p in ss if arm_rows[arm][p][metric]==0 and arm_rows[ref][p][metric]==1)
    return {'n':n,'arm_hits':ah,'ref_hits':rh,'b':b,'c':c,'tie':n-b-c,'delta':ah-rh,'delta_pp':round(100*(ah-rh)/n,2),'evaluable':True}

sens = {}
sens['exclude_shared_doc_queries'] = [p for p in PIDS if p not in shared_doc_pairs]
sens['exclude_shared_chunk_queries'] = [p for p in PIDS if p not in shared_chunk_pairs]
for d in sorted(shared_docs): sens['leave_one_shared_doc_out_'+d] = [p for p in PIDS if d not in (bank[p]['A_doc'], bank[p]['B_doc'])]
for c, ps in shared_chunks.items():
    if len(ps) == 2: sens['leave_one_shared_chunk_pair_out_'+'_'.join(ps)] = [p for p in PIDS if p not in ps]
sens['drop_HP13_multi_acceptable'] = [p for p in PIDS if p != 'HP13']
sens['drop_HP31_multi_acceptable'] = [p for p in PIDS if p != 'HP31']
sens['drop_HP13_HP31'] = [p for p in PIDS if p not in ('HP13','HP31')]
sens['exclude_HP03_translation_fail'] = [p for p in PIDS if p != 'HP03']
sens['drop_HP03_HP12_near_dup'] = [p for p in PIDS if p not in ('HP03','HP12')]
sens['drop_HP08_HP32_near_dup'] = [p for p in PIDS if p not in ('HP08','HP32')]
sens['drop_both_near_dup_pairs'] = [p for p in PIDS if p not in ('HP03','HP12','HP08','HP32')]
sensitivities = {}
for sname, ss in sens.items():
    sensitivities[sname] = {'n': len(ss), 'pids': ss,
                           'arm_all5_counts': {a: sum(arm_rows[a][p]['all5'] for p in ss) if ss else None for a in ARMS},
                           'arm_all10_counts': {a: sum(arm_rows[a][p]['all10'] for p in ss) if ss else None for a in ARMS},
                           'contrast_all5': subset_contrast('EN_RRF_rerank_B100', 'EN_RRF_B100', set(ss), 'all5'),
                           'contrast_all10': subset_contrast('EN_RRF_rerank_B100', 'EN_RRF_B100', set(ss), 'all10')}

# unit-level multi-acceptable sensitivity
multi_pids = set(multi_units_pids)
multi_unit_labels = set(gold['multi_acceptable_units'])
unit_metrics = {}
for a in ['EN_RRF_B100', 'EN_RRF_rerank_B100']:
    cov_by_unit = {u['pid'] + '-' + u['label']: bool(set(arm_lists[a][u['pid']][:5]) & set(u['acceptable'])) for u in gold['units']}
    inc_q = [cov_by_unit[u['pid'] + '-' + u['label']] for u in gold['units'] if u['pid'] not in multi_pids]
    exc_q = [cov_by_unit[u['pid'] + '-' + u['label']] for u in gold['units'] if u['pid'] in multi_pids]
    all_u = list(cov_by_unit.values())
    excl_multi_units = [v for k, v in cov_by_unit.items() if k not in multi_unit_labels]
    unit_metrics[a] = {'unit_recall_micro@5_all_48_pct': round(100*sum(all_u)/48, 2),
                       'unit_recall_micro@5_excl_multi_units_46_pct': round(100*sum(excl_multi_units)/46, 2),
                       'unit_recall_micro@5_excl_multi_queries_44_units_pct': round(100*sum(inc_q)/len(inc_q), 2),
                       'unit_recall_micro@5_multi_units_only_pct': round(100*sum(exc_q)/len(exc_q), 2),
                       'multi_units_status': {k: cov_by_unit.get(k) for k in sorted(multi_unit_labels)},
                       'multi_pids': sorted(multi_pids)}

# QC reproduction summary: ZH_RRF vs P2R-7 corrected D_B100 already verified in raw preflight; compute all5
base_repro = {'zh_rrf_mismatch': raw['preflight']['rrf_mismatch_zh'],
              'zh_rrf_top5_top10_top50_24_24': len(raw['preflight']['rrf_mismatch_zh']) == 0}
assert base_repro['zh_rrf_top5_top10_top50_24_24']
assert arm_rows['EN_RRF_B100'][PIDS[0]] is not None

out = {
    'meta': {
        'definition_version': 'rag-def-v3-20261224', 'stats_version': 'rag-stats-v3.1-20261224',
        'prereg': 'p2r14_prereg.md', 'design_label': 'external_bank_exploratory_validation',
        'design_origin': 'post_hoc_after_p2r13_result', 'researcher_df': 'unaccounted_post_hoc_design_selection',
        'blind_to_trigger_evidence': False, 'p2r13_result_visible': True, 'p2r7_result_visible': True,
        'historical_exposure': 'old P2R-6B bank used in P2R-7 translation/decomp/retrieval (D_B100 all@5=11/24, A2=12/24 visible), P2R-8 decomp audit Stop; P2R-7 result visible',
        'selection_policy': 'fixed_single_primary_all_pregistered_reported',
        'p2r11_baseline_reused': False, 'p2r12_baseline_reused': False,
        'bank': 'p2r6b_bank.json', 'bank_sha256': raw['meta']['bank_sha256'], 'gold_sha256': raw['meta']['gold_sha256'],
        'queries_en_sha256': raw['meta']['queries_en_sha256'], 'old_db_sha256': raw['meta']['old_db_sha256'],
        'raw_sha256': hashlib.sha256(open('p2r14_retrieval_raw.json','rb').read()).hexdigest(),
        'stats_seed': SEED, 'bootstrap_B': B,
        'primary_contrast': 'F1_primary_EN_RRF_rerank_B100_vs_EN_RRF_B100: all_required_units@5;B=100',
        'confirmatory_supported': 0, 'inference_status': 'exploratory_only',
        'mcnemar_p': None, 'mcnemar_reason': 'not_computed_by_design',
        'translation_audit_note': 'p2r7_queries_en reused; P2R-7 Hy4.1 audit 23/24 pass; HP03 fidelity_ok=false (modifier scope); ITT + exclude_HP03 sensitivity; no retranslation',
        'author_dependence': 'DeepSeek/Hy4.1 cross-family guardrail (non-independent/non-human); old P2R-6B bank used in P2R-7/P2R-8 decomposition; bge-reranker-base local non-auditor; author_batch_dependence_unidentifiable',
        'human_blind': False, 'human_certified': False,
        'doc_reuse': {'unique_docs': 46, 'doc_slots': 48, 'docs_reused_ge2': 2, 'max_reuse': 2, 'docs_single_use': 44,
                      'shared_docs': sorted(shared_docs), 'shared_doc_pairs': sorted(shared_doc_pairs),
                      'shared_acceptable_chunks': {str(k): v for k, v in shared_chunks.items()},
                      'shared_chunk_pairs': sorted(shared_chunk_pairs), 'multi_acceptable_units': gold['multi_acceptable_units'],
                      'multi_acceptable_pids': sorted(multi_pids), 'queries': 24, 'query_connected_components': gold['query_connected_components'],
                      'endpoint_A_unique': len({bank[p]['A_doc'] for p in PIDS}), 'endpoint_B_unique': len({bank[p]['B_doc'] for p in PIDS}),
                      'endpoint_overlap': len({bank[p]['A_doc'] for p in PIDS} & {bank[p]['B_doc'] for p in PIDS}),
                      'topic_cluster_unavailable': True, 'near_dup_quotes_lcs_definition': 'N-normalized longest common substring >=15',
                      'near_dup_quotes_lcs_ge15': gold['near_dup_quotes_lcs_ge15'],
                      'p2r10_ext_doc_overlap': gold['p2r10_ext_doc_overlap']},
    },
    'arm_summaries': {a: summarize(a) for a in ARMS},
    'contrast': contrast, 'churn': churn,
    'churn_summary': {'mean_top5_set_churn': churn_summary['mean_top5_set_churn'], 'queries_with_top5_set_churn': churn_summary['queries_with_top5_set_churn'],
                      'mean_top5_order_churn': churn_summary['mean_top5_order_churn'],
                      'unit_rank_delta_counts': {str(k): v for k, v in churn_summary['unit_rank_delta_counts'].items()}},
    'sensitivities': sensitivities, 'unit_metrics': unit_metrics,
    'quality_control': {'zh_rrf_reproduction': base_repro, 'bm25_only': 'descriptive negative control', 'en_vs_zh_language_contrast': 'not primary/secondary; not inferred'},
    'preflight': raw['preflight'],
    'checks': {'gold_48_48_sets_recomputed': gold_ok, 'gold_bank_cross_match': gold_bank_match,
               'gold_1based_match_n': gold_1based_match, 'gold_1based_negative_control_pass': gold_1based_match == 0,
               'm_eq_2_all': all(len(units_by_pid[p]) == 2 for p in PIDS),
               'micro_equals_macro': all(abs(sum(arm_rows[a][p]['cov5'] for p in PIDS)/48 - sum(arm_rows[a][p]['recall5'] for p in PIDS)/24) < 1e-12 for a in ARMS),
               'permutation_n': sum(1 for p in PIDS if len(arm_lists['EN_RRF_rerank_B100'][p]) == 100 and len(set(arm_lists['EN_RRF_rerank_B100'][p])) == 100 and set(arm_lists['EN_RRF_rerank_B100'][p]) == set(arm_lists['EN_RRF_B100'][p])),
               'candidate_identity_n': sum(1 for p in PIDS if all(arm_rows['EN_RRF_rerank_B100'][p][k] == arm_rows['EN_RRF_B100'][p][k] for k in ('candidate_all','candidate_cov','doc_coverage_cand'))),
               'zh_rrf_reproduction_ok': base_repro['zh_rrf_top5_top10_top50_24_24']},
}
json.dump(out, open('p2r14_rerank_results.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote p2r14_rerank_results.json')
for a in ARMS:
    s = out['arm_summaries'][a]
    print(a, 'all5', s['all_required_units@5'], 'all10', s['all_required_units@10'], 'micro', s['unit_recall_micro@5_pct'], 'any5', s['any_unit@5'], 'docrep5', s['doc_represented@5'], 'cand', s['candidate_all_units'])
for met in ('all5','all10'):
    x = contrast[met]
    print('contrast', met, 'a,b,c,d,tie', x['a'], x['b'], x['c'], x['d'], x['tie'], 'delta', x['delta_sum'], x['delta_pp'], 'bq', [q['pid'] for q in x['b_queries']], 'cq', [q['pid'] for q in x['c_queries']], 'qCI', x['query_bootstrap_CI_unclustered_display']['ci95_pp'], 'ph', x['pigeonhole_CI_doc_cluster_sensitivity_posthoc']['ci95_pp'], 'LODO', x['LODO_range_pp']['doc'], 'eff', x['effective_clusters'], 'all_zero', x['query_bootstrap_CI_unclustered_display']['all_zero'])
print('sensitivities', {k: (v['n'], v['contrast_all5']['arm_hits'], v['contrast_all5']['ref_hits'], v['contrast_all5']['delta']) for k, v in sensitivities.items()})
print('unit_metrics', unit_metrics)
