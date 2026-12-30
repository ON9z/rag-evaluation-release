# -*- coding: utf-8 -*-
"""Schema/duplicate-key validator v3 over historical annotations (read-only)."""
import json,glob,pathlib,collections
OUT=pathlib.Path('.')
class Dup(Exception): pass
def no_dup(pairs):
    seen=set(); d={}
    for k,v in pairs:
        if k in seen: raise Dup(k)
        seen.add(k); d[k]=v
    return d
rep={}; total_err=0
for f in sorted(glob.glob('queries_*annotated*.jsonl')):
    errs=[]; n=0; unit_files=0; multi_required=0; missing_req=[]
    for line in open(f,encoding='utf-8'):
        if not line.strip(): continue
        n+=1
        try: r=json.loads(line,object_pairs_hook=no_dup)
        except Dup as e: errs.append({'line':n,'error':'duplicate_key','key':str(e)}); continue
        for req in ['id','query','corpus','set']:
            if req not in r: errs.append({'line':n,'id':r.get('id'),'missing':req})
        if 'answerability' in r:
            # can only check semantic consistency; schema has one key by duplicate check
            pass
        if 'required_quotes' in r:
            multi_required+=1
            for i,u in enumerate(r['required_quotes']):
                for req in ['label','doc_id','quote','acceptable_chunks']:
                    if req not in u: errs.append({'line':n,'id':r.get('id'),'unit':i,'missing_unit_field':req})
                if not u.get('quote'): errs.append({'line':n,'id':r.get('id'),'unit':i,'empty_quote':True})
        else:
            unit_files+=1
            has_quote='gold_quote' in r; has_kw='gold_keyword' in r
            if not (has_quote or has_kw): errs.append({'line':n,'id':r.get('id'),'missing_anchor':True})
            if 'acceptable_chunks' not in r: errs.append({'line':n,'id':r.get('id'),'missing':'acceptable_chunks'})
    rep[f]={'n':n,'errors':len(errs),'error_samples':errs[:10],'required_quotes_records':multi_required,'single_anchor_records':unit_files}
    total_err+=len(errs)
rep['_summary']={'files':len(rep),'total_errors':total_err}
(OUT/'schema_validator_v3_report.json').write_text(json.dumps(rep,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(rep,ensure_ascii=False,indent=2))
