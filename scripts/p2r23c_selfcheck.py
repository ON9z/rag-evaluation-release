# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter
jb=json.load(open('p2r23c_judge_batches.json',encoding='utf-8'))['batches']; jmap={x['jid']:x for x in json.load(open('p2r23c_jid_map.json',encoding='utf-8'))['mapping']}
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
        arr,t=parse(f'p2r23c_judge_reply_{cond}_{bi}.md'); assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b]
        if cond.startswith('H'):
            ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t); assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
        else: assert 'model=deepseek-v4-flash' in t.split('\n',1)[0]
        for x in arr:
            assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
            sc[x['jid']]=x['score']
    assert len(sc)==40; S[cond]=sc
res=json.load(open('p2r23c_results.json',encoding='utf-8'))
def counts(sc,arm): return [sum(1 for j in jids if jmap[j]['arm']==arm and sc[j]==s) for s in (0,1,2)]
assert {a:counts(S['D1a'],a) for a in ARMS}=={'NO_CONTEXT':[4,4,0],'BASE5':[1,2,5],'RERANK5':[0,2,6],'FUSE5':[0,2,6],'ORACLE2':[0,1,7]}
assert {a:counts(S['D1b'],a) for a in ARMS}=={'NO_CONTEXT':[6,2,0],'BASE5':[1,2,5],'RERANK5':[0,2,6],'FUSE5':[0,2,6],'ORACLE2':[0,0,8]}
assert {a:counts(S['H1a'],a) for a in ARMS}=={'NO_CONTEXT':[5,3,0],'BASE5':[1,3,4],'RERANK5':[0,3,5],'FUSE5':[0,3,5],'ORACLE2':[0,1,7]}
assert {a:counts(S['H1b'],a) for a in ARMS}=={a:counts(S['H1a'],a) for a in ARMS}
def ex(a,b): return sum(S[a][j]==S[b][j] for j in jids)
assert [ex('D1a','D1b'),ex('D1a','D1c'),ex('D1b','D1c')]==[37,38,37]
assert ex('H1a','H1b')==36
assert ex('D1a','H1a')==36 and ex('D1b','H1a')==35 and ex('D1c','H1a')==34
assert res['agreements']['D1a_vs_D1b']['exact_n']==37 and res['agreements']['H1a_vs_H1b']['exact_n']==36
ef=json.load(open('p2r23c_exposure_flags.json',encoding='utf-8')); assert ef['n_hits']==0
for f,exp in [('p2r23c_deepseek_run_log_D1a.json',10),('p2r23c_deepseek_run_log_D1b.json',10),('p2r23c_deepseek_run_log_D1c.json',10),('p2r23c_hy41_run_log.json',20)]:
    log=json.load(open(f,encoding='utf-8')); assert len(log)==exp and all(x['attempts'][-1]['valid'] for x in log),(f,len(log))
mp=json.load(open('p2r23c_manifest_pre_judge.json',encoding='utf-8'))
bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]
assert not bad,bad
rc=json.load(open('p2r23c_report_check.json',encoding='utf-8')) if pathlib.Path('p2r23c_report_check.json').exists() else None
out={'items':40,'pids':8,'arms_score2':{'D1a':[0,5,6,6,7],'D1b':[0,5,6,6,8],'D1c':[0,4,6,6,7],'H1a':[0,4,5,5,7],'H1b':[0,4,5,5,7]},'D1_exact':[37,38,37],'H1_exact':36,'D1a_H1a_exact':36,'exposure_flags':0,'retries':'D1c batch8 once; H1a batch1 once','manifest_pre_judge_unchanged':True,'report_scan_pass':(rc['scan_pass'] if rc else None)}
json.dump(out,open('p2r23c_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=1))
