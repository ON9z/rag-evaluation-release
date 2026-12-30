# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
jmap={x['jid']:x for x in json.load(open('p2r18b_jid_map.json',encoding='utf-8'))['mapping']}
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
def extract(txt):
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',txt,flags=re.S)
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0] and 'score' in v[0]: return v
        except Exception: pass
    raise SystemExit('parse fail')
rec={}
for bi,b in enumerate(jb,1):
    t=pathlib.Path(f'p2r18b_judge_reply_{bi}.md').read_text(encoding='utf-8')
    ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t)
    assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I),(bi,ms[-1:])
    arr=extract(t); exp=[x['jid'] for x in b]; assert [x['jid'] for x in arr]==exp,(bi,[x['jid'] for x in arr],exp)
    for x in arr:
        assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'},(bi,x)
        assert x['score'] in (0,1,2) and isinstance(x['score'],int)
        for k in ['both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty']: assert isinstance(x[k],bool)
        assert isinstance(x['missing_key_points'],list)
        jid=x['jid']; assert jid not in rec
        rec[jid]={**x,'batch':bi,'arm':jmap[jid]['arm'],'pid':jmap[jid]['pid']}
assert len(rec)==48
by={a:{x['pid']:x for x in rec.values() if x['arm']==a} for a in ['ORACLE2','ORACLE_DOCS']}
assert all(len(by[a])==24 for a in by)
summ={}
for a in ['ORACLE2','ORACLE_DOCS']:
    r=[by[a][p] for p in pids]; c=Counter(x['score'] for x in r)
    summ[a]={'n':24,'score_counts':{str(s):c[s] for s in (0,1,2)},'mean_score':round(sum(x['score'] for x in r)/24,4),
             'both_sides':sum(1 for x in r if x['both_sides']),'difference_correct':sum(1 for x in r if x['difference_correct']),
             'hallucinated_or_unsupported':sum(1 for x in r if x['hallucinated_or_unsupported']),'refusal_or_empty':sum(1 for x in r if x['refusal_or_empty'])}
mat=Counter((by['ORACLE2'][p]['score'],by['ORACLE_DOCS'][p]['score']) for p in pids)
primary={'score2_oracle2':summ['ORACLE2']['score_counts']['2'],'score2_oracle_docs':summ['ORACLE_DOCS']['score_counts']['2'],
         'score2_diff':summ['ORACLE_DOCS']['score_counts']['2']-summ['ORACLE2']['score_counts']['2'],
         'matrix':{f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)},
         'improved_pids':[p for p in pids if by['ORACLE_DOCS'][p]['score']>by['ORACLE2'][p]['score']],
         'same_pids':[p for p in pids if by['ORACLE_DOCS'][p]['score']==by['ORACLE2'][p]['score']],
         'worse_pids':[p for p in pids if by['ORACLE_DOCS'][p]['score']<by['ORACLE2'][p]['score']],
         'mean_delta_score':round(sum(by['ORACLE_DOCS'][p]['score']-by['ORACLE2'][p]['score'] for p in pids)/24,4)}
old=json.load(open('p2r17c_judge_results.json',encoding='utf-8'))['records']
old2={x['pid']:x['score'] for x in old.values() if x['arm']=='ORACLE2'}
assert len(old2)==24
cm=Counter((old2[p],by['ORACLE2'][p]['score']) for p in pids)
cons={'matrix_old_vs_new':{f'{i}->{j}':cm[(i,j)] for i in (0,1,2) for j in (0,1,2)},
      'exact_agree_n':sum(cm[(s,s)] for s in (0,1,2)),'n':24,
      'dir_agree_n':sum(1 for p in pids if (old2[p]==2)==(by['ORACLE2'][p]['score']==2))}
per_query=[{'pid':p,'old_oracle2_score':old2[p],'new_oracle2_score':by['ORACLE2'][p]['score'],'oracle_docs_score':by['ORACLE_DOCS'][p]['score'],
            'oracle2_reason':by['ORACLE2'][p]['reason'],'oracle_docs_reason':by['ORACLE_DOCS'][p]['reason'],
            'oracle2_missing':by['ORACLE2'][p]['missing_key_points'],'oracle_docs_missing':by['ORACLE_DOCS'][p]['missing_key_points']} for p in pids]
out={'meta':{'design_label':'answer_layer_oracle_docs_vs_oracle2_corrected_run','blind_to_trigger_evidence':False,'p2r17c_result_visible':True,'p2r18_stop_visible':True,
 'design_origin':'post_hoc_after_p2r17c_and_p2r18_stop','researcher_df':'unaccounted_post_hoc_design_selection','confirmatory_supported':0,'inference_status':'exploratory_only',
 'judge_model':'Hy4.1 flash single LLM; arm-label blind; not human gold/answer accuracy','generator':'DeepSeek v4 flash (same model as bank author)','n':24,'pairs':48,
 'judge_batches':8,'retries_used':0,'attempts':'all 8 batches valid on attempt 1',
 'oracle_note':'ORACLE_DOCS=8-11 chunks/3383-5168 chars vs ORACLE2=2 chunks/~1155 chars vs top5=5 chunks; unequal budget; not deployable/causal; paired by pid across batches in same run, not same prompt'},
 'arm_summaries':summ,'primary_paired':primary,'old_oracle2_consistency':cons,'per_query':per_query}
json.dump(out,open('p2r18b_results.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(summ,ensure_ascii=False,indent=2))
print('primary',primary)
print('consistency',cons)
