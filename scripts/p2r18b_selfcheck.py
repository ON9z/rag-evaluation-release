# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
jmap={x['jid']:x for x in json.load(open('p2r18b_jid_map.json',encoding='utf-8'))['mapping']}
rec={}
for bi,b in enumerate(jb,1):
    t=pathlib.Path(f'p2r18b_judge_reply_{bi}.md').read_text(encoding='utf-8')
    ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',t)
    assert ms and re.search(r'hy4\.?1[\s-]*flash',ms[-1][1],re.I)
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for x in reversed(blocks):
        try:
            v=json.loads(x)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b]
    for x in arr:
        assert set(x)=={'jid','score','both_sides','difference_correct','hallucinated_or_unsupported','refusal_or_empty','missing_key_points','reason'}
        rec[x['jid']]={**x,'arm':jmap[x['jid']]['arm'],'pid':jmap[x['jid']]['pid']}
assert len(rec)==48
by={a:{x['pid']:x for x in rec.values() if x['arm']==a} for a in ['ORACLE2','ORACLE_DOCS']}
assert all(len(by[a])==24 for a in by)
def summ(a):
    r=[by[a][p] for p in pids]; c=Counter(x['score'] for x in r)
    return {'score_counts':{str(s):c[s] for s in (0,1,2)},'mean_score':round(sum(x['score'] for x in r)/24,4)}
res=json.load(open('p2r18b_results.json',encoding='utf-8'))
for a in ['ORACLE2','ORACLE_DOCS']:
    assert summ(a)['score_counts']==res['arm_summaries'][a]['score_counts'] and summ(a)['mean_score']==res['arm_summaries'][a]['mean_score']
mat=Counter((by['ORACLE2'][p]['score'],by['ORACLE_DOCS'][p]['score']) for p in pids)
assert res['primary_paired']['matrix']=={f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)}
assert res['primary_paired']['score2_diff']==(summ('ORACLE_DOCS')['score_counts']['2']-summ('ORACLE2')['score_counts']['2'])
old=json.load(open('p2r17c_judge_results.json',encoding='utf-8'))['records']; old2={x['pid']:x['score'] for x in old.values() if x['arm']=='ORACLE2'}
cm=Counter((old2[p],by['ORACLE2'][p]['score']) for p in pids)
assert res['old_oracle2_consistency']['matrix_old_vs_new']=={f'{i}->{j}':cm[(i,j)] for i in (0,1,2) for j in (0,1,2)}
pre=json.load(open('p2r18b_preflight.json',encoding='utf-8'))['checks']['protected_hashes']
for f,h in pre.items():
    if f=='p2r18b_prereg.md': continue
    assert hashlib.sha256(open(f,'rb').read()).hexdigest()==h,(f,'changed')
rc=json.load(open('p2r18b_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>0
out={'judge_batches':8,'unique_jids':48,'arm_summaries':{a:summ(a) for a in ['ORACLE2','ORACLE_DOCS']},'primary_matrix_ok':True,
     'old_consistency':res['old_oracle2_consistency'],'protected_unchanged':True,'report_scan_pass':True,'retries_used':0}
json.dump(out,open('p2r18b_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=2))
