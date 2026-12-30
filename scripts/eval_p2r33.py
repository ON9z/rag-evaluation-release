# -*- coding: utf-8 -*-
import json
from collections import Counter
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
PAIRS=[('NO_CONTEXT','BASE5'),('BASE5','RERANK5'),('BASE5','FUSE5'),('RERANK5','FUSE5'),('BASE5','ORACLE2'),('FUSE5','ORACLE2')]
q=json.load(open('p2r33_qwen_scores.json',encoding='utf-8'))
maps={
 'P2R21':{x['jid']:{'H1':x['H1'],'D1':x['D1']} for x in json.load(open('p2r21_results.json',encoding='utf-8'))['item_scores']},
 'P2R23C':{x['jid']:{'H1':x['H1a'],'D1':x['D1a']} for x in json.load(open('p2r23c_results.json',encoding='utf-8'))['item_scores']},
 'P2R25':{x['jid']:{'H1':x['H1a'],'D1':x['D1a']} for x in json.load(open('p2r25_results.json',encoding='utf-8'))['item_scores']},
}
def qwk(x,y,w):
    n=len(x); O=Counter(zip(x,y)); cx=Counter(x); cy=Counter(y)
    num=sum(w[(i,j)]*O[(i,j)] for i in (0,1,2) for j in (0,1,2)); den=sum(w[(i,j)]*cx[i]*cy[j]/n for i in (0,1,2) for j in (0,1,2))
    return round(1-num/den,4) if den>0 else None
def kappa_unw(x,y):
    n=len(x); O=Counter(zip(x,y)); cx=Counter(x); cy=Counter(y)
    po=sum(O[(i,i)] for i in (0,1,2))/n; pe=sum(cx[i]*cy[i] for i in (0,1,2))/(n*n)
    return round((po-pe)/(1-pe),4) if pe<1 else None
def agree(a,b,ks):
    x=[a[k] for k in ks]; y=[b[k] for k in ks]; n=len(x)
    ex=sum(i==j for i,j in zip(x,y)); ad=sum(abs(i-j)<=1 for i,j in zip(x,y)); dr=sum((i==2)==(j==2) for i,j in zip(x,y)); dg=sum((i>=1)==(j>=1) for i,j in zip(x,y)); mat=Counter((i,j) for i,j in zip(x,y))
    return {'n':n,'exact_n':ex,'exact_pct':round(100*ex/n,2),'adjacent_n':ad,'adjacent_pct':round(100*ad/n,2),'direction_agree_n':dr,'direction_agree_pct':round(100*dr/n,2),'direction_ge1_n':dg,'direction_ge1_pct':round(100*dg/n,2),'matrix_rows_to_cols':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},'marginals_rows':{str(i):sum(1 for z in x if z==i) for i in (0,1,2)},'marginals_cols':{str(j):sum(1 for z in y if z==j) for j in (0,1,2)},'qwk_quadratic':qwk(x,y,{(i,j):(i-j)**2/4 for i in (0,1,2) for j in (0,1,2)}),'qwk_linear':qwk(x,y,{(i,j):abs(i-j)/2 for i in (0,1,2) for j in (0,1,2)}),'kappa_unweighted':kappa_unw(x,y)}
def arm_summ(sc): 
    out={}
    for arm in ARMS:
        vals=[sc[k]['score'] for k in sc if sc[k].get('arm')==arm]
        c=Counter(vals); n=len(vals)
        out[arm]={'n':n,'score_counts':{str(s):c[s] for s in (0,1,2)},'score2_n':c[2],'mean':round(sum(vals)/n,4)}
    return out
