# -*- coding: utf-8 -*-
"""Parse/validate advisor-authored multi-evidence query set (8 pairs)."""
import json, re, sqlite3, pathlib, collections
OUT=pathlib.Path(__file__).resolve().parent
reply=(OUT/'advisor_reply_rag_multi_queries.md').read_text(encoding='utf-8')
tail=reply.rsplit('## 顾问答复',1)[-1]
blocks=re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I) or re.findall(r'```\s*(\[.*?\])\s*```',tail,flags=re.S)
assert blocks,'no json block'
# optional rewritten queries (advisor rewrite round)
rw={}
rp=OUT/'advisor_reply_rag_multi_rewrite.md'
if rp.exists():
    rtail=rp.read_text(encoding='utf-8').rsplit('## 顾问答复',1)[-1]
    rblocks=re.findall(r'```json\s*(.*?)```',rtail,flags=re.S|re.I) or re.findall(r'```\s*(\[.*?\])\s*```',rtail,flags=re.S)
    for b in rblocks:
        try:
            rv=json.loads(b)
            if isinstance(rv,list):
                for it in rv:
                    if isinstance(it,dict) and 'pid' in it and 'query' in it:
                        rw[str(it['pid'])]=str(it['query']).strip()
                if rw: break
        except Exception: pass
payload=None
for b in blocks:
    try:
        v=json.loads(b)
        if isinstance(v,dict) and 'queries' in v: v=v['queries']
        if isinstance(v,list) and any(isinstance(x,dict) and 'pid' in x for x in v):
            payload=v; break
    except Exception: pass
assert payload is not None,'parse failed'
pairs={x['pid']:x for x in json.loads((OUT/'advisor_multi_sources.json').read_text(encoding='utf-8'))}
norm=lambda s: re.sub(r'\s+',' ',s).strip()
strip=lambda s: re.sub(r'\s+','',s)
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
chunks=collections.defaultdict(list)
for cid,doc,text in con.execute('select id,doc_id,text from chunks'):
    chunks[doc].append((cid-1,text))
con.close()
def match_quote(quote,text):
    exact=quote in text
    strip_hit=strip(quote) in strip(text) if quote else False
    if not strip_hit: return None
    mode='exact' if exact else 'whitespace_stripped'
    raw=quote
    if not exact:
        sm=[]; sp=[]
        for pos,ch in enumerate(text):
            if not ch.isspace(): sm.append(ch); sp.append(pos)
        p0=''.join(sm).find(strip(quote))
        if p0>=0: raw=text[sp[p0]:sp[p0+len(strip(quote))-1]+1]
    return raw,mode
out=[]; ann=[]; report=[]
for i,x in enumerate(payload,1):
    pid=str(x.get('pid','')).strip(); pair=pairs.get(pid)
    if not pair: report.append({'pid':pid,'status':'bad_pid'}); continue
    if not x.get('usable',True): report.append({'pid':pid,'status':'advisor_unusable','note':x.get('note','')}); continue
    q=rw.get(pid, str(x.get('query','')).strip()); ans=str(x.get('answer','')).strip()
    qs=x.get('quotes') or {}
    qa=str(qs.get('A','')).strip(); qb=str(qs.get('B','')).strip()
    ma=match_quote(qa,pair['A']['text']); mb=match_quote(qb,pair['B']['text'])
    swapped=False
    if (not ma or not mb):
        # allow swapped A/B if that validates
        ma2=match_quote(qb,pair['A']['text']); mb2=match_quote(qa,pair['B']['text'])
        if ma2 and mb2:
            ma,mb=ma2,mb2; qa,qb=qb,qa; swapped=True
        else:
            report.append({'pid':pid,'status':'quote_invalid','A':ma is not None,'B':mb is not None,'qa':qa,'qb':qb}); continue
    if not q or not ans:
        report.append({'pid':pid,'status':'empty_q_or_a'}); continue
    rawA,modeA=ma; rawB,modeB=mb
    accA=[cid for cid,t in chunks[pair['A']['doc_id']] if strip(qa) in strip(t)]
    accB=[cid for cid,t in chunks[pair['B']['doc_id']] if strip(qb) in strip(t)]
    qq=norm(q); src=norm(pair['A']['text'])+' \n '+norm(pair['B']['text'])
    m=0
    for a in range(len(qq)):
        for b in range(a+m+1,len(qq)+1):
            if qq[a:b] in src: m=b-a
            else: break
    qid=f'M{i:02d}'
    req=[{'label':'A','doc_id':pair['A']['doc_id'],'quote':qa,'source_chunk_id_0based':pair['A']['chunk_id_0based'],'acceptable_chunks':accA},
         {'label':'B','doc_id':pair['B']['doc_id'],'quote':qb,'source_chunk_id_0based':pair['B']['chunk_id_0based'],'acceptable_chunks':accB}]
    rec={'id':qid,'pid':pid,'query':q,'gold_doc':pair['A']['doc_id'],'gold_keyword':rawA,
         'gold_answer':ans,'gold_docs':[pair['A']['doc_id'],pair['B']['doc_id']],
         'required_quotes':req,'query_type':'multi_evidence','advisor_authored':True,
         'blind_to_retrieval_outputs':True,'human_blind':False,'quote_swapped':swapped}
    out.append(rec)
    ann.append({**rec,'corpus':'v2_77','set':'multi8','uid':f'v2_77:multi8:{qid}',
                'chunk_id_scheme':'zero_based_matching_run_eval'})
    report.append({'pid':pid,'status':'ok','qid':qid,'swapped':swapped,
                   'A':{'quote':qa,'match':modeA,'len':len(qa),'acceptable_chunks':accA,'source_chunk_0':pair['A']['chunk_id_0based']},
                   'B':{'quote':qb,'match':modeB,'len':len(qb),'acceptable_chunks':accB,'source_chunk_0':pair['B']['chunk_id_0based']},
                   'query':q,'answer':ans,'max_common_substring_query_sources':m})
(OUT/'queries_multi_synth.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in out)+'\n',encoding='utf-8')
(OUT/'queries_multi_synth_annotated.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in ann)+'\n',encoding='utf-8')
(OUT/'multi_synth_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
print('valid',len(out),'/',len(payload))
