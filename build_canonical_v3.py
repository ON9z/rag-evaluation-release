# -*- coding: utf-8 -*-
"""Build canonical v3 unit->acceptable_chunk mapping without touching historical annotations."""
import json,glob,pathlib,sqlite3,hashlib,unicodedata,collections,datetime
OUT=pathlib.Path('.')
DEF_VERSION='rag-def-v3-20261224'
NORMALIZER_ID='NFKC_casefold_remove_unicode_ws_v1'
def N(s):
    s=unicodedata.normalize('NFKC', str(s)).casefold()
    return ''.join(ch for ch in s if not ch.isspace())
CORPUS_DB={'old55':'rag_500_bge.db','v2_55':'rag_500_bge_v2.db','old77':'rag_expanded_bge.db','v2_77':'rag_expanded_bge_v2.db','c300_55':'rag_300_bge_v2.db','c800_55':'rag_800_bge_v2.db','ov0_55':'rag_500_ov0_bge_v2.db'}
dbs={}
for corpus,fn in CORPUS_DB.items():
    p=OUT/fn
    if not p.exists(): continue
    con=sqlite3.connect(p)
    rows=con.execute('select id,doc_id,text from chunks').fetchall(); con.close()
    chunks=[{'cid':i-1,'doc':d,'text':t,'n':N(t)} for i,d,t in rows]
    dbs[corpus]={'file':fn,'chunks':chunks,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def unit_sets(corpus,units):
    db=dbs[corpus]; out=[]
    for u in units:
        target=N(u['anchor'])
        same=[c['cid'] for c in db['chunks'] if c['doc']==u['doc_id'] and target and target in c['n']]
        outside=[c['cid'] for c in db['chunks'] if c['doc']!=u['doc_id'] and target and target in c['n']]
        out.append({**u,'v3_acceptable':sorted(same),'outside_chunks':sorted(outside)})
    return out
rows=[]; file_stats={}; mismatches=[]; outside=[]; empty=[]
files=sorted(glob.glob('queries_*annotated*.jsonl'))
for f in files:
    recs=[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]
    st={'n':len(recs),'units':0,'mismatch':0,'outside_units':0,'empty_v3_units':0,'empty_legacy_units':0,'eligible':0,'ineligible':0}
    for r in recs:
        corpus=r.get('corpus'); db=dbs.get(corpus)
        if not db:
            st.setdefault('missing_db',[]).append(corpus); continue
        units=[]
        if 'required_quotes' in r:
            for u in r['required_quotes']:
                units.append({'label':u.get('label'),'doc_id':u.get('doc_id'),'anchor':u.get('quote',''),'anchor_type':'required_quote','legacy_acceptable':sorted(u.get('acceptable_chunks',[]))})
        elif r.get('gold_quote') is not None:
            units.append({'label':'U1','doc_id':r.get('gold_doc'),'anchor':r.get('gold_quote',''),'anchor_type':'required_quote','legacy_acceptable':sorted(r.get('acceptable_chunks',[]))})
        elif r.get('gold_keyword') is not None:
            units.append({'label':'U1','doc_id':r.get('gold_doc'),'anchor':r.get('gold_keyword',''),'anchor_type':'gold_keyword','legacy_acceptable':sorted(r.get('acceptable_chunks',[]))})
        vunits=unit_sets(corpus,units)
        eq=all(u['v3_acceptable']==u['legacy_acceptable'] for u in vunits)
        m=len(vunits); st['units']+=m
        if not eq:
            st['mismatch']+=1
            mismatches.append({'file':f,'uid':r.get('uid'),'id':r.get('id'),'corpus':corpus,'units':[{'label':u['label'],'legacy':u['legacy_acceptable'],'v3':u['v3_acceptable']} for u in vunits if u['v3_acceptable']!=u['legacy_acceptable']]})
        for u in vunits:
            if u['outside_chunks']:
                st['outside_units']+=1; outside.append({'file':f,'id':r.get('id'),'corpus':corpus,'unit':u['label'],'doc':u['doc_id'],'outside_chunks':u['outside_chunks'][:10],'n_outside':len(u['outside_chunks'])})
            if not u['v3_acceptable']:
                st['empty_v3_units']+=1; empty.append({'file':f,'id':r.get('id'),'corpus':corpus,'unit':u['label'],'reason':'no_v3_acceptable_chunk'})
            if not u['legacy_acceptable']:
                st['empty_legacy_units']+=1
        eligible = m>0 and all(u['v3_acceptable'] for u in vunits)
        if eligible: st['eligible']+=1
        else: st['ineligible']+=1
        rows.append({'source_file':f,'uid':r.get('uid'),'id':r.get('id'),'corpus':corpus,'corpus_db':db['file'],'set':r.get('set'),'m_units':m,'eligible':eligible,'equal_legacy':eq,
                     'unit_mapping_hash':hashlib.sha256(json.dumps(vunits,ensure_ascii=False,sort_keys=True).encode()).hexdigest(),
                     'units':vunits})
    file_stats[f]=st
# evidence_units.jsonl cross-check
eu=[json.loads(l) for l in open('evidence_units.jsonl',encoding='utf-8') if l.strip()]
eu_info={'n':len(eu),'match_mode':dict(collections.Counter(u.get('match_mode') for u in eu)),'required_true':sum(bool(u.get('required')) for u in eu),'human_certified_true':sum(bool(u.get('human_certified')) for u in eu)}
# derived occurrences for single24/para24 not touching originals
lex=[]
for f in ['queries_single24_annotated.jsonl','queries_para24_annotated.jsonl']:
    for l in open(f,encoding='utf-8'):
        if not l.strip(): continue
        r=json.loads(l); corpus=r.get('corpus','v2_77'); db=dbs[corpus]; anchor=r.get('gold_quote') or r.get('gold_keyword') or ''; n=N(anchor)
        occ=sum(1 for c in db['chunks'] if c['doc']==r['gold_doc'] and n and n in c['n'])
        lex.append({'source_file':f,'id':r['id'],'corpus':corpus,'legacy_lexical_support_presence':r.get('lexical_support_presence','MISSING'),'legacy_occurrences_count':sum(len(k.get('occurrences',[])) for k in r.get('gold_keywords',[])),'derived_v3_acceptable_chunk_count':occ,'quarantined_legacy_field': (r.get('lexical_support_presence')=='present' and sum(len(k.get('occurrences',[])) for k in r.get('gold_keywords',[]))==0)})
manifest={'definition_version':DEF_VERSION,'normalizer_id':NORMALIZER_ID,'normalizer_formula':'remove_unicode_ws(NFKC(s).casefold())','created_at':datetime.datetime.now().astimezone().isoformat(),'source_files':{f:hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest() for f in files+['evidence_units.jsonl']},'corpus_dbs':{k:{'file':v['file'],'sha256':v['sha256'],'n_chunks':len(v['chunks'])} for k,v in dbs.items()},'n_records':len(rows),'n_units':sum(r['m_units'] for r in rows),'file_stats':file_stats,'mismatch_n':len(mismatches),'outside_units_n':len(outside),'empty_v3_units_n':len(empty),'evidence_units':eu_info,'single24_para24_lexical':{'n':len(lex),'quarantined_present_empty':sum(x['quarantined_legacy_field'] for x in lex)}}
(OUT/'canonical_units_v3.json').write_text(json.dumps({'manifest':manifest,'rows':rows,'mismatches':mismatches,'outside':outside,'empty':empty,'single24_para24_lexical':lex},ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'canonical_v3_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in manifest.items() if k not in ('file_stats','source_files','corpus_dbs')},ensure_ascii=False,indent=2))
print('file_stats',json.dumps(file_stats,ensure_ascii=False,indent=2))
