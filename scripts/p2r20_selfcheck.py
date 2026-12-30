# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']; exp={b[0]['jid']:b for b in []}
jids=[x['jid'] for b in jb for x in b]; jmap={x['jid']:x for x in json.load(open('p2r18b_jid_map.json',encoding='utf-8'))['mapping']}
def parse(path):
    t=pathlib.Path(path).read_text(encoding='utf-8'); bs=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for b in reversed(bs):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    return arr,t
# parse C1/C2/C3/H3
sc={}; it={}
for cond in ['C1','C2','C3','H3']:
    sc[cond]={}
    for bi,b in enumerate(jb,1):
        arr,t=parse(f'p2r20_judge_reply_{cond}_{bi}.md')
        assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b]
        if cond=='H3':
            ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t)
            assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
        else:
            assert 'model=deepseek-v4-flash' in t.split('\n',1)[0]
        for x in arr:
            assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'} and x['score'] in (0,1,2) and isinstance(x['hallucinated_or_unsupported'],bool) and isinstance(x['both_sides'],bool) and isinstance(x['difference_correct'],bool) and isinstance(x['refusal_or_empty'],bool) and isinstance(x['missing_key_points'],list)
            sc[cond][x['jid']]=x['score']; it[(cond,x['jid'])]=x
for cond in ['C1','C2','C3','H3']: assert len(sc[cond])==48
res=json.load(open('p2r20_results.json',encoding='utf-8'))
# reparse H0
h18=json.load(open('p2r18b_results.json',encoding='utf-8')); h0={}
for x in h18['per_query']: h0[(x['pid'],'ORACLE2')]=x['new_oracle2_score']; h0[(x['pid'],'ORACLE_DOCS')]=x['oracle_docs_score']
H0={j:h0[(jmap[j]['pid'],jmap[j]['arm'])] for j in jids}
# recompute exact/adjacent for key comparisons
def ex(a,b): return sum(a[j]==b[j] for j in jids)
assert ex(sc['H3'],sc['C3'])==res['agreements']['H3_vs_C3']['exact_n']==43
assert ex(sc['H3'],sc['C3'])==43
assert ex(sc['C2'],sc['C3'])==48==res['C2_vs_C3_exact_n'] and res['C2_vs_C3_score_identical']
assert sum(1 for j in jids if sc['C2'][j]>sc['C1'][j])==res['transitions']['C1_to_C2']['improved_n']==19
assert sum(1 for j in jids if sc['C2'][j]<sc['C1'][j])==0
assert sum(1 for j in jids if sc['C3'][j]>sc['C2'][j])==0 and sum(1 for j in jids if sc['C3'][j]<sc['C2'][j])==0
# D0 from p2r19
D0={}
for bi in range(1,9):
    arr,_=parse(f'p2r19_judge_reply_{bi}.md')
    for x in arr: D0[x['jid']]=x['score']
imp=sum(1 for j in jids if sc['C2'][j]>D0[j]); wor=sum(1 for j in jids if sc['C2'][j]<D0[j])
assert imp==18 and wor==0
assert sum(1 for j in jids if sc['H3'][j]>H0[j])==8 and sum(1 for j in jids if sc['H3'][j]<H0[j])==0
# 9 items
n9=0
for x in res['originally_9_items']:
    j=x['jid']; assert sc['C2'][j]==2 and sc['C3'][j]==2 and x['H0']==2 and x['H3']==2; n9+=1
assert n9==9
# run logs
for f,key in [('p2r20_deepseek_run_log.json','attempts'),('p2r20_hy41_run_log.json','attempts')]:
    log=json.load(open(f,encoding='utf-8'))
    assert all(len(r[key])==1 and r[key][0]['valid'] for r in log)
# manifest_pre hashes of all pre files except prereg? verify all listed exist unchanged
mp=json.load(open('p2r20_manifest_pre.json',encoding='utf-8'))
bad=[f for f,v in mp.items() if 'sha256' in v and hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=v['sha256']]
assert not bad,bad
# preflight protected
pf=json.load(open('p2r20_preflight.json',encoding='utf-8'))['checks']['protected_hashes']
badp=[f for f,h in pf.items() if hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()!=h]
assert not badp,badp
# keyword check 12/12
kw=res['context_keyword_check']; assert kw['any_hit_n']==kw['n']==12
rc=json.load(open('p2r20_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>0
out={'conditions_checked':['C1','C2','C3','H3'],'items':48,'H3_vs_C3_exact':43,'H3_vs_C3_qwk':res['agreements']['H3_vs_C3']['qwk_quadratic'],'H0_vs_D0_exact':res['agreements']['H0_vs_D0']['exact_n'],'H0_vs_D0_qwk':res['agreements']['H0_vs_D0']['qwk_quadratic'],'D0_to_C1_changed':res['transitions']['D0_to_C1']['improved_n']+res['transitions']['D0_to_C1']['worse_n'],'D0_to_C3':[imp:=res['transitions']['D0_to_C3']['improved_n'],res['transitions']['D0_to_C3']['worse_n']],'C1_to_C2':[19,0],'C2_vs_C3_identical_scores':True,'H0_to_H3':[res['transitions']['H0_to_H3']['improved_n'],res['transitions']['H0_to_H3']['worse_n']],'nine_items_all_C2_C3_2':True,'keyword_any_hit':12,'prompts_unchanged':True,'logs_all_attempt1_valid':True,'report_scan_pass':rc['scan_pass']}
json.dump(out,open('p2r20_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=1))
