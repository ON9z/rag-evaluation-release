# -*- coding: utf-8 -*-
import json, random, hashlib
raw=json.load(open('p2r11_retrieval_raw.json',encoding='utf-8'))
gold=json.load(open('p2r11_gold_units.json',encoding='utf-8'))
res=json.load(open('p2r11_retrieval_results.json',encoding='utf-8'))
units={}
for u in gold['units']: units.setdefault(u['pid'],{})[u['label']]=set(u['acceptable'])
def all5(ids,p):
    t=set(ids); return int(all(bool(t & units[p][lab]) for lab in ('A','B')))
pids=[q['pid'] for q in gold['queries']]
p1=[all5(raw['per_query'][p]['A2_standard']['top5'],p)-all5(raw['per_query'][p]['D_B100'][:5],p) for p in pids]
m1=[all5(raw['per_query'][p]['A2_div_docgreedy']['top5'],p)-all5(raw['per_query'][p]['A2_interleave_P50']['top5'],p) for p in pids]
assert sum(all5(raw['per_query'][p]['A2_standard']['top5'],p) for p in pids)==7
assert sum(all5(raw['per_query'][p]['D_B100'][:5],p) for p in pids)==5
assert sum(1 for d in p1 if d==1)==3 and sum(1 for d in p1 if d==-1)==1
assert all(d==0 for d in m1)
# bootstrap seed really used: synthetic nonzero diffs
vals=[1,0,0,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
def mean_draw(vals,seed,B=5000):
    rng=random.Random(seed); out=[]
    for _ in range(B):
        out.append(sum(vals[rng.randrange(len(vals))] for _ in range(len(vals)))/len(vals))
    out.sort(); return round(sum(out)/len(out),8), [out[int(.025*(B-1))], out[int(.975*(B-1))]]
a1=mean_draw(vals,20261241); a2=mean_draw(vals,20261241); a3=mean_draw(vals,20261242)
assert a1==a2 and a1!=a3
# union miss
miss=[p for p in pids if not all(bool(set(raw['per_query'][p]['union']) & units[p][lab]) for lab in ('A','B'))]
assert miss==['HQ26'], miss
# P_len stats
print(json.dumps({'P1_recomputed':{'delta':sum(p1),'b':sum(1 for d in p1 if d==1),'c':sum(1 for d in p1 if d==-1)},'M1_recomputed_delta':sum(m1),'union_candidate_miss':miss,'bootstrap_seed_changes':a1!=a3,'bootstrap_same_seed_identical':a1==a2},ensure_ascii=False,indent=2))
json.dump({'P1_recomputed':{'delta':sum(p1),'b':sum(1 for d in p1 if d==1),'c':sum(1 for d in p1 if d==-1)},'M1_recomputed_delta':sum(m1),'union_candidate_miss':miss,'bootstrap_seed_changes':a1!=a3,'bootstrap_same_seed_identical':a1==a2},open('p2r11_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
