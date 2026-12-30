# -*- coding: utf-8 -*-
import json,re,pathlib
from collections import Counter
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))['batches']
jmap={}
for b in jb:
    for x in b: jmap[x['jid']]={'pid':x['pid'],'arm':x['arm'],'batch':next(i+1 for i,bb in enumerate(jb) if b is bb)}
jids=[x['jid'] for b in jb for x in b]
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
pids=sorted({x['pid'] for x in jmap.values()})
ctx=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
def parse_any(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    return arr,t
# H0
h0rec=json.load(open('p2r17c_judge_results.json',encoding='utf-8'))['records']
assert len(h0rec)==120
H0={j:h0rec[j]['score'] for j in jids}; H0items=h0rec
# parse conditions
S={}; IT={}
for cond in ['D0','D2','D1','H1']:
    S[cond]={}; IT[cond]={}
    for bi,b in enumerate(jb,1):
        arr,t=parse_any(f'p2r21_judge_reply_{cond}_{bi}.md')
        assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b],(cond,bi)
        if cond=='H1':
            ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t); assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
        else:
            assert 'model=deepseek-v4-flash' in t.split('\n',1)[0]
        for x in arr:
            assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
            S[cond][x['jid']]=x['score']; IT[cond][x['jid']]=x
conds={'H0':H0,'H1':S['H1'],'D0':S['D0'],'D2':S['D2'],'D1':S['D1']}
def qwk(x,y,w):
    n=len(x); O=Counter(zip(x,y)); cx=Counter(x); cy=Counter(y)
    num=sum(w[(i,j)]*O[(i,j)] for i in (0,1,2) for j in (0,1,2))
    den=sum(w[(i,j)]*cx[i]*cy[j]/n for i in (0,1,2) for j in (0,1,2))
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
      'qwk_quadratic':qwk(x,y,{(i,j):(i-j)**2/4 for i in (0,1,2) for j in (0,1,2)}),'qwk_linear':qwk(x,y,{(i,j):abs(i-j)/2 for i in (0,1,2) for j in (0,1,2)}),'kappa_unweighted':kappa_unw(x,y)}
def arm_summary(a,its=None):
    out={}
    for arm in ARMS:
        ks=[j for j in jids if jmap[j]['arm']==arm]; c=Counter(a[j] for j in ks)
        d={'n':len(ks),'score_counts':{str(s):c[s] for s in (0,1,2)},'mean_score':round(sum(a[j] for j in ks)/len(ks),4)}
        if its:
            for f in ['both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty']:
                d[f]=sum(1 for j in ks if its[j][f])
        out[arm]=d
    return out
def trans(a,b,ks=None):
    ks=jids if ks is None else ks; mat=Counter((a[j],b[j]) for j in ks)
    imp=[j for j in ks if b[j]>a[j]]; wor=[j for j in ks if b[j]<a[j]]
    return {'n':len(ks),'matrix_from_to':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},'improved_n':len(imp),'same_n':sum(1 for j in ks if b[j]==a[j]),'worse_n':len(wor),'mean_delta':round(sum(b[j]-a[j] for j in ks)/len(ks),4),
            'improved_jids':[jmap[j]['pid']+'|'+jmap[j]['arm'] for j in imp],'worse_jids':[jmap[j]['pid']+'|'+jmap[j]['arm'] for j in wor]}
def arm_pairs(a):
    out={}
    for A,B in [('NO_CONTEXT','BASE5'),('BASE5','RERANK5'),('BASE5','FUSE5'),('RERANK5','FUSE5'),('BASE5','ORACLE2'),('FUSE5','ORACLE2')]:
        mat=Counter(); imp=[]; same=[]; wor=[]
        for p in pids:
            ja=next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==A); jb_=next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==B)
            u,v=a[ja],a[jb_]; mat[(u,v)]+=1
            if v>u: imp.append(p)
            elif v==u: same.append(p)
            else: wor.append(p)
        s2a=sum(1 for p in pids if a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==A)]==2)
        s2b=sum(1 for p in pids if a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==B)]==2)
        out[f'{A}_to_{B}']={'score2_A':s2a,'score2_B':s2b,'score2_diff':s2b-s2a,'matrix':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},'improved_pids':imp,'same_pids':same,'worse_pids':wor,'mean_delta_score':round(sum(a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==B)]-a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==A)] for p in pids)/len(pids),4)}
    return out
