# -*- coding: utf-8 -*-
import sqlite3, random, re, json, pathlib
OUT=pathlib.Path(__file__).resolve().parent
used_chunks=set(); used_docs=set()
for fn in ['advisor_query_sources.json','advisor_multi_sources.json','advisor_multi2_sources.json','advisor_multi3_sources.json']:
    obj=json.load(open(OUT/fn,encoding='utf-8'))
    for p in obj:
        if 'A' in p:
            used_docs.add(p['A']['doc_id']); used_docs.add(p['B']['doc_id'])
            used_chunks.add(p['A']['chunk_id_0based']); used_chunks.add(p['B']['chunk_id_0based'])
        else:
            used_docs.add(p['doc_id']); used_chunks.add(p['chunk_id_0based'])
single_docs={x['doc_id'] for x in json.load(open(OUT/'advisor_query_sources.json',encoding='utf-8'))}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); rows=con.execute('select id,doc_id,text from chunks order by id').fetchall(); con.close()
by_doc={}
for cid,doc,t in rows:
    t=t.strip(); zh=len(re.findall(r'[\u4e00-\u9fff]',t))
    if cid-1 in used_chunks: continue
    if doc in single_docs: continue
    if 220<=len(t)<=600 and zh>=100 and t.count('|')<=2 and t[-1] in '。！？）)”"' and not t.startswith(('-','*','1.','2.','3.','4.','5.')) and '```' not in t:
        by_doc.setdefault(doc,[]).append((cid-1,t))
docs=sorted(by_doc); rng=random.Random(20261229); rng.shuffle(docs)
picked=[]
for d in docs:
    cid,t=rng.choice(by_doc[d]); picked.append({'sid':f'T{len(picked)+1:02d}','chunk_id_0based':cid,'doc_id':d,'text':t})
    if len(picked)==12: break
(OUT/'advisor_single2_sources.json').write_text(json.dumps(picked,ensure_ascii=False,indent=2),encoding='utf-8')
print('docs available',len(docs),'picked',len(picked))
for x in picked: print(x['sid'],x['doc_id'],len(x['text']))
