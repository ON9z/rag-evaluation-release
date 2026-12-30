# -*- coding: utf-8 -*-
import json, hashlib, random, re
raw=json.load(open('p2r12_retrieval_raw.json',encoding='utf-8'))
gold=json.load(open('p2r11_gold_units.json',encoding='utf-8'))
res=json.load(open('p2r12_retrieval_results.json',encoding='utf-8'))
units={}
for u in gold['units']: units.setdefault(u['pid'],{})[u['label']]=set(u['acceptable'])
def all5(ids,p):
    t=set(ids); return int(all(bool(t & units[p][lab]) for lab in ('A','B')))
pids=[q['pid'] for q in gold['queries']]
def cnt(arm,topk):
    if arm=='ZH_RRF_B100': return [all5(raw['per_query'][p]['ZH_RRF_B100'][:topk],p) for p in pids]
    if arm=='EN_RRF_B100': return [all5(raw['per_query'][p]['EN_RRF_B100'][:topk],p) for p in pids]
    if arm=='ZH_RRF_B50': return [all5(raw['per_query'][p]['ZH_RRF_B50'][:topk],p) for p in pids]
    if arm=='EN_RRF_B50': return [all5(raw['per_query'][p]['EN_RRF_B50'][:topk],p) for p in pids]
    if arm=='ZH_dense_B50': return [all5(raw['per_query'][p]['dense_zh_top100'][:topk],p) for p in pids]
    if arm=='EN_dense_B50': return [all5(raw['per_query'][p]['dense_en_top100'][:topk],p) for p in pids]
    if arm=='BM25_only_B100': return [all5(raw['per_query'][p]['bm25_top100'][:topk],p) for p in pids]
    raise KeyError(arm)
def cstats(arm,ref):
    a=cnt(arm,5); b=cnt(ref,5)
    return {'delta':sum(x-y for x,y in zip(a,b)),'b':sum(1 for x,y in zip(a,b) if x==1 and y==0),'c':sum(1 for x,y in zip(a,b) if x==0 and y==1),'tie':sum(1 for x,y in zip(a,b) if x==y)}
chk={
 'F1':cstats('EN_RRF_B100','ZH_RRF_B100'),
 'F2a':cstats('EN_dense_B50','ZH_dense_B50'),
 'F2b':cstats('EN_RRF_B50','ZH_RRF_B50'),
 'arm_counts_all5':{a:sum(cnt(a,5)) for a in ['ZH_RRF_B100','EN_RRF_B100','ZH_RRF_B50','EN_RRF_B50','ZH_dense_B50','EN_dense_B50','BM25_only_B100']},
 'BM25_only_all5':sum(cnt('BM25_only_B100',5)),
 'B100prefix_ne_B50':sum(1 for p in pids if raw['per_query'][p]['ZH_RRF_B100'][:50]!=raw['per_query'][p]['ZH_RRF_B50']),
}
assert chk['F1']=={'delta':1,'b':2,'c':1,'tie':21}, chk
assert chk['F2a']=={'delta':-1,'b':1,'c':2,'tie':21}, chk
assert chk['F2b']=={'delta':1,'b':2,'c':1,'tie':21}, chk
assert chk['B100prefix_ne_B50']==24
# bootstrap seed negative control on synthetic nonzero vector
vals=[1,0,0,-1]+[0]*20
def mean_draw(vals,seed,B=5000):
    rng=random.Random(seed); out=[]
    for _ in range(B): out.append(sum(vals[rng.randrange(24)] for _ in range(24))/24)
    out.sort(); return round(sum(out)/len(out),8), [out[int(.025*(B-1))], out[int(.975*(B-1))]]
a1=mean_draw(vals,20261241); a2=mean_draw(vals,20261241); a3=mean_draw(vals,20261242)
assert a1==a2 and a1!=a3
# report scanner negative control
bad_patterns=['significant','p=0.01','独立验证','confirmatory supported','纯语言因果','复现了']
good_text='confirmatory_supported=0; same_bank_exploratory_followup; descriptive only'
def scan(t):
    return [x for x in bad_patterns if x in t]
assert scan(good_text)==[], scan(good_text)
assert scan(good_text+' significant p=0.01 独立验证')==['significant','p=0.01','独立验证']
# all contrast mcnemar_p null
for cid,x in res['contrasts'].items():
    for met in ('all5','all10'):
        assert x[met]['mcnemar_p'] is None and x[met]['mcnemar_reason']=='not_computed_by_design'
json.dump({'checks':chk,'bootstrap_same_seed_identical':a1==a2,'bootstrap_seed_changes':a1!=a3,'report_scanner_selftest':True,'protected_sha':raw['meta']['protected_sha_after']},open('p2r12_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({'checks':chk,'bootstrap_seed_changes':a1!=a3,'report_scanner_selftest':True},ensure_ascii=False,indent=2))
