# -*- coding: utf-8 -*-
"""Build independent semantic audit prompts for P2R-2 (worker v4 rubric)."""
import json, pathlib, random, hashlib
OUT = pathlib.Path('.')
D = OUT / 'p2r10_semantic_prompts'; D.mkdir(exist_ok=True)
val = json.load(open('p2r10_pilot_validation.json', encoding='utf-8'))
valid = val['valid']
pairs = {p['pid']: p for p in json.load(open('p2r10_pairs40.json', encoding='utf-8'))}
items = []
for x in valid:
    p = pairs[x['pid']]
    items.append({'pid': x['pid'], 'query': x['query'], 'answer_ref': x['answer'],
                  'quote1': x['quote1'], 'quote2': x['quote2'],
                  'text1': p['A_text'], 'text2': p['B_text']})
rng = random.Random(20261240); rng.shuffle(items)
HEAD = (
    '你是独立的多文档问答审稿人。下面每条给出一个生成的 query、参考答案 answer_ref、两段源文本 text1/text2、以及该 query 对应的 quote1/quote2。'
    '请**只看所给文本**，逐条做严格审计，并先尝试单文本作答再做判断：\n'
    '1) natural：query 是否自然、自包含、没有 pid/文本1/文本2/A/B/材料/摘要/原文等标签污染？\n'
    '2) one_question：query 是否真正是单一自然问句（只有一个疑问焦点，恰好一个问号且在句末）？\n'
    '3) mechanical_parallel（对称定义）：query 是否只是两个独立子问/独立摘要拼接，或“任一篇仅作背景/前提/动机而另一篇可单独回答核心问题”的伪连接（无论哪篇是背景；即使只有一个问号）？\n'
    '4) text1_only_can_answer：只给 query 与 text1（不给 text2），一位只读 text1 的答题者能否完整回答**核心问题**？若能，填 true；若不能，填 false。请先在心中尝试用 text1 作答再判。\n'
    '5) text2_only_can_answer：只给 query 与 text2（不给 text1），能否完整回答核心问题？\n'
    '6) other_text_role：若有一篇可单独回答核心问题，另一篇在问句中扮演什么角色？若两篇均必需（both_required=true）填 required_fact。枚举：required_fact / background / premise / definition / motivation / redundant / none。只有两篇均必需时可填 required_fact 且 both_required=true。\n'
    '7) both_required：必须由消融推出 true 仅当 text1_only_can_answer=false 且 text2_only_can_answer=false，且 answer_ref 确实同时使用两篇承重事实（删去任一篇事实核心答案不完整）；若一篇只是背景/前提/复述或答案删去仍完整，必须 false。\n'
    '8) leakage（严格按此操作化定义，v4.1）：query 是否泄漏了 quote 的**答案性命题**——结论/发现、关键机制谓词、结果数字（分数/百分比/倍数/准确率/F1/耗时等），或逐字/中文翻译/近义改写/压缩后足以还原该答案性命题的断言，或直接把答案/结论先说在问题里？**仅点出方法名/数据集名/对象/主题/比较维度（例如“A与B在X机制上有何不同？”）不算泄漏；但若主题短语本身编码了 quote 的机制/结论/结果数字，则仍算泄漏。** 判 true 时给出 leakage_type：verbatim|translation|paraphrase|compression|numeric|answer_leak，以及 evidence 指向子句；false 时 type=none。\n'
    '正例(leakage=true)：①既然 AlignVLM 把视觉特征映射为文本嵌入加权平均以改善对齐，为什么标签一致性不足……（翻译/复述 quote1 的机制命题）；②问句含 quote 的结果数字（如 60.7/12.3/89.9%）；③问句直接说出比较方向/答案结论（如“为什么长链推理的扰动上界随步数提高却仍无法消除扰动影响？”）。负例(leakage=false)：GODE 与 GOProteinGNN 在融合结构与知识图谱信息的方式上有何不同？（只点主题/比较维度，未给出机制结论或数字）；“共同揭示了哪些忠实性失效环节？”（共同推断框架，未说出结论）。\n'
    '只输出一个 ```json 代码块，数组对象：{"pid":"HQ01","natural":true,"one_question":true,"mechanical_parallel":false,"text1_only_can_answer":false,"text2_only_can_answer":false,"other_text_role":"required_fact","both_required":true,"leakage":false,"leakage_type":"none","leakage_evidence":"","reason":"<=80字"}。不要输出其他内容。\n\n'
    '待审条目：\n'
)
B = 4
files = []
for bi in range(0, len(items), B):
    part = items[bi:bi + B]
    p = D / f'p2r10_semantic_prompt_{bi // B + 1}.md'
    p.write_text(HEAD + json.dumps(part, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    files.append(p)
meta = {'n_items': len(items), 'batch_size': B, 'n_batches': len(files), 'seed': 20261240,
        'prompt_head_sha256': hashlib.sha256(HEAD.encode('utf-8')).hexdigest()}
json.dump(meta, open('p2r10_semantic_prompts_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('items', len(items), 'batches', len(files), 'head_sha', meta['prompt_head_sha256'][:16])
