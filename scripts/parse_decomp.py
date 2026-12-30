# -*- coding: utf-8 -*-
import json, re, pathlib
OUT=pathlib.Path(__file__).resolve().parent
qs={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
rows={}; report=[]
for i in range(1,6):
    p=OUT/f'decomp_part{i}.md'
    if not p.exists(): print('missing',p); continue
    s=p.read_text(encoding='utf-8'); arr=None
    for m in re.finditer(r'\[\s*\{.*?\}\s*\]',s,flags=re.S):
        try:
            v=json.loads(m.group(0))
            if isinstance(v,list) and any(isinstance(x,dict) and 'subqueries' in x for x in v): arr=v; break
        except Exception: pass
    print(p.name,'items',len(arr) if arr else None)
    for x in arr or []:
        qid=x.get('id'); subs=x.get('subqueries')
        if qid in qs and isinstance(subs,list) and subs:
            subs=[str(z).strip() for z in subs if str(z).strip()]
            rows[qid]=subs
for qid,q in qs.items():
    subs=rows.get(qid,[])
    ok=1<=len(subs)<=2
    report.append({'id':qid,'n_subqueries':len(subs),'valid_1to2':ok,'subqueries':subs,'orig_query':q['query']})
out={'n':len(rows),'missing':[q for q in qs if q not in rows],'k_dist':{},'rows':report}
for r in report: out['k_dist'][str(r['n_subqueries'])]=out['k_dist'].get(str(r['n_subqueries']),0)+1
(OUT/'multi39_decomp_validation.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
# subquery query file for run_eval
subq=[]
for r in report:
    if not r['valid_1to2']: continue
    q=qs[r['id']]
    for j,s in enumerate(r['subqueries'],1):
        subq.append({'id':f"{r['id']}_S{j}",'orig_id':r['id'],'sub_idx':j,'query':s,'gold_doc':q['gold_docs'][0],'gold_keyword':'__subquery_dummy__'})
(OUT/'queries_multi39_subq.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in subq)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},ensure_ascii=False,indent=2))
print('subqueries',len(subq))
