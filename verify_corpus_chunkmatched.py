# -*- coding: utf-8 -*-
import sqlite3, json, pathlib, re
OUT=pathlib.Path(__file__).resolve().parent
old=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); new=sqlite3.connect(OUT/'rag_chunkmatched_bge_v2.db')
o=old.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall()
n=new.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall()
old.close(); new.close()
print('old rows',len(o),'new rows',len(n))
same=sum(1 for i in range(len(o)) if o[i]==n[i])
print('old rows fully identical incl embedding bytes:',same,'/',len(o))
new_docs=sorted({r[1] for r in n[len(o):]})
quotes=[json.loads(l)['quote'] for l in (OUT/'evidence_units.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
strip=lambda s: re.sub(r'\s+','',s); qs=[strip(q) for q in quotes]
leaks=sum(1 for r in n[len(o):] if any(q and q in strip(r[3]) for q in qs))
ids_unique=len({r[0] for r in n})
res={'old_rows':len(o),'new_rows':len(n),'old_rows_bitwise_identical':same,'new_docs':len(new_docs),'new_chunks':len(n)-len(o),
     'new_doc_ids':len(new_docs),'unique_ids':ids_unique,'new_chunk_quote_leaks':leaks}
(OUT/'corpus_chunkmatched_verification.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
print(res)
