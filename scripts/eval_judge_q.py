# -*- coding: utf-8 -*-
import json, re, pathlib
OUT=pathlib.Path(__file__).resolve().parent
mapd=json.loads((OUT/'answer_judge_q_mapping.json').read_text(encoding='utf-8'))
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
    for suf in ['a','b']:
        fn=f'{prefix}_{suf}.md'
        if not (OUT/fn).exists(): print('missing',fn); continue
        arr=parse_file(fn); print(fn,'items',len(arr))
        for x in arr:
            if x.get('jid') in mapd: rows[x['jid']]={**mapd[x['jid']], **x}
    return rows
W=load('answer_judge_q_minimax'); D=load('answer_judge_q_deepseek')
def avg(xs): return round(sum(xs)/len(xs),2) if xs else None
def qwk(a,b,K):
    n=len(a); mat=[[0]*K for _ in range(K)]
    for x,y in zip(a,b): mat[int(x)][int(y)]+=1
    w=[[((i-j)**2)/((K-1)**2) for j in range(K)] for i in range(K)]
    num=sum(w[i][j]*mat[i][j] for i in range(K) for j in range(K))
    hi=[sum(mat[i]) for i in range(K)]; hj=[sum(mat[i][j] for i in range(K)) for j in range(K)]
    den=sum(w[i][j]*hi[i]*hj[j]/n for i in range(K) for j in range(K))
    return round(1-num/den,3) if den else 1.0
lines=['# Answer pilot Q01–Q08 独立 LLM judge（v2 human-perspective rubric）','']
for name,rows in [('WorkBuddy judge',W),('DeepSeek advisor',D)]:
    lines+=[f'## {name}','', '| arm | n | correctness_mean | faithfulness | citation | context_insufficient% | abstain_appropriate% |','|---|---:|---:|---:|---:|---:|---:|']
    for arm in ['oracle','retrieved']:
        xs=[r for r in rows.values() if r['arm']==arm]
        if not xs: continue
        lines.append(f"| {arm} | {len(xs)} | {avg([float(r['correctness']) for r in xs])} | {avg([float(r['faithfulness']) for r in xs])} | {avg([float(r['citation']) for r in xs])} | {round(sum(not bool(r['context_sufficiency']) for r in xs)/len(xs)*100,1)} | {round(sum(bool(r['abstain_appropriate']) for r in xs)/len(xs)*100,1)} |")
if W and D:
    common=sorted(set(W)&set(D))
    lines+=['','## 一致性','', '| field | exact | QWK |','|---|---:|---:|']
    for f,K in [('correctness',4),('faithfulness',3),('citation',3)]:
        a=[W[j][f] for j in common]; b=[D[j][f] for j in common]; eq=sum(x==y for x,y in zip(a,b)); q=qwk(a,b,K)
        lines.append(f"| {f} | {eq}/{len(common)} ({eq/len(common)*100:.1f}%) | {q} |")
    for f in ['context_sufficiency','abstain_appropriate']:
        a=[bool(W[j][f]) for j in common]; b=[bool(D[j][f]) for j in common]; eq=sum(x==y for x,y in zip(a,b))
        lines.append(f"| {f} | {eq}/{len(common)} ({eq/len(common)*100:.1f}%) | - |")
    lines+=['','## 分歧','', '| jid | arm | query | W_corr | D_corr | W_faith | D_faith | W_cit | D_cit | W_suff | D_suff | W_abst | D_abst |','|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|']
    for j in common:
        a,b=W[j],D[j]
        if any(a.get(f)!=b.get(f) for f in ['correctness','faithfulness','citation','context_sufficiency','abstain_appropriate']):
            lines.append(f"| {j} | {a['arm']} | {a['query_id']} | {a['correctness']} | {b['correctness']} | {a['faithfulness']} | {b['faithfulness']} | {a['citation']} | {b['citation']} | {a['context_sufficiency']} | {b['context_sufficiency']} | {a['abstain_appropriate']} | {b['abstain_appropriate']} |")
(OUT/'answer_judge_q_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
