# Distractor-only 77→154 文档臂（paired；非代表性短文档 distractor）

日期：2026-12-24。依据用户“继续下一步”与顾问 `advisor_reply_rag_corpus154.md` 的条件接受：这是 **quote-filtered + ≤50KB + doc-count doubled** 的探索性臂，不是 chunk-matched，也不是无偏全量语料代表。

## 1. 设计与不变量验证

- 现有 77 篇：`rag_expanded_bge_v2.db`（7317 chunks；500 名义字符、MIN_CHARS=10、跳过纯标题、overlap=100）。其中 60 篇来自 `finagent/docs/*.md` 顶层，17 篇来自 thesis/lifecycle/factor/futures 等其他路径。
- 抽样框：`finagent/docs/*.md` 顶层 1024 文件；排除现有 77 篇（只对顶层 60 篇生效，因为框架就是顶层 glob）、排除含任一 required quote（`evidence_units.jsonl` 54 quotes，strip 空白后子串）的文档、排除 >50KB 的文档；从 923 个合格候选（1024 − 60 现有顶层 − 2 quote-containing − 39 >50KB）中 seed 20261226 抽取并冻结 77 篇名单（`distractor_docs_154.txt` / `distractor_docs_154_meta.json`）。**复核披露**：初版抽样脚本对“现有顶层文档”的过滤实现有 bug（候选池混入部分现有顶层文档），虽最终名单经验证满足与现有顶层 0 重叠、0 quote 命中、0 超 50KB（`validate_distractor_selection.py`），但不再声称它可由当前脚本按固定 seed 一键复现；以冻结名单+验证器为准，属“random-seeded 探索性冻结样本”。最终总字符 365,036，median 2,925，max 44,418；新增 **1192 chunks**（每篇中位 15）。
- 154 语料：`rag_expanded154_bge_v2.db`，**154 docs / 8509 chunks**（+16.3% chunks；+100% docs）；新 chunk 追加在旧 IDs 之后，不重排旧文档。
- 不变量验证（`verify_corpus154.py` → `corpus154_verification.json`）：
  - 旧 7317 chunks 的 `id/doc_id/heading/text` 逐条 **7317/7317 一致**；
  - 旧 embedding BLOB 逐字节 **7317/7317 一致**（首次重建时部分行有 ≤1.8e-7 FP 差，随后从 77 库逐字节复制修复并复核）；
  - 新 1192 chunks 中 required quote 泄漏 **0**；旧 qrels/acceptable_chunks 所用的旧 chunk id 全部仍指向同一文本；
  - BM25/dense 均基于完整 154 库重算（不是 append 旧索引）；检索/rerank 协议、candidate depth=50、top5、token 截断均与 77 臂一致；query/qrels/指标代码未改。
  - 注意：`orig28` 与 `advisor12` 的 77 基线结果文件生成于加入 top50_ids 字段之前，故这两组 **top50 candidate overlap 为 n/a**；top5 overlap 与 paraphrase12/multi21 的 top50 overlap 可用。

## 2. 配对结果（154 − 77；同 query、同 qrels；mmarco pipeline）

指标：orig28 / advisor12 / paraphrase12 为 `gold_doc_keyword_chunk_hit@5` 或 quote chunk hit@5；multi21 为 `all_required_units@5`。

| set | method | n | 77% | 154% | diff pp | 95% CI | 154_only/77_only | McNemar p | BH q | top5 overlap | top50 overlap |
|---|---|---:|---:|---:|---|---|---|---:|---:|---:|---:|
| orig28 | dense | 28 | 53.57 | 53.57 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.862 | n/a |
| orig28 | BM25 | 28 | 71.43 | 67.86 | −3.57 | [−10.71,+0.00] | 0/1 | 1.0 | 1.0 | 0.905 | n/a |
| orig28 | hybrid_rrf | 28 | 60.71 | 53.57 | −7.14 | [−17.86,+0.00] | 0/2 | 0.5 | 1.0 | 0.823 | n/a |
| orig28 | hybrid_rerank | 28 | 82.14 | 82.14 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.861 | n/a |
| advisor12 | dense | 12 | 75.00 | 75.00 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.877 | n/a |
| advisor12 | BM25 | 12 | 100.0 | 100.0 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.882 | n/a |
| advisor12 | hybrid_rrf | 12 | 91.67 | 91.67 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.766 | n/a |
| advisor12 | hybrid_rerank | 12 | 100.0 | 100.0 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.849 | n/a |
| paraphrase12 | dense | 12 | 41.67 | 41.67 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.841 | 0.821 |
| paraphrase12 | BM25 | 12 | 58.33 | 50.00 | −8.33 | [−25.00,+0.00] | 0/1 | 1.0 | 1.0 | 0.723 | 0.650 |
| paraphrase12 | hybrid_rrf | 12 | 66.67 | 50.00 | −16.67 | [−41.67,+0.00] | 0/2 | 0.5 | 1.0 | 0.794 | 0.716 |
| paraphrase12 | hybrid_rerank | 12 | 75.00 | 75.00 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.718 | 0.716 |
| multi21 | dense | 21 | 0.00 | 0.00 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.830 | 0.821 |
| multi21 | BM25 | 21 | 66.67 | 57.14 | −9.52 | [−23.81,+0.00] | 0/2 | 0.5 | 1.0 | 0.783 | 0.770 |
| multi21 | hybrid_rrf | 21 | 19.05 | 9.52 | −9.52 | [−23.81,+0.00] | 0/2 | 0.5 | 1.0 | 0.794 | 0.794 |
| multi21 | hybrid_rerank | 21 | 0.00 | 0.00 | 0.00 | [+0.00,+0.00] | 0/0 | 1.0 | 1.0 | 0.780 | 0.794 |


