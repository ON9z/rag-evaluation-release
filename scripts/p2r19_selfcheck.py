# -*- coding: utf-8 -*-
import json,re,pathlib,hashlib
from collections import Counter
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
jmap={x['jid']:x for x in json.load(open('p2r18b_jid_map.json',encoding='utf-8'))['mapping']}
h18=json.load(open('p2r18b_results.json',encoding='utf-8'))
hy={}
for x in h18['per_query']:
    hy[(x['pid'],'ORACLE2')]=x['new_oracle2_score']; hy[(x['pid'],'ORACLE_DOCS')]=x['oracle_docs_score']
ds={}
for bi,b in enumerate(jb,1):
    t=pathlib.Path(f'p2r19_judge_reply_{bi}.md').read_text(encoding='utf-8')
    assert 'model=deepseek-v4-flash' in t
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',t,flags=re.S); arr=None
    for x in reversed(blocks):
        try:
            v=json.loads(x)
            if isinstance(v,list) and v and 'jid' in v[0]: arr=v; break
        except Exception: pass
    assert arr and [x['jid'] for x in arr]==[x['jid'] for x in b]
    for x in arr: ds[x['jid']]={**x,'arm':jmap[x['jid']]['arm'],'pid':jmap[x['jid']]['pid']}
assert len(ds)==48
res=json.load(open('p2r19_results.json',encoding='utf-8'))
mat=Counter((hy[(x['pid'],x['arm'])],x['score']) for x in ds.values()); n=48
assert res['inter_judge_agreement']['exact_n']==sum(mat[(i,i)] for i in (0,1,2))
assert res['inter_judge_agreement']['matrix_hy41_rows_deepseek_cols']=={f'{i}->{j}':mat[(i,j)] for i in (0,1,2) for j in (0,1,2)}
for a in ['ORACLE2','ORACLE_DOCS']:
    c=Counter(x['score'] for x in ds.values() if x['arm']==a)
    assert res['deepseek_arm_summaries'][a]['score_counts']=={str(s):c[s] for s in (0,1,2)}
pmat=Counter((next(x['score'] for x in ds.values() if x['arm']=='ORACLE2' and x['pid']==p), next(x['score'] for x in ds.values() if x['arm']=='ORACLE_DOCS' and x['pid']==p)) for p in [q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))])
assert res['deepseek_paired']['matrix']=={f'{i}->{j}':pmat[(i,j)] for i in (0,1,2) for j in (0,1,2)}
pre=json.load(open('p2r19_preflight.json',encoding='utf-8'))['checks']['protected_hashes']
for f,h in pre.items():
    if f=='p2r19_prereg.md': continue
    assert hashlib.sha256(open(f,'rb').read()).hexdigest()==h,(f,'changed')
rc=json.load(open('p2r19_report_check.json',encoding='utf-8')); assert rc['scan_pass'] and len(rc['injection_hits'])>0
out={'judge_calls':8,'items':48,'agreement':res['inter_judge_agreement'],'deepseek_summaries':res['deepseek_arm_summaries'],'paired':res['deepseek_paired'],'direction':res['hy41_paired_direction'],'protected_unchanged':True,'report_scan_pass':True}
json.dump(out,open('p2r19_selfcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(json.dumps({k:out[k] for k in ['judge_calls','items','direction','protected_unchanged','report_scan_pass']},ensure_ascii=False,indent=2))
