# -*- coding: utf-8 -*-
import json,random,pathlib,hashlib
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
ans=json.load(open('p2r17_answers.json',encoding='utf-8'))
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
items=[]
for arm in ['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']:
    for p in pids:
        items.append({'arm':arm,'pid':p,'query':bank[p]['query'],'gold_answer':bank[p]['answer'],'candidate_answer':ans[arm][p]['answer']})
rng=random.Random(20261250); rng.shuffle(items)
for i,it in enumerate(items,1): it['jid']=f'J{i:03d}'
json.dump({'seed':20261250,'n':len(items),'mapping':[{'jid':it['jid'],'arm':it['arm'],'pid':it['pid']} for it in items]},open('p2r17_jid_map.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
head="""你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索材料）。下面每条给出一条 question、gold_answer（参考答案）与 candidate_answer（待判答案）。请只依据 question、gold_answer、candidate_answer 判分，不要脑补外部知识。
判分标准（三档）：
- score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价，且没有实质性编造或与 gold 矛盾；
- score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，但没有实质性矛盾/编造；
- score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold 矛盾、编造 gold 没有的事实/数字/名称、无关、明确拒答或空白。
请给字段：
- both_sides (bool)：是否同时实质覆盖两侧；
- difference_correct (bool)：关键差异/比较关系是否正确；
- hallucinated_or_unsupported (bool)：是否含 gold 与 question 不支持的实质性事实/数字/名称；
- missing_key_points (list of strings，可为空)；
- reason (<=60字)。
只输出一个 JSON 数组，每项恰好 7 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待判条目：
"""
d=pathlib.Path('p2r17_judge_prompts'); d.mkdir(exist_ok=True)
for bi in range(0,120,12):
    chunk=items[bi:bi+12]
    arr=[{'jid':it['jid'],'question':it['query'],'gold_answer':it['gold_answer'],'candidate_answer':it['candidate_answer']} for it in chunk]
    fn=d/f'p2r17_judge_prompt_{bi//12+1}.md'
    fn.write_text(head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('wrote',len(items),'items',10,'prompts','map seed 20261250')
