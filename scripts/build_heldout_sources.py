# -*- coding: utf-8 -*-
"""Sample held-out multi-evidence source pairs from v2_77 chunks, excluding all prior acceptable chunks/quotes."""
import sqlite3,json,glob,random,re,pathlib,collections
OUT=pathlib.Path('.'); SEED=20261225
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
rows=con.execute('select id,doc_id,heading,text from chunks').fetchall(); con.close()
chunks={i-1:{'id':i-1,'doc_id':d,'heading':h,'text':t} for i,d,h,t in rows}
# prior used chunks and prior quotes
used=set(); prior_quotes=[]
for f in glob.glob(str(OUT/'queries_*annotated*.jsonl')):
    for l in open(f,encoding='utf-8'):
        if not l.strip(): continue
        d=json.loads(l)
        for ch in d.get('acceptable_chunks',[]): used.add(ch)
        for u in d.get('required_quotes',[]):
            for ch in u.get('acceptable_chunks',[]): used.add(ch)
            if u.get('quote'): prior_quotes.append(re.sub(r'\s+','',u['quote']))
strip=lambda s: re.sub(r'\s+','',s)
def eligible(c):
    t=c['text'].strip(); L=len(t)
    if not (180<=L<=600): return False
    if c['id'] in used: return False
    st=strip(t)
    if any(q and q in st for q in prior_quotes): return False
    # not table/fragment heavy: require some CJK/alnum and limited pipe density
    nalpha=len(re.findall(r'[A-Za-z0-9\u4e00-\u9fff]',t))
    if nalpha<120: return False
    if t.count('|')/max(1,L)>0.12: return False
    # avoid chunks that are mostly pure markdown table/code
    if sum(ch in '{}[]<>' for ch in t)/max(1,L)>0.08: return False
    return True
elig=[c for c in chunks.values() if eligible(c)]
print('eligible',len(elig),'docs',len({c['doc_id'] for c in elig}))
rng=random.Random(SEED)
cands=[]; doc_count=collections.Counter(); used_cid=set()
# shuffle eligible chunks, greedily form pairs from different docs under cap 4
pool=elig[:]; rng.shuffle(pool)
for a in pool:
    if len(cands)>=180: break
    if a['id'] in used_cid or doc_count[a['doc_id']]>=6: continue
    for b in pool:
        if b['id']==a['id'] or b['id'] in used_cid: continue
        if b['doc_id']==a['doc_id'] or doc_count[b['doc_id']]>=6: continue
        # random order A/B
        pair=[a,b]; rng.shuffle(pair)
        used_cid.add(a['id']); used_cid.add(b['id'])
        doc_count[a['doc_id']]+=1; doc_count[b['doc_id']]+=1
        cands.append({'pid':f'H{len(cands)+1:03d}','A':{'chunk_id_0based':pair[0]['id'],'doc_id':pair[0]['doc_id'],'text':pair[0]['text']},'B':{'chunk_id_0based':pair[1]['id'],'doc_id':pair[1]['doc_id'],'text':pair[1]['text']}})
        break
print('pairs',len(cands),'doc max',max(doc_count.values()),'docs used',len(doc_count))
(OUT/'heldout_sources.json').write_text(json.dumps(cands,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'heldout_source_stats.json').write_text(json.dumps({'seed':SEED,'n_chunks':len(chunks),'n_prior_used_chunks':len(used),'n_eligible_chunks':len(elig),'n_pairs':len(cands),'doc_max':max(doc_count.values()),'doc_counts':dict(doc_count)},ensure_ascii=False,indent=2),encoding='utf-8')
