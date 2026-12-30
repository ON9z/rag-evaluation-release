# -*- coding: utf-8 -*-
import json,pathlib,hashlib
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
ans2=json.load(open('p2r17c_answers.json',encoding='utf-8'))['ORACLE2']
ansd=json.load(open('p2r18_answers_docs.json',encoding='utf-8'))
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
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
d=pathlib.Path('p2r19_judge_prompts'); d.mkdir(exist_ok=True)
for bi,b in enumerate(jb,1):
    arr=[]
    for x in b:
        p=x['pid']; ca=ansd[p]['answer'] if x['arm']=='ORACLE_DOCS' else ans2[p]['answer']
        arr.append({'jid':x['jid'],'question':bank[p]['query'],'gold_answer':bank[p]['answer'],'candidate_answer':ca})
    fn=d/f'p2r19_judge_{bi}.md'; fn.write_text(head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    txt=fn.read_text(encoding='utf-8'); assert 'ORACLE_DOCS' not in txt and 'ORACLE2' not in txt
print('wrote 8 prompts; first jids',[b[0]['jid'] for b in jb])
