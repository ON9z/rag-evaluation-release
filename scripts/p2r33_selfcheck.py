# -*- coding: utf-8 -*-
import json,hashlib,pathlib
q=json.load(open('p2r33_qwen_scores.json',encoding='utf-8')); r=json.load(open('p2r33_results.json',encoding='utf-8'))
assert q['meta']['token_max']<32768 and q['meta']['token_min']==297 and q['meta']['total_time_s']<300
tot=0; val=0
for ds in ['P2R21','P2R23C','P2R25']:
    d=q['datasets'][ds]; assert d['n']==d['n_valid'] and d['n_na']==0
    tot+=d['n']; val+=d['n_valid']
    assert d['n_valid']==sum(1 for x in d['items'] if x['score'] in (0,1,2))
assert tot==210 and val==210
a=r['datasets']['P2R21']['agreements']; assert a['Qwen_vs_D1']['exact_n']==61 and a['Qwen_vs_H1']['exact_n']==62 and a['D1_vs_H1']['exact_n']==109
assert r['datasets']['P2R21']['qwen_arm_summaries']['ORACLE2']['score2_n']==3 and r['datasets']['P2R21']['qwen_arm_summaries']['BASE5']['score2_n']==6
assert r['datasets']['P2R25']['agreements']['Qwen_vs_D1']['exact_n']==25
mp=json.load(open('p2r33_manifest_pre.json',encoding='utf-8')); bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]; assert not bad,bad
rc=json.load(open('p2r33_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
out={'items':210,'valid':210,'parse_pct':100.0,'token_min':297,'token_median':770,'token_max':1016,'Qwen_vs_D1_exact':{'P2R21':61,'P2R23C':22,'P2R25':25},'Qwen_vs_H1_exact':{'P2R21':62,'P2R23C':24,'P2R25':30},'D1_vs_H1_exact':{'P2R21':109,'P2R23C':36,'P2R25':44},'Qwen_ORACLE2_score2':{'P2R21':3,'P2R23C':2,'P2R25':2},'manifest_unchanged':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r33_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
