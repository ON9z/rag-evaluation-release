# -*- coding: utf-8 -*-
import json, sqlite3, pathlib, random, math
OUT=pathlib.Path(__file__).resolve().parent
orig={}
for l in (OUT/'queries_advisor_synth_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); orig[r['id']]=r
paras={}
for l in (OUT/'queries_paraphrase12.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); paras[r['id']]=r
neg={}
for l in (OUT/'queries_negative12.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); neg[r['id']]=r
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
dm={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}
dt={cid-1:text for cid,text in con.execute('select id,text from chunks')}
con.close()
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
strip=lambda s: ''.join(s.split())
res={}
# paraphrases
if (OUT/'results_para12_mmarco.json').exists():
    data=json.loads((OUT/'results_para12_mmarco.json').read_text(encoding='utf-8'))
    pout={}; vecs={}
    for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if m not in data: continue
        h5=[]; h1=[]; d5=[]; uniq=[]; slots=[]; ids=[]
        for d in data[m]['details']:
            pr=paras[d['id']]; o=orig[pr['original_id']]; acc=set(o['acceptable_chunks'])
            t5=list(d.get('top5_ids',[])); tset=set(t5)
            h5.append(int(bool(tset&acc))); h1.append(int(bool(t5) and t5[0] in acc))
            ranks=d.get('doc_first_occ_rank',0); d5.append(int(bool(ranks) and ranks<=5))
            docs=[dm.get(i) for i in t5 if dm.get(i)]; uniq.append(len(set(docs)))
            slots.append(sum(1 for i in t5 if i in acc)); ids.append(d['id'])
        n=len(h5)
        pout[m]={'n':n,'gold_doc_quote_chunk_hit@1':round(sum(h1)/n*100,2),
                 'gold_doc_quote_chunk_hit@5':round(sum(h5)/n*100,2),
                 'doc_first_occ_hit@5':round(sum(d5)/n*100,2),
                 'top5_unique_docs_mean':round(sum(uniq)/n,2),
                 'top5_gold_acceptable_slots_mean':round(sum(slots)/n,2)}
        vecs[m]=(ids,h5)
    # compare paraphrase vs original single12 results
    odata=json.loads((OUT/'results_advisor12_mmarco.json').read_text(encoding='utf-8'))
    pairs=[]
    for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if m not in vecs or m not in odata: continue
        # map original result details by Axx id; paraphrase id PLxx -> Axx via original_id
        ovec={d['id']:int(bool(set(d.get('top5_ids',[]))&set(orig[d['id']]['acceptable_chunks']))) for d in odata[m]['details']}
        pvec={}
        for d in data[m]['details']:
            oid=paras[d['id']]['original_id']; pvec[oid]=int(bool(set(d.get('top5_ids',[]))&set(orig[oid]['acceptable_chunks'])))
        keys=sorted(ovec)
        pairs.append({'method':m, **paired([pvec[k] for k in keys],[ovec[k] for k in keys])})
    res['paraphrase12']={'metrics':pout,'paired_para_minus_orig':pairs}
# negatives
if (OUT/'results_neg9_mmarco.json').exists():
    data=json.loads((OUT/'results_neg9_mmarco.json').read_text(encoding='utf-8'))
    nout={}
    for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if m not in data: continue
        orig_doc_hit=[]; altered_hit=[]; top1_doc=[]; uniq=[]
        for d in data[m]['details']:
            r=neg[d['id']]; t5=list(d.get('top5_ids',[])); tdocs=[dm.get(i) for i in t5 if dm.get(i)]
            orig_doc_hit.append(int(r['gold_doc'] in tdocs))
            altered_hit.append(int(any(strip(r['altered_detail']) in strip(dt.get(i,'')) for i in t5)))
            uniq.append(len(set(tdocs)))
            top1_doc.append(1 if t5 and dm.get(t5[0])==r['gold_doc'] else 0)
        n=len(orig_doc_hit)
        nout[m]={'n':n,'negative_origin_doc_hit@5':round(sum(orig_doc_hit)/n*100,2),
                 'negative_origin_doc_top1':round(sum(top1_doc)/n*100,2),
                 'negative_altered_detail_in_top5':round(sum(altered_hit)/n*100,2),
                 'top5_unique_docs_mean':round(sum(uniq)/n,2)}
    res['negative9']={'metrics':nout}
(OUT/'paraphrase_negative_results.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Paraphrase12 / Designed-negative9 结果（synthetic LLM, human_certified=false）','']
if 'paraphrase12' in res:
    lines+=['## Paraphrase12（与原 single12 同 quote；77 篇 v2 mmarco）','', '| method | n | quote_chunk_hit@5 | doc_first_occ_hit@5 | unique_docs | gold_slots |','|---|---:|---:|---:|---:|---:|']
    for m,v in res['paraphrase12']['metrics'].items():
        lines.append(f"| {m} | {v['n']} | {v['gold_doc_quote_chunk_hit@5']}% | {v['doc_first_occ_hit@5']}% | {v['top5_unique_docs_mean']} | {v['top5_gold_acceptable_slots_mean']} |")
    lines+=['','### Para − Original（paired, quote_chunk_hit@5）','', '| method | para% | orig% | diff pp | 95% CI | para_only/orig_only | McNemar p |','|---|---:|---:|---:|---|---|---:|']
    for r in res['paraphrase12']['paired_para_minus_orig']:
        lines.append(f"| {r['method']} | {r['a_rate']}% | {r['b_rate']}% | {r['diff_pp']:+} | [{r['ci95'][0]:+},{r['ci95'][1]:+}] | {r['a_only']}/{r['b_only']} | {r['p']} |")
if 'negative9' in res:
    lines+=['','## Designed negatives（9 条有效；3 条因 altered_detail 在语料出现被剔除）','', '| method | n | orig_doc_in_top5 | orig_doc_top1 | altered_detail_in_top5 | unique_docs |','|---|---:|---:|---:|---:|---:|']
    for m,v in res['negative9']['metrics'].items():
        lines.append(f"| {m} | {v['n']} | {v['negative_origin_doc_hit@5']}% | {v['negative_origin_doc_top1']}% | {v['negative_altered_detail_in_top5']}% | {v['top5_unique_docs_mean']} |")
(OUT/'paraphrase_negative_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
