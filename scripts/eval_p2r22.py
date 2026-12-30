# -*- coding: utf-8 -*-
import json,re,pathlib
from collections import Counter
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))['batches']
jmap={}
for b in jb:
    for x in b: jmap[x['jid']]={'pid':x['pid'],'arm':x['arm']}
jids=[x['jid'] for b in jb for x in b]; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']; pids=sorted({x['pid'] for x in jmap.values()})
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
ans=json.load(open('p2r17c_answers.json',encoding='utf-8'))
def parse(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    assert arr and [x['jid'] for x in arr]==[x['jid'] for b in jb for x in b] if False else arr
    return arr,t
RUNS={}
for cond,files in [('D1',['p2r21_judge_reply_D1_{bi}.md','p2r22_judge_reply_D1b_{bi}.md','p2r22_judge_reply_D1c_{bi}.md']),
                   ('D2',['p2r21_judge_reply_D2_{bi}.md','p2r22_judge_reply_D2b_{bi}.md','p2r22_judge_reply_D2c_{bi}.md']),
                   ('H1',['p2r21_judge_reply_H1_{bi}.md','p2r22_judge_reply_H1b_{bi}.md','p2r22_judge_reply_H1c_{bi}.md'])]:
    RUNS[cond]=[]
    for pat in files:
        sc={}; it={}
        for bi,b in enumerate(jb,1):
            arr,t=parse(pat.format(bi=bi))
            assert [x['jid'] for x in arr]==[x['jid'] for x in b],pat
            if cond=='H1':
                ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t); assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I),pat
            else:
                assert 'model=deepseek-v4-flash' in t.split('\n',1)[0],pat
            for x in arr:
                assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
                sc[x['jid']]=x['score']; it[x['jid']]=x
        assert len(sc)==120; RUNS[cond].append({'scores':sc,'items':it,'file_pattern':pat})
def qwk(x,y,w):
    n=len(x); O=Counter(zip(x,y)); cx=Counter(x); cy=Counter(y)
    num=sum(w[(i,j)]*O[(i,j)] for i in (0,1,2) for j in (0,1,2)); den=sum(w[(i,j)]*cx[i]*cy[j]/n for i in (0,1,2) for j in (0,1,2))
    return round(1-num/den,4) if den>0 else None
def kappa_unw(x,y):
    n=len(x); O=Counter(zip(x,y)); cx=Counter(x); cy=Counter(y)
    po=sum(O[(i,i)] for i in (0,1,2))/n; pe=sum(cx[i]*cy[i] for i in (0,1,2))/(n*n)
    return round((po-pe)/(1-pe),4) if pe<1 else None
def agree(a,b,ks=None):
    ks=jids if ks is None else ks; x=[a[j] for j in ks]; y=[b[j] for j in ks]; n=len(x)
    ex=sum(i==j for i,j in zip(x,y)); ad=sum(abs(i-j)<=1 for i,j in zip(x,y)); dr=sum((i==2)==(j==2) for i,j in zip(x,y)); dg=sum((i>=1)==(j>=1) for i,j in zip(x,y))
    mat=Counter((i,j) for i,j in zip(x,y))
    return {'n':n,'exact_n':ex,'exact_pct':round(100*ex/n,2),'adjacent_n':ad,'adjacent_pct':round(100*ad/n,2),'direction_agree_n':dr,'direction_agree_pct':round(100*dr/n,2),'direction_ge1_n':dg,'direction_ge1_pct':round(100*dg/n,2),
      'matrix_rows_to_cols':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},'marginals_rows':{str(i):sum(1 for z in x if z==i) for i in (0,1,2)},'marginals_cols':{str(j):sum(1 for z in y if z==j) for j in (0,1,2)},
      'qwk_quadratic':qwk(x,y,{(i,j):(i-j)**2/4 for i in (0,1,2) for j in (0,1,2)}),'qwk_linear':qwk(x,y,{(i,j):abs(i-j)/2 for i in (0,1,2) for j in (0,1,2)}),'kappa_unweighted':kappa_unw(x,y),
      'improved_n':sum(1 for i,j in zip(x,y) if j>i),'same_n':sum(1 for i,j in zip(x,y) if j==i),'worse_n':sum(1 for i,j in zip(x,y) if j<i),'mean_delta':round(sum(j-i for i,j in zip(x,y))/n,4)}
