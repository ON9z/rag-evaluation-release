# -*- coding: utf-8 -*-
import json,pathlib,hashlib,re
bank={q['pid']:q for q in json.load(open('p2r10_bank.json',encoding='utf-8'))}
pids=[q['pid'] for q in json.load(open('p2r10_bank.json',encoding='utf-8'))]
ans2=json.load(open('p2r17c_answers.json',encoding='utf-8'))['ORACLE2']
ansd=json.load(open('p2r18_answers_docs.json',encoding='utf-8'))
ctx2=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
ctxd=json.load(open('p2r18_contexts.json',encoding='utf-8'))['contexts']
jb=json.load(open('p2r18b_judge_batches.json',encoding='utf-8'))['batches']
# verify contexts equal actual generation prompts' ref
def parse_prompts(pattern):
    out={}
    for fn in sorted(pathlib.Path('.').glob(pattern)):
        t=fn.read_text(encoding='utf-8'); tail=t.split('待回答条目：',1)[1]
        arr=json.loads(tail[tail.index('['):])
        for it in arr: out[it['pid']]=it['ref']
    return out
for pat,ctx,arm in [('p2r17c_gen_prompts/p2r17c_gen_ORACLE2_*.md',ctx2,'ORACLE2'),('p2r18_gen_prompts/p2r18_gen_*.md',ctxd,'ORACLE_DOCS')]:
    refs=parse_prompts(pat); assert sorted(refs)==sorted(pids),(pat,len(refs))
    for p in pids:
        stored=ctx[p]['ORACLE2']['passages'] if arm=='ORACLE2' else ctx[p]['passages']
        assert refs[p]==stored,(p,arm)
print('contexts == generation refs 48/48')
head_ctx_old="""你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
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
head_ctx_new="""你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
判分标准（三档）：
- score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价；允许含有 given context 支持且不与 gold_answer 矛盾的额外细节；没有实质性编造或矛盾。
- score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，或含少量 given context 与 gold_answer 均不支持的附加说法但核心方向未错；没有实质性矛盾。
- score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold_answer 或 given context 矛盾、编造 given context 与 gold_answer 均不支持的事实/数字/名称、无关、明确拒答或空白。
判定细则：
- hallucinated_or_unsupported：仅当包含 given context 与 gold_answer 均不支持的实质性事实/数字/名称，或与二者之一矛盾；given context 支持的细节即使 gold_answer 未提及也不计为幻觉；同义改写或合理概括不算。
- 若 candidate 的细节被 given context 支持但不见于或不同于 gold_answer，不记为 hallucination；score 以核心结论是否与 gold_answer 等价为主，并在 reason 注明该冲突。
- missing_key_points：只列 gold_answer 中缺失的关键点，不列 gold_answer 之外的细节。
- D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold_answer/context 对照。
请给字段：
- both_sides (bool)：是否同时实质覆盖两侧；
- difference_correct (bool)：关键差异/比较关系是否正确；
- hallucinated_or_unsupported (bool)：按上述细则判定；
- refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
- missing_key_points (list of strings，可为空)；
- reason (<=60字)。
只输出一个 JSON 数组，每项恰好 8 键：{"jid":"K001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待判条目：
"""
d=pathlib.Path('p2r20_judge_prompts'); d.mkdir(exist_ok=True)
meta={'contexts':{},'prompts':{}}
for cond,head in [('ctx_old',head_ctx_old),('ctx_new',head_ctx_new)]:
    for bi,b in enumerate(jb,1):
        arr=[]
        for x in b:
            p=x['pid']
            if x['arm']=='ORACLE_DOCS':
                ca=ansd[p]['answer']; c=ctxd[p]['passages']
            else:
                ca=ans2[p]['answer']; c=ctx2[p]['ORACLE2']['passages']
            arr.append({'jid':x['jid'],'question':bank[p]['query'],'gold_answer':bank[p]['answer'],'context':c,'candidate_answer':ca})
            meta['contexts'][f"{x['arm']}|{p}"]={'chunks':len(c),'chars':sum(len(s) for s in c)+max(0,len(c)-1)}
        fn=d/f'p2r20_judge_{cond}_{bi}.md'; txt=head+json.dumps(arr,ensure_ascii=False,indent=1)+'\n'
        fn.write_text(txt,encoding='utf-8')
        assert 'ORACLE_DOCS' not in txt and 'ORACLE2' not in txt
        # no arm labels or old score/reason strings
        for bad in ['ORACLE_DOCS','ORACLE2','P2R-1','hy4.1','Hy4.1','deepseek']:
            assert bad.lower() not in head.lower(),(bad,cond,bi)
        for x in arr:
            assert list(x.keys())==['jid','question','gold_answer','context','candidate_answer']
        meta['prompts'][fn.name]={'sha256':hashlib.sha256(txt.encode('utf-8')).hexdigest(),'bytes':len(txt.encode('utf-8'))}
json.dump(meta,open('p2r20_prompt_meta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('prompts written',len(meta['prompts']),'context chars range ORACLE2',min(v['chars'] for k,v in meta['contexts'].items() if k.startswith('ORACLE2')),max(v['chars'] for k,v in meta['contexts'].items() if k.startswith('ORACLE2')),'DOCS',min(v['chars'] for k,v in meta['contexts'].items() if k.startswith('ORACLE_DOCS')),max(v['chars'] for k,v in meta['contexts'].items() if k.startswith('ORACLE_DOCS')))
