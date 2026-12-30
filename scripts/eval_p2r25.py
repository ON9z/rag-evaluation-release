# -*- coding: utf-8 -*-
import json,re,pathlib
from collections import Counter
jb=json.load(open('p2r25_judge_batches.json',encoding='utf-8'))['batches']; jmap={x['jid']:x for x in json.load(open('p2r25_jid_map.json',encoding='utf-8'))['mapping']}
jids=[x['jid'] for b in jb for x in b]; ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
gold=json.load(open('p2r24_gold_units.json',encoding='utf-8')); pids=gold['pids']; queries={q['pid']:q for q in gold['queries']}
r24=json.load(open('p2r24_results.json',encoding='utf-8'))['rows']; raw=json.load(open('p2r24_retrieval_raw.json',encoding='utf-8'))['per_query']
ctxm=json.load(open('p2r25_contexts_meta.json',encoding='utf-8'))['contexts']
def parse(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    return arr,t
RUNS={}
for cond in ['D1a','D1b','D1c','H1a','H1b']:
    sc={}; it={}
    for bi,b in enumerate(jb,1):
        arr,t=parse(f'p2r25_judge_reply_{cond}_{bi}.md'); assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b],(cond,bi)
        if cond.startswith('H'):
            ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t); assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
        else: assert 'model=deepseek-v4-flash' in t.split('\n',1)[0]
        for x in arr:
            assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
            sc[x['jid']]=x['score']; it[x['jid']]=x
    assert len(sc)==50; RUNS[cond]={'scores':sc,'items':it}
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
      'improved_n':sum(1 for i,j in zip(x,y) if j>i),'same_n':sum(1 for i,j in zip(x,y) if j==i),'worse_n':sum(1 for i,j in zip(x,y) if j<i),'mean_delta':round(sum(j-i for i,j in zip(x,y))/n,4),'non_exact_jids':[jmap[j]['pid']+'|'+jmap[j]['arm'] for j in ks if a[j]!=b[j]]}
def arm_summary(a,its):
    out={}
    for arm in ARMS:
        ks=[j for j in jids if jmap[j]['arm']==arm]; c=Counter(a[j] for j in ks)
        d={'n':len(ks),'score_counts':{str(s):c[s] for s in (0,1,2)},'mean_score':round(sum(a[j] for j in ks)/len(ks),4)}
        for f in ['both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty']: d[f]=sum(1 for j in ks if its[j][f])
        out[arm]=d
    return out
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
        s2a=sum(1 for p in pids if a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==A)]==2); s2b=sum(1 for p in pids if a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==B)]==2)
        out[f'{A}_to_{B}']={'score2_A':s2a,'score2_B':s2b,'score2_diff':s2b-s2a,'matrix':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},'improved_pids':imp,'same_pids':same,'worse_pids':wor,'mean_delta_score':round(sum(a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==B)]-a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==A)] for p in pids)/len(pids),4)}
    return out
def cov_table(a):
    out={}
    for arm in ['BASE5','RERANK5','FUSE5','ORACLE2']:
        rows=[j for j in jids if jmap[j]['arm']==arm]
        cov={j:(1 if arm=='ORACLE2' else r24[{'BASE5':'BASE','RERANK5':'RERANK','FUSE5':'FUSE'}[arm]][jmap[j]['pid']]['all5']) for j in rows}
        c1p=sum(1 for j in rows if cov[j]==1 and a[j]==2); c1f=sum(1 for j in rows if cov[j]==1 and a[j]<2); c0p=sum(1 for j in rows if cov[j]==0 and a[j]==2); c0f=sum(1 for j in rows if cov[j]==0 and a[j]<2)
        out[arm]={'cov1_score2':c1p,'cov1_score_lt2':c1f,'cov0_score2':c0p,'cov0_score_lt2':c0f,'cov1_score_lt2_pids':[jmap[j]['pid'] for j in rows if cov[j]==1 and a[j]<2],'cov0_score2_pids':[jmap[j]['pid'] for j in rows if cov[j]==0 and a[j]==2],'cov1_pids':[jmap[j]['pid'] for j in rows if cov[j]==1]}
    return out
# identical context-set pairs per pid across arms
same_sets=[]
for p in pids:
    sets={arm:tuple(sorted(ctxm[p][arm]['ids'])) for arm in ['BASE5','RERANK5','FUSE5','ORACLE2']}
    for i,A in enumerate(['BASE5','RERANK5','FUSE5','ORACLE2']):
        for B in ['BASE5','RERANK5','FUSE5','ORACLE2'][i+1:]:
            if sets[A]==sets[B]: same_sets.append({'pid':p,'A':A,'B':B,'chunks':list(sets[A])})
