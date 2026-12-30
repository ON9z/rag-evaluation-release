# -*- coding: utf-8 -*-
"""Build frozen P2R-11 prompts (no gold/docs/retrieval in prompts)."""
import json, pathlib, hashlib
OUT = pathlib.Path('.').resolve()
bank = json.load(open('p2r10_bank.json', encoding='utf-8'))
gold = json.load(open('p2r11_gold_units.json', encoding='utf-8'))
assert len(bank) == 24
pids = [x['pid'] for x in bank]
assert pids == [f'HQ{i:02d}' for i in [1,2,3,4,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27]]

def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()

# 1) translation prompt (full queries): P2R-7 zero query-specific entity example template, pid example HQ01
trans_head = """你是 faithfulness 翻译器。请把下面 JSON 数组中每个条目的中文 text 逐条忠实翻译成英文，用于固定的跨语言检索诊断。
规则：
1) 忠实翻译原意、比较/差异/条件/否定关系；不回答、不解释、不引入外部知识或原文没有的事实/关键词。
2) 原 text 中出现的专名、缩写、方法/模型/数据集名、数字、符号按原写法保留（包括大小写）；不要新增原 text 没有的实体、数字、缩写、全称或检索关键词。
3) 不把隐含信息显式化，不做 query expansion，不改写问题焦点，不分成多个子查询。
4) 每个条目 text_en 必须为英文、单行、不含中文字符；只输出一个 JSON 数组，每项恰好 2 键 {"id":"HQ01","text_en":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待翻译条目：
"""
arr = [{'id': x['pid'], 'text': x['query']} for x in bank]
p = OUT / 'p2r11_translation_prompt_bank.md'
p.write_text(trans_head + json.dumps(arr, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# 2) decomp prompts 2 x 12: P2R-7 v1 template, placeholder HQ01
decomp_head = """你是比较型检索问题的分解器。下面每个条目给出一个中文比较型 query。请将每个 query 分解为恰好 2 个中文子查询 s1、s2：分别对应原 query 中**先提及**与**后提及**的被比较对象/方面（保持原 query 的首次提及顺序；s1 对应先提及的一侧，s2 对应后提及的一侧）。
严格规则：
1) 每个子查询必须是单一、自然、自包含的中文问句：恰好一个问号且位于句末，不得含句号/分号/换行；不得把两个子查询合并或重复。
2) 保留原 query 的实体专名、方法/模型/数据集名、比较维度与限定关系；不得使用“第一种/第二种/这两种/这两类/前者/后者”等依赖上下文或原文的指代；无法点名具体对象时保留原 query 已有的描述性对象名，不得编造或猜测新名称。
3) 不得点名原 query 中没有出现的方法/数据集/模型/名称；不得引入外部知识、事实、数字、结论、理由或证据；不得回答原问题；不得添加检索关键词、同义词、query expansion 或额外限定。
4) 只做分解，不输出解释。只输出一个 ```json 代码块，顶层数组；每个输入 pid 恰一个对象，顺序与输入一致；对象恰好 3 键：{"pid":"HQ01","s1":"...","s2":"..."}。不要输出其他文字。

下面是要分解的 query：
"""
(OUT / 'p2r11_decomp_prompts').mkdir(exist_ok=True)
for bi, sl in enumerate([bank[:12], bank[12:]], 1):
    arr = [{'pid': x['pid'], 'query': x['query']} for x in sl]
    p = OUT / 'p2r11_decomp_prompts' / f'p2r11_decomp_prompt_{bi}.md'
    p.write_text(decomp_head + json.dumps(arr, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# leak scan: prompts must not contain any gold answer/quote/doc id or old HP ids
all_prompt_texts = [ (OUT / 'p2r11_translation_prompt_bank.md').read_text(encoding='utf-8') ] + [ (OUT/'p2r11_decomp_prompts'/f'p2r11_decomp_prompt_{i}.md').read_text(encoding='utf-8') for i in (1,2) ]
for t in all_prompt_texts:
    for q in bank:
        for forbidden in [q['answer'], q['quote1'], q['quote2'], q['A_doc'], q['B_doc']]:
            assert forbidden not in t, ('forbidden gold/doc in prompt', forbidden[:40])
    assert 'HP0' not in t and 'HP1' not in t and 'HP2' not in t and 'HP3' not in t
    assert 'arxiv:' not in t
meta = {
    'p2r11_translation_prompt_bank.md': {'sha256': sha('p2r11_translation_prompt_bank.md'), 'items': 24},
    'p2r11_decomp_prompts/p2r11_decomp_prompt_1.md': {'sha256': sha('p2r11_decomp_prompts/p2r11_decomp_prompt_1.md'), 'items': 12},
    'p2r11_decomp_prompts/p2r11_decomp_prompt_2.md': {'sha256': sha('p2r11_decomp_prompts/p2r11_decomp_prompt_2.md'), 'items': 12},
}
json.dump(meta, open('p2r11_prompts_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps(meta, ensure_ascii=False, indent=2))
