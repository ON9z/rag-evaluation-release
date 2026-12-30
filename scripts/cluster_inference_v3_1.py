# -*- coding: utf-8 -*-
"""v3.1 cluster-aware statistics audit for multi39 (C, primary, baseline); non-destructive."""
import json,pathlib,collections,random,math
OUT=pathlib.Path('.')
canon=json.loads((OUT/'canonical_units_v3.json').read_text(encoding='utf-8'))
ann={r['id']:r for r in canon['rows'] if r['source_file']=='queries_multi39_annotated.jsonl'}
def docs_of(qid): return [u['doc_id'] for u in ann[qid]['units']]
rows=[]; dec=json.loads((OUT/'decomp_experiment_results.json').read_text(encoding='utf-8'))['rows']
primary={r['qid']:r['merged'] for r in dec}
base={x['id']:x['top5_ids'] for x in json.loads((OUT/'results_multi39_bgererank.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
cres={r['qid']:r['sel'] for r in json.loads((OUT/'decomp_score_merge_results.json').read_text(encoding='utf-8'))['rows']}
def cov(qid,sel):
    t=set(sel); return int(all(bool(t&set(u['v3_acceptable'])) for u in ann[qid]['units']))
for q in ann:
    ds=docs_of(q); rows.append({'q':q,'A':ds[0],'B':ds[1],'base':cov(q,base[q]),'primary':cov(q,primary[q]),'C':cov(q,cres[q]),'author':'advisor_authored'})
# doc incidence and endpoint overlap
docq=collections.Counter()
for r in rows:
    for d in set([r['A'],r['B']]): docq[d]+=1
Adocs={r['A'] for r in rows}; Bdocs={r['B'] for r in rows}; all_docs=set(docq)
reuse={d for d,c in docq.items() if c>=2}
# contrast metadata
def mcnemar(b,c):
    n=b+c
    if n==0:return 1.0
    k=min(b,c); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def query_boot(vals,B=5000,seed=20261224):
    rng=random.Random(seed); n=len(vals); out=[sum(vals[rng.randrange(n)] for _ in range(n))/n for _ in range(B)]; out.sort(); return [round(out[int(.025*(B-1))]*100,2),round(out[int(.975*(B-1))]*100,2)]
def pigeonhole(arm,ref,B=5000,seed=20261224):
    docs=sorted(all_docs); rng=random.Random(seed); diffs=[]
    for _ in range(B):
        ca=collections.Counter(rng.choice(docs) for _ in range(len(docs)))
        cb=collections.Counter(rng.choice(docs) for _ in range(len(docs)))
        num=den=0.0
        for r in rows:
            w=ca[r['A']]*cb[r['B']]
            if w: num += w*(r[arm]-r[ref]); den += w
        if den: diffs.append(num/den)
    diffs.sort(); n=len(diffs); return {'ci95_pp':[round(diffs[int(.025*(n-1))]*100,2),round(diffs[int(.975*(n-1))]*100,2)],'weighted_diff_pp':round(sum(diffs)/n*100,2),'frac_positive':round(sum(x>0 for x in diffs)/n,3),'zero_weight_draws':B-n}
def node_boot(arm,ref,B=5000,seed=20261224):
    # single physical-doc weight per doc, applied regardless of A/B role
    docs=sorted(all_docs); rng=random.Random(seed); diffs=[]
    for _ in range(B):
        wd=collections.Counter(rng.choice(docs) for _ in range(len(docs)))
        num=den=0.0
        for r in rows:
            w=wd[r['A']]*wd[r['B']]
            if w: num += w*(r[arm]-r[ref]); den += w
        if den: diffs.append(num/den)
    diffs.sort(); n=len(diffs); return {'ci95_pp':[round(diffs[int(.025*(n-1))]*100,2),round(diffs[int(.975*(n-1))]*100,2)],'weighted_diff_pp':round(sum(diffs)/n*100,2),'frac_positive':round(sum(x>0 for x in diffs)/n,3),'zero_weight_draws':B-n}
def lodo(arm,ref):
    out=[]
    for d in sorted(all_docs):
        sub=[r for r in rows if r['A']!=d and r['B']!=d]
        if sub: out.append((round(sum(r[arm]-r[ref] for r in sub)/len(sub)*100,2),len(sub),d))
    out.sort(); return {'min':out[0],'max':out[-1],'n_docs':len(out)}
def discordant(arm,ref):
    b=[r for r in rows if r[arm]==1 and r[ref]==0]; c=[r for r in rows if r[arm]==0 and r[ref]==1]
    allq=b+c
    # connected components by shared docs among discordant queries
    idx={r['q']:i for i,r in enumerate(allq)}; parent=list(range(len(allq)))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    def union(i,j):
        ri,rj=find(i),find(j)
        if ri!=rj: parent[ri]=rj
    for i in range(len(allq)):
        for j in range(i+1,len(allq)):
            if set([allq[i]['A'],allq[i]['B']]) & set([allq[j]['A'],allq[j]['B']]): union(i,j)
    comps=collections.Counter(find(i) for i in range(len(allq)))
    udocs=set()
    for r in allq: udocs|={r['A'],r['B']}
    return {'b_queries':[(r['q'],r['A'],r['B']) for r in b],'c_queries':[(r['q'],r['A'],r['B']) for r in c],
            'n_discordant_queries':len(allq),'discordant_unique_docs':len(udocs),'discordant_doc_components':len(comps),
            'discordant_shared_docs':len(udocs&reuse),'discordant_queries_using_reused_doc':sum(1 for r in allq if r['A'] in reuse or r['B'] in reuse)}
out={'stats_version':'rag-stats-v3.1-20261224','dataset':'multi39','n_queries':39,'doc_reuse':{'unique_docs':len(all_docs),'docs_reused_ge2':len(reuse),'max_reuse':max(docq.values()),'docs_single_use':sum(1 for v in docq.values() if v==1),
       'endpoint_A_unique':len(Adocs),'endpoint_B_unique':len(Bdocs),'endpoint_overlap_docs':len(Adocs&Bdocs),'per_doc_query_counts':dict(sorted(docq.items(),key=lambda x:-x[1]))},
     'author_dependence':{'advisor_authored_all':all(r['author']=='advisor_authored' for r in rows),'author_batch_metadata':'not_recorded','author_batch_dependence_unidentifiable':True,'author_batch_count':'unknown(1 advisor family)'},
     'contrasts':{}}
for name,arm,ref in [('C_vs_baseline','C','base'),('primary_vs_baseline','primary','base'),('C_vs_primary','C','primary')]:
    vals=[r[arm]-r[ref] for r in rows]; b=sum(1 for x in vals if x==1); c=sum(1 for x in vals if x==-1)
    out['contrasts'][name]={'point_diff_pp':round(sum(vals)/len(vals)*100,2),'b':b,'c':c,
        'mcnemar_p_descriptive_unclustered':round(mcnemar(b,c),4),
        'query_bootstrap_CI_unclustered':query_boot(vals),
        'pigeonhole_CI_doc_cluster_sensitivity_posthoc':pigeonhole(arm,ref),
        'node_single_weight_CI_doc_cluster_sensitivity_posthoc':node_boot(arm,ref),
        'LODO_range_pp':lodo(arm,ref),
        'discordant':discordant(arm,ref),
        'tags':['posthoc_exploratory','descriptive_unclustered'] if name!='primary_vs_baseline' else ['posthoc_exploratory','descriptive_unclustered'],
        'note':'exact McNemar and query bootstrap are descriptive/unclustered only; doc-cluster bootstrap is sensitivity because shared docs exist and author/batch unidentifiable'}
(OUT/'cluster_aware_v3_1_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
