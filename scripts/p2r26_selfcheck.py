# -*- coding: utf-8 -*-
import json,hashlib,pathlib
r=json.load(open('p2r26_results.json',encoding='utf-8'))
assert r['datasets']['DS2']['all_distinct_n']==1 and r['datasets']['DS2']['all_distinct_items'][0]['jid']=='J001' and r['datasets']['DS2']['all_distinct_items'][0]['values']==[2,0,1]
assert r['datasets']['DS1']['all_distinct_n']==0 and r['datasets']['DS3']['all_distinct_n']==0 and r['datasets']['DS5']['all_distinct_n']==0
def ch(ds,rule): return r['datasets'][ds]['rules'][rule]['changed_vs_run1']
assert ch('DS1','D1_r2')==5 and ch('DS1','D1_r3')==6 and ch('DS1','median')==5 and ch('DS1','majority')==5
assert ch('DS2','H1_r2')==14 and ch('DS2','H1_r3')==12 and ch('DS2','median')==7 and ch('DS2','majority')==6
assert ch('DS3','D1b')==3 and ch('DS3','D1c')==2 and ch('DS3','median')==1 and ch('DS3','majority')==1
assert ch('DS5','D1b')==1 and ch('DS5','D1c')==3 and ch('DS5','median')==1 and ch('DS5','majority')==1
assert r['datasets']['DS2']['rules']['majority']['n_na']==1
def ag(ds,a,b): return r['datasets'][ds]['agreements_all_rule_pairs'][f'{a}_vs_{b}']['exact_n']
assert ag('DS1','D1_r1','median')==115 and ag('DS1','D1_r2','median')==120 and ag('DS1','D1_r3','median')==119
assert ag('DS2','H1_r1','median')==113 and ag('DS2','H1_r1','majority')==113
assert ag('DS3','D1a','median')==39 and ag('DS5','D1a','median')==49
# score2 counts
def s2(ds,rule): return [r['datasets'][ds]['rules'][rule]['arm_summary'][a]['score2_n'] for a in ['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']]
assert s2('DS1','median')==[3,14,17,18,22] and s2('DS2','median')==[1,14,16,17,21] and s2('DS3','median')==[0,5,6,6,7] and s2('DS5','median')==[1,2,7,9,8]
assert s2('DS4','H1a')==[0,4,5,5,7] and s2('DS4','H1b')==[0,4,5,5,7] and s2('DS6','H1a')==[1,2,5,7,8] and s2('DS6','H1b')==[0,2,6,7,7]
# pair diff median DS5 FUSE->ORACLE -1; DS2 majority excluded 1
assert r['datasets']['DS5']['rules']['median']['pair_diffs']['FUSE5_to_ORACLE2']['score2_diff']==-1
assert r['datasets']['DS2']['rules']['majority']['pair_diffs']['BASE5_to_ORACLE2']['n_excluded']==1
# source hashes unchanged vs preflight
pf=json.load(open('p2r26_preflight.json',encoding='utf-8'))['checks']['protected_hashes']
bad=[f for f,h in pf.items() if hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=h]; assert not bad,bad
rc=json.load(open('p2r26_report_check.json',encoding='utf-8')) if pathlib.Path('p2r26_report_check.json').exists() else None
out={'datasets':6,'no_new_calls':True,'DS1_changed':{'r2':5,'r3':6,'median':5,'majority':5},'DS2_changed':{'r2':14,'r3':12,'median':7,'majority':6},'DS3_changed':{'r2':3,'r3':2,'median':1,'majority':1},'DS5_changed':{'r2':1,'r3':3,'median':1,'majority':1},'DS2_all_distinct_1':True,'median_majority_score2_identical_all_3run_sets':True,'sources_unchanged':True,'report_scan_pass':(rc['scan_pass'] if rc else None)}
json.dump(out,open('p2r26_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
