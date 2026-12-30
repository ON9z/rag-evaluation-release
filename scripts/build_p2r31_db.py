# -*- coding: utf-8 -*-
import json,sqlite3,hashlib,os,time
import numpy as np
from sentence_transformers import SentenceTransformer
docs=json.load(open('p2r31_corpus_docs.json',encoding='utf-8'))['docs']
MAX=500; MIN=10; OV=100
def split_sections(text):
    text=text.replace('\r\n','\n'); parts=[p.strip() for p in __import__('re').split(r'(?m)^(?=#{1,4} )',text) if p.strip()]; return parts
def chunk_section(sec):
    if len(sec)<=MAX: return [sec]
    import re
    paras=[x.strip() for x in re.split(r'\n\s*\n',sec) if x.strip()]; chunks=[]; cur=''
    for para in paras:
        if len(para)>MAX:
            if cur: chunks.append(cur); cur=''
            for i in range(0,len(para),max(1,MAX-OV)): chunks.append(para[i:i+MAX])
            continue
        if cur and len(cur)+len(para)+2>MAX:
            chunks.append(cur); tail=cur[-OV:] if OV>0 else ''; cur=(tail+'\n\n'+para) if tail else para
        else: cur=para if not cur else cur+'\n\n'+para
    if cur: chunks.append(cur)
    return chunks
def heading_only(ch): return all((not ln.strip()) or ln.lstrip().startswith('#') for ln in ch.splitlines())
rows=[]; skipped=0
for d in docs:
    text=d['title']+'\n\n'+d['abstract']
    for sec in split_sections(text):
        heading=sec.splitlines()[0][:120]
        for ch in chunk_section(sec):
            ch=ch.strip()
            if len(ch)>=MIN and not heading_only(ch): rows.append((d['doc_id'],heading,ch))
            elif len(ch)>=MIN: skipped+=1
print('docs',len(docs),'chunks',len(rows),'skipped_heading_only',skipped)
assert len(rows)>=100
model=SentenceTransformer('models/bge-small-zh-v1.5',device='cuda'); model.max_seq_length=512
texts=[f'{h}\n{ch}' for _,h,ch in rows]
emb=model.encode(texts,batch_size=64,normalize_embeddings=True,show_progress_bar=False).astype(np.float32)
db='rag_p2r31_corpus_bge.db'
if os.path.exists(db): os.remove(db)
conn=sqlite3.connect(db); conn.execute('PRAGMA journal_mode=WAL'); conn.execute('CREATE TABLE chunks (id INTEGER PRIMARY KEY, doc_id TEXT, heading TEXT, text TEXT, embedding BLOB)')
for i,((doc,heading,ch),vec) in enumerate(zip(rows,emb),1):
    conn.execute('INSERT INTO chunks (id,doc_id,heading,text,embedding) VALUES (?,?,?,?,?)',(i,doc,heading,ch,vec.tobytes()))
conn.commit(); conn.close()
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
meta={'docs':len(docs),'chunks':len(rows),'skipped_heading_only':skipped,'max_chars':MAX,'min_chars':MIN,'overlap_chars':OV,'dim':int(emb.shape[1]),'db_sha256':sha(db),'bge_files':{f:sha('models/bge-small-zh-v1.5/'+f) for f in ['config.json','model.safetensors','tokenizer.json']},'docs_sha256':hashlib.sha256(json.dumps(docs,ensure_ascii=False,sort_keys=True).encode()).hexdigest(),'device':'cuda','max_seq_length':512,'normalize_embeddings':True}
json.dump(meta,open('p2r31_corpus_db_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('db',len(rows),'chunks; meta',meta['db_sha256'][:16])
