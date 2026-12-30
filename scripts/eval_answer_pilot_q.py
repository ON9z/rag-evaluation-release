# -*- coding: utf-8 -*-
import json, re, pathlib, sqlite3, random
OUT=pathlib.Path(__file__).resolve().parent
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
d=json.loads((OUT/'results_multi39_bgererank.json').read_text(encoding='utf-8'))
details={x['id']:x for x in d['hybrid_rerank']['details']}
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db'); texts={cid-1:t for cid,t in con.execute('select id,text from chunks')}; con.close()
ids=[f'Q{i:02d}' for i in range(1,9)]
def parse_reply(path):
    s=(OUT/path).read_text(encoding='utf-8'); tail=s.rsplit('## 顾问答复',1)[-1]
    for b in re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I):
        try:
            v=json.loads(b)
            if isinstance(v,list): return v
        except Exception: pass
    raise SystemExit('parse fail '+path)
def context_ids(arm,qid):
    if arm=='oracle': return [u['source_chunk_id_0based'] for u in ann[qid]['required_quotes']]
    return list(details[qid]['top5_ids'])
def eval_arm(arm,path):
    arr=parse_reply(path); by={x.get('id'):x for x in arr if isinstance(x,dict)}
    out=[]
    for qid in ids:
        a=ann[qid]; x=by.get(qid,{}); ans=str(x.get('answer','')).strip(); cited=[int(c) for c in (x.get('cited_chunk_ids') or []) if str(c).isdigit()]
        abst=bool(x.get('abstain',False)); ctx=context_ids(arm,qid); ctxset=set(ctx)
        units=[bool(set(cited)&set(u['acceptable_chunks'])) for u in a['required_quotes']]
        union={i for u in a['required_quotes'] for i in u['acceptable_chunks']}
        ctx_cov=[bool(ctxset&set(u['acceptable_chunks'])) for u in a['required_quotes']]
        out.append({'id':qid,'answer':ans,'cited_chunk_ids':cited,'abstain':abst,'context_ids':ctx,'context_all_evidence':all(ctx_cov),'unit_cited':units,'cites_any_unit':any(units),'cites_all_units':all(units),'gold_evidence_citation_precision':len([c for c in cited if c in union])/len(cited) if cited else 0.0,'invalid_cited_ids':[c for c in cited if c not in ctxset]})
    n=len(out)
    m={'n':n,'abstain_count':sum(x['abstain'] for x in out),'abstain_rate':round(sum(x['abstain'] for x in out)/n*100,2),
       'context_all_evidence_rate':round(sum(x['context_all_evidence'] for x in out)/n*100,2),
       'cites_any_unit_rate':round(sum(x['cites_any_unit'] for x in out)/n*100,2),
       'cites_all_units_rate':round(sum(x['cites_all_units'] for x in out)/n*100,2),
       'unit_citation_recall_mean':round(sum(sum(x['unit_cited'])/len(x['unit_cited']) for x in out)/n*100,2),
       'gold_evidence_citation_precision_mean':round(sum(x['gold_evidence_citation_precision'] for x in out)/n*100,2),
       'invalid_cited_ids_count':sum(len(x['invalid_cited_ids']) for x in out),'details':out}
    return m
res={}
if (OUT/'answer_reply_q_oracle.md').exists(): res['oracle']=eval_arm('oracle','answer_reply_q_oracle.md')
if (OUT/'answer_reply_q_retrieved.md').exists(): res['retrieved_bge_top5']=eval_arm('retrieved','answer_reply_q_retrieved.md')
(OUT/'answer_q_pilot_results.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Answer/citation pilot Q01–Q08（oracle vs BGE retrieved；synthetic diagnostic）','', '| arm | n | context_all_evidence | abstain | cites_any_unit | cites_all_units | unit_citation_recall | gold_citation_precision | invalid citations |','|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for arm,m in res.items():
    lines.append(f"| {arm} | {m['n']} | {m['context_all_evidence_rate']}% | {m['abstain_rate']}% | {m['cites_any_unit_rate']}% | {m['cites_all_units_rate']}% | {m['unit_citation_recall_mean']}% | {m['gold_evidence_citation_precision_mean']}% | {m['invalid_cited_ids_count']} |")
(OUT/'answer_q_pilot_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
