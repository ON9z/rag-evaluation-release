# -*- coding: utf-8 -*-
import json,pathlib,re,collections,statistics
OUT=pathlib.Path('.')
mp=json.loads((OUT/'answer_nr_judge_mapping.json').read_text(encoding='utf-8'))
def parse_replies(prefix,n=8):
    rows={}
    for i in range(1,n+1):
        p=OUT/(f'{prefix}_{i}_retry.md' if (prefix=='answer_judge_v32_hy41_reply' and i==1 and (OUT/f'{prefix}_{i}_retry.md').exists()) else f'{prefix}_{i}.md')
        if not p.exists(): continue
        s=p.read_text(encoding='utf-8'); tail=s.rsplit('## 顾问答复',1)[-1] if '## 顾问答复' in s else s
        arr=None
        for m in re.finditer(r'\[\s*\{.*?\}\s*\]',tail,flags=re.S):
            try:
                v=json.loads(m.group(0))
                if isinstance(v,list) and v and any(isinstance(x,dict) and 'jid' in x for x in v): arr=v
            except Exception: pass
        if arr is None:
            m=re.search(r'\[\s*\{.*\}\s*\]',tail,flags=re.S)
            if m:
                try: arr=json.loads(m.group(0))
                except Exception as e: print('parse err',prefix,i,e)
        if not arr: print('NO ARRAY',prefix,i); continue
        for x in arr:
            if x.get('jid'): rows[x['jid']]=x
    return rows
def num(v):
    if v is None: return None
    try: return float(v)
    except Exception: return None
old_ds=json.loads((OUT/'answer_nr_judge_results.json').read_text(encoding='utf-8'))['rows']
old_mm=json.loads((OUT/'answer_nr_judge_minimax_results.json').read_text(encoding='utf-8'))['rows']
old_hy=json.loads((OUT/'answer_nr_judge_hy41_results.json').read_text(encoding='utf-8'))['rows']
new_hy=parse_replies('answer_judge_v32_hy41_reply')
new_ds=parse_replies('answer_judge_v32_deepseek_reply')
print('new_hy',len(new_hy),'new_ds',len(new_ds))
def rows_summary(rows):
    by=collections.defaultdict(dict)
    for jid,x in rows.items():
        if jid not in mp: continue
        arm=mp[jid]['arm']; qid=mp[jid]['qid']
        by[arm][qid]={'correctness':num(x.get('correctness')),'faithfulness':num(x.get('faithfulness')),'citation':num(x.get('citation')),'context_sufficiency':x.get('context_sufficiency'),'abstain_appropriate':x.get('abstain_appropriate')}
    out={}
    for arm in ['oracle','retrieved','parametric','strict']:
        d=by[arm]; qs=sorted(d); cor=[d[q]['correctness'] for q in qs if d[q]['correctness'] is not None]; fai=[d[q]['faithfulness'] for q in qs if d[q]['faithfulness'] is not None]; cit=[d[q]['citation'] for q in qs if d[q]['citation'] is not None]
        out[arm]={'n':len(qs),'correctness_mean':round(statistics.mean(cor),3) if cor else None,'faithfulness_mean':round(statistics.mean(fai),3) if fai else None,'citation_mean':round(statistics.mean(cit),3) if cit else None,'context_sufficiency_true_rate':round(sum(1 for q in qs if d[q]['context_sufficiency'] is True)/len(qs)*100,2) if qs else None,'abstain_appropriate_true_rate':round(sum(1 for q in qs if d[q]['abstain_appropriate'] is True)/len(qs)*100,2) if qs else None}
    return out,by
def qwk(a,b,K=4):
    n=len(a); O=[[0]*K for _ in range(K)]
    for x,y in zip(a,b): O[int(x)][int(y)]+=1
    A=[sum(O[i]) for i in range(K)]; B=[sum(O[i][j] for i in range(K)) for j in range(K)]
    E=[[A[i]*B[j]/n for j in range(K)] for i in range(K)]
    numv=den=0.0
    for i in range(K):
        for j in range(K):
            w=((i-j)**2)/((K-1)**2); numv+=w*O[i][j]; den+=w*E[i][j]
    return round(1-numv/den,4) if den else None
def paired(old,new):
    qs=sorted(set(old)&set(new)); a=[num(old[j].get('correctness')) for j in qs]; b=[num(new[j].get('correctness')) for j in qs]
    pairs=[(x,y) for x,y in zip(a,b) if x is not None and y is not None]
    diffs=[y-x for x,y in pairs]
    return {'n':len(pairs),'old_mean':round(statistics.mean(x for x,_ in pairs),3) if pairs else None,'new_mean':round(statistics.mean(y for _,y in pairs),3) if pairs else None,'mean_diff_new_minus_old':round(statistics.mean(diffs),3) if diffs else None,'better':sum(d>0 for d in diffs),'worse':sum(d<0 for d in diffs),'tie':sum(d==0 for d in diffs),'exact':sum(x==y for x,y in pairs),'within1':sum(abs(x-y)<=1 for x,y in pairs),'qwk':qwk([x for x,_ in pairs],[y for _,y in pairs]) if pairs else None}
summ={}; bys={}
for name,rows in [('old_deepseek',old_ds),('old_minimax',old_mm),('old_hy41',old_hy),('v32_hy41',new_hy),('v32_deepseek',new_ds)]:
    s,by=rows_summary(rows); summ[name]=s; bys[name]=by
rank={}
for name,s in summ.items():
    rank[name]=sorted(['oracle','retrieved','parametric','strict'],key=lambda a:-(s[a]['correctness_mean'] or -1))
out={'rubric_old':'v2 human scoring conventions (current)','rubric_new':'v3.2 operational human-perspective rubric','summaries':summ,'rank_orders':rank,
     'paired_old_vs_v32_hy41':paired(old_hy,new_hy),'paired_old_vs_v32_deepseek':paired(old_ds,new_ds),
     'panel_old_3judge':{'DeepSeek':'same family as generator (secondary)','MiniMax-M4':'independent family','Hy4.1 flash':'independent family','n_independent_families':2},
     'panel_v32':{'Hy4.1 flash':'independent family primary (1 family)','DeepSeek':'same family secondary','n_independent_families':1},
     'gate_d_status':'limited_two_family_on_old_rubric / single_independent_family_on_v32; not full Gate D pass; LLM-only no human kappa'}
(OUT/'gate_d_v32_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='summaries'},ensure_ascii=False,indent=2))
