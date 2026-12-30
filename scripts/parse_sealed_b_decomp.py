# -*- coding: utf-8 -*-
import json,pathlib,re,hashlib,collections
OUT=pathlib.Path('.')
qs=[json.loads(l) for l in open('sealed_b_queries.jsonl',encoding='utf-8') if l.strip()]
qmap={q['pid']:q for q in qs}; rows={}
for i in range(1,16):
    p=OUT/(f'sealed_b_decomp_reply_{i}_retry.md' if (i==10 and (OUT/f'sealed_b_decomp_reply_{i}_retry.md').exists()) else f'sealed_b_decomp_reply_{i}.md')
    if not p.exists(): print('missing',p); continue
    s=p.read_text(encoding='utf-8'); arr=None
    for m in re.finditer(r'\[\s*\{.*?\}\s*\]',s,flags=re.S):
        try:
            v=json.loads(m.group(0))
            if isinstance(v,list) and any(isinstance(x,dict) and 'subqueries' in x for x in v): arr=v; break
        except Exception: pass
    if arr is None:
        m=re.search(r'\[\s*\{.*\}\s*\]',s,flags=re.S)
        if m:
            try: arr=json.loads(m.group(0))
            except Exception: pass
    print(p.name,'items',len(arr) if arr else None)
    for x in arr or []:
        qid=x.get('id'); subs=x.get('subqueries')
        if qid in qmap and isinstance(subs,list) and subs:
            subs=[str(z).strip() for z in subs if str(z).strip()]
            rows[qid]=subs
outrows=[]; subq=[]
for q in qs:
    qid=q['pid']; subs=rows.get(qid,[]); ok=1<=len(subs)<=2
    outrows.append({'id':qid,'k':len(subs),'valid':ok,'subqueries':subs})
    if ok:
        for j,s in enumerate(subs,1):
            subq.append({'id':f'{qid}_S{j}','orig_id':qid,'sub_idx':j,'query':s,'gold_doc':q['gold_doc'],'gold_keyword':'__subquery_dummy__'})
(OUT/'sealed_b_decomp_validation.json').write_text(json.dumps({'n':len(rows),'missing':[q['pid'] for q in qs if q['pid'] not in rows],'invalid':[r['id'] for r in outrows if not r['valid']],'k_dist':dict(collections.Counter(r['k'] for r in outrows)),'rows':outrows},ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'sealed_b_subq_queries.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in subq)+'\n',encoding='utf-8')
print('parsed',len(rows),'missing',len(qs)-len(rows),'invalid',sum(1 for r in outrows if not r['valid']),'kdist',dict(collections.Counter(r['k'] for r in outrows)),'subq',len(subq))
