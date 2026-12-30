# -*- coding: utf-8 -*-
import json,re,pathlib
from collections import Counter
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
jmap={x['jid']:x for x in json.load(open('p2r18b_jid_map.json',encoding='utf-8'))['mapping']}
jids=[x['jid'] for b in jb for x in b]
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
# H0
h18=json.load(open('p2r18b_results.json',encoding='utf-8'))
h0={}
for x in h18['per_query']:
    h0[(x['pid'],'ORACLE2')]=x['new_oracle2_score']; h0[(x['pid'],'ORACLE_DOCS')]=x['oracle_docs_score']
jmap2={}
for x in json.load(open('p2r18b_jid_map.json',encoding='utf-8'))['mapping']: jmap2[x['jid']]=(x['pid'],x['arm'])
H0={j:h0[jmap2[j]] for j in jids}
# D0 from p2r19 replies
D0={}
for bi in range(1,9):
    t=pathlib.Path(f'p2r19_judge_reply_{bi}.md').read_text(encoding='utf-8')
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    assert arr and len(arr)==6
    for x in arr: D0[x['jid']]=x['score']
assert len(D0)==48
def parse_ds(path,exp):
    t=pathlib.Path(path).read_text(encoding='utf-8')
    assert 'model=deepseek-v4-flash' in t.split('\n',1)[0]
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    assert arr and [x['jid'] for x in arr]==exp,(path,len(arr) if arr else None)
    return arr
def parse_hy(path,exp):
    t=pathlib.Path(path).read_text(encoding='utf-8')
    ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t)
    assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I),path
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    assert arr and [x['jid'] for x in arr]==exp,(path,len(arr) if arr else None)
    return arr
D={c:{} for c in ['C1','C2','C3']}; items={}
for cond in ['C1','C2','C3']:
    for bi,b in enumerate(jb,1):
        arr=parse_ds(f'p2r20_judge_reply_{cond}_{bi}.md',[x['jid'] for x in b])
        for x in arr:
            assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
            D[cond][x['jid']]=x['score']; items[(cond,x['jid'])]=x
H3={}; itemsH={}
for bi,b in enumerate(jb,1):
    arr=parse_hy(f'p2r20_judge_reply_H3_{bi}.md',[x['jid'] for x in b])
    for x in arr:
        assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2)
        H3[x['jid']]=x['score']; itemsH[x['jid']]=x
assert len(H3)==48
C0={'H0':H0,'D0':D0}; CND={'D0':D0,'C1':D['C1'],'C2':D['C2'],'C3':D['C3'],'H0':H0,'H3':H3}
def qwk(a,b,weights):
    n=len(a); O=Counter(zip(a,b))
    ca=Counter(a); cb=Counter(b)
    num=0.0; den=0.0
    for i in (0,1,2):
        for j in (0,1,2):
            w=weights[(i,j)]; obs=O[(i,j)]; exp=ca[i]*cb[j]/n
            num+=w*obs; den+=w*exp
    return 1-num/den if den>0 else None
def kappa_unw(a,b):
    n=len(a); O=Counter(zip(a,b)); ca=Counter(a); cb=Counter(b)
    po=sum(O[(i,i)] for i in (0,1,2))/n; pe=sum(ca[i]*cb[i] for i in (0,1,2))/(n*n)
    return (po-pe)/(1-pe) if pe<1 else None
def agree(a,b,sub=None):
    ks=jids if sub is None else sub
    x=[a[k] for k in ks]; y=[b[k] for k in ks]; n=len(x)
    ex=sum(i==j for i,j in zip(x,y)); ad=sum(abs(i-j)<=1 for i,j in zip(x,y))
    dr=sum((i==2)==(j==2) for i,j in zip(x,y)); dg=sum((i>=1)==(j>=1) for i,j in zip(x,y))
    mat=Counter((i,j) for i,j in zip(x,y))
    return {'n':n,'exact_n':ex,'exact_pct':round(100*ex/n,2),'adjacent_n':ad,'adjacent_pct':round(100*ad/n,2),
            'direction_agree_n':dr,'direction_agree_pct':round(100*dr/n,2),'direction_ge1_n':dg,'direction_ge1_pct':round(100*dg/n,2),
            'matrix_rows_to_cols':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},
            'marginals_rows':{str(i):sum(1 for z in x if z==i) for i in (0,1,2)},
            'marginals_cols':{str(j):sum(1 for z in y if z==j) for j in (0,1,2)},
            'qwk_quadratic':round(qwk(x,y,{(i,j):(i-j)**2/4 for i in (0,1,2) for j in (0,1,2)}),4),
            'qwk_linear':round(qwk(x,y,{(i,j):abs(i-j)/2 for i in (0,1,2) for j in (0,1,2)}),4),
            'kappa_unweighted':round(kappa_unw(x,y),4)}
