# -*- coding: utf-8 -*-
"""Offline coverage-aware reranking heuristics on existing multi39 top50 lists."""
import json, pathlib, sqlite3, collections, math, random
import jieba
OUT=pathlib.Path(__file__).resolve().parent
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
docs={cid-1:d for cid,d in con.execute('select id,doc_id from chunks')}
texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}
emb={cid-1:__import__('numpy').frombuffer(b,dtype='float32').copy() for cid,b in con.execute('select id,embedding from chunks')}
con.close()
import numpy as np
for cid in list(emb): emb[cid]=emb[cid]/max(np.linalg.norm(emb[cid]),1e-9)
STOP=set('的 了 和 是 在 与 及 对 为 把 被 由 从 到 中 上 下 个 面 条 行 有 无 不 将 用 以 其 这 那 一个 这个 我们 你 他 它'.split())
def toks(s): return {t for t in jieba.lcut((s or '').lower()) if t.strip() and t not in STOP and (len(t)>=2 or t.isalnum())}
def select_baseline(ids): return ids[:5]
def select_diverse2(ids):
    if not ids: return []
    sel=[ids[0]]; first_doc=docs.get(ids[0])
    for x in ids[1:]:
        if docs.get(x)!=first_doc:
            sel.append(x); break
    for x in ids:
        if len(sel)>=5: break
        if x not in sel: sel.append(x)
    return sel[:5]
def select_doc_diverse5(ids):
    sel=[]; seen=set()
    for x in ids:
        d=docs.get(x)
        if d not in seen:
            sel.append(x); seen.add(d)
            if len(sel)>=5: break
    for x in ids:
        if len(sel)>=5: break
        if x not in sel: sel.append(x)
    return sel[:5]
def select_mmr(ids, lam=0.7):
    if not ids: return []
    # relevance normalized from rank: (len-1-rank)/(len-1) + small
    n=len(ids); sel=[]
    while len(sel)<5 and len(sel)<len(ids):
        best=None; best_s=-1e9
        for rank,x in enumerate(ids):
            if x in sel: continue
            rel=(n-1-rank)/(n-1) if n>1 else 1.0
            if sel:
                sim=max(float(np.dot(emb[x],emb[y])) for y in sel)
            else: sim=0.0
            s=lam*rel-(1-lam)*sim
            if s>best_s: best_s=s; best=x
        sel.append(best)
    return sel
def select_qcover(ids, q, alpha=0.5):
    if not ids: return []
    qt=toks(q); n=len(ids); sel=[]; covered=set()
    while len(sel)<5 and len(sel)<len(ids):
        best=None; best_s=-1e9
        for rank,x in enumerate(ids):
            if x in sel: continue
            rel=(n-1-rank)/(n-1) if n>1 else 1.0
            ct=toks(texts[x]); new=len((ct&qt)-covered)/max(len(qt),1)
            s=alpha*rel+(1-alpha)*new
            if s>best_s: best_s=s; best=x
        sel.append(best); covered |= (toks(texts[best])&qt)
    return sel
def metrics(qid, sel):
    a=ann[qid]; t=set(sel)
    cov=[bool(t&set(u['acceptable_chunks'])) for u in a['required_quotes']]
    return {'all':int(all(cov)),'any':int(any(cov)),'rec':sum(cov)/len(cov),'uniq_docs':len(set(docs.get(x) for x in sel))}
def eval_file(rf):
    d=json.loads((OUT/rf).read_text(encoding='utf-8'))['hybrid_rerank']['details']
    by={x['id']:x for x in d}; rows=[]; methods=['baseline_top5','diverse2','doc_diverse5','mmr_lam0.7','qcover_0.5']
    for qid,m in ann.items():
        if qid not in by: continue
        ids=by[qid].get('top50_ids',by[qid]['top5_ids'])
        sels={'baseline_top5':select_baseline(ids),'diverse2':select_diverse2(ids),'doc_diverse5':select_doc_diverse5(ids),'mmr_lam0.7':select_mmr(ids,0.7),'qcover_0.5':select_qcover(ids,a_q:=ann[qid]['query'],0.5)}
        for k,sel in sels.items():
            mm=metrics(qid,sel); rows.append({'qid':qid,'method':k,**mm})
    return rows
def paired_bin(a,b,B=5000,seed=1):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]; rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
    n1=ao+bo; p=1.0 if n1==0 else min(1.0,2*sum(math.comb(n1,i) for i in range(min(ao,bo)+1))/(2**n1))
    return {'a':round(sum(a)/n*100,2),'b':round(sum(b)/n*100,2),'diff':round((sum(a)-sum(b))/n*100,2),'ci':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],'ao':ao,'bo':bo,'p':round(p,4)}
out={}
for rf in ['results_multi39_bgererank.json','results_multi39_mmarco.json','results_multi21_bgererank.json']:
    if not (OUT/rf).exists(): continue
    rows=eval_file(rf)
    if not rows: continue
    methods=sorted(set(r['method'] for r in rows))
    tab={}
    for m in methods:
        rs=[r for r in rows if r['method']==m]
        tab[m]={'n':len(rs),'all@5':round(sum(r['all'] for r in rs)/len(rs)*100,2),'any@5':round(sum(r['any'] for r in rs)/len(rs)*100,2),'unit_recall@5':round(sum(r['rec'] for r in rs)/len(rs)*100,2),'uniq_docs':round(sum(r['uniq_docs'] for r in rs)/len(rs),2)}
    base={r['qid']:r for r in rows if r['method']=='baseline_top5'}
    comp={}
    for m in methods:
        if m=='baseline_top5': continue
        rs={r['qid']:r for r in rows if r['method']==m}
        keys=sorted(rs)
        comp[m]={'all':paired_bin([rs[k]['all'] for k in keys],[base[k]['all'] for k in keys]),'unit_recall':paired_bin([rs[k]['rec'] for k in keys],[base[k]['rec'] for k in keys])}
    out[rf]={'methods':tab,'vs_baseline':comp}
(OUT/'coverage_rerank_experiments.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Coverage-aware reranking heuristics（offline, top50 lists）','']
for rf,data in out.items():
    lines += [f'## {rf}','','| method | n | all@5 | any@5 | unit_recall@5 | uniq_docs |','|---|---:|---:|---:|---:|---:|']
    for m,v in data['methods'].items(): lines.append(f"| {m} | {v['n']} | {v['all@5']}% | {v['any@5']}% | {v['unit_recall@5']}% | {v['uniq_docs']} |")
    for m,v in data['vs_baseline'].items():
        a=v['all']; lines.append(f"- {m} vs baseline all@5: diff {a['diff']:+}pp CI {a['ci']} ao/bo {a['ao']}/{a['bo']} p={a['p']}")
    lines.append('')
(OUT/'coverage_rerank_experiments.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
