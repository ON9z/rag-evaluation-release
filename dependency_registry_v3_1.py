# -*- coding: utf-8 -*-
"""Build dependency (fact/doc/author) registry and p-value inventory for v3.1 claims ledger."""
import json,pathlib,collections,glob,re,hashlib,datetime
OUT=pathlib.Path('.')
canon=json.loads((OUT/'canonical_units_v3.json').read_text(encoding='utf-8'))
# fact cluster assignment per query set
def fact_id(fn,qid,rec):
    if fn in ('queries.jsonl','queries_paraphrase.jsonl'): return f'orig28:{qid}'
    if fn=='queries_new22.jsonl': return f'new22:{qid}'
    if fn=='queries_expanded22.jsonl': return f'expanded22:{qid}'
    if fn in ('queries_single24.jsonl','queries_single2.jsonl','queries_advisor_synth.jsonl','queries_single2.jsonl'):
        return f'single:{qid}'
    if fn=='queries_para24.jsonl': return f"single:{rec.get('original_id',qid)}"
    if fn=='queries_para2.jsonl': return f"single:{rec.get('original_id',qid)}"
    if fn in ('queries_multi39.jsonl','queries_multi21.jsonl','queries_multi_synth.jsonl','queries_multi8.jsonl'): return f'multi:{qid}'
    return f'{fn}:{qid}'
sets={}
for fn in ['queries.jsonl','queries_paraphrase.jsonl','queries_new22.jsonl','queries_expanded22.jsonl','queries_single24.jsonl','queries_para24.jsonl','queries_single2.jsonl','queries_para2.jsonl','queries_advisor_synth.jsonl','queries_multi39.jsonl','queries_multi21.jsonl','queries_multi_synth.jsonl','queries_multi8.jsonl']:
    p=OUT/fn
    if not p.exists(): continue
    recs=[json.loads(l) for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]
    fids=[]; docs=set(); doc_counts=collections.Counter()
    for r in recs:
        fids.append(fact_id(fn,r['id'],r))
        gd=r.get('gold_docs') or [r.get('gold_doc')]
        for d in gd:
            if d: docs.add(d); doc_counts[d]+=1
    sets[fn]={'n_queries':len(recs),'n_fact_clusters':len(set(fids)),'fact_clusters':sorted(set(fids)),
              'n_docs':len(docs),'doc_reuse_max':max(doc_counts.values()) if doc_counts else 0,'docs_reused_ge2':sum(1 for v in doc_counts.values() if v>=2),'doc_counts':dict(doc_counts)}
# cross-set overlap summary
def common(a,b): return sorted(set(sets[a]['fact_clusters'])&set(sets[b]['fact_clusters']))
overlaps={}
for a,b in [('queries.jsonl','queries_paraphrase.jsonl'),('queries_single24.jsonl','queries_para24.jsonl'),('queries_multi39.jsonl','queries_multi21.jsonl'),('queries_multi39.jsonl','queries_multi_synth.jsonl'),('queries_single24.jsonl','queries_advisor_synth.jsonl')]:
    if a in sets and b in sets: overlaps[f'{a} vs {b}']={'n_common_facts':len(common(a,b)),'examples':common(a,b)[:5]}
# author deps from canonical annotation files
author_info={}
for r in canon['rows']:
    if r['source_file']=='queries_multi39_annotated.jsonl': pass
author_info['all_query_sets']={'advisor_authored_flag':'mixed/unknown for old sets; multi/single/para advisor_authored=true','batch_id':'not_recorded','author_model':'unknown/mixed','author_batch_dependence_unidentifiable':True}
# inventory p/value keys in result JSONs
pkeys=['p','mcnemar_exact_p','mcnemar_p','p_value','p_two_sided','p_sign_exact','bh_q_all_exploratory','q','equiv','ci','ci95','ci_pp','ci95_pp','ci95_low_pp','ci95_high_pp']
files=[f for f in glob.glob('*.json') if any(x in f for x in ['results','eval','comparison','pilot','agreement','coverage','decomp','judge','single24','distractor','overlap','paraphrase','multi21','multi39','multi8','sanity','annotation_eval'])]
inv={}; total=0
for f in sorted(set(files)):
    try: obj=json.load(open(f,encoding='utf-8'))
    except Exception: continue
    hits=[]
    def walk(x,path=''):
        if isinstance(x,dict):
            for k,v in x.items():
                p=f'{path}.{k}' if path else k
                if k in pkeys and not isinstance(v,(dict,list)): hits.append((p,k,v))
                walk(v,p)
        elif isinstance(x,list):
            for i,v in enumerate(x): walk(v,f'{path}[{i}]')
    walk(obj); 
    if hits:
        inv[f]={'n_stat_fields':len(hits),'sample_fields':hits[:8],'cluster_status':'requires_cluster_tag','claim_status':'nonconfirmatory_descriptive_unclustered'}
        total+=len(hits)
out={'registry_version':'rag-deps-v3.1-20261224','created_at':datetime.datetime.now().astimezone().isoformat(),'sets':sets,'overlaps':overlaps,'author_info':author_info,
     'p_inventory_summary':{'n_files_with_stat_fields':len(inv),'n_stat_fields':total},'p_inventory':inv}
(OUT/'dependency_registry_v3_1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='p_inventory'},ensure_ascii=False,indent=2)[:6000])
