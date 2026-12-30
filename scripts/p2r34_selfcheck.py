# -*- coding: utf-8 -*-
import json,hashlib,pathlib
r=json.load(open('p2r34_results.json',encoding='utf-8'))
for b,d in r['banks'].items():
    assert d['n_pids'] in (24,8,10,12,13)
    for a in ['BASE','BASE_nf','RERANK','RERANK_nf','FUSE','FUSE_nf']:
        assert sum(d['rows'][a][p]['all5'] for p in d['rows'][a])==d['arm_summaries'][a]['all5']
        assert sum(d['rows'][a][p]['all10'] for p in d['rows'][a])==d['arm_summaries'][a]['all10']
        if a.endswith('_nf'): assert d['arm_summaries'][a]['title_top5']==0
    c=d['controls']; assert c['base_id_equal'] and c['rerank_order_equal'] and c['fuse_equal_or_top'] and c['maxdiff_frozen_scores']==0.0 and c['stability_maxdiff']<=1e-4 and c['stability_top5_mismatch']==[] and c['token_gt512']==0
dirs=r['bank_level_directions']
assert dirs['BASE->BASE_nf|all5']['improved_banks']==4 and dirs['BASE->BASE_nf|all5']['worse_banks']==0
assert dirs['RERANK->RERANK_nf|all5']['improved_banks']==3 and dirs['RERANK->RERANK_nf|all5']['worse_banks']==0
assert dirs['FUSE->FUSE_nf|all5']['worse_banks']==1
assert r['banks']['P2R13']['arm_summaries']['BASE']['all5']==6 and r['banks']['P2R13']['arm_summaries']['BASE_nf']['all5']==8
mp=json.load(open('p2r34_manifest_pre.json',encoding='utf-8')); bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]; assert not bad,bad
rc=json.load(open('p2r34_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
out={'banks':5,'queries':67,'BASE_to_BASE_nf_all5':{'per_bank':dirs['BASE->BASE_nf|all5']['per_bank'],'up':4,'tie':1,'down':0},'RERANK_to_RERANK_nf_all5':{'per_bank':dirs['RERANK->RERANK_nf|all5']['per_bank'],'up':3,'tie':2,'down':0},'FUSE_to_FUSE_nf_all5':{'per_bank':dirs['FUSE->FUSE_nf|all5']['per_bank'],'up':2,'tie':2,'down':1},'controls_all_pass':True,'title_top5_nf_zero':True,'manifest_unchanged':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r34_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
