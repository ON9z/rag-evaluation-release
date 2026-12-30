# -*- coding: utf-8 -*-
import json,sqlite3
raw=json.load(open('p2r28_retrieval_raw.json',encoding='utf-8'))['per_query']
gold=json.load(open('p2r28_gold_units.json',encoding='utf-8')); pids=gold['pids']; queries={q['pid']:q for q in gold['queries']}
units={p:[] for p in pids}
for u in gold['units']: units[u['pid']].append(u)
con=sqlite3.connect('rag_p2r28_corpus_bge.db'); rows=con.execute('select id,doc_id from chunks').fetchall(); con.close()
chunk_doc={cid-1:doc for cid,doc in rows}
def unit_cov(u,ids): return int(bool(set(ids)&set(u['acceptable'])))
def ev(arm,p):
    ids=raw[p]['BASE'] if arm=='BASE' else (raw[p]['RERANK'] if arm=='RERANK' else raw[p]['FUSE'])
    t5=ids[:5]; t10=ids[:10]; c5=[unit_cov(u,t5) for u in units[p]]; c10=[unit_cov(u,t10) for u in units[p]]; c100=[unit_cov(u,ids) for u in units[p]]
    d5={chunk_doc[c] for c in t5 if c in chunk_doc}; docs={queries[p]['A_doc'],queries[p]['B_doc']}
    return {'all5':int(all(c5)),'all10':int(all(c10)),'cov5':sum(c5),'cov10':sum(c10),'micro5_pct':round(100*sum(c5)/len(units[p]),2),'any5':int(any(c5)),'docrep5':int(docs<=d5),'cand_all':int(all(c100)),'top5_ids':t5,'top10_ids':t10}
rowsout={a:{p:ev(a,p) for p in pids} for a in ['BASE','RERANK','FUSE']}
def summ(arm,ps):
    r=[rowsout[arm][p] for p in ps]; n=len(ps)
    return {'arm':arm,'n':n,'units':2*n,'all5':sum(x['all5'] for x in r),'all10':sum(x['all10'] for x in r),'micro_unit_recall5_pct':round(100*sum(x['cov5'] for x in r)/(2*n),2),'any5':sum(x['any5'] for x in r),'doc_represented5':sum(x['docrep5'] for x in r),'candidate_all100':sum(x['cand_all'] for x in r)}
summ_out={a:summ(a,pids) for a in ['BASE','RERANK','FUSE']}
def trans(A,B,ps):
    imp=[p for p in ps if rowsout[B][p]['all5']>rowsout[A][p]['all5']]; wor=[p for p in ps if rowsout[B][p]['all5']<rowsout[A][p]['all5']]; same=[p for p in ps if rowsout[B][p]['all5']==rowsout[A][p]['all5']]
    return {'n':len(ps),'improved_n':len(imp),'same_n':len(same),'worse_n':len(wor),'improved_pids':imp,'same_pids':same,'worse_pids':wor}
contrasts={f'{A}_to_{B}':trans(A,B,pids) for A,B in [('BASE','RERANK'),('BASE','FUSE'),('RERANK','FUSE')]}
gate=json.load(open('p2r28_deterministic_gate.json',encoding='utf-8')); aud=json.load(open('p2r28_audit_answers.json',encoding='utf-8'))['answers']
cm=json.load(open('p2r28_corpus_docs.json',encoding='utf-8'))['meta']; loss={'corpus':cm,'pairs_total':20,'usable_true':sum(1 for x in gate['items'].values() if x['usable']),'deterministic_pass':gate['summary']['pass'],'audit_pass':sum(1 for x in aud.values() if x['verdict']=='PASS'),'eligible':len(pids),'excluded_usable_false':[p for p,v in gate['items'].items() if v['status']=='excluded_unusable'],'excluded_det':[p for p,v in gate['items'].items() if v['status']=='excluded_deterministic'],'audit_issue':[p for p,v in aud.items() if v['verdict']!='PASS']}
sub86=[p for p in pids if queries[p]['cos']>=0.86]
multi_pids=sorted({u['pid'] for u in gold['units'] if u['n_acceptable']>1})
nonmulti=[p for p in pids if p not in multi_pids]
sens={'cos_ge_086':{'pids':sub86,'BASE':summ('BASE',sub86),'RERANK':summ('RERANK',sub86),'FUSE':summ('FUSE',sub86),'contrasts':{f'{A}_to_{B}':trans(A,B,sub86) for A,B in [('BASE','RERANK'),('BASE','FUSE'),('RERANK','FUSE')]}},
 'excl_multi_acceptable':{'pids':nonmulti,'BASE':summ('BASE',nonmulti),'RERANK':summ('RERANK',nonmulti),'FUSE':summ('FUSE',nonmulti)},
 'loo_all5_ranges':{a:{'min':min(summ(a,[q for q in pids if q!=p])['all5'] for p in pids),'max':max(summ(a,[q for q in pids if q!=p])['all5'] for p in pids)} for a in ['BASE','RERANK','FUSE']}}
out={'meta':{'design_label':'new_external_corpus_retrieval_checkpoint_dec2026','prereg':'p2r28_prereg.md','confirmatory_supported':0,'inference_status':'exploratory_only','n':len(pids),'pids':pids,'blind_to_trigger_evidence':False,'p2r24_result_visible':True,'design_origin':'post_hoc_after_p2r27_result','notes':'new docs not in bank/pairs40/P2R-24; DeepSeek author+audit+translation (same family); greedy cos .854-.874 pairs; same corpus/stack; exact counts; no p/CI/bootstrap; not independent/validation'},
 'loss':loss,'arm_summaries':summ_out,'rows':rowsout,'contrasts':contrasts,'sensitivity':sens,'multi_acceptable_units':gold['multi_acceptable_units']}
json.dump(out,open('p2r28_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('LOSS',loss); print('SUMM',json.dumps(summ_out,ensure_ascii=False,indent=1)); print('CONTRASTS',json.dumps(contrasts,ensure_ascii=False))
for p in pids: print(p,'BASE',rowsout['BASE'][p]['all5'],rowsout['BASE'][p]['cov5'],'RERANK',rowsout['RERANK'][p]['all5'],rowsout['RERANK'][p]['cov5'],'FUSE',rowsout['FUSE'][p]['all5'],rowsout['FUSE'][p]['cov5'])
print('SENS86',json.dumps({a:sens['cos_ge_086'][a] for a in ['BASE','RERANK','FUSE']},ensure_ascii=False)); print('LOO',sens['loo_all5_ranges']); print('nonmulti',json.dumps({a:sens['excl_multi_acceptable'][a] for a in ['BASE','RERANK','FUSE']},ensure_ascii=False))
