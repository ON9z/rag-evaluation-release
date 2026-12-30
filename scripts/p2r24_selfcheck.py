# -*- coding: utf-8 -*-
import json,hashlib,pathlib,sqlite3,unicodedata
from definitions_v3 import N
pairs={x['pair_id']:x for x in json.load(open('p2r24_pairs16.json',encoding='utf-8'))}
ans=json.load(open('p2r24_author_answers.json',encoding='utf-8'))['answers']; aud=json.load(open('p2r24_audit_answers.json',encoding='utf-8'))['answers']
gate=json.load(open('p2r24_deterministic_gate.json',encoding='utf-8')); res=json.load(open('p2r24_results.json',encoding='utf-8'))
raw=json.load(open('p2r24_retrieval_raw.json',encoding='utf-8'))['per_query']; gold=json.load(open('p2r24_gold_units.json',encoding='utf-8'))
pids=gold['pids']; assert len(pids)==10
assert gate['summary']=={'pass':10,'excluded_unusable':6,'excluded_deterministic':0}
assert sum(1 for x in aud.values() if x['verdict']=='PASS')==10
for u in gold['units']:
    assert len(u['acceptable'])==1 and N(u['quote']) in N(pairs[u['pid']]['A_text' if u['label']=='A' else 'B_text'])
# recompute all5 from raw
units={p:[] for p in pids}
for u in gold['units']: units[u['pid']].append(set(u['acceptable']))
def all5(arm,p):
    ids=raw[p]['BASE'] if arm=='BASE' else (raw[p]['RERANK'] if arm=='RERANK' else raw[p]['FUSE'])
    return int(all(bool(set(ids[:5])&s) for s in units[p]))
for arm in ['BASE','RERANK','FUSE']:
    got=sum(all5(arm,p) for p in pids); assert got==res['arm_summaries'][arm]['all5'],(arm,got)
assert [res['arm_summaries'][a]['all5'] for a in ['BASE','RERANK','FUSE']]==[1,3,4]
assert res['arm_summaries']['BASE']['all10']==5 and res['arm_summaries']['RERANK']['all10']==5 and res['arm_summaries']['FUSE']['all10']==6
assert res['contrasts']['BASE_to_FUSE']['improved_n']==3 and res['contrasts']['RERANK_to_FUSE']['improved_n']==1
# translation qa
qen=json.load(open('p2r24_queries_en.json',encoding='utf-8')); assert len(qen)==10 and all(not x['qa']['cjk_hits'] for x in qen)
# author log: batch1 retry, others first
log=json.load(open('p2r24_author_run_log.json',encoding='utf-8')); assert [len(x['attempts']) for x in log]==[2,1,1,1]
assert all(x['attempts'][-1]['valid'] for x in log)
assert all(x['attempts'][0]['valid'] for x in log[1:])
# audit log all first valid
alog=json.load(open('p2r24_audit_run_log.json',encoding='utf-8')); assert all(len(x['attempts'])==1 and x['attempts'][0]['valid'] for x in alog)
# manifests unchanged
for mf in ['p2r24_manifest_pre_author.json','p2r24_manifest_pre_audit.json','p2r24_manifest_pre_translation.json','p2r24_manifest_pre_retrieval.json']:
    mp=json.load(open(mf,encoding='utf-8'))
    bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]
    assert not bad,(mf,bad)
rc=json.load(open('p2r24_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
out={'pairs_total':16,'usable_true':10,'deterministic_pass':10,'audit_pass':10,'eligible':10,'units':20,'single_chunk_units':20,'all5':{'BASE':1,'RERANK':3,'FUSE':4},'all10':{'BASE':5,'RERANK':5,'FUSE':6},'micro5':{'BASE':45.0,'RERANK':60.0,'FUSE':60.0},'contrasts_improved':{'BASE_to_RERANK':2,'BASE_to_FUSE':3,'RERANK_to_FUSE':1},'author_log_attempts':[2,1,1,1],'audit_log_ok':True,'manifests_unchanged':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r24_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=1))
