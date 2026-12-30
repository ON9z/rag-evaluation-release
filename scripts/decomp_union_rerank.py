# -*- coding: utf-8 -*-
import json, pathlib, sqlite3, math, random, collections
import numpy as np
from sentence_transformers import CrossEncoder
OUT=pathlib.Path(__file__).resolve().parent
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
base={x['id']:x for x in json.loads((OUT/'results_multi39_bgererank.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
sub={x['id']:x for x in json.loads((OUT/'results_multi39_subq_bge.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
conn=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
chunks={i-1:{'doc_id':d,'text':t} for i,d,t in conn.execute('SELECT id,doc_id,text FROM chunks')}
conn.close()
ce=CrossEncoder(str(OUT/'models'/'bge-reranker-base'),device='cpu')
def cov(qid,sel):
    a=ann[qid]; t=set(sel); u=[bool(t&set(x['acceptable_chunks'])) for x in a['required_quotes']]
    return int(all(u)),sum(u)/len(u)
def distinct(qid,sel):
    a=ann[qid]; t=set(sel); hd=[]
    for x in a['required_quotes']:
        hd.append({chunks[c]['doc_id'] for c in t&set(x['acceptable_chunks'])})
    return int(all(hd) and any(d1!=d2 for d1 in hd[0] for d2 in hd[1]))
def union(qid,key):
    out=[]; seen=set()
    for j in (1,2):
        for c in sub[f'{qid}_S{j}'][key]:
            if c not in seen: seen.add(c); out.append(c)
    return out
res={}
for name,key in [('union_top5_origrerank','top5_ids'),('union_top50_origrerank','top50_ids')]:
    details={}
    for qid,a in ann.items():
        cands=union(qid,key)
        pairs=[(a['query'],chunks[c]['text']) for c in cands]
        sc=ce.predict(pairs,batch_size=32,show_progress_bar=False)
        ranked=[int(c) for c,_ in sorted(zip(cands,[float(x) for x in sc]),key=lambda x:-x[1])][:5]
        details[qid]={'top5_ids':ranked,'n_cands':len(cands),'scores':[float(x) for x in sc]}
    res[name]=details
# eval
def mcnemar(a,b):
    n=a+b
    if n==0:return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired(a,b,B=5000,seed=1):
    n=len(a); d=[x-y for x,y in zip(a,b)]; rng=random.Random(seed); bs=sorted(sum(d[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x>y for x,y in zip(a,b)); bo=sum(x<y for x,y in zip(a,b))
    return {'a':round(sum(a)/n*100,2),'b':round(sum(b)/n*100,2),'diff_pp':round(sum(d)/n*100,2),'ci_pp':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],'a_only':ao,'b_only':bo,'p_two_sided':round(mcnemar(ao,bo),4)}
out={'note':'exploratory post-hoc secondary merge after primary; not confirmatory','methods':{}}
for name,det in res.items():
    allv=[cov(q,det[q]['top5_ids'])[0] for q in ann]
    rec=[cov(q,det[q]['top5_ids'])[1] for q in ann]
    dis=[distinct(q,det[q]['top5_ids']) for q in ann]
    base_all=[cov(q,base[q]['top5_ids'])[0] for q in ann]
    base_rec=[cov(q,base[q]['top5_ids'])[1] for q in ann]
    out['methods'][name]={'all@5':round(sum(allv)/39*100,2),'unit_recall@5':round(sum(rec)/39*100,2),'distinct_source_all@5':round(sum(dis)/39*100,2),
        'vs_baseline_all':paired(allv,base_all),'vs_baseline_recall':paired(rec,base_rec),
        'details':{q:{'top5_ids':det[q]['top5_ids'],'n_cands':det[q]['n_cands']} for q in ann}}
    print(name,out['methods'][name]['all@5'],out['methods'][name]['unit_recall@5'],out['methods'][name]['distinct_source_all@5'],out['methods'][name]['vs_baseline_all'])
(OUT/'decomp_secondary_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
