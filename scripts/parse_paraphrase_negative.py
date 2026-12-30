# -*- coding: utf-8 -*-
"""Parse/validate advisor paraphrase + designed negative expansion (12 pairs)."""
import json, re, sqlite3, pathlib
ROOT=pathlib.Path(r'C:/Users/<USER>'); OUT=pathlib.Path(__file__).resolve().parent
def docpath(doc_id):
    if doc_id.startswith('finagent/'): return ROOT/doc_id
    if doc_id.startswith('factor-falsification/'): return ROOT/doc_id
    if doc_id.startswith('futures_thesis/'): return pathlib.Path(r'D:\Documents\Downloads\thesis_results_20261030')/doc_id.split('/',1)[1]
    return ROOT/doc_id
norm=lambda s: re.sub(r'\s+',' ',s).strip()
strip=lambda s: re.sub(r'\s+','',s)
reply=(OUT/'advisor_reply_rag_paraphrase_negative.md').read_text(encoding='utf-8')
tail=reply.rsplit('## 顾问答复',1)[-1]
blocks=re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I) or re.findall(r'```\s*(\[.*?\])\s*```',tail,flags=re.S)
payload=None
for b in blocks:
    try:
        v=json.loads(b)
        if isinstance(v,list) and any(isinstance(x,dict) and 'id' in x for x in v): payload=v; break
    except Exception: pass
assert payload is not None
orig={}
for l in (OUT/'queries_advisor_synth_annotated.jsonl').read_text(encoding='utf-8').splitlines():
    if l.strip():
        r=json.loads(l); orig[r['id']]=r
sources={x['sid']:x for x in json.loads((OUT/'advisor_query_sources.json').read_text(encoding='utf-8'))}
# full corpus texts for absence check
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
chunk_texts=[r[0] for r in con.execute('select text from chunks')]
docs=[r[0] for r in con.execute('select distinct doc_id from chunks')]
con.close()
doc_texts=[]
for d in docs:
    p=docpath(d)
    if p.exists(): doc_texts.append(p.read_text(encoding='utf-8',errors='ignore'))
corpus_strip=[strip(t) for t in chunk_texts+doc_texts]
def max_common(q,text):
    qq=norm(q); t=norm(text); m=0
    for a in range(len(qq)):
        for b in range(a+m+1,len(qq)+1):
            if qq[a:b] in t: m=b-a
            else: break
    return m
pq=[]; nq=[]; report=[]
for x in payload:
    oid=str(x.get('id','')).strip(); o=orig.get(oid)
    if not o: report.append({'id':oid,'status':'bad_id'}); continue
    para=str(x.get('paraphrase_query','')).strip(); neg=str(x.get('negative_query','')).strip()
    ad=str(x.get('altered_detail','')).strip(); exp=str(x.get('negative_expectation','')).strip()
    if not para or not neg or not ad:
        report.append({'id':oid,'status':'empty_field'}); continue
    src=sources.get(o.get('sid'),{}).get('text','')
    mc_para=max_common(para,src); mc_orig=max_common(o['query'],src)
    p_rec={'id':f'PL{oid[1:]}','original_id':oid,'query':para,'gold_doc':o['gold_doc'],'gold_keyword':o['gold_keyword'],
           'gold_quote':o['gold_quote'],'gold_answer':o['gold_answer'],'original_query':o['query'],
           'advisor_authored':True,'stratum':'paraphrase12_single'}
    pq.append(p_rec)
    ad_strip=strip(ad); present_chunks=sum(1 for t in corpus_strip[:len(chunk_texts)] if ad_strip in t)
    present_docs=sum(1 for t in corpus_strip[len(chunk_texts):] if ad_strip in t)
    valid_neg = (present_chunks==0 and present_docs==0)
    n_rec={'id':f'NG{oid[1:]}','original_id':oid,'query':neg,'altered_detail':ad,'negative_expectation':exp,
           'original_query':o['query'],'gold_doc':o['gold_doc'],'gold_keyword':o['gold_keyword'],
           'altered_present_chunks':present_chunks,'altered_present_docs':present_docs,
           'valid_corpus_absent':valid_neg,'advisor_authored':True,'human_certified':False,
           'stratum':'designed_negative12'}
    if valid_neg: nq.append(n_rec)
    report.append({'id':oid,'status':'ok','paraphrase_id':p_rec['id'],'neg_id':n_rec['id'],
                   'max_common_para_src':mc_para,'max_common_orig_src':mc_orig,
                   'altered_detail':ad,'present_chunks':present_chunks,'present_docs':present_docs,
                   'valid_negative':valid_neg,'paraphrase_query':para,'negative_query':neg,'negative_expectation':exp})
(OUT/'queries_paraphrase12.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in pq)+'\n',encoding='utf-8')
(OUT/'queries_negative12.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in nq)+'\n',encoding='utf-8')
(OUT/'paraphrase_negative_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
print('paraphrases',len(pq),'valid negatives',len(nq))
