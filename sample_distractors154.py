# -*- coding: utf-8 -*-
import json, pathlib, random, re, sqlite3
OUT=pathlib.Path(__file__).resolve().parent
ROOT=pathlib.Path(r'C:/Users/<USER>')
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
cur={r[0] for r in con.execute('select distinct doc_id from chunks')}; con.close()
cur_names=set()
for d in cur:
    if d.startswith('finagent/docs/'):
        rel=d[len('finagent/docs/'):]
        if '/' not in rel: cur_names.add(rel)
# quotes from evidence_units
quotes=[]
for l in (OUT/'evidence_units.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip(): quotes.append(json.loads(l)['quote'])
strip=lambda s: re.sub(r'\s+','',s)
qstrip=[strip(q) for q in quotes]
root=ROOT/'finagent'/'docs'
cands=[]; excluded_quote=0
for p in sorted(root.glob('*.md')):
    if p.name in cur_names: continue
    t=p.read_text(encoding='utf-8',errors='ignore')
    st=strip(t)
    if any(q and q in st for q in qstrip):
        excluded_quote+=1; continue
    if len(t.strip())<200: continue
    cands.append((p,len(t),len(st)))
print('candidates',len(cands),'excluded_quote',excluded_quote,'current top-level',len(cur_names))
rng=random.Random(20261226); rng.shuffle(cands)
sel=cands[:77]
sel=sorted(sel,key=lambda x:x[0].name)
(OUT/'distractor_docs_154.txt').write_text('\n'.join(p.name for p,_,_ in sel)+'\n',encoding='utf-8')
(OUT/'distractor_docs_154_meta.json').write_text(json.dumps([{'name':p.name,'chars':n,'bytes':p.stat().st_size} for p,n,_ in sel],ensure_ascii=False,indent=2),encoding='utf-8')
print('selected',len(sel),'total chars',sum(n for _,n,_ in sel),'min/median/max chars',min(n for _,n,_ in sel),sorted(n for _,n,_ in sel)[len(sel)//2],max(n for _,n,_ in sel))
