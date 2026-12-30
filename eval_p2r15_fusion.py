# -*- coding: utf-8 -*-
"""P2R-15 post-hoc RRF fusion of BASE and RERANK orders on two frozen banks (Python 3.14)."""
import json, random, hashlib, sqlite3
from collections import Counter, defaultdict

B = 5000; SEED = 20261241
def percentile(v, q): return v[int(q*(len(v)-1))]

def load_bank(cfg):
    raw = json.load(open(cfg['raw'], encoding='utf-8'))
    gold = json.load(open(cfg['gold'], encoding='utf-8'))
    bank_list = json.load(open(cfg['bank'], encoding='utf-8'))
    bank = {q['pid']: q for q in bank_list}
    pids = [q['pid'] for q in bank_list]
    assert len(pids) == 24
    units = defaultdict(list)
    for u in gold['units']: units[u['pid']].append(u)
    for p in pids: assert len(units[p]) == 2 and {u['label'] for u in units[p]} == {'A', 'B'}
    per = raw['per_query']; assert sorted(per) == sorted(pids)
    bases = {}; rrs = {}; fuses = {}
    for p in pids:
        x = per[p]
        base = x[cfg['base_key']][:100]; rr = x[cfg['rerank_key']][:100]
        assert len(base) == 100 and len(set(base)) == 100 and len(rr) == 100 and len(set(rr)) == 100
        assert set(base) == set(rr)
        fuse = rrf([base, rr], 60, 100)
        assert len(fuse) == 100 and len(set(fuse)) == 100 and set(fuse) == set(base)
        bases[p] = base; rrs[p] = rr; fuses[p] = fuse
    return raw, gold, bank, pids, units, bases, rrs, fuses

def rrf(lists, k=60, depth=100):
    sc = {}
    for lst in lists:
        for rank, idx in enumerate(lst, 1):
            sc[idx] = sc.get(idx, 0.0) + 1.0 / (k + rank)
    return [i for i, _ in sorted(sc.items(), key=lambda x: (-x[1], x[0]))[:depth]]

