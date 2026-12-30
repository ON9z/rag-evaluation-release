# -*- coding: utf-8 -*-
import json,pathlib,re,collections
OUT=pathlib.Path('.')
files=[OUT/f'sanity_decomp_part{i}.md' for i in [1,2,3,4,5,6]]
files[1]=OUT/'sanity_decomp_part2_retry.md'
rows={}
for f in files:
    s=f.read_text(encoding='utf-8')
    # find all json arrays containing subqueries
    best=None
    for m in re.finditer(r'\[\s*\{.*?\}\s*\]', s, flags=re.S):
        try:
            arr=json.loads(m.group(0))
        except Exception:
            continue
        if isinstance(arr,list) and arr and isinstance(arr[0],dict) and 'subqueries' in arr[0]:
            if best is None or len(arr)>len(best): best=arr
    if not best: print('NO ARRAY',f); continue
    for r in best: rows[r['id']]=r
qs=[]
for fn in ['queries_single24.jsonl','queries_para24.jsonl']:
    qs += [json.loads(l) for l in (OUT/fn).read_text(encoding='utf-8').splitlines() if l.strip()]
missing=[q['id'] for q in qs if q['id'] not in rows]
invalid=[k for k,r in rows.items() if not (isinstance(r.get('subqueries'),list) and 1<=len(r['subqueries'])<=2)]
kdist=collections.Counter(len(rows[q]['subqueries']) for q in rows)
print('n',len(rows),'missing',missing,'invalid',invalid,'kdist',dict(kdist))
val={'n':len(rows),'missing':missing,'invalid':invalid,'k_dist':dict(kdist),'rows':[{'id':q['id'],'set':q.get('set'),'k':len(rows[q['id']]['subqueries']) if q['id'] in rows else None,'subqueries':rows.get(q['id'],{}).get('subqueries',[])} for q in qs]}
(OUT/'sanity_decomp_validation.json').write_text(json.dumps(val,ensure_ascii=False,indent=2),encoding='utf-8')
subs=[]
for q in qs:
    r=rows.get(q['id'])
    if not r: continue
    if len(r['subqueries'])==1: continue
    for j,s in enumerate(r['subqueries'],1):
        subs.append({'id':f"{q['id']}_S{j}",'orig_id':q['id'],'sub_idx':j,'query':s,'gold_doc':q['gold_doc'],'gold_keyword':'__subquery_dummy__'})
(OUT/'queries_sanity_subq.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in subs)+'\n',encoding='utf-8')
print('k2 subqueries',len(subs),'k2 queries',sum(1 for q in qs if q['id'] in rows and len(rows[q['id']]['subqueries'])==2))
