# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))['batches']
jids=[x['jid'] for b in jb for x in b]; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
jmap={}
for b in jb:
    for x in b: jmap[x['jid']]={'pid':x['pid'],'arm':x['arm']}
def parse(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    return arr,t
RUNS={}
for cond,pat in [('D1',['p2r21_judge_reply_D1_{bi}.md','p2r22_judge_reply_D1b_{bi}.md','p2r22_judge_reply_D1c_{bi}.md']),
                 ('D2',['p2r21_judge_reply_D2_{bi}.md','p2r22_judge_reply_D2b_{bi}.md','p2r22_judge_reply_D2c_{bi}.md']),
                 ('H1',['p2r21_judge_reply_H1_{bi}.md','p2r22_judge_reply_H1b_{bi}.md','p2r22_judge_reply_H1c_{bi}.md'])]:
    RUNS[cond]=[]
    for p in pat:
        sc={}
        for bi,b in enumerate(jb,1):
            arr,t=parse(p.format(bi=bi)); assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b]
            if cond=='H1':
                ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t); assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
            else: assert 'model=deepseek-v4-flash' in t.split('\n',1)[0]
            for x in arr:
                assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
                sc[x['jid']]=x['score']
        assert len(sc)==120; RUNS[cond].append(sc)
def ex(a,b): return sum(a[j]==b[j] for j in jids)
res=json.load(open('p2r22_results.json',encoding='utf-8'))
assert [ex(RUNS['D1'][x],RUNS['D1'][y]) for x,y in [(0,1),(0,2),(1,2)]]==[115,114,119]
assert [ex(RUNS['D2'][x],RUNS['D2'][y]) for x,y in [(0,1),(0,2),(1,2)]]==[115,114,117]
assert [ex(RUNS['H1'][x],RUNS['H1'][y]) for x,y in [(0,1),(0,2),(1,2)]]==[106,108,107]
assert [ex(RUNS['D2'][x],RUNS['D1'][y]) for x in range(3) for y in range(3)]==[111,114,115,112,113,112,113,112,111]
assert [ex(RUNS['H1'][x],RUNS['D1'][y]) for x in range(3) for y in range(3)]==[109,108,107,107,112,111,102,105,104]
assert [p['exact_n'] for p in res['within_condition']['D1']['pairs']]==[115,114,119]
assert [p['exact_n'] for p in res['within_condition']['D2']['pairs']]==[115,114,117]
assert [p['exact_n'] for p in res['within_condition']['H1']['pairs']]==[106,108,107]
assert res['comparison']['D2_vs_D1']['rule_applied']=='mixed' and res['comparison']['H1_vs_D1']['rule_applied']=='mixed'
def counts(sc,arm): return sum(1 for j in jids if jmap[j]['arm']==arm and sc[j]==2)
assert [[counts(RUNS['H1'][k],a) for a in ARMS] for k in range(3)]==[[0,13,16,18,21],[3,15,15,16,21],[1,12,14,17,21]]
assert [[counts(RUNS['D1'][k],a) for a in ARMS] for k in range(3)]==[[3,14,17,18,20],[3,14,17,18,22],[3,14,18,18,22]]
assert res['arm_diffs_by_run']['H1']['signs']['FUSE5_minus_RERANK5']['values']==[2,1,3]
assert res['arm_diffs_by_run']['D1']['signs']['FUSE5_minus_RERANK5']['values']==[1,1,0]
assert res['lexical_anchor']['by_score_run1']['D1']['1']['mean_recall']>res['lexical_anchor']['by_score_run1']['D1']['2']['mean_recall']
mp=json.load(open('p2r22_manifest_pre.json',encoding='utf-8'))
bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]
assert not bad,bad
logs=[]
for f in ['p2r22_deepseek_run_log_A.json','p2r22_deepseek_run_log_B.json','p2r22_hy41_run_log.json']:
    log=json.load(open(f,encoding='utf-8')); logs.append((f,len(log),sum(1 for x in log if len(x['attempts'])>1)))
    for x in log: assert x['attempts'][-1]['valid']
assert logs==[('p2r22_deepseek_run_log_A.json',20,1),('p2r22_deepseek_run_log_B.json',20,0),('p2r22_hy41_run_log.json',20,0)],logs
rc=json.load(open('p2r22_report_check.json',encoding='utf-8')) if pathlib.Path('p2r22_report_check.json').exists() else None
out={'items':120,'runs_per_condition':3,'within_exact':{'D1':[115,114,119],'D2':[115,114,117],'H1':[106,108,107]},'cross_exact':{'D2_vs_D1':[111,114,115,112,113,112,113,112,111],'H1_vs_D1':[109,108,107,107,112,111,102,105,104]},'rules':{k:res['comparison'][k]['rule_applied'] for k in res['comparison']},'H1_score2_runs':[[0,13,16,18,21],[3,15,15,16,21],[1,12,14,17,21]],'retries':logs,'prompts_unchanged':True,'report_scan_pass':(rc['scan_pass'] if rc else None)}
json.dump(out,open('p2r22_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=1))
