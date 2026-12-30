# -*- coding: utf-8 -*-
"""Parse/validate advisor-authored synthetic queries and build annotation."""
import json, re, sqlite3, pathlib, collections
OUT=pathlib.Path(__file__).resolve().parent
reply=(OUT/'advisor_reply_rag_synth_queries.md').read_text(encoding='utf-8')
# take last fenced json block containing sid
# reply embeds the prompt (which itself contains ```json text); take fenced blocks found after the last '## 顾问答复'
tail = reply.rsplit('## 顾问答复', 1)[-1]
blocks = re.findall(r'```json\s*(.*?)```', tail, flags=re.S|re.I)
if not blocks:
    blocks = re.findall(r'```\s*(\[.*?\])\s*```', tail, flags=re.S)
assert blocks, 'no json block in advisor reply'
payload=None
for b in blocks:
    try:
        v=json.loads(b)
        if isinstance(v,dict) and 'queries' in v: v=v['queries']
        if isinstance(v,list) and any(isinstance(x,dict) and 'sid' in x for x in v):
            payload=v; break
    except Exception:
        pass
assert payload is not None, 'could not parse json list with sid'
src={x['sid']:x for x in json.loads((OUT/'advisor_query_sources.json').read_text(encoding='utf-8'))}
norm=lambda s: re.sub(r'\s+',' ',s).strip()
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
chunks=collections.defaultdict(list)
for cid,doc,text in con.execute('select id,doc_id,text from chunks'):
    chunks[doc].append((cid-1,text))
con.close()
out=[]; ann=[]; report=[]
for i,x in enumerate(payload,1):
    sid=str(x.get('sid','')).strip(); s=src.get(sid)
    if not s: report.append({'sid':sid,'status':'bad_sid'}); continue
    if not x.get('usable',True): report.append({'sid':sid,'status':'advisor_unusable','note':x.get('note','')}); continue
    q=str(x.get('query','')).strip(); quote=str(x.get('quote','')).strip(); ans=str(x.get('answer','')).strip()
    text=s['text']
    exact = quote in text
    norm_hit = norm(quote) in norm(text) if quote else False
    stripped = re.sub(r'\s+', '', quote)
    strip_text = re.sub(r'\s+', '', text)
    strip_hit = stripped in strip_text if stripped else False
    if not strip_hit:
        report.append({'sid':sid,'status':'quote_not_substring','exact':exact,'norm':norm_hit,'strip':strip_hit,'quote':quote}); continue
    if not q or not ans:
        report.append({'sid':sid,'status':'empty_q_or_a'}); continue
    mode = 'exact' if exact else ('whitespace_normalized' if norm_hit else 'whitespace_stripped')
    # canonical keyword = actual raw source span (so norm() matches source when possible)
    raw_span = quote
    if not norm_hit:
        smap=[]; spos=[]
        for pos,ch in enumerate(text):
            if not ch.isspace(): smap.append(ch); spos.append(pos)
        p0=''.join(smap).find(stripped)
        if p0>=0:
            raw_span = text[spos[p0]:spos[p0+len(stripped)-1]+1]
    qq=norm(q); q_norm=norm(quote)
    # max common contiguous substring length between query and source (rough leak)
    m=0
    for a in range(len(qq)):
        for b in range(a+m+1,len(qq)+1):
            if qq[a:b] in norm(text): m=b-a
            else: break
    acc=[cid for cid,t in chunks[s['doc_id']] if stripped in re.sub(r'\s+','',t)]
    qid=f'A{i:02d}'
    rec={'id':qid,'sid':sid,'query':q,'gold_doc':s['doc_id'],'gold_keyword':raw_span,
         'gold_quote':quote,'gold_answer':ans,'query_type':x.get('query_type','other'),
         'source_chunk_id_0based':s['chunk_id_0based'],'advisor_authored':True,
         'blind_to_retrieval_outputs':True,'human_blind':False}
    out.append(rec)
    ann.append({**rec,'corpus':'v2_77','set':'advisor12','uid':f'v2_77:advisor12:{qid}',
                'acceptable_chunks':acc,'chunk_id_scheme':'zero_based_matching_run_eval',
                'acceptable_chunks_rule':'chunks in gold_doc containing exact (whitespace-normalized) advisor gold_quote',
                'gold_keywords':[{'doc':s['doc_id'],'keyword':quote,'occurrences':[]}],
                'lexical_support_presence':'present','answerability':'not_assessed'})
    report.append({'sid':sid,'status':'ok','quote_match_mode':mode,'qid':qid,'source_chunk_0':s['chunk_id_0based'],
                   'quote_len':len(quote),'acceptable_chunks':acc,'query':q,'answer':ans,
                   'quote':quote,'max_common_substring_query_source':m,'query_type':rec['query_type']})
(OUT/'queries_advisor_synth.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in out)+'\n',encoding='utf-8')
(OUT/'queries_advisor_synth_annotated.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in ann)+'\n',encoding='utf-8')
(OUT/'advisor_synth_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
print('valid',len(out),'/',len(payload))
