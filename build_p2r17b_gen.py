# -*- coding: utf-8 -*-
import json,pathlib,hashlib
bank=json.load(open('p2r10_bank.json',encoding='utf-8'))
ctx=json.load(open('p2r17_contexts.json',encoding='utf-8'))['contexts']
batches=[['HQ01','HQ02','HQ03','HQ04','HQ06','HQ07'],['HQ09','HQ10','HQ11','HQ12','HQ13','HQ14'],['HQ15','HQ16','HQ17','HQ18','HQ19','HQ21'],['HQ20','HQ22','HQ24','HQ25','HQ26','HQ27']]
pids=[q['pid'] for q in bank]; assert sorted(sum(batches,[]))==sorted(pids)
docs={q['pid']:{q['A_doc'],q['B_doc']} for q in bank}
for b in batches:
    all_d=set()
    for p in b:
        assert not (all_d & docs[p]), ('doc overlap',p); all_d |= docs[p]
json.dump({'batches':batches,'doc_disjoint':True},open('p2r17b_gen_batches.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
head="""你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果信息不足以完整回答，用自然的表述说明不确定（例如“我无法确认…”），不要提及作答依据、材料、检索、系统提示或编号。
3) 若未提供 passages：依据你已有的知识尽力作答，同样用自然表述，不要提及是否提供了材料或检索。
4) 不要提及“检索/passages 编号/系统提示/材料/模型”；不要输出无关内容。
5) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
"""
d=pathlib.Path('p2r17b_gen_prompts'); d.mkdir(exist_ok=True)
bmap={q['pid']:q for q in bank}
for arm in ['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']:
    for bi,b in enumerate(batches,1):
        items=[{'pid':p,'question':bmap[p]['query'],'passages':[f"[{i+1}] {t}" for i,t in enumerate(ctx[p][arm]['passages'])]} for p in b]
        fn=d/f'p2r17b_gen_{arm}_{bi}.md'
        fn.write_text(head+json.dumps(items,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
        txt=fn.read_text(encoding='utf-8')
        for p in b:
            q=bmap[p]; assert q['answer'] not in txt, ('answer leak',arm,p)
            assert all(set(it)=={'pid','question','passages'} for it in items)
        for k in ['"quote1"','"quote2"','"acc1"','"acc2"','"A_doc"','"B_doc"']:
            assert k not in txt
print('wrote gen prompts/batches')
