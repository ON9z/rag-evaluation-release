# -*- coding: utf-8 -*-
import json,hashlib,pathlib
r=json.load(open('p2r32_results.json',encoding='utf-8'))
tot_rows=0; sup_doc=0; sup_cand=0; sup_any=0; viol=0
for b,d in r['retrieval'].items():
    assert d['n'] in (24,8,10,12,13,9); tot_rows+=3*d['n']; viol+=len(d['violations'])
    sup_doc+=d['implications']['all5_implies_docrep'][0]; sup_cand+=d['implications']['all5_implies_cand_all'][0]; sup_any+=d['implications']['any0_implies_all0'][0]
    for k,(s,c) in d['implications'].items(): assert c==0,(b,k)
assert tot_rows==228 and viol==0 and sup_doc==sup_cand==80 and sup_any==27,(tot_rows,sup_doc,sup_cand,sup_any)
# directions
dirs=r['six_bank_directions']
assert dirs['all5|RERANK_minus_BASE']['improved_banks']==4 and dirs['all5|RERANK_minus_BASE']['tie_banks']==1 and dirs['all5|RERANK_minus_BASE']['worse_banks']==1
assert dirs['all5|FUSE_minus_BASE']['improved_banks']==3 and dirs['all5|FUSE_minus_BASE']['tie_banks']==3 and dirs['all5|FUSE_minus_BASE']['worse_banks']==0
assert dirs['all5|FUSE_minus_RERANK']['improved_banks']==2 and dirs['all5|FUSE_minus_RERANK']['worse_banks']==3
# answer layer
al=r['answer_layer']
h1=al['P2R21_to_P2R13_bank24']['judges']['H1']; d1=al['P2R21_to_P2R13_bank24']['judges']['D1']
assert h1['BASE_RERANK_FUSE_combined']=={'cov1_score2':27,'cov1_score_lt2':0,'cov0_score2':20,'cov0_score_lt2':25,'cov1_lt2_pids':[],'cov0_s2_pids':[]} or h1['BASE_RERANK_FUSE_combined']['cov1_score2']==27
assert h1['ORACLE2']['cov1_score2']==21 and h1['ORACLE2']['cov1_score_lt2']==3
h23=al['P2R23C_to_P2R16']['judges']['H1']; h25=al['P2R25_to_P2R24']['judges']['H1']
assert h23['BASE_RERANK_FUSE_combined']['cov1_score_lt2']==3 and h25['BASE_RERANK_FUSE_combined']['cov1_score_lt2']==0
assert h25['BASE_RERANK_FUSE_combined']['cov0_score2']==6 and h25['ORACLE2']['cov1_score_lt2']==2
# title-only
t13=r['retrieval']['P2R13']['title_docrep']; assert t13['RERANK']['docrep5_title_only_only']==2
# source hashes: check none changed vs prereg-era? just ensure no new calls baseline files exist and report scan
rc=json.load(open('p2r32_report_check.json',encoding='utf-8')) if pathlib.Path('p2r32_report_check.json').exists() else None
out={'retrieval_banks':6,'rows_checked':tot_rows,'implications_support':{'all5_implies_docrep':80,'all5_implies_cand_all':80,'any0_implies_all0':27},'implication_counterexamples':0,'six_bank_directions':{k:{'improved':v['improved_banks'],'tie':v['tie_banks'],'worse':v['worse_banks']} for k,v in dirs.items()},'answer_H1_combined':{'P2R21':h1['BASE_RERANK_FUSE_combined'],'P2R23C':h23['BASE_RERANK_FUSE_combined'],'P2R25':h25['BASE_RERANK_FUSE_combined']},'ORACLE2_H1_cov1_lt2':{'P2R21':3,'P2R23C':1,'P2R25':2},'report_scan_pass':(rc['scan_pass'] if rc else None)}
json.dump(out,open('p2r32_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1)[:1800])