def paired(a):
    out={}; mat=Counter(); imp=[]; same=[]; wor=[]
    for p in pids:
        j2=next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']=='ORACLE2')
        jd=next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']=='ORACLE_DOCS')
        u,v=a[j2],a[jd]; mat[(u,v)]+=1
        if v>u: imp.append(p)
        elif v==u: same.append(p)
        else: wor.append(p)
    out['score2_oracle2']=sum(1 for p in pids if a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']=='ORACLE2')]==2)
    out['score2_oracle_docs']=sum(1 for p in pids if a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']=='ORACLE_DOCS')]==2)
    out['score2_diff']=out['score2_oracle_docs']-out['score2_oracle2']
    out['matrix_oracle2_to_docs']={f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)}
    out['improved_pids']=imp; out['same_pids']=same; out['worse_pids']=wor
    out['mean_delta_score']=round(sum(a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']=='ORACLE_DOCS')]-a[next(j for j in jids if jmap[j]['pid']==p and jmap[j]['arm']=='ORACLE2')] for p in pids)/len(pids),4)
    return out
def arm_summary(a,cond_items=None):
    out={}
    for arm in ['ORACLE2','ORACLE_DOCS']:
        ks=[j for j in jids if jmap[j]['arm']==arm]; c=Counter(a[j] for j in ks)
        d={'n':len(ks),'score_counts':{str(s):c[s] for s in (0,1,2)},'mean_score':round(sum(a[j] for j in ks)/len(ks),4)}
        if cond_items:
            for f in ['both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty']:
                d[f]=sum(1 for j in ks if cond_items[j][f])
        out[arm]=d
    return out
def trans(a,b):
    mat=Counter((a[j],b[j]) for j in jids)
    imp=[jmap[j]['pid']+'|'+jmap[j]['arm'] for j in jids if b[j]>a[j]]
    wor=[jmap[j]['pid']+'|'+jmap[j]['arm'] for j in jids if b[j]<a[j]]
    return {'matrix_from_to':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},'improved_n':len(imp),'same_n':sum(1 for j in jids if b[j]==a[j]),'worse_n':len(wor),'improved_items':imp,'worse_items':wor,'mean_delta':round(sum(b[j]-a[j] for j in jids)/48,4)}
res={'meta':{'design_label':'context_aware_judge_rubric_calibration_diagnostic','blind_to_trigger_evidence':False,'p2r19_result_visible':True,'confirmatory_supported':0,'inference_status':'exploratory_only','items':48,'paired_queries':24,
 'conditions':'D0=P2R-19 DeepSeek ref-only old rubric; C1=DeepSeek ref-only old rubric repeat; C2=DeepSeek context+old rubric; C3=DeepSeek context+clarified rubric; H0=P2R-18B Hy4.1 ref-only old rubric; H3=Hy4.1 context+clarified rubric',
 'judge_calls':'DeepSeek 24 calls (C1/C2/C3 x8), Hy4.1 8 calls (H3); all attempt1 valid; 0 retries; no p/CI/bootstrap; n=48 non-independent'},
 'conditions_summary':{},'agreements':{},'transitions':{},'disagreement_items':[],'originally_9_items':[],'sensitivity':{}}
for name,a in CND.items():
    its=itemsH if name=='H3' else ({f'C{c}':items} if False else None)
    if name=='D0':
        # parse D0 items from p2r19 replies? use scores only for summaries; fields unavailable here
        res['conditions_summary'][name]={'scores':arm_summary(a),'paired':paired(a)}
    elif name in ('C1','C2','C3'):
        d={j:x for (c,j),x in items.items() if c==name}
        res['conditions_summary'][name]={'scores':arm_summary(a),'fields':arm_summary(a,d),'paired':paired(a)}
    elif name=='H3':
        res['conditions_summary'][name]={'scores':arm_summary(a),'fields':arm_summary(a,itemsH),'paired':paired(a)}
    else:
        res['conditions_summary'][name]={'scores':arm_summary(a),'paired':paired(a)}
comps=[('H3_vs_C3','H3','C3'),('H0_vs_D0','H0','D0'),('D0_vs_C1','D0','C1'),('D0_vs_C2','D0','C2'),('C2_vs_C3','C2','C3'),('D0_vs_C3','D0','C3'),('H0_vs_H3','H0','H3'),('H0_vs_C3','H0','C3'),('C1_vs_C2','C1','C2'),('C1_vs_C3','C1','C3')]
for key,x,y in comps: res['agreements'][key]=agree(CND[x],CND[y])
trans_pairs=[('D0_to_C1','D0','C1'),('D0_to_C2','D0','C2'),('D0_to_C3','D0','C3'),('C2_to_C3','C2','C3'),('H0_to_H3','H0','H3'),('C1_to_C2','C1','C2')]
for key,x,y in trans_pairs: res['transitions'][key]=trans(CND[x],CND[y])
p19=json.load(open('p2r19_results.json',encoding='utf-8'))
def row(d): return {k:d[k] for k in ['pid','arm','jid','hy41_score','deepseek_score','hy41_reason','deepseek_reason']}
for x in p19['disagreements']:
    jid=x['jid']; rec=row(x)
    rec.update({'D0':x['deepseek_score'],'C1':D['C1'][jid],'C2':D['C2'][jid],'C3':D['C3'][jid],'H0':x['hy41_score'],'H3':H3[jid]})
    res['disagreement_items'].append(rec)
    if x['hy41_score']==2 and x['deepseek_score']==0: res['originally_9_items'].append(rec)
h3c3_dis=[]
for j in jids:
    if H3[j]!=D['C3'][j]:
        h3c3_dis.append({'jid':j,'pid':jmap[j]['pid'],'arm':jmap[j]['arm'],'H3':H3[j],'C3':D['C3'][j],'H3_reason':itemsH[j]['reason'],'C3_reason':items[f'C3',j]['reason'],'D0':D0[j]})
res['H3_vs_C3_disagreement_items']=h3c3_dis
res['C2_vs_C3_score_identical']=all(D['C2'][j]==D['C3'][j] for j in jids)
res['C2_vs_C3_exact_n']=sum(D['C2'][j]==D['C3'][j] for j in jids)
# sensitivity
b56pids={x['pid'] for b in (jb[4],jb[5]) for x in b}
sub_arm={arm:[j for j in jids if jmap[j]['arm']==arm] for arm in ['ORACLE2','ORACLE_DOCS']}
sub_no56=[j for j in jids if jmap[j]['pid'] not in b56pids]
sub_no14=[j for j in jids if not any(x['jid']==j for x in p19['disagreements'])]
res['sensitivity']={'H3_vs_C3_ORACLE2_only':agree(CND['H3'],CND['C3'],sub_arm['ORACLE2']),'H3_vs_C3_ORACLE_DOCS_only':agree(CND['H3'],CND['C3'],sub_arm['ORACLE_DOCS']),
 'H3_vs_C3_excl_batch56':agree(CND['H3'],CND['C3'],sub_no56),'H3_vs_C3_excl_14disagreement':agree(CND['H3'],CND['C3'],sub_no14),
 'note':'sensitivity descriptive only; subsets post-hoc'}
res['context_keyword_check']=json.load(open('p2r20_context_keyword_check.json',encoding='utf-8'))
item_scores=[]
for j in jids:
    rec={'jid':j,'pid':jmap[j]['pid'],'arm':jmap[j]['arm'],'H0':H0[j],'H3':H3[j],'D0':D0[j],'C1':D['C1'][j],'C2':D['C2'][j],'C3':D['C3'][j],'H3_reason':itemsH[j]['reason'],'C3_reason':items[f'C3',j]['reason']}
    item_scores.append(rec)
res['item_scores']=item_scores

json.dump(res,open('p2r20_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
# concise print
print('agreements:')
for k,v in res['agreements'].items(): print(k,'exact',v['exact_n'],v['exact_pct'],'adj',v['adjacent_pct'],'dir',v['direction_agree_pct'],'qwk',v['qwk_quadratic'],'lin',v['qwk_linear'],'unw',v['kappa_unweighted'])
print('transitions:')
for k,v in res['transitions'].items(): print(k,'imp/same/wor',v['improved_n'],v['same_n'],v['worse_n'],'mean',v['mean_delta'])
for c in ['D0','C1','C2','C3','H0','H3']:
    print(c,'score2',res['conditions_summary'][c]['paired']['score2_oracle2'],res['conditions_summary'][c]['paired']['score2_oracle_docs'],'diff',res['conditions_summary'][c]['paired']['score2_diff'])
print('9 items:')
for x in res['originally_9_items']: print(x['pid'],x['arm'],'H0',x['H0'],'H3',x['H3'],'D0',x['D0'],'C1',x['C1'],'C2',x['C2'],'C3',x['C3'])
print('14 items:')
for x in res['disagreement_items']: print(x['pid'],x['arm'],'H0',x['H0'],'->',x['H3'],'| D0',x['D0'],'C1',x['C1'],'C2',x['C2'],'C3',x['C3'])
print('kw hits',res['context_keyword_check']['any_hit_n'],'/',res['context_keyword_check']['n'])
