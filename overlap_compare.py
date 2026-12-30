# -*- coding: utf-8 -*-
"""Overlap ablation (500 chars, ov=0 vs ov=100), orig28/para28, mmarco pipeline."""
import json, sqlite3, pathlib, random, math, collections
OUT=pathlib.Path(__file__).resolve().parent

PAIRS=[
 ('orig28','v2_55','results_v2_55_orig28_mmarco.json','ov0_55','results_ov0_orig28_mmarco.json','rag_500_bge_v2.db','rag_500_ov0_bge_v2.db'),
 ('paraphrase28','v2_55','results_v2_55_para28_mmarco.json','ov0_55','results_ov0_para28_mmarco.json','rag_500_bge_v2.db','rag_500_ov0_bge_v2.db'),
]
ann=collections.defaultdict(dict)
for l in (OUT/'queries_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); ann[(r['corpus'],r['set'])][r['id']]=r

def dbstats(db):
    con=sqlite3.connect(OUT/db)
    lens=[len(t) for t, in con.execute('select text from chunks')]
    con.close()
    return {'n_chunks':len(lens),'total_chars':sum(lens),'mean_chars':round(sum(lens)/len(lens),1),'max_chars':max(lens)}

def mcnemar(a,b):
    n=a+b
    if n==0: return 1.0
    k=min(a,b)
    return min(1.0, 2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired(a,b,seed=20261223,B=5000):
    n=len(a); assert len(b)==n
    diffs=[x-y for x,y in zip(a,b)]
    rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
    return {'n':n,'a_rate':round(sum(a)/n*100,2),'b_rate':round(sum(b)/n*100,2),
            'diff_pp':round((sum(a)-sum(b))/n*100,2),
            'ci95':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],
            'a_only':ao,'b_only':bo,'p':round(mcnemar(ao,bo),4)}

out={'structural':{}}
for tag,c,rf,_,_,db,db0 in PAIRS:
    out['structural'][tag]={'ov100':dbstats(db),'ov0':dbstats(db0)}

rows=[]; detail_out={}
for tag,c,rf_ov100,c0,rf_ov0,db,db0 in PAIRS:
    if not (OUT/rf_ov0).exists():
        continue
    d100=json.loads((OUT/rf_ov100).read_text(encoding='utf-8'))
    d0=json.loads((OUT/rf_ov0).read_text(encoding='utf-8'))
    def docs_map(dbp):
        con=sqlite3.connect(OUT/dbp); m={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}; con.close(); return m
    dm={ 'ov100':docs_map(db), 'ov0':docs_map(db0) }
    for method in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        vv={}
        for label,data,corpus,which in [('ov100',d100,c,'ov100'),('ov0',d0,c0,'ov0')]:
            hits=[]; k1=[]; uniq=[]; rep=[]; gs=[]; kw=[]
            for x in data[method]['details']:
                a=ann[(corpus,tag)][x['id']]; acc=set(a['acceptable_chunks']); t5=list(x.get('top5_ids',[]))
                hits.append(int(bool(t5 and set(t5)&acc)))
                k1.append(int(bool(t5) and t5[0] in acc))
                docs=[dm[which].get(i) for i in t5 if dm[which].get(i)]
                uniq.append(len(set(docs))); rep.append((len(docs)-len(set(docs)))/len(docs) if docs else 0)
                gs.append(sum(1 for i in t5 if i in acc))
                kw.append(int(bool(x.get('keyword_in_top5', x.get('evidence_hit@5')))))
            vv[label]={'hit':hits,'k1':k1,'uniq':uniq,'rep':rep,'gs':gs,'kw':kw}
        pr=paired(vv['ov0']['hit'],vv['ov100']['hit'])
        row={'set':tag,'method':method,'ov100_hit':pr['b_rate'],'ov0_hit':pr['a_rate'],
             'ov0_minus_ov100_pp':pr['diff_pp'],'ci95':pr['ci95'],'a_only_ov0':pr['a_only'],
             'b_only_ov100':pr['b_only'],'mcnemar_p':pr['p'],
             'ov100_unique_docs':round(sum(vv['ov100']['uniq'])/len(vv['ov100']['uniq']),2),
             'ov0_unique_docs':round(sum(vv['ov0']['uniq'])/len(vv['ov0']['uniq']),2),
             'ov100_repeat_slot_pct':round(sum(vv['ov100']['rep'])/len(vv['ov100']['rep'])*100,2),
             'ov0_repeat_slot_pct':round(sum(vv['ov0']['rep'])/len(vv['ov0']['rep'])*100,2),
             'ov100_gold_slots':round(sum(vv['ov100']['gs'])/len(vv['ov100']['gs']),2),
             'ov0_gold_slots':round(sum(vv['ov0']['gs'])/len(vv['ov0']['gs']),2)}
        rows.append(row)
out['rows']=rows
(OUT/'overlap_ablation.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Overlap ablation (500 chars, MIN_CHARS=10, skip heading-only; mmarco pipeline)','',
       '固定：同 55 篇、同 query set、同 chunk 最大字符 500、同 BGE-small/BM25/RRF/mmarco；仅 overlap 0 vs 100（chunk 数/候选池随之为结构差异，不是严格单变量）。','',
       '## 语料结构','',
       '| set | variant | chunks | total chars | mean chars | max chars |','|---|---|---:|---:|---:|---:|']
for tag,st in out['structural'].items():
    for var in ['ov100','ov0']:
        s=st[var]; lines.append(f"| {tag} | {var} | {s['n_chunks']} | {s['total_chars']} | {s['mean_chars']} | {s['max_chars']} |")
lines += ['', '## Retrieval (gold_doc_keyword_chunk_hit@5)','',
          '| set | method | ov100% | ov0% | ov0-ov100 pp | 95% CI | ov0_only/ov100_only | McNemar p | unique_docs 100/0 | repeat_slot% 100/0 | gold_slots 100/0 |',
          '|---|---|---:|---:|---|---|---|---:|---|---|---|']
for r in rows:
    lines.append(f"| {r['set']} | {r['method']} | {r['ov100_hit']}% | {r['ov0_hit']}% | {r['ov0_minus_ov100_pp']:+} | [{r['ci95'][0]:+}, {r['ci95'][1]:+}] | {r['a_only_ov0']}/{r['b_only_ov100']} | {r['mcnemar_p']} | {r['ov100_unique_docs']}/{r['ov0_unique_docs']} | {r['ov100_repeat_slot_pct']}/{r['ov0_repeat_slot_pct']} | {r['ov100_gold_slots']}/{r['ov0_gold_slots']} |")
(OUT/'overlap_ablation.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
