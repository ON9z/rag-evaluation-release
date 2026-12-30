# -*- coding: utf-8 -*-
import sqlite3, json, pathlib, hashlib, numpy as np, re
OUT=pathlib.Path(__file__).resolve().parent
old=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); new=sqlite3.connect(OUT/'rag_expanded154_bge_v2.db')
o=old.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall()
n=new.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall()
old.close(); new.close()
print('old rows',len(o),'new rows',len(n))
same_rows=sum(1 for i in range(len(o)) if (o[i][0],o[i][1],o[i][2],o[i][3])==(n[i][0],n[i][1],n[i][2],n[i][3]))
print('old rows identical id/doc/heading/text:',same_rows,'/',len(o))
# embedding differences
maxd=0.0; exact=0; baddiff=0
for i in range(len(o)):
    a=np.frombuffer(o[i][4],dtype=np.float32); b=np.frombuffer(n[i][4],dtype=np.float32)
    if len(a)!=len(b): baddiff+=1; continue
    d=float(np.max(np.abs(a-b))) if len(a) else 0.0
    maxd=max(maxd,d)
    if a.tobytes()==b.tobytes(): exact+=1
print('embedding exact',exact,'max_abs_diff',maxd,'dim_mismatch',baddiff)
new_docs=sorted({r[1] for r in n[len(o):]})
print('new docs',len(new_docs),'new chunks',len(n)-len(o))
quotes=[json.loads(l)['quote'] for l in (OUT/'evidence_units.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
strip=lambda s: re.sub(r'\s+','',s)
qs=[strip(q) for q in quotes]
newtexts=[r[3] for r in n[len(o):]]
leak=[(j,q[:30]) for j,t in enumerate(newtexts) for q in qs if q and q in strip(t)]
print('new chunks containing any required quote:',len(leak))
res={'old_rows':len(o),'new_rows':len(n),'old_rows_identical':same_rows,'embedding_exact':exact,'embedding_max_abs_diff':maxd,'new_docs':len(new_docs),'new_chunks':len(n)-len(o),'new_chunk_quote_leaks':len(leak)}
(OUT/'corpus154_verification.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
