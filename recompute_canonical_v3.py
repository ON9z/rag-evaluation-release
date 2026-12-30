# -*- coding: utf-8 -*-
"""Recompute key reported metrics under canonical v3 unit mapping (sidecar, no historical overwrite)."""
import json,pathlib,sqlite3,hashlib,datetime,math,random,unicodedata,collections
OUT=pathlib.Path('.')
canon=json.loads((OUT/'canonical_units_v3.json').read_text(encoding='utf-8'))
rows=canon['rows']
# indexes
multi=[r for r in rows if r['source_file']=='queries_multi39_annotated.jsonl']
single24=[r for r in rows if r['source_file']=='queries_single24_annotated.jsonl']
para24=[r for r in rows if r['source_file']=='queries_para24_annotated.jsonl']
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
dm={i-1:d for i,d in con.execute('select id,doc_id from chunks')}; con.close()
def U(row): return row['units']
def top_docs(sel): return {dm[c] for c in sel if c in dm}
def unit_cov(row,sel):
    t=set(sel); return [int(bool(t&set(u['v3_acceptable']))) for u in U(row)]
def all_succ(uv): return int(all(uv))
def recall_frac(uv): return sum(uv)/len(uv) if uv else None
def distinct_acceptable_source_all(row,sel):
    t=set(sel); hitdocs=[{dm.get(c) for c in t&set(u['v3_acceptable'])} for u in U(row)]
    if not all(hitdocs): return 0
    if len(hitdocs)==1: return 1
    # need assignment of one chunk per unit with distinct docs
    from itertools import product
    return int(any(len(set(combo))==len(combo) for combo in product(*hitdocs)))
def doc_represented(row,sel):
    t=set(sel); docs=top_docs(t); allowed={u['doc_id'] for u in U(row)}
    return int(allowed<=docs)
def agg_success(rs,get_sel):
    uv=[unit_cov(r,get_sel(r)) for r in rs]
    succ=[all_succ(x) for x in uv]
    rec=[recall_frac(x) for x in uv]
    ds=[distinct_acceptable_source_all(r,get_sel(r)) for r in rs]
    dr=[doc_represented(r,get_sel(r)) for r in rs]
    return {'n':len(rs),'all_required_units@5':round(sum(succ)/len(rs)*100,2),
            'unit_recall_macro@5':round(sum(rec)/len(rs)*100,2),
            'unit_recall_micro@5':round(sum(sum(x) for x in uv)/sum(len(x) for x in uv)*100,2) if rs else None,
            'distinct_acceptable_source_all@5':round(sum(ds)/len(rs)*100,2),
            'doc_represented@5':round(sum(dr)/len(rs)*100,2)}
# load result details
def details(f): return {x['id']:x for x in json.loads((OUT/f).read_text(encoding='utf-8'))['hybrid_rerank']['details']} if (OUT/f).exists() else {}
bge=details('results_multi39_bgererank.json'); mmarco=details('results_multi39_mmarco.json'); top100=details('results_multi39_bge_top100.json')
out={}
for name,det in [('multi39_bge_B50',bge),('multi39_mmarco_B50',mmarco),('multi39_bge_B100',top100)]:
    if det: out[name]=agg_success(multi, lambda r: det[r['id']]['top5_ids'])
# decomp primary and union oracle from canonical rows
dec=json.loads((OUT/'multi39_decomp_validation.json').read_text(encoding='utf-8'))['rows']
decomp={r['id']:r['subqueries'] for r in dec}
sub={x['id']:x for x in json.loads((OUT/'results_multi39_subq_bge.json').read_text(encoding='utf-8'))['hybrid_rerank']['details']}
def merge_rr(qid):
    ls=[sub[f'{qid}_S{j}']['top5_ids'] for j in range(1,len(decomp[qid])+1)]
    sel=[]
    for r in range(5):
        for l in ls:
            if len(sel)<5 and r<len(l) and l[r] not in sel: sel.append(l[r])
    if len(sel)<5: sel += [c for c in bge[qid]['top5_ids'] if c not in sel][:5-len(sel)]
    return sel[:5]
def union_sel(qid,key):
    s=[]
    for j in range(1,len(decomp[qid])+1):
        for c in sub[f'{qid}_S{j}'][key]:
            if c not in s: s.append(c)
    return s
out['decomp_primary_merge']=agg_success(multi, lambda r: merge_rr(r['id']))
out['union_top50_any_units_oracle']=agg_success(multi, lambda r: union_sel(r['id'],'top50_ids'))
out['union_top5_any_units_oracle']=agg_success(multi, lambda r: union_sel(r['id'],'top5_ids'))
sec=json.loads((OUT/'decomp_secondary_results.json').read_text(encoding='utf-8'))['methods']
for m in sec:
    det=sec[m]['details']; out[f'secondary_{m}']=agg_success(multi, lambda r,det=det: det[r['id']]['top5_ids'])
# single24/para24 hit@5 canonical acceptable
for label,rs in [('single24',single24),('para24',para24)]:
    f='results_bge_single24.json' if label=='single24' else 'results_bge_para24.json'
    det=details(f) if (OUT/f).exists() else {}
    if det:
        out[label+'_bge_hit@5']=agg_success(rs, lambda r,det=det: det[r['id']]['top5_ids'])
# doc_first depth ledger
def doc_first_metrics(det, B):
    ranks=[]
    for qid,x in det.items():
        ids=x.get('top50_ids') or []
        docs=[]
        for cid in ids:
            d=dm.get(cid)
            if d not in docs: docs.append(d)
        gold=x.get('gold_doc') or None
        ranks.append((docs.index(gold)+1) if gold in docs else 0)
    n=len(ranks)
    return {'B':B,'n':n,'doc_first_occ_docrank_hit@1':round(sum(1 for r in ranks if r==1)/n*100,2),
            'doc_first_occ_docrank_hit@5':round(sum(1 for r in ranks if 1<=r<=5)/n*100,2),
            'doc_first_occ_docrank_mrr@10':round(sum(1/r for r in ranks if 1<=r<=10)/n,4)}
out['doc_first_depth']={'multi39_B50':doc_first_metrics(bge,50),'multi39_B100':doc_first_metrics(top100,100)}
# concentration diagnostics multi39
same_chunk=0; unit_acc_counts=collections.Counter()
for r in multi:
    sets=[set(u['v3_acceptable']) for u in U(r)]
    unit_acc_counts.update(len(s) for s in sets)
    if len(sets)>1 and set.intersection(*sets): same_chunk+=1
out['diagnostics']={'multi39_units_with_single_acceptable_chunk':unit_acc_counts[1],'multi39_units_with_2_acceptable_chunks':unit_acc_counts[2],
                    'multi39_queries_same_chunk_covers_all_units':same_chunk,
                    'canonical_unit_mappings_equal_legacy':canon['manifest']['mismatch_n']==0,
                    'canonical_units_compared':canon['manifest']['n_units'],
                    'outside_occurrence_units_old_keyword':canon['manifest']['outside_units_n'],
                    'empty_v3_units':canon['manifest']['empty_v3_units_n']}
# check stored legacy agg matches
legacy_multi=json.loads((OUT/'evidence_units_eval.json').read_text(encoding='utf-8'))['multi39_AND_bge']
out['legacy_multi39_bge']=legacy_multi
out['created_at']=datetime.datetime.now().astimezone().isoformat()
(OUT/'canonical_recompute_v3.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
