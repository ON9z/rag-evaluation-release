# -*- coding: utf-8 -*-
import os, pathlib, shutil, sqlite3, time
import numpy as np
from sentence_transformers import SentenceTransformer
OUT=pathlib.Path(__file__).resolve().parent
src=OUT/os.environ.get('SRC_DB','rag_500_emb512.db')
dst=OUT/os.environ.get('DST_DB','rag_500_bge.db')
model_path=str(OUT/'models'/'bge-small-zh-v1.5')
shutil.copyfile(src,dst)
con=sqlite3.connect(dst)
rows=con.execute('select id,heading,text from chunks order by id').fetchall()
m=SentenceTransformer(model_path, device='cpu')
m.max_seq_length=512
texts=[f'{h}\n{t}' for _,h,t in rows]
t=time.time()
emb=m.encode(texts,batch_size=64,normalize_embeddings=True,show_progress_bar=True)
print('encoded',len(rows),'sec',round(time.time()-t,1),'dim',emb.shape[1])
for (cid,_,_),v in zip(rows,emb):
    con.execute('update chunks set embedding=? where id=?',(np.asarray(v,dtype=np.float32).tobytes(),cid))
con.commit(); con.close()
print('saved',dst)
