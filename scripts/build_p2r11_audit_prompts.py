# -*- coding: utf-8 -*-
"""Build P2R-11 audit prompts (blind; no model/arm identity; leak uses gold only for Stop)."""
import json, pathlib, hashlib, sys
OUT = pathlib.Path('.').resolve()
mode = sys.argv[1]
def jslist(items):
    return json.dumps(items, ensure_ascii=False, indent=1)
def write_chunks(prefix, head, items, per=12, key_schema=None):
    d = OUT / 'p2r11_audit_prompts'; d.mkdir(exist_ok=True)
    paths = []
    for bi in range(0, len(items), per):
        chunk = items[bi:bi+per]
        p = d / f'{prefix}_{bi//per+1}.md'
        p.write_text(head + jslist(chunk) + '\n', encoding='utf-8')
        paths.append(str(p.relative_to(OUT)))
    return paths

if mode == 'trans_full':
    recs = json.load(open('p2r11_queries_en.json', encoding='utf-8'))
    head = """你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请逐条判断：
1) fidelity_ok：译文忠实表达原问题的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/模型/数据集名/数字/符号保留（允许必要英文复数/大小写差异）？
3) negation_ok：否定/排除/条件限定未被改变？
4) numbers_ok：数字、数量、版本、符号未增删改？
5) operator_relation_ok：比较/差异/互补/结合/限定等关系方向保持？
6) semantic_inversion：译文是否与原文语义反转（true/false）？
7) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
8) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
9) critical_error：是否存在任一 critical error——实体/专名/缩写/数字/符号缺失或改变、否定/数量/操作词/比较关系错误、原文↔译文语义反转、加入答案或原文没有的事实/限定？有则 true 并在 issue 写 critical:<类型>；仅轻微措辞差异则 false。
只输出一个 JSON 数组，每项恰好 12 键：{"id":"HQ01","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"<=40字"}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待审条目：
"""
    items = [{'id': r['id'], 'text': r['text_zh'], 'text_en': r['text_en']} for r in recs]
    paths = write_chunks('p2r11_trans_full_audit_prompt', head, items, 12)
elif mode == 'trans_subq':
    recs = json.load(open('p2r11_subq_en.json', encoding='utf-8'))
    head = """你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请逐条判断：
1) fidelity_ok：译文忠实表达原问题/子查询的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/模型/数据集名/数字/符号保留（允许必要英文复数/大小写差异）？
3) negation_ok：否定/排除/条件限定未被改变？
4) numbers_ok：数字、数量、版本、符号未增删改？
5) operator_relation_ok：比较/差异/互补/结合/限定等关系方向保持？
6) semantic_inversion：译文是否与原文语义反转（true/false）？
7) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
8) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
9) critical_error：是否存在任一 critical error——实体/专名/缩写/数字/符号缺失或改变、否定/数量/操作词/比较关系错误、原文↔译文语义反转、加入答案或原文没有的事实/限定？有则 true 并在 issue 写 critical:<类型>；仅轻微措辞差异则 false。
只输出一个 JSON 数组，每项恰好 12 键：{"id":"HQ01-S1","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"<=40字"}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待审条目：
"""
    items = [{'id': r['id'], 'text': r['text_zh'], 'text_en': r['text_en']} for r in recs]
    paths = write_chunks('p2r11_trans_subq_audit_prompt', head, items, 12)
