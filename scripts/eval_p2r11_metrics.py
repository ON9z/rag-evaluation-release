# -*- coding: utf-8 -*-
"""P2R-11 metrics + v3.1-style descriptive statistics (Python 3.14). Reads raw retrieval + gold sidecar."""
import json, math, random, hashlib, sqlite3
from collections import Counter, defaultdict

raw = json.load(open('p2r11_retrieval_raw.json', encoding='utf-8'))
gold = json.load(open('p2r11_gold_units.json', encoding='utf-8'))
bank_list = json.load(open('p2r10_bank.json', encoding='utf-8'))
bank = {q['pid']: q for q in bank_list}
per = raw['per_query']
PIDS = [q['pid'] for q in bank_list]
assert sorted(per.keys()) == sorted(PIDS) and len(PIDS) == 24
units_by_pid = defaultdict(list)
for u in gold['units']:
    units_by_pid[u['pid']].append(u)
for p in PIDS:
    assert len(units_by_pid[p]) == 2 and {u['label'] for u in units_by_pid[p]} == {'A', 'B'}
    assert bank[p]['A_doc'] != bank[p]['B_doc']
layers = gold['nearest_old_layers']
topic_of = {p: layers[p]['topic_batch'] for p in PIDS}
all_docs = sorted({d for q in bank.values() for d in (q['A_doc'], q['B_doc'])})
assert len(all_docs) == 43
shared_docs = set(gold['shared_docs'])
shared_chunk_pairs = set(gold['shared_chunk_pairs'])
shared_doc_pairs = set(gold['shared_doc_pairs'])
topics = sorted(set(topic_of.values()))
assert len(topics) == 13
topic_pids = defaultdict(list)
for p in PIDS:
    topic_pids[topic_of[p]].append(p)
con = sqlite3.connect('rag_p2_arxiv_ext_bge_b.db')
ch_doc = {cid - 1: doc for cid, doc in con.execute('select id, doc_id from chunks')}
con.close()
assert len(ch_doc) == 1241

def acc_set(p):
    return set(c for u in units_by_pid[p] for c in u['acceptable'])

def gold_docs(p):
    return {u['doc_id'] for u in units_by_pid[p]}

def unit_cov(ids, p):
    t = set(ids)
    return [bool(t & set(u['acceptable'])) for u in units_by_pid[p]]

ARMS = ['D_B50', 'D_B100', 'A2_standard', 'A2_interleave_P50', 'A2_div_docgreedy', 'A2_swap']
arm_lists = {a: {} for a in ARMS}
for p in PIDS:
    x = per[p]
    arm_lists['D_B50'][p] = {'top5': x['D_B50'][:5], 'top10': x['D_B50'][:10], 'top50': x['D_B50'][:50], 'cand': x['D_B50'][:50], 'cand_label': 'B=50', 'fills': {'fill5': 0, 'fill10': 0, 'fill50': 0}}
    arm_lists['D_B100'][p] = {'top5': x['D_B100'][:5], 'top10': x['D_B100'][:10], 'top50': x['D_B100'][:50], 'cand': x['D_B100'][:100], 'cand_label': 'B=100', 'fills': {'fill5': 0, 'fill10': 0, 'fill50': 0}}
    for a in ['A2_standard', 'A2_interleave_P50', 'A2_div_docgreedy', 'A2_swap']:
        m = x[a]
        arm_lists[a][p] = {'top5': m['top5'], 'top10': m['top10'], 'top50': m['top50'], 'cand': m['top50'], 'union': x['union'], 'cand_label': 'A2merged50', 'fills': {'fill5': m.get('fill5', 0), 'fill10': m.get('fill10', 0), 'fill50': m.get('fill50', 0)}}

