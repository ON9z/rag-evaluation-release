# -*- coding: utf-8 -*-
import json, sqlite3, pathlib, collections
OUT=pathlib.Path(__file__).resolve().parent
rows=[json.loads(l) for l in (OUT/'queries_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
dbs={}
bad=0
for r in rows:
    db={'old55':'rag_500_bge.db','v2_55':'rag_500_bge_v2.db','old77':'rag_expanded_bge.db','v2_77':'rag_expanded_bge_v2.db','c300_55':'rag_300_bge_v2.db','c800_55':'rag_800_bge_v2.db','ov0_55':'rag_500_ov0_bge_v2.db'}[r['corpus']]
    if db not in dbs:
        c=sqlite3.connect(OUT/db)
        dbs[db]={cid-1:text for cid,text in c.execute('select id,text from chunks')}
        c.close()
    chunks=dbs[db]
    for cid in r['acceptable_chunks']:
        if cid not in chunks or r['gold_keyword'].lower() not in chunks[cid].lower():
            bad+=1; print('BAD',r['uid'],cid)
print('rows',len(rows),'bad',bad)
