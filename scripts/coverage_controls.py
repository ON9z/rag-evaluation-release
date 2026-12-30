# -*- coding: utf-8 -*-
import json, pathlib, sqlite3, math, random
import jieba
OUT=pathlib.Path(__file__).resolve().parent
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}; con.close()
STOP=set('的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它'.split())
def toks(s): return {t for t in jieba.lcut((s or '').lower()) if t.strip() and t not in STOP and (len(t)>=2 or t.isalnum())}
def qcover(ids,q,alpha):
    if not ids:return []
    qt=toks(q); n=len(ids); sel=[]; covered=set()
    while len(sel)<5 and len(sel)<len(ids):
        best=None;bs=-1e9
        for rank,x in enumerate(ids):
            if x in sel: continue
            rel=(n-1-rank)/(n-1) if n>1 else 1.0
            ct=toks(texts[x]); new=len((ct&qt)-covered)/max(len(qt),1)
            s=alpha*rel+(1-alpha)*new
            if s>bs:bs=s;best=x
        sel.append(best); covered |= (toks(texts[best])&qt)
    return sel
def cov(a,sel):
    t=set(sel); u=[bool(t&set(x['acceptable_chunks'])) for x in a['required_quotes']]
    return int(all(u)),sum(u)/len(u)
def mcnemar(a,b):
    n=a+b
    if n==0:return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired_bin(a,b,B=5000,seed=1):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]; rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
    return {'a':round(sum(a)/n*100,2),'b':round(sum(b)/n*100,2),'diff':round((sum(a)-sum(b))/n*100,2),'ci':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],'ao':ao,'bo':bo,'p':round(mcnemar(ao,bo),4)}
out={}; lines=['# Coverage-aware selection controls（multi39，同一 top50 候选池）','']
for rf in ['results_multi39_bgererank.json','results_multi39_mmarco.json','results_multi21_bgererank.json']:
    if not (OUT/rf).exists(): continue
    data=json.loads((OUT/rf).read_text(encoding='utf-8'))
    # only hybrid_rerank for alpha/oracle/random
    details=data['hybrid_rerank']['details']; by={x['id']:x for x in details}
    qids=[q for q in ann if q in by]; n=len(qids); res={}
    # baseline & qcover alphas
    base_all=[]; base_rec=[]; base_ids={}
    alpha_res={}
    for alpha in [0,0.25,0.5,0.75,1.0]:
        vals=[]; recs=[]
        for qid in qids:
            ids=by[qid]['top50_ids']; sel=qcover(ids,ann[qid]['query'],alpha); a,r=cov(ann[qid],sel); vals.append(a); recs.append(r)
        alpha_res[str(alpha)]={'all@5':round(sum(vals)/n*100,2),'unit_recall@5':round(sum(recs)/n*100,2)}
        if alpha==1.0: base_all=vals; base_rec=recs
    res['alpha_curve']=alpha_res
    # oracle @5 = best possible within top50: all@50, recall@50
    oa=[]; orr=[]
    for qid in qids:
        a=ann[qid]; t50=set(by[qid]['top50_ids']); u=[bool(t50&set(x['acceptable_chunks'])) for x in a['required_quotes']]
        oa.append(int(all(u))); orr.append(sum(u)/len(u))
    res['oracle@5_from_top50']={'all@5':round(sum(oa)/n*100,2),'unit_recall@5':round(sum(orr)/n*100,2)}
    # random-5 from top50 MC mean
    rng=random.Random(20261224); ra=[]; rr=[]
    for qid in qids:
        ids=by[qid]['top50_ids']; a=ann[qid]
        for _ in range(100):
            sel=rng.sample(ids,min(5,len(ids))); x,r=cov(a,sel); ra.append(x); rr.append(r)
    res['random5_from_top50']={'all@5':round(sum(ra)/len(ra)*100,2),'unit_recall@5':round(sum(rr)/len(rr)*100,2)}
    # qcover .5 vs baseline paired
    c5=[]; cr5=[]
    for qid in qids:
        sel=qcover(by[qid]['top50_ids'],ann[qid]['query'],0.5); a,r=cov(ann[qid],sel); c5.append(a); cr5.append(r)
    res['qcover_0.5_vs_baseline']={'all':paired_bin(c5,base_all),'recall':paired_bin(cr5,base_rec)}
    # qcover on each method in file
    meth={}
    for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if m not in data: continue
        d={x['id']:x for x in data[m]['details']}; b=[]; c=[]
        for qid in qids:
            if qid not in d: continue
            ids=d[qid].get('top50_ids',d[qid]['top5_ids']); a=ann[qid]
            b.append(cov(a,ids[:5])[0]); c.append(cov(a,qcover(ids,a['query'],0.5))[0])
        meth[m]=paired_bin(c,b)
    res['methods_qcover_vs_baseline']=meth
    out[rf]=res
    lines += [f'## {rf}','', f'- n={n}; baseline all@5={alpha_res["1.0"]["all@5"]}%, qcover α=.5 all@5={alpha_res["0.5"]["all@5"]}%; oracle@5_from_top50 all@5={res["oracle@5_from_top50"]["all@5"]}%, unit_recall={res["oracle@5_from_top50"]["unit_recall@5"]}%; random5 all@5={res["random5_from_top50"]["all@5"]}%, unit_recall={res["random5_from_top50"]["unit_recall@5"]}%','']
    lines += ['| alpha | all@5 | unit_recall@5 |','|---:|---:|---:|']
    for k,v in alpha_res.items(): lines.append(f"| {k} | {v['all@5']}% | {v['unit_recall@5']}% |")
    lines += ['', '| method | base all@5 | qcover all@5 | diff pp | CI | ao/bo | p |','|---|---:|---:|---|---|---|---:|']
    for m,v in meth.items(): lines.append(f"| {m} | {v['b']} | {v['a']} | {v['diff']:+} | [{v['ci'][0]:+},{v['ci'][1]:+}] | {v['ao']}/{v['bo']} | {v['p']} |")
    lines.append('')
(OUT/'coverage_controls.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
(OUT/'coverage_controls.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('\n'.join(lines))
