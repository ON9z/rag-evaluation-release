# -*- coding: utf-8 -*-
"""Sample fresh sealed source pairs for B replication (disjoint from all prior annotated/heldout-attempt chunks)."""
import sqlite3,json,glob,random,re,pathlib,collections
OUT=pathlib.Path('.'); SEED=20261226
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
rows=con.execute('select id,doc_id,heading,text from chunks').fetchall(); con.close()
chunks={i-1:{'id':i-1,'doc_id':d,'heading':h,'text':t} for i,d,h,t in rows}
used=set(); prior_quotes=[]
for f in glob.glob(str(OUT/'queries_*annotated*.jsonl')):
    for l in open(f,encoding='utf-8'):
        if not l.strip(): continue
        d=json.loads(l)
        for ch in d.get('acceptable_chunks',[]): used.add(ch)
        for u in d.get('required_quotes',[]):
            for ch in u.get('acceptable_chunks',[]): used.add(ch)
            if u.get('quote'): prior_quotes.append(re.sub(r'\s+','',u['quote']))
# exclude all chunks that appeared in any prior heldout candidate/attempt source set
for f in ['heldout_sources.json','heldout_sources_selected.json']:
    p=OUT/f
    if p.exists():
        for x in json.loads(p.read_text(encoding='utf-8')):
            used.add(x['A']['chunk_id_0based']); used.add(x['B']['chunk_id_0based'])
strip=lambda s: re.sub(r'\s+','',s)
def eligible(c):
    t=c['text'].strip(); L=len(t)
    if not (120<=L<=600): return False
    if c['id'] in used: return False
    st=strip(t)
    if any(q and q in st for q in prior_quotes): return False
    if len(re.findall(r'[A-Za-z0-9\u4e00-\u9fff]',t))<80: return False
    if t.count('|')/max(1,L)>0.12: return False
    if sum(ch in '{}[]<>' for ch in t)/max(1,L)>0.08: return False
    return True
elig=[c for c in chunks.values() if eligible(c)]
print('eligible',len(elig),'docs',len({c['doc_id'] for c in elig}),'excluded_used',len(used))
rng=random.Random(SEED); pool=elig[:]; rng.shuffle(pool)
cands=[]; dc=collections.Counter(); uc=set()
for cap in (7,):
    while len(cands)<130:
        added=False
        for a in pool:
            if len(cands)>=140: break
            if a['id'] in uc or dc[a['doc_id']]>=cap: continue
            for b in pool:
                if b['id']==a['id'] or b['id'] in uc: continue
                if b['doc_id']==a['doc_id'] or dc[b['doc_id']]>=cap: continue
                pair=[a,b]; rng.shuffle(pair)
                uc.add(a['id']); uc.add(b['id']); dc[a['doc_id']]+=1; dc[b['doc_id']]+=1
                cands.append({'pid':f'B{len(cands)+1:03d}','A':{'chunk_id_0based':pair[0]['id'],'doc_id':pair[0]['doc_id'],'text':pair[0]['text']},'B':{'chunk_id_0based':pair[1]['id'],'doc_id':pair[1]['doc_id'],'text':pair[1]['text']}})
                added=True; break
        if not added: break
    if len(cands)>=140: break
print('pairs',len(cands),'maxdoc',max(dc.values()) if dc else 0,'docs',len(dc))
(OUT/'sealed_sources_b.json').write_text(json.dumps(cands,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'sealed_sources_b_manifest.json').write_text(json.dumps({'seed':SEED,'n_eligible':len(elig),'n_prior_excluded_chunks':len(used),'n_pairs':len(cands),'doc_max':max(dc.values()) if dc else 0,'doc_counts':dict(dc),'eligibility_rule':'len 120-600; alnum>=80; pipe<=0.12; braces<=0.08; not used in any prior annotated/heldout source chunk; quote-free vs prior quotes; pairs different docs'},ensure_ascii=False,indent=2),encoding='utf-8')
