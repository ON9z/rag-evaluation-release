# -*- coding: utf-8 -*-
import sqlite3, random, re, json, pathlib
OUT=pathlib.Path(__file__).resolve().parent
used={x['doc_id'] for x in json.load(open(OUT/'advisor_query_sources.json',encoding='utf-8'))}
m=json.load(open(OUT/'advisor_multi_sources.json',encoding='utf-8'))
used|={p['A']['doc_id'] for p in m}|{p['B']['doc_id'] for p in m}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
by_doc={}
for cid,doc,head,t in rows:
    t=t.strip(); zh=len(re.findall(r'[\u4e00-\u9fff]',t))
    if doc in used: continue
    if (240<=len(t)<=600 and zh>=100 and t.count('|')<=2 and t[-1] in '。！？）)”"'
        and not t.startswith(('-','*','1.','2.','3.','4.','5.')) and '```' not in t):
        by_doc.setdefault(doc,[]).append((cid,t))
docs=sorted(by_doc)
rng=random.Random(20261225); rng.shuffle(docs)
picked=[]
for d in docs:
    c=rng.choice(by_doc[d]); picked.append((c[0],d,c[1]))
    if len(picked)==26: break
out=[]
for i in range(len(picked)//2):
    a,b=picked[2*i],picked[2*i+1]
    out.append({'pid':f'Q{i+1:02d}',
        'A':{'sid':f'Q{i+1:02d}_A','db_chunk_id_1based':a[0],'chunk_id_0based':a[0]-1,'doc_id':a[1],'text':a[2]},
        'B':{'sid':f'Q{i+1:02d}_B','db_chunk_id_1based':b[0],'chunk_id_0based':b[0]-1,'doc_id':b[1],'text':b[2]}})
(OUT/'advisor_multi2_sources.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('pairs',len(out)); print([(p['pid'],p['A']['doc_id'],p['B']['doc_id']) for p in out])
