# -*- coding: utf-8 -*-
import json
from collections import Counter
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
PAIRS=[('NO_CONTEXT','BASE5'),('BASE5','RERANK5'),('BASE5','FUSE5'),('RERANK5','FUSE5'),('BASE5','ORACLE2'),('FUSE5','ORACLE2')]
r22=json.load(open('p2r22_results.json',encoding='utf-8'))['item_scores']
r23=json.load(open('p2r23c_results.json',encoding='utf-8'))['item_scores']
r25=json.load(open('p2r25_results.json',encoding='utf-8'))['item_scores']
SETS={
 'DS1':{'rows':r22,'keys':['D1_r1','D1_r2','D1_r3'],'runs':['D1_r1','D1_r2','D1_r3'],'three':True,'source':'p2r22_results.json D1'},
 'DS2':{'rows':r22,'keys':['H1_r1','H1_r2','H1_r3'],'runs':['H1_r1','H1_r2','H1_r3'],'three':True,'source':'p2r22_results.json H1'},
 'DS3':{'rows':r23,'keys':['D1a','D1b','D1c'],'runs':['D1a','D1b','D1c'],'three':True,'source':'p2r23c_results.json D1'},
 'DS4':{'rows':r23,'keys':['H1a','H1b'],'runs':['H1a','H1b'],'three':False,'source':'p2r23c_results.json H1'},
 'DS5':{'rows':r25,'keys':['D1a','D1b','D1c'],'runs':['D1a','D1b','D1c'],'three':True,'source':'p2r25_results.json D1'},
 'DS6':{'rows':r25,'keys':['H1a','H1b'],'runs':['H1a','H1b'],'three':False,'source':'p2r25_results.json H1'},
}
def qwk(x,y,w):
    n=len(x); O=Counter(zip(x,y)); cx=Counter(x); cy=Counter(y)
    num=sum(w[(i,j)]*O[(i,j)] for i in (0,1,2) for j in (0,1,2)); den=sum(w[(i,j)]*cx[i]*cy[j]/n for i in (0,1,2) for j in (0,1,2))
    return round(1-num/den,4) if den>0 else None
def kappa_unw(x,y):
    n=len(x); O=Counter(zip(x,y)); cx=Counter(x); cy=Counter(y)
    po=sum(O[(i,i)] for i in (0,1,2))/n; pe=sum(cx[i]*cy[i] for i in (0,1,2))/(n*n)
    return round((po-pe)/(1-pe),4) if pe<1 else None
def agree(a,b,rows):
    ks=[i for i in range(len(rows)) if a[i] is not None and b[i] is not None]
    x=[a[i] for i in ks]; y=[b[i] for i in ks]; n=len(x)
    if n==0: return {'n_valid':0,'n_excluded':len(rows),'exact_n':None}
    ex=sum(i==j for i,j in zip(x,y)); ad=sum(abs(i-j)<=1 for i,j in zip(x,y)); dr=sum((i==2)==(j==2) for i,j in zip(x,y)); dg=sum((i>=1)==(j>=1) for i,j in zip(x,y)); mat=Counter((i,j) for i,j in zip(x,y))
    return {'n_valid':n,'n_excluded':len(rows)-n,'exact_n':ex,'exact_pct':round(100*ex/n,2),'adjacent_n':ad,'adjacent_pct':round(100*ad/n,2),'direction_agree_n':dr,'direction_agree_pct':round(100*dr/n,2),'direction_ge1_n':dg,'direction_ge1_pct':round(100*dg/n,2),
      'matrix_rows_to_cols':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},'marginals_rows':{str(i):sum(1 for z in x if z==i) for i in (0,1,2)},'marginals_cols':{str(j):sum(1 for z in y if z==j) for j in (0,1,2)},
      'qwk_quadratic':qwk(x,y,{(i,j):(i-j)**2/4 for i in (0,1,2) for j in (0,1,2)}),'qwk_linear':qwk(x,y,{(i,j):abs(i-j)/2 for i in (0,1,2) for j in (0,1,2)}),'kappa_unweighted':kappa_unw(x,y)}
def build_scores(rows,keys,three):
    rules={}
    for k in keys: rules[k]=[row[k] for row in rows]
    if three:
        med=[]; maj=[]
        for row in rows:
            v=sorted([row[k] for k in keys]); med.append(v[1])
            c=Counter(v); m=c.most_common(1)[0]
            maj.append(m[0] if m[1]>=2 else None)
        rules['median']=med; rules['majority']=maj
    return rules
def arm_summary(scores,rows,arms=ARMS):
    out={}
    for arm in arms:
        idx=[i for i,r in enumerate(rows) if r['arm']==arm]; vals=[scores[i] for i in idx if scores[i] is not None]; na=sum(1 for i in idx if scores[i] is None); c=Counter(vals); n=len(vals)
        out[arm]={'n_total':len(idx),'n_valid':n,'n_na':na,'score_counts':{str(s):c[s] for s in (0,1,2)},'score_pct':{str(s):(round(100*c[s]/n,2) if n else None) for s in (0,1,2)},'mean_score':(round(sum(vals)/n,4) if n else None),'score2_n':c[2]}
    return out
