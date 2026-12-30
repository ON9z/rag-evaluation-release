# -*- coding: utf-8 -*-
import json,re,hashlib,unicodedata,pathlib,xml.etree.ElementTree as ET,sqlite3
from collections import Counter
CATS=['cs.CL','cs.LG','cs.CV','cs.AI','cs.IR']; NS={'a':'http://www.w3.org/2005/Atom'}
def norm_title(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if ('a'<=ch<='z') or ('0'<=ch<='9'))
def N(s): return ''.join(ch for ch in unicodedata.normalize('NFKC',str(s)).casefold() if not ch.isspace())
def parse_xml(p):
    root=ET.fromstring(p.read_bytes()); out=[]
    for e in root.findall('a:entry',NS):
        eid=e.find('a:id',NS).text.strip(); m=re.search(r'abs/([^/?#]+)',eid)
        if not m: continue
        raw_id=m.group(1); cid=re.sub(r'v\d+$','',raw_id)
        title=' '.join((e.find('a:title',NS).text or '').split()); summ=' '.join((e.find('a:summary',NS).text or '').split())
        pub=e.find('a:published',NS).text.strip() if e.find('a:published',NS) is not None else ''
        return_cats=[c.attrib.get('term') for c in e.findall('a:category',NS)]
        out.append({'raw_id':raw_id,'doc_id':cid,'title':title,'abstract':summ,'published':pub,'categories':return_cats})
    return out
raw_meta=[]; entries=[]; pages={}
for cat in CATS:
    ids_cat=[]; pubs=[]
    for st in [200,240]:
        p=pathlib.Path(f'p2r36_raw/p2r36_{cat}_start{st}.xml'); b=p.read_bytes()
        raw_meta.append({'category':cat,'start':st,'file':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
        es=parse_xml(p); assert len(es)==40,(cat,st,len(es))
        for e in es: e['fetched_cat']=cat; e['start']=st; entries.append(e); ids_cat.append(e['doc_id']); pubs.append(e['published'])
    assert len(ids_cat)==len(set(ids_cat)),('dup within cat pages',cat)
    pages[cat]={'n':80,'unique':len(set(ids_cat)),'pub_min':min(pubs),'pub_max':max(pubs)}
json.dump({'raw':raw_meta,'pages':pages},open('p2r36_fetch_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# old pool
old_ids=set(); old_titles=set(); old_fps=set()
def add_old(doc_id,title,abstract):
    if doc_id: old_ids.add(re.sub(r'v\d+$','',str(doc_id).replace('arxiv:','')))
    if title: old_titles.add(norm_title(title))
    if abstract is not None: old_fps.add(hashlib.sha256(N(abstract).encode('utf-8')).hexdigest())
def add_from_text(doc_id,title,text):
    t=text or ''
    if title and t.startswith(title): t=t[len(title):].lstrip('\n ')
    add_old(doc_id,title,t)
for src in ['p2r9b_ext_docs.json','p2r9_ext_docs.json','arxiv_public_docs.json']:
    for d in json.load(open(src,encoding='utf-8')): add_from_text(d.get('doc_id'),d.get('title'),d.get('text'))
for f in ['p2r28_corpus_docs.json','p2r31_corpus_docs.json','p2r35_corpus_docs.json']:
    for d in json.load(open(f,encoding='utf-8'))['docs']: add_old(d['doc_id'],d['title'],d['abstract'])
# include all raw XML entries from p2r28/p2r31
for pat in ['p2r28_raw/*.xml','p2r31_raw/*.xml','p2r35_raw/*.xml']:
    for p in sorted(pathlib.Path('.').glob(pat)):
        for e in parse_xml(p): add_old(e['doc_id'],e['title'],e['abstract'])
con=sqlite3.connect('rag_p2_arxiv_ext_bge_b.db'); dbdocs=con.execute('select doc_id,heading,text from chunks order by id').fetchall(); con.close()
seen=set()
for doc,h,t in dbdocs:
    if doc in seen: continue
    seen.add(doc); add_old(doc,h,None)
print('old ids',len(old_ids),'titles',len(old_titles),'fps',len(old_fps))
kept=[]; loss={'raw':len(entries),'missing_fields':0,'dup_within':0,'old_id':0,'old_title':0,'old_fp':0}
seen_ids=set(); seen_titles=set(); seen_fps=set()
for e in entries:
    if not e['title'] or not e['abstract']: loss['missing_fields']+=1; continue
    cid=e['doc_id']; nt=norm_title(e['title']); fp=hashlib.sha256(N(e['abstract']).encode('utf-8')).hexdigest(); e['fp']=fp
    if cid in seen_ids or nt in seen_titles or fp in seen_fps: loss['dup_within']+=1; continue
    if cid in old_ids: loss['old_id']+=1; continue
    if nt in old_titles: loss['old_title']+=1; continue
    if fp in old_fps: loss['old_fp']+=1; continue
    seen_ids.add(cid); seen_titles.add(nt); seen_fps.add(fp); kept.append(e)
after=len(kept); print('after dedupe',after,loss)
for e in kept: e['salt_hash']=hashlib.sha256(('p2r36-20261230|'+e['doc_id']).encode('utf-8')).hexdigest()
kept.sort(key=lambda e:e['salt_hash'])
if len(kept)>150: kept=kept[:150]
loss['after_dedupe']=after; loss['truncated_to_150']=after-len(kept)
assert len(kept)>=40
cats=Counter(e['fetched_cat'] for e in kept); assert all(cats[c]>=1 for c in CATS),cats
out={'meta':{'snapshot_utc':'2026-12-30','categories':CATS,'pages':[200,240],'raw_entries':len(entries),'loss':loss,'old_pool':{'ids':len(old_ids),'titles':len(old_titles),'fps':len(old_fps)},'salt':'p2r36-20261230','selected':len(kept),'cat_counts':dict(cats),'published_min':min(e['published'] for e in kept),'published_max':max(e['published'] for e in kept)},'docs':kept}
json.dump(out,open('p2r36_corpus_docs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('selected',len(kept),dict(cats),out['meta']['published_min'],out['meta']['published_max'])
