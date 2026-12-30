# -*- coding: utf-8 -*-
import json, re, pathlib
OUT=pathlib.Path(__file__).resolve().parent
mapd=json.loads((OUT/'answer_judge_mapping.json').read_text(encoding='utf-8'))
rows=[]
for f in ['answer_judge_wb_a.md','answer_judge_wb_b.md']:
    p=OUT/f
    if not p.exists(): print('missing',f); continue
    s=p.read_text(encoding='utf-8')
    arr=None
    # try fenced block
    blocks=re.findall(r'```json\s*(.*?)```',s,flags=re.S|re.I)
    for b in blocks:
        try:
            v=json.loads(b)
            if isinstance(v,list): arr=v; break
        except Exception: pass
    if arr is None:
        for m in re.finditer(r'\[\s*\{.*?\}\s*\]',s,flags=re.S):
            try:
                v=json.loads(m.group(0))
                if isinstance(v,list) and any(isinstance(x,dict) and 'jid' in x and 'correctness' in x for x in v):
                    arr=v; break
            except Exception: pass
    print(f,'items',len(arr) if arr else None)
    if arr:
        for x in arr:
            jid=x.get('jid')
            if jid in mapd: rows.append({**mapd[jid], **x})
by={r['jid']:r for r in rows}
if not by: raise SystemExit('no rows')
def avg(xs): return round(sum(xs)/len(xs),2) if xs else None
lines=['# WorkBuddy (Hy4 flash) 独立 judge 盲评（LLM judge, uncalibrated）','', '| arm | n | correctness_mean | faithfulness_mean | citation_mean | abstain_correct_rate |','|---|---:|---:|---:|---:|---:|']
for arm in ['oracle','retrieved']:
    xs=[r for r in by.values() if r['arm']==arm]
    if not xs: continue
    lines.append(f"| {arm} | {len(xs)} | {avg([float(r['correctness']) for r in xs])} | {avg([float(r['faithfulness']) for r in xs])} | {avg([float(r['citation']) for r in xs])} | {round(sum(bool(r['abstain_correct']) for r in xs)/len(xs)*100,1)}% |")
lines+=['','## per item','', '| jid | arm | query | corr | faith | cit | abstain_correct | notes |','|---|---|---|---:|---:|---:|---|---|']
for jid in sorted(by):
    r=by[jid]
    lines.append(f"| {jid} | {r['arm']} | {r['query_id']} | {r.get('correctness')} | {r.get('faithfulness')} | {r.get('citation')} | {r.get('abstain_correct')} | {str(r.get('notes','')).replace('|','/')[:90]} |")
lines+=['','## per-query paired (oracle vs retrieved)','', '| query | corr_oracle | corr_retrieved | faith_oracle | faith_retrieved | cit_oracle | cit_retrieved |','|---|---:|---:|---:|---:|---:|---:|']
for qid in sorted({r['query_id'] for r in by.values()}):
    o=next((r for r in by.values() if r['query_id']==qid and r['arm']=='oracle'),None)
    t=next((r for r in by.values() if r['query_id']==qid and r['arm']=='retrieved'),None)
    if o and t:
        lines.append(f"| {qid} | {o.get('correctness')} | {t.get('correctness')} | {o.get('faithfulness')} | {t.get('faithfulness')} | {o.get('citation')} | {t.get('citation')} |")
(OUT/'answer_judge_wb_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
(OUT/'answer_judge_wb_results.json').write_text(json.dumps(list(by.values()),ensure_ascii=False,indent=2),encoding='utf-8')
print('\n'.join(lines))
