# -*- coding: utf-8 -*-
"""Canonical unit-level retrieval metrics for advisor12 single and multi8 AND sets."""
import json, pathlib, sqlite3
OUT=pathlib.Path(__file__).resolve().parent
# acceptable chunks per query/unit from annotated sets
single={}
for l in (OUT/'queries_advisor_synth_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); single[r['id']]={'doc':r['gold_doc'],'units':[{'label':'U1','doc_id':r['gold_doc'],'acc':set(r['acceptable_chunks'])}]}
multi={}
for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); multi[r['id']]={'docs':r['gold_docs'],'units':[{'label':u['label'],'doc_id':u['doc_id'],'acc':set(u['acceptable_chunks'])} for u in r['required_quotes']]}
def run_eval_file(rf, mset, db):
    if not (OUT/rf).exists(): return None
    con=sqlite3.connect(OUT/db); dm={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}; con.close()
    data=json.loads((OUT/rf).read_text(encoding='utf-8'))
    out={}
    for method in ['dense','bm25','hybrid_rrf','hybrid_rerank']:
        if method not in data: continue
        rec5=[]; all5=[]; rec50=[]; all50=[]; any50=[]; any5=[]; doc50=[]
        for d in data[method]['details']:
            q=mset[d['id']]; top5=set(d.get('top5_ids',[])); top50=set(d.get('top50_ids', top5))
            u5=[1 if top5 & u['acc'] else 0 for u in q['units']]
            u50=[1 if top50 & u['acc'] else 0 for u in q['units']]
            rec5.append(sum(u5)/len(u5)); all5.append(1 if all(u5) else 0); any5.append(1 if any(u5) else 0)
            rec50.append(sum(u50)/len(u50)); all50.append(1 if all(u50) else 0); any50.append(1 if any(u50) else 0)
            if 'docs' in q: doc50.append(1 if set(q['docs'])<=set(dm.get(i) for i in top50) else 0)
        n=len(rec5)
        out[method]={'n':n,'required_unit_recall@5':round(sum(rec5)/n*100,2),'all_required_units@5':round(sum(all5)/n*100,2),
                     'any_unit@5':round(sum(any5)/n*100,2),'required_unit_recall@50':round(sum(rec50)/n*100,2),
                     'all_required_units@50':round(sum(all50)/n*100,2),'candidate_any_unit@50':round(sum(any50)/n*100,2)}
        if doc50: out[method]['doc_coverage@50']=round(sum(doc50)/n*100,2)
    return out
res={}
res['advisor12_single']=run_eval_file('results_advisor12_mmarco.json',single,'rag_expanded_bge_v2.db')
res['multi39_AND_mmarco']=run_eval_file('results_multi39_mmarco.json',multi,'rag_expanded_bge_v2.db')
res['multi39_AND_bge']=run_eval_file('results_multi39_bgererank.json',multi,'rag_expanded_bge_v2.db')
(OUT/'evidence_units_eval.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Evidence-unit metrics (canonical per-unit definitions; synthetic LLM, human_certified=false)','']
for stratum,tab in res.items():
    if not tab: continue
    lines += [f'## {stratum}','', '| method | n | required_unit_recall@5 | all_required_units@5 | any_unit@5 | required_unit_recall@50 | all_required_units@50 | candidate_any_unit@50 |'+(' doc_coverage@50 |' if 'doc_coverage@50' in next(iter(tab.values())) else ''), '|---|---:|---:|---:|---:|---:|---:|---:|'+('---|' if 'doc_coverage@50' in next(iter(tab.values())) else '')]
    for m,v in tab.items():
        extra=f" {v['doc_coverage@50']}% |" if 'doc_coverage@50' in v else ''
        lines.append(f"| {m} | {v['n']} | {v['required_unit_recall@5']}% | {v['all_required_units@5']}% | {v['any_unit@5']}% | {v['required_unit_recall@50']}% | {v['all_required_units@50']}% | {v['candidate_any_unit@50']}% |{extra}")
    lines.append('')
(OUT/'evidence_units_eval.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
