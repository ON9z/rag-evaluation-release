# -*- coding: utf-8 -*-
import json,pathlib,collections,glob,datetime
OUT=pathlib.Path('.')
reg=json.loads((OUT/'dependency_registry_v3_1.json').read_text(encoding='utf-8'))
# compute global fact/doc overlap matrix for key sets
keys=['queries.jsonl','queries_paraphrase.jsonl','queries_new22.jsonl','queries_expanded22.jsonl','queries_single24.jsonl','queries_para24.jsonl','queries_multi39.jsonl','queries_multi21.jsonl','queries_multi_synth.jsonl']
def load(fn): return [json.loads(l) for l in open(fn,encoding='utf-8') if l.strip()]
def facts(fn):
    # reuse builder logic via reg['sets'][fn]['fact_clusters']
    return set(reg['sets'][fn]['fact_clusters'])
def docs(fn):
    recs=load(fn); s=set()
    for r in recs:
        for d in (r.get('gold_docs') or [r.get('gold_doc')] or []):
            if d: s.add(d)
    return s
matrix={}
for a in keys:
    matrix[a]={}
    for b in keys:
        matrix[a][b]={'fact_overlap':len(facts(a)&facts(b)),'doc_overlap':len(docs(a)&docs(b))}
# add set metadata flags
for fn in keys:
    v=reg['sets'][fn]
    v['paired_nonindependent_note']=''
    if fn=='queries_paraphrase.jsonl': v['paired_with']='queries.jsonl'; v['paired_nonindependent_note']='28 facts/22 docs shared with orig28; cannot merge n=56'
    if fn=='queries_para24.jsonl': v['paired_with']='queries_single24.jsonl'; v['paired_nonindependent_note']='24 facts/24 docs shared with single24; cannot merge n=48'
    if fn=='queries_multi21.jsonl': v['subset_of']='queries_multi39.jsonl'; v['paired_nonindependent_note']='21 of multi39 facts; not independent repeat'
    if fn=='queries_multi_synth.jsonl': v['subset_of']='queries_multi39.jsonl'; v['paired_nonindependent_note']='8 of multi39 facts; not independent repeat'
    if fn=='queries_multi39.jsonl': v['derived_parent']={'contains_multi21':21,'contains_multi_synth':8,'remainder_new':10,'note':'parent set; n=39 not independent; forbid pooling with multi21/multi_synth8'}
    if fn in ('queries_new22.jsonl','queries_expanded22.jsonl'):
        v['note']='22 queries/22 facts/22 docs; verify overlap matrix; independent only if fact/doc overlap 0'
# flat p inventory with categories
inv={}; flat=[]
for f,v in reg['p_inventory'].items():
    # categorize by file
    if f=='decomp_experiment_results.json': cat='pre_registered_exploratory_primary + posthoc_oracle_secondary'
    elif f in ('decomp_score_merge_results.json','decomp_secondary_results.json','coverage_controls.json','coverage_rerank_experiments.json','single24_para24_neg19_results.json','paraphrase_negative_results.json'):
        cat='posthoc_exploratory'
    elif f.startswith('distractor'): cat='posthoc_exploratory_inconclusive'
    elif 'judge' in f or 'answer' in f or 'pilot' in f: cat='llm_diagnostic_not_inferential'
    else: cat='exploratory_descriptive_unclustered'
    # cluster metadata heuristic by file name
    if 'multi39' in f: cluster='doc_pair_endpoint'; ncl=52
    elif 'multi21' in f: cluster='doc_pair_endpoint'; ncl=42
    elif 'single24' in f or 'para24' in f: cluster='fact_doc'; ncl=24
    elif 'orig28' in f or '500' in f: cluster='doc_fact'; ncl=22
    elif 'judge' in f or 'answer' in f: cluster='none_llm_diagnostic'; ncl=None
    else: cluster='mixed_or_unknown'; ncl=None
    inv[f]={'n_stat_fields':v['n_stat_fields'],'category':cat,'cluster_unit':cluster,'n_clusters':ncl,'paired_nonindependent':('para24' in f or 'paraphrase' in f or f in ('single24_para24_neg19_results.json','paraphrase_negative_results.json')),'multiplicity_corrected':('bh' in f.lower() or 'paired_comparisons' in f),'selected_posthoc':True,'inference_tag':'descriptive_unclustered','confirmatory_supported':False}
    for path,k,val in v['sample_fields']:
        flat.append({'file':f,'field':path,'value_sample':val,'category':cat,'cluster_unit':cluster,'n_clusters':ncl,'inference_tag':'descriptive_unclustered','confirmatory_supported':False})
out={'registry_version':'rag-deps-v3.1-20261224','status':'frozen_no_confirmatory','confirmatory_supported':0,'updated_at':datetime.datetime.now().astimezone().isoformat(),
     'sets':reg['sets'],'global_overlap_matrix':matrix,'overlaps':reg['overlaps'],'author_info':reg['author_info'],'p_inventory_summary':reg['p_inventory_summary'],
     'p_inventory_categorized':inv,'p_fields_flat_sample_n':len(flat),'p_fields_flat':flat,
     'unrecoverable':['raw candidate rankings/scores for old runs (except top5 stored ids)','author/advisor model checkpoint, temperature/seed, batch_id','original job fact_id (post-hoc id mapping only)'],
     'rag_operational_definition_requirement':'external non-parametric corpus/index; query-time retrieval; evidence injected into generation; generation sensitive to evidence; claims of retrieval gain require same-generator no-retrieval and oracle-retrieval ablations; retrieval metrics separate from generation; LLM judge not ground truth'}
(OUT/'dependency_registry_v3_1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('status',out['status'],'flat fields',len(flat),'files',len(inv))
print('new22 vs expanded22',matrix['queries_new22.jsonl']['queries_expanded22.jsonl'])
print('multi39 vs multi21',matrix['queries_multi39.jsonl']['queries_multi21.jsonl'])
print('multi39 vs multi_synth',matrix['queries_multi39.jsonl']['queries_multi_synth.jsonl'])
