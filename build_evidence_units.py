# -*- coding: utf-8 -*-
"""Build evidence_units.jsonl for advisor12 and multi8 (synthetic LLM, human_certified=false)."""
import json, pathlib, re
ROOT=pathlib.Path(r'C:/Users/<USER>'); OUT=pathlib.Path(__file__).resolve().parent
def docpath(doc_id):
    if doc_id.startswith('finagent/'): return ROOT/doc_id
    if doc_id.startswith('factor-falsification/'): return ROOT/doc_id
    if doc_id.startswith('futures_thesis/'): return pathlib.Path(r'D:\Documents\Downloads\thesis_results_20261030')/doc_id.split('/',1)[1]
    return ROOT/doc_id
def locate(text, quote):
    norm=lambda s: re.sub(r'\s+',' ',s).strip()
    strip=lambda s: re.sub(r'\s+','',s)
    if quote in text:
        s=text.index(quote); return s,s+len(quote),'exact'
    # whitespace-stripped mapping
    sm=[]; sp=[]
    for i,ch in enumerate(text):
        if not ch.isspace(): sm.append(ch); sp.append(i)
    p=''.join(sm).find(strip(quote))
    if p<0: return None
    s=sp[p]; e=sp[p+len(strip(quote))-1]+1
    return s,e,'whitespace_stripped'
rows=[]
# single 12
for l in (OUT/'queries_advisor_synth_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if not l.strip(): continue
    r=json.loads(l)
    p=docpath(r['gold_doc']); text=p.read_text(encoding='utf-8',errors='ignore')
    loc=locate(text,r['gold_quote'])
    if not loc:
        print('MISS single',r['id']); continue
    s,e,mode=loc
    rows.append({'query_id':r['id'],'stratum':'advisor12_single','unit_id':f"{r['id']}_U1",'doc_id':r['gold_doc'],
                 'char_start':s,'char_end':e,'quote':r['gold_quote'],'required':True,'logic':'single',
                 'author':'synthetic_llm','human_certified':False,'match_mode':mode})
# multi 8
for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if not l.strip(): continue
    r=json.loads(l)
    for u in r['required_quotes']:
        p=docpath(u['doc_id']); text=p.read_text(encoding='utf-8',errors='ignore')
        loc=locate(text,u['quote'])
        if not loc:
            print('MISS multi',r['id'],u['label']); continue
        s,e,mode=loc
        rows.append({'query_id':r['id'],'stratum':'multi39_AND','unit_id':f"{r['id']}_{u['label']}",'doc_id':u['doc_id'],
                     'char_start':s,'char_end':e,'quote':u['quote'],'required':True,'logic':'AND',
                     'author':'synthetic_llm','human_certified':False,'match_mode':mode})
(OUT/'evidence_units.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in rows)+'\n',encoding='utf-8')
print('rows',len(rows),'single',sum(x['stratum']=='advisor12_single' for x in rows),'multi',sum(x['stratum']=='multi39_AND' for x in rows))
print('modes', {m:sum(x['match_mode']==m for x in rows) for m in set(x['match_mode'] for x in rows)})
