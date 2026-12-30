# -*- coding: utf-8 -*-
import json,re,hashlib,unicodedata,pathlib,datetime
CATS=['cs.CL','cs.LG','cs.CV','cs.AI','cs.IR']
def norm_title(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if ('a'<=ch<='z') or ('0'<=ch<='9'))
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
raw_meta=[]
for cat in CATS:
    p=pathlib.Path(f'p2r28_raw/p2r28_raw_{cat}.xml'); b=p.read_bytes()
    raw_meta.append({'category':cat,'url':f'https://export.arxiv.org/api/query?search_query=cat:{cat}&sortBy=submittedDate&sortOrder=descending&start=0&max_results=40','file':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'fetched_utc':datetime.datetime.utcnow().isoformat()+'Z'})
json.dump({'raw':raw_meta},open('p2r28_fetch_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
import xml.etree.ElementTree as ET
NS={'a':'http://www.w3.org/2005/Atom','arxiv':'http://arxiv.org/schemas/atom'}
entries=[]
for cat in CATS:
    root=ET.parse(f'p2r28_raw/p2r28_raw_{cat}.xml').getroot()
    for e in root.findall('a:entry',NS):
        eid=e.find('a:id',NS).text.strip(); m=re.search(r'abs/([^/?#]+)',eid)
        if not m: continue
        raw_id=m.group(1); cid=re.sub(r'v\d+$','',raw_id)
        title=' '.join((e.find('a:title',NS).text or '').split())
        summ=' '.join((e.find('a:summary',NS).text or '').split())
        pub=e.find('a:published',NS).text.strip() if e.find('a:published',NS) is not None else ''
        cats=[c.attrib.get('term') for c in e.findall('a:category',NS)]
        entries.append({'fetched_cat':cat,'raw_id':raw_id,'doc_id':cid,'title':title,'abstract':summ,'published':pub,'categories':cats})
print('raw entries',len(entries))
# old pool: id/title/fp
old_ids=set(); old_titles=set(); old_fps=set()
def add_old(doc_id,title,text):
    if doc_id: old_ids.add(re.sub(r'v\d+$','',str(doc_id).replace('arxiv:','')))
    if title: old_titles.add(norm_title(title))
    # abstract: text minus title prefix if present
    t=text or ''
    if title and t.startswith(title): t=t[len(title):].lstrip('\n ')
    old_fps.add(hashlib.sha256(N(t).encode('utf-8')).hexdigest())
for src in ['p2r9b_ext_docs.json','p2r9_ext_docs.json','arxiv_public_docs.json']:
    for d in json.load(open(src,encoding='utf-8')): add_old(d.get('doc_id'),d.get('title'),d.get('text'))
# ext DB docs too
import sqlite3
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); dbdocs=con.execute('select doc_id,heading,text from chunks order by id').fetchall(); con.close()
seen_db=set()
for doc,h,t in dbdocs:
    if doc in seen_db: continue
    seen_db.add(doc); old_ids.add(re.sub(r'v\d+$','',doc.replace('arxiv:',''))); old_titles.add(norm_title(h))
print('old ids',len(old_ids),'titles',len(old_titles),'fps',len(old_fps))
# dedupe
kept=[]; loss={'raw':len(entries),'missing_fields':0,'dup_within':0,'old_id':0,'old_title':0,'old_fp':0,'selected_150':0}
seen_ids=set(); seen_titles=set(); seen_fps=set()
for e in entries:
    if not e['title'] or not e['abstract']: loss['missing_fields']+=1; continue
    cid=e['doc_id']; nt=norm_title(e['title']); fp=hashlib.sha256(N(e['abstract']).encode('utf-8')).hexdigest(); e['fp']=fp
    if cid in seen_ids or nt in seen_titles or fp in seen_fps: loss['dup_within']+=1; continue
    if cid in old_ids: loss['old_id']+=1; continue
    if nt in old_titles: loss['old_title']+=1; continue
    if fp in old_fps: loss['old_fp']+=1; continue
    seen_ids.add(cid); seen_titles.add(nt); seen_fps.add(fp); kept.append(e)
print('after dedupe',len(kept),loss)
# sort deterministic by salted hash truncate 150
for e in kept: e['salt_hash']=hashlib.sha256(('p2r28-20261230|'+e['doc_id']).encode('utf-8')).hexdigest()
kept.sort(key=lambda e:e['salt_hash'])
if len(kept)>150: loss['selected_150']=150-len(kept); kept=kept[:150]
print('selected',len(kept),'loss',loss)
from collections import Counter
print('cats selected',Counter(e['fetched_cat'] for e in kept),'published range',min(e['published'] for e in kept),max(e['published'] for e in kept))
out={'meta':{'snapshot_utc':'2026-12-30','categories':CATS,'max_per_cat_requested':40,'raw_entries':len(entries),'loss':loss,'old_pool':{'ids':len(old_ids),'titles':len(old_titles),'fps':len(old_fps)},'salt':'p2r28-20261230','selected':len(kept),'cat_counts':dict(Counter(e['fetched_cat'] for e in kept)),'published_min':min(e['published'] for e in kept),'published_max':max(e['published'] for e in kept)} ,'docs':kept}
json.dump(out,open('p2r28_corpus_docs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('wrote p2r28_corpus_docs.json')