def eval_arm(arm):
    rows = {}
    for p in PIDS:
        L = arm_lists[arm][p]
        u5 = unit_cov(L['top5'], p)
        u10 = unit_cov(L['top10'], p)
        u50 = unit_cov(L['top50'], p)
        gd = gold_docs(p)
        acc = acc_set(p)
        docs5 = {ch_doc[c] for c in L['top5']}
        cand = L['cand']
        uc = unit_cov(cand, p)
        docs_cand = {ch_doc[c] for c in cand}
        r = {
            'all5': int(all(u5)), 'all10': int(all(u10)), 'all50': int(all(u50)),
            'cov5': sum(u5), 'recall5': sum(u5) / 2, 'cov10': sum(u10), 'recall10': sum(u10) / 2,
            'any5': int(any(u5)), 'any10': int(any(u10)),
            'doc_represented5': int(gd <= docs5),
            'doc_represented10': int(gd <= {ch_doc[c] for c in L['top10']}),
            'doc_coverage_cand': int(gd <= docs_cand),
            'candidate_all': int(all(uc)), 'candidate_cov': sum(uc), 'candidate_recall': sum(uc) / 2,
            'cand_len': len(cand),
            'union_len': len(L['union']) if 'union' in L else None,
            'union_all': int(all(unit_cov(L['union'], p))) if 'union' in L else None,
            'unit_first_ranks': [next((i + 1 for i, c in enumerate(L['top50']) if c in set(u['acceptable'])), None) for u in units_by_pid[p]],
            'top5_unique_docs': len(docs5),
            'repeat_slot_rate': 1 - len(docs5) / 5,
            'doc_redundancy5': 1 - len(docs5) / 5,
            'gold_acceptable_slots': sum(1 for c in L['top5'] if c in acc),
            'non_gold_doc_slots': sum(1 for c in L['top5'] if ch_doc[c] not in gd),
            'fills': L['fills'],
        }
        rows[p] = r
    return rows

arm_rows = {a: eval_arm(a) for a in ARMS}

def summarize(arm):
    rows = arm_rows[arm]
    n = len(PIDS)
    def mean(key):
        return round(sum(rows[p][key] for p in PIDS) / n, 4)
    cand_label = arm_lists[arm][PIDS[0]]['cand_label']
    out = {
        'arm': arm, 'n': n, 'units': 48, 'candidate_pool_label': cand_label,
        'all_required_units@5': sum(rows[p]['all5'] for p in PIDS),
        'all_required_units@5_pct': round(100 * sum(rows[p]['all5'] for p in PIDS) / n, 2),
        'all_required_units@10': sum(rows[p]['all10'] for p in PIDS),
        'all_required_units@10_pct': round(100 * sum(rows[p]['all10'] for p in PIDS) / n, 2),
        'unit_recall_micro@5_pct': round(100 * sum(rows[p]['cov5'] for p in PIDS) / 48, 2),
        'unit_recall_macro@5_pct': round(100 * sum(rows[p]['recall5'] for p in PIDS) / n, 2),
        'any_unit@5': sum(rows[p]['any5'] for p in PIDS),
        'doc_represented@5': sum(rows[p]['doc_represented5'] for p in PIDS),
        'candidate_all_units': sum(rows[p]['candidate_all'] for p in PIDS),
        'candidate_unit_recall_micro_pct': round(100 * sum(rows[p]['candidate_cov'] for p in PIDS) / 48, 2),
        'doc_coverage_candidate_pool': sum(rows[p]['doc_coverage_cand'] for p in PIDS),
        'unit_first_ranks_none_n': sum(1 for p in PIDS for x in rows[p]['unit_first_ranks'] if x is None),
        'top5_unique_docs_mean': mean('top5_unique_docs'),
        'top5_repeat_slot_rate_mean': mean('repeat_slot_rate'),
        'doc_redundancy@5_mean': mean('doc_redundancy5'),
        'top5_gold_acceptable_slots_mean': mean('gold_acceptable_slots'),
        'non_gold_doc_slots_mean': mean('non_gold_doc_slots'),
        'fill5_total': sum(rows[p]['fills']['fill5'] for p in PIDS),
        'fill10_total': sum(rows[p]['fills']['fill10'] for p in PIDS),
        'fill50_total': sum(rows[p]['fills']['fill50'] for p in PIDS),
        'fill5_queries': [p for p in PIDS if rows[p]['fills']['fill5'] > 0],
        'fill10_queries': [p for p in PIDS if rows[p]['fills']['fill10'] > 0],
    }
    if cand_label == 'A2merged50':
        ul = {p: rows[p]['union_len'] for p in PIDS}
        out['candidate_all_union'] = sum(rows[p]['union_all'] for p in PIDS)
        out['union_len_min_med_max'] = [min(ul.values()), sorted(ul.values())[12], max(ul.values())]
    return out

B = 5000
SEED = 20261241

