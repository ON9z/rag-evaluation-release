# -*- coding: utf-8 -*-
import json,hashlib,pathlib
r=json.load(open('p2r30_results.json',encoding='utf-8'))
for bank,d in r['banks'].items():
    n=d['n_pids']; rows=d['rows']
    for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']:
        assert sum(rows[a][p]['all5'] for p in rows[a])==d['arm_summaries'][a]['all5']
        assert sum(rows[a][p]['all10'] for p in rows[a])==d['arm_summaries'][a]['all10']
    assert d['token']['body_gt512']==0 and d['token']['h_gt512']==0
    assert d['stability']['maxdiff_frozen_scores']==0.0 and d['stability']['top5mis_body']==[] and d['stability']['top5mis_h']==[]
    assert d['stability']['rrf_mismatch_pids']==[]
    cs=d['candidate_stats']; assert cs['dscore']['pos']+cs['dscore']['neg']+cs['dscore']['zero']==n*100
assert r['banks']['P2R13']['arm_summaries']['BASE']['all5']==6 and r['banks']['P2R13']['arm_summaries']['RERANK']['all5']==11 and r['banks']['P2R13']['arm_summaries']['RERANK_H']['all5']==11
assert r['banks']['P2R13']['arm_summaries']['RERANK']['all10']==18 and r['banks']['P2R13']['arm_summaries']['RERANK_H']['all10']==21
assert r['banks']['P2R16']['arm_summaries']['RERANK']['all5']==5 and r['banks']['P2R16']['arm_summaries']['RERANK_H']['all5']==6
assert r['banks']['P2R16']['arm_summaries']['RERANK_H']['all10']==7 and r['banks']['P2R16']['arm_summaries']['RERANK']['all10']==7
pf=json.load(open('p2r30_preflight.json',encoding='utf-8'))['checks']['protected_hashes']
bad=[f for f,h in pf.items() if hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=h]; assert not bad,bad
mp=json.load(open('p2r30_manifest_pre.json',encoding='utf-8')); bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]; assert not bad,bad
rc=json.load(open('p2r30_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
out={'banks':2,'P2R13_all5':[6,11,11,10,11],'P2R13_all10':[16,18,21,18,20],'P2R16_all5':[3,5,6,4,5],'P2R16_all10':[6,7,7,8,7],'arms_order':['BASE','RERANK','RERANK_H','FUSE','FUSE_H'],'control_maxdiff':0.0,'rrf_mismatch_pids':[],'sources_unchanged':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r30_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
