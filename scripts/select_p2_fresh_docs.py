# -*- coding: utf-8 -*-
import pathlib,re,sqlite3,hashlib,json,random,collections
ROOT=pathlib.Path(r'C:/Users/<USER>')
# old docs in v2_77
con=sqlite3.connect('rag_expanded_bge_v2.db'); old_docs=set(r[0] for r in con.execute('select distinct doc_id from chunks')); con.close()
# old quotes/keywords from annotated files
old_terms=set()
for f in pathlib.Path('.').glob('queries_*annotated*.jsonl'):
    for l in open(f,encoding='utf-8'):
        if not l.strip(): continue
        d=json.loads(l)
        if d.get('gold_keyword'): old_terms.add(d['gold_keyword'])
        if d.get('gold_quote'): old_terms.add(d['gold_quote'])
        for u in d.get('required_quotes',[]):
            if u.get('quote'): old_terms.add(u['quote'])
# strip ws helper for overlap check
strip=lambda s: re.sub(r'\s+','',s)
old_terms_s=[strip(x) for x in old_terms if len(strip(x))>=8]
def docpath(rel): return ROOT/rel
def doc_id_for(p):
    if str(p).startswith(str(ROOT/'finagent')):
        return 'finagent/'+str(p.relative_to(ROOT/'finagent')).replace('\\','/')
    return str(p.relative_to(ROOT)).replace('\\','/')
cands=[]; seen_hashes={}
for root in [ROOT/'finagent'/'docs', ROOT/'factor-falsification']:
    if not root.exists(): continue
    for p in root.rglob('*.md'):
        rel=doc_id_for(p)
        if rel in old_docs: continue
        rp=str(p).lower()
        if any(x in rp for x in ['_tmp','backup','.bak','archive','node_modules','/tmp/','__pycache__']): continue
        try: st=p.stat(); txt=p.read_text(encoding='utf-8',errors='ignore')
        except Exception: continue
        if st.st_size<1000 or st.st_size>50000: continue
        if len(txt.strip())<800: continue
        h=hashlib.sha256(txt.encode()).hexdigest()
        if h in seen_hashes: continue
        # quote/keyword overlap check (any old term >=8 chars in doc stripped)
        stxt=strip(txt)
        overlap=any(t in stxt for t in old_terms_s)
        # simple content quality
        if len(re.findall(r'[A-Za-z0-9\u4e00-\u9fff]',txt))<500: continue
        seen_hashes[h]=rel
        cands.append({'doc_id':rel,'path':str(p),'size':st.st_size,'sha256':h,'old_term_overlap':overlap,'cjk_ratio':round(len(re.findall(r'[\u4e00-\u9fff]',txt))/max(1,len(txt)),2)})
print('candidates raw',len(cands),'with old term overlap',sum(1 for x in cands if x['old_term_overlap']))
clean=[x for x in cands if not x['old_term_overlap']]
print('clean',len(clean),'dirs',collections.Counter(str(pathlib.Path(x['doc_id']).parent) for x in clean).most_common(10))
# stratified by top dir; deterministic 180 docs
rng=random.Random(20261224); rng.shuffle(clean)
sel=clean[:180]; sel.sort(key=lambda x:x['doc_id'])
print('selected',len(sel),'size MB',round(sum(x['size'] for x in sel)/1e6,2),'dirs',len(set(str(pathlib.Path(x['doc_id']).parent) for x in sel)))
pathlib.Path('p2_fresh_docs_candidates.json').write_text(json.dumps(cands,ensure_ascii=False,indent=2),encoding='utf-8')
pathlib.Path('p2_fresh_docs_selected180.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2),encoding='utf-8')
pathlib.Path('p2_fresh_docs_stats.json').write_text(json.dumps({'raw_candidates':len(cands),'old_term_overlap_excluded':sum(1 for x in cands if x['old_term_overlap']),'clean':len(clean),'selected':len(sel),'selected_bytes':sum(x['size'] for x in sel),'seed':20261224,'filters':'not in v2_77; exclude _tmp/backup/archive/tmp; size 1KB-50KB; unique sha256; no old annotated quote/keyword (stripped>=8) substring; alnum>=500'},ensure_ascii=False,indent=2),encoding='utf-8')
