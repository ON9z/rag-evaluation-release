# -*- coding: utf-8 -*-
import json,pathlib,re,math,random,collections,statistics
OUT=pathlib.Path('.')
mp=json.loads((OUT/'answer_nr_judge_mapping.json').read_text(encoding='utf-8'))
allrows={}
for i in range(1,9):
    s=(OUT/f'answer_judge_nr_reply_{i}.md').read_text(encoding='utf-8')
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
            except Exception as e: print('parse error',i,e)
    print('batch',i,'items',len(arr) if arr else 0)
    for x in arr or []:
        jid=x.get('jid'); allrows[jid]={**x,'arm':mp.get(jid,{}).get('arm'),'qid':mp.get(jid,{}).get('qid')}
missing=[j for j in mp if j not in allrows]; print('missing',missing)
def num(v):
    try: return float(v)
    except Exception: return None
by_arm=collections.defaultdict(dict)
for jid,x in allrows.items():
    if x['arm']: by_arm[x['arm']][x['qid']]={'correctness':num(x.get('correctness')),'faithfulness':num(x.get('faithfulness')),'citation':num(x.get('citation')),'context_sufficiency':x.get('context_sufficiency'),'abstain_appropriate':x.get('abstain_appropriate'),'notes':x.get('notes','')}
summary={}
mech={'oracle':json.load(open('answer_pilot_results.json',encoding='utf-8'))['oracle'],'retrieved':json.load(open('answer_pilot_results.json',encoding='utf-8'))['retrieved_bge_top5'],
      'parametric':json.load(open('answer_nr_parametric_results.json',encoding='utf-8')),'strict':json.load(open('answer_nr_strict_results.json',encoding='utf-8'))}
# merge M/Q oracle/retrieved per-query correctness later; mechanical abstain from respective result files
qres=json.load(open('answer_q_pilot_results.json',encoding='utf-8'))
for arm in ['oracle','retrieved','parametric','strict']:
    d=by_arm[arm]; qs=sorted(d)
    cor=[d[q]['correctness'] for q in qs if d[q]['correctness'] is not None]
    fai=[d[q]['faithfulness'] for q in qs if d[q]['faithfulness'] is not None]
    cit=[d[q]['citation'] for q in qs if d[q]['citation'] is not None]
    summary[arm]={'n_judged':len(qs),'correctness_mean':round(statistics.mean(cor),3) if cor else None,'correctness_median':statistics.median(cor) if cor else None,
                  'faithfulness_mean':round(statistics.mean(fai),3) if fai else None,'faithfulness_n':len(fai),'citation_mean':round(statistics.mean(cit),3) if cit else None,'citation_n':len(cit),
                  'context_sufficiency_true_rate':round(sum(1 for q in qs if d[q]['context_sufficiency'] is True)/len(qs)*100,2) if qs else None,
                  'abstain_appropriate_true_rate':round(sum(1 for q in qs if d[q]['abstain_appropriate'] is True)/len(qs)*100,2) if qs else None}
# mechanical stats per arm from actual answer details
def mech_arm(arm):
    if arm=='parametric': d=mech['parametric']; return {'n':d['n'],'abstain_count':d['abstain_count'],'abstain_rate':d['abstain_rate'],'invalid_citations':d['invalid_citations_count'],'mean_answer_chars':d['mean_answer_chars']}
    if arm=='strict': d=mech['strict']; return {'n':d['n'],'abstain_count':d['abstain_count'],'abstain_rate':d['abstain_rate'],'invalid_citations':d['invalid_citations_count'],'mean_answer_chars':d['mean_answer_chars']}
    # oracle/retrieved M+Q
    n=0; ab=0; inv=0; chars=0
    for data,key in [(json.load(open('answer_pilot_results.json',encoding='utf-8')),'oracle' if arm=='oracle' else 'retrieved_bge_top5'),(qres,'oracle' if arm=='oracle' else 'retrieved_bge_top5')]:
        for x in data[key]['details']:
            n+=1; ab+=int(bool(x['abstain'])); inv+=len(x.get('invalid_cited_ids',[])); chars+=len(x.get('answer',''))
    return {'n':n,'abstain_count':ab,'abstain_rate':round(ab/n*100,2),'invalid_citations':inv,'mean_answer_chars':round(chars/n,1)}
# paired contrasts
def boot_ci(diffs,B=5000,seed=20261224):
    rng=random.Random(seed); n=len(diffs); bs=sorted(sum(diffs[rng.randrange(n)] for _ in range(n))/n for _ in range(B))
    return [round(bs[int(.025*(B-1))],3),round(bs[int(.975*(B-1))],3)]
contrasts={}
for a,b in [('parametric','oracle'),('parametric','retrieved'),('retrieved','oracle'),('strict','oracle')]:
    qs=sorted(set(by_arm[a])&set(by_arm[b])); diffs=[by_arm[a][q]['correctness']-by_arm[b][q]['correctness'] for q in qs]
    contrasts[f'{a}_minus_{b}']={'n':len(qs),'mean_diff':round(statistics.mean(diffs),3),'median_diff':statistics.median(diffs),'better':sum(1 for x in diffs if x>0),'worse':sum(1 for x in diffs if x<0),'tie':sum(1 for x in diffs if x==0),'paired_bootstrap_ci95':boot_ci(diffs),'per_query':{q:by_arm[a][q]['correctness']-by_arm[b][q]['correctness'] for q in qs}}
# doc reuse for 16 q
ann={json.loads(l)['id']:json.loads(l) for l in open('queries_multi39_annotated.jsonl',encoding='utf-8') if l.strip()}
qids=sorted(by_arm['oracle']); docs=collections.Counter()
for q in qids:
    for d in set(u['doc_id'] for u in ann[q]['required_quotes']): docs[d]+=1
aut={'n_queries':len(qids),'unique_docs':len(docs),'docs_reused_ge2':sum(1 for v in docs.values() if v>=2),'max_reuse':max(docs.values()) if docs else 0,'doc_counts':dict(docs)}
out={'judge':'DeepSeek deepseek-v4-flash API; self-family LLM-only exploratory; no human kappa','rubric':'answer_eval_rubric v2 + empty-context N/A citation/faithfulness rule','summary':summary,'mechanical':{arm:mech_arm(arm) for arm in ['oracle','retrieved','parametric','strict']},'paired_correctness':contrasts,'doc_reuse_16':aut,'rows':allrows,'missing_jids':missing}
(OUT/'answer_nr_judge_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k not in ('rows',)},ensure_ascii=False,indent=2))
