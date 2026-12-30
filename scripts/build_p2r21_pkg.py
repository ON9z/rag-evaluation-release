# -*- coding: utf-8 -*-
import json,pathlib,hashlib
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
jb=json.load(open('p2r17c_judge_batches.json',encoding='utf-8'))['batches']
ans=json.load(open('p2r17c_answers.json',encoding='utf-8'))
ctx=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
EMPTY="若 given context 为空，表示生成时未提供参考上下文；仅按 gold_answer 判断，不假定外部知识。\n"
head_old="""你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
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
"""+EMPTY+"""只输出一个 JSON 数组，每项恰好 8 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待判条目：
"""
head_new="""你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
判分标准（三档）：
- score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价；允许含有 given context 支持且不与 gold_answer 矛盾的额外细节；没有实质性编造或矛盾。
- score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，或含少量 given context 与 gold_answer 均不支持的附加说法但核心方向未错；没有实质性矛盾。
- score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold_answer 或 given context 矛盾、编造 given context 与 gold_answer 均不支持的事实/数字/名称、无关、明确拒答或空白。
判定细则：
- hallucinated_or_unsupported：仅当包含 given context 与 gold_answer 均不支持的实质性事实/数字/名称，或与二者之一矛盾；given context 支持的细节即使 gold_answer 未提及也不计为幻觉；同义改写或合理概括不算。
- 若 candidate 的细节被 given context 支持但不见于或不同于 gold_answer，不记为 hallucination；score 以核心结论是否与 gold_answer 等价为主，并在 reason 注明该冲突。
- missing_key_points：只列 gold_answer 中缺失的关键点，不列 gold_answer 之外的细节。
- D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold_answer/context 对照。
"""+EMPTY+"""请给字段：
- both_sides (bool)：是否同时实质覆盖两侧；
- difference_correct (bool)：关键差异/比较关系是否正确；
- hallucinated_or_unsupported (bool)：按上述细则判定；
- refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
- missing_key_points (list of strings，可为空)；
- reason (<=60字)。
只输出一个 JSON 数组，每项恰好 8 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待判条目：
"""
d=pathlib.Path('p2r21_judge_prompts'); d.mkdir(exist_ok=True)
meta={'prompts':{},'items':{},'context_chars':{}}
for cond,head in [('ctx_old',head_old),('ctx_new',head_new)]:
    for bi,b in enumerate(jb,1):
        arr=[]
        for x in b:
            p=x['pid']; arm=x['arm']; c=ctx[p][arm]['passages'] if arm!='NO_CONTEXT' else []
            arr.append({'jid':x['jid'],'question':bank[p]['query'],'gold_answer':bank[p]['answer'],'context':c,'candidate_answer':ans[arm][p]['answer']})
            meta['context_chars'][f'{arm}|{p}']={'chunks':len(c),'chars':sum(len(s) for s in c)+max(0,len(c)-1)}
            meta['items'][x['jid']]={'pid':p,'arm':arm,'batch':bi}
        assert len(arr)==12 and len({z['jid'] for z in arr})==12 and len({z['context'][0] if z['context'] else 'EMPTY' for z in arr})<=12
        txt=head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n'
        fn=d/f'p2r21_judge_{cond}_{bi}.md'; fn.write_text(txt,encoding='utf-8')
        head_txt=txt.split('待判条目：',1)[0]
        for bad in ['ORACLE_DOCS','ORACLE2','BASE5','RERANK5','FUSE5','NO_CONTEXT','P2R-1','hy4.1','hy41','deepseek']:
            assert bad.lower() not in head_txt.lower(),(bad,cond,bi)
        meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8'))}
json.dump(meta,open('p2r21_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('prompts',len(meta['prompts']),'bytes range ctx_old',min(v['bytes'] for k,v in meta['prompts'].items() if 'ctx_old' in k),max(v['bytes'] for k,v in meta['prompts'].items() if 'ctx_old' in k),'ctx_new',min(v['bytes'] for k,v in meta['prompts'].items() if 'ctx_new' in k),max(v['bytes'] for k,v in meta['prompts'].items() if 'ctx_new' in k))
