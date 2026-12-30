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
    for suf in ['a','b']:
        for x in parse_file(f'{prefix}_{suf}.md'):
            if x.get('jid') in mapd: rows[x['jid']]={**mapd[x['jid']], **x}
    return rows
H=load('answer_judge_hy4_v2'); M=load('answer_judge_minimax_v2'); D=load('answer_judge_deepseek_v2')
def avg(xs): return round(sum(xs)/len(xs),2) if xs else None
def qwk(a,b,K):
    n=len(a); mat=[[0]*K for _ in range(K)]
    for x,y in zip(a,b): mat[int(x)][int(y)]+=1
    w=[[((i-j)**2)/((K-1)**2) for j in range(K)] for i in range(K)]
    num=sum(w[i][j]*mat[i][j] for i in range(K) for j in range(K))
    hi=[sum(mat[i]) for i in range(K)]; hj=[sum(mat[i][j] for i in range(K)) for j in range(K)]
    den=sum(w[i][j]*hi[i]*hj[j]/n for i in range(K) for j in range(K))
    return round(1-num/den,3) if den else 1.0
lines=['# Judge v2 三 judge 对照：Hy4 flash / MiniMax-M4 / DeepSeek（16 条盲评）','', '| judge | arm | n | correctness_mean | faithfulness_mean | citation_mean | context_insufficient% | abstain_appropriate% |','|---|---|---:|---:|---:|---:|---:|---:|']
for name,rows in [('Hy4 flash',H),('MiniMax-M4',M),('DeepSeek',D)]:
    for arm in ['oracle','retrieved']:
        xs=[r for r in rows.values() if r['arm']==arm]
        if not xs: continue
        lines.append(f"| {name} | {arm} | {len(xs)} | {avg([float(r['correctness']) for r in xs])} | {avg([float(r['faithfulness']) for r in xs])} | {avg([float(r['citation']) for r in xs])} | {round(sum(not bool(r['context_sufficiency']) for r in xs)/len(xs)*100,1)} | {round(sum(bool(r['abstain_appropriate']) for r in xs)/len(xs)*100,1)} |")
pairs=[('Hy4 vs DeepSeek',H,D),('MiniMax vs DeepSeek',M,D),('Hy4 vs MiniMax',H,M)]
lines+=['','## 一致性（v2 同一 rubric）','', '| 对照 | correctness exact | correctness QWK | faithfulness exact | citation exact | context_suff exact | abstain_appropriate exact |','|---|---:|---:|---:|---:|---:|---:|']
for name,A,B in pairs:
    common=sorted(set(A)&set(B))
    def ex(f): return sum(A[j][f]==B[j][f] for j in common)
    q=qwk([A[j]['correctness'] for j in common],[B[j]['correctness'] for j in common],4)
    lines.append(f"| {name} | {ex('correctness')}/{len(common)} ({ex('correctness')/len(common)*100:.1f}%) | {q} | {ex('faithfulness')}/{len(common)} | {ex('citation')}/{len(common)} | {ex('context_sufficiency')}/{len(common)} | {ex('abstain_appropriate')}/{len(common)} |")
lines+=['','## 分歧（Hy4 vs DeepSeek / MiniMax vs DeepSeek）','', '| jid | arm | query | H_corr | M_corr | D_corr | H_faith | M_faith | D_faith | H_cit | M_cit | D_cit | H_suff | M_suff | D_suff | H_abst | M_abst | D_abst |','|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|']
for j in sorted(set(H)&set(M)&set(D)):
    a,b,c=H[j],M[j],D[j]
    if len({ (a['correctness'],b['correctness'],c['correctness'],a['faithfulness'],b['faithfulness'],c['faithfulness'],a['citation'],b['citation'],c['citation'],a['context_sufficiency'],b['context_sufficiency'],c['context_sufficiency'],a['abstain_appropriate'],b['abstain_appropriate'],c['abstain_appropriate']) })>1:
        lines.append(f"| {j} | {a['arm']} | {a['query_id']} | {a['correctness']} | {b['correctness']} | {c['correctness']} | {a['faithfulness']} | {b['faithfulness']} | {c['faithfulness']} | {a['citation']} | {b['citation']} | {c['citation']} | {a['context_sufficiency']} | {b['context_sufficiency']} | {c['context_sufficiency']} | {a['abstain_appropriate']} | {b['abstain_appropriate']} | {c['abstain_appropriate']} |")
(OUT/'judge_v2_three_results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
