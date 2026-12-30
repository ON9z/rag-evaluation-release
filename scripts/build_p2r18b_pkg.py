# -*- coding: utf-8 -*-
import json,random,pathlib,sqlite3,hashlib,re
from collections import Counter
bank_list=json.load(open('p2r10_bank.json',encoding='utf-8')); bank={q['pid']:q for q in bank_list}; pids=[q['pid'] for q in bank_list]
ans_docs=json.load(open('p2r18_answers_docs.json',encoding='utf-8'))
ans2=json.load(open('p2r17c_answers.json',encoding='utf-8'))['ORACLE2']
assert len(pids)==24 and sorted(ans_docs)==sorted(pids) and sorted(ans2)==sorted(pids)
ARMS2=['ORACLE2','ORACLE_DOCS']
raw_batches=[]
for gi in range(4):
    G=pids[gi*6:(gi+1)*6]
    for k in range(2):
        b=[{'pid':p,'arm':ARMS2[(j+k)%2]} for j,p in enumerate(G)]
        raw_batches.append(b)
rng=random.Random(20261253); items=[]
for b in raw_batches:
    b2=list(b); rng.shuffle(b2); items.extend(b2)
jids=[f'K{i:03d}' for i in range(1,49)]; rng.shuffle(jids)
for it,jid in zip(items,jids): it['jid']=jid
batches=[items[i:i+6] for i in range(0,48,6)]
pairs=[]; allj=[]
for b in batches:
    assert len(b)==6 and len({x['pid'] for x in b})==6 and len({x['jid'] for x in b})==6
    c=Counter(x['arm'] for x in b); assert c['ORACLE2']==3 and c['ORACLE_DOCS']==3,c
    for x in b: pairs.append((x['pid'],x['arm'])); allj.append(x['jid'])
assert len(set(pairs))==48 and len(set(allj))==48
for p in pids:
    assert sum(1 for q,a in pairs if q==p)==2 and {a for q,a in pairs if q==p}=={'ORACLE2','ORACLE_DOCS'}
json.dump({'seed':20261253,'arms':ARMS2,'batches':batches},open('p2r18b_judge_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump({'seed':20261253,'mapping':[{'jid':x['jid'],'arm':x['arm'],'pid':x['pid'],'batch':i+1} for i,b in enumerate(batches) for x in b]},open('p2r18b_jid_map.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
head="""你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）与 candidate_answer（待判答案）。请只依据 question、gold_answer、candidate_answer 判分，不要脑补外部知识。
判分标准（三档）：
- score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价，且没有实质性编造或与 gold 矛盾；
- score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，但没有实质性矛盾/编造；
- score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold 矛盾、编造 gold 没有的事实/数字/名称、无关、明确拒答或空白。
D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold 对照。
请给字段：
- both_sides (bool)：是否同时实质覆盖两侧；
- difference_correct (bool)：关键差异/比较关系是否正确；
- hallucinated_or_unsupported (bool)：是否含 gold 与 question 不支持的实质性事实/数字/名称；
- refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
- missing_key_points (list of strings，可为空)；
- reason (<=60字)。
只输出一个 JSON 数组，每项恰好 8 键：{"jid":"K001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待判条目：
"""
d=pathlib.Path('p2r18b_judge_prompts'); d.mkdir(exist_ok=True)
for bi,b in enumerate(batches,1):
    arr=[]
    for x in b:
        p=x['pid']; ca=ans_docs[p]['answer'] if x['arm']=='ORACLE_DOCS' else ans2[p]['answer']
        arr.append({'jid':x['jid'],'question':bank[p]['query'],'gold_answer':bank[p]['answer'],'candidate_answer':ca})
    fn=d/f'p2r18b_judge_{bi}.md'; fn.write_text(head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('batches 8x6; first jids',[b[0]['jid'] for b in batches])