def arm_summary(a,its=None):
    out={}
    for arm in ARMS:
        ks=[j for j in jids if jmap[j]['arm']==arm]; c=Counter(a[j] for j in ks)
        d={'n':len(ks),'score_counts':{str(s):c[s] for s in (0,1,2)},'mean_score':round(sum(a[j] for j in ks)/len(ks),4)}
        if its:
            for f in ['both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty']: d[f]=sum(1 for j in ks if its[j][f])
        out[arm]=d
    return out
def arm_diff(a,A,B):
    s=0; n=0
    for p in pids:
        ja=next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==A); jb_=next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==B)
        s+= (1 if a[jb_]==2 else 0)-(1 if a[ja]==2 else 0); n+=1
    return {'diff_score2':s,'n':n}
res={'meta':{'design_label':'context_aware_judge_test_retest_variability_audit','blind_to_trigger_evidence':False,'p2r21_result_visible':True,'design_origin':'post_hoc_after_p2r21_result','confirmatory_supported':0,'inference_status':'exploratory_only','items':120,'runs':{'D1':3,'D2':3,'H1':3},'no_p_ci_bootstrap':True}}
res['within_condition']={}
for cond in ['D1','D2','H1']:
    pairs=[]
    for x,y in [(0,1),(0,2),(1,2)]:
        a=RUNS[cond][x]['scores']; b=RUNS[cond][y]['scores']
        r=agree(a,b); r['pair']=[x+1,y+1]; pairs.append(r)
    arms=[arm_summary(RUNS[cond][k]['scores'],RUNS[cond][k]['items']) for k in range(3)]
    ranges={arm:max(arms[k][arm]['score_counts']['2'] for k in range(3))-min(arms[k][arm]['score_counts']['2'] for k in range(3)) for arm in ARMS}
    res['within_condition'][cond]={'pairs':pairs,'arm_summaries_by_run':arms,'score2_range_by_arm':ranges}
res['cross_condition']={}
for name,A,B in [('D2_vs_D1','D2','D1'),('H1_vs_D1','H1','D1'),('H1_vs_D2','H1','D2')]:
    pairs=[]
    for x in range(3):
        for y in range(3):
            r=agree(RUNS[A][x]['scores'],RUNS[B][y]['scores']); r['run_pair']=[A+str(x+1),B+str(y+1)]; pairs.append(r)
    res['cross_condition'][name]={'pairs':pairs}
