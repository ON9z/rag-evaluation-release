# -*- coding: utf-8 -*-
"""Doc-cluster / dyadic pigeonhole bootstrap sensitivity for existing paired results (v3 defs)."""
import json,pathlib,collections,random,math
OUT=pathlib.Path('.')
canon=json.loads((OUT/'canonical_units_v3.json').read_text(encoding='utf-8'))
ann={r['id']:r for r in canon['rows'] if r['source_file']=='queries_multi39_annotated.jsonl'}
def docs_of(qid): return [u['doc_id'] for u in ann[qid]['units']]
inc=collections.Counter()
for q in ann:
    for d in set(docs_of(q)): inc[d]+=1
# outcomes
dec=json.loads((OUT/'decomp_experiment_results.json').read_text(encoding='utf-8'))['rows']
primary={r['qid']:r['merged'] for r in dec}
base={x['id']:x['top5_ids'] for x in json.loads((OUT/'results_multi39_bgererank.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
cres={r['qid']:r['sel'] for r in json.loads((OUT/'decomp_score_merge_results.json').read_text(encoding='utf-8'))['rows']}
def cov(qid,sel):
    t=set(sel); return int(all(bool(t&set(u['v3_acceptable'])) for u in ann[qid]['units']))
def mcnemar(b,c):
    n=b+c
    if n==0:return 1.0
    k=min(b,c); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
rows=[]
for q in ann:
    rows.append({'q':q,'A':docs_of(q)[0],'B':docs_of(q)[1],'base':cov(q,base[q]),'primary':cov(q,primary[q]),'C':cov(q,cres[q])})
# bootstrap functions
def query_boot(vals,B=5000,seed=20261224):
    rng=random.Random(seed); n=len(vals); out=[]
    for _ in range(B): out.append(sum(vals[rng.randrange(n)] for _ in range(n))/n)
    out.sort(); return [round(out[int(.025*(B-1))]*100,2),round(out[int(.975*(B-1))]*100,2)]
def cluster_boot_perm(rows,arm,ref,B=5000,seed=20261224):
    # pigeonhole bootstrap: resample A-docs and B-docs independently with replacement; weight W_A*W_B
    docs=sorted({r['A'] for r in rows}|{r['B'] for r in rows})
    rng=random.Random(seed); diffs=[]; zeros=0
    for _ in range(B):
        ca=collections.Counter(rng.choice(docs) for _ in range(len(docs)))
        cb=collections.Counter(rng.choice(docs) for _ in range(len(docs)))
        num=0.0; den=0.0
        for r in rows:
            w=ca[r['A']]*cb[r['B']]
            if w:
                num += w*(r[arm]-r[ref]); den += w
        if den==0: zeros+=1; continue
        diffs.append(num/den)
    diffs.sort(); n=len(diffs)
    return {'ci95_pp':[round(diffs[int(.025*(n-1))]*100,2),round(diffs[int(.975*(n-1))]*100,2)],'weighted_diff_pp':round(sum(diffs)/n*100,2),'frac_positive':round(sum(x>0 for x in diffs)/n,3),'zero_weight_draws':zeros}
def leave_one_doc_out(rows,arm,ref):
    out=[]
    for d in sorted(inc):
        sub=[r for r in rows if r['A']!=d and r['B']!=d]
        if not sub: continue
        diff=sum(r[arm]-r[ref] for r in sub)/len(sub)
        out.append((round(diff*100,2),len(sub),d))
    out.sort()
    return {'n_docs':len(out),'min':out[0],'max':out[-1],'dropped_docs_changing_sign':[x for x in out if x[0]<0][:5]}
contrasts={}
for name,arm,ref in [('C_vs_baseline','C','base'),('primary_vs_baseline','primary','base'),('C_vs_primary','C','primary')]:
    vals=[r[arm]-r[ref] for r in rows]
    b=sum(1 for x in vals if x==1); c=sum(1 for x in vals if x==-1)
    contrasts[name]={'mean_diff_pp':round(sum(vals)/len(vals)*100,2),'b':b,'c':c,'exact_mcnemar_p':round(mcnemar(b,c),4),
                     'query_bootstrap_ci95_pp':query_boot(vals),
                     'pigeonhole_doc_bootstrap':cluster_boot_perm(rows,arm,ref),
                     'leave_one_doc_out':leave_one_doc_out(rows,arm,ref)}
out={'n_queries':len(rows),'n_unique_docs':len(inc),'doc_reuse_max':max(inc.values()),'docs_reused_ge2':sum(1 for v in inc.values() if v>=2),'top_reused':inc.most_common(10),
     'definitions':{'exact_mcnemar':'descriptive only; assumes independent discordant pairs; violated by shared docs','query_boot':'iid query bootstrap; ignores shared docs','pigeonhole':'resample endpoint A docs and endpoint B docs independently with replacement; weight=W_A*W_B; Owen 2007 / Davezies et al. 2021','leave_one_doc_out':'drop all queries incident to a doc'},
     'contrasts':contrasts}
(OUT/'cluster_inference_v3_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
