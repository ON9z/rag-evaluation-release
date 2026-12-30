# -*- coding: utf-8 -*-
import json, re, sqlite3, pathlib, collections
OUT=pathlib.Path(__file__).resolve().parent; ROOT=pathlib.Path(r'C:/Users/<USER>')
def docpath(doc_id):
    if doc_id.startswith('finagent/'): return ROOT/doc_id
    if doc_id.startswith('factor-falsification/'): return ROOT/doc_id
    if doc_id.startswith('futures_thesis/'): return pathlib.Path(r'D:\Documents\Downloads\thesis_results_20261030')/doc_id.split('/',1)[1]
    return ROOT/doc_id
strip=lambda s: re.sub(r'\s+','',s); norm=lambda s: re.sub(r'\s+',' ',s).strip()
reply=(OUT/'advisor_reply_rag_single2_expand.md').read_text(encoding='utf-8')
tail=reply.rsplit('## 顾问答复',1)[-1]
blocks=re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I) or re.findall(r'```\s*(\[.*?\])\s*```',tail,flags=re.S)
payload=None
for b in blocks:
    try:
        v=json.loads(b)
        if isinstance(v,dict) and 'queries' in v: v=v['queries']
        if isinstance(v,list) and any(isinstance(x,dict) and 'id' in x for x in v): payload=v; break
    except Exception: pass
assert payload is not None
src={x['sid']:x for x in json.loads((OUT/'advisor_single2_sources.json').read_text(encoding='utf-8'))}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); chunks=collections.defaultdict(list)
for cid,doc,text in con.execute('select id,doc_id,text from chunks'): chunks[doc].append((cid-1,text))
docs=[r[0] for r in con.execute('select distinct doc_id from chunks')]; con.close()
corpus_texts=[t for _,ts in chunks.items() for _,t in ts]+[docpath(d).read_text(encoding='utf-8',errors='ignore') for d in docs if docpath(d).exists()]
corpus_strip=[strip(t) for t in corpus_texts]
def match_quote(quote,text):
    if strip(quote) not in strip(text): return None
    if quote in text: return quote,'exact'
    sm=[]; sp=[]
    for pos,ch in enumerate(text):
        if not ch.isspace(): sm.append(ch); sp.append(pos)
    p=''.join(sm).find(strip(quote)); return text[sp[p]:sp[p+len(strip(quote))-1]+1],'whitespace_stripped'
def max_common(q,text):
    qq=norm(q); t=norm(text); m=0
    for a in range(len(qq)):
        for b in range(a+m+1,len(qq)+1):
            if qq[a:b] in t: m=b-a
            else: break
    return m
sing=[]; singann=[]; paras=[]; paraann=[]; negs=[]; report=[]
for x in payload:
    tid=str(x.get('id','')).strip(); s=src.get(tid)
    if not s: report.append({'id':tid,'status':'bad_id'}); continue
    if not x.get('usable',True): report.append({'id':tid,'status':'advisor_unusable'}); continue
    q=str(x.get('query','')).strip(); ans=str(x.get('answer','')).strip(); para=str(x.get('paraphrase_query','')).strip()
    neg=str(x.get('negative_query','')).strip(); ad=str(x.get('altered_detail','')).strip(); exp=str(x.get('negative_expectation','')).strip()
    quote=str(x.get('quote','')).strip()
    if re.search(r'T\d\d|_A|_B|第[一二]段|材料',q): report.append({'id':tid,'status':'label_or_unnatural'}); continue
    m=match_quote(quote,s['text'])
    if not m: report.append({'id':tid,'status':'quote_invalid'}); continue
    raw,mode=m
    acc=[cid for cid,t in chunks[s['doc_id']] if strip(quote) in strip(t)]
    qrec={'id':tid,'query':q,'gold_doc':s['doc_id'],'gold_keyword':raw,'gold_quote':quote,'gold_answer':ans,
          'query_type':x.get('query_type','other'),'advisor_authored':True,'stratum':'advisor_single2'}
    sing.append(qrec); singann.append({**qrec,'corpus':'v2_77','set':'single24','uid':f'v2_77:single24:{tid}','acceptable_chunks':acc,'chunk_id_scheme':'zero_based_matching_run_eval','human_certified':False})
    prec={'id':'P'+tid,'original_id':tid,'query':para,'gold_doc':s['doc_id'],'gold_keyword':raw,'gold_quote':quote,'gold_answer':ans,'original_query':q,'advisor_authored':True,'stratum':'paraphrase2'}
    paras.append(prec); paraann.append({**prec,'corpus':'v2_77','set':'para24','uid':f'v2_77:para24:{prec["id"]}','acceptable_chunks':acc,'chunk_id_scheme':'zero_based_matching_run_eval','human_certified':False})
    ad_strip=strip(ad)
    pres=sum(1 for t in corpus_strip if ad_strip and ad_strip in t)
    valid_neg=(bool(ad) and pres==0)
    if valid_neg:
        negs.append({'id':'N'+tid,'original_id':tid,'query':neg,'altered_detail':ad,'negative_expectation':exp,'original_query':q,'gold_doc':s['doc_id'],'gold_keyword':raw,'altered_present':0,'valid_corpus_absent':True,'advisor_authored':True,'human_certified':False,'stratum':'designed_negative2'})
    report.append({'id':tid,'status':'ok','quote_match':mode,'quote_len':len(quote),'acceptable_chunks':acc,
                   'max_common_query_src':max_common(q,s['text']),'max_common_para_src':max_common(para,s['text']),
                   'altered_detail':ad,'altered_present':pres,'valid_negative':valid_neg,
                   'query':q,'answer':ans,'quote':quote,'paraphrase_query':para,'negative_query':neg,'negative_expectation':exp})
(OUT/'queries_single2_annotated.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in singann)+'\n',encoding='utf-8')
(OUT/'queries_para2_annotated.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in paraann)+'\n',encoding='utf-8')
(OUT/'queries_single2.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in sing)+'\n',encoding='utf-8')
(OUT/'queries_para2.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in paras)+'\n',encoding='utf-8')
(OUT/'queries_neg2.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in negs)+'\n',encoding='utf-8')
(OUT/'single2_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('single',len(sing),'para',len(paras),'valid neg',len(negs),'of',len(payload))
print(json.dumps([r for r in report if r['status']!='ok'],ensure_ascii=False,indent=2))
print('neg invalid',[(r['id'],r['altered_detail'],r['altered_present']) for r in report if r['status']=='ok' and not r['valid_negative']])
