# -*- coding: utf-8 -*-
import json,hashlib,unicodedata,sqlite3
from collections import defaultdict
from definitions_v3 import N
raw=json.load(open('p2r16_retrieval_raw.json',encoding='utf-8'))
gold=json.load(open('p2r16_gold_units.json',encoding='utf-8'))
res=json.load(open('p2r16_results.json',encoding='utf-8'))
rc=json.load(open('p2r16_report_check.json',encoding='utf-8'))
val={x['pid']:x for x in json.load(open('p2r10_pilot_validation.json',encoding='utf-8'))['valid']}
aud=json.load(open('p2r10_semantic_audit_results.json',encoding='utf-8'))
bank={x['pid']:x for x in json.load(open('p2r10_bank.json',encoding='utf-8'))}
pids=gold['pids']; assert pids==sorted(set(aud['gate']['clean_ids'])-set(bank)) and len(pids)==8
# gold cross-check
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); chunks={cid-1:(doc,txt) for cid,doc,txt in con.execute('select id,doc_id,text from chunks')}; con.close()
units=defaultdict(dict); ok0=0; ok1=0
for u in gold['units']:
    q=val[u['pid']]
    assert u['doc_id']==(q['A_doc'] if u['label']=='A' else q['B_doc']) and u['quote']==(q['quote1'] if u['label']=='A' else q['quote2'])
    acc=sorted(c for c,(d,t) in chunks.items() if d==u['doc_id'] and N(u['quote']) in N(t))
    stored=sorted(int(x) for x in (q['acc1'] if u['label']=='A' else q['acc2']))
    assert acc==stored==sorted(u['acceptable']) and acc
    acc1=sorted(c+1 for c,(d,t) in chunks.items() if d==u['doc_id'] and N(u['quote']) in N(t))
    assert acc1!=stored
    ok0+=1
assert ok0==16
assert gold['multi_acceptable_units']==['HQ35-A','HQ40-A'] and gold['bank_doc_overlap']==['arxiv:2509.14297']
chunk632=[u['pid']+'-'+u['label'] for u in gold['units'] if 632 in u['acceptable']]; assert chunk632==['HQ34-B'], chunk632
assert gold['topics']=={'11':1,'12':2,'14':1,'16':1,'17':2,'20':1}
for u in gold['units']: units[u['pid']][u['label']]=set(u['acceptable'])
def allk(ids,p,k):
    t=set(ids[:k]); return int(all(bool(t&units[p][l]) for l in ('A','B')))
def vals(arm,k):
    key={'BASE':'BASE','RERANK':'RERANK','FUSE':'FUSE'}[arm]
    return [allk(raw['per_query'][p][key],p,k) for p in pids]
def st(a,b): return {'delta':sum(x-y for x,y in zip(a,b)),'b':sum(1 for x,y in zip(a,b) if x==1 and y==0),'c':sum(1 for x,y in zip(a,b) if x==0 and y==1),'tie':sum(1 for x,y in zip(a,b) if x==y)}
chk={'F1_all5':st(vals('FUSE',5),vals('BASE',5)),'F1_all10':st(vals('FUSE',10),vals('BASE',10)),
     'F2_all5':st(vals('FUSE',5),vals('RERANK',5)),'F2_all10':st(vals('FUSE',10),vals('RERANK',10)),
     'arm_all5':{a:sum(vals(a,5)) for a in ['BASE','RERANK','FUSE']},'arm_all10':{a:sum(vals(a,10)) for a in ['BASE','RERANK','FUSE']}}
assert chk=={'F1_all5':{'delta':1,'b':2,'c':1,'tie':5},'F1_all10':{'delta':2,'b':2,'c':0,'tie':6},'F2_all5':{'delta':-1,'b':0,'c':1,'tie':7},'F2_all10':{'delta':1,'b':1,'c':0,'tie':7},'arm_all5':{'BASE':3,'RERANK':5,'FUSE':4},'arm_all10':{'BASE':6,'RERANK':7,'FUSE':8}}
for p in pids:
    for k in ['BASE','RERANK','FUSE']:
        assert len(raw['per_query'][p][k])==100 and len(set(raw['per_query'][p][k]))==100
    assert set(raw['per_query'][p]['BASE'])==set(raw['per_query'][p]['RERANK'])==set(raw['per_query'][p]['FUSE'])
# translation audit all pass
a=json.load(open('p2r16_audit_results.json',encoding='utf-8')); assert a['parsed']==8 and len(a['items'])==8
for x in a['items']:
    assert x['fidelity_ok'] and x['entities_ok'] and x['negation_ok'] and x['numbers_ok'] and x['operator_relation_ok'] and not x['semantic_inversion'] and x['no_added_answer'] and x['no_expansion'] and not x['critical_error']
# token/repeat/tie
ts=raw['preflight']['token_stats']; assert ts['n_pairs']==800 and ts['n_gt512']==0 and ts['unique_chunks']==532 and ts['unique_chunks_gt512']==0
assert raw['preflight']['all_max_abs_score_diff_repeat_shuffled']<=1e-4 and raw['preflight']['top5_mismatch_repeat']==[]
# protected hashes vs current known
exp={'p2r10_pilot_validation.json':None,'p2r10_semantic_audit_results.json':None,'p2r10_bank.json':'310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87',
     'rag_p2_arxiv_ext_bge_b.db':'eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f'}
sha_ok={k:(hashlib.sha256(open(k,'rb').read()).hexdigest()==v if v else True) for k,v in exp.items()}
assert all(sha_ok.values()); assert raw['meta']['protected_sha_before']==raw['meta']['protected_sha_after']
# hand fixture
def rrf(lists,k=60,depth=100):
    sc={}
    for lst in lists:
        for rank,idx in enumerate(lst,1): sc[idx]=sc.get(idx,0.0)+1.0/(k+rank)
    return [i for i,_ in sorted(sc.items(),key=lambda x:(-x[1],x[0]))[:depth]]
assert rrf([[1,2,3,4],[2,1,4,3]],60,100)==[1,2,3,4]
# constant-score tie negative control (post-run fix per Worker26)
sh=raw['per_query']['HQ32']['BASE'][::-1]
good=[x for x,_ in sorted(zip(sh,[0.0]*100),key=lambda z:(-z[1],z[0]))]
bad=[x for x,_ in sorted(zip(sh,[0.0]*100),key=lambda z:(-z[1],))]
assert good==sorted(sh) and bad==sh and good!=bad
assert rc['scan_pass'] is True and len(rc['injection_hits'])>0
out={'checks':chk,'gold_16_16':ok0,'chunk632_units':chunk632,'token_check':ts,'protected_ok':all(sha_ok.values()),'report_scan_pass':rc['scan_pass'],'translation_audit_pass':8,'constant_tie_negative_control':True,
     'notes':['n=8 held-out query checkpoint; same corpus/author; 1 doc/1 chunk overlap; 5/8 topic overlap; 7/8 author batch 5; non-blind; no p/bootstrap/CI/topic inference; confirmatory_supported=0']}
json.dump(out,open('p2r16_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({'checks':chk,'gold_16_16':ok0,'protected_ok':all(sha_ok.values()),'report_scan_pass':rc['scan_pass']},ensure_ascii=False,indent=2))
