# -*- coding: utf-8 -*-
import json,hashlib
from collections import Counter,defaultdict
res=json.load(open('p2r17c_judge_results.json',encoding='utf-8'))['records']
ctx=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
gold=json.load(open('p2r11_gold_units.json',encoding='utf-8'))
units=defaultdict(list)
for u in gold['units']: units[u['pid']].append(u)
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']
by={}
for a in ARMS:
    by[a]={}
    for jid,x in res.items():
        if x['arm']==a: by[a][x['pid']]=x
    assert len(by[a])==24
# summaries
summ={}
for a in ARMS:
    recs=[by[a][p] for p in pids]
    summ[a]={'arm':a,'n':24,'score_counts':{str(s):sum(1 for x in recs if x['score']==s) for s in (0,1,2)},
             'mean_score':round(sum(x['score'] for x in recs)/24,4),
             'both_sides':sum(1 for x in recs if x['both_sides']),
             'difference_correct':sum(1 for x in recs if x['difference_correct']),
             'hallucinated_or_unsupported':sum(1 for x in recs if x['hallucinated_or_unsupported']),
             'refusal_or_empty':sum(1 for x in recs if x['refusal_or_empty'])}
# transitions
pairs=[('NO_CONTEXT','BASE5'),('BASE5','RERANK5'),('BASE5','FUSE5'),('RERANK5','FUSE5'),('BASE5','ORACLE2'),('FUSE5','ORACLE2')]
trans={}
for a,b in pairs:
    c=Counter((by[a][p]['score'],by[b][p]['score']) for p in pids)
    trans[f'{a}_to_{b}']={'matrix':{f'{i}->{j}':c[(i,j)] for i in (0,1,2) for j in (0,1,2)},
                          'delta_mean':round(sum(by[b][p]['score']-by[a][p]['score'] for p in pids)/24,4),
                          'improved':sum(1 for p in pids if by[b][p]['score']>by[a][p]['score']),
                          'same':sum(1 for p in pids if by[b][p]['score']==by[a][p]['score']),
                          'worse':sum(1 for p in pids if by[b][p]['score']<by[a][p]['score'])}
# coverage x score=2 for BASE/RERANK/FUSE; ORACLE coverage=1
cov2={}
for a in ['BASE5','RERANK5','FUSE5','ORACLE2']:
    tab=Counter()
    for p in pids:
        cov=ctx[p][a]['coverage_all5']
        tab[(int(cov),int(by[a][p]['score']==2))]+=1
    cov2[a]={'matrix':{f'cov{c}_score2_{s}':tab[(c,s)] for c in (0,1) for s in (0,1)},
             'all5_1_score_lt2':[p for p in pids if ctx[p][a]['coverage_all5']==1 and by[a][p]['score']<2],
             'all5_0_score2':[p for p in pids if ctx[p][a]['coverage_all5']==0 and by[a][p]['score']==2]}
# per query table
per_query=[]
for p in pids:
    row={'pid':p,'query':bank[p]['query']}
    for a in ARMS:
        x=by[a][p]
        row[a]={'score':x['score'],'both_sides':x['both_sides'],'difference_correct':x['difference_correct'],'hallucinated':x['hallucinated_or_unsupported'],'refusal_or_empty':x['refusal_or_empty'],'coverage_all5':ctx[p][a]['coverage_all5'],'reason':x['reason']}
    per_query.append(row)
flags=json.load(open('p2r17c_exposure_flags.json',encoding='utf-8'))
out={'meta':{'design_label':'answer_layer_exploratory_diagnostic_corrected_v2','blind_to_trigger_evidence':False,'p2r13_result_visible':True,'p2r15_result_visible':True,
 'design_origin':'post_hoc_after_p2r15_and_p2r17_stops','researcher_df':'unaccounted_post_hoc_design_selection','confirmatory_supported':0,'inference_status':'exploratory_only',
 'judge_model':'Hy4.1 flash single LLM; arm-label blind; NOT human gold/answer accuracy; gold_answer is DeepSeek author LLM answer; generator DeepSeek v4 flash (same model as bank author)',
 'n':24,'arms':ARMS,'no_p':True,'no_ci':True,'no_bootstrap':True,'exposure_flags':{a:sum(1 for p in pids if flags[a][p]) for a in ARMS},
 'oracle2_note':'ORACLE2 = 2 chunks vs top5 5 chunks; length mismatch; only oracle availability reference, not equal-budget upper bound/deployable'},
 'arm_summaries':summ,'transitions':trans,'coverage_x_score2':cov2,'per_query':per_query}
json.dump(out,open('p2r17c_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(summ,ensure_ascii=False,indent=2))
print('transitions:')
for k,v in trans.items(): print(k,'delta_mean',v['delta_mean'],'improved/same/worse',v['improved'],v['same'],v['worse'],'matrix',v['matrix'])
print('cov2:')
for k,v in cov2.items(): print(k,v['matrix'],'all5=1 score<2',len(v['all5_1_score_lt2']),'all5=0 score2',len(v['all5_0_score2']))
print('exposure',out['meta']['exposure_flags'])
