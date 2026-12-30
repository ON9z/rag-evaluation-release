# -*- coding: utf-8 -*-
import json,pathlib,hashlib
recs=json.load(open('p2r16_queries_en.json',encoding='utf-8'))
head="""你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请逐条判断：
1) fidelity_ok：译文忠实表达原问题的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/模型/数据集名/数字/符号保留（允许必要英文复数/大小写差异）？
3) negation_ok：否定/排除/条件限定未被改变？
4) numbers_ok：数字、数量、版本、符号未增删改？
5) operator_relation_ok：比较/差异/互补/结合/限定等关系方向保持？
6) semantic_inversion：译文是否与原文语义反转（true/false）？
7) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
8) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
9) critical_error：是否存在任一 critical error——实体/专名/缩写/数字/符号缺失或改变、否定/数量/操作词/比较关系错误、原文↔译文语义反转、加入答案或原文没有的事实/限定？有则 true 并在 issue 写 critical:<类型>；仅轻微措辞差异则 false。
只输出一个 JSON 数组，每项恰好 12 键：{"id":"HQ32","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"<=40字"}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待审条目：
"""
items=[{'id':r['id'],'text':r['text_zh'],'text_en':r['text_en']} for r in recs]
p=pathlib.Path('p2r16_audit_prompt.md'); p.write_text(head+json.dumps(items,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print(len(items),hashlib.sha256(p.read_bytes()).hexdigest())
