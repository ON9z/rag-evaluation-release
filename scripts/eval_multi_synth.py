# -*- coding: utf-8 -*-
import json, pathlib, sqlite3, random, math, os
OUT=pathlib.Path(__file__).resolve().parent
ann={}
for l in (OUT/os.environ.get('RAG_MULTI_ANN','queries_multi_synth_annotated.jsonl')).read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); ann[r['id']]=r
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
dm={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}
con.close()
RF=OUT/os.environ.get('RAG_MULTI_RES','results_multi8_mmarco.json')
OUTPREFIX=os.environ.get('RAG_MULTI_OUT','multi_synth_results')
if not RF.exists():
    print('missing',RF); raise SystemExit(0)
data=json.loads(RF.read_text(encoding='utf-8'))
def mcnemar(a,b):
    n=a+b
    if n==0: return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired_bin(a,b,seed=20261223,B=5000):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
    return {'n':n,'a_rate':round(sum(a)/n*100,2),'b_rate':round(sum(b)/n*100,2),
            'diff_pp':round((sum(a)-sum(b))/n*100,2),
            'ci95':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],
            'a_only':ao,'b_only':bo,'p':round(mcnemar(ao,bo),4)}
def paired_cont(a,b,seed=20261223,B=5000):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    return {'n':n,'a_rate':round(sum(a)/n*100,2),'b_rate':round(sum(b)/n*100,2),
            'diff_pp':round((sum(a)-sum(b))/n*100,2),
            'ci95':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)]}
out={}; vecs={}
for method in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
    if method not in data: continue
    all_cov=[]; rec=[]; any_hit=[]; both_docs=[]; uniq=[]; slots=[]; all50=[]; rec50=[]
    for d in data[method]['details']:
        a=ann[d['id']]; top5=list(d.get('top5_ids',[])); tset=set(top5)
        covs=[1 if tset & set(rq['acceptable_chunks']) else 0 for rq in a['required_quotes']]
        all_cov.append(1 if all(covs) else 0)
        any_hit.append(1 if any(covs) else 0)
        rec.append(sum(covs)/len(covs))
        docs=[dm.get(i) for i in top5 if dm.get(i)]
        both_docs.append(1 if set(a['gold_docs']) <= set(docs) else 0)
        uniq.append(len(set(docs)))
        union={i for rq in a['required_quotes'] for i in rq['acceptable_chunks']}
        slots.append(sum(1 for i in top5 if i in union))
        top50=set(d.get('top50_ids', top5))
        cov50=[1 if top50 & set(rq['acceptable_chunks']) else 0 for rq in a['required_quotes']]
        all50.append(1 if all(cov50) else 0); rec50.append(sum(cov50)/len(cov50))
    n=len(all_cov)
    out[method]={'n':n,
        'evidence_recall@5':round(sum(rec)/n*100,2),
        'all_evidence_completeness@5':round(sum(all_cov)/n*100,2),
        'any_evidence_hit@5':round(sum(any_hit)/n*100,2),
        'evidence_recall@50_top50_chunks':round(sum(rec50)/n*100,2),
        'all_evidence_completeness@50_top50_chunks':round(sum(all50)/n*100,2),
        'both_gold_docs_in_top5':round(sum(both_docs)/n*100,2),
        'top5_unique_docs_mean':round(sum(uniq)/n,2),
        'top5_gold_quote_slots_mean':round(sum(slots)/n,2)}
    vecs[method]={'rec':rec,'all':all_cov,'any':any_hit}
pairs=[]
for a,b in [('hybrid_rerank','hybrid_rrf'),('hybrid_rerank','bm25'),('bm25','dense'),('hybrid_rrf','dense')]:
    if a in vecs and b in vecs:
        pairs.append({'comparison':f'{a} vs {b}','all_completeness':paired_bin(vecs[a]['all'],vecs[b]['all']),
                      'evidence_recall':paired_cont(vecs[a]['rec'],vecs[b]['rec'])})
# BH across all-completeness p values
ps=[r['all_completeness']['p'] for r in pairs]; n=len(ps); order=sorted(range(n),key=lambda i:ps[i]); prev=1.0
for j in range(n-1,-1,-1):
    i=order[j]; prev=min(prev,ps[i]*n/(j+1)); pairs[i]['all_completeness']['bh_q']=round(prev,4)
(OUT/f'{OUTPREFIX}.json').write_text(json.dumps({'metrics':out,'pairs':pairs},ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Multi-evidence synthetic set (advisor-authored, synthetic, NOT human-blind)','',
       '| method | n | evidence_recall@5 | all_completeness@5 | any_hit@5 | evidence_recall@50 | all_completeness@50 | both_gold_docs@5 | top5_unique_docs | gold_quote_slots@5 |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for m,v in out.items():
    lines.append(f"| {m} | {v['n']} | {v['evidence_recall@5']}% | {v['all_evidence_completeness@5']}% | {v['any_evidence_hit@5']}% | {v['evidence_recall@50_top50_chunks']}% | {v['all_evidence_completeness@50_top50_chunks']}% | {v['both_gold_docs_in_top5']}% | {v['top5_unique_docs_mean']} | {v['top5_gold_quote_slots_mean']} |")
lines+=['','| comparison | n | all-comp A/B | diff pp (95% CI) | McNemar p | BH q | recall A/B | recall diff pp (95% CI) |','|---|---:|---|---|---:|---:|---|---|']
for r in pairs:
    ac=r['all_completeness']; er=r['evidence_recall']
    lines.append(f"| {r['comparison']} | {ac['n']} | {ac['a_rate']}%/{ac['b_rate']}% | {ac['diff_pp']:+} [{ac['ci95'][0]:+},{ac['ci95'][1]:+}] | {ac['p']} | {ac['bh_q']} | {er['a_rate']}%/{er['b_rate']}% | {er['diff_pp']:+} [{er['ci95'][0]:+},{er['ci95'][1]:+}] |")
(OUT/f'{OUTPREFIX}.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
