# 多证据 AND 集扩到 21 条 + BGE vs mmarco 复核

日期：2026-12-24。依据用户“随时可以扩”和 `advisor_reply_rag_expand_next.md` 的 B 路线（先把 AND 层扩起来再考虑扩 corpus）。全部 query 为 advisor LLM synthetic `human_certified=false`，非人类盲测。

## 1. 过程

- **一次思考**：multi8 只有 8 条，all_required_units@5 的 CI 很宽；上一轮 single12 改写说明词面重合抬高天花板，但 AND 层样本仍不足。
- **查资料**：检索 paired binary/McNemar 功效：检验功效取决于 discordant pairs，不能只看总 n（Lennox & Sherman 2009；Royston et al. 2006）；已记 `research_notes.md`。
- **二次思考**：在 77 篇里排除前两轮用过的 28 个文档后，剩 26 个可用文档（`sample_for_advisor_multi2.py` 检查），最多再抽 13 对来自不同文档的 A/B，使 AND 集从 8 扩到 **21 条 / 42 个必需 unit**。
- **问顾问**：`advisor_prompt_rag_multi2_queries.md` 要求顾问写自然、自包含的双源并列问，明确禁止 Q01_A 等段标签；`advisor_reply_rag_multi2_queries.md` 返回 13 条。
- **三次思考**：`parse_multi2.py` 校验 13/13 全通过（A/B quote 均 exact；quote 长度 A 24–100、B 44–94；query-双源最大连续公共子串 4–15；无段标签）并合并成 `queries_multi21.jsonl` / `queries_multi21_annotated.jsonl`；`evidence_units.jsonl` 更新为 **54 units**（12 single + 42 multi；53 exact +1 whitespace_stripped）。随后在 77 篇 v2 同配置评测 mmarco，并用完全相同 first-stage top-50 候选池加测 BGE-reranker-base。

## 2. 结果（77 篇 v2，n=21 AND）

| method | n | required_unit_recall@5 | all_required_units@5 | any_unit@5 | required_unit_recall@50 | all_required_units@50 | doc_coverage@50 | top5_unique_docs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dense | 21 | 16.67% | 0.00% | 33.33% | 35.71% | 14.29% | 33.33% | 3.38 |
| BM25 | 21 | 80.95% | **66.67%** | 95.24% | 90.48% | 80.95% | 80.95% | 3.95 |
| hybrid_rrf | 21 | 50.00% | 19.05% | 80.95% | 90.48% | 80.95% | 90.48% | 3.62 |
| hybrid_rerank(mmarco) | 21 | 40.48% | 0.00% | 80.95% | 90.48% | 80.95% | 90.48% | 3.33 |
| hybrid_rerank(BGE-reranker-base) | 21 | **83.33%** | **71.43%** | 95.24% | 90.48% | 80.95% | 90.48% | 3.57 |

- **mmarco 关键问题**：top-50 候选池能覆盖全部必需 unit 的 query 有 80.95%（17/21），但 rerank top-5 后 all-completeness 降到 **0%**；BM25 的 top-5 仍有 66.67%。这说明 mmarco rerank 在并列双源 query 上把双侧证据重排成单侧/丢失（不是候选缺失）。
- **BGE vs mmarco（同 first-stage top50，仅换 reranker）**：`all_required_units@5` 71.43% vs 0%（差 **+71.43pp**，95% CI [+52.38,+90.48]，15 gains / 0 losses，McNemar p=.0001）；`required_unit_recall@5` 83.33% vs 40.48%（差 +42.86pp，bootstrap CI [+35.71,+50.00]）；两者 `topp50` all-completeness 均 80.95%，差异来自 top-5 排序保留。
- **BGE vs BM25**：all-completeness 71.43% vs 66.67%（+4.76pp，CI [−9.52,+19.05]，p=1.0，不显著）；BGE 与 BM25 在这个 synthetic AND 集上同量级。
- **mmarco vs hybrid_rrf**：all-completeness −19.05pp（CI [−38.10,−4.76]，p=.125，BH q=.125）；BM25 vs dense +66.67pp（p=.0001，BH q=.0004）。n=21，仍为小样本；多个比较未预注册，`q_BH` 仅参考。
- 与 55/77 原有单证据集结论的张力：单证据 orig28 上 mmarco 85.71 高于 BM25 75.00（n=28，不显著）；但在 AND 多证据 synthetic 集上 mmarco 显著低于 BM25/BGE（同一配置）。两者任务类型不同，**不能合并成总体结论**。

## 3. 严格限制

- 21 条仍是 advisor LLM synthetic、并列双问、**非 multi-hop 推理链**；`human_certified=false`，非人类盲测/无 human κ。
- 21 条来自 26 个文档、每条 2 个 quote；query 与源最大公共子串最高 15（Q 层存在个别词面重合）；未做 query 分布代表性。
- BGE rerank 显著优势发生在 **mmarco 已崩到 0% 的 synthetic AND 层**；不能直接外推到真实用户 query 或单证据任务；BGE vs BM25 仍无差异。
- 没有 generator/answer judge：不知道 top5 同时含双证据时生成答案是否更正确；不报 answer accuracy / faithfulness / abstention。
- 仍不能跨层 pool 成总分；没有扩 corpus（77→154）；下一步若要扩 corpus，应先按 `advisor_reply_rag_expand_next.md` 做 distractor-only paired 77 vs 154，且固定 qrels/query 只报 paired Δ。

## 4. 产物

- `advisor_prompt_rag_multi2_queries.md` / `advisor_reply_rag_multi2_queries.md` / `advisor_multi2_sources.json`
- `queries_multi21.jsonl` / `queries_multi21_annotated.jsonl` / `multi2_validation.json`
- `results_multi21_mmarco.json/.md` / `results_multi21_bgererank.json/.md`
- `multi21_results.md/json` / `multi21_bgeresults.md/json` / `multi_synth_results.md/json`（multi8 旧表，已订正 top50）
- `evidence_units.jsonl`（54 units）/ `evidence_units_eval.md`
- 新增 `parse_multi2.py` / `sample_for_advisor_multi2.py`
