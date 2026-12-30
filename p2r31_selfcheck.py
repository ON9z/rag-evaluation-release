# -*- coding: utf-8 -*-
import json,hashlib,pathlib
r=json.load(open('p2r31_results.json',encoding='utf-8'))
assert r['meta']['n']==9 and r['pos_control_p2r28_first']==True
rows=r['rows']
for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']:
    assert sum(rows[a][p]['all5'] for p in rows[a])==r['arm_summaries'][a]['all5']
    assert sum(rows[a][p]['all10'] for p in rows[a])==r['arm_summaries'][a]['all10']
assert [r['arm_summaries'][a]['all5'] for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']]==[5,5,6,5,6]
assert [r['arm_summaries'][a]['all10'] for a in ['BASE','RERANK','RERANK_H','FUSE','FUSE_H']]==[7,9,9,8,7]
assert r['contrasts_all10']['RERANK_to_RERANK_H']['improved_n']==0 and r['contrasts_all10']['RERANK_to_RERANK_H']['same_n']==9 and r['contrasts_all10']['RERANK_to_RERANK_H']['worse_n']==0
assert r['contrasts_all5']['RERANK_to_RERANK_H']['improved_n']==2 and r['contrasts_all5']['RERANK_to_RERANK_H']['worse_n']==1
assert r['token']['body_gt512']==0 and r['token']['h_gt512']==0 and r['stability']['top5mis_body']==[] and r['stability']['top5mis_h']==[]
mp=json.load(open('p2r31_manifest_pre_retrieval.json',encoding='utf-8'))
bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]; assert not bad,bad
ast=json.load(open('p2r31_audit_answers.json',encoding='utf-8'))['answers']; assert sum(1 for x in ast.values() if x['verdict']=='PASS')==9
gate=json.load(open('p2r31_deterministic_gate.json',encoding='utf-8')); assert gate['summary']=={'pass':9,'excluded_unusable':11,'excluded_deterministic':0}
q=json.load(open('p2r31_queries_en.json',encoding='utf-8')); assert len(q)==9 and all(not x['qa']['cjk_hits'] for x in q)
rc=json.load(open('p2r31_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
out={'corpus_docs':150,'chunks':744,'raw_entries':400,'dup_within':49,'old_id':29,'pairs':20,'usable_true':9,'det_pass':9,'audit_pass':9,'eligible':9,'units':18,'all5':{'BASE':5,'RERANK':5,'RERANK_H':6,'FUSE':5,'FUSE_H':6},'all10':{'BASE':7,'RERANK':9,'RERANK_H':9,'FUSE':8,'FUSE_H':7},'primary_all10_RERANK_to_H':[0,9,0],'secondary_all5_RERANK_to_H':[2,6,1],'token':r['token'],'positive_control_p2r28':True,'stability_ok':True,'manifest_unchanged':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r31_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