res={'meta':{'design_label':'p2r24_newdoc_answer_layer_checkpoint_n10','blind_to_trigger_evidence':False,'p2r24_result_visible':True,'p2r21_result_visible':True,'p2r23c_result_visible':True,'confirmatory_supported':0,'inference_status':'exploratory_only','items':50,'pids':10,'arms':ARMS,'runs':['D1a','D1b','D1c','H1a','H1b'],'no_p_ci_bootstrap':True,'notes':'n=10 pids x5 arms non-independent; same corpus/new docs author Hy4.1; generator DeepSeek; D1=DeepSeek family(same generator, indep gold author); H1=Hy4.1 family(same gold author, indep generator); non-blind (context length); single generation; not validation/accuracy'},
 'arm_summaries':{},'arm_pairs':{},'agreements':{},'coverage_score2':{},'same_context_sets':same_sets,'sensitivity':{}}
for c in RUNS: res['arm_summaries'][c]=arm_summary(RUNS[c]['scores'],RUNS[c]['items']); res['arm_pairs'][c]=arm_pairs(RUNS[c]['scores'])
for key,x,y in [('D1a_vs_D1b','D1a','D1b'),('D1a_vs_D1c','D1a','D1c'),('D1b_vs_D1c','D1b','D1c'),('H1a_vs_H1b','H1a','H1b'),('H1a_vs_D1a','H1a','D1a'),('H1b_vs_D1a','H1b','D1a'),('H1a_vs_D1b','H1a','D1b'),('H1b_vs_D1b','H1b','D1b'),('H1a_vs_D1c','H1a','D1c'),('H1b_vs_D1c','H1b','D1c')]:
    res['agreements'][key]=agree(RUNS[x]['scores'],RUNS[y]['scores'])
for c in RUNS: res['coverage_score2'][c]=cov_table(RUNS[c]['scores'])
# sensitivity: exclude NO_CONTEXT, ORACLE2, same-set pids (pids with any same set across arms), cos>=.90, LOO
same_pids=sorted({x['pid'] for x in same_sets}); diff_pids=[p for p in pids if p not in same_pids]
cos90=[p for p in pids if queries[p]['cos']>=0.90]
for label,ps in [('excl_NO_CONTEXT',pids),('excl_ORACLE2',pids),('only_diff_context_set_pids',diff_pids),('cos_ge_090',cos90)]:
    if label=='excl_NO_CONTEXT': ks=[j for j in jids if jmap[j]['arm']!='NO_CONTEXT']
    elif label=='excl_ORACLE2': ks=[j for j in jids if jmap[j]['arm']!='ORACLE2']
    else: ks=[j for j in jids if jmap[j]['pid'] in ps]
    res['sensitivity'][label]={'n_items':len(ks),'pids':ps,'D1a_vs_H1a':agree(RUNS['D1a']['scores'],RUNS['H1a']['scores'],ks),'D1a_by_arm':{a:sum(1 for j in ks if jmap[j]['arm']==a and RUNS['D1a']['scores'][j]==2) for a in ARMS if any(jmap[j]['arm']==a for j in ks)},'H1a_by_arm':{a:sum(1 for j in ks if jmap[j]['arm']==a and RUNS['H1a']['scores'][j]==2) for a in ARMS if any(jmap[j]['arm']==a for j in ks)}}
res['sensitivity']['LOO_D1a_score2']={p:{a:sum(1 for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==a and RUNS['D1a']['scores'][j]==2) for a in ARMS} for p in pids}
res['sensitivity']['LOO_H1a_score2']={p:{a:sum(1 for j in jids if jmap[j]['pid']==p and jmap[j]['arm']==a and RUNS['H1a']['scores'][j]==2) for a in ARMS} for p in pids}
items=[]
for j in jids:
    rec={'jid':j,'pid':jmap[j]['pid'],'arm':jmap[j]['arm']}
    for c in RUNS: rec[c]=RUNS[c]['scores'][j]
    rec['D1a_reason']=RUNS['D1a']['items'][j]['reason']; rec['H1a_reason']=RUNS['H1a']['items'][j]['reason']
    items.append(rec)
res['item_scores']=items
json.dump(res,open('p2r25_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('ARMS')
for c in RUNS: print(c,{a:res['arm_summaries'][c][a]['score_counts'] for a in ARMS})
print('AGREE')
for k,v in res['agreements'].items(): print(k,'exact',v['exact_n'],v['exact_pct'],'adj',v['adjacent_pct'],'dir',v['direction_agree_pct'],'qwk',v['qwk_quadratic'],'lin',v['qwk_linear'],'unw',v['kappa_unweighted'],'marg',v['marginals_rows'],v['marginals_cols'])
print('PAIRS D1a')
for k,v in res['arm_pairs']['D1a'].items(): print(k,v['score2_A'],'->',v['score2_B'],'diff',v['score2_diff'],'imp/same/wor',len(v['improved_pids']),len(v['same_pids']),len(v['worse_pids']),'mean',v['mean_delta_score'])
print('PAIRS H1a')
for k,v in res['arm_pairs']['H1a'].items(): print(k,v['score2_A'],'->',v['score2_B'],'diff',v['score2_diff'],'imp/same/wor',len(v['improved_pids']),len(v['same_pids']),len(v['worse_pids']),'mean',v['mean_delta_score'])
print('COV D1a',res['coverage_score2']['D1a']); print('COV H1a',res['coverage_score2']['H1a'])
print('same sets',same_sets)