def pair_diffs(scores,rows,arms=ARMS):
    out={}
    for A,B in PAIRS:
        if A not in arms or B not in arms: continue
        pa={r['pid']:scores[i] for i,r in enumerate(rows) if r['arm']==A}; pb={r['pid']:scores[i] for i,r in enumerate(rows) if r['arm']==B}
        pids_all=sorted(set(pa)&set(pb)); comp=[p for p in pids_all if pa[p] is not None and pb[p] is not None]
        imp=sum(1 for p in comp if pb[p]>pa[p]); same=sum(1 for p in comp if pb[p]==pa[p]); wor=sum(1 for p in comp if pb[p]<pa[p])
        out[f'{A}_to_{B}']={'n_pids':len(pids_all),'n_complete':len(comp),'n_excluded':len(pids_all)-len(comp),'score2_A':sum(1 for p in comp if pa[p]==2),'score2_B':sum(1 for p in comp if pb[p]==2),'score2_diff':sum(1 for p in comp if pb[p]==2)-sum(1 for p in comp if pa[p]==2),'improved_n':imp,'same_n':same,'worse_n':wor,'improved_pids':[p for p in comp if pb[p]>pa[p]],'worse_pids':[p for p in comp if pb[p]<pa[p]]}
    return out
res={'meta':{'design_label':'frozen_judge_repeat_aggregation_reanalysis','post_hoc':True,'confirmatory_supported':0,'inference_status':'exploratory_only','no_new_calls':True,'notes':'reanalysis of frozen repeated judge scores; item=pid x arm non-independent; no p/CI/bootstrap; rules: run1/2/3, median-of-3, majority-of-3 (all-distinct 0/1/2 => NA); 2-run sets no aggregation'},'datasets':{}}
for name,s in SETS.items():
    rows=s['rows']; rules=build_scores(rows,s['keys'],s['three']); base=s['runs'][0]
    d={'source':s['source'],'n_items':len(rows),'n_pids':len({r['pid'] for r in rows}),'runs':s['runs'],'three':s['three'],'rules':{}}
    # all-different list if three
    if s['three']:
        ad=[{'jid':rows[i]['jid'],'pid':rows[i]['pid'],'arm':rows[i]['arm'],'values':[rows[i][k] for k in s['keys']]} for i in range(len(rows)) if len({rows[i][k] for k in s['keys']})==3]
        d['all_distinct_items']=ad; d['all_distinct_n']=len(ad)
    for rname,sc in rules.items():
        ch_base=sum(1 for i in range(len(rows)) if sc[i] is not None and sc[i]!=rules[base][i]); ch_r2=sum(1 for i in range(len(rows)) if sc[i] is not None and sc[i]!=rules[s['runs'][1]][i]); ch_r3=(sum(1 for i in range(len(rows)) if sc[i] is not None and sc[i]!=rules[s['runs'][2]][i]) if len(s['runs'])>2 else None)
        d['rules'][rname]={'arm_summary':arm_summary(sc,rows),'pair_diffs':pair_diffs(sc,rows),'changed_vs_run1':ch_base,'changed_vs_run2':ch_r2,'changed_vs_run3':ch_r3,'n_na':sum(1 for v in sc if v is None)}
    # agreements all pairs of rules
    ag={}
    names=list(rules)
    for i in range(len(names)):
        for j in range(i+1,len(names)):
            ag[f'{names[i]}_vs_{names[j]}']=agree(rules[names[i]],rules[names[j]],rows)
    # run pairwise agreements specifically
    d['agreements_all_rule_pairs']=ag
    d['run_pairwise']={}
    for i in range(len(s['runs'])):
        for j in range(i+1,len(s['runs'])):
            a,b=s['runs'][i],s['runs'][j]; d['run_pairwise'][f'{a}_vs_{b}']=agree(rules[a],rules[b],rows)
    res['datasets'][name]=d
json.dump(res,open('p2r26_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
for name in SETS:
    d=res['datasets'][name]; print('=====',name,'N',d['n_items'],'all_distinct',d.get('all_distinct_n'))
    for r in d['rules']:
        s2={a:d['rules'][r]['arm_summary'][a]['score2_n'] for a in ARMS}
        print(' ',r,'score2',s2,'changed_vs_run1',d['rules'][r]['changed_vs_run1'],'na',d['rules'][r]['n_na'])
    # aggregate vs runs exact
    for k,v in d['agreements_all_rule_pairs'].items():
        if ('median' in k or 'majority' in k) and ('run1' in k or 'run2' in k or 'run3' in k): print('  AG',k,v['n_valid'],v['exact_n'],v.get('exact_pct'),'qwk',v.get('qwk_quadratic'))
    for k,v in d['run_pairwise'].items(): print('  RUN',k,v['exact_n'],v.get('exact_pct'),'qwk',v.get('qwk_quadratic'))
    # pair diffs for median/majority/run1
    for r in ['run1','median','majority'] if d['three'] else ['run1','run2']:
        if r not in d['rules']: continue
        print('  PAIRS',r,{k:(v['score2_diff'],v['n_complete'],v['n_excluded']) for k,v in d['rules'][r]['pair_diffs'].items()})
