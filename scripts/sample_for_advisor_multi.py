# -*- coding: utf-8 -*-
import sqlite3, random, re, json, pathlib
OUT=pathlib.Path(__file__).resolve().parent
prev={x['doc_id'] for x in json.load(open(OUT/'advisor_query_sources.json',encoding='utf-8'))}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall(); con.close()
cand=[]
for cid,doc,head,t in rows:
    t=t.strip(); zh=len(re.findall(r'[\u4e00-\u9fff]',t))
    if doc in prev: continue
    if (240<=len(t)<=600 and zh>=100 and t.count('|')<=2 and t[-1] in '。！？）)”"'
        and not t.startswith(('-','*','1.','2.','3.','4.','5.')) and '```' not in t):
        cand.append((cid,doc,head,t))
rng=random.Random(20261224); rng.shuffle(cand)
used=set(); picked=[]
for c in cand:
    if c[1] in used: continue
    used.add(c[1]); picked.append(c)
    if len(picked)==16: break
out=[]
for i in range(8):
    a,b=picked[2*i],picked[2*i+1]
    out.append({'pid':f'P{i+1:02d}',
        'A':{'sid':f'P{i+1:02d}_A','db_chunk_id_1based':a[0],'chunk_id_0based':a[0]-1,'doc_id':a[1],'text':a[3]},
        'B':{'sid':f'P{i+1:02d}_B','db_chunk_id_1based':b[0],'chunk_id_0based':b[0]-1,'doc_id':b[1],'text':b[3]}})
(OUT/'advisor_multi_sources.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
for p in out:
    print(p['pid'],p['A']['doc_id'],len(p['A']['text']),'||',p['B']['doc_id'],len(p['B']['text']))
