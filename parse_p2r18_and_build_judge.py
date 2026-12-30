# -*- coding: utf-8 -*-
import json,re,pathlib,sqlite3
from collections import Counter
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
gb=json.load(open('p2r18_gen_batches.json',encoding='utf-8'))['batches']
def extract(txt):
    blocks=re.findall(r'\[\s*\{.*?\}\s*\]',txt,flags=re.S)
    for b in reversed(blocks):
        try:
            v=json.loads(b)
            if isinstance(v,list) and v and 'pid' in v[0] and 'answer' in v[0]: return v
        except Exception: pass
    raise SystemExit('parse fail')
recs={}
for bi,b in enumerate(gb,1):
    t=pathlib.Path(f'p2r18_gen_reply_{bi}.md').read_text(encoding='utf-8')
    if '## 顾问答复' in t: t=t.split('## 顾问答复',1)[1]
    arr=extract(t); assert [x['pid'] for x in arr]==b
    for x in arr: assert x['pid'] not in recs; recs[x['pid']]=x
assert sorted(recs)==sorted(pids)
ans_docs={}; flags={}
expose=re.compile(r'无材料|未提供材料|没有材料|检索材料|给定材料|根据材料|提供的材料|passages|资料不足|无法判断')
for p in pids:
    a=str(recs[p].get('answer','')).strip(); assert a
    ans_docs[p]={'query':bank[p]['query'],'answer':a}; flags[p]=sorted(set(expose.findall(a)))
json.dump(ans_docs,open('p2r18_answers_docs.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump(flags,open('p2r18_exposure_flags.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('ORACLE_DOCS parsed 24; exposure flags',sum(1 for v in flags.values() if v))
# build judge prompts from batches + map
jb=json.load(open('p2r18_judge_batches.json',encoding='utf-8'))['batches']
ans2=json.load(open('p2r17c_answers.json',encoding='utf-8'))['ORACLE2']
judge_head="""你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）与 candidate_answer（待判答案）。请只依据 question、gold_answer、candidate_answer 判分，不要脑补外部知识。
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
d=pathlib.Path('p2r18_judge_prompts'); d.mkdir(exist_ok=True)
for bi,b in enumerate(jb,1):
    arr=[]
    for x in b:
        p=x['pid']; arm=x['arm']
        ca=ans_docs[p]['answer'] if arm=='ORACLE_DOCS' else ans2[p]['answer']
        arr.append({'jid':x['jid'],'question':bank[p]['query'],'gold_answer':bank[p]['answer'],'candidate_answer':ca})
    fn=d/f'p2r18_judge_{bi}.md'; fn.write_text(judge_head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('judge prompts written; first jids',[x['jid'] for x in jb[0]])
