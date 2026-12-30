# -*- coding: utf-8 -*-
import pathlib,re,json,sqlite3,random,os,build_corpus as bc
ROOT=pathlib.Path(r'C:/Users/<USER>'); root=ROOT/'finagent/docs'
OUT=pathlib.Path(__file__).resolve().parent
TARGET=int(os.environ.get('TARGET_CHUNKS','7317'))
MAX_DOC_CHUNKS=int(os.environ.get('MAX_DOC_CHUNKS','500'))
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); cur={r[0] for r in con.execute('select distinct doc_id from chunks')}; con.close()
curnames={d[len('finagent/docs/'):] for d in cur if d.startswith('finagent/docs/') and '/' not in d[len('finagent/docs/'):]}
quotes=[json.loads(l)['quote'] for l in (OUT/'evidence_units.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
strip=lambda s: re.sub(r'\s+','',s); qs=[strip(q) for q in quotes]
cache=OUT/'candidate_doc_chunks.json'
if cache.exists():
    cc={x['name']:x for x in json.loads(cache.read_text(encoding='utf-8'))}
else:
    cc={}
    for p in sorted(root.glob('*.md')):
        if p.name in curnames: continue
        t=p.read_text(encoding='utf-8',errors='ignore')
        if len(t.strip())<200: continue
        if any(q in strip(t) for q in qs): continue
        c=0
        for sec in bc.split_sections(t):
            for ch in bc.chunk_section(sec):
                ch=ch.strip()
                if len(ch)>=10 and not bc.heading_only(ch): c+=1
        cc[p.name]={'name':p.name,'chunks':c,'bytes':p.stat().st_size,'chars':len(t)}
    cache.write_text(json.dumps(list(cc.values()),ensure_ascii=False,indent=2),encoding='utf-8')
docs=[x for x in cc.values() if 0<x['chunks']<=MAX_DOC_CHUNKS]
rng=random.Random(20261227); rng.shuffle(docs)
sel=[]; tot=0
for d in docs:
    sel.append(d); tot+=d['chunks']
    if tot>=TARGET: break
(OUT/'distractor_chunkmatched_docs.txt').write_text('\n'.join(d['name'] for d in sel)+'\n',encoding='utf-8')
(OUT/'distractor_chunkmatched_meta.json').write_text(json.dumps({'target':TARGET,'max_doc_chunks':MAX_DOC_CHUNKS,'n_docs':len(sel),'new_chunks':tot,'selected':sel},ensure_ascii=False,indent=2),encoding='utf-8')
print('eligible',len(docs),'selected',len(sel),'new_chunks',tot,'max',max(x['chunks'] for x in sel),'min',min(x['chunks'] for x in sel))
