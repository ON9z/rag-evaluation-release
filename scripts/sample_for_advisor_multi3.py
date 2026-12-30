# -*- coding: utf-8 -*-
import sqlite3, random, re, json, pathlib
OUT=pathlib.Path(__file__).resolve().parent
used_chunks=set()
for fn in ['advisor_query_sources.json','advisor_multi_sources.json','advisor_multi2_sources.json']:
    obj=json.load(open(OUT/fn,encoding='utf-8'))
    if isinstance(obj,list) and obj and 'A' in obj[0]:
        for p in obj:
            used_chunks.add(p['A']['chunk_id_0based']); used_chunks.add(p['B']['chunk_id_0based'])
    else:
        for x in obj: used_chunks.add(x['chunk_id_0based'])
used_docs=set()
for fn in ['advisor_query_sources.json','advisor_multi_sources.json','advisor_multi2_sources.json']:
    obj=json.load(open(OUT/fn,encoding='utf-8'))
    if isinstance(obj,list) and obj and 'A' in obj[0]:
        for p in obj: used_docs.add(p['A']['doc_id']); used_docs.add(p['B']['doc_id'])
    else:
        for x in obj: used_docs.add(x['doc_id'])
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
by_doc={}
for cid,doc,head,t in rows:
    t=t.strip(); zh=len(re.findall(r'[\u4e00-\u9fff]',t))
    if cid-1 in used_chunks: continue
    if (240<=len(t)<=600 and zh>=100 and t.count('|')<=2 and t[-1] in '。！？）)”"'
        and not t.startswith(('-','*','1.','2.','3.','4.','5.')) and '```' not in t):
        by_doc.setdefault(doc,[]).append((cid-1,t))
rng=random.Random(20261228)
# prefer unused docs first, then used docs with fresh chunk
order_unused=sorted([d for d in by_doc if d not in used_docs]); rng.shuffle(order_unused)
order_used=sorted([d for d in by_doc if d in used_docs]); rng.shuffle(order_used)
picked=[]
for d in order_unused+order_used:
    if len(picked)>=38: break
    cid,t=rng.choice(by_doc[d]); picked.append((cid,d,t,d in used_docs))
# pair first 38 distinct docs only (all picked docs distinct because iterated docs)
pairs=[]
for i in range(len(picked)//2):
    a,b=picked[2*i],picked[2*i+1]
    pairs.append({'pid':f'R{i+1:02d}',
        'A':{'sid':f'R{i+1:02d}_A','chunk_id_0based':a[0],'doc_id':a[1],'text':a[2],'reused_doc':a[3]},
        'B':{'sid':f'R{i+1:02d}_B','chunk_id_0based':b[0],'doc_id':b[1],'text':b[2],'reused_doc':b[3]}})
(OUT/'advisor_multi3_sources.json').write_text(json.dumps(pairs,ensure_ascii=False,indent=2),encoding='utf-8')
print('pairs',len(pairs),'distinct docs',len({p['A']['doc_id'] for p in pairs}|{p['B']['doc_id'] for p in pairs}),
      'reused doc slots',sum(p['A']['reused_doc']+p['B']['reused_doc'] for p in pairs))
