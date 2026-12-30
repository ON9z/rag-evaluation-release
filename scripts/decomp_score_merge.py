# -*- coding: utf-8 -*-
import json,pathlib,sqlite3,math,random,collections
from sentence_transformers import CrossEncoder
OUT=pathlib.Path('.')
canon=json.loads((OUT/'canonical_units_v3.json').read_text(encoding='utf-8'))
ann={r['id']:r for r in canon['rows'] if r['source_file']=='queries_multi39_annotated.jsonl'}
dec={r['id']:r['subqueries'] for r in json.loads((OUT/'multi39_decomp_validation.json').read_text(encoding='utf-8'))['rows']}
sub={x['id']:x for x in json.loads((OUT/'results_multi39_subq_bge.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
base={x['id']:x for x in json.loads((OUT/'results_multi39_bgererank.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
subqtext={json.loads(l)['id']:json.loads(l)['query'] for l in open('queries_multi39_subq.jsonl',encoding='utf-8') if l.strip()}
conn=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
chunks={i-1:t for i,t in conn.execute('select id,text from chunks')}; docof={i-1:d for i,d in conn.execute('select id,doc_id from chunks')}
conn.close()
ce=CrossEncoder(str(OUT/'models'/'bge-reranker-base'),device='cpu')
# score top5 lists and verify order
scores={}; mismatch=[]; n_pairs=0
for qid in ann:
    for j in range(1,len(dec[qid])+1):
        sid=f'{qid}_S{j}'; ids=list(sub[sid]['top5_ids']); pairs=[(subqtext[sid],chunks[c]) for c in ids]
        sc=[float(x) for x in ce.predict(pairs,batch_size=32,show_progress_bar=False)]; n_pairs+=len(ids)
        order=[c for c,_ in sorted(zip(ids,sc),key=lambda x:-x[1])]
        if order!=ids: mismatch.append((sid,ids,order))
        scores[sid]=dict(zip(ids,sc))
print('scored pairs',n_pairs,'order mismatches',len(mismatch)); print('mismatch examples',mismatch[:5])
if mismatch:
    print('STOP: score order mismatch; per prereg not proceeding')
    raise SystemExit(2)
def zlist(sid):
    ids=list(sub[sid]['top5_ids']); vals=[scores[sid][c] for c in ids]
    lo,hi=min(vals),max(vals); rng=hi-lo
    return ids,{c:((scores[sid][c]-lo)/rng if rng>0 else 0.0) for c in ids}
def merge(qid):
    ids1,z1=zlist(f'{qid}_S1'); ids2,z2=zlist(f'{qid}_S2')
    lists=[ids1,ids2]; zs=[z1,z2]; ptr=[0,0]
    sel=[]; prov=[]
    # forced top1 S1,S2
    for i in [0,1]:
        c=lists[i][0]
        if c not in sel: sel.append(c); prov.append(f'S{i+1}r1')
        ptr[i]=1
    while len(sel)<5:
        cands=[]
        for i in [0,1]:
            while ptr[i]<len(lists[i]) and lists[i][ptr[i]] in sel: ptr[i]+=1
            if ptr[i]<len(lists[i]):
                c=lists[i][ptr[i]]; cands.append((zs[i][c],-c,-i, c, i, ptr[i]))
        if not cands: break
        cands.sort(reverse=True); z,_,_,c,i,r=cands[0]
        sel.append(c); prov.append(f'S{i+1}r{r+1}'); ptr[i]+=1
    if len(sel)<5:
        for c in base[qid]['top5_ids']:
            if len(sel)>=5: break
            if c not in sel: sel.append(c); prov.append('baseline_fill')
    return sel[:5],prov
def cov(qid,sel):
    r=ann[qid]; t=set(sel); u=[int(bool(t&set(x['v3_acceptable']))) for x in r['units']]
    rec=sum(u)/len(u); allv=int(all(u)); docs=[{docof.get(c) for c in t&set(x['v3_acceptable'])} for x in r['units']]
    distinct=int(all(docs) and any(d1!=d2 for d1 in docs[0] for d2 in docs[1]))
    allowed={x['doc_id'] for x in r['units']}; docrep=int(allowed<={docof.get(c) for c in t if docof.get(c)})
    return allv,rec,distinct,docrep
def mcnemar(a,b):
    n=a+b
    if n==0:return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired(a,b,seed=20261224,B=5000):
    n=len(a); d=[x-y for x,y in zip(a,b)]; rng=random.Random(seed); bs=sorted(sum(d[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x>y for x,y in zip(a,b)); bo=sum(x<y for x,y in zip(a,b))
    return {'a':round(sum(a)/n*100,2),'b':round(sum(b)/n*100,2),'diff_pp':round(sum(d)/n*100,2),'ci95_pp':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],'a_only':ao,'b_only':bo,'mcnemar_p':round(mcnemar(ao,bo),4)}
rows=[]; merged={}
for qid in ann:
    sel,prov=merge(qid); merged[qid]={'top5':sel,'prov':prov}
    a=cov(qid,sel); b=cov(qid,base[qid]['top5_ids'])
    rows.append({'qid':qid,'base':b,'new':a,'sel':sel,'prov':prov,'base_top5':base[qid]['top5_ids']})
# primary RR merged from existing results
primary={r['qid']:r['merged'] for r in json.loads((OUT/'decomp_experiment_results.json').read_text(encoding='utf-8'))['rows']}
allv=[r['new'][0] for r in rows]; basev=[r['base'][0] for r in rows]; primv=[cov(q,primary[q])[0] for q in ann]
rec=[r['new'][1] for r in rows]; baserec=[r['base'][1] for r in rows]; primrec=[cov(q,primary[q])[1] for q in ann]
out={'prereg':'decomp_c_prereg.md','n':39,'scored_pairs':n_pairs,'score_order_mismatches':len(mismatch),
     'new':{'all@5':round(sum(allv)/39*100,2),'unit_recall_macro@5':round(sum(rec)/39*100,2),'distinct_acceptable_source_all@5':round(sum(r['new'][2] for r in rows)/39*100,2),'doc_represented@5':round(sum(r['new'][3] for r in rows)/39*100,2)},
     'paired_new_vs_baseline':{'all':paired(allv,basev),'recall':paired(rec,baserec)},
     'paired_new_vs_primary_rr':{'all':paired(allv,primv),'recall':paired(rec,primrec)},
     'baseline_all@5':round(sum(basev)/39*100,2),'primary_rr_all@5':round(sum(primv)/39*100,2),
     'prov_counts':dict(collections.Counter(p for r in rows for p in r['prov'])),
     'baseline_overlap_mean':round(sum(len(set(r['sel'])&set(r['base_top5'])) for r in rows)/39,2),
     'discordant_vs_primary':[(r['qid'],cov(r['qid'],primary[r['qid']])[0],r['new'][0]) for r in rows if cov(r['qid'],primary[r['qid']])[0]!=r['new'][0]],
     'discordant_vs_baseline':[(r['qid'],r['base'][0],r['new'][0]) for r in rows if r['base'][0]!=r['new'][0]],
     'rows':rows}
(OUT/'decomp_score_merge_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},ensure_ascii=False,indent=2))