def summ(vals):
    v=sorted(vals); return {'n':len(v),'min':v[0],'median':v[len(v)//2],'max':v[-1],'values':v}
# exact distributions compare
res['comparison']={}
for name,within_keys,cross_key in [('D2_vs_D1',['D2','D1'],'D2_vs_D1'),('H1_vs_D1',['H1','D1'],'H1_vs_D1'),('H1_vs_D2',['H1','D2'],'H1_vs_D2')]:
    within_exact=[p['exact_n'] for k in within_keys for p in res['within_condition'][k]['pairs']]
    cross_exact=[p['exact_n'] for p in res['cross_condition'][cross_key]['pairs']]
    lo,hi=min(within_exact),max(within_exact)
    inside=sum(1 for x in cross_exact if lo<=x<=hi); above=sum(1 for x in cross_exact if x>hi); below=sum(1 for x in cross_exact if x<lo)
    if above==len(cross_exact): rule='exceeds_all_retest_pairs_descriptive'
    elif inside==len(cross_exact): rule='indistinguishable_range_overlap'
    else: rule='mixed'
    res['comparison'][name]={'within_exact':summ(within_exact),'cross_exact':summ(cross_exact),'cross_inside_n':inside,'cross_above_n':above,'cross_below_n':below,'rule_applied':rule}
# arm-level repeated diffs
res['arm_diffs_by_run']={}
for cond in ['D1','D2','H1']:
    rows={}
    for k in range(3):
        a=RUNS[cond][k]['scores']
        rows[k+1]={'FUSE5_minus_RERANK5':arm_diff(a,'RERANK5','FUSE5'),'RERANK5_minus_BASE5':arm_diff(a,'BASE5','RERANK5'),'BASE5_minus_NO_CONTEXT':arm_diff(a,'NO_CONTEXT','BASE5'),'ORACLE2_minus_FUSE5':arm_diff(a,'FUSE5','ORACLE2')}
    signs={}
    for key in rows[1]:
        vals=[rows[r][key]['diff_score2'] for r in (1,2,3)]; signs[key]={'values':vals,'signs':[1 if v>0 else (-1 if v<0 else 0) for v in vals],'sign_flip':len(set(1 if v>0 else (-1 if v<0 else 0) for v in vals))>1}
    res['arm_diffs_by_run'][cond]={'runs':rows,'signs':signs}
# lexical anchor
STOP={'the','and','for','with','from','that','this','token','tokens','using','based','large','language','model','models'}
def toks(s): return set(t.lower() for t in re.findall(r'[A-Za-z][A-Za-z0-9_-]{2,}',s))-STOP
lex={}
for arm in ARMS:
    vals=[]
    for p in pids:
        gt=toks(bank[p]['answer']); ct=toks(ans[arm][p]['answer']); vals.append(len(gt&ct)/len(gt) if gt else None)
    lex[arm]={'n':len(vals),'mean_recall':round(sum(v for v in vals if v is not None)/len([v for v in vals if v is not None]),4),'min':round(min(v for v in vals if v is not None),4),'max':round(max(v for v in vals if v is not None),4)}
res['lexical_anchor']={'note':'exploratory deterministic gold-answer ASCII token recall; tokens regex [A-Za-z][A-Za-z0-9_-]{2,} minus stoplist; not validity/correctness','by_arm':lex,'by_score_run1':{}}
for cond in ['D1','D2','H1']:
    sc=RUNS[cond][0]['scores']; grp={}
    for s in (0,1,2):
        vals=[]
        for arm in ARMS:
            for p in pids:
                j=next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==arm)
                if sc[j]==s:
                    gt=toks(bank[p]['answer']); ct=toks(ans[arm][p]['answer']); vals.append(len(gt&ct)/len(gt) if gt else 0)
        grp[str(s)]={'n':len(vals),'mean_recall':round(sum(vals)/len(vals),4) if vals else None}
    res['lexical_anchor']['by_score_run1'][cond]=grp
# item scores by run
items=[]
for j in jids:
    rec={'jid':j,'pid':jmap[j]['pid'],'arm':jmap[j]['arm']}
    for cond in ['D1','D2','H1']:
        for k in range(3): rec[f'{cond}_r{k+1}']=RUNS[cond][k]['scores'][j]
    items.append(rec)
res['item_scores']=items
json.dump(res,open('p2r22_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('WITHIN')
for c in ['D1','D2','H1']:
    print(c,'exact',[p['exact_n'] for p in res['within_condition'][c]['pairs']],'qwk',[p['qwk_quadratic'] for p in res['within_condition'][c]['pairs']],'imp/same/wor',[(p['improved_n'],p['same_n'],p['worse_n']) for p in res['within_condition'][c]['pairs']],'ranges',res['within_condition'][c]['score2_range_by_arm'])
    print('  runs score2',[[arms[a]['score_counts']['2'] for a in ARMS] for arms in res['within_condition'][c]['arm_summaries_by_run']])
print('CROSS')
for k,v in res['cross_condition'].items(): print(k,'exact',[p['exact_n'] for p in v['pairs']],'qwk',[p['qwk_quadratic'] for p in v['pairs']])
print('COMPARE',json.dumps({k:{x:v[x] for x in ['within_exact','cross_exact','rule_applied']} for k,v in res['comparison'].items()},ensure_ascii=False))
print('ARM DIFFS')
for c in ['D1','D2','H1']: print(c,{k:v['values'] for k,v in res['arm_diffs_by_run'][c]['signs'].items()})
print('LEX',json.dumps(lex,ensure_ascii=False))
print('LEXSCORE',json.dumps(res['lexical_anchor']['by_score_run1'],ensure_ascii=False))
