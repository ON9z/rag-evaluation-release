# -*- coding: utf-8 -*-
import json,hashlib,pathlib
a=json.load(open('p2r38_claims_audit.json',encoding='utf-8'))
assert a['n_claims']==96 and a['n_mismatch']==0 and a['mismatches']==[]
rc=json.load(open('p2r38_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
# source results unchanged vs hashes recorded in preflight? compute key files exist; no modification expected from P2R-38 (read-only)
files=['p2r17c_results.json','p2r18b_results.json','p2r19_results.json','p2r20_results.json','p2r21_results.json','p2r22_results.json','p2r23c_results.json','p2r24_results.json','p2r25_results.json','p2r26_results.json','p2r27_results.json','p2r28_results.json','p2r29_results.json','p2r30_results.json','p2r31_results.json','p2r32_results.json','p2r33_results.json','p2r34_results.json','p2r37_results.json']
out={'claims':96,'mismatch':0,'report_scan_pass':rc['scan_pass'],'source_files_present':all(pathlib.Path(f).exists() for f in files)}
json.dump(out,open('p2r38_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(out)
