# 多证据（conjunctive / 并列双源）synthetic 小集报告（8 条；非人类盲测）

日期：2026-12-23/24。依据顾问意见：补多证据维度必须把 **any-hit / recall@k / all-evidence completeness@k** 分开；本集是 **advisor-authored synthetic** 压力测试，不是人类盲测，不是真 multi-hop 推理（每条是两个源事实的并列双问，不是跨文档推理链）。

## 1. 方法

- **抽样**：从 `rag_expanded_bge_v2.db`（77 篇、7317 chunks）固定种子 `20261224` 抽 16 段可读 chunk（16 个不同文档，且排除上一轮 12 条单证据集用过的文档），两两配成 8 对 A/B；A/B 来自不同文档（`sample_for_advisor_multi.py` → `advisor_multi_sources.json`）。
- **顾问出题**：`advisor_prompt_rag_multi_queries.md` 要求每对写 1 条必须同时依赖 A、B 的 query、组合 answer、A/B 各自逐字 quote；顾问先在 `advisor_reply_rag_multi_queries.md` 给出 5 条风险：
  1) “必须同时用 A/B”缺可操作判据，易把并列两问当双源；应规定去掉任一源即不可答或缺失关键值；
  2) quote 由模型自写又用于召回/完整性，有循环与改写偏差；
  3) 8 对样本量过小、@5 波动大；
  4) 先看源再出题有答案泄漏/选择偏差；
  5) recall 与 completeness 需明确必需证据最小集与命中粒度，避免短 quote 易命中。
- **改写**：第一版 query 含 `P01_A`/`P02_B` 等匿名段标签；已核 `run_eval.py:21,142` 的 QUERIES 读取路径只消费 `queries*.jsonl` 的自然 query，且 `grep -RIn "P0[0-9]_[AB]" queries*.jsonl` 在该批 query 文件中零命中（标签只出现在出题 prompt 中），因此已退回顾问重写（`advisor_prompt_rag_multi_rewrite.md` / `advisor_reply_rag_multi_rewrite.md`），最终 8 条 query 零含段标签。
- **校验**（`parse_multi_synth.py` → `multi_synth_validation.json`）：
  - 8/8 条 A、B quote 均为 exact 连续子串；quote 长度 A 32–84、B 43–101 字符；
  - 每条 `required_quotes` 的 acceptable chunks = gold_doc 中包含该 quote（去空白后子串）的 chunk；A 有 1 条（M05）为 2 个 acceptable chunks、B 有 1 条（M02）为 2 个，其余各 1 个；
  - 改写后 query 与两段源文本的最大连续公共子串 4–10（中位 5.5），仍可能有实体/术语词面重合。
- **度量定义**（写入 `metric_registry.md` 补充项）：
  - `evidence_recall@5 = mean_i (covered_quotes_i / 2)`；
  - `all_evidence_completeness@5 = 1[两个必需 quote 的 acceptable chunks 都在 top5]` 的样本比例；
  - `any_evidence_hit@5 = 至少一个 quote 被 top5 覆盖`；
  - `evidence_recall@50_top50_chunks` / `all_evidence_completeness@50_top50_chunks` 用方法完整 top-50 chunk 列表（诊断候选池）；
  - 所有都以 0-based chunk id 对齐；每条 2 个必需 quote 是小型“必需证据最小集”，但不是语义判定的充分/必要条件。

## 2. 结果（77 篇 v2，mmarco pipeline）

| method | n | evidence_recall@5 | all_completeness@5 | any_hit@5 | evidence_recall@50 | all_completeness@50 | both_gold_docs@5 | top5_unique_docs | gold_quote_slots@5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dense | 8 | 12.50% | 0.00% | 25.00% | 25.00% | 0.00% | 12.50% | 3.88 | 0.25 |
| BM25 | 8 | 68.75% | **50.00%** | 87.50% | 81.25% | **62.50%** | 50.00% | 4.00 | 1.38 |
| hybrid_rrf | 8 | 37.50% | 0.00% | 75.00% | 81.25% | 62.50% | 12.50% | 3.12 | 0.75 |
| hybrid_rerank(mmarco) | 8 | 31.25% | 0.00% | 62.50% | 81.25% | 62.50% | 0.00% | 3.12 | 0.62 |

- 逐条覆盖：BM25 在 M01/M04/M06/M07 同时命中 A 与 B；dense 只在 M01/M07 命中 A 且从未命中 B；hybrid_rrf 多在单边（B 或 A）命中；rerank 在 M01/M04/M06/M07/M08 命中 A、从未命中 B。
- 配对：BM25 vs rerank：`all_completeness@5` 50% vs 0%（diff −50pp，95% CI [−87.5,−12.5]，McNemar p=.125，BH q=.25）；`evidence_recall@5` 68.75 vs 31.25（diff −37.5pp，CI [−50.0,−18.75]）；BM25 vs dense all-completeness +50pp（CI [+12.5,+87.5]，p=.125，q=.25）；其余比较 CI 含 0 / p≥.5。**n=8，所有 p/q 不显著，不能写成“BM25 显著更好”或“rerank 一定更差”。**
- **top-50 候选与 top-5 覆盖不同（订正）**：BM25/RRF/rerank 的 `all_evidence_completeness@50` 都为 62.5%（5/8 条都能在 top-50 候选里找到两个 quote），但 top-5 只有 BM25 保留 50%（4/8），RRF/rerank 降到 0%（0/8）；因此 hybrid/rerank 的失败主要发生在 **top-5 排序/截断**（候选池里已有双侧证据却没有同时保留在 top5），而 dense 的候选 recall@50 也只有 25%（候选阶段就弱）。BM25 的 top-5 保留最好。仍需 n 更大样本验证，不能据此定优。
- 与上一轮 12 条单证据集（BM25/rerank 均 100%）对比：**单证据饱和集完全测不出多证据缺口**；多证据集上 rerank 的 top1 导向排序没有改善并列双源完整性，反而点估计低于 BM25。

## 3. 严格限制（不能说的话）

- **不是真 multi-hop**：每条是两个源事实的并列双问（conjunctive parallel），不是跨文档推理链；不能声称“已评测 multi-hop reasoning”。
- **不是人类盲测**：顾问 LLM 看过源文本写题+答案+quote；同一模型参与出题与证据定义，存在循环和偏差；不能报 human blind / human κ。
- 样本 n=8、来自 8 对随机构成（并非按领域/难度分层）、quote 较短且来自单 chunk；`all_completeness@5` 的 p/q 不显著，CI 很宽；必须 stop，不在 8 条上调参。
- 没有 generator/answer judge：不知道 top5 覆盖双证据后生成器是否会用两份证据；当前只评检索覆盖。
- 没有 unanswerable/拒答评测；按文献建议需受控闭集缺证据构造，当前未做（不能用 keyword 缺失冒充不可答）。

## 4. 产物

- `advisor_prompt_rag_multi_queries.md` / `advisor_reply_rag_multi_queries.md`
- `advisor_prompt_rag_multi_rewrite.md` / `advisor_reply_rag_multi_rewrite.md`
- `advisor_multi_sources.json` / `queries_multi_synth.jsonl` / `queries_multi_synth_annotated.jsonl` / `multi_synth_validation.json`
- `results_multi8_mmarco.json/.md` / `multi_synth_results.json/.md`
- `sample_for_advisor_multi.py` / `parse_multi_synth.py` / `eval_multi_synth.py`