def cov_table(a):
    out={}
    for arm in ['BASE5','RERANK5','FUSE5','ORACLE2']:
        c1p=sum(1 for j in jids if jmap[j]['arm']==arm and ctx[jmap[j]['pid']][arm]['coverage_all5']==1 and a[j]==2)
        c1f=sum(1 for j in jids if jmap[j]['arm']==arm and ctx[jmap[j]['pid']][arm]['coverage_all5']==1 and a[j]<2)
        c0p=sum(1 for j in jids if jmap[j]['arm']==arm and ctx[jmap[j]['pid']][arm]['coverage_all5']==0 and a[j]==2)
        c0f=sum(1 for j in jids if jmap[j]['arm']==arm and ctx[jmap[j]['pid']][arm]['coverage_all5']==0 and a[j]<2)
        out[arm]={'cov1_score2':c1p,'cov1_score_lt2':c1f,'cov0_score2':c0p,'cov0_score_lt2':c0f,'cov1_score_lt2_pids':[jmap[j]['pid'] for j in jids if jmap[j]['arm']==arm and ctx[jmap[j]['pid']][arm]['coverage_all5']==1 and a[j]<2],'cov0_score2_pids':[jmap[j]['pid'] for j in jids if jmap[j]['arm']==arm and ctx[jmap[j]['pid']][arm]['coverage_all5']==0 and a[j]==2]}
    return out
res={'meta':{'design_label':'context_aware_answer_layer_arm_reevaluation','blind_to_trigger_evidence':False,'p2r20_result_visible':True,'design_origin':'post_hoc_after_p2r20_result','confirmatory_supported':0,'inference_status':'exploratory_only','items':120,'pids':24,'arms':ARMS,
 'conditions':'H0=P2R-17C Hy4.1 ref-only old rubric; H1=Hy4.1 context+clarified; D0=DeepSeek ref-only old; D2=DeepSeek context+old rubric; D1=DeepSeek context+clarified; 10x12 batches/J001-J120; no p/CI/bootstrap; n=120 non-independent (24 pid x 5 arms)'},
 'arm_summaries':{},'arm_pairs':{},'transitions':{},'transitions_by_arm':{},'agreements':{},'coverage_score2':{},'sensitivity':{},'item_scores':[]}
for c,a in conds.items(): res['arm_summaries'][c]=arm_summary(a, IT.get(c))
for c,a in conds.items(): res['arm_pairs'][c]=arm_pairs(a)
for name,x,y in [('H0_to_H1','H0','H1'),('D0_to_D2','D0','D2'),('D2_to_D1','D2','D1'),('D0_to_D1','D0','D1')]:
    res['transitions'][name]=trans(conds[x],conds[y])
    res['transitions_by_arm'][name]={arm:trans(conds[x],conds[y],[j for j in jids if jmap[j]['arm']==arm]) for arm in ARMS}
for name,x,y in [('H1_vs_D1','H1','D1'),('H0_vs_D0','H0','D0'),('D2_vs_D1','D2','D1'),('H0_vs_H1','H0','H1'),('D0_vs_D1','D0','D1'),('H1_vs_D0','H1','D0')]:
    res['agreements'][name]=agree(conds[x],conds[y])
for c in ['H0','H1','D0','D2','D1']: res['coverage_score2'][c]=cov_table(conds[c])
# sensitivity
for label,ks in [('excl_NO_CONTEXT',[j for j in jids if jmap[j]['arm']!='NO_CONTEXT']),('excl_ORACLE2',[j for j in jids if jmap[j]['arm']!='ORACLE2']),('only_5chunk_BASE_RERANK_FUSE',[j for j in jids if jmap[j]['arm'] in ('BASE5','RERANK5','FUSE5')]),('only_ORACLE2',[j for j in jids if jmap[j]['arm']=='ORACLE2'])]:
    res['sensitivity'][label]={'H1_vs_D1':agree(conds['H1'],conds['D1'],ks),'D2_vs_D1_exact_n':sum(conds['D2'][j]==conds['D1'][j] for j in ks),'n':len(ks)}
for j in jids:
    rec={'jid':j,'pid':jmap[j]['pid'],'arm':jmap[j]['arm']['arm'] if False else jmap[j]['arm'],'batch':jmap[j]['batch']}
    for c in ['H0','H1','D0','D2','D1']: rec[c]=conds[c][j]
    for c in ['H1','D1']: rec[c+'_reason']=IT[c][j]['reason']; rec[c+'_halluc']=IT[c][j]['hallucinated_or_unsupported']
    res['item_scores'].append(rec)
json.dump(res,open('p2r21_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('AGREEMENTS')
for k,v in res['agreements'].items(): print(k,'exact',v['exact_n'],v['exact_pct'],'adj',v['adjacent_pct'],'dir',v['direction_agree_pct'],'qwk',v['qwk_quadratic'],'lin',v['qwk_linear'],'unw',v['kappa_unweighted'],'marg',v['marginals_rows'],v['marginals_cols'])
print('TRANSITIONS')
for k,v in res['transitions'].items(): print(k,'imp/same/wor',v['improved_n'],v['same_n'],v['worse_n'],'mean',v['mean_delta'])
print('ARMS')
for c in ['H0','H1','D0','D2','D1']:
    print(c,{a:res['arm_summaries'][c][a]['score_counts'] for a in ARMS})
print('C2/C3 identical?', sum(conds['D2'][j]==conds['D1'][j] for j in jids))
