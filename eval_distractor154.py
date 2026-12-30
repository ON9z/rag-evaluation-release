# -*- coding: utf-8 -*-
import json, pathlib, random, math
OUT=pathlib.Path(__file__).resolve().parent
V2=OUT/'rag_expanded_bge_v2.db'; V154=OUT/'rag_expanded154_bge_v2.db'
def load_jsonl(p):
    return [json.loads(l) for l in (OUT/p).read_text(encoding='utf-8').splitlines() if l.strip()]
# annotations
ann_orig={r['id']:set(r['acceptable_chunks']) for r in load_jsonl('queries_annotated.jsonl') if r['corpus']=='v2_77' and r['set']=='orig28'}
ann_one={r['id']:set(r['acceptable_chunks']) for r in load_jsonl('queries_advisor_synth_annotated.jsonl')}
para_map={r['id']:r['original_id'] for r in load_jsonl('queries_paraphrase12.jsonl')}
ann_multi={r['id']:r for r in load_jsonl('queries_multi21_annotated.jsonl')}
SETS=[
 ('orig28','results_v2_77_orig28_mmarco.json','results_154_orig28_mmarco.json',ann_orig,'single'),
 ('advisor12','results_advisor12_mmarco.json','results_154_advisor12_mmarco.json',ann_one,'single'),
 ('paraphrase12','results_para12_mmarco.json','results_154_paraphrase12_mmarco.json',ann_one,'para'),
 ('multi21','results_multi21_mmarco.json','results_154_multi21_mmarco.json',ann_multi,'multi'),
]
def mcnemar(a,b):
    n=a+b
    if n==0:return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired_bin(a,b,seed=20261223,B=5000):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
    return {'n':n,'a_rate':round(sum(a)/n*100,2),'b_rate':round(sum(b)/n*100,2),'diff_pp':round((sum(a)-sum(b))/n*100,2),
            'ci95':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],
            'a_only':ao,'b_only':bo,'p':round(mcnemar(ao,bo),4)}
def paired_cont(a,b,seed=20261223,B=5000):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    return {'n':n,'a_mean':round(sum(a)/n*100,2),'b_mean':round(sum(b)/n*100,2),'diff_pp':round((sum(a)-sum(b))/n*100,2),
            'ci95':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)]}
def jacc(a,b):
    a=set(a); b=set(b); return len(a&b)/max(len(a|b),1)
