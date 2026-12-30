# -*- coding: utf-8 -*-
"""Append 390 sampled distractor docs (~7352 new chunks) to base 77 docs, preserving old chunks/embeddings bitwise."""
import os, json, pathlib, sqlite3, time, re
import numpy as np
from sentence_transformers import SentenceTransformer
import build_corpus as bc
ROOT=pathlib.Path(r'C:/Users/<USER>'); OUT=pathlib.Path(__file__).resolve().parent
OLD=OUT/'rag_expanded_bge_v2.db'; NEW=OUT/'rag_chunkmatched_bge_v2.db'
meta=json.loads((OUT/'distractor_chunkmatched_meta.json').read_text(encoding='utf-8'))
names=[x['name'] for x in meta['selected']]
bc.MAX_CHARS=500; bc.MIN_CHARS=10; bc.OVERLAP_CHARS=100
rows=[]
for n in names:
    text=(ROOT/'finagent/docs'/n).read_text(encoding='utf-8',errors='ignore')
    for sec in bc.split_sections(text):
        heading=sec.splitlines()[0][:120]
        for ch in bc.chunk_section(sec):
            ch=ch.strip()
            if len(ch)>=bc.MIN_CHARS and not bc.heading_only(ch):
                rows.append(('finagent/docs/'+n,heading,ch))
print('new rows',len(rows),'expected',meta['new_chunks'])
assert len(rows)==meta['new_chunks']
con=sqlite3.connect(OLD)
old=con.execute('select id,doc_id,heading,text,embedding from chunks order by id').fetchall(); con.close()
print('old rows',len(old))
model_path=str(OUT/'models'/'bge-small-zh-v1.5')
model=SentenceTransformer(model_path,device='cpu'); model.max_seq_length=512
texts=[f"{h}\n{ch}" for _,h,ch in rows]
t=time.time(); emb=model.encode(texts,batch_size=64,normalize_embeddings=True,show_progress_bar=True); emb=np.asarray(emb,dtype=np.float32)
print('encode_sec',round(time.time()-t,1),'dim',emb.shape[1])
if NEW.exists(): NEW.unlink()
out=sqlite3.connect(NEW); out.execute('PRAGMA journal_mode=WAL')
out.execute('CREATE TABLE chunks (id INTEGER PRIMARY KEY, doc_id TEXT, heading TEXT, text TEXT, embedding BLOB)')
out.executemany('INSERT INTO chunks (id,doc_id,heading,text,embedding) VALUES (?,?,?,?,?)', old)
base=len(old)
out.executemany('INSERT INTO chunks (id,doc_id,heading,text,embedding) VALUES (?,?,?,?,?)',
                [(base+i,(doc),h,ch,vec.astype(np.float32).tobytes()) for i,((doc,h,ch),vec) in enumerate(zip(rows,emb),1)])
out.commit(); out.close()
stats={'model':model_path,'ndocs':77+len(names),'nchunks':len(old)+len(rows),'dim':int(emb.shape[1]),'db':str(NEW),
       'max_chars':500,'min_chars':10,'overlap_chars':100,'new_docs':len(names),'new_chunks':len(rows),'target_chunks':meta['target'],'max_doc_chunks':meta['max_doc_chunks']}
(OUT/'corpus_stats_chunkmatched_bge_v2.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')
print('saved',NEW,stats)
