# -*- coding: utf-8 -*-
import json, re, pathlib
OUT=pathlib.Path(__file__).resolve().parent
mapd=json.loads((OUT/'answer_judge_mapping.json').read_text(encoding='utf-8'))
def parse_file(fn):
    s=(OUT/fn).read_text(encoding='utf-8'); tail=s.rsplit('## 顾问答复',1)[-1] if '## 顾问答复' in s else s
    arr=None
    for b in re.findall(r'```json\s*(.*?)```',tail,flags=re.S|re.I):
        try:
            v=json.loads(b)
            if isinstance(v,list): arr=v; break
        except Exception: pass
    if arr is None:
        for m in re.finditer(r'\[\s*\{.*?\}\s*\]',tail,flags=re.S):
            try:
                v=json.loads(m.group(0))
                if isinstance(v,list) and any(isinstance(x,dict) and 'jid' in x and 'correctness' in x for x in v): arr=v; break
            except Exception: pass
    return arr or []
def load(prefix):
    rows={}
    for suffix in ['a','b']:
        fn=f'{prefix}_{suffix}.md'
        if not (OUT/fn).exists(): print('missing',fn); continue
        arr=parse_file(fn); print(fn,'items',len(arr))
        for x in arr:
            if x.get('jid') in mapd: rows[x['jid']]={**mapd[x['jid']], **x}
    return rows
mm=load('answer_judge_minimax_v2'); ds=load('answer_judge_deepseek_v2')
def avg(xs): return round(sum(xs)/len(xs),2) if xs else None
def qwk(a,b,K):
    n=len(a); mat=[[0]*K for _ in range(K)]
    for x,y in zip(a,b): mat[int(x)][int(y)]+=1
    w=[[((i-j)**2)/((K-1)**2) for j in range(K)] for i in range(K)]
    num=sum(w[i][j]*mat[i][j] for i in range(K) for j in range(K))
    hi=[sum(mat[i]) for i in range(K)]; hj=[sum(mat[i][j] for i in range(K)) for j in range(K)]
    den=sum(w[i][j]*hi[i]*hj[j]/n for i in range(K) for j in range(K))
    return 1-num/den if den else 1.0
lines=['# Judge v2 (人类视角 rubric)：MiniMax-M4 vs DeepSeek advisor（16 条盲评）','']
for label,rows in [('MiniMax-M4 (WorkBuddy)',mm),('DeepSeek advisor',ds)]:
    lines+= [f'## {label}','', '| arm | n | correctness_mean | faithfulness_mean | citation_mean | context_insufficient_rate | abstain_appropriate_rate |','|---|---:|---:|---:|---:|---:|---:|']
    for arm in ['oracle','retrieved']:
        xs=[r for r in rows.values() if r['arm']==arm]
        if not xs: continue
        lines.append(f"| {arm} | {len(xs)} | {avg([float(r['correctness']) for r in xs])} | {avg([float(r['faithfulness']) for r in xs])} | {avg([float(r['citation']) for r in xs])} | {round(sum(not bool(r['context_sufficiency']) for r in xs)/len(xs)*100,1)}% | {round(sum(bool(r['abstain_appropriate']) for r in xs)/len(xs)*100,1)}% |")
lines+=['','## 双 judge 一致性（v2 同一 rubric）','', '| field | exact agreement | QWK |','|---|---:|---:|']
common=sorted(set(mm)&set(ds)); out={'agreement':{}}
for f,K in [('correctness',4),('faithfulness',3),('citation',3)]:
    a=[mm[j][f] for j in common]; b=[ds[j][f] for j in common]
    eq=sum(x==y for x,y in zip(a,b)); q=round(qwk(a,b,K),3)
    lines.append(f"| {f} | {eq}/{len(common)} ({eq/len(common)*100:.1f}%) | {q} |")
    out['agreement'][f]={'exact':eq,'n':len(common),'qwk':q}
for f in ['context_sufficiency','abstain_appropriate']:
    a=[bool(mm[j][f]) for j in common]; b=[bool(ds[j][f]) for j in common]
    eq=sum(x==y for x,y in zip(a,b)); lines.append(f"| {f} | {eq}/{len(common)} ({eq/len(common)*100:.1f}%) | - |")
    out['agreement'][f]={'exact':eq,'n':len(common)}
lines+=['','## 分歧项','', '| jid | arm | query | mm_corr | ds_corr | mm_suff | ds_suff | mm_abst | ds_abst | notes_mm | notes_ds |','|---|---|---|---:|---:|---|---|---|---|---|---|']
for j in common:
    a,b=mm[j],ds[j]
    if any(a.get(f)!=b.get(f) for f in ['correctness','faithfulness','citation','context_sufficiency','abstain_appropriate']):
        lines.append(f"| {j} | {a['arm']} | {a['query_id']} | {a['correctness']} | {b['correctness']} | {a['context_sufficiency']} | {b['context_sufficiency']} | {a['abstain_appropriate']} | {b['abstain_appropriate']} | {str(a.get('notes',''))[:50]} | {str(b.get('notes',''))[:50]} |")
(OUT/'judge_v2_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
out['minimax']=list(mm.values()); out['deepseek']=list(ds.values())
(OUT/'judge_v2_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('\n'.join(lines))
