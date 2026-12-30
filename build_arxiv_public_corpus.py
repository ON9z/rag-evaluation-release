# -*- coding: utf-8 -*-
import json,pathlib,re,sqlite3,time,hashlib
import numpy as np
from sentence_transformers import SentenceTransformer
OUT=pathlib.Path('.')
raw=json.load(open('arxiv_public_corpus_raw.json',encoding='utf-8'))
docs=[]; seen=set(); seen_ids=set()
for x in raw:
    text=x['text']
    m=re.search(r'Abstract:(.*?)(?:\n(?:Subjects|Comments|Cite as|Submission history|Journal reference|DOI|Cite this article|ACM|Copyright)|$)',text,flags=re.S)
    abstract=(m.group(1) if m else text).strip()
    title=x['title'].strip()
    if len(abstract)<200: continue
    h=hashlib.sha256((title+abstract).encode()).hexdigest()
    if h in seen: continue
    seen.add(h)
    m_id=re.search(r'arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5})', x.get('url',''))
    if not m_id or m_id.group(1) in seen_ids: continue
    seen_ids.add(m_id.group(1))
    docs.append({'doc_id':f'arxiv:{m_id.group(1)}','title':title,'text':title+'\n\n'+abstract,'url':x['url'],'sha256':h,'size':len(title+abstract)})
print('docs',len(docs),'size MB',round(sum(d['size'] for d in docs)/1e6,2),'median',sorted(d['size'] for d in docs)[len(docs)//2])
# chunk same logic 500/100/min10 skip heading-only
MAX=500; MIN=10; OV=100
def split_sections(text):
 text=text.replace('\r\n','\n'); parts=re.split(r'(?m)^(?=#{1,4} )',text); return [p.strip() for p in parts if p.strip()]
def chunk_section(sec):
 if len(sec)<=MAX: return [sec]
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
 for sec in split_sections(d['text']):
  heading=sec.splitlines()[0][:120]
  for ch in chunk_section(sec):
   ch=ch.strip()
   if len(ch)>=MIN and not heading_only(ch): rows.append((d['doc_id'],heading,ch))
   elif len(ch)>=MIN: skipped+=1
print('chunks',len(rows),'skipped',skipped)
# old quote leak
old_terms=set()
for f in OUT.glob('queries_*annotated*.jsonl'):
 for l in open(f,encoding='utf-8'):
  if not l.strip(): continue
  r=json.loads(l)
  if r.get('gold_keyword'): old_terms.add(r['gold_keyword'])
  if r.get('gold_quote'): old_terms.add(r['gold_quote'])
  for u in r.get('required_quotes',[]):
   if u.get('quote'): old_terms.add(u['quote'])
strip=lambda s:re.sub(r'\s+','',s); old_s=[strip(x) for x in old_terms if len(strip(x))>=8]
leak=sum(1 for _,_,ch in rows if any(t in strip(ch) for t in old_s))
print('old quote leak chunks',leak)
t0=time.time(); model=SentenceTransformer(str(OUT/'models'/'bge-small-zh-v1.5'),device='cuda'); model.max_seq_length=512
texts=[f'{h}\n{ch}' for _,h,ch in rows]; emb=model.encode(texts,batch_size=64,normalize_embeddings=True,show_progress_bar=False); emb=np.asarray(emb,dtype=np.float32)
db=OUT/'rag_p2_arxiv_bge.db'
if db.exists(): db.unlink()
conn=sqlite3.connect(db); conn.execute('PRAGMA journal_mode=WAL'); conn.execute('CREATE TABLE chunks (id INTEGER PRIMARY KEY, doc_id TEXT, heading TEXT, text TEXT, embedding BLOB)')
for i,((doc,heading,ch),vec) in enumerate(zip(rows,emb),1): conn.execute('INSERT INTO chunks (id,doc_id,heading,text,embedding) VALUES (?,?,?,?,?)',(i,doc,heading,ch,vec.astype(np.float32).tobytes()))
conn.commit(); conn.close()
meta={'source':'arxiv_public_abstracts','ndocs':len(docs),'nchunks':len(rows),'dim':int(emb.shape[1]),'db':str(db),'max_chars':MAX,'min_chars':MIN,'overlap_chars':OV,'emb_max_seq_length':512,'skipped_heading_only':skipped,'old_quote_leak_chunks':leak,'device':'cuda','docs_sha256':hashlib.sha256(json.dumps(docs,ensure_ascii=False,sort_keys=True).encode()).hexdigest(),'created_at':time.strftime('%Y-%m-%dT%H:%M:%S')}
(OUT/'corpus_stats_p2_arxiv.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'arxiv_public_docs.json').write_text(json.dumps(docs,ensure_ascii=False,indent=2),encoding='utf-8')
print(meta)