def pair_diffs(sc):
    out={}
    for A,B in PAIRS:
        pa={k:v['score'] for k,v in sc.items() if v['arm']==A}; pb={k:v['score'] for k,v in sc.items() if v['arm']==B}
        pids=sorted(set(v['pid'] for v in sc.values()))
        comp=[]; imp=[]; wor=[]; same=[]; s2a=s2b=0
        for p in pids:
            ja=next(k for k,v in sc.items() if v['pid']==p and v['arm']==A); jb=next(k for k,v in sc.items() if v['pid']==p and v['arm']==B)
            u,v=sc[ja]['score'],sc[jb]['score']
            if u is None or v is None: continue
            comp.append(p); s2a+=int(u==2); s2b+=int(v==2)
            if v>u: imp.append(p)
            elif v<u: wor.append(p)
            else: same.append(p)
        out[f'{A}_to_{B}']={'n_complete':len(comp),'score2_A':s2a,'score2_B':s2b,'score2_diff':s2b-s2a,'improved_n':len(imp),'same_n':len(same),'worse_n':len(wor),'improved_pids':imp,'worse_pids':wor}
    return out
res={'meta':{'design_label':'local_qwen3b_third_family_coarse_judge_probe','post_hoc':True,'confirmatory_supported':0,'inference_status':'exploratory_only','model':'Qwen2.5-3B-Instruct fp16 greedy single-digit','datasets':3,'items':210,'no_p_ci_bootstrap':True,'notes':'third family independent of DeepSeek/Hy4.1 gold/generator; 3B weak; single run; only score 0/1/2; not human; no pooling'},'datasets':{}}
ALL=0; ALLV=0
for name in ['P2R21','P2R23C','P2R25']:
    ds=q['datasets'][name]; items=ds['items']; sc={x['jid']:{'score':x['score'],'arm':x['arm'],'pid':x['pid']} for x in items}
    D1={j:maps[name][j]['D1'] for j in maps[name]}; H1={j:maps[name][j]['H1'] for j in maps[name]}; Q={j:sc[j]['score'] for j in sc}
    valid=[j for j in sc if Q[j] is not None]
    assert len(valid)==ds['n_valid']
    ALL+=ds['n']; ALLV+=ds['n_valid']
    d={'n':ds['n'],'n_valid':ds['n_valid'],'n_na':ds['n_na'],'parse_rate_pct':round(100*ds['n_valid']/ds['n'],2),'qwen_arm_summaries':arm_summ(sc),'qwen_pair_diffs':pair_diffs(sc),'agreements':{'Qwen_vs_D1':agree(Q,D1,valid),'Qwen_vs_H1':agree(Q,H1,valid),'D1_vs_H1':agree(D1,H1,valid)},'qwen_raw_counts':{'0':sum(1 for x in items if x['raw']=='0'),'1':sum(1 for x in items if x['raw']=='1'),'2':sum(1 for x in items if x['raw']=='2'),'other':sum(1 for x in items if x['score'] is None)}}
    res['datasets'][name]=d
    print('===',name,'n',ds['n'],'valid',ds['n_valid'],'parse',d['parse_rate_pct'])
    print(' QWEN arms',{a:d['qwen_arm_summaries'][a]['score2_n'] for a in ARMS},{a:d['qwen_arm_summaries'][a]['mean'] for a in ARMS})
    for k,v in d['agreements'].items(): print(' ',k,'exact',v['exact_n'],v['exact_pct'],'adj',v['adjacent_pct'],'dir',v['direction_agree_pct'],'ge1',v['direction_ge1_pct'],'qwk',v['qwk_quadratic'],'lin',v['qwk_linear'],'unw',v['kappa_unweighted'],'marg',v['marginals_rows'],v['marginals_cols'])
    print(' pair diffs',{k:(v['score2_diff'],v['improved_n'],v['same_n'],v['worse_n']) for k,v in d['qwen_pair_diffs'].items()})
res['meta']['valid_total']=ALLV; res['meta']['total']=ALL; res['meta']['parse_rate_total_pct']=round(100*ALLV/ALL,2)
json.dump(res,open('p2r33_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('TOTAL',ALLV,ALL,res['meta']['parse_rate_total_pct'])
