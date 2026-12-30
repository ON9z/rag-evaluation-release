# -*- coding: utf-8 -*-
import json, pathlib, sqlite3, collections, math, random
import jieba, numpy as np
OUT=pathlib.Path(__file__).resolve().parent
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
docs={cid-1:d for cid,d in con.execute('select id,doc_id from chunks')}
texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}
EM={cid-1:np.frombuffer(b,dtype='float32').copy() for cid,b in con.execute('select id,embedding from chunks')}
con.close()
for k in EM: EM[k]/=max(np.linalg.norm(EM[k]),1e-9)
STOP=set('的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它'.split())
def toks(s): return {t for t in jieba.lcut((s or '').lower()) if t.strip() and t not in STOP and (len(t)>=2 or t.isalnum())}
def baseline(ids): return ids[:5]
def qcover(ids,q,alpha=0.5):
    if not ids:return []
    qt=toks(q); n=len(ids); sel=[]; covered=set()
    while len(sel)<5 and len(sel)<len(ids):
        best=None; bs=-1e9
        for rank,x in enumerate(ids):
            if x in sel: continue
            rel=(n-1-rank)/(n-1) if n>1 else 1.0
            ct=toks(texts[x]); new=len((ct&qt)-covered)/max(len(qt),1)
            s=alpha*rel+(1-alpha)*new
            if s>bs: bs=s; best=x
        sel.append(best); covered |= (toks(texts[best])&qt)
    return sel
def mmr(ids,lam=0.7):
    if not ids:return []
    n=len(ids); sel=[]
    while len(sel)<5 and len(sel)<len(ids):
        best=None;bs=-1e9
        for rank,x in enumerate(ids):
            if x in sel: continue
            rel=(n-1-rank)/(n-1) if n>1 else 1.0
            sim=max((float(np.dot(EM[x],EM[y])) for y in sel),default=0.0)
            s=lam*rel-(1-lam)*sim
            if s>bs:bs=s;best=x
        sel.append(best)
    return sel
def ev_single_q(qid,sel,acc):
    return int(bool(set(sel)&acc))
def mcnemar(a,b):
    n=a+b
    if n==0:return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired_bin(a,b,B=5000,seed=1):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]; rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
    return {'a':round(sum(a)/n*100,2),'b':round(sum(b)/n*100,2),'diff':round((sum(a)-sum(b))/n*100,2),'ci':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],'ao':ao,'bo':bo,'p':round(mcnemar(ao,bo),4)}
out={}; lines=['# Coverage-aware rerank generality check','']
# multi39 methods
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
for rf in ['results_multi39_bgererank.json','results_multi39_mmarco.json']:
    if not (OUT/rf).exists(): continue
    data=json.loads((OUT/rf).read_text(encoding='utf-8'))
    lines += [f'## {rf}','', '| method | n | base all@5 | qcover all@5 | diff pp | CI | ao/bo | p |','|---|---:|---:|---:|---|---|---|---:|']
    for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if m not in data: continue
        d={x['id']:x for x in data[m]['details']}; qids=[q for q in ann if q in d]
        b=[]; c=[]; base_u=[]; qc_u=[]
        for qid in qids:
            a=ann[qid]; req=a['required_quotes']
            def cov(sel):
                t=set(sel); return [1 if t&set(u['acceptable_chunks']) else 0 for u in req]
            ids=d[qid].get('top50_ids',d[qid]['top5_ids'])
            x=baseline(ids); y=qcover(ids,a['query'],0.5)
            cb=cov(x); cy=cov(y)
            b.append(int(all(cb))); c.append(int(all(cy))); base_u.append(sum(cb)/len(cb)); qc_u.append(sum(cy)/len(cy))
        pr=paired_bin(c,b)
        lines.append(f"| {m} | {len(qids)} | {pr['b']} | {pr['a']} | {pr['diff']:+} | [{pr['ci'][0]:+},{pr['ci'][1]:+}] | {pr['ao']}/{pr['bo']} | {pr['p']} |")
    lines.append('')
# single24 / para24 BGE
for rf,annf in [('results_bge_single24.json','queries_single24_annotated.jsonl'),('results_bge_para24.json','queries_para24_annotated.jsonl')]:
    if not (OUT/rf).exists(): continue
    A={json.loads(l)['id']:json.loads(l) for l in (OUT/annf).read_text(encoding='utf-8').splitlines() if l.strip()}
    data=json.loads((OUT/rf).read_text(encoding='utf-8')); lines += [f'## {rf} (BGE)','', '| method | n | base hit@5 | qcover hit@5 | diff pp | CI | ao/bo | p |','|---|---:|---:|---:|---|---|---|---:|']
    for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if m not in data: continue
        d={x['id']:x for x in data[m]['details']}; qids=[q for q in A if q in d]
        b=[]; c=[]
        for qid in qids:
            acc=set(A[qid]['acceptable_chunks']); ids=d[qid].get('top50_ids',d[qid]['top5_ids'])
            b.append(int(bool(set(baseline(ids))&acc))); c.append(int(bool(set(qcover(ids,A[qid]['query'],0.5))&acc)))
        pr=paired_bin(c,b)
        lines.append(f"| {m} | {len(qids)} | {pr['b']} | {pr['a']} | {pr['diff']:+} | [{pr['ci'][0]:+},{pr['ci'][1]:+}] | {pr['ao']}/{pr['bo']} | {pr['p']} |")
    lines.append('')
(OUT/'coverage_generality.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
