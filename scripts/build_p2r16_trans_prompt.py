# -*- coding: utf-8 -*-
import json,pathlib,hashlib
g=json.load(open('p2r16_gold_units.json',encoding='utf-8'))
head="""你是 faithfulness 翻译器。请把下面 JSON 数组中每个条目的中文 text 逐条忠实翻译成英文，用于固定的跨语言检索诊断。
规则：
1) 忠实翻译原意、比较/差异/条件/否定关系；不回答、不解释、不引入外部知识或原文没有的事实/关键词。
2) 原 text 中出现的专名、缩写、方法/模型/数据集名、数字、符号按原写法保留（包括大小写）；不要新增原 text 没有的实体、数字、缩写、全称或检索关键词。
3) 不把隐含信息显式化，不做 query expansion，不改写问题焦点，不分成多个子查询。
4) 每个条目 text_en 必须为英文、单行、不含中文字符；只输出一个 JSON 数组，每项恰好 2 键 {"id":"HQ32","text_en":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待翻译条目：
"""
items=[{'id':q['pid'],'text':q['query']} for q in g['queries']]
p=pathlib.Path('p2r16_translation_prompt.md'); p.write_text(head+json.dumps(items,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
t=p.read_text(encoding='utf-8')
for u in g['units']:
    for bad in [u['quote']]: assert bad not in t
assert 'arxiv:' not in t and 'HP0' not in t
print('wrote',p,hashlib.sha256(p.read_bytes()).hexdigest())