- multi21 hybrid_rerank `required_unit_recall@5`：77=40.48%，154=38.10%（diff −2.38pp，CI [−7.14,+0.00]）；`all_required_units@50` 77=80.95%，154=76.19%。
- 配对统计：**所有 set/method 的 95% CI 都含 0 或为 0，McNemar p≥0.5，BH q=1.0**；没有显著变化。方向上有小幅下降（BM25/RRF 在 paraphrase12 与 multi21 上 8–17pp，n=12/21），但 CI 宽，不能称“退化”或“稳健”。
- 候选池：paraphrase12/multi21 的 top50 overlap 约 0.65–0.82（说明 candidate pool 确实变了）；top5 overlap 约 0.72–0.91；因此“同 qrels”不等于“同候选池”。

## 3. 结论与禁止说法（按顾问）

- 允许结论：在这组 **quote-filtered、≤50KB、77→154 文档、chunk 池 +16.3%** 的探索性臂中，4 个 query 集的配对点估计未见大幅下降；但 CI 宽、n 小（12–28）、新 doc 大幅短于旧 doc（新增 chunks/doc 中位 15 vs 旧 95 均值），且 orig28/advisor12 的 top50 overlap n/a。**这只是粗略 distractor 负控制，不能外推到 chunk 翻倍、长文档 distractor 或无偏全量语料。**
- 禁止说法：“语料翻倍后性能不变/稳健”；“无显著差异 = 等价”（无预注册 equivalence margin）；“无 rank flips = 无效应”；“BM25/rerank 不受影响”；“same qrels” 但未验证证据不变量（本轮已验）。
- 按顾问停止条件：本臂 CI 跨 ±10pp 且 n 小，判 **inconclusive**；不应直接继续扩到 154→308；若要真正测 distractor 扩展，另立预注册 chunk-matched 臂（按 chunk 数分层，目标 chunk 增量 ~+100%）并设 equivalence margin。

## 4. 定义/充要条件复核（本轮）

- distractor-only 的充分性：仅 exact quote substring 过滤是**必要不充分**；本轮已验证 54 quotes 在新增 chunk 中 0 命中，但未做语义改写/近重复（MinHash）审计；故称 `quote-filtered distractor-only`，不称严格语义 distractor。
- `same qrels` 真正含义：证据锚点（旧 chunk id/text/embedding、acceptable_chunks）不变；BM25 统计/candidate pool 必然重算，已分别报告 overlap；不能把 qrels 不变当索引/排名不变。
- 50KB cap 是 bytes 上限（对顶层 `.md` 文件的 `stat().st_size`），排除 39 个 >50KB 文档；证据 include 60 当前顶层文档、2 个 quote-containing、923 候选、抽 77。
- 统计单元：paired Δ 按 query 配对；n=12/21/28；没有把 unit 当独立 n；bootstrap 在 query 层。

## 5. 产物

- `advisor_prompt_rag_corpus154.md` / `advisor_reply_rag_corpus154.md`
- `validate_distractor_selection.py` / `distractor_docs_154.txt` / `distractor_docs_154_meta.json` / `distractor_selection_validation.json`
- `build_expanded154.py` / `rag_expanded154_bge_v2.db` / `corpus_stats_expanded154_bge_v2.json`
- `verify_corpus154.py` / `corpus154_verification.json`
- `results_154_orig28_mmarco.json` / `results_154_advisor12_mmarco.json` / `results_154_paraphrase12_mmarco.json` / `results_154_multi21_mmarco.json`
- `eval_distractor154.py` / `distractor154_results.md/json`
