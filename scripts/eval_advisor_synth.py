# -*- coding: utf-8 -*-
import json, pathlib, sqlite3, random, math
OUT=pathlib.Path(__file__).resolve().parent
ann={}
for l in (OUT/'queries_advisor_synth_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); ann[r['id']]=set(r['acceptable_chunks'])
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
dm={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}
con.close()
RF=OUT/'results_advisor12_mmarco.json'
if not RF.exists():
    print('missing',RF); raise SystemExit(0)
data=json.loads(RF.read_text(encoding='utf-8'))
def mcnemar(a,b):
    n=a+b
    if n==0: return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired(a,b,seed=20261223,B=5000):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
    return {'n':n,'a_rate':round(sum(a)/n*100,2),'b_rate':round(sum(b)/n*100,2),
            'diff_pp':round((sum(a)-sum(b))/n*100,2),
            'ci95':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],
            'a_only':ao,'b_only':bo,'p':round(mcnemar(ao,bo),4)}
out={}; vecs={}; rows=[]
ids_order=sorted(data['dense']['details'], key=lambda x:x['id'])
for method in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
    if method not in data: continue
    details=data[method]['details']
    vals=[]; d5=[]; kw=[]; uniq=[]; gs=[]
    for d in details:
        acc=ann.get(d['id'],set()); top5=list(d.get('top5_ids',[]))
        vals.append(int(bool(set(top5)&acc)))
        rank=d.get('first_gold_rank',d.get('doc_first_occ_rank',0))
        d5.append(int(bool(rank) and rank<=5))
        kw.append(int(bool(d.get('keyword_in_top5',d.get('evidence_hit@5')))))
        docs=[dm.get(i) for i in top5 if dm.get(i)]
        uniq.append(len(set(docs))); gs.append(sum(1 for i in top5 if i in acc))
    n=len(vals)
    out[method]={'n':n,'gold_doc_quote_chunk_hit@5':round(sum(vals)/n*100,2),
                 'doc_first_occ_hit@5':round(sum(d5)/n*100,2),
                 'keyword_in_top5':round(sum(kw)/n*100,2),
                 'top5_unique_docs_mean':round(sum(uniq)/n,2),
                 'top5_gold_acceptable_slots_mean':round(sum(gs)/n,2)}
    vecs[method]=vals
pairs=[]
for a,b in [('hybrid_rerank','hybrid_rrf'),('hybrid_rerank','bm25'),('bm25','dense'),('hybrid_rrf','dense')]:
    if a in vecs and b in vecs:
        pairs.append({'comparison':f'{a} vs {b}', **paired(vecs[a],vecs[b])})
# BH
ps=[r['p'] for r in pairs]; n=len(ps); order=sorted(range(n),key=lambda i:ps[i]); prev=1.0
for j in range(n-1,-1,-1):
    i=order[j]; prev=min(prev, ps[i]*n/(j+1)); pairs[i]['bh_q']=round(prev,4)
(OUT/'advisor_synth_results.json').write_text(json.dumps({'metrics':out,'pairs':pairs},ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Advisor-authored synthetic query set (12 items; synthetic, blind-to-retrieval, NOT human-blind)','',
       '| method | n | gold_doc_quote_chunk_hit@5 | doc_first_occ_hit@5 | keyword_in_top5 | top5_unique_docs | gold_slots@5 |','|---|---:|---:|---:|---:|---:|---:|']
for m,v in out.items():
    lines.append(f"| {m} | {v['n']} | {v['gold_doc_quote_chunk_hit@5']}% | {v['doc_first_occ_hit@5']}% | {v['keyword_in_top5']}% | {v['top5_unique_docs_mean']} | {v['top5_gold_acceptable_slots_mean']} |")
lines+=['','| comparison | n | A% | B% | diff pp | 95% CI | a_only/b_only | McNemar p | BH q |','|---|---:|---:|---:|---:|---|---|---:|---:|']
for r in pairs:
    lines.append(f"| {r['comparison']} | {r['n']} | {r['a_rate']}% | {r['b_rate']}% | {r['diff_pp']:+} | [{r['ci95'][0]:+},{r['ci95'][1]:+}] | {r['a_only']}/{r['b_only']} | {r['p']} | {r['bh_q']} |")
(OUT/'advisor_synth_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
