# -*- coding: utf-8 -*-
import json,hashlib,pathlib,sqlite3,unicodedata
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
from definitions_v3 import N as N3
docs=json.load(open('p2r28_corpus_docs.json',encoding='utf-8')); assert docs['meta']['selected']==150 and docs['meta']['raw_entries']==200 and docs['meta']['loss']['dup_within']==33 and docs['meta']['old_pool']['ids']==949
pairs=json.load(open('p2r28_pairs20.json',encoding='utf-8')); assert len(pairs)==20 and len({d for p in pairs for d in (p['A_doc'],p['B_doc'])})==40
selids={d['doc_id'] for d in docs['docs']}
assert all(p['A_doc'] in selids and p['B_doc'] in selids for p in pairs)
con=sqlite3.connect('rag_p2r28_corpus_bge.db'); rows=con.execute('select id,doc_id from chunks').fetchall(); con.close(); assert len(rows)==760
raw=json.load(open('p2r28_retrieval_raw.json',encoding='utf-8'))['per_query']; gold=json.load(open('p2r28_gold_units.json',encoding='utf-8')); pids=gold['pids']; res=json.load(open('p2r28_results.json',encoding='utf-8'))
assert len(pids)==13 and len(gold['units'])==26
ans=json.load(open('p2r28_author_answers.json',encoding='utf-8'))['answers']; aud=json.load(open('p2r28_audit_answers.json',encoding='utf-8'))['answers']; gate=json.load(open('p2r28_deterministic_gate.json',encoding='utf-8'))
assert gate['summary']=={'pass':13,'excluded_unusable':7,'excluded_deterministic':0}
assert sum(1 for x in aud.values() if x['verdict']=='PASS')==13
for u in gold['units']:
    assert len(u['acceptable'])>=1 and N(u['quote']) in N(pairs[[p['pair_id'] for p in pairs].index(u['pid'])]['A_text' if u['label']=='A' else 'B_text'])
units={p:[] for p in pids}
for u in gold['units']: units[u['pid']].append(set(u['acceptable']))
def allk(arm,p,k):
    ids=raw[p]['BASE'] if arm=='BASE' else (raw[p]['RERANK'] if arm=='RERANK' else raw[p]['FUSE'])
    return int(all(bool(set(ids[:k])&s) for s in units[p]))
for arm in ['BASE','RERANK','FUSE']:
    assert sum(allk(arm,p,5) for p in pids)==res['arm_summaries'][arm]['all5']
    assert sum(allk(arm,p,10) for p in pids)==res['arm_summaries'][arm]['all10']
assert [res['arm_summaries'][a]['all5'] for a in ['BASE','RERANK','FUSE']]==[3,2,3]
assert [res['arm_summaries'][a]['all10'] for a in ['BASE','RERANK','FUSE']]==[11,6,10]
assert res['contrasts']['BASE_to_RERANK']['improved_n']==1 and res['contrasts']['BASE_to_RERANK']['worse_n']==2
assert res['contrasts']['RERANK_to_FUSE']['improved_n']==1 and res['contrasts']['RERANK_to_FUSE']['worse_n']==0
q=json.load(open('p2r28_queries_en.json',encoding='utf-8')); assert len(q)==13 and all(not x['qa']['cjk_hits'] for x in q)
log=json.load(open('p2r28_author_run_log.json',encoding='utf-8')); assert len(log)==5 and all(len(x['attempts'])==1 and x['attempts'][0]['valid'] for x in log)
alog=json.load(open('p2r28_audit_run_log.json',encoding='utf-8')); assert all(len(x['attempts'])==1 and x['attempts'][0]['valid'] for x in alog)
for mf in ['p2r28_manifest_pre_author.json','p2r28_manifest_pre_retrieval.json']:
    mp=json.load(open(mf,encoding='utf-8')); bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]; assert not bad,(mf,bad)
rc=json.load(open('p2r28_report_check.json',encoding='utf-8')) if pathlib.Path('p2r28_report_check.json').exists() else None
out={'corpus_docs':150,'chunks':760,'raw_entries':200,'dup_within':33,'pairs':20,'usable_true':13,'det_pass':13,'audit_pass':13,'eligible':13,'units':26,'all5':{'BASE':3,'RERANK':2,'FUSE':3},'all10':{'BASE':11,'RERANK':6,'FUSE':10},'micro5':{'BASE':53.85,'RERANK':50.0,'FUSE':53.85},'contrasts':{'BASE_to_RERANK':[1,10,2],'BASE_to_FUSE':[2,9,2],'RERANK_to_FUSE':[1,12,0]},'manifest_unchanged':True,'report_scan_pass':(rc['scan_pass'] if rc else None)}
json.dump(out,open('p2r28_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(json.dumps(out,ensure_ascii=False,indent=1))