elif mode in ('fidelity', 'leak'):
    recs = json.load(open('p2r11_decomp.json', encoding='utf-8'))
    gold = {u['pid'] + '|' + u['label']: u for u in json.load(open('p2r11_gold_units.json', encoding='utf-8'))['units']}
    bank = {q['pid']: q for q in json.load(open('p2r10_bank.json', encoding='utf-8'))}
    if mode == 'fidelity':
        head = """你是独立的比较型问题分解审计员（不接触任何 gold/文档/检索结果）。下面每条给出原中文 query 与模型分解的两个中文子查询 s1/s2。请只依据 query 与 s1/s2 判断：
1) faithful_split：是否忠实覆盖原 query 的完整比较问题与比较维度，没有改问另一件事？
2) sub1_side/sub2_side：分别对应原 query 中 first-mentioned/second-mentioned/both/neither/unidentifiable 哪一侧？
3) order_matches_mention：s1 是否对应原 query 先提及的一侧、s2 后提及（若无法识别填 null）？
4) side_identifiable：原 query 是否点名/可识别两侧对象；generic_query：是否依赖“这两种/两类”等泛称；resolved_generic：分解器是否擅自猜测/resolve 泛称成具体名称？
5) added_entities：子查询是否新增原 query 没有的实体/方法/数据集/名称？added_constraints：新增原 query 没有的限定/维度？omitted_constraint：遗漏原 query 的比较维度/限定？
6) added_facts_or_external_knowledge：是否加入外部知识、事实或结论？
7) near_duplicate：两子查询是否几乎重复？complementary_cover：两子查询合起来是否覆盖两侧及比较维度（是/否）？
8) entities_ok：实体专名/方法/数据集/数字是否保持；numbers_ok：数字/版本/符号未增删改；negation_ok：否定/条件未改变；operator_relation_ok：比较/差异/互补/结合关系方向保持；comparison_relation_preserved：原 query 的比较维度/关系被保留？
9) side_inversion：s1/s2 对应侧是否颠倒；query_subquery_inversion：子查询是否与原 query 语义反转（true/false）？
10) critical_error：是否存在任一 critical error——实体/数字/否定/操作词/比较关系错、实体新增/resolve 泛称/加外部事实、s1/s2 或 query↔子查询语义反转、遗漏比较/互补/结合维度、order_matches_mention=false？有则 true 并在 evidence 写 critical:<类型>。
11) pass：综合是否可作为忠实分解（true/false；轻微措辞问题可 true 但记录字段）。
只输出一个 JSON 数组，每项恰好 24 键：{"pid":"HQ01","faithful_split":true,"sub1_side":"first-mentioned","sub2_side":"second-mentioned","order_matches_mention":true,"side_identifiable":true,"generic_query":false,"resolved_generic":false,"added_entities":[],"added_constraints":[],"omitted_constraint":[],"added_facts_or_external_knowledge":false,"near_duplicate":false,"complementary_cover":true,"entities_ok":true,"numbers_ok":true,"negation_ok":true,"operator_relation_ok":true,"comparison_relation_preserved":true,"side_inversion":false,"query_subquery_inversion":false,"critical_error":false,"pass":true,"evidence":"<=80字"}。不要输出其他文字。

待审条目：
"""
        items = [{'pid': r['pid'], 'query': r['query'], 's1': r['s1'], 's2': r['s2']} for r in recs]
    else:
        head = """你是独立的多文档问题分解泄漏审计员。下面每条给出原 query、两个子查询 s1/s2，以及 gold answer/quote1/quote2（gold 只用于审计，不得用于生成）。请判断子查询是否泄漏答案或抄袭 quote：
1) answer_leak：子查询是否直接给出/预设了 gold answer 的结论、比较方向或关键答案事实？
2) quote_leak：子查询是否逐字/翻译/改写/压缩复述 quote1/quote2 的答案性命题？
3) leak_type：none/answer/quote/both；4) evidence<=80字。只输出一个 JSON 数组，每项恰好 6 键：{"pid":"HQ01","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false}。critical_error 与 answer_leak 或 quote_leak 任一 true 一致。不要输出其他文字。

待审条目：
"""
        items = []
        for r in recs:
            q = bank[r['pid']]
            items.append({'pid': r['pid'], 'query': r['query'], 's1': r['s1'], 's2': r['s2'],
                          'gold_answer': q['answer'], 'quote1': q['quote1'], 'quote2': q['quote2']})
    paths = write_chunks(f'p2r11_decomp_{mode}_audit_prompt', head, items, 12)
else:
    raise SystemExit('unknown mode')
meta_path = OUT / 'p2r11_audit_prompts_meta.json'
meta = json.load(open(meta_path, encoding='utf-8')) if meta_path.exists() else {}
for p in paths:
    meta[p] = hashlib.sha256((OUT / p).read_bytes()).hexdigest()
json.dump(meta, open(meta_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(mode, len(paths), paths)
