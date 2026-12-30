# -*- coding: utf-8 -*-
import json, random, hashlib
res=json.load(open('p2r15_fusion_results.json',encoding='utf-8'))
rc=json.load(open('p2r15_report_check.json',encoding='utf-8'))
def check_bank(name, rawf, goldf, bankf, basekey, exp):
    raw=json.load(open(rawf,encoding='utf-8')); gold=json.load(open(goldf,encoding='utf-8'))
    bank={q['pid']:q for q in json.load(open(bankf,encoding='utf-8'))}
    pids=[q['pid'] for q in gold['queries']]
    units={}
    for u in gold['units']: units.setdefault(u['pid'],{})[u['label']]=set(u['acceptable'])
    def rrf(lists,k=60,depth=100):
        sc={}
        for lst in lists:
            for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
        return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
    def allk(ids,p,k):
        t=set(ids[:k]); return int(all(bool(t&units[p][l]) for l in ('A','B')))
    def vals(arm,k):
        out=[]
        for p in pids:
            b=raw['per_query'][p][basekey][:100]; r=raw['per_query'][p]['rerank_top100'][:100]
            f=rrf([b,r],60,100)
            ids={'BASE':b,'RERANK':r,'FUSE_RRF_B100':f}[arm]
            out.append(allk(ids,p,k))
        return out
    def st(a,b): return {'delta':sum(x-y for x,y in zip(a,b)),'b':sum(1 for x,y in zip(a,b) if x==1 and y==0),'c':sum(1 for x,y in zip(a,b) if x==0 and y==1),'tie':sum(1 for x,y in zip(a,b) if x==y)}
    got={'F1_FUSE_vs_BASE_all5':st(vals('FUSE_RRF_B100',5),vals('BASE',5)),
         'F1_FUSE_vs_BASE_all10':st(vals('FUSE_RRF_B100',10),vals('BASE',10)),
         'F2_FUSE_vs_RERANK_all5':st(vals('FUSE_RRF_B100',5),vals('RERANK',5)),
         'F2_FUSE_vs_RERANK_all10':st(vals('FUSE_RRF_B100',10),vals('RERANK',10))}
    for cid,g in got.items():
        x=res['banks'][name]['contrasts'][cid]
        assert g=={'delta':x['delta_sum'],'b':x['b'],'c':x['c'],'tie':x['tie']}, (name,cid,g,x)
    assert (got['F1_FUSE_vs_BASE_all5']['delta'],got['F1_FUSE_vs_BASE_all10']['delta'])==exp[name]
    # candidate sets/permutation
    for p in pids:
        b=raw['per_query'][p][basekey][:100]; r=raw['per_query'][p]['rerank_top100'][:100]; f=rrf([b,r],60,100)
        assert len(f)==100 and len(set(f))==100 and set(f)==set(b)==set(r)
    # LODO n_docs & n_rem dist in results
    c=res['banks'][name]['contrasts']['F1_FUSE_vs_BASE_all5']['LODO_range_pp']['doc']
    assert c['n_docs']==exp[name+'_ndocs'] if name+'_ndocs' in exp else True
    return got
exp={'P2R10':(4,2),'P2R6B':(5,2)}
# add ndocs keys
exp['P2R10_ndocs']=43; exp['P2R6B_ndocs']=46
g10=check_bank('P2R10','p2r13_rerank_raw.json','p2r11_gold_units.json','p2r10_bank.json','base_top100',exp)
g6=check_bank('P2R6B','p2r14_retrieval_raw.json','p2r14_gold_units.json','p2r6b_bank.json','EN_RRF_B100',exp)
# synthetic k=61 fixture (Worker24): X ranks (1,13), Y (5,8) -> k60 X wins, k61 Y wins
def rrf_score(ra,rb,k): return 1/(k+ra)+1/(k+rb)
assert rrf_score(1,13,60) > rrf_score(5,8,60)
assert rrf_score(1,13,61) < rrf_score(5,8,61)
# hand fixture
def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
assert rrf([[1,2,3,4],[2,1,4,3]],60,100)==[1,2,3,4]
# bootstrap synthetic
vals=[1,0,0,-1]+[0]*20
def md(seed,B=5000):
    rng=random.Random(seed); out=[]
    for _ in range(B): out.append(sum(vals[rng.randrange(24)] for _ in range(24))/24)
    out.sort(); return round(sum(out)/len(out),8)
assert md(20261241)==md(20261241) and md(20261241)!=md(20261242)
# protected hashes vs manifests
m13=json.load(open('p2r13_manifest.json',encoding='utf-8')); m14=json.load(open('p2r14_manifest.json',encoding='utf-8'))
files=['p2r13_rerank_raw.json','p2r13_rerank_results.json','p2r10_bank.json','p2r11_gold_units.json']
sha_ok={f:hashlib.sha256(open(f,'rb').read()).hexdigest()==m13[f]['sha256'] for f in files}
for f in ['p2r14_retrieval_raw.json','p2r14_rerank_results.json','p2r14_gold_units.json','p2r6b_bank.json']:
    sha_ok[f]=hashlib.sha256(open(f,'rb').read()).hexdigest()==m14[f]['sha256']
assert all(sha_ok.values()), sha_ok
assert rc['scan_pass'] is True and rc['all_required_present'] is True and len(rc['injection_hits'])>0
out={'checks':{'P2R10':g10,'P2R6B':g6},'k61_fixture_ok':True,'hand_fixture_ok':True,'bootstrap_seed_changes':True,
     'protected_sha_ok':sha_ok,'report_scan_pass':rc['scan_pass'],
     'notes':['FUSE is deterministic RRF(k=60) of frozen BASE/RERANK orders; no model/retrieval calls',
              'both banks reused and results visible; post-hoc exploratory; no pooling/no p','confirmatory_supported=0']}
json.dump(out,open('p2r15_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({'checks':out['checks'],'k61_fixture_ok':True,'hand_fixture_ok':True,'protected_ok':all(sha_ok.values()),'report_scan_pass':rc['scan_pass']},ensure_ascii=False,indent=2))
