# -*- coding: utf-8 -*-
import json, pathlib, random, math
OUT=pathlib.Path(__file__).resolve().parent
def load_jsonl(p): return [json.loads(l) for l in (OUT/p).read_text(encoding='utf-8').splitlines() if l.strip()]
ann_orig={r['id']:set(r['acceptable_chunks']) for r in load_jsonl('queries_annotated.jsonl') if r['corpus']=='v2_77' and r['set']=='orig28'}
ann_one={r['id']:set(r['acceptable_chunks']) for r in load_jsonl('queries_advisor_synth_annotated.jsonl')}
para_map={r['id']:r['original_id'] for r in load_jsonl('queries_paraphrase12.jsonl')}
ann_multi={r['id']:r for r in load_jsonl('queries_multi21_annotated.jsonl')}
SETS=[
 ('orig28','results_v2_77_orig28_mmarco.json','results_cm_orig28_mmarco.json',ann_orig,'single'),
 ('advisor12','results_advisor12_mmarco.json','results_cm_advisor12_mmarco.json',ann_one,'single'),
 ('paraphrase12','results_para12_mmarco.json','results_cm_paraphrase12_mmarco.json',ann_one,'para'),
 ('multi21','results_multi21_mmarco.json','results_cm_multi21_mmarco.json',ann_multi,'multi'),
]
def mcnemar(a,b):
    n=a+b
    if n==0:return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired_bin(a,b,seed=20261223,B=5000):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
    lo,hi=bs[int(.025*(B-1))]*100,bs[int(.975*(B-1))]*100
    disc=ao+bo
    zero_bound=None
    if disc==0:
        # conservative exact 95% upper bound for zero observed discordant/relevant events: 1 - 0.05^(1/n)
        zero_bound=round((1-0.05**(1/n))*100,2)
    # equivalence requires non-degenerate CI and, if no discordant pairs, exact bound within 10pp
    equiv=bool(lo>-10 and hi<10 and (disc>0 or (zero_bound is not None and zero_bound<=10)))
    return {'n':n,'a_rate':round(sum(a)/n*100,2),'b_rate':round(sum(b)/n*100,2),'diff_pp':round((sum(a)-sum(b))/n*100,2),
            'ci95':[round(lo,2),round(hi,2)],'a_only':ao,'b_only':bo,'p':round(mcnemar(ao,bo),4),
            'zero_discordant_95_upper_bound_pp':zero_bound,'equiv_pm10pp':equiv}
def paired_cont(a,b,seed=20261223,B=5000):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    lo,hi=bs[int(.025*(B-1))]*100,bs[int(.975*(B-1))]*100
    all_zero=all(d==0 for d in diffs)
    return {'n':n,'a_mean':round(sum(a)/n*100,2),'b_mean':round(sum(b)/n*100,2),'diff_pp':round((sum(a)-sum(b))/n*100,2),
            'ci95':[round(lo,2),round(hi,2)],'degenerate_all_zero_diff':all_zero,
            'equiv_pm10pp': bool(lo>-10 and hi<10 and not all_zero)}
def jacc(a,b):
    a=set(a); b=set(b); return len(a&b)/max(len(a|b),1)
