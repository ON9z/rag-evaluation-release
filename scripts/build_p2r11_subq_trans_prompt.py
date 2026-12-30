# -*- coding: utf-8 -*-
import json, pathlib, hashlib
OUT = pathlib.Path('.').resolve()
decomp = json.load(open('p2r11_decomp.json', encoding='utf-8'))
bank = json.load(open('p2r10_bank.json', encoding='utf-8'))
head = """你是 faithfulness 翻译器。请把下面 JSON 数组中每个条目的中文 text 逐条忠实翻译成英文，用于固定的跨语言检索诊断。
规则：
1) 忠实翻译原意、比较/差异/条件/否定关系；不回答、不解释、不引入外部知识或原文没有的事实/关键词。
2) 原 text 中出现的专名、缩写、方法/模型/数据集名、数字、符号按原写法保留（包括大小写）；不要新增原 text 没有的实体、数字、缩写、全称或检索关键词。
3) 不把隐含信息显式化，不做 query expansion，不改写问题焦点，不分成多个子查询。
4) 每个条目 text_en 必须为英文、单行、不含中文字符；只输出一个 JSON 数组，每项恰好 2 键 {"id":"HQ01-S1","text_en":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待翻译条目：
"""
items = []
for r in decomp:
    items.append({'id': r['sid1'], 'text': r['s1']})
    items.append({'id': r['sid2'], 'text': r['s2']})
assert len(items) == 48
p = OUT / 'p2r11_translation_prompt_subq.md'
p.write_text(head + json.dumps(items, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
t = p.read_text(encoding='utf-8')
for q in bank:
    for forbidden in [q['answer'], q['quote1'], q['quote2'], q['A_doc'], q['B_doc']]:
        assert forbidden not in t, forbidden[:30]
assert 'HP0' not in t and 'arxiv:' not in t
print('wrote', p, hashlib.sha256(p.read_bytes()).hexdigest())
