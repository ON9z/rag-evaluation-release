# -*- coding: utf-8 -*-
import sqlite3, random, re, json, pathlib
OUT=pathlib.Path(__file__).resolve().parent
DB=OUT/'rag_expanded_bge_v2.db'
con=sqlite3.connect(DB)
rows=con.execute('select id,doc_id,heading,text from chunks order by id').fetchall()
con.close()
cand=[]
for cid,doc,head,text in rows:
    t=text.strip(); zh=len(re.findall(r'[\u4e00-\u9fff]',t))
    if (220 <= len(t) <= 600 and zh >= 100 and t.count('|') <= 2
        and t[-1] in '。！？）)”"' and not t.startswith(('-','*','1.','2.','3.','4.','5.'))
        and '```' not in t):
        cand.append((cid,doc,head,t))
rng=random.Random(20261223)
rng.shuffle(cand)
used=set(); picked=[]
for c in cand:
    if c[1] in used: continue
    used.add(c[1]); picked.append(c)
    if len(picked)==12: break
out=[]
for i,(cid,doc,head,t) in enumerate(picked,1):
    out.append({'sid':f'S{i:02d}','db_chunk_id_1based':cid,'chunk_id_0based':cid-1,'doc_id':doc,'text':t})
(OUT/'advisor_query_sources.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('picked',len(out))
for x in out: print(x['sid'],x['doc_id'],len(x['text']))
