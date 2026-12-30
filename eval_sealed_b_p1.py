# -*- coding: utf-8 -*-
import json,pathlib,sqlite3,collections,random,math,statistics
from sentence_transformers import CrossEncoder
OUT=pathlib.Path('.')
qs=[json.loads(l) for l in open('sealed_b_queries.jsonl',encoding='utf-8') if l.strip()]
qmap={q['pid']:q for q in qs}
dec={r['id']:r for r in json.loads((OUT/'sealed_b_decomp_validation.json').read_text(encoding='utf-8'))['rows']}
base={x['id']:x for x in json.loads((OUT/'results_sealed_b_baseline.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
sub={x['id']:x for x in json.loads((OUT/'results_sealed_b_subq.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
subqtext={json.loads(l)['id']:json.loads(l)['query'] for l in open('sealed_b_subq_queries.jsonl',encoding='utf-8') if l.strip()}
con=sqlite3.connect('rag_expanded_bge_v2.db'); chunks={i-1:t for i,t in con.execute('select id,text from chunks')}; docof={i-1:d for i,d in con.execute('select id,doc_id from chunks')}; con.close()
# score top5 pairs for A3
ce=CrossEncoder(str(OUT/'models'/'bge-reranker-base'),device='cuda')
scores={}; mismatch=[]; npairs=0
for q in qs:
    qid=q['pid']; k=dec[qid]['k']
    if k!=2: continue
    for j in (1,2):
        sid=f'{qid}_S{j}'; ids=list(sub[sid]['top5_ids']); pairs=[(subqtext[sid],chunks[c]) for c in ids]
        sc=[float(x) for x in ce.predict(pairs,batch_size=32,show_progress_bar=False)]; npairs+=len(ids)
        order=[c for c,_ in sorted(zip(ids,sc),key=lambda x:-x[1])]
        if order!=ids: mismatch.append((sid,ids,order))
        scores[sid]=dict(zip(ids,sc))
print('scored pairs',npairs,'order mismatches',len(mismatch))
def zlist(sid):
    ids=list(sub[sid]['top5_ids']); vals=[scores[sid][c] for c in ids]; lo,hi=min(vals),max(vals); rng=hi-lo
    return ids,{c:((scores[sid][c]-lo)/rng if rng>0 else 0.0) for c in ids}
def merge_c(qid):
    ids1,z1=zlist(f'{qid}_S1'); ids2,z2=zlist(f'{qid}_S2'); lists=[ids1,ids2]; zs=[z1,z2]; ptr=[1,1]
    sel=[]; prov=[]
    for i in [0,1]:
        c=lists[i][0]
        if c not in sel: sel.append(c); prov.append(f'S{i+1}r1')
    while len(sel)<5:
        cands=[]
        for i in [0,1]:
            while ptr[i]<len(lists[i]) and lists[i][ptr[i]] in sel: ptr[i]+=1
            if ptr[i]<len(lists[i]):
                c=lists[i][ptr[i]]; cands.append((zs[i][c],-c,-i,c,i,ptr[i]))
        if not cands: break
        _,_,_,c,i,r=max(cands); sel.append(c); prov.append(f'S{i+1}r{r+1}'); ptr[i]+=1
    if len(sel)<5:
        for c in base[qid]['top5_ids']:
            if len(sel)>=5: break
            if c not in sel: sel.append(c); prov.append('baseline_fill')
    return sel[:5],prov
def merge_rr(qid):
    ls=[[c for c in sub[f'{qid}_S{j}']['top5_ids']] for j in (1,2)]
    sel=[]
    for r in range(5):
        for l in ls:
            if len(sel)<5 and r<len(l) and l[r] not in sel: sel.append(l[r])
    if len(sel)<5: sel += [c for c in base[qid]['top5_ids'] if c not in sel][:5-len(sel)]
    return sel[:5],['rr']*len(sel[:5])
def cov(qid,sel):
    q=qmap[qid]; t=set(sel); u=[int(bool(t&set(x['acceptable_chunks']))) for x in q['required_quotes']]
    docs=[{docof.get(c) for c in t&set(x['acceptable_chunks'])} for x in q['required_quotes']]
    distinct=int(all(docs) and (len(docs)==1 or any(d1!=d2 for d1 in docs[0] for d2 in docs[1])))
    allowed={x['doc_id'] for x in q['required_quotes']}; docrep=int(allowed<={docof.get(c) for c in t if docof.get(c)})
    return int(all(u)),sum(u)/len(u),distinct,docrep
arms={'A0_baseline':{},'A2_decomp_RR':{},'A3_decomp_C':{}}
provs={}
for q in qs:
    qid=q['pid']; k=dec[qid]['k']; b=base[qid]['top5_ids']
    if k==1: a2=b; a3=b; p2=['k1_baseline']; p3=['k1_baseline']
    else: a2,p2=merge_rr(qid); a3,p3=merge_c(qid)
    arms['A0_baseline'][qid]=b; arms['A2_decomp_RR'][qid]=a2; arms['A3_decomp_C'][qid]=a3
    provs[qid]={'k':k,'A2':p2,'A3':p3,'sel_A2':a2,'sel_A3':a3,'sel_A0':b}
def metrics(arm):
    vals=[cov(q,arms[arm][q]) for q in qmap]
    n=len(vals); return {'n':n,'all_required_units@5':round(sum(v[0] for v in vals)/n*100,2),'unit_recall_micro@5':round(sum(v[1] for v in vals)/n*100,2),'unit_recall_macro@5':round(sum(v[1] for v in vals)/n*100,2),'distinct_acceptable_source_all@5':round(sum(v[2] for v in vals)/n*100,2),'doc_represented@5':round(sum(v[3] for v in vals)/n*100,2)}
mets={arm:metrics(arm) for arm in arms}
# union oracle
orc50=[]; orc5=[]
for q in qs:
    qid=q['pid']; k=dec[qid]['k']
    if k==1: c50=set(base[qid]['top50_ids']); c5=set(base[qid]['top5_ids'])
    else:
        c50=set(sub[f'{qid}_S1']['top50_ids'])|set(sub[f'{qid}_S2']['top50_ids']); c5=set(sub[f'{qid}_S1']['top5_ids'])|set(sub[f'{qid}_S2']['top5_ids'])
    orc50.append(cov(qid,c50)[0]); orc5.append(cov(qid,c5)[0])
mets['union_top50_oracle']={'all_required_units@5':round(sum(orc50)/len(orc50)*100,2)}
mets['union_top5_oracle']={'all_required_units@5':round(sum(orc5)/len(orc5)*100,2)}
# contrasts
def mcnemar(b,c):
    n=b+c
    if n==0:return 1.0
    k=min(b,c); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def qboot(vals,B=5000,seed=20261224):
    rng=random.Random(seed); n=len(vals); bs=sorted(sum(vals[rng.randrange(n)] for _ in range(n))/n for _ in range(B)); return [round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)]
def docs_of(qid): return [u['doc_id'] for u in qmap[qid]['required_quotes']]
all_docs={d for q in qs for d in docs_of(q['pid'])}; docq=collections.Counter()
for q in qs:
    for d in set(docs_of(q['pid'])): docq[d]+=1
def doc_boot(arm,ref,B=5000,seed=20261224,node=False):
    docs=sorted(all_docs); rng=random.Random(seed); diffs=[]; rows=[(q['pid'],docs_of(q['pid'])) for q in qs]
    basevals={qid:cov(qid,arms[arm][qid])[0]-cov(qid,arms[ref][qid])[0] for qid in qmap}
    for _ in range(B):
        if node:
            wd=collections.Counter(rng.choice(docs) for _ in range(len(docs))); ws=[wd[a]*wd[b] for _, (a,b) in rows]
        else:
            ca=collections.Counter(rng.choice(docs) for _ in range(len(docs))); cb=collections.Counter(rng.choice(docs) for _ in range(len(docs))); ws=[ca[a]*cb[b] for _, (a,b) in rows]
        den=sum(ws)
        if den: diffs.append(sum(w*basevals[qid] for w,(qid,_) in zip(ws,rows))/den)
    diffs.sort(); n=len(diffs); return {'ci95_pp':[round(diffs[int(.025*(n-1))]*100,2),round(diffs[int(.975*(n-1))]*100,2)],'weighted_diff_pp':round(sum(diffs)/n*100,2),'zero_weight_draws':B-n}
def lodo(arm,ref):
    out=[]
    for d in sorted(all_docs):
        subq=[q['pid'] for q in qs if d not in docs_of(q['pid'])]
        if subq: out.append((round(sum(cov(q,arms[arm][q])[0]-cov(q,arms[ref][q])[0] for q in subq)/len(subq)*100,2),len(subq),d))
    out.sort(); return {'min':out[0],'max':out[-1],'n_docs':len(out)}
contrasts={}
for name,a,b in [('A3_vs_A2_primary','A3_decomp_C','A2_decomp_RR'),('A3_vs_A0','A3_decomp_C','A0_baseline'),('A2_vs_A0','A2_decomp_RR','A0_baseline')]:
    va=[cov(q,arms[a][q])[0] for q in qmap]; vb=[cov(q,arms[b][q])[0] for q in qmap]; diffs=[x-y for x,y in zip(va,vb)]
    bo=sum(1 for d in diffs if d==1); co=sum(1 for d in diffs if d==-1)
    contrasts[name]={'diff_pp':round(sum(diffs)/len(diffs)*100,2),'b':bo,'c':co,'mcnemar_p_descriptive_unclustered':round(mcnemar(bo,co),4),'query_bootstrap_CI_unclustered':qboot(diffs),'pigeonhole_CI_doc_cluster_sensitivity':doc_boot(a,b),'node_single_weight_CI_doc_cluster_sensitivity':doc_boot(a,b,node=True),'LODO_range_pp':lodo(a,b)}
out={'prereg':'sealed_b_p1_prereg.md','n':120,'k_dist':dict(collections.Counter(dec[q['pid']]['k'] for q in qs)),'score_pairs':npairs,'score_order_mismatches':len(mismatch),'metrics':mets,'contrasts':contrasts,'doc_reuse':{'unique_docs':len(all_docs),'docs_reused_ge2':sum(1 for v in docq.values() if v>=2),'max_reuse':max(docq.values()),'docs_single':sum(1 for v in docq.values() if v==1)},'prov_sample':{k:provs[k] for k in list(provs)[:5]}}
(OUT/'sealed_b_p1_results.json').write_text(json.dumps({**out,'provs':provs},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
