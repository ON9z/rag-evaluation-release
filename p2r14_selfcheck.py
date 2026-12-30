# -*- coding: utf-8 -*-
import json, random, hashlib
raw=json.load(open('p2r14_retrieval_raw.json',encoding='utf-8'))
gold=json.load(open('p2r14_gold_units.json',encoding='utf-8'))
res=json.load(open('p2r14_rerank_results.json',encoding='utf-8'))
p2r7=json.load(open('p2r7_retrieval_results_corrected.json',encoding='utf-8'))
rc=json.load(open('p2r14_report_check.json',encoding='utf-8'))
units={}
for u in gold['units']: units.setdefault(u['pid'],{})[u['label']]=set(u['acceptable'])
pids=[q['pid'] for q in gold['queries']]
def allk(ids,p,k):
    t=set(ids[:k]); return int(all(bool(t & units[p][lab]) for lab in ('A','B')))
def c(arm,k):
    key='EN_RRF_B100' if arm=='base' else 'rerank_top100'
    return [allk(raw['per_query'][p][key],p,k) for p in pids]
def st(a,b): return {'delta':sum(x-y for x,y in zip(a,b)),'b':sum(1 for x,y in zip(a,b) if x==1 and y==0),'c':sum(1 for x,y in zip(a,b) if x==0 and y==1),'tie':sum(1 for x,y in zip(a,b) if x==y)}
chk={'all5':st(c('rr',5),c('base',5)),'all10':st(c('rr',10),c('base',10))}
assert chk['all5']=={'delta':2,'b':6,'c':4,'tie':14}
assert chk['all10']=={'delta':-4,'b':3,'c':7,'tie':14}
assert res['contrast']['all5']['delta_sum']==2 and res['contrast']['all10']['delta_sum']==-4
assert res['checks']['gold_1based_match_n']==0 and res['checks']['gold_1based_negative_control_pass'] is True
assert res['checks']['gold_bank_cross_match']==48 and res['checks']['permutation_n']==24 and res['checks']['candidate_identity_n']==24
assert res['checks']['m_eq_2_all'] is True and res['checks']['micro_equals_macro'] is True
ref={x['pid']:x for x in p2r7['arms']['D_B100']['details']}
mm=[p for p in pids if raw['per_query'][p]['ZH_RRF_B100'][:5]!=ref[p]['top5_ids'] or raw['per_query'][p]['ZH_RRF_B100'][:10]!=ref[p]['top10_ids'] or raw['per_query'][p]['ZH_RRF_B100'][:50]!=ref[p]['top50_ids']]
assert mm==[]
for p in pids:
    assert set(raw['per_query'][p]['EN_RRF_B100'])==set(raw['per_query'][p]['rerank_top100'])
ts=raw['preflight']['token_stats']; assert ts['n_pairs']==2400 and ts['n_gt512']==0 and ts['unique_chunks']==1037 and ts['unique_chunks_gt512']==0
assert raw['preflight']['all_max_abs_score_diff_repeat_shuffled']<=1e-4 and raw['preflight']['top5_mismatch_repeat']==[]
# tie negative control
c0=raw['per_query'][pids[0]]['EN_RRF_B100']; sh=c0[::-1]
good=[x for x,_ in sorted(zip(sh,[0.0]*100),key=lambda z:(-z[1],z[0]))]
bad=[x for x,_ in sorted(zip(sh,[0.0]*100),key=lambda z:(-z[1],))]
assert good==sorted(c0) and bad==sh and good!=bad
# bootstrap synthetic
vals=[1,0,0,-1]+[0]*20
def md(seed,B=5000):
    rng=random.Random(seed); out=[]
    for _ in range(B): out.append(sum(vals[rng.randrange(24)] for _ in range(24))/24)
    out.sort(); return round(sum(out)/len(out),8)
assert md(20261241)==md(20261241) and md(20261241)!=md(20261242)
# direct expected hashes (fail-closed)
EXP={'p2r6b_bank.json':'c82e84f9ce1659815a1537b9b297d36af7bf0959947722191c9fa63e670edf33',
 'p2r7_queries_en.json':'649cd9cd4be3427e4719da434393fe12a5c41d03cb91a650dc744792bf29764f',
 'p2r7_retrieval_results_corrected.json':'e32e7548b1d16d632ffceb097d3f0a101e371ec11f168573247d1c7b3550f354',
 'p2r7_audit_results.json':'38a77ce76accf409d6e39d5da69ccbff9a7716263b4275b5b1f1635538f79191',
 'rag_p2_arxiv_bge.db':'96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e',
 'p2r10_bank.json':'310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87',
 'p2r13_rerank_raw.json':json.load(open('p2r13_manifest.json',encoding='utf-8'))['p2r13_rerank_raw.json']['sha256'],
 'p2r13_rerank_results.json':json.load(open('p2r13_manifest.json',encoding='utf-8'))['p2r13_rerank_results.json']['sha256']}
sha_ok={f:(hashlib.sha256(open(f,'rb').read()).hexdigest()==h) for f,h in EXP.items()}
assert all(sha_ok.values()), sha_ok
assert raw['meta']['protected_sha_before']==raw['meta']['protected_sha_after']
assert rc['scan_pass'] is True and rc['all_required_present'] is True and len(rc['injection_scan_hits'])>0
out={'checks':chk,'zh_rrf_reproduction_mismatch':mm,'token_check':ts,'candidate_invariance':True,'constant_tie_neg':True,
     'bootstrap_seed_changes':True,'protected_sha_expected':sha_ok,'report_scan':rc,'gold_1based_match_n':0,
     'deviation_notes':['Worker22/23 audits returned after run; not audit-before-run; post-run fixes are metadata/selfcheck/report only',
                        'old bank history: P2R-7 translation/decomp/retrieval (D_B100 11/24, A2 12/24 visible), P2R-8 decomp audit Stop',
                        'translation reused with HP03 fidelity issue; ITT + exclude_HP03 sensitivity',
                        'repeat pass2 used sorted-order input; no identical-order full repeat; maxdiff 1.5e-6 top5 stable',
                        'candidate_all 23/24 both arms; HP19-A chunk 778 is candidate miss; candidate invariant only guard']}
json.dump(out,open('p2r14_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({'checks':chk,'zh_repro_ok':mm==[],'protected_ok':all(sha_ok.values()),'report_scan_pass':rc['scan_pass'],'gold_1based_match_n':0},ensure_ascii=False,indent=2))
