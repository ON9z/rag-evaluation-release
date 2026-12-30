# -*- coding: utf-8 -*-
import json,hashlib,pathlib
from definitions_v3 import N
gold=json.load(open('p2r27_gold_units.json',encoding='utf-8')); pids=gold['pids']; raw=json.load(open('p2r27_retrieval_raw.json',encoding='utf-8'))['per_query']; res=json.load(open('p2r27_results.json',encoding='utf-8'))
pairs={x['pair_id']:x for x in json.load(open('p2r27_pairs20.json',encoding='utf-8'))}
ans=json.load(open('p2r27_author_answers.json',encoding='utf-8'))['answers']; aud=json.load(open('p2r27_audit_answers.json',encoding='utf-8'))['answers']
gate=json.load(open('p2r27_deterministic_gate.json',encoding='utf-8'))
assert gate['summary']=={'pass':12,'excluded_unusable':4,'excluded_deterministic':4}
assert sum(1 for x in aud.values() if x['verdict']=='PASS')==12 and len(pids)==12
for p in pids:
 for lab,doc,quote in [('A',pairs[p]['A_doc'],ans[p]['quote1']),('B',pairs[p]['B_doc'],ans[p]['quote2'])]:
  hits=[u for u in gold['units'] if u['pid']==p and u['label']==lab][0]['acceptable']
  assert len(hits)>=1 and N(quote) in N(pairs[p]['A_text' if lab=='A' else 'B_text'])
units={p:[] for p in pids}
for u in gold['units']: units[u['pid']].append(set(u['acceptable']))
def all5(arm,p):
 ids=raw[p]['BASE'] if arm=='BASE' else (raw[p]['RERANK'] if arm=='RERANK' else raw[p]['FUSE'])
 return int(all(bool(set(ids[:5])&s) for s in units[p]))
for arm in ['BASE','RERANK','FUSE']:
 assert sum(all5(arm,p) for p in pids)==res['arm_summaries'][arm]['all5']
assert [res['arm_summaries'][a]['all5'] for a in ['BASE','RERANK','FUSE']]==[3,4,3]
assert [res['arm_summaries'][a]['all10'] for a in ['BASE','RERANK','FUSE']]==[7,8,7]
assert res['contrasts']['BASE_to_RERANK']['improved_n']==1 and res['contrasts']['RERANK_to_FUSE']['worse_n']==1
assert res['contrasts']['BASE_to_FUSE']['improved_n']==0 and res['contrasts']['BASE_to_FUSE']['worse_n']==0
qen=json.load(open('p2r27_queries_en.json',encoding='utf-8')); assert len(qen)==12 and all(not x['qa']['cjk_hits'] for x in qen)
log=json.load(open('p2r27_author_run_log.json',encoding='utf-8')); assert len(log)==5 and all(len(x['attempts'])==1 and x['attempts'][0]['valid'] for x in log)
alog=json.load(open('p2r27_audit_run_log.json',encoding='utf-8')); assert all(len(x['attempts'])==1 and x['attempts'][0]['valid'] for x in alog)
for mf in ['p2r27_manifest_pre_author.json','p2r27_manifest_pre_audit.json','p2r27_manifest_pre_translation.json','p2r27_manifest_pre_retrieval.json']:
 mp=json.load(open(mf,encoding='utf-8')); bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]; assert not bad,(mf,bad)
rc=json.load(open('p2r27_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
out={'pairs_total':20,'usable_true':16,'det_pass':12,'audit_pass':12,'eligible':12,'units':24,'multi_units':4,'single_chunk_units':20,'all5':{'BASE':3,'RERANK':4,'FUSE':3},'all10':{'BASE':7,'RERANK':8,'FUSE':7},'micro5':{'BASE':58.33,'RERANK':58.33,'FUSE':58.33},'contrasts':{'BASE_to_RERANK':[1,11,0],'BASE_to_FUSE':[0,12,0],'RERANK_to_FUSE':[0,11,1]},'author_log_ok':True,'audit_log_ok':True,'manifests_unchanged':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r27_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
