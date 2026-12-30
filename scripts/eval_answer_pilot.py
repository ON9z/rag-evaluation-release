# -*- coding: utf-8 -*-
import json, re, pathlib
OUT=pathlib.Path(__file__).resolve().parent
ann={json.loads(l)['id']:json.loads(l) for l in (OUT/'queries_multi39_annotated.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()}
d=json.loads((OUT/'results_multi39_bgererank.json').read_text(encoding='utf-8'))
details={x['id']:x for x in d['hybrid_rerank']['details']}
ids=[f'M{i:02d}' for i in range(1,9)]
def parse_reply(path):
    s=(OUT/path).read_text(encoding='utf-8')
    tail=s.rsplit('## 顾问答复',1)[-1]
    blocks=re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I) or re.findall(r'```\s*(\[.*?\])\s*```',tail,flags=re.S)
    for b in blocks:
        try:
            v=json.loads(b)
            if isinstance(v,list): return v
        except Exception: pass
    raise SystemExit('parse failed '+path)
def context_ids(arm,qid):
    a=ann[qid]
    if arm=='oracle': return [u['source_chunk_id_0based'] for u in a['required_quotes']]
    return list(details[qid]['top5_ids'])
def eval_arm(arm,path):
    arr=parse_reply(path); by={x.get('id'):x for x in arr if isinstance(x,dict)}
    out=[]; rec=[]
    for qid in ids:
        a=ann[qid]; x=by.get(qid,{})
        ans=str(x.get('answer','')).strip(); cited=[int(c) for c in (x.get('cited_chunk_ids') or []) if isinstance(c,(int,float,str)) and str(c).isdigit()]
        abst=bool(x.get('abstain',False))
        ctx=context_ids(arm,qid); ctxset=set(ctx)
        units=[]
        for u in a['required_quotes']:
            acc=set(u['acceptable_chunks']); units.append(bool(set(cited)&acc))
        union={i for u in a['required_quotes'] for i in u['acceptable_chunks']}
        # context coverage of evidence (independent of answer)
        ctx_cov=[bool(ctxset&set(u['acceptable_chunks'])) for u in a['required_quotes']]
        invalid=[c for c in cited if c not in ctxset]
        gold_prec=len([c for c in cited if c in union])/len(cited) if cited else 0.0
        out.append({'id':qid,'answer':ans,'cited_chunk_ids':cited,'abstain':abst,'context_ids':ctx,
                    'context_all_evidence':all(ctx_cov),'unit_cited':units,
                    'cites_any_unit':any(units),'cites_all_units':all(units),
                    'gold_evidence_citation_precision':gold_prec,'invalid_cited_ids':invalid})
    n=len(out)
    m={'n':n,'abstain_count':sum(x['abstain'] for x in out),'abstain_rate':round(sum(x['abstain'] for x in out)/n*100,2),
       'context_all_evidence_rate':round(sum(x['context_all_evidence'] for x in out)/n*100,2),
       'cites_any_unit_rate':round(sum(x['cites_any_unit'] for x in out)/n*100,2),
       'cites_all_units_rate':round(sum(x['cites_all_units'] for x in out)/n*100,2),
       'unit_citation_recall_mean':round(sum(sum(x['unit_cited'])/len(x['unit_cited']) for x in out)/n*100,2),
       'gold_evidence_citation_precision_mean':round(sum(x['gold_evidence_citation_precision'] for x in out)/n*100,2),
       'invalid_cited_ids_count':sum(len(x['invalid_cited_ids']) for x in out),
       'details':out}
    return m
res={}
if (OUT/'answer_reply_oracle.md').exists(): res['oracle']=eval_arm('oracle','answer_reply_oracle.md')
if (OUT/'answer_reply_retrieved.md').exists(): res['retrieved_bge_top5']=eval_arm('retrieved','answer_reply_retrieved.md')
(OUT/'answer_pilot_results.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Answer/citation pilot（8 multi-evidence queries；advisor generator；非人类 judge；synthetic diagnostic）','',
       '| arm | n | context_all_evidence | abstain | cites_any_unit | cites_all_units | unit_citation_recall | gold_evidence_citation_precision | invalid citations |',
       '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for arm,m in res.items():
    lines.append(f"| {arm} | {m['n']} | {m['context_all_evidence_rate']}% | {m['abstain_rate']}% | {m['cites_any_unit_rate']}% | {m['cites_all_units_rate']}% | {m['unit_citation_recall_mean']}% | {m['gold_evidence_citation_precision_mean']}% | {m['invalid_cited_ids_count']} |")
lines+=['','## Per-query (retrieved)','', '| id | context_all | units cited | answer (truncated) | cited | abstain |','|---|---|---|---|---|---|']
for x in res.get('retrieved_bge_top5',{}).get('details',[]):
    lines.append(f"| {x['id']} | {x['context_all_evidence']} | {x['unit_cited']} | {x['answer'][:80].replace('|','/')} | {x['cited_chunk_ids']} | {x['abstain']} |")
(OUT/'answer_pilot_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
