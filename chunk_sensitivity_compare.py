# -*- coding: utf-8 -*-
"""Paired gold_doc_keyword_chunk_hit@5 comparison across chunk sizes (300/500/800) on orig28."""
import json, pathlib, random, math
OUT=pathlib.Path(__file__).resolve().parent
ann={}
for l in (OUT/'queries_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); ann[(r['corpus'],r['set'],r['id'])]=set(r['acceptable_chunks'])
RUNS=[('500','v2_55','results_v2_55_orig28_mmarco.json'),
      ('300','c300_55','results_300_orig28_mmarco.json'),
      ('800','c800_55','results_800_orig28_mmarco.json')]
def vec(corpus,rf,m):
    p=OUT/rf
    if not p.exists(): return None
    d=json.loads(p.read_text(encoding='utf-8'))[m]['details']
    out={}
    for x in d:
        acc=ann.get((corpus,'orig28',x['id']),set())
        out[x['id']]=int(bool(set(x['top5_ids'])&acc)) if acc else None
    return out
def mcnemar(a,b):
    n=a+b
    if n==0: return 1.0
    k=min(a,b)
    return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired(a,b,seed=20261223,B=5000):
    ks=[k for k in a if a[k] is not None and b.get(k) is not None]
    n=len(ks); da=[a[k] for k in ks]; db=[b[k] for k in ks]
    diffs=[x-y for x,y in zip(da,db)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(da,db)); bo=sum(x==0 and y==1 for x,y in zip(da,db))
    return {'n':n,'a':round(sum(da)/n*100,2),'b':round(sum(db)/n*100,2),'diff':round((sum(da)-sum(db))/n*100,2),
            'ci':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],
            'a_only':ao,'b_only':bo,'p':round(mcnemar(ao,bo),4)}
lines=['# Chunk size sensitivity (orig28, mmarco, gold_doc_keyword_chunk_hit@5)', '',
       '| method | 500% | 300% | 300-500 pp (95% CI) | 800% | 800-500 pp (95% CI) |', '|---|---:|---:|---|---:|---|']
for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
    vs={}
    for tag,c,rf in RUNS:
        v=vec(c,rf,m)
        if v: vs[tag]=v
    if '500' not in vs: continue
    def cell(tag):
        if tag not in vs: return '-','-'
        r=paired(vs[tag],vs['500'])
        return f"{r['a']}%", f"{r['diff']:+} pp [{r['ci'][0]:+},{r['ci'][1]:+}] (a/b {r['a_only']}/{r['b_only']}, p={r['p']})"
    v300,c300=cell('300'); v800,c800=cell('800')
    lines.append(f"| {m} | {paired(vs['500'],vs['500'])['a']}% | {v300} | {c300} | {v800} | {c800} |")
(OUT/'chunk_sensitivity.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
