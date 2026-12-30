# -*- coding: utf-8 -*-
import json,hashlib,pathlib
r=json.load(open('p2r29_results.json',encoding='utf-8'))
for bank,d in r['banks'].items():
    n=d['n_pids']; rows=d['rows']; arms=['BASE','RERANK','RERANK_H','FUSE','FUSE_H']
    for a in arms:
        assert sum(rows[a][p]['all5'] for p in rows[a])==d['arm_summaries'][a]['all5']
        assert sum(rows[a][p]['all10'] for p in rows[a])==d['arm_summaries'][a]['all10']
    cs=d['candidate_stats']
    assert cs['dscore']['pos']+cs['dscore']['neg']+cs['dscore']['zero']==n*100
    assert cs['drank']['pos']+cs['drank']['neg']+cs['drank']['zero']==n*100
    assert d['token']['body_gt512']==0 and d['token']['h_gt512']==0
    assert d['stability']['top5mis_body']==[] and d['stability']['top5mis_h']==[]
    assert d['stability']['maxdiff_body']<=1e-4 and d['stability']['maxdiff_h']<=1e-4
assert r['banks']['P2R27']['arm_summaries']['RERANK_H']['all5']==8 and r['banks']['P2R27']['arm_summaries']['RERANK']['all5']==4
assert r['banks']['P2R28']['arm_summaries']['RERANK_H']['all10']==9 and r['banks']['P2R28']['arm_summaries']['RERANK']['all10']==6
assert r['banks']['P2R24']['arm_summaries']['RERANK_H']['all10']==7
assert r['banks']['P2R28']['arm_summaries']['BASE']['all10']==11
# preflight hashes
pf=json.load(open('p2r29_preflight.json',encoding='utf-8'))['checks']['protected_hashes']
bad=[f for f,h in pf.items() if hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=h]
assert not bad,bad
mp=json.load(open('p2r29_manifest_pre.json',encoding='utf-8')); bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]; assert not bad,bad
rc=json.load(open('p2r29_report_check.json',encoding='utf-8')) if pathlib.Path('p2r29_report_check.json').exists() else None
out={'banks':3,'P2R24_all5':[1,3,3,4,3],'P2R24_all10':[5,5,7,6,6],'P2R27_all5':[3,4,8,3,3],'P2R27_all10':[7,8,10,7,9],'P2R28_all5':[3,2,4,3,2],'P2R28_all10':[11,6,9,10,10],'arms_order':['BASE','RERANK','RERANK_H','FUSE','FUSE_H'],'token_max':{b:r['banks'][b]['token'] for b in r['banks']},'stability_ok':True,'sources_unchanged':True,'report_scan_pass':(rc['scan_pass'] if rc else None)}
json.dump(out,open('p2r29_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
