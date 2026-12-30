# Advisor-authored synthetic query set（12 条；synthetic、blind-to-retrieval、非人类盲测）

日期：2026-12-23。依据用户“需要人工的交给顾问”与 `advisor_reply_rag_next.md` 的 P3/P4 约束：无第二人类标注者/独立人类作者时，LLM/顾问代写只能作为**synthetic 压力测试**，不能当 human blind 或 human κ。

## 1. 方法（一次思考 → 查资料 → 二次思考 → 问顾问 → 三次思考）

- **抽样**：从 `rag_expanded_bge_v2.db`（77 篇、7317 chunks）按固定种子 `20261223` 抽 12 个内容较完整、来自不同文档的 220–600 字符 chunk（`sample_for_advisor_queries.py` → `advisor_query_sources.json`，只给匿名编号 S01–S12，不给 doc_id/检索输出）。
- **问顾问**：`advisor_prompt_rag_synth_queries.md` 要求顾问先审阅风险，再为每段写 `query`、`gold_answer`、逐字 `quote`（20–120 字符）、`query_type`，并声明只使用给定文本、不得照抄长片段。
- **顾问答复**：`advisor_reply_rag_synth_queries.md`。风险提示：先列的 5 条要点即：quote 命中 chunk ≠ 答案正确；同一 LLM 出 query/gold/quote 有迎合偏差，不是真盲测；源文本编号/结论可能抬高命中；截断段落可能无法独立成题；12 题功效低。
- **校验**（`parse_advisor_synth.py`）：
  - 12/12 `usable=true` 且 quote 通过校验：11 条 exact 子串，1 条（S05）仅空白折叠后子串一致（`whitespace_stripped`；源文本有换行、顾问把换行合并）。
  - quote 长度 32–84 字符；每条 `acceptable_chunks` = gold_doc 中包含 quote（去空白后子串）的 chunk；9 条 1 个、3 条 2 个 chunk。
  - query 与源段最大连续公共子串长度 3–11（中位 6）；不是直接照抄整句，但仍有实体/数字词面重合（BM25 会受益）。
  - query_type：rule 7、numeric 2、comparison 1、definition 1、other 1（类型偏 rule，不代表自然分布）。

## 2. 检索结果（77 篇 v2，mmarco pipeline；`gold_doc_quote_chunk_hit@5`）

定义：`gold_doc_quote_chunk_hit@k = 1[top-k chunks 命中 gold_doc 内包含顾问 gold_quote 的 chunk]`；仍是 quote 字符串锚定的操作性命中，**不是**答案正确/语义证据。

| method | n | gold_doc_quote_chunk_hit@5 | doc_first_occ_hit@5 | keyword_in_top5 | top5_unique_docs | gold_slots@5 |
|---|---:|---:|---:|---:|---:|---:|
| dense | 12 | 75.00% | 83.33% | 75.00% | 2.33 | 1.00 |
| BM25 | 12 | **100.00%** | 100.00% | 100.00% | 2.58 | 1.25 |
| hybrid_rrf | 12 | 91.67% | 100.00% | 91.67% | 2.42 | 1.17 |
| hybrid_rerank(mmarco) | 12 | **100.00%** | 100.00% | 100.00% | 2.50 | 1.25 |

逐条 miss：dense 漏 A02/A04/A12；hybrid_rrf 漏 A02；BM25 与 hybrid_rerank 全中。配对：rerank vs RRF +8.33pp（CI [0,+25.0]，McNemar p=1.0）；BM25 vs dense +25pp（CI [0,+50.0]，p=.25）；BH q 全为 1.0。

## 3. 读数（严格限制）

- **天花板效应**：12 条上 BM25 与 rerank 都 12/12，RRF 11/12、dense 9/12；该集合对当前配置太容易，**不能区分 BM25 vs rerank**，也不能据此说混合/重排没有必要。只能说明：在顾问从 12 段文本写的问题上，这些 query 的词面锚点足以让 BM25/rerank 命中。
- **不是人类盲测**：作者是顾问 LLM（同一 DeepSeek 服务），看得到源段而看不到检索结果；按 Rahmani et al. (CIKM 2025) 关于 synthetic evaluation data bias 的提醒，只能作 synthetic stress test，不能当独立人类测试集或人类 κ。
- **不是答案正确率**：quote chunk 命中只说明检索到了逐字支撑片段，没有 generator/answer judge；`gold_answer` 仅保存供后续 answer eval 使用，尚未评价任何生成答案。
- **样本/分布**：n=12、rule 类型占 7/12、每篇仅 1 题、quote 直接来自 chunk；功效很低，配对 p 与 CI 很宽。
- 按顾问风险提示与停止条件：**停止在这 12 条上调参**；若要更有区分度，需要分层构造更难的 query（跨 chunk/多证据/改写/不可答）或人工标注者；当前继续只做小规模 design pilot。

## 4. 产物

- `advisor_prompt_rag_synth_queries.md` / `advisor_reply_rag_synth_queries.md`
- `advisor_query_sources.json`（12 段匿名源文本与 chunk 映射）
- `queries_advisor_synth.jsonl` / `queries_advisor_synth_annotated.jsonl`
- `advisor_synth_validation.json`
- `results_advisor12_mmarco.json/.md`
- `advisor_synth_results.json/.md`
- `eval_advisor_synth.py` / `parse_advisor_synth.py` / `sample_for_advisor_queries.py`
