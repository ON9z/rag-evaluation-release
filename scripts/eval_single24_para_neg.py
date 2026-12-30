# -*- coding: utf-8 -*-
import json, pathlib, sqlite3, random, math
OUT=pathlib.Path(__file__).resolve().parent
def load(p): return [json.loads(l) for l in (OUT/p).read_text(encoding='utf-8').splitlines() if l.strip()]
ann_s={r['id']:set(r['acceptable_chunks']) for r in load('queries_single24_annotated.jsonl')}
ann_p={r['id']:set(r['acceptable_chunks']) for r in load('queries_para24_annotated.jsonl')}
para2orig={r['id']:r['original_id'] for r in load('queries_para24.jsonl')}
orig2para={v:k for k,v in para2orig.items()}
neg={r['id']:r for r in load('queries_neg19.jsonl')}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); dm={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}; dt={cid-1:text for cid,text in con.execute('select id,text from chunks')}; con.close()
strip=lambda s: re.sub(r'\s+','',s)
import re
def mcnemar(a,b):
 n=a+b
 if n==0:return 1.0
 k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired(a,b,B=5000,seed=1):
 n=len(a); diffs=[x-y for x,y in zip(a,b)]
 rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
 ao=sum(x==1 and y==0 for x,y in zip(a,b)); bo=sum(x==0 and y==1 for x,y in zip(a,b))
 return {'n':n,'a':round(sum(a)/n*100,2),'b':round(sum(b)/n*100,2),'diff':round((sum(a)-sum(b))/n*100,2),
         'ci':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],'ao':ao,'bo':bo,'p':round(mcnemar(ao,bo),4)}
res={}
if (OUT/'results_single24_mmarco.json').exists():
 d=json.loads((OUT/'results_single24_mmarco.json').read_text(encoding='utf-8')); tab={}
 for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
  if m not in d: continue
  h5=[]; h50=[]; uniq=[]; slots=[]
  for x in d[m]['details']:
   acc=ann_s[x['id']]; t5=list(x.get('top5_ids',[])); t50=set(x.get('top50_ids',t5))
   h5.append(int(bool(set(t5)&acc))); h50.append(int(bool(t50&acc)))
   docs=[dm.get(i) for i in t5 if dm.get(i)]; uniq.append(len(set(docs))); slots.append(sum(1 for i in t5 if i in acc))
  n=len(h5); tab[m]={'n':n,'hit@5':round(sum(h5)/n*100,2),'hit@50':round(sum(h50)/n*100,2),'unique_docs':round(sum(uniq)/n,2),'gold_slots':round(sum(slots)/n,2)}
 res['single24']=tab
if (OUT/'results_para24_mmarco.json').exists():
 d=json.loads((OUT/'results_para24_mmarco.json').read_text(encoding='utf-8'))
 ds=json.loads((OUT/'results_single24_mmarco.json').read_text(encoding='utf-8'))
 tab={}; pairs=[]
 for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
  if m not in d: continue
  h5=[]; h50=[]; uniq=[]; slots=[]; vec={}
  for x in d[m]['details']:
   acc=ann_p[x['id']]; t5=list(x.get('top5_ids',[])); t50=set(x.get('top50_ids',t5))
   h5.append(int(bool(set(t5)&acc))); h50.append(int(bool(t50&acc))); vec[x['id']]=h5[-1]
   docs=[dm.get(i) for i in t5 if dm.get(i)]; uniq.append(len(set(docs))); slots.append(sum(1 for i in t5 if i in acc))
  n=len(h5); tab[m]={'n':n,'hit@5':round(sum(h5)/n*100,2),'hit@50':round(sum(h50)/n*100,2),'unique_docs':round(sum(uniq)/n,2),'gold_slots':round(sum(slots)/n,2)}
  # paired para vs single by original_id
  smap={x['id']:x for x in ds[m]['details']}
  sv=[]; pv=[]
  for oid in sorted(ann_s):
   if oid not in smap: continue
   pid=orig2para.get(oid)
   if pid is None or pid not in vec: continue
   acc=ann_s[oid]; sv.append(int(bool(set(smap[oid]['top5_ids'])&acc))); pv.append(vec[pid])
  pairs.append({'method':m,**paired(pv,sv)})
 res['para24']={'metrics':tab,'para_minus_single':pairs}
if (OUT/'results_neg19_mmarco.json').exists():
 d=json.loads((OUT/'results_neg19_mmarco.json').read_text(encoding='utf-8')); tab={}
 for m in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
  if m not in d: continue
  orig_hit=[]; alt=[]; uniq=[]
  for x in d[m]['details']:
   r=neg[x['id']]; t5=list(x.get('top5_ids',[])); docs=[dm.get(i) for i in t5 if dm.get(i)]
   orig_hit.append(int(r['gold_doc'] in docs))
   alt.append(int(any(strip(r['altered_detail']) in strip(dt.get(i,'')) for i in t5)))
   uniq.append(len(set(docs)))
  n=len(orig_hit); tab[m]={'n':n,'orig_doc_in_top5':round(sum(orig_hit)/n*100,2),'altered_in_top5':round(sum(alt)/n*100,2),'unique_docs':round(sum(uniq)/n,2)}
 res['neg19']=tab
(OUT/'single24_para24_neg19_results.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Expanded single24 / paraphrase24 / designed-negative19 (synthetic LLM, human_certified=false)','']
if 'single24' in res:
 lines+=['## Single24 (v2_77, mmarco)','', '| method | n | hit@5 | hit@50 | unique_docs | gold_slots |','|---|---:|---:|---:|---:|---:|']
 for m,v in res['single24'].items(): lines.append(f"| {m} | {v['n']} | {v['hit@5']}% | {v['hit@50']}% | {v['unique_docs']} | {v['gold_slots']} |")
if 'para24' in res:
 lines+=['','## Paraphrase24 vs Single24（paired，hit@5）','', '| method | para% | single% | diff pp | 95% CI | para_only/single_only | McNemar p |','|---|---:|---:|---:|---|---|---:|']
 for r in res['para24']['para_minus_single']:
  lines.append(f"| {r['method']} | {r['a']}% | {r['b']}% | {r['diff']:+} | [{r['ci'][0]:+},{r['ci'][1]:+}] | {r['ao']}/{r['bo']} | {r['p']} |")
 lines+=['','| method | n | para hit@5 | para hit@50 | unique_docs | gold_slots |','|---|---:|---:|---:|---:|---:|']
 for m,v in res['para24']['metrics'].items(): lines.append(f"| {m} | {v['n']} | {v['hit@5']}% | {v['hit@50']}% | {v['unique_docs']} | {v['gold_slots']} |")
if 'neg19' in res:
 lines+=['','## Designed negatives19（9 old +10 new valid；altered_detail corpus-absent）','', '| method | n | orig_doc_in_top5 | altered_detail_in_top5 | unique_docs |','|---|---:|---:|---:|---:|']
 for m,v in res['neg19'].items(): lines.append(f"| {m} | {v['n']} | {v['orig_doc_in_top5']}% | {v['altered_in_top5']}% | {v['unique_docs']} |")
(OUT/'single24_para24_neg19_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
