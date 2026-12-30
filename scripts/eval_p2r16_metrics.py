# -*- coding: utf-8 -*-
import json, hashlib, sqlite3
from collections import defaultdict
raw=json.load(open('p2r16_retrieval_raw.json',encoding='utf-8'))
gold=json.load(open('p2r16_gold_units.json',encoding='utf-8'))
per=raw['per_query']; pids=gold['pids']
units=defaultdict(list)
for u in gold['units']: units[u['pid']].append(u)
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); ch_doc={cid-1:doc for cid,doc in con.execute('select id,doc_id from chunks')}; con.close()
def cov(ids,p):
    t=set(ids); return {u['label']:bool(t&set(u['acceptable'])) for u in units[p]}
arms={'BASE':{p:per[p]['BASE'] for p in pids},'RERANK':{p:per[p]['RERANK'] for p in pids},'FUSE':{p:per[p]['FUSE'] for p in pids}}
rows={}
for a,d in arms.items():
    rows[a]={}
    for p in pids:
        ids=d[p]; c5=cov(ids[:5],p); c10=cov(ids[:10],p); cc=cov(ids,p)
        rows[a][p]={'all5':int(all(c5.values())),'all10':int(all(c10.values())),'cov5':sum(c5.values()),'any5':int(any(c5.values())),
                    'docrep5':int({u['doc_id'] for u in units[p]} <= {ch_doc[x] for x in ids[:5]}),
                    'cand_all':int(all(cc.values())),'cov5_dict':c5,'cov10_dict':c10,
                    'first_rank_top50':{u['label']:next((i+1 for i,x in enumerate(ids[:50]) if x in set(u['acceptable'])),None) for u in units[p]},
                    'first_rank_top100':{u['label']:next((i+1 for i,x in enumerate(ids) if x in set(u['acceptable'])),None) for u in units[p]},
                    'top5_ids':ids[:5],'top10_ids':ids[:10]}
summ={}
for a in arms:
    r=rows[a]
    summ[a]={'arm':a,'n':8,'units':16,
             'all5':sum(r[p]['all5'] for p in pids),'all10':sum(r[p]['all10'] for p in pids),
             'unit_recall_micro@5_pct':round(100*sum(r[p]['cov5'] for p in pids)/16,2),
             'any5':sum(r[p]['any5'] for p in pids),'doc_represented@5':sum(r[p]['docrep5'] for p in pids),
             'candidate_all@100':sum(r[p]['cand_all'] for p in pids)}
def st(arm,ref,met):
    a=[rows[arm][p][met] for p in pids]; b=[rows[ref][p][met] for p in pids]
    return {'arm':arm,'ref':ref,'metric':met,'n':8,'a':sum(1 for x,y in zip(a,b) if x==1 and y==1),'b':sum(1 for x,y in zip(a,b) if x==1 and y==0),
            'c':sum(1 for x,y in zip(a,b) if x==0 and y==1),'d':sum(1 for x,y in zip(a,b) if x==0 and y==0),
            'tie':sum(1 for x,y in zip(a,b) if x==y),'delta_sum':sum(x-y for x,y in zip(a,b)),
            'b_queries':[p for p,x,y in zip(pids,a,b) if x==1 and y==0],'c_queries':[p for p,x,y in zip(pids,a,b) if x==0 and y==1],
            'per_query':{p:x-y for p,x,y in zip(pids,a,b)},'mcnemar_p':None,'mcnemar_reason':'not_computed_by_design','bootstrap':'not_computed_by_design_n8'}
contrasts={'F1_FUSE_vs_BASE_all5':st('FUSE','BASE','all5'),'F1_FUSE_vs_BASE_all10':st('FUSE','BASE','all10'),
           'F2_FUSE_vs_RERANK_all5':st('FUSE','RERANK','all5'),'F2_FUSE_vs_RERANK_all10':st('FUSE','RERANK','all10'),
           'F3_FUSE_vs_BASE_all10':st('FUSE','BASE','all10')}
# check candidate invariance / permutation
for p in pids:
    assert set(arms['BASE'][p])==set(arms['RERANK'][p])==set(arms['FUSE'][p]) and len(set(arms['FUSE'][p]))==100
    assert rows['BASE'][p]['cand_all']==rows['RERANK'][p]['cand_all']==rows['FUSE'][p]['cand_all']
out={'meta':{'definition_version':'rag-def-v3-20261224','prereg':'p2r16_prereg.md','design_label':'heldout_query_checkpoint_n8',
 'blind_to_trigger_evidence':False,'p2r13_result_visible':True,'p2r15_result_visible':True,'design_origin':'post_hoc_after_p2r15_result',
 'researcher_df':'unaccounted_post_hoc_design_selection','inference_status':'exploratory_only','mcnemar_p':None,'confirmatory_supported':0,
 'raw_sha256':hashlib.sha256(open('p2r16_retrieval_raw.json','rb').read()).hexdigest(),
 'notes':'exact counts only; no p/bootstrap/CI/topic inference; n=8; same corpus/author; 1 bank doc overlap; blind=false'},
 'arm_summaries':summ,'rows':rows,'contrasts':contrasts,'gold':{'n_queries':8,'n_units':16,'unique_docs':16,'multi_acceptable_units':gold['multi_acceptable_units'],'bank_doc_overlap':gold['bank_doc_overlap'],'topics':gold['topics']},
 'preflight':raw['preflight']}
json.dump(out,open('p2r16_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(summ,ensure_ascii=False,indent=2))
for cid,x in contrasts.items(): print(cid,{k:x[k] for k in ['a','b','c','d','tie','delta_sum','b_queries','c_queries']})
for p in pids:
    print(p,'B',rows['BASE'][p]['cov5_dict'],rows['BASE'][p]['first_rank_top100'],'R',rows['RERANK'][p]['cov5_dict'],rows['RERANK'][p]['first_rank_top100'],'F',rows['FUSE'][p]['cov5_dict'],rows['FUSE'][p]['first_rank_top100'])