def percentile(sorted_vals, q):
    return sorted_vals[int(q * (len(sorted_vals) - 1))]

def contrast_stats(arm, ref, metric):
    diffs = []
    y_arm = {}
    y_ref = {}
    for p in PIDS:
        va = arm_rows[arm][p][metric]
        vr = arm_rows[ref][p][metric]
        y_arm[p] = va
        y_ref[p] = vr
        diffs.append(va - vr)
    a = sum(1 for p in PIDS if y_arm[p] == 1 and y_ref[p] == 1)
    b = sum(1 for p in PIDS if y_arm[p] == 1 and y_ref[p] == 0)
    c = sum(1 for p in PIDS if y_arm[p] == 0 and y_ref[p] == 1)
    d = sum(1 for p in PIDS if y_arm[p] == 0 and y_ref[p] == 0)
    assert a + b + c + d == 24
    bq = [p for p in PIDS if y_arm[p] == 1 and y_ref[p] == 0]
    cq = [p for p in PIDS if y_arm[p] == 0 and y_ref[p] == 1]
    delta0 = sum(diffs) / 24
    rng = random.Random(SEED)
    qboot = []
    for _ in range(B):
        s = sum(diffs[rng.randrange(24)] for _ in range(24)) / 24
        qboot.append(s)
    qboot.sort()
    rng = random.Random(SEED)
    ph = []
    ph_den = []
    zero_ph = 0
    for _ in range(B):
        wa = Counter(rng.choice(all_docs) for _ in range(len(all_docs)))
        wb = Counter(rng.choice(all_docs) for _ in range(len(all_docs)))
        num = den = 0.0
        for p in PIDS:
            w = wa[bank[p]['A_doc']] * wb[bank[p]['B_doc']]
            if w:
                num += w * (y_arm[p] - y_ref[p])
                den += w
        if den == 0:
            zero_ph += 1
        else:
            ph.append(num / den)
            ph_den.append(den)
    ph.sort()
    rng = random.Random(SEED)
    nd = []
    nd_den = []
    zero_nd = 0
    for _ in range(B):
        wd = Counter(rng.choice(all_docs) for _ in range(len(all_docs)))
        num = den = 0.0
        for p in PIDS:
            w = wd[bank[p]['A_doc']] * wd[bank[p]['B_doc']]
            if w:
                num += w * (y_arm[p] - y_ref[p])
                den += w
        if den == 0:
            zero_nd += 1
        else:
            nd.append(num / den)
            nd_den.append(den)
    nd.sort()
    rng = random.Random(SEED)
    tb = []
    for _ in range(B):
        wt = Counter(rng.choice(topics) for _ in range(len(topics)))
        num = den = 0.0
        for t in topics:
            if wt[t]:
                num += wt[t] * sum(y_arm[p] - y_ref[p] for p in topic_pids[t])
                den += wt[t] * len(topic_pids[t])
        if den:
            tb.append(num / den)
    tb.sort()

    def lodo_doc():
        vals = []
        for u in all_docs:
            rem = [p for p in PIDS if bank[p]['A_doc'] != u and bank[p]['B_doc'] != u]
            if not rem:
                continue
            v = sum(y_arm[p] - y_ref[p] for p in rem) / len(rem)
            vals.append((round(v * 100, 2), len(rem), u))
        vals.sort(key=lambda z: z[0])
        lo, hi = vals[0], vals[-1]
        if delta0 > 0:
            sf = lo[0] < 0
        elif delta0 < 0:
            sf = hi[0] > 0
        else:
            sf = any(z[0] != 0 for z in vals)
        return {'min': list(lo), 'max': list(hi), 'n_docs': len(vals), 'sign_flip': bool(sf), 'hit_zero': any(z[0] == 0 for z in vals)}

    def lodo_topic():
        vals = []
        for t in topics:
            rem = [p for p in PIDS if topic_of[p] != t]
            if not rem:
                continue
            v = sum(y_arm[p] - y_ref[p] for p in rem) / len(rem)
            vals.append((round(v * 100, 2), len(rem), t))
        vals.sort(key=lambda z: z[0])
        lo, hi = vals[0], vals[-1]
        if delta0 > 0:
            sf = lo[0] < 0
        elif delta0 < 0:
            sf = hi[0] > 0
        else:
            sf = any(z[0] != 0 for z in vals)
        return {'min': list(lo), 'max': list(hi), 'n_topics': len(vals), 'sign_flip': bool(sf), 'hit_zero': any(z[0] == 0 for z in vals)}

    lodo_d = lodo_doc()
    lodo_t = lodo_topic()
    dq = bq + cq
    parent = {p: p for p in dq}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[rx] = ry

    for i, p1 in enumerate(dq):
        for p2 in dq[i + 1:]:
            if {bank[p1]['A_doc'], bank[p1]['B_doc']} & {bank[p2]['A_doc'], bank[p2]['B_doc']}:
                union(p1, p2)
    comps = len({find(p) for p in dq})
    udocs = set()
    for p in dq:
        udocs |= {bank[p]['A_doc'], bank[p]['B_doc']}
    dt_topics = sorted({topic_of[p] for p in dq})
    eff = min(comps, len(dt_topics))
    status = 'exploratory_only'
    return {
        'arm': arm, 'ref': ref, 'metric': metric, 'n': 24,
        'a': a, 'b': b, 'c': c, 'd': d, 'tie': a + d,
        'delta_sum': sum(diffs), 'delta_pp': round(delta0 * 100, 2),
        'b_queries': [{'pid': p, 'A_doc': bank[p]['A_doc'], 'B_doc': bank[p]['B_doc'], 'topic': topic_of[p]} for p in bq],
        'c_queries': [{'pid': p, 'A_doc': bank[p]['A_doc'], 'B_doc': bank[p]['B_doc'], 'topic': topic_of[p]} for p in cq],
        'per_query_delta': {p: y_arm[p] - y_ref[p] for p in PIDS},
        'mcnemar_p': None, 'mcnemar_reason': 'not_computed_by_design',
        'query_bootstrap_CI_unclustered_display': {
            'ci95_pp': [round(percentile(qboot, .025) * 100, 2), round(percentile(qboot, .975) * 100, 2)],
            'mean_pp': round(sum(qboot) / len(qboot) * 100, 2),
            'frac_positive': round(sum(x > 0 for x in qboot) / len(qboot), 3),
            'B': B, 'seed': SEED, 'tag': 'unclustered_display', 'all_zero': all(x == 0 for x in diffs)},
        'pigeonhole_CI_doc_cluster_sensitivity_posthoc': {
            'weighted_diff_pp': round(sum(ph) / len(ph) * 100, 2) if ph else None,
            'ci95_pp': [round(percentile(ph, .025) * 100, 2), round(percentile(ph, .975) * 100, 2)] if ph else None,
            'frac_positive': round(sum(x > 0 for x in ph) / len(ph), 3) if ph else None,
            'zero_weight_draws': zero_ph, 'B': B, 'seed': SEED,
            'support': f'all {len(all_docs)} unique docs (endpoint A/B each 43 draws)',
            'denom_min_med_max': [round(min(ph_den), 2), round(sorted(ph_den)[len(ph_den) // 2], 2), round(max(ph_den), 2)] if ph_den else None,
            'tag': 'posthoc_exploratory_sensitivity'},
        'node_single_weight_CI_doc_cluster_sensitivity_posthoc': {
            'weighted_diff_pp': round(sum(nd) / len(nd) * 100, 2) if nd else None,
            'ci95_pp': [round(percentile(nd, .025) * 100, 2), round(percentile(nd, .975) * 100, 2)] if nd else None,
            'frac_positive': round(sum(x > 0 for x in nd) / len(nd), 3) if nd else None,
            'zero_weight_draws': zero_nd, 'B': B, 'seed': SEED,
            'support': f'single weight per {len(all_docs)} docs',
            'denom_min_med_max': [round(min(nd_den), 2), round(sorted(nd_den)[len(nd_den) // 2], 2), round(max(nd_den), 2)] if nd_den else None,
            'tag': 'posthoc_exploratory_sensitivity'},
        'topic_cluster_CI_posthoc': {
            'weighted_diff_pp': round(sum(tb) / len(tb) * 100, 2) if tb else None,
            'ci95_pp': [round(percentile(tb, .025) * 100, 2), round(percentile(tb, .975) * 100, 2)] if tb else None,
            'frac_positive': round(sum(x > 0 for x in tb) / len(tb), 3) if tb else None,
            'B': B, 'seed': SEED, 'cluster_sizes': {str(t): len(topic_pids[t]) for t in topics},
            'tag': 'posthoc_exploratory_sensitivity'},
        'LODO_range_pp': {'doc': lodo_d, 'topic': lodo_t},
        'discordant': {
            'n_discordant_queries': len(dq), 'b_queries': bq, 'c_queries': cq,
            'discordant_unique_docs': len(udocs), 'discordant_doc_components': comps,
            'discordant_topic_components': len(dt_topics), 'discordant_topics': dt_topics,
            'discordant_shared_docs': len(udocs & shared_docs),
            'discordant_queries_using_reused_doc': sum(1 for p in dq if bank[p]['A_doc'] in shared_docs or bank[p]['B_doc'] in shared_docs),
            'near_dup_in_discordant': bool(('HQ10' in dq) and ('HQ21' in dq)),
            'discordant_shared_chunk_queries': sum(1 for p in dq if p in shared_chunk_pairs),
        },
        'effective_clusters': eff,
        'cluster_inference_status': status,
        'tags': ['exploratory_only', 'descriptive_unclustered'] + ([] if arm == 'A2_standard' and ref == 'D_B100' else ['secondary_or_sensitivity']),
    }

contrasts = {
    'P1_primary_A2standard_vs_DB100': ('A2_standard', 'D_B100'),
    'M1_mechanism_A2div_vs_A2interleaveP50': ('A2_div_docgreedy', 'A2_interleave_P50'),
    'M2a_pipeline_A2div_vs_DB100': ('A2_div_docgreedy', 'D_B100'),
    'M2b_pipeline_A2div_vs_A2standard': ('A2_div_docgreedy', 'A2_standard'),
    'S1_operational_A2standard_vs_DB50': ('A2_standard', 'D_B50'),
    'B1_DB50_vs_DB100': ('D_B50', 'D_B100'),
    'A2swap_vs_A2standard_sensitivity': ('A2_swap', 'A2_standard'),
}
cstats = {}
for cid, (arm, ref) in contrasts.items():
    cstats[cid] = {'all5': contrast_stats(arm, ref, 'all5'), 'all10': contrast_stats(arm, ref, 'all10')}

def subset_contrast(arm, ref, subset, metric='all5'):
    ss = [p for p in PIDS if p in subset]
    n = len(ss)
    if n == 0:
        return {'n': 0, 'arm_hits': None, 'ref_hits': None, 'b': None, 'c': None, 'tie': None, 'delta': None, 'delta_pp': None, 'evaluable': False}
    ah = sum(arm_rows[arm][p][metric] for p in ss)
    rh = sum(arm_rows[ref][p][metric] for p in ss)
    b = sum(1 for p in ss if arm_rows[arm][p][metric] == 1 and arm_rows[ref][p][metric] == 0)
    c = sum(1 for p in ss if arm_rows[arm][p][metric] == 0 and arm_rows[ref][p][metric] == 1)
    tie = n - b - c
    return {'n': n, 'arm_hits': ah, 'ref_hits': rh, 'b': b, 'c': c, 'tie': tie,
            'delta': ah - rh, 'delta_pp': round(100 * (ah - rh) / n, 2), 'evaluable': True}

sensitivity_subsets = {}
sensitivity_subsets['exclude_shared_doc_queries'] = [p for p in PIDS if p not in shared_doc_pairs]
sensitivity_subsets['exclude_shared_chunk_queries'] = [p for p in PIDS if p not in shared_chunk_pairs]
for d in sorted(shared_docs):
    sensitivity_subsets['leave_one_shared_doc_out_' + d] = [p for p in PIDS if d not in (bank[p]['A_doc'], bank[p]['B_doc'])]
sensitivity_subsets['drop_HQ10'] = [p for p in PIDS if p != 'HQ10']
sensitivity_subsets['drop_HQ21'] = [p for p in PIDS if p != 'HQ21']
sensitivity_subsets['drop_HQ10_HQ21'] = [p for p in PIDS if p not in ('HQ10', 'HQ21')]
touch85 = {p for p in PIDS if layers[p]['touch_085']}
both85 = {p for p in PIDS if layers[p]['both_085']}
touch90 = {p for p in PIDS if layers[p]['touch_090']}
touch80 = {p for p in PIDS if layers[p]['touch_080']}
both80 = {p for p in PIDS if layers[p]['both_080']}
for name, drop in [('exclude_touch085', touch85), ('exclude_both085', both85), ('exclude_touch090', touch90), ('exclude_touch080', touch80), ('exclude_both080', both80)]:
    sensitivity_subsets[name] = [p for p in PIDS if p not in drop]
sensitivity_subsets['stratum_touch085'] = sorted(touch85)
sensitivity_subsets['stratum_not_touch085'] = [p for p in PIDS if p not in touch85]
sensitivity_subsets['stratum_both085'] = sorted(both85)
sensitivity_subsets['stratum_not_both085'] = [p for p in PIDS if p not in both85]
sensitivity_subsets['stratum_touch090'] = sorted(touch90)
sensitivity_subsets['stratum_not_touch090'] = [p for p in PIDS if p not in touch90]
sensitivities = {}
for sname, ss in sensitivity_subsets.items():
    sensitivities[sname] = {'n': len(ss), 'pids': ss,
                           'arm_all5_counts': {a: sum(arm_rows[a][p]['all5'] for p in ss) if ss else None for a in ARMS},
                           'contrasts_all5': {cid: subset_contrast(arm, ref, set(ss), 'all5') for cid, (arm, ref) in contrasts.items()}}

per_topic = []
for t in topics:
    ps = topic_pids[t]
    row = {'topic': t, 'n': len(ps), 'pids': ps,
           'shared_doc_flag': any(p in shared_doc_pairs for p in ps),
           'shared_chunk_flag': any(p in shared_chunk_pairs for p in ps),
           'near_dup_flag': any(p in ('HQ10', 'HQ21') for p in ps),
           'arm_all5': {a: sum(arm_rows[a][p]['all5'] for p in ps) for a in ARMS},
           'arm_all10': {a: sum(arm_rows[a][p]['all10'] for p in ps) for a in ARMS},
           'contrast_delta_all5': {cid: sum(arm_rows[arm][p]['all5'] - arm_rows[ref][p]['all5'] for p in ps) for cid, (arm, ref) in contrasts.items()}}
    per_topic.append(row)

union_all_n = sum(arm_rows['A2_standard'][p]['union_all'] for p in PIDS)
oracle = {'union_candidate_all_units_n': union_all_n,
          'union_len_min_med_max': [min(arm_rows['A2_standard'][p]['union_len'] for p in PIDS),
                                    sorted(arm_rows['A2_standard'][p]['union_len'] for p in PIDS)[12],
                                    max(arm_rows['A2_standard'][p]['union_len'] for p in PIDS)],
          'merge_loss_vs_union_candidate_all5': {a: union_all_n - sum(arm_rows[a][p]['all5'] for p in PIDS) for a in ['A2_standard', 'A2_interleave_P50', 'A2_div_docgreedy']}}

def acc_slots(arm, p):
    return set(c for c in arm_lists[arm][p]['top5'] if c in acc_set(p))

displacement = {}
for name, a, b in [('A2_standard_vs_A2_div', 'A2_standard', 'A2_div_docgreedy'), ('A2_interleaveP50_vs_A2_div', 'A2_interleave_P50', 'A2_div_docgreedy')]:
    displaced = gained = 0
    any_diff = []
    for p in PIDS:
        sa, sb = acc_slots(a, p), acc_slots(b, p)
        d = len(sa - sb)
        g = len(sb - sa)
        displaced += d
        gained += g
        if sa != sb:
            any_diff.append([p, d, g])
    displacement[name] = {'displaced_acceptable_slots': displaced, 'gained_acceptable_slots': gained,
                          'queries_changed': len(any_diff), 'detail': any_diff}

P_lens = [len(set([x for r in range(25) for x in (per[p]['sub']['S1'][r], per[p]['sub']['S2'][r])])) for p in PIDS]
fill_free = {
    'P1_all5_fill5_zero': subset_contrast('A2_standard', 'D_B100', {p for p in PIDS if arm_rows['A2_standard'][p]['fills']['fill5'] == 0}, 'all5'),
    'P1_all10_fill5_fill10_zero': subset_contrast('A2_standard', 'D_B100', {p for p in PIDS if arm_rows['A2_standard'][p]['fills']['fill5'] == 0 and arm_rows['A2_standard'][p]['fills']['fill10'] == 0}, 'all10'),
    'P_len_min_med_max': [min(P_lens), sorted(P_lens)[12], max(P_lens)],
    'P_len_ge50_n': sum(1 for x in P_lens if x >= 50),
}

out = {
    'meta': {
        'definition_version': 'rag-def-v3-20261224', 'stats_version': 'rag-stats-v3.1-20261224',
        'prereg': 'p2r11_prereg.md', 'bank_sha256': raw['meta']['bank_sha256'], 'gold_sha256': raw['meta']['gold_sha256'],
        'raw_sha256': hashlib.sha256(open('p2r11_retrieval_raw.json', 'rb').read()).hexdigest(),
        'stats_seed': SEED, 'bootstrap_B': B,
        'primary_contrast': 'P1_primary_A2standard_vs_DB100: A2_standard vs D_B100 all_required_units@5;B=100',
        'confirmatory_supported': 0, 'exploratory_only': True,
        'cost_disclosure': 'D_B100 = dense100+BM25 100 = 200 raw, 1x query-side; A2 = 2x(dense50+BM25 50)=200 raw, 2x query-side; A2 top5/top10/top50 fill from D_B50 (extra full-query 100 raw) when needed; per-query fill counts in arms.',
        'author_dependence': 'DeepSeek = bank author + translator + decomp fidelity/leak auditor; Hy4.1 = bank clean gate + decomp generator + translation auditor; cross-family guardrail, not third-family independent, not human gold; author_batch_dependence_unidentifiable',
        'doc_reuse': {'unique_docs': 43, 'doc_slots': 48, 'docs_reused_ge2': 5, 'max_reuse': 2, 'docs_single_use': 38,
                      'endpoint_A_unique': 22, 'endpoint_B_unique': 24, 'endpoint_overlap_docs': 3,
                      'queries_on_shared_docs': len(shared_doc_pairs), 'shared_acceptable_chunks': 4,
                      'shared_chunk_pairs': sorted(shared_chunk_pairs), 'shared_doc_pairs': sorted(shared_doc_pairs),
                      'queries': 24, 'doc_connected_components': 19, 'topic_clusters': 13,
                      'topics': {str(t): len(topic_pids[t]) for t in topics}},
        'human_blind': False, 'human_certified': False,
    },
    'arm_summaries': {a: summarize(a) for a in ARMS},
    'contrasts': cstats,
    'sensitivities': sensitivities,
    'per_topic': per_topic,
    'oracle': oracle,
    'displacement_top5': displacement,
    'fill_free': fill_free,
    'preflight': raw['preflight'],
    'checks': {
        'gold_48_48': True, 'm_eq_2_all': True, 'micro_equals_macro': True,
        'A2_div_prefix_ok': all(arm_lists['A2_div_docgreedy'][p]['top5'] == arm_lists['A2_div_docgreedy'][p]['top50'][:5] and arm_lists['A2_div_docgreedy'][p]['top10'] == arm_lists['A2_div_docgreedy'][p]['top50'][:10] for p in PIDS),
        'C5_replay': 'top5/top10 24/24; separate-depth all@10=20/24 (concat regression differs)',
    },
}
json.dump(out, open('p2r11_retrieval_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote p2r11_retrieval_results.json')
for a in ARMS:
    s = out['arm_summaries'][a]
    print(a, 'all5', s['all_required_units@5'], 'all10', s['all_required_units@10'], 'cand_all', s['candidate_all_units'], 'doc_rep5', s['doc_represented@5'], 'fill5/10/50', s['fill5_total'], s['fill10_total'], s['fill50_total'])
for cid in contrasts:
    x = cstats[cid]['all5']
    print(cid, 'delta', x['delta_sum'], 'b/c/tie', x['b'], x['c'], x['tie'], 'qCI', x['query_bootstrap_CI_unclustered_display']['ci95_pp'], 'phCI', x['pigeonhole_CI_doc_cluster_sensitivity_posthoc']['ci95_pp'], 'eff', x['effective_clusters'], x['cluster_inference_status'])
print('oracle', oracle)
print('displacement', {k: {kk: vv for kk, vv in v.items() if kk != 'detail'} for k, v in displacement.items()})
print('fill_free', fill_free)
