# -*- coding: utf-8 -*-
import json
from collections import Counter
raw=json.load(open('p2r24_retrieval_raw.json',encoding='utf-8'))['per_query']
gold=json.load(open('p2r24_gold_units.json',encoding='utf-8'))
pids=gold['pids']; units={p:[] for p in pids}
for u in gold['units']: units[u['pid']].append(u)
queries={q['pid']:q for q in gold['queries']}
chunk_doc={}
# doc of each chunk from DB for docrep
import sqlite3
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); rows=con.execute('select id,doc_id from chunks').fetchall(); con.close()
for cid,doc in rows: chunk_doc[cid-1]=doc
def unit_cov(u,ids): return int(bool(set(ids)&set(u['acceptable'])))
def ev(arm,p):
    ids=raw[p]['BASE'] if arm=='BASE' else (raw[p]['RERANK'] if arm=='RERANK' else raw[p]['FUSE'])
    top5=ids[:5]; top10=ids[:10]
    cov5=[unit_cov(u,top5) for u in units[p]]; cov10=[unit_cov(u,top10) for u in units[p]]; cov100=[unit_cov(u,ids) for u in units[p]]
    docs5={chunk_doc[c] for c in top5 if c in chunk_doc}
    docs_list={queries[p]['A_doc'],queries[p]['B_doc']}
    return {'all5':int(all(cov5)),'all10':int(all(cov10)),'cov5':sum(cov5),'cov10':sum(cov10),'micro5_pct':round(100*sum(cov5)/len(units[p]),2),'any5':int(any(cov5)),'docrep5':int(docs_list<=docs5),'cand_all':int(all(cov100)),'top5_ids':top5,'top10_ids':top10}
rowsout={a:{p:ev(a,p) for p in pids} for a in ['BASE','RERANK','FUSE']}
def summ(arm,ps):
    r=[rowsout[arm][p] for p in ps]; n=len(ps); units_n=2*n
    return {'arm':arm,'n':n,'units':units_n,'all5':sum(x['all5'] for x in r),'all10':sum(x['all10'] for x in r),'micro_unit_recall5_pct':round(100*sum(x['cov5'] for x in r)/units_n,2),'any5':sum(x['any5'] for x in r),'doc_represented5':sum(x['docrep5'] for x in r),'candidate_all100':sum(x['cand_all'] for x in r)}
summ_out={a:summ(a,pids) for a in ['BASE','RERANK','FUSE']}
def trans(A,B,ps):
    imp=[p for p in ps if rowsout[B][p]['all5']>rowsout[A][p]['all5']]; wor=[p for p in ps if rowsout[B][p]['all5']<rowsout[A][p]['all5']]; same=[p for p in ps if rowsout[B][p]['all5']==rowsout[A][p]['all5']]
    return {'n':len(ps),'improved_pids':imp,'same_pids':same,'worse_pids':wor,'improved_n':len(imp),'same_n':len(same),'worse_n':len(wor)}
contrasts={f'{A}_to_{B}':trans(A,B,pids) for A,B in [('BASE','RERANK'),('BASE','FUSE'),('RERANK','FUSE')]}
sub90=[p for p in pids if queries[p]['cos']>=0.90]
sens={'cos_ge_090':{'pids':sub90,'BASE':summ('BASE',sub90),'RERANK':summ('RERANK',sub90),'FUSE':summ('FUSE',sub90)},
 'loo_all5_ranges':{a:{'min':min(summ(a,[q for q in pids if q!=p])['all5'] for p in pids),'max':max(summ(a,[q for q in pids if q!=p])['all5'] for p in pids)} for a in ['BASE','RERANK','FUSE']},
 'multi_acceptable_queries':gold['multi_acceptable_units']}
gate=json.load(open('p2r24_deterministic_gate.json',encoding='utf-8')); aud=json.load(open('p2r24_audit_answers.json',encoding='utf-8'))['answers']
loss={'pairs_total':16,'usable_true':sum(1 for x in gate['items'].values() if x['usable']),'deterministic_pass':gate['summary']['pass'],'audit_pass':sum(1 for x in aud.values() if x['verdict']=='PASS'),'eligible':len(pids),'excluded_usable_false':[p for p,v in gate['items'].items() if v['status']=='excluded_unusable'],'excluded_det':[p for p,v in gate['items'].items() if v['status']=='excluded_deterministic'],'audit_issue':[p for p,v in aud.items() if v['verdict']!='PASS']}
out={'meta':{'design_label':'new_doc_pair_mini_bank_retrieval_checkpoint','prereg':'p2r24_prereg.md','confirmatory_supported':0,'inference_status':'exploratory_only','n':len(pids),'pids':pids,'blind_to_trigger_evidence':False,'p2r16_result_visible':True,'design_origin':'post_hoc_after_p2r23c_result','notes':'non-random high-cos pairs; same corpus; Hy4.1 author; DeepSeek clean audit/translation; descriptive exact counts; no p/CI/bootstrap'},'loss':loss,'arm_summaries':summ_out,'rows':rowsout,'contrasts':contrasts,'sensitivity':sens}
json.dump(out,open('p2r24_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('LOSS',loss)
print('SUMM',json.dumps(summ_out,ensure_ascii=False,indent=1))
print('CONTRASTS',json.dumps(contrasts,ensure_ascii=False))
print('rows:')
for p in pids: print(p,'BASE',rowsout['BASE'][p]['all5'],rowsout['BASE'][p]['cov5'],'RERANK',rowsout['RERANK'][p]['all5'],rowsout['RERANK'][p]['cov5'],'FUSE',rowsout['FUSE'][p]['all5'],rowsout['FUSE'][p]['cov5'])
print('SENS90',json.dumps(sens['cos_ge_090'],ensure_ascii=False)[:500]); print('LOO',sens['loo_all5_ranges'])
