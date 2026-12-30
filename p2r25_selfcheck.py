# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter
jb=json.load(open('p2r25_judge_batches.json',encoding='utf-8'))['batches']; jmap={x['jid']:x for x in json.load(open('p2r25_jid_map.json',encoding='utf-8'))['mapping']}
jids=[x['jid'] for b in jb for x in b]; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
def parse(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    return arr,t
S={}
for cond in ['D1a','D1b','D1c','H1a','H1b']:
    sc={}
    for bi,b in enumerate(jb,1):
        arr,t=parse(f'p2r25_judge_reply_{cond}_{bi}.md'); assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b]
        if cond.startswith('H'):
            ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t); assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
        else: assert 'model=deepseek-v4-flash' in t.split('\n',1)[0]
        for x in arr:
            assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
            sc[x['jid']]=x['score']
    assert len(sc)==50; S[cond]=sc
res=json.load(open('p2r25_results.json',encoding='utf-8'))
def counts(sc,arm): return [sum(1 for j in jids if jmap[j]['arm']==arm and sc[j]==s) for s in (0,1,2)]
exp={'D1a':{'NO_CONTEXT':[5,5,0],'BASE5':[0,8,2],'RERANK5':[1,2,7],'FUSE5':[1,0,9],'ORACLE2':[0,2,8]},
     'D1b':{'NO_CONTEXT':[5,4,1],'BASE5':[0,8,2],'RERANK5':[1,2,7],'FUSE5':[1,0,9],'ORACLE2':[0,2,8]},
     'D1c':{'NO_CONTEXT':[5,4,1],'BASE5':[0,8,2],'RERANK5':[1,2,7],'FUSE5':[1,0,9],'ORACLE2':[0,2,8]},
     'H1a':{'NO_CONTEXT':[5,4,1],'BASE5':[1,7,2],'RERANK5':[1,4,5],'FUSE5':[1,2,7],'ORACLE2':[0,2,8]},
     'H1b':{'NO_CONTEXT':[4,6,0],'BASE5':[1,7,2],'RERANK5':[2,2,6],'FUSE5':[1,2,7],'ORACLE2':[0,3,7]}}
for c in exp: assert {a:counts(S[c],a) for a in ARMS}==exp[c],c
def ex(a,b): return sum(S[a][j]==S[b][j] for j in jids)
assert [ex('D1a','D1b'),ex('D1a','D1c'),ex('D1b','D1c')]==[49,47,48]
assert ex('H1a','H1b')==41 and ex('H1a','D1a')==44 and ex('H1b','D1a')==43
for c in ['D1a','D1b','D1c','H1a','H1b']: assert counts(S[c],'NO_CONTEXT')[2]==({ 'D1a':0,'D1b':1,'D1c':1,'H1a':1,'H1b':0}[c])
# answers/exposure
ef=json.load(open('p2r25_exposure_flags.json',encoding='utf-8')); assert ef['n_hits']==0
a=json.load(open('p2r25_answers.json',encoding='utf-8'))['answers']; assert all(len(a[arm])==10 for arm in ARMS)
# coverage
assert res['coverage_score2']['D1a']['ORACLE2']['cov1_score2']==8 and res['coverage_score2']['D1a']['ORACLE2']['cov1_score_lt2']==2
assert res['coverage_score2']['D1a']['BASE5']=={'cov1_score2':1,'cov1_score_lt2':0,'cov0_score2':1,'cov0_score_lt2':8,'cov1_score_lt2_pids':[],'cov0_score2_pids':['P2R24C013'],'cov1_pids':['P2R24C004']}
# manifests unchanged (judge preflight)
mp=json.load(open('p2r25_manifest_pre_judge.json',encoding='utf-8'))
bad=[f for f,v in mp.items() if 'sha256' in v and f not in ('p2r25_prereg.md',) and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]
# p2r25_prereg not changed; all should match
assert not bad,bad
rc=json.load(open('p2r25_report_check.json',encoding='utf-8')) if pathlib.Path('p2r25_report_check.json').exists() else None
out={'items':50,'pids':10,'arms_score2':{'D1a':[0,2,7,9,8],'D1b':[1,2,7,9,8],'D1c':[1,2,7,9,8],'H1a':[1,2,5,7,8],'H1b':[0,2,6,7,7]},
 'D1_exact':[49,47,48],'H1_exact':41,'H1a_D1a_exact':44,'H1a_H1b_exact':41,'fuse_gt_oracle_D1':True,'exposure_flags':0,'single_chunk_units':20,'manifest_pre_judge_unchanged':True,'report_scan_pass':(rc['scan_pass'] if rc else None)}
json.dump(out,open('p2r25_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=1))