out={'sets':{}}
for name,rf77,rf154,ann,mode in SETS:
    p77=OUT/rf77; p154=OUT/rf154
    if not (p77.exists() and p154.exists()):
        out['sets'][name]={'status':'missing_result','77':str(p77.exists()),'154':str(p154.exists())}; continue
    d77=json.loads(p77.read_text(encoding='utf-8')); d154=json.loads(p154.read_text(encoding='utf-8'))
    sres={}
    for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if m not in d77 or m not in d154: continue
        x77={x['id']:x for x in d77[m]['details']}; x154={x['id']:x for x in d154[m]['details']}
        ids=sorted(set(x77)&set(x154))
        bin77=[]; bin154=[]; rec77=[]; rec154=[]; c77=[]; c154=[]; docs77=[]; docs154=[]; j50=[]; j5=[]
        for qid in ids:
            a=x77[qid]; b=x154[qid]
            if mode in ('single','para'):
                oid=para_map.get(qid,qid); acc=ann[oid]
                bin77.append(int(bool(set(a.get('top5_ids',[]))&acc))); bin154.append(int(bool(set(b.get('top5_ids',[]))&acc)))
                r77=a.get('first_gold_rank',a.get('doc_first_occ_rank',0)); r154=b.get('first_gold_rank',b.get('doc_first_occ_rank',0))
                docs77.append(int(bool(r77) and r77<=5)); docs154.append(int(bool(r154) and r154<=5))
            else:
                q=ann[qid]; req=q['required_quotes']
                def cov(x,key):
                    t=set(x.get(key, x.get('top5_ids',[])))
                    return [1 if t&set(u['acceptable_chunks']) else 0 for u in req]
                u5a=cov(a,'top5_ids'); u5b=cov(b,'top5_ids'); u50a=cov(a,'top50_ids'); u50b=cov(b,'top50_ids')
                rec77.append(sum(u5a)/len(u5a)); rec154.append(sum(u5b)/len(u5b))
                bin77.append(int(all(u5a))); bin154.append(int(all(u5b)))
                c77.append(int(all(u50a))); c154.append(int(all(u50b)))
                docs77.append(sum(u5a)/len(u5a)); docs154.append(sum(u5b)/len(u5b))
            if 'top50_ids' in a and 'top50_ids' in b:
                j50.append(jacc(a['top50_ids'],b['top50_ids']))
            j5.append(jacc(a.get('top5_ids',[]),b.get('top5_ids',[])))
        res={'n':len(ids),'binary_154_minus_77':paired_bin(bin154,bin77),
             'candidate_overlap_top50_mean':round(sum(j50)/len(j50),3) if j50 else None,'candidate_overlap_top5_mean':round(sum(j5)/len(j5),3),
             'doc_first_occ_hit@5_77':round(sum(docs77)/len(ids)*100,2),'doc_first_occ_hit@5_154':round(sum(docs154)/len(ids)*100,2)}
        if mode=='multi':
            res['required_unit_recall@5_154_minus_77']=paired_cont(rec154,rec77)
            res['all_required_units@50_77']=round(sum(c77)/len(ids)*100,2); res['all_required_units@50_154']=round(sum(c154)/len(ids)*100,2)
        sres[m]=res
    out['sets'][name]=sres
# BH per set/method? adjust p across all binary comparisons
pairs=[]
for name,tab in out['sets'].items():
    if not isinstance(tab,dict) or 'status' in tab: continue
    for m,v in tab.items():
        pairs.append((name,m,v['binary_154_minus_77']))
ps=[x[2]['p'] for x in pairs]; n=len(ps); order=sorted(range(n),key=lambda i:ps[i]); prev=1.0; qs=[1.0]*n
for j in range(n-1,-1,-1):
    i=order[j]; prev=min(prev, ps[i]*n/(j+1)); qs[i]=round(prev,4)
for (name,m,v),q in zip(pairs,qs): v['bh_q']=q
(OUT/'distractor154_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Distractor-154 paired results (77 vs 154 docs; same queries/qrels; synthetic/non-blind queries)','', '| set | method | n | metric77% | metric154% | diff pp | 95% CI | 154_only/77_only | McNemar p | BH q | top5 overlap | top50 overlap |','|---|---|---:|---:|---:|---|---|---|---:|---:|---:|---:|']
for name,tab in out['sets'].items():
    if 'status' in tab: continue
    for m,v in tab.items():
        b=v['binary_154_minus_77']
        lines.append(f"| {name} | {m} | {b['n']} | {b['b_rate']} | {b['a_rate']} | {b['diff_pp']:+} | [{b['ci95'][0]:+},{b['ci95'][1]:+}] | {b['a_only']}/{b['b_only']} | {b['p']} | {b['bh_q']} | {v['candidate_overlap_top5_mean']} | {v['candidate_overlap_top50_mean'] if v['candidate_overlap_top50_mean'] is not None else 'n/a'} |")
    if tab.get('hybrid_rerank') and 'required_unit_recall@5_154_minus_77' in tab['hybrid_rerank']:
        r=tab['hybrid_rerank']['required_unit_recall@5_154_minus_77']
        lines.append(f"\n- {name} hybrid_rerank required_unit_recall@5: 77={r['b_mean']}%, 154={r['a_mean']}%, diff={r['diff_pp']:+}pp CI {r['ci95']}; all_units@50 77={tab['hybrid_rerank']['all_required_units@50_77']}% 154={tab['hybrid_rerank']['all_required_units@50_154']}%\n")
(OUT/'distractor154_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