out={'sets':{}}
for name,rf77,rfcm,ann,mode in SETS:
    p77=OUT/rf77; pcm=OUT/rfcm
    if not (p77.exists() and pcm.exists()):
        out['sets'][name]={'status':'missing','77':p77.exists(),'cm':pcm.exists()}; continue
    d77=json.loads(p77.read_text(encoding='utf-8')); dcm=json.loads(pcm.read_text(encoding='utf-8'))
    sres={}
    for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if m not in d77 or m not in dcm: continue
        x77={x['id']:x for x in d77[m]['details']}; xcm={x['id']:x for x in dcm[m]['details']}
        ids=sorted(set(x77)&set(xcm))
        bin77=[]; bincm=[]; top50_77=[]; top50_cm=[]; rec77=[]; rec_cm=[]; all50_77=[]; all50_cm=[]; j5=[]; j50=[]; newslots=[]; newdocslots=[]
        for qid in ids:
            a=x77[qid]; b=xcm[qid]
            def single_cov(x,key):
                oid=para_map.get(qid,qid); acc=ann[oid]; return int(bool(set(x.get(key,x.get('top5_ids',[])))&acc))
            if mode in ('single','para'):
                oid=para_map.get(qid,qid); acc=ann[oid]
                bin77.append(int(bool(set(a.get('top5_ids',[]))&acc))); bincm.append(int(bool(set(b.get('top5_ids',[]))&acc)))
                top50_77.append(int(bool(set(a.get('top50_ids',[]))&acc)) if 'top50_ids' in a else None)
                top50_cm.append(int(bool(set(b.get('top50_ids',[]))&acc)))
            else:
                q=ann[qid]; req=q['required_quotes']
                def cov(x,key):
                    t=set(x.get(key,x.get('top5_ids',[]))); return [1 if t&set(u['acceptable_chunks']) else 0 for u in req]
                u5a=cov(a,'top5_ids'); u5b=cov(b,'top5_ids'); u50a=cov(a,'top50_ids'); u50b=cov(b,'top50_ids')
                rec77.append(sum(u5a)/len(u5a)); rec_cm.append(sum(u5b)/len(u5b))
                bin77.append(int(all(u5a))); bincm.append(int(all(u5b)))
                all50_77.append(int(all(u50a))); all50_cm.append(int(all(u50b)))
            t5=[i for i in b.get('top5_ids',[]) if i>=7317]
            newslots.append(len(t5));
            j5.append(jacc(a.get('top5_ids',[]),b.get('top5_ids',[])))
            if 'top50_ids' in a and 'top50_ids' in b: j50.append(jacc(a['top50_ids'],b['top50_ids']))
        res={'n':len(ids),'binary_cm_minus_77':paired_bin(bincm,bin77),
             'top5_overlap':round(sum(j5)/len(j5),3),
             'top50_overlap':round(sum(j50)/len(j50),3) if j50 else None,
             'new_distractor_chunk_slots_top5_mean':round(sum(newslots)/len(ids),2)}
        if mode in ('single','para'):
            res['gold_in_top50@50_77']=round(sum(x for x in top50_77 if x is not None)/sum(1 for x in top50_77 if x is not None)*100,2) if any(x is not None for x in top50_77) else None
            res['gold_in_top50@50_cm']=round(sum(top50_cm)/len(top50_cm)*100,2)
        else:
            res['required_unit_recall@5_cm_minus_77']=paired_cont(rec_cm,rec77)
            res['all_required_units@50_77']=round(sum(all50_77)/len(ids)*100,2); res['all_required_units@50_cm']=round(sum(all50_cm)/len(ids)*100,2)
        sres[m]=res
    out['sets'][name]=sres
# BH across all binary comparisons
pairs=[]
for name,tab in out['sets'].items():
    if 'status' in tab: continue
    for m,v in tab.items(): pairs.append((name,m,v['binary_cm_minus_77']))
ps=[x[2]['p'] for x in pairs]; n=len(ps); order=sorted(range(n),key=lambda i:ps[i]); prev=1.0; qs=[1.0]*n
for j in range(n-1,-1,-1):
    i=order[j]; prev=min(prev, ps[i]*n/(j+1)); qs[i]=round(prev,4)
for (name,m,v),q in zip(pairs,qs): v['bh_q']=q
(OUT/'distractor_chunkmatched_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Chunk-matched distractor arm (77 vs ~14669 chunks; paired; synthetic/non-blind queries)','', '| set | method | n | 77% | CM% | diff pp | 95% CI | CM_only/77_only | McNemar p | BH q | equiv ±10pp | top5 overlap | top50 overlap | new slots@5 |','|---|---|---:|---:|---:|---|---|---|---:|---:|---|---:|---:|---:|']
for name,tab in out['sets'].items():
    if 'status' in tab: continue
    for m,v in tab.items():
        b=v['binary_cm_minus_77']
        lines.append(f"| {name} | {m} | {b['n']} | {b['b_rate']} | {b['a_rate']} | {b['diff_pp']:+} | [{b['ci95'][0]:+},{b['ci95'][1]:+}] | {b['a_only']}/{b['b_only']} | {b['p']} | {b['bh_q']} | {b['equiv_pm10pp']} | {v['top5_overlap']} | {v['top50_overlap'] if v['top50_overlap'] is not None else 'n/a'} | {v['new_distractor_chunk_slots_top5_mean']} |")
    if 'required_unit_recall@5_cm_minus_77' in tab.get('hybrid_rerank',{}):
        r=tab['hybrid_rerank']['required_unit_recall@5_cm_minus_77']
        lines.append(f"\n- {name} hybrid_rerank required_unit_recall@5: 77={r['b_mean']}% CM={r['a_mean']}% diff={r['diff_pp']:+}pp CI {r['ci95']} equiv={r['equiv_pm10pp']}; all_units@50 77={tab['hybrid_rerank']['all_required_units@50_77']}% CM={tab['hybrid_rerank']['all_required_units@50_cm']}%\n")
(OUT/'distractor_chunkmatched_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
