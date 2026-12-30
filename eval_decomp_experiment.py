# -*- coding: utf-8 -*-
import json, pathlib, sqlite3, math, random, collections
OUT=pathlib.Path(__file__).resolve().parent
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
decomp={r['id']:r for r in json.loads((OUT/'multi39_decomp_validation.json').read_text(encoding='utf-8'))['rows']}
base=json.loads((OUT/'results_multi39_bgererank.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']
base={x['id']:x for x in base}
sub=json.loads((OUT/'results_multi39_subq_bge.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']
sub={x['id']:x for x in sub}
matched=None
mp=OUT/'results_multi39_bge_top100.json'
if mp.exists():
    matched={x['id']:x for x in json.loads(mp.read_text(encoding='utf-8'))['hybrid_rerank']['details']}
import sqlite3
_conn=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
DOC={i-1:d for i,d in _conn.execute('select id,doc_id from chunks')}
_conn.close()
def distinct_source(qid,sel):
    a=ann[qid]; t=set(sel)
    hitdocs=[]
    for x in a['required_quotes']:
        acc=set(x['acceptable_chunks'])&t
        hitdocs.append({DOC.get(c) for c in acc})
    if not all(hitdocs): return 0
    # two units need a pair of distinct docs
    return int(any(d1!=d2 for d1 in hitdocs[0] for d2 in hitdocs[1]))
def cov(qid,sel):
    a=ann[qid]; t=set(sel); u=[bool(t&set(x['acceptable_chunks'])) for x in a['required_quotes']]
    return int(all(u)),sum(u)/len(u),u
def merge_rr(qid, k=5):
    subs=decomp[qid]['subqueries']; lists=[]
    for j in range(1,len(subs)+1):
        d=sub.get(f'{qid}_S{j}'); lists.append(d['top5_ids'] if d else [])
    sel=[]
    for r in range(5):
        for lst in lists:
            if len(sel)>=5: break
            if r<len(lst) and lst[r] not in sel: sel.append(lst[r])
    if len(sel)<5:
        for lst in lists:
            for x in lst:
                if len(sel)<5 and x not in sel: sel.append(x)
    return sel[:5]
def union_oracle(qid, key):
    subs=decomp[qid]['subqueries']; cand=set()
    for j in range(1,len(subs)+1):
        d=sub.get(f'{qid}_S{j}')
        if d: cand |= set(d.get(key,[]))
    a=ann[qid]; u=[bool(cand&set(x['acceptable_chunks'])) for x in a['required_quotes']]
    return int(all(u)),sum(u)/len(u)
rows=[]
for qid,a in ann.items():
    if qid not in decomp or decomp[qid]['n_subqueries'] not in (1,2): continue
    b_all,b_rec,_=cov(qid,base[qid]['top5_ids'])
    sel=merge_rr(qid); d_all,d_rec,_=cov(qid,sel)
    u50_all,u50_rec=union_oracle(qid,'top50_ids'); u5_all,u5_rec=union_oracle(qid,'top5_ids')
    m_all=m_rec=None
    if matched and qid in matched:
        m_all,m_rec,_=cov(qid,matched[qid]['top5_ids'])
    rows.append({'qid':qid,'k':len(decomp[qid]['subqueries']),'baseline_all':b_all,'decomp_all':d_all,
                 'baseline_rec':b_rec,'decomp_rec':d_rec,'union50_all':u50_all,'union50_rec':u50_rec,
                 'union5_all':u5_all,'union5_rec':u5_rec,'matched_all':m_all,'matched_rec':m_rec,
                 'merged':sel,'baseline_top5':base[qid]['top5_ids'],
                 'decomp_distinct':distinct_source(qid,sel),'baseline_distinct':distinct_source(qid,base[qid]['top5_ids']),
                 'matched_distinct':distinct_source(qid,matched[qid]['top5_ids']) if matched and qid in matched else None})
def mcnemar(a,b):
    n=a+b
    if n==0:return 1.0
    k=min(a,b); return min(1.0,2*sum(math.comb(n,i) for i in range(k+1))/(2**n))
def paired(a,b,B=5000,seed=1):
    n=len(a); diffs=[x-y for x,y in zip(a,b)]; rng=random.Random(seed); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    ao=sum(x>y for x,y in zip(a,b)); bo=sum(x<y for x,y in zip(a,b))
    return {'a':round(sum(a)/n*100,2),'b':round(sum(b)/n*100,2),'diff_pp':round((sum(a)-sum(b))/n*100,2),'ci_pp':[round(bs[int(.025*(B-1))]*100,2),round(bs[int(.975*(B-1))]*100,2)],'a_gt_b':ao,'b_gt_a':bo,'p_sign_exact':round(mcnemar(ao,bo),4)}
def agg(key):
    xs=[r[key] for r in rows if r[key] is not None]; return round(sum(xs)/len(xs)*100,2) if xs else None
n=len(rows); out={'n':n,'metrics':{}}
for name,key in [('baseline_BGE_top5','baseline_all'),('decomp_primary_merge','decomp_all'),('matched_B100_BGE_top5','matched_all'),('union_top50_oracle','union50_all'),('union_top5_oracle','union5_all')]:
    out['metrics'][name]={'all@5':agg(key)}
for name,rec_key in [('baseline_BGE_top5','baseline_rec'),('decomp_primary_merge','decomp_rec'),('matched_B100_BGE_top5','matched_rec'),('union_top50_oracle','union50_rec'),('union_top5_oracle','union5_rec')]:
    out['metrics'][name]['unit_recall@5']=agg(rec_key)
out['distinct_source']={'baseline':round(sum(r['baseline_distinct'] for r in rows)/n*100,2),'decomp':round(sum(r['decomp_distinct'] for r in rows)/n*100,2),'matched':(round(sum(r['matched_distinct'] for r in rows if r['matched_distinct'] is not None)/max(1,sum(r['matched_distinct'] is not None for r in rows))*100,2))}
out['paired_decomp_vs_baseline']=paired([r['decomp_all'] for r in rows],[r['baseline_all'] for r in rows])
out['paired_decomp_distinct_vs_baseline']=paired([r['decomp_distinct'] for r in rows],[r['baseline_distinct'] for r in rows])
out['paired_decomp_recall_vs_baseline']=paired([r['decomp_rec'] for r in rows],[r['baseline_rec'] for r in rows])
if any(r['matched_all'] is not None for r in rows):
    subrows=[r for r in rows if r['matched_all'] is not None]
    out['paired_decomp_vs_matched']=paired([r['decomp_all'] for r in subrows],[r['matched_all'] for r in subrows])
out['k_dist']=dict(collections.Counter(r['k'] for r in rows))
# per-subquery union recall? collect subquery top5 coverage
sub_rec5=[]; sub_rec50=[]
for qid,a in ann.items():
    if qid not in decomp: continue
    subs=decomp[qid]['subqueries']
    for u in a['required_quotes']:
        acc=set(u['acceptable_chunks']); hit5=any(any(acc) and set(sub.get(f'{qid}_S{j}',{}).get('top5_ids',[]))&acc for j in range(1,len(subs)+1))
        hit50=any(set(sub.get(f'{qid}_S{j}',{}).get('top50_ids',[]))&acc for j in range(1,len(subs)+1))
        sub_rec5.append(int(hit5)); sub_rec50.append(int(hit50))
out['subquery_union_unit_recall@5']=round(sum(sub_rec5)/len(sub_rec5)*100,2) if sub_rec5 else None
out['subquery_union_unit_recall@50']=round(sum(sub_rec50)/len(sub_rec50)*100,2) if sub_rec50 else None
(OUT/'decomp_experiment_results.json').write_text(json.dumps({**out,'rows':rows},ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Query decomposition experiment（WorkBuddy MiniMax-M4 分解 + BGE 检索/重排；探索性）','',f'n={n}; k_dist={out["k_dist"]}','', '| method | all@5 | unit_recall@5 |','|---|---:|---:|']
for name in ['baseline_BGE_top5','decomp_primary_merge','matched_B100_BGE_top5','union_top50_oracle','union_top5_oracle']:
    m=out['metrics'][name]; lines.append(f"| {name} | {m['all@5']}% | {m['unit_recall@5']}% |")
lines+=['','## paired','']
for k in ['paired_decomp_vs_baseline','paired_decomp_recall_vs_baseline','paired_decomp_vs_matched']:
    if k in out: lines.append(f"- {k}: {out[k]}")
lines.append(f"- subquery_union_unit_recall@5={out['subquery_union_unit_recall@5']}%, @50={out['subquery_union_unit_recall@50']}%")
lines+=['','## per query','', '| qid | k | base_all | decomp_all | union50 | union5 | matched_B100 |','|---|---:|---:|---:|---:|---:|---:|']
for r in rows:
    lines.append(f"| {r['qid']} | {r['k']} | {r['baseline_all']} | {r['decomp_all']} | {r['union50_all']} | {r['union5_all']} | {r['matched_all']} |")
(OUT/'decomp_experiment_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines[:30]))
