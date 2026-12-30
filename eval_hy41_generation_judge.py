# -*- coding: utf-8 -*-
import json,pathlib,re,collections,statistics
OUT=pathlib.Path('.')
mp=json.loads((OUT/'answer_hy41_judge_mapping.json').read_text(encoding='utf-8'))
ds_gen=json.loads((OUT/'answer_nr_judge_results.json').read_text(encoding='utf-8'))['rows']
rows={}
for i in range(1,9):
    s=(OUT/f'answer_hy41_judge_reply_{i}.md').read_text(encoding='utf-8')
    tail=s.rsplit('## 顾问答复',1)[-1]
    blocks=re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I)
    arr=None
    for b in blocks:
        try:
            v=json.loads(b)
            if isinstance(v,list): arr=v; break
        except Exception: pass
    if arr is None:
        m=re.search(r'\[\s*\{.*?\}\s*\]',tail,flags=re.S)
        if m:
            try: arr=json.loads(m.group(0))
            except Exception as e: print('parse err',i,e)
    print('batch',i,'items',len(arr) if arr else 0)
    for x in arr or []:
        jid=x.get('jid'); rows[jid]={**x,'arm':mp.get(jid,{}).get('arm'),'qid':mp.get(jid,{}).get('qid')}
missing=[j for j in mp if j not in rows]; print('missing',missing)
def num(v):
    if v is None: return None
    try: return float(v)
    except Exception: return None
by_arm=collections.defaultdict(dict)
for jid,x in rows.items():
    if not x['arm']: continue
    by_arm[x['arm']][x['qid']]={'correctness':num(x.get('correctness')),'faithfulness':num(x.get('faithfulness')),'citation':num(x.get('citation')),'context_sufficiency':x.get('context_sufficiency'),'abstain_appropriate':x.get('abstain_appropriate'),'notes':x.get('notes','')}
summary={}
for arm in ['oracle','retrieved','parametric','strict']:
    d=by_arm[arm]; qs=sorted(d); cor=[d[q]['correctness'] for q in qs if d[q]['correctness'] is not None]; fai=[d[q]['faithfulness'] for q in qs if d[q]['faithfulness'] is not None]; cit=[d[q]['citation'] for q in qs if d[q]['citation'] is not None]
    summary[arm]={'n':len(qs),'correctness_mean':round(statistics.mean(cor),3) if cor else None,'correctness_median':statistics.median(cor) if cor else None,'faithfulness_mean':round(statistics.mean(fai),3) if fai else None,'citation_mean':round(statistics.mean(cit),3) if cit else None,'context_sufficiency_true_rate':round(sum(1 for q in qs if d[q]['context_sufficiency'] is True)/len(qs)*100,2) if qs else None,'abstain_appropriate_true_rate':round(sum(1 for q in qs if d[q]['abstain_appropriate'] is True)/len(qs)*100,2) if qs else None}
contrasts={}
for a,b in [('parametric','oracle'),('parametric','retrieved'),('retrieved','oracle'),('strict','oracle')]:
    qs=sorted(set(by_arm[a])&set(by_arm[b])); diffs=[by_arm[a][q]['correctness']-by_arm[b][q]['correctness'] for q in qs]
    contrasts[f'{a}_minus_{b}']={'mean_diff':round(statistics.mean(diffs),3),'median_diff':statistics.median(diffs),'better':sum(x>0 for x in diffs),'worse':sum(x<0 for x in diffs),'tie':sum(x==0 for x in diffs)}
# compare generator arms by same judge DeepSeek: average per-query DeepSeek-generator judge correctness from previous file (need map by arm/qid)
old_by_arm=collections.defaultdict(dict)
for jid,x in ds_gen.items():
    if x.get('arm') and x.get('qid'): old_by_arm[x['arm']][x['qid']]=num(x.get('correctness'))
gen_compare={}
for arm in ['oracle','retrieved','parametric','strict']:
    qs=sorted(set(by_arm[arm])&set(old_by_arm[arm])); diffs=[by_arm[arm][q]['correctness']-old_by_arm[arm][q] for q in qs]
    gen_compare[arm]={'n':len(qs),'hy41_minus_deepseek_mean':round(statistics.mean(diffs),3),'better':sum(x>0 for x in diffs),'worse':sum(x<0 for x in diffs),'tie':sum(x==0 for x in diffs)}
mech=json.load(open('answer_hy41_results.json',encoding='utf-8'))
out={'generator':'Hy4.1 flash WorkBuddy UI (user-specified; 8/8 outputs label verified)','judge':'DeepSeek deepseek-v4-flash API (independent from Hy4.1 generator; same-family as earlier DeepSeek generator; LLM-only no human kappa; --allow-peak used)','summary':summary,'mechanical':{a:{k:mech[a][k] for k in ['n','abstain_count','abstain_rate','nonempty_count','invalid_citations_count','mean_answer_chars']} for a in mech},'paired_correctness':contrasts,'generator_compare_hy41_vs_deepseek_same_judge':gen_compare,'rows':rows,'missing':missing}
(OUT/'answer_hy41_judge_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},ensure_ascii=False,indent=2))
