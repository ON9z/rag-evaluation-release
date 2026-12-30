# -*- coding: utf-8 -*-
import json,pathlib,re,sqlite3,time,os,hashlib
import numpy as np
from sentence_transformers import SentenceTransformer
OUT=pathlib.Path('.')
sel=json.loads((OUT/'p2_ext_docs_all480.json').read_text(encoding='utf-8'))
MODEL=str(OUT/'models'/'bge-small-zh-v1.5'); MAX=500; MIN=10; OV=100
def split_sections(text):
    text=text.replace('\r\n','\n'); parts=re.split(r'(?m)^(?=#{1,4} )',text)
    return [p.strip() for p in parts if p.strip()]
def chunk_section(section):
    if len(section)<=MAX: return [section]
    paras=[x.strip() for x in re.split(r'\n\s*\n',section) if x.strip()]; chunks=[]; cur=''
    for para in paras:
        if len(para)>MAX:
            if cur: chunks.append(cur); cur=''
            step=max(1,MAX-OV)
            for i in range(0,len(para),step): chunks.append(para[i:i+MAX])
            continue
        if cur and len(cur)+len(para)+2>MAX:
            chunks.append(cur); tail=cur[-OV:] if OV>0 else ''; cur=(tail+'\n\n'+para) if tail else para
        else: cur=para if not cur else cur+'\n\n'+para
    if cur: chunks.append(cur)
    return chunks
def heading_only(ch): return all((not ln.strip()) or ln.lstrip().startswith('#') for ln in ch.splitlines())
rows=[]; skipped=0
for d in sel:
    p=pathlib.Path(d['path']); text=p.read_text(encoding='utf-8',errors='ignore')
    for sec in split_sections(text):
        heading=sec.splitlines()[0][:120]
        for ch in chunk_section(sec):
            ch=ch.strip()
            if len(ch)>=MIN and not heading_only(ch): rows.append((d['doc_id'],heading,ch))
            elif len(ch)>=MIN: skipped+=1
print('docs',len(sel),'chunks',len(rows),'skipped_heading',skipped)
# quote leak check vs old terms
old_terms=set()
for f in OUT.glob('queries_*annotated*.jsonl'):
    for l in open(f,encoding='utf-8'):
        if not l.strip(): continue
        r=json.loads(l)
        if r.get('gold_keyword'): old_terms.add(r['gold_keyword'])
        if r.get('gold_quote'): old_terms.add(r['gold_quote'])
        for u in r.get('required_quotes',[]):
            if u.get('quote'): old_terms.add(u['quote'])
strip=lambda s: re.sub(r'\s+','',s); old_s=[strip(x) for x in old_terms if len(strip(x))>=8]
leak=sum(1 for _,_,ch in rows if any(t in strip(ch) for t in old_s))
print('old quote leak chunks',leak)
t0=time.time(); model=SentenceTransformer(MODEL,device='cuda'); model.max_seq_length=512
texts=[f'{h}\n{ch}' for _,h,ch in rows]
emb=model.encode(texts,batch_size=64,normalize_embeddings=True,show_progress_bar=False); emb=np.asarray(emb,dtype=np.float32)
print('encode sec',round(time.time()-t0,1),emb.shape)
db=OUT/'rag_p2_ext_all_bge.db'
if db.exists(): db.unlink()
conn=sqlite3.connect(db); conn.execute('PRAGMA journal_mode=WAL'); conn.execute('CREATE TABLE chunks (id INTEGER PRIMARY KEY, doc_id TEXT, heading TEXT, text TEXT, embedding BLOB)')
for i,((doc_id,heading,ch),vec) in enumerate(zip(rows,emb),1): conn.execute('INSERT INTO chunks (id,doc_id,heading,text,embedding) VALUES (?,?,?,?,?)',(i,doc_id,heading,ch,vec.astype(np.float32).tobytes()))
conn.commit(); conn.close()
meta={'model':MODEL,'ndocs':len(sel),'nchunks':len(rows),'dim':int(emb.shape[1]),'db':str(db),'max_chars':MAX,'min_chars':MIN,'overlap_chars':OV,'emb_max_seq_length':512,'skipped_heading_only':skipped,'old_quote_leak_chunks':leak,'device':'cuda','sources_sha256':hashlib.sha256((OUT/'p2_ext_docs_all480.json').read_bytes()).hexdigest(),'created_at':time.strftime('%Y-%m-%dT%H:%M:%S')}
(OUT/'corpus_stats_p2_ext_all.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
print('saved',db,meta)
