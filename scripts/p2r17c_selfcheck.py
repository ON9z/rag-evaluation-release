# -*- coding: utf-8 -*-
import json,re,hashlib,pathlib
from collections import Counter,defaultdict
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))
jr=json.load(open('p2r17c_judge_results.json',encoding='utf-8'))['records']
ctx=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
# verify judge reply files/footers/jids independently
for bi,b in enumerate(jb['batches'],1):
    t=pathlib.Path(f'p2r17c_judge_reply_{bi}.md').read_text(encoding='utf-8')
    ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t)
    assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
    exp=[x['jid'] for x in b]
    for jid in exp: assert jid in t,(bi,jid)
# recompute counts from judge results
def rec(arm): return {x['pid']:x for x in jr.values() if x['arm']==arm}
by={a:rec(a) for a in ARMS}
assert all(len(by[a])==24 for a in ARMS)
summ={}
for a in ARMS:
    c=Counter(by[a][p]['score'] for p in pids)
    summ[a]={'score_counts':{str(s):c[s] for s in (0,1,2)},'mean_score':round(sum(by[a][p]['score'] for p in pids)/24,4),
             'halluc':sum(1 for p in pids if by[a][p]['hallucinated_or_unsupported']),'refusal':sum(1 for p in pids if by[a][p]['refusal_or_empty'])}
res=json.load(open('p2r17c_results.json',encoding='utf-8'))
for a in ARMS:
    assert summ[a]['score_counts']==res['arm_summaries'][a]['score_counts'] and summ[a]['mean_score']==res['arm_summaries'][a]['mean_score']
# transitions recompute one & coverage matrix
for a,b in [('NO_CONTEXT','BASE5'),('BASE5','RERANK5'),('BASE5','FUSE5'),('RERANK5','FUSE5'),('BASE5','ORACLE2'),('FUSE5','ORACLE2')]:
    c=Counter((by[a][p]['score'],by[b][p]['score']) for p in pids)
    key=f'{a}_to_{b}'; assert res['transitions'][key]['matrix']=={f'{i}->{j}':c[(i,j)] for i in (0,1,2) for j in (0,1,2)}
for a in ['BASE5','RERANK5','FUSE5','ORACLE2']:
    c=Counter((int(ctx[p][a]['coverage_all5']),int(by[a][p]['score']==2)) for p in pids)
    assert res['coverage_x_score2'][a]['matrix']=={f'cov{x}_score2_{s}':c[(x,s)] for x in (0,1) for s in (0,1)}
# exposure flags zero
fl=json.load(open('p2r17c_exposure_flags.json',encoding='utf-8'))
assert all(sum(1 for p in pids if fl[a][p])==0 for a in ARMS)
# protected inputs hashes match preflight
pre=json.load(open('p2r17c_preflight.json',encoding='utf-8'))
ph=pre['checks']['protected_hashes']
for f,h in ph.items():
    if f=='p2r17c_prereg.md': continue
    assert hashlib.sha256(open(f,'rb').read()).hexdigest()==h,(f,'protected changed')
# report scan
rc=json.load(open('p2r17c_report_check.json',encoding='utf-8'))
assert rc['scan_pass'] and len(rc['injection_hits'])>0
# batch design after randomization
pairs=[]; jids=[]
for b in jb['batches']:
    assert len(b)==12 and len({x['pid'] for x in b})==12 and len({x['jid'] for x in b})==12
    c=Counter(x['arm'] for x in b); assert all(2<=c[a]<=3 for a in ARMS)
    for x in b: pairs.append((x['pid'],x['arm'])); jids.append(x['jid'])
assert len(set(pairs))==120 and len(set(jids))==120
out={'arm_summary_recomputed':summ,'transitions_recomputed':True,'coverage_matrix_recomputed':True,'exposure_flags_zero':True,
     'judge_batches_valid':10,'unique_jids':120,'report_scan_pass':rc['scan_pass'],'protected_inputs_unchanged':True,
     'amendment':'judge batch order/jids randomized with seed 20261251 after manifest_pre but before any judge API call; see p2r17c_manifest_pre_amendment.json',
     'notes':['LLM-judge rubric score; arm-label blind; single Hy4.1 judge; generator DeepSeek same model as bank author; gold_answer LLM author; n=24; no p/CI/bootstrap; confirmatory_supported=0']}
json.dump(out,open('p2r17c_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({'checks_ok':True,'arm_summary':summ,'report_scan_pass':rc['scan_pass']},ensure_ascii=False,indent=2))
