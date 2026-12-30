# -*- coding: utf-8 -*-
"""Read-only audit of current RAG definitions vs implementation/annotations."""
import json,pathlib,re,sqlite3,collections
OUT=pathlib.Path('.')
strip=lambda s: re.sub(r'\s+','',s)
norm=lambda s: re.sub(r'\s+',' ',s.lower()).strip()
con=sqlite3.connect(OUT/'rag_expanded_bge_v2.db')
rows=con.execute('select id,doc_id,heading,text from chunks').fetchall(); con.close()
chunks=[(i-1,d,t) for i,d,h,t in rows]
report={}
# 1. evidence_units match modes + char offsets check
units=[json.loads(l) for l in open('evidence_units.jsonl',encoding='utf-8') if l.strip()]
mm=collections.Counter(u.get('match_mode') for u in units)
report['evidence_units']={'n':len(units),'match_mode':dict(mm),'required_true':sum(bool(u.get('required')) for u in units),'human_certified_true':sum(bool(u.get('human_certified')) for u in units)}
# 2. global vs gold-doc quote occurrence for multi39 and single24/para24
def load(f): return [json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]
multi=load('queries_multi39_annotated.jsonl'); s24=load('queries_single24_annotated.jsonl'); p24=load('queries_para24_annotated.jsonl')
def check_scope(recs, quote_getter):
    extra=0; missing=0; total=0; details=[]
    for r in recs:
        for q in quote_getter(r):
            if not q: continue
            total+=1; sq=strip(q)
            hits=[(cid,d) for cid,d,t in chunks if sq in strip(t)]
            acc=set()
            # acceptable set is r acceptable or required quote acc
            if 'required_quotes' in r and q in [u['quote'] for u in r['required_quotes']]:
                u=[u for u in r['required_quotes'] if u['quote']==q][0]; acc=set(u['acceptable_chunks'])
            else: acc=set(r.get('acceptable_chunks',[]))
            glob={cid for cid,_ in hits}
            if glob-acc:
                extra+=1
                if len(details)<10: details.append((r['id'],sorted(glob-acc),sorted(acc)))
            if acc-glob: missing+=1
    return {'total_units':total,'units_with_global_hits_outside_acceptable':extra,'acceptable_not_global':missing,'examples':details}
report['scope_multi39']=check_scope(multi, lambda r:[u['quote'] for u in r['required_quotes']])
report['scope_single24']=check_scope(s24, lambda r:[r.get('gold_quote')])
report['scope_para24']=check_scope(p24, lambda r:[r.get('gold_quote')])
# 3. single24/para24 gold_keywords occurrences + acceptable vs keyword vs quote sets
def single_check(recs):
    empty_occ=0; present_empty=0; acc_kw_diff=0; acc_q_diff=0; n=0
    for r in recs:
        n+=1
        gks=r.get('gold_keywords',[])
        if not any(k.get('occurrences') for k in gks): empty_occ+=1
        if r.get('lexical_support_presence')=='present' and not any(k.get('occurrences') for k in gks): present_empty+=1
        kw=(r.get('gold_keyword') or '').lower(); q=strip(r.get('gold_quote') or '')
        gold=[(cid,t) for cid,d,t in chunks if d==r['gold_doc']]
        acc=set(r.get('acceptable_chunks',[]))
        kset={cid for cid,t in gold if kw and kw in t.lower()}
        qset={cid for cid,t in gold if q and q in strip(t)}
        if kset!=acc: acc_kw_diff+=1
        if qset!=acc: acc_q_diff+=1
    return {'n':n,'empty_gold_keywords_occurrences':empty_occ,'present_but_empty_occurrences':present_empty,'acceptable_vs_keyword_diff':acc_kw_diff,'acceptable_vs_quote_diff':acc_q_diff}
report['single24_fields']=single_check(s24); report['para24_fields']=single_check(p24)
# 4. old annotated keyword normalization vs whitespace-collapsed keyword: does raw-lower vs norm differ?
ann=load('queries_annotated.jsonl')
# limit to v2_77 contexts for chunks; check if keyword spans whitespace variants producing diff
runs=0; diff_records=0
for r in ann:
    if r['corpus']!='v2_77': continue
    runs+=1
    kw=r['gold_keyword']; kw_norm=norm(kw)
    doc=r['gold_doc']; gold=[(cid,t) for cid,d,t in chunks if d==doc]
    raw={cid for cid,t in gold if kw.lower() in t.lower()}
    collapsed={cid for cid,t in gold if kw_norm and kw_norm in norm(t)}
    if raw!=collapsed: diff_records+=1
report['keyword_norm_v2_77']={'records':runs,'raw_lower_vs_collapsed_lower_diff':diff_records}
# 5. doc_first_occ depth effect: compare B100 vs B50 on multi39 using details
res=json.loads(open('results_multi39_bge_top100.json',encoding='utf-8').read())
base=json.loads(open('results_multi39_bgererank.json',encoding='utf-8').read())
dm={cid:d for cid,d,t in chunks}
def docfirst(det):
    docs=[]
    for cid in det.get('top50_ids'): # in results field name top50_ids holds up to TOP_CAND (here 100)
        d=dm.get(cid)
        if d not in docs: docs.append(d)
    gold=det['gold_doc']; return (docs.index(gold)+1 if gold in docs else 0)
for name,data in [('b50',base),('b100',res)]:
    dets=data['hybrid_rerank']['details']; ranks=[docfirst(x) for x in dets]
    report.setdefault('doc_first_depth',{})[name]={'depth':data['hybrid_rerank']['metrics'].get('candidate_depth'),'hit@5':sum(1 for r in ranks if 1<=r<=5),'mrr10':round(sum(1/r for r in ranks if 1<=r<=10)/len(ranks),4)}
report['doc_first_depth']['hit5_diff_b100_minus_b50']=report['doc_first_depth']['b100']['hit@5']-report['doc_first_depth']['b50']['hit@5']
# 6. all_required_units@5 uses top-level acceptable? verify multi39 top-level keys
report['multi39_keys']=sorted(multi[0].keys())
# 7. check duplicate protocol answerability field
ap=open('annotation_protocol.md',encoding='utf-8').read()
report['annotation_protocol_answerability_mentions']=ap.count('answerability')
(OUT/'definitions_audit_v3_results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
