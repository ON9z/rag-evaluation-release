# -*- coding: utf-8 -*-
import json,pathlib,re,collections,statistics
OUT=pathlib.Path('.')
mp=json.loads((OUT/'answer_nr_judge_mapping.json').read_text(encoding='utf-8'))
ds=json.loads((OUT/'answer_nr_judge_results.json').read_text(encoding='utf-8'))['rows']
mm=json.loads((OUT/'answer_nr_judge_minimax_results.json').read_text(encoding='utf-8'))['rows']
hy={}
for i in range(1,9):
    s=(OUT/f'answer_judge_nr_hy41_reply_{i}.md').read_text(encoding='utf-8')
    tail=s.rsplit('已消耗',1)[0]
    m=re.search(r'\[\s*\{.*\}\s*\]',tail,flags=re.S)
    arr=None
    if m:
        try: arr=json.loads(m.group(0))
        except Exception as e: print('parse err',i,str(e)[:100])
    if arr is None:
        m=re.search(r'\[\s*\{.*?\}\s*\]',tail,flags=re.S)
        if m:
            try: arr=json.loads(m.group(0))
            except Exception: pass
    print('batch',i,'items',len(arr) if arr else 0)
    for x in arr or []:
        if x.get('jid'): hy[x['jid']]=x
missing=[j for j in mp if j not in hy]; print('missing',missing)
def num(v):
    if v is None: return None
    try: return float(v)
    except Exception: return None
by_arm=collections.defaultdict(dict); hy_rows={}
for jid,x in hy.items():
    arm=mp.get(jid,{}).get('arm'); qid=mp.get(jid,{}).get('qid')
    if not arm: continue
    r={'qid':qid,'arm':arm,'correctness':num(x.get('correctness')),'faithfulness':num(x.get('faithfulness')),'citation':num(x.get('citation')),'context_sufficiency':x.get('context_sufficiency'),'abstain_appropriate':x.get('abstain_appropriate'),'notes':x.get('notes','')}
    by_arm[arm][qid]=r; hy_rows[jid]=r
summary={}
for arm in ['oracle','retrieved','parametric','strict']:
    d=by_arm[arm]; qs=sorted(d); cor=[d[q]['correctness'] for q in qs if d[q]['correctness'] is not None]; fai=[d[q]['faithfulness'] for q in qs if d[q]['faithfulness'] is not None]; cit=[d[q]['citation'] for q in qs if d[q]['citation'] is not None]
    summary[arm]={'n':len(qs),'correctness_mean':round(statistics.mean(cor),3) if cor else None,'correctness_median':statistics.median(cor) if cor else None,'faithfulness_mean':round(statistics.mean(fai),3) if fai else None,'faithfulness_n':len(fai),'citation_mean':round(statistics.mean(cit),3) if cit else None,'citation_n':len(cit),'context_sufficiency_true_rate':round(sum(1 for q in qs if d[q]['context_sufficiency'] is True)/len(qs)*100,2) if qs else None,'abstain_appropriate_true_rate':round(sum(1 for q in qs if d[q]['abstain_appropriate'] is True)/len(qs)*100,2) if qs else None}
def agreement(A,B):
    ag=collections.Counter(); qq=[]
    for jid in sorted(set(A)&set(B)):
        a=A[jid]; b=B[jid]; ca=num(a.get('correctness')); cb=num(b.get('correctness')); qq.append((ca,cb))
        if ca==cb: ag['correctness_exact']+=1
        if ca is not None and cb is not None and abs(ca-cb)<=1: ag['correctness_within1']+=1
        for k in ['faithfulness','citation','context_sufficiency','abstain_appropriate']:
            va=a.get(k); vb=b.get(k)
            if va is None and vb is None: ag[k+'_both_null']+=1
            elif va is not None and vb is not None:
                ag[k+'_n']+=1; ag[k+'_exact']+= (va==vb)
        ag['n_pairs']+=1
    return dict(ag),qq
def qwk(a,b,K=4):
    n=len(a); O=[[0]*K for _ in range(K)]
    for x,y in zip(a,b): O[int(x)][int(y)]+=1
    A=[sum(O[i]) for i in range(K)]; B=[sum(O[i][j] for i in range(K)) for j in range(K)]
    E=[[A[i]*B[j]/n for j in range(K)] for i in range(K)]
    num=den=0.0
    for i in range(K):
        for j in range(K):
            w=((i-j)**2)/((K-1)**2); num+=w*O[i][j]; den+=w*E[i][j]
    return round(1-num/den,4) if den else None
ag_ds,qq1=agreement(ds,hy_rows); ag_mm,qq2=agreement(mm,hy_rows)
contrasts={}
for a,b in [('parametric','oracle'),('parametric','retrieved'),('retrieved','oracle'),('strict','oracle')]:
    qs=sorted(set(by_arm[a])&set(by_arm[b])); diffs=[by_arm[a][q]['correctness']-by_arm[b][q]['correctness'] for q in qs]
    contrasts[f'{a}_minus_{b}']={'mean_diff':round(statistics.mean(diffs),3),'median_diff':statistics.median(diffs),'better':sum(x>0 for x in diffs),'worse':sum(x<0 for x in diffs),'tie':sum(x==0 for x in diffs)}
out={'judge':'Hy4.1 flash WorkBuddy UI (user-specified); independent family from DeepSeek generator; LLM-only no human kappa; JID- blinded; 8/8 batches label check','n_pairs':len(hy_rows),'summary':summary,'agreement_vs_deepseek':ag_ds,'qwk_vs_deepseek':qwk([x for x,_ in qq1 if x is not None and _ is not None],[y for _,y in qq1 if x is not None and y is not None]) if False else None,'agreement_vs_minimax':ag_mm,'paired_correctness':contrasts,'rows':hy_rows,'missing':missing}
# fix qwk pairs properly
p1=[(x,y) for x,y in qq1 if x is not None and y is not None]; p2=[(x,y) for x,y in qq2 if x is not None and y is not None]
out['qwk_vs_deepseek']=qwk([x for x,_ in p1],[y for _,y in p1]); out['qwk_vs_minimax']=qwk([x for x,_ in p2],[y for _,y in p2])
(OUT/'answer_nr_judge_hy41_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},ensure_ascii=False,indent=2))
