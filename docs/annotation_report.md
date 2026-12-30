# 查询标注报告（keyword occurrences + per-corpus acceptable chunks）

对象：`queries.jsonl`(28) + `queries_paraphrase.jsonl`(28) + `queries_new22.jsonl`(22) + `queries_expanded22.jsonl`(22)，按 (query set, corpus DB) 上下文分别计算 acceptable chunks。
chunk id 为 **0-based**（与 `run_eval.py` 的 `top5_ids` 同口径；SQLite 主键是 1-based）。

| corpus/set | n | db | no_keyword_occurrence | no_acceptable_chunk | boundary_split | multi_occurrence |
|---|---:|---|---|---|---|---:|
| old55/orig28 | 28 | rag_500_bge.db | - | - | - | 15 |
| old55/paraphrase28 | 28 | rag_500_bge.db | - | - | - | 15 |
| old55/new22 | 22 | rag_500_bge.db | - | - | - | 13 |
| old77/expanded22 | 22 | rag_expanded_bge.db | - | x21 | x21 | 12 |
| old77/orig28 | 28 | rag_expanded_bge.db | - | - | - | 15 |
| v2_55/orig28 | 28 | rag_500_bge_v2.db | - | - | - | 15 |
| v2_55/paraphrase28 | 28 | rag_500_bge_v2.db | - | - | - | 15 |
| v2_55/new22 | 22 | rag_500_bge_v2.db | - | - | - | 13 |
| v2_77/expanded22 | 22 | rag_expanded_bge_v2.db | - | - | - | 12 |
| v2_77/orig28 | 28 | rag_expanded_bge_v2.db | - | - | - | 15 |
| c300_55/orig28 | 28 | rag_300_bge_v2.db | - | - | - | 15 |
| c800_55/orig28 | 28 | rag_800_bge_v2.db | - | - | - | 15 |
| ov0_55/orig28 | 28 | rag_500_ov0_bge_v2.db | - | - | - | 15 |
| ov0_55/paraphrase28 | 28 | rag_500_ov0_bge_v2.db | - | - | - | 15 |

## 定义限制（必须保留）
- `acceptable_chunks` 是 **keyword-anchored**：gold_doc 中包含 gold_keyword 的 chunk；不是语义上足以回答问题的完整证据集，也不是多证据池。
- `gold_keywords` 列出 gold_keyword 在 gold_doc 原文中的全部字符 occurrence（start/end/text）；它只是 keyword occurrence，不是标注的 answer evidence span。`multi_occurrence` 行表示只取一个 occurrence 不够。
- `lexical_support_presence` 只表示关键词是否在原文出现；`answerability=not_assessed`，不是可答性/不可答性人工判断；没有负查询。
- 单作者标注，没有双人独立标注/Cohen κ；不能声称达到 κ≥0.8。
- 这些标签不是盲测：查询作者看过文档，且部分查询词与 gold_keyword 直接相关。
- 仍有上下文出现 `no_acceptable_chunk`（如 old77 的 x21：旧 DB 的 MIN_CHARS=80 过滤了短节）；该题在该 corpus 上被排除并报告 excluded，不能当检索 miss。