def evaluate(cfg):
    raw, gold, bank, pids, units, bases, rrs, fuses = load_bank(cfg)
    all_docs = sorted({d for q in bank.values() for d in (q['A_doc'], q['B_doc'])})
    n_docs = len(all_docs)
    shared_docs = set(cfg['shared_docs'])
    # unit coverage
    def cov(ids, p):
        t = set(ids); return [bool(t & set(u['acceptable'])) for u in units[p]]
    def acc_set(p): return set(c for u in units[p] for c in u['acceptable'])
    def gold_docs(p): return {u['doc_id'] for u in units[p]}
    # doc lookup for doc metrics
    con = sqlite3.connect(cfg['db']); ch_doc = {cid-1: doc for cid, doc in con.execute('select id, doc_id from chunks')}; con.close()
    arms = {'BASE': bases, 'RERANK': rrs, 'FUSE_RRF_B100': fuses}
    rows = {}
    for arm, d in arms.items():
        rows[arm] = {}
        for p in pids:
            ids = d[p]; t = set(ids)
            u5 = cov(ids[:5], p); u10 = cov(ids[:10], p); uc = cov(ids, p)
            gd = gold_docs(p); acc = acc_set(p); docs5 = {ch_doc[c] for c in ids[:5]}
            rows[arm][p] = {
                'all5': int(all(u5)), 'all10': int(all(u10)), 'cov5': sum(u5), 'recall5': sum(u5) / 2,
                'any5': int(any(u5)), 'doc_rep5': int(gd <= docs5), 'candidate_all': int(all(uc)),
                'candidate_cov': sum(uc), 'doc_coverage': int(gd <= {ch_doc[c] for c in ids}),
                'unit_first_rank_top50': [next((i+1 for i, c in enumerate(ids[:50]) if c in set(u['acceptable'])), None) for u in units[p]],
                'unit_first_rank_top100': [next((i+1 for i, c in enumerate(ids) if c in set(u['acceptable'])), None) for u in units[p]],
                'top5_unique_docs': len(docs5), 'repeat_slot_rate': 1 - len(docs5)/5,
                'gold_acceptable_slots': sum(1 for c in ids[:5] if c in acc),
                'non_gold_doc_slots': sum(1 for c in ids[:5] if ch_doc[c] not in gd)}
    # summaries
    arm_sum = {}
    for arm in arms:
        r = rows[arm]
        arm_sum[arm] = {
            'arm': arm, 'n': 24, 'units': 48,
            'all_required_units@5': sum(r[p]['all5'] for p in pids),
            'all_required_units@5_pct': round(100*sum(r[p]['all5'] for p in pids)/24, 2),
            'all_required_units@10': sum(r[p]['all10'] for p in pids),
            'all_required_units@10_pct': round(100*sum(r[p]['all10'] for p in pids)/24, 2),
            'unit_recall_micro@5_pct': round(100*sum(r[p]['cov5'] for p in pids)/48, 2),
            'unit_recall_macro@5_pct': round(100*sum(r[p]['recall5'] for p in pids)/24, 2),
            'any_unit@5': sum(r[p]['any5'] for p in pids),
            'doc_represented@5': sum(r[p]['doc_rep5'] for p in pids),
            'candidate_all_units': sum(r[p]['candidate_all'] for p in pids),
            'candidate_unit_recall_micro_pct': round(100*sum(r[p]['candidate_cov'] for p in pids)/48, 2),
            'doc_coverage_candidate_pool': sum(r[p]['doc_coverage'] for p in pids),
            'unit_first_rank_top50_none_n': sum(1 for p in pids for x in r[p]['unit_first_rank_top50'] if x is None),
            'unit_first_rank_top100_none_n': sum(1 for p in pids for x in r[p]['unit_first_rank_top100'] if x is None),
            'top5_unique_docs_mean': round(sum(r[p]['top5_unique_docs'] for p in pids)/24, 4),
            'top5_repeat_slot_rate_mean': round(sum(r[p]['repeat_slot_rate'] for p in pids)/24, 4),
            'gold_acceptable_slots_mean': round(sum(r[p]['gold_acceptable_slots'] for p in pids)/24, 4),
            'non_gold_doc_slots_mean': round(sum(r[p]['non_gold_doc_slots'] for p in pids)/24, 4)}

    topics = cfg.get('topics')  # dict pid -> topic or None
    topic_pids = defaultdict(list)
    if topics:
        for p in pids: topic_pids[topics[p]].append(p)
    def stats(arm, ref, metric):
        ya = {p: rows[arm][p][metric] for p in pids}; yr = {p: rows[ref][p][metric] for p in pids}
        diffs = [ya[p]-yr[p] for p in pids]
        a = sum(1 for p in pids if ya[p]==1 and yr[p]==1); b = sum(1 for p in pids if ya[p]==1 and yr[p]==0)
        c = sum(1 for p in pids if ya[p]==0 and yr[p]==1); d = sum(1 for p in pids if ya[p]==0 and yr[p]==0)
        assert a+b+c+d == 24
        bq = [p for p in pids if ya[p]==1 and yr[p]==0]; cq = [p for p in pids if ya[p]==0 and yr[p]==1]
        delta0 = sum(diffs)/24
        rng = random.Random(SEED); qb = [sum(diffs[rng.randrange(24)] for _ in range(24))/24 for _ in range(B)]; qb.sort()
        rng = random.Random(SEED); ph = []; phden = []; zph = 0
        for _ in range(B):
            wa = Counter(rng.choice(all_docs) for _ in range(n_docs)); wb = Counter(rng.choice(all_docs) for _ in range(n_docs))
            num = den = 0.0
            for p in pids:
                w = wa[bank[p]['A_doc']] * wb[bank[p]['B_doc']]
                if w: num += w*(ya[p]-yr[p]); den += w
            if den == 0: zph += 1
            else: ph.append(num/den); phden.append(den)
        ph.sort()
        rng = random.Random(SEED); nd = []; ndden = []; znd = 0
        for _ in range(B):
            wd = Counter(rng.choice(all_docs) for _ in range(n_docs))
            num = den = 0.0
            for p in pids:
                w = wd[bank[p]['A_doc']] * wd[bank[p]['B_doc']]
                if w: num += w*(ya[p]-yr[p]); den += w
            if den == 0: znd += 1
            else: nd.append(num/den); ndden.append(den)
        nd.sort()
        tb = None
        if topics:
            rng = random.Random(SEED); vals = []
            tlist = sorted(topic_pids)
            for _ in range(B):
                wt = Counter(rng.choice(tlist) for _ in range(len(tlist)))
                num = den = 0.0
                for t in tlist:
                    if wt[t]:
                        num += wt[t]*sum(ya[p]-yr[p] for p in topic_pids[t]); den += wt[t]*len(topic_pids[t])
                if den: vals.append(num/den)
            vals.sort()
            tb = {'weighted_diff_pp': round(sum(vals)/len(vals)*100, 2) if vals else None,
                  'ci95_pp': [round(percentile(vals, .025)*100, 2), round(percentile(vals, .975)*100, 2)] if vals else None,
                  'frac_positive': round(sum(x > 0 for x in vals)/len(vals), 3) if vals else None,
                  'B': B, 'seed': SEED, 'cluster_sizes': {str(t): len(topic_pids[t]) for t in tlist},
                  'tag': 'posthoc_exploratory_sensitivity'}
        else:
            tb = {'status': 'topic_cluster_unavailable', 'reason': 'bank has no topic_batch mapping'}
        vals = []
        for u in all_docs:
            rem = [p for p in pids if bank[p]['A_doc'] != u and bank[p]['B_doc'] != u]
            if rem: vals.append((round(sum(ya[p]-yr[p] for p in rem)/len(rem)*100, 2), len(rem), u))
        vals.sort(key=lambda z: z[0]); lo, hi = vals[0], vals[-1]
        sf = (lo[0] < 0) if delta0 > 0 else ((hi[0] > 0) if delta0 < 0 else any(z[0] != 0 for z in vals))
        lodo_d = {'min': list(lo), 'max': list(hi), 'n_docs': len(vals), 'sign_flip': bool(sf),
                  'hit_zero': any(z[0] == 0 for z in vals), 'n_rem_dist': {str(k): sum(1 for z in vals if z[1] == k) for k in sorted(set(z[1] for z in vals))},
                  'full': [list(z) for z in vals]}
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
        comps = len({find(p) for p in dq}); udocs = set()
        for p in dq: udocs |= {bank[p]['A_doc'], bank[p]['B_doc']}
        dt_topics = sorted({topics[p] for p in dq}) if topics else None
        eff = min(comps, len(dt_topics)) if topics else comps
        return {'arm': arm, 'ref': ref, 'metric': metric, 'n': 24, 'a': a, 'b': b, 'c': c, 'd': d, 'tie': a+d,
                'delta_sum': sum(diffs), 'delta_pp': round(delta0*100, 2),
                'b_queries': bq, 'c_queries': cq, 'per_query_delta': {p: ya[p]-yr[p] for p in pids},
                'mcnemar_p': None, 'mcnemar_reason': 'not_computed_by_design',
                'query_bootstrap_CI_unclustered_display': {'ci95_pp': [round(percentile(qb, .025)*100, 2), round(percentile(qb, .975)*100, 2)],
                    'mean_pp': round(sum(qb)/len(qb)*100, 2), 'frac_positive': round(sum(x > 0 for x in qb)/len(qb), 3),
                    'B': B, 'seed': SEED, 'tag': 'unclustered_display', 'all_zero': all(x == 0 for x in diffs)},
                'pigeonhole_CI_doc_cluster_sensitivity_posthoc': {'weighted_diff_pp': round(sum(ph)/len(ph)*100, 2) if ph else None,
                    'ci95_pp': [round(percentile(ph, .025)*100, 2), round(percentile(ph, .975)*100, 2)] if ph else None,
                    'frac_positive': round(sum(x > 0 for x in ph)/len(ph), 3) if ph else None,
                    'zero_weight_draws': zph, 'B': B, 'seed': SEED, 'support': f'all {n_docs} unique docs',
                    'denom_min_med_max': [round(min(phden), 2), round(sorted(phden)[len(phden)//2], 2), round(max(phden), 2)] if phden else None,
                    'tag': 'posthoc_exploratory_sensitivity'},
                'node_single_weight_CI_doc_cluster_sensitivity_posthoc': {'weighted_diff_pp': round(sum(nd)/len(nd)*100, 2) if nd else None,
                    'ci95_pp': [round(percentile(nd, .025)*100, 2), round(percentile(nd, .975)*100, 2)] if nd else None,
                    'frac_positive': round(sum(x > 0 for x in nd)/len(nd), 3) if nd else None,
                    'zero_weight_draws': znd, 'B': B, 'seed': SEED, 'support': f'single weight per {n_docs} docs',
                    'denom_min_med_max': [round(min(ndden), 2), round(sorted(ndden)[len(ndden)//2], 2), round(max(ndden), 2)] if ndden else None,
                    'tag': 'posthoc_exploratory_sensitivity'},
                'topic_cluster_CI_posthoc': tb, 'LODO_range_pp': {'doc': lodo_d},
                'discordant': {'n_discordant_queries': len(dq), 'b_queries': bq, 'c_queries': cq, 'discordant_unique_docs': len(udocs),
                    'discordant_doc_components': comps, 'discordant_shared_docs': len(udocs & shared_docs),
                    'discordant_shared_chunk_queries': sum(1 for p in dq if p in cfg['shared_chunk_pids'])},
                'effective_clusters': eff, 'cluster_inference_status': 'exploratory_only',
                'tags': ['post_hoc_two_bank_exploratory_repair', 'two_bank_reuse', 'exploratory_only', 'descriptive_unclustered']}

    contrasts = {
        'F1_FUSE_vs_BASE_all5': stats('FUSE_RRF_B100', 'BASE', 'all5'),
        'F1_FUSE_vs_BASE_all10': stats('FUSE_RRF_B100', 'BASE', 'all10'),
        'F2_FUSE_vs_RERANK_all5': stats('FUSE_RRF_B100', 'RERANK', 'all5'),
        'F2_FUSE_vs_RERANK_all10': stats('FUSE_RRF_B100', 'RERANK', 'all10'),
        'F3_FUSE_vs_BASE_all10': stats('FUSE_RRF_B100', 'BASE', 'all10'),
    }
    # sensitivities for F1/F2/F3
    sens_defs = cfg['sens_defs']  # dict name -> list of pids
    sens = {}
    for name, ss in sens_defs.items():
        entry = {'n': len(ss), 'pids': ss}
        for cid, (arm, ref, met) in {'F1_all5': ('FUSE_RRF_B100', 'BASE', 'all5'), 'F2_all5': ('FUSE_RRF_B100', 'RERANK', 'all5'),
                                      'F2_all10': ('FUSE_RRF_B100', 'RERANK', 'all10'), 'F3_all10': ('FUSE_RRF_B100', 'BASE', 'all10')}.items():
            if not ss:
                entry[cid] = {'n': 0, 'delta': None, 'evaluable': False}; continue
            ah = sum(rows[arm][p][met] for p in ss); rh = sum(rows[ref][p][met] for p in ss)
            bb = sum(1 for p in ss if rows[arm][p][met]==1 and rows[ref][p][met]==0)
            cc = sum(1 for p in ss if rows[arm][p][met]==0 and rows[ref][p][met]==1)
            entry[cid] = {'n': len(ss), 'arm_hits': ah, 'ref_hits': rh, 'b': bb, 'c': cc, 'tie': len(ss)-bb-cc,
                          'delta': ah-rh, 'delta_pp': round(100*(ah-rh)/len(ss), 2), 'evaluable': True}
        sens[name] = entry
    # rank diagnostics
    diag = {}
    for p in pids:
        ulab = {u['label']: u['acceptable'] for u in units[p]}
        def first(ids, acc): return next((i+1 for i, c in enumerate(ids) if c in set(acc)), None)
        rb = {l: first(bases[p], ulab[l]) for l in ('A','B')}
        rr = {l: first(rrs[p], ulab[l]) for l in ('A','B')}
        rf = {l: first(fuses[p], ulab[l]) for l in ('A','B')}
        diag[p] = {'base_rank': rb, 'rerank_rank': rr, 'fuse_rank': rf,
                   'rerank_top10_lost': [l for l in ('A','B') if rb[l] and rb[l] <= 10 and (rr[l] is None or rr[l] > 10)],
                   'fuse_top10_recovered_from_rerank_loss': [l for l in ('A','B') if rb[l] and rb[l] <= 10 and (rr[l] is None or rr[l] > 10) and rf[l] and rf[l] <= 10],
                   'top5_set_churn_base_to_fuse': len(set(fuses[p][:5]) - set(bases[p][:5])),
                   'top5_order_churn_base_to_fuse': sum(1 for a, b in zip(bases[p][:5], fuses[p][:5]) if a != b)}
    def count_rank_changes(key):
        c = Counter()
        for p in pids:
            for l in ('A', 'B'):
                b = diag[p]['base_rank'][l]; r = diag[p][key][l]
                if b is None or r is None: c['none'] += 1
                elif r < b: c['improved'] += 1
                elif r > b: c['worsened'] += 1
                else: c['same'] += 1
        return dict(c)
    diag_sum = {'base_to_rerank': count_rank_changes('rerank_rank'), 'base_to_fuse': count_rank_changes('fuse_rank'),
                'rerank_lost_top10_units_n': sum(len(v['rerank_top10_lost']) for v in diag.values()),
                'fuse_recovered_units_n': sum(len(v['fuse_top10_recovered_from_rerank_loss']) for v in diag.values()),
                'mean_top5_set_churn_base_to_fuse': round(sum(v['top5_set_churn_base_to_fuse'] for v in diag.values())/24, 3),
                'mean_top5_order_churn_base_to_fuse': round(sum(v['top5_order_churn_base_to_fuse'] for v in diag.values())/24, 3)}
    # hand-computed fixture + self-fusion sanity + real tie-group ordering + k=61 descriptive
    hand = rrf([[1,2,3,4],[2,1,4,3]], 60, 100)
    hand_ok = (hand == [1,2,3,4]) and abs(1/(60+1)+1/(60+1) - 2/61) < 1e-15
    self_ok = True; k61_diff = 0; tie_ok = True; tie_group_ok = True; tie_groups_total = 0
    for p in pids:
        if rrf([bases[p], bases[p]], 60, 100) != bases[p]: self_ok = False
        if rrf([rrs[p], rrs[p]], 60, 100) != rrs[p]: self_ok = False
        if rrf([bases[p], rrs[p]], 61, 100) != fuses[p]: k61_diff += 1
        # score ties on FUSE and sorted-by-chunk_id check
        rb = {c: i for i, c in enumerate(bases[p], 1)}; rrn = {c: i for i, c in enumerate(rrs[p], 1)}
        sc = {c: 1/(60+rb[c]) + 1/(60+rrn[c]) for c in bases[p]}
        groups = {}
        for c, v in sc.items(): groups.setdefault(round(v, 15), []).append(c)
        for v, cs in groups.items():
            if len(cs) > 1:
                tie_groups_total += 1
                ordered = [c for c in fuses[p] if c in set(cs)]
                if ordered != sorted(cs): tie_group_ok = False
        # constant-score tie negative control on reversed input
        sh = bases[p][::-1]
        good = [c for c, _ in sorted(zip(sh, [0.0]*100), key=lambda z: (-z[1], z[0]))]
        bad = [c for c, _ in sorted(zip(sh, [0.0]*100), key=lambda z: (-z[1],))]
        if not (good == sorted(sh) and bad == sh and good != bad): tie_ok = False
    assert hand_ok and self_ok and tie_ok and tie_group_ok
    # base regression against frozen P2R13/P2R14 arm values
    if cfg['name'] == 'P2R10_bank':
        exp = {'BASE': (6, 16), 'RERANK': (11, 18)}; exp_cand = {'BASE': 24, 'RERANK': 24}
    else:
        exp = {'BASE': (6, 18), 'RERANK': (8, 14)}; exp_cand = {'BASE': 23, 'RERANK': 23}
    for a in ('BASE', 'RERANK'):
        assert arm_sum[a]['all_required_units@5'] == exp[a][0] and arm_sum[a]['all_required_units@10'] == exp[a][1], (cfg['name'], a, arm_sum[a])
        assert arm_sum[a]['candidate_all_units'] == exp_cand[a]
    return {
        'bank': cfg['name'], 'raw_sha256': hashlib.sha256(open(cfg['raw'],'rb').read()).hexdigest(),
        'arm_summaries': arm_sum, 'contrasts': contrasts, 'sensitivities': sens,
        'rank_diagnostics': diag, 'rank_diagnostics_summary': diag_sum,
        'checks': {'hand_fixture_ok': hand_ok, 'self_fusion_identity_sanity_ok': self_ok, 'k61_diff_queries_descriptive': k61_diff,
                   'constant_tie_negative_ok': tie_ok, 'real_tie_groups_total': tie_groups_total, 'real_tie_groups_sorted_by_chunk_id_ok': tie_group_ok,
                   'candidate_permutation_n': 24, 'base_regression_ok': True},
        'docs': n_docs}

P2R10 = {
    'name': 'P2R10_bank', 'raw': 'p2r13_rerank_raw.json', 'gold': 'p2r11_gold_units.json', 'bank': 'p2r10_bank.json',
    'db': 'rag_p2_arxiv_ext_bge_b.db', 'base_key': 'base_top100', 'rerank_key': 'rerank_top100',
    'shared_docs': ['arxiv:2506.23611','arxiv:2507.05248','arxiv:2509.13211','arxiv:2502.19982','arxiv:2510.00705'],
}
P2R6B = {
    'name': 'P2R6B_old_bank', 'raw': 'p2r14_retrieval_raw.json', 'gold': 'p2r14_gold_units.json', 'bank': 'p2r6b_bank.json',
    'db': 'rag_p2_arxiv_bge.db', 'base_key': 'EN_RRF_B100', 'rerank_key': 'rerank_top100',
    'shared_docs': ['arxiv:2502.03373','arxiv:2504.03234'],
}
# topics and sensitivity defs
g10 = json.load(open('p2r11_gold_units.json', encoding='utf-8'))
P2R10['topics'] = {p: g10['nearest_old_layers'][p]['topic_batch'] for p in g10['nearest_old_layers']}
pids10 = [q['pid'] for q in g10['queries']]
layers = g10['nearest_old_layers']
P2R10['shared_chunk_pids'] = set(g10['shared_chunk_pairs'])
s10 = {'exclude_shared_doc_queries': [p for p in pids10 if p not in set(g10['shared_doc_pairs'])],
       'exclude_shared_chunk_queries': [p for p in pids10 if p not in set(g10['shared_chunk_pairs'])]}
for d in P2R10['shared_docs']: s10['leave_one_shared_doc_out_'+d] = [p for p in pids10 if d not in (json.load(open('p2r10_bank.json',encoding='utf-8'))[[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))].index(p)]['A_doc'], json.load(open('p2r10_bank.json',encoding='utf-8'))[[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))].index(p)]['B_doc'])]
for pair in [('HQ07','HQ15'),('HQ10','HQ21'),('HQ14','HQ22'),('HQ17','HQ26')]: s10['leave_one_shared_chunk_pair_out_'+'_'.join(pair)] = [p for p in pids10 if p not in pair]
s10['drop_HQ10'] = [p for p in pids10 if p != 'HQ10']; s10['drop_HQ21'] = [p for p in pids10 if p != 'HQ21']; s10['drop_HQ10_HQ21'] = [p for p in pids10 if p not in ('HQ10','HQ21')]
touch85={p for p in pids10 if layers[p]['touch_085']}; both85={p for p in pids10 if layers[p]['both_085']}; touch90={p for p in pids10 if layers[p]['touch_090']}; touch80={p for p in pids10 if layers[p]['touch_080']}; both80={p for p in pids10 if layers[p]['both_080']}
for name, drop in [('exclude_touch085',touch85),('exclude_both085',both85),('exclude_touch090',touch90),('exclude_touch080',touch80),('exclude_both080',both80)]: s10[name]=[p for p in pids10 if p not in drop]
s10['stratum_touch085']=sorted(touch85); s10['stratum_not_touch085']=[p for p in pids10 if p not in touch85]
s10['stratum_both085']=sorted(both85); s10['stratum_not_both085']=[p for p in pids10 if p not in both85]
s10['stratum_touch090']=sorted(touch90); s10['stratum_not_touch090']=[p for p in pids10 if p not in touch90]
P2R10['sens_defs'] = s10
g14 = json.load(open('p2r14_gold_units.json', encoding='utf-8'))
pids6 = [q['pid'] for q in g14['queries']]
P2R14_BANK = {q['pid']: q for q in json.load(open('p2r6b_bank.json', encoding='utf-8'))}
P2R6B['topics'] = None
P2R6B['shared_chunk_pids'] = set()
for u in g14['units']:
    pass
# shared chunk pids from gold shared_acceptable_chunks
for c, n in g14['shared_acceptable_chunks'].items():
    for u in g14['units']:
        if int(c) in u['acceptable']: P2R6B['shared_chunk_pids'].add(u['pid'])
s6 = {'exclude_shared_doc_queries': [p for p in pids6 if P2R14_BANK[p]['A_doc'] not in set(g14['shared_docs']) and P2R14_BANK[p]['B_doc'] not in set(g14['shared_docs'])],
      'exclude_shared_chunk_queries': [p for p in pids6 if p not in P2R6B['shared_chunk_pids']]}
for d in P2R6B['shared_docs']: s6['leave_one_shared_doc_out_'+d] = [p for p in pids6 if d not in (P2R14_BANK[p]['A_doc'], P2R14_BANK[p]['B_doc'])]
for c, n in g14['shared_acceptable_chunks'].items():
    ps = sorted({u['pid'] for u in g14['units'] if int(c) in u['acceptable']})
    if len(ps) == 2: s6['leave_one_shared_chunk_pair_out_'+'_'.join(ps)] = [p for p in pids6 if p not in ps]
s6['drop_HP13'] = [p for p in pids6 if p != 'HP13']; s6['drop_HP31'] = [p for p in pids6 if p != 'HP31']; s6['drop_HP13_HP31'] = [p for p in pids6 if p not in ('HP13','HP31')]
s6['exclude_HP03_translation_fail'] = [p for p in pids6 if p != 'HP03']
s6['drop_HP03_HP12_near_dup'] = [p for p in pids6 if p not in ('HP03','HP12')]
s6['drop_HP08_HP32_near_dup'] = [p for p in pids6 if p not in ('HP08','HP32')]
s6['drop_both_near_dup_pairs'] = [p for p in pids6 if p not in ('HP03','HP12','HP08','HP32')]
P2R6B['sens_defs'] = s6

out = {
    'meta': {
        'definition_version': 'rag-def-v3-20261224', 'stats_version': 'rag-stats-v3.1-20261224',
        'prereg': 'p2r15_prereg.md', 'design_label': 'post_hoc_two_bank_exploratory_repair',
        'two_bank_reuse': True, 'blind_to_trigger_evidence': False, 'p2r13_result_visible': True, 'p2r14_result_visible': True,
        'design_origin': 'post_hoc_after_p2r13_and_p2r14_results', 'researcher_df': 'unaccounted_post_hoc_design_selection',
        'inference_status': 'exploratory_only', 'mcnemar_p': None, 'mcnemar_reason': 'not_computed_by_design',
        'confirmatory_supported': 0, 'stats_seed': SEED, 'bootstrap_B': B,
        'fusion_rule': 'FUSE_RRF_B100 = RRF(k=60, tie=(-score,chunk_id), depth=100)(BASE_top100, RERANK_top100)',
        'primary_family': 'F1: FUSE_RRF_B100 - BASE on all_required_units@5;B=100, separate for P2R10 and P2R6B (no pooling)',
    },
    'banks': {'P2R10': evaluate(P2R10), 'P2R6B': evaluate(P2R6B)},
}
json.dump(out, open('p2r15_fusion_results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote p2r15_fusion_results.json')
for bname, b in out['banks'].items():
    print('\n===', bname)
    for a, s in b['arm_summaries'].items():
        print(a, 'all5', s['all_required_units@5'], 'all10', s['all_required_units@10'], 'micro', s['unit_recall_micro@5_pct'], 'any5', s['any_unit@5'], 'docrep5', s['doc_represented@5'], 'cand', s['candidate_all_units'])
    for cid in ['F1_FUSE_vs_BASE_all5','F1_FUSE_vs_BASE_all10','F2_FUSE_vs_RERANK_all5','F2_FUSE_vs_RERANK_all10','F3_FUSE_vs_BASE_all10']:
        x = b['contrasts'][cid]
        print(cid, 'a,b,c,d,tie', x['a'], x['b'], x['c'], x['d'], x['tie'], 'delta', x['delta_sum'], x['delta_pp'], 'bq', x['b_queries'], 'cq', x['c_queries'], 'qCI', x['query_bootstrap_CI_unclustered_display']['ci95_pp'], 'ph', x['pigeonhole_CI_doc_cluster_sensitivity_posthoc']['ci95_pp'], 'LODO', x['LODO_range_pp']['doc']['min'], x['LODO_range_pp']['doc']['max'], 'eff', x['effective_clusters'])
    print('diag', b['rank_diagnostics_summary'])
    print('checks', b['checks'])
