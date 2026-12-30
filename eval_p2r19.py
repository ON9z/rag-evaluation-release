# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter,defaultdict
bank_list=json.load(open('p2r10_bank.json',encoding='utf-8')); pids=[q['pid'] for q in bank_list]
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
jmap={x['jid']:x for x in json.load(open('p2r18b_jid_map.json',encoding='utf-8'))['mapping']}
h18=json.load(open('p2r18b_results.json',encoding='utf-8'))
hy={}
for x in h18['per_query']:
    p=x['pid']; hy[(p,'ORACLE2')]=x['new_oracle2_score']; hy[(p,'ORACLE_DOCS')]=x['oracle_docs_score']
def extract(t):
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S)
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0] and 'score' in v[0]: return v
        except Exception: pass
    raise SystemExit('parse fail')
ds={}
for bi,b in enumerate(jb,1):
    t=pathlib.Path(f'p2r19_judge_reply_{bi}.md').read_text(encoding='utf-8')
    hdr=pathlib.Path(f'p2r19_judge_prompts/p2r19_judge_{bi}.md').read_text(encoding='utf-8')
    assert 'model=deepseek-v4-flash' in t, ('model header',bi)
    arr=extract(t); exp=[x['jid'] for x in b]
    assert [x['jid'] for x in arr]==exp,(bi,[x['jid'] for x in arr],exp)
    for x in arr:
        assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'}
        assert x['score'] in (0,1,2) and isinstance(x['score'],int)
        for k in ['both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty']: assert isinstance(x[k],bool)
        jid=x['jid']; ds[jid]={**x,'arm':jmap[jid]['arm'],'pid':jmap[jid]['pid'],'batch':bi}
assert len(ds)==48
# item agreement
mat=Counter()
for jid,x in ds.items():
    mat[(hy[(x['pid'],x['arm'])],x['score'])]+=1
n=48
exact=sum(mat[(i,i)] for i in (0,1,2)); adj=sum(mat[(i,j)] for i in (0,1,2) for j in (0,1,2) if abs(i-j)<=1)
dir_agree=sum(mat[(i,j)] for i in (0,1,2) for j in (0,1,2) if (i==2)==(j==2))
agg_hy=Counter(hy[(x['pid'],x['arm'])] for x in ds.values()); agg_ds=Counter(x['score'] for x in ds.values())
# QWK
w=lambda i,j: ((i-j)**2)/4.0
num=sum(w(i,j)*mat[(i,j)] for i in (0,1,2) for j in (0,1,2))
exp=sum(w(i,j)*(agg_hy[i]*agg_ds[j]/n) for i in (0,1,2) for j in (0,1,2))
qwk=1-num/exp if exp>0 else None
# per-arm deepseek and paired
by={a:{x['pid']:x for x in ds.values() if x['arm']==a} for a in ['ORACLE2','ORACLE_DOCS']}
summ={}
for a in ['ORACLE2','ORACLE_DOCS']:
    r=[by[a][p] for p in pids]; c=Counter(x['score'] for x in r)
    summ[a]={'n':24,'score_counts':{str(s):c[s] for s in (0,1,2)},'mean_score':round(sum(x['score'] for x in r)/24,4),
             'both_sides':sum(1 for x in r if x['both_sides']),'difference_correct':sum(1 for x in r if x['difference_correct']),
             'hallucinated_or_unsupported':sum(1 for x in r if x['hallucinated_or_unsupported']),'refusal_or_empty':sum(1 for x in r if x['refusal_or_empty'])}
pmat=Counter((by['ORACLE2'][p]['score'],by['ORACLE_DOCS'][p]['score']) for p in pids)
paired={'score2_oracle2':summ['ORACLE2']['score_counts']['2'],'score2_oracle_docs':summ['ORACLE_DOCS']['score_counts']['2'],
        'score2_diff':summ['ORACLE_DOCS']['score_counts']['2']-summ['ORACLE2']['score_counts']['2'],
        'matrix':{f'{i}->{j}':pmat[(i,j)] for i in (0,1,2) for j in (0,1,2)},
        'improved_pids':[p for p in pids if by['ORACLE_DOCS'][p]['score']>by['ORACLE2'][p]['score']],
        'same_pids':[p for p in pids if by['ORACLE_DOCS'][p]['score']==by['ORACLE2'][p]['score']],
        'worse_pids':[p for p in pids if by['ORACLE_DOCS'][p]['score']<by['ORACLE2'][p]['score']],
        'mean_delta_score':round(sum(by['ORACLE_DOCS'][p]['score']-by['ORACLE2'][p]['score'] for p in pids)/24,4)}
# Hy4.1 paired diff from P2R-18B
hy_diff=h18['arm_summaries']['ORACLE_DOCS']['score_counts']['2']-h18['arm_summaries']['ORACLE2']['score_counts']['2']
direction={'hy41_score2_diff':hy_diff,'deepseek_score2_diff':paired['score2_diff'],'same_sign_descriptive':(hy_diff>0)==(paired['score2_diff']>0) if hy_diff!=0 and paired['score2_diff']!=0 else None}
# disagreements item list
hy_reason={}
for x in h18['per_query']:
    hy_reason[(x['pid'],'ORACLE2')]=x['oracle2_reason']; hy_reason[(x['pid'],'ORACLE_DOCS')]=x['oracle_docs_reason']
dis=[{'jid':x['jid'],'pid':x['pid'],'arm':x['arm'],'hy41_score':hy[(x['pid'],x['arm'])],'deepseek_score':x['score'],'hy41_reason':hy_reason.get((x['pid'],x['arm']),''),'deepseek_reason':x['reason']} for x in ds.values() if hy[(x['pid'],x['arm'])]!=x['score']]
out={'meta':{'design_label':'second_judge_family_reliability_diagnostic','blind_to_trigger_evidence':False,'p2r18b_result_visible':True,'confirmatory_supported':0,'inference_status':'exploratory_only',
 'judge2':'DeepSeek v4 flash API (same model as generator/bank author; not independent of generator); judge1 Hy4.1 flash single; 48 items from 24 paired queries (non-independent); no p/CI/bootstrap',
 'items':48,'paired_queries':24},
 'inter_judge_agreement':{'n_items':48,'exact_n':exact,'exact_pct':round(100*exact/n,2),'adjacent_n':adj,'adjacent_pct':round(100*adj/n,2),'direction_agree_n':dir_agree,'direction_agree_pct':round(100*dir_agree/n,2),
 'matrix_hy41_rows_deepseek_cols':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},'hy41_marginals':{str(i):agg_hy[i] for i in (0,1,2)},'deepseek_marginals':{str(j):agg_ds[j] for j in (0,1,2)},
 'qwk_quadratic_descriptive':round(qwk,4),'note':'QWK descriptive only; identical rows/cols expected under independence; no CI/p'},
 'deepseek_arm_summaries':summ,'deepseek_paired':paired,'hy41_paired_direction':direction,'disagreements':dis}
json.dump(out,open('p2r19_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out['inter_judge_agreement'],ensure_ascii=False,indent=2))
print(json.dumps(summ,ensure_ascii=False,indent=2))
print('paired',paired)
print('direction',direction)
print('disagreements n',len(dis))
for x in dis: print(x['jid'],x['pid'],x['arm'],x['hy41_score'],'vs',x['deepseek_score'],'|',x['deepseek_reason'][:60])
