# -*- coding: utf-8 -*-
import json,pathlib,re,collections,statistics,math
OUT=pathlib.Path('.')
mp=json.loads((OUT/'answer_nr_judge_mapping.json').read_text(encoding='utf-8'))
ds=json.loads((OUT/'answer_nr_judge_results.json').read_text(encoding='utf-8'))['rows']
mm={}
for i in range(1,9):
    s=(OUT/f'answer_judge_nr_minimax_reply_{i}.md').read_text(encoding='utf-8')
    tail=s.rsplit('已消耗',1)[0]
    # extract JSON array containing jid
    m=re.search(r'\[\s*\{.*?\}\s*\]',tail,flags=re.S)
    arr=None
    if m:
        try: arr=json.loads(m.group(0))
        except Exception: pass
    if arr is None:
        # find between json and ] maybe
        m=re.search(r'\[\s*\{.*\}\s*\]',tail,flags=re.S)
        if m:
            try: arr=json.loads(m.group(0))
            except Exception as e: print('parse err',i,e)
    print('mm batch',i,'items',len(arr) if arr else 0)
    for x in arr or []:
        if x.get('jid'): mm[x['jid']]=x
missing=[j for j in mp if j not in mm]; print('missing',missing)
def num(v):
    if v is None: return None
    try: return float(v)
    except Exception: return None
by_arm=collections.defaultdict(dict); mm_rows={}
for jid,x in mm.items():
    arm=mp.get(jid,{}).get('arm'); qid=mp.get(jid,{}).get('qid')
    if not arm: continue
    r={'qid':qid,'arm':arm,'correctness':num(x.get('correctness')),'faithfulness':num(x.get('faithfulness')),'citation':num(x.get('citation')),'context_sufficiency':x.get('context_sufficiency'),'abstain_appropriate':x.get('abstain_appropriate'),'notes':x.get('notes','')}
    by_arm[arm][qid]=r; mm_rows[jid]=r
summary={}
for arm in ['oracle','retrieved','parametric','strict']:
    d=by_arm[arm]; qs=sorted(d); cor=[d[q]['correctness'] for q in qs if d[q]['correctness'] is not None]; fai=[d[q]['faithfulness'] for q in qs if d[q]['faithfulness'] is not None]; cit=[d[q]['citation'] for q in qs if d[q]['citation'] is not None]
    summary[arm]={'n':len(qs),'correctness_mean':round(statistics.mean(cor),3) if cor else None,'correctness_median':statistics.median(cor) if cor else None,'faithfulness_mean':round(statistics.mean(fai),3) if fai else None,'faithfulness_n':len(fai),'citation_mean':round(statistics.mean(cit),3) if cit else None,'citation_n':len(cit),
                  'context_sufficiency_true_rate':round(sum(1 for q in qs if d[q]['context_sufficiency'] is True)/len(qs)*100,2) if qs else None,'abstain_appropriate_true_rate':round(sum(1 for q in qs if d[q]['abstain_appropriate'] is True)/len(qs)*100,2) if qs else None}
# agreement DeepSeek vs MiniMax on 64 items
pairs=[]; agree=collections.Counter(); qwk_pairs=[]
for jid in sorted(set(ds)&set(mm)):
    a=ds[jid]; b=mm_rows.get(jid)
    if not b: continue
    ca=num(a.get('correctness')); cb=b['correctness']; pairs.append((ca,cb))
    if ca==cb: agree['correctness_exact']+=1
    if ca is not None and cb is not None and abs(ca-cb)<=1: agree['correctness_within1']+=1
    fa=num(a.get('faithfulness')); fb=b['faithfulness']
    if fa is None and fb is None: agree['faith_none_both']+=1
    elif fa is not None and fb is not None:
        agree['faith_n']+=1; agree['faith_exact']+= (fa==fb)
    for k in ['context_sufficiency','abstain_appropriate']:
        if a.get(k)==b.get(k): agree[k+'_exact']+=1
    agree['n_pairs']+=1
# QWK for correctness (ordinal 0-3)
def qwk(a,b,K=4):
    n=len(a); O=[[0]*K for _ in range(K)]
    for x,y in zip(a,b): O[int(x)][int(y)]+=1
    Oa=[[O[i][j] for j in range(K)] for i in range(K)]
    ha=[sum(Oa[i]) for i in range(K)]; hb=[sum(Oa[i][j] for i in range(K)) for j in range(K)]
    E=[[ha[i]*hb[j]/n for j in range(K)] for i in range(K)]
    num=den=0.0
    for i in range(K):
        for j in range(K):
            w=((i-j)**2)/((K-1)**2)
            num+=w*O[i][j]; den+=w*E[i][j]
    return round(1-num/den,4) if den else None
qq=[(x,y) for x,y in pairs if x is not None and y is not None]
qwk_v=qwk([x for x,_ in qq],[y for _,y in qq]) if qq else None
# paired contrasts minimax
contrasts={}
for a,b in [('parametric','oracle'),('parametric','retrieved'),('retrieved','oracle'),('strict','oracle')]:
    qs=sorted(set(by_arm[a])&set(by_arm[b])); diffs=[by_arm[a][q]['correctness']-by_arm[b][q]['correctness'] for q in qs]
    contrasts[f'{a}_minus_{b}']={'mean_diff':round(statistics.mean(diffs),3),'median_diff':statistics.median(diffs),'better':sum(x>0 for x in diffs),'worse':sum(x<0 for x in diffs),'tie':sum(x==0 for x in diffs)}
out={'judge':'MiniMax-M4 WorkBuddy UI; independent family from DeepSeek generator; LLM-only no human kappa; arm-label hidden JIDs; contexts visibility unavoidable','n_pairs':agree['n_pairs'],'summary':summary,'agreement_with_deepseek':dict(agree),'qwk_correctness':qwk_v,'paired_correctness':contrasts,'rows':mm_rows,'missing':missing}
(OUT/'answer_nr_judge_minimax_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},ensure_ascii=False,indent=2))
