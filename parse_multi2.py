# -*- coding: utf-8 -*-
"""Parse/validate multi2 (13 pairs) and merge with multi8 -> multi21."""
import json, re, sqlite3, pathlib, collections
OUT=pathlib.Path(__file__).resolve().parent
reply=(OUT/'advisor_reply_rag_multi2_queries.md').read_text(encoding='utf-8')
tail=reply.rsplit('## 顾问答复',1)[-1]
blocks=re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I) or re.findall(r'```\s*(\[.*?\])\s*```',tail,flags=re.S)
payload=None
for b in blocks:
    try:
        v=json.loads(b)
        if isinstance(v,dict) and 'queries' in v: v=v['queries']
        if isinstance(v,list) and any(isinstance(x,dict) and 'pid' in x for x in v): payload=v; break
    except Exception: pass
assert payload is not None
pairs={x['pid']:x for x in json.loads((OUT/'advisor_multi2_sources.json').read_text(encoding='utf-8'))}
strip=lambda s: re.sub(r'\s+','',s)
norm=lambda s: re.sub(r'\s+',' ',s).strip()
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
chunks=collections.defaultdict(list)
for cid,doc,text in con.execute('select id,doc_id,text from chunks'): chunks[doc].append((cid-1,text))
con.close()
def match_quote(quote,text):
    if strip(quote) not in strip(text): return None
    if quote in text: return quote,'exact'
    sm=[]; sp=[]
    for pos,ch in enumerate(text):
        if not ch.isspace(): sm.append(ch); sp.append(pos)
    p=''.join(sm).find(strip(quote))
    return text[sp[p]:sp[p+len(strip(quote))-1]+1],'whitespace_stripped'
out=[]; ann=[]; report=[]
for x in payload:
    pid=str(x.get('pid','')).strip(); pair=pairs.get(pid)
    if not pair: report.append({'pid':pid,'status':'bad_pid'}); continue
    if not x.get('usable',True): report.append({'pid':pid,'status':'advisor_unusable'}); continue
    q=str(x.get('query','')).strip(); ans=str(x.get('answer','')).strip()
    if re.search(r'Q0\d|_A|_B|第[一二]段|材料',q):
        report.append({'pid':pid,'status':'label_or_unnatural','query':q}); continue
    qs=x.get('quotes') or {}; qa=str(qs.get('A','')).strip(); qb=str(qs.get('B','')).strip()
    ma=match_quote(qa,pair['A']['text']); mb=match_quote(qb,pair['B']['text'])
    swapped=False
    if not ma or not mb:
        ma2=match_quote(qb,pair['A']['text']); mb2=match_quote(qa,pair['B']['text'])
        if ma2 and mb2: ma,mb=ma2,mb2; qa,qb=qb,qa; swapped=True
        else: report.append({'pid':pid,'status':'quote_invalid'}); continue
    rawA,mA=ma; rawB,mB=mb
    accA=[cid for cid,t in chunks[pair['A']['doc_id']] if strip(qa) in strip(t)]
    accB=[cid for cid,t in chunks[pair['B']['doc_id']] if strip(qb) in strip(t)]
    qq=norm(q); src=norm(pair['A']['text'])+' \n '+norm(pair['B']['text'])
    m=0
    for a in range(len(qq)):
        for b in range(a+m+1,len(qq)+1):
            if qq[a:b] in src: m=b-a
            else: break
    qid=pid
    rec={'id':qid,'pid':pid,'query':q,'gold_doc':pair['A']['doc_id'],'gold_keyword':rawA,
         'gold_answer':ans,'gold_docs':[pair['A']['doc_id'],pair['B']['doc_id']],
         'required_quotes':[
             {'label':'A','doc_id':pair['A']['doc_id'],'quote':qa,'source_chunk_id_0based':pair['A']['chunk_id_0based'],'acceptable_chunks':accA},
             {'label':'B','doc_id':pair['B']['doc_id'],'quote':qb,'source_chunk_id_0based':pair['B']['chunk_id_0based'],'acceptable_chunks':accB}],
         'query_type':'multi_evidence','advisor_authored':True,'blind_to_retrieval_outputs':True,'human_blind':False,'quote_swapped':swapped}
    out.append(rec)
    ann.append({**rec,'corpus':'v2_77','set':'multi21','uid':f'v2_77:multi21:{qid}','chunk_id_scheme':'zero_based_matching_run_eval'})
    report.append({'pid':pid,'status':'ok','qid':qid,'swapped':swapped,'A':{'quote':qa,'match':mA,'len':len(qa),'acceptable_chunks':accA,'source_chunk_0':pair['A']['chunk_id_0based']},'B':{'quote':qb,'match':mB,'len':len(qb),'acceptable_chunks':accB,'source_chunk_0':pair['B']['chunk_id_0based']},'query':q,'answer':ans,'max_common_substring_query_sources':m})
(OUT/'queries_multi2.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in out)+'\n',encoding='utf-8')
(OUT/'multi2_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
# merge with multi8 (note multi8 query ids M01..M08; keep Q01..Q13)
old=[json.loads(l) for l in (OUT/'queries_multi_synth.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
oldann=[json.loads(l) for l in (OUT/'queries_multi_synth_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
allq=old+out; allann=[]
for r in oldann:
    rr=dict(r); rr['set']='multi21'; rr['uid']=f'v2_77:multi21:{rr["id"]}'; allann.append(rr)
allann+=ann
(OUT/'queries_multi21.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in allq)+'\n',encoding='utf-8')
(OUT/'queries_multi21_annotated.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in allann)+'\n',encoding='utf-8')
print('valid multi2',len(out),'/',len(payload),'merged',len(allq))
print(json.dumps([r for r in report if r['status']!='ok'],ensure_ascii=False,indent=2))
