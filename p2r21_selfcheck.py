# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))['batches']
jmap={}
for b in jb:
    for x in b: jmap[x['jid']]={'pid':x['pid'],'arm':x['arm']}
jids=[x['jid'] for b in jb for x in b]
def parse(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    return arr,t
H0={j:json.load(open('p2r17c_judge_results.json',encoding='utf-8'))['records'][j]['score'] for j in jids}
S={}
for cond in ['D0','D2','D1','H1']:
    S[cond]={}
    for bi,b in enumerate(jb,1):
        arr,t=parse(f'p2r21_judge_reply_{cond}_{bi}.md')
        assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b]
        if cond=='H1':
            ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t); assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
        else: assert 'model=deepseek-v4-flash' in t.split('\n',1)[0]
        for x in arr:
            assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
            S[cond][x['jid']]=x['score']
for c in S: assert len(S[c])==120
C={'H0':H0,'H1':S['H1'],'D0':S['D0'],'D2':S['D2'],'D1':S['D1']}
res=json.load(open('p2r21_results.json',encoding='utf-8'))
def ex(a,b): return sum(C[a][j]==C[b][j] for j in jids)
assert ex('H1','D1')==109==res['agreements']['H1_vs_D1']['exact_n']
assert ex('H0','D0')==91==res['agreements']['H0_vs_D0']['exact_n']
assert ex('D2','D1')==111==res['agreements']['D2_vs_D1']['exact_n']
def tr(a,b):
    return (sum(C[b][j]>C[a][j] for j in jids),sum(C[b][j]==C[a][j] for j in jids),sum(C[b][j]<C[a][j] for j in jids))
assert tr('H0','H1')==(15,101,4)==tuple(res['transitions']['H0_to_H1'][k] for k in ['improved_n','same_n','worse_n'])
assert tr('D0','D2')==(26,92,2)==tuple(res['transitions']['D0_to_D2'][k] for k in ['improved_n','same_n','worse_n'])
assert tr('D2','D1')==(4,111,5)==tuple(res['transitions']['D2_to_D1'][k] for k in ['improved_n','same_n','worse_n'])
assert tr('D0','D1')==(26,91,3)==tuple(res['transitions']['D0_to_D1'][k] for k in ['improved_n','same_n','worse_n'])
for c,exp in [('H1',{'NO_CONTEXT':0,'BASE5':13,'RERANK5':16,'FUSE5':18,'ORACLE2':21}),('D1',{'NO_CONTEXT':3,'BASE5':14,'RERANK5':17,'FUSE5':18,'ORACLE2':20}),('D2',{'NO_CONTEXT':4,'BASE5':15,'RERANK5':18,'FUSE5':18,'ORACLE2':22})]:
    got={a:sum(1 for j in jids if jmap[j]['arm']==a and C[c][j]==2) for a in exp}
    assert got==exp,(c,got)
assert sum(1 for j in jids if jmap[j]['arm']=='ORACLE2' and C['H1'][j]<2)==3
assert res['coverage_score2']['H1']['ORACLE2']['cov1_score_lt2']==3
# prompt manifest_pre unchanged
mp=json.load(open('p2r21_manifest_pre.json',encoding='utf-8'))
bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]
assert not bad,bad
pf=json.load(open('p2r21_preflight.json',encoding='utf-8'))['checks']['protected_hashes']
badp=[f for f,h in pf.items() if hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=h]
assert not badp,badp
for f in ['p2r21_deepseek_run_log.json','p2r21_hy41_run_log.json']:
    log=json.load(open(f,encoding='utf-8'))
    assert all(len(r['attempts'])==1 and r['attempts'][0]['valid'] for r in log),f
rc=json.load(open('p2r21_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>=4
out={'items':120,'conditions_checked':['D0','D2','D1','H1'],'H1_vs_D1_exact':ex('H1','D1'),'H0_vs_D0_exact':ex('H0','D0'),'D2_vs_D1_exact':ex('D2','D1'),'H0_to_H1':[15,101,4],'D0_to_D2':[26,92,2],'D2_to_D1':[4,111,5],'D0_to_D1':[26,91,3],'H1_ORACLE2_score2':21,'D1_ORACLE2_score2':20,'D2_ORACLE2_score2':22,'H1_cov1_lt2_ORACLE2':3,'prompts_unchanged':True,'logs_all_attempt1_valid':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r21_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=1))
