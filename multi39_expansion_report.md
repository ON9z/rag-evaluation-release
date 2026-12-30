# 多证据 AND 集扩到 39 条 + BGE vs mmarco（n=39）

日期：2026-12-24。依据 `advisor_reply_rag_expand_next.md` 的 D 路线门槛（AND 层扩到 ~40 再比较 reranker）与用户“继续下一步”。全部 query 为 advisor LLM synthetic、`human_certified=false`，非人类盲测。

## 1. 过程

- **一次思考**：multi21 上 BGE vs mmarco 的差异极大（all_required_units@5 71.43% vs 0%），但 n=21 仍低于顾问建议的 AND 40；同时发现上一轮 chunk-matched 报告的 `equiv ±10pp` 对 discordant=0 的退化 bootstrap CI [0,0] 误判为 True（已修复为 exact 上界 `1−0.05^(1/n)`：n=12≈22.1pp、n=21≈13.3pp、n=28≈10.1pp，均>10pp ⇒ 全 False）。
- **查资料**：本轮沿用/补充 TOST 与 McNemar 功效资料（`research_notes.md`）；n=21/28 的等价检验功效低，0 flips 不能当等价。
- **二次思考**：在 77 篇里，排除前三轮已用掉的 chunk 后，只有 37 个文档还有干净 fresh chunk；因此最多再组 18 对（36 个文档，全部为复用文档的新 chunk），使 AND 集从 21 扩到 **39 条 / 78 个必需 unit**（未能到 40：可用 fresh 文档数限制；且 36 个文档 slot 均为复用文档的**不同 chunk**，这是重用限制）。
- **问顾问**：`advisor_prompt_rag_multi3_queries.md` 要求顾问写自然、自包含、无段标签的双源并列问；`advisor_reply_rag_multi3_queries.md` 返回 18 条，顾问先给出 3 条风险提示（技术缩写/引文长度/桥接自然）。
- **三次思考**：`parse_multi3.py` 校验 18/18 exact 通过（A/B 均 exact；quote 长度 A 41–149、B 26–122，个别超提示 120 但校验保留；query-两源最大连续公共子串 2–12；无标签），合并 multi21 得 `queries_multi39.jsonl` / `queries_multi39_annotated.jsonl`；`evidence_units.jsonl` 更新为 **90 units**（12 single + 78 multi；89 exact + 1 whitespace_stripped）。随后同配置（77 篇 v2、mmarco pipeline）评测，并用完全相同 first-stage top-50 候选池加测 BGE-reranker-base。

## 2. 结果（77 篇 v2，AND n=39）

| method | n | required_unit_recall@5 | all_required_units@5 | any_unit@5 | required_unit_recall@50 | all_required_units@50 | top5_unique_docs |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 39 | 21.79% | 2.56% | 41.03% | 46.15% | 17.95% | 3.26 |
| BM25 | 39 | 80.77% | **64.10%** | 97.44% | 92.31% | 84.62% | 3.62 |
| hybrid_rrf | 39 | 58.97% | 28.21% | 89.74% | 91.03% | 82.05% | 3.46 |
| hybrid_rerank(mmarco) | 39 | 47.44% | 5.13% | 89.74% | 91.03% | 82.05% | 3.13 |
| hybrid_rerank(BGE-reranker-base) | 39 | **84.62%** | **71.79%** | 97.44% | 91.03% | 82.05% | 3.38 |

- BM25 vs mmarco all-completeness 64.10% vs 5.13%（−58.97pp，CI [−74.36,−41.03]，p<1e-4）；hybrid_rrf vs mmarco 28.21% vs 5.13%（−23.08pp，CI [−38.46,−7.69]，p=.0117，BH q=.0117）；dense 仅 2.56%。
- **BGE vs mmarco（同 first-stage top50）**：all_required_units@5 71.79% vs 5.13%（**+66.67pp**，95% CI [+51.28,+82.05]，26 gains / 0 losses，McNemar p<1e-7）；required_unit_recall@5 84.62% vs 47.44%（+37.18pp，bootstrap CI [+30.77,+43.59]）。
- **BGE vs BM25**：all_required_units@5 71.79% vs 64.10%（+7.69pp，CI [−2.56,+20.51]，p=.375，不显著）；recall@5 84.62% vs 80.77%（+3.85pp）。BGE 与本 synthetic AND 集上的 BM25 同量级；mmarco 显著更低。
- 候选池：BM25 `all_required_units@50` 为 84.62%，RRF/mmarco/BGE 为 82.05%，dense 17.95%；mmarco 与 BGE 候选池相同（RRF top50）而 top5 all-complete 5.13% vs 71.79%，说明差异来自 reranker 的 top-5 保留行为，而非候选缺失。
- n=21（旧）→ n=39：BGE vs mmarco 方向不变、CI 更窄（+52.38→+66.67pp）；BGE vs BM25 仍不显著。

## 3. 限制与禁止说法

- 18 条新 query 的 36 个文档 slot 全部是此前用过的文档的**不同 chunk**（没有 fresh 文档）；n=39 中 21 条是旧集、18 条新增，**不能把 39 条当 39 个完全独立于旧集的事实簇**；也未按领域/难度分层。
- 仍是 advisor LLM synthetic、并列双问、非 multi-hop；`human_certified=false`；无 generator/answer judge，因此无 answer accuracy/citation/faithfulness/abstention。
- quote 长度个别超过提示 120 字符；exact 校验保留，但报告 quote 长度分布；不把 39 条外推到真实 query 分布或单证据任务。
- BGE 的优势只在 synthetic AND 集上；不能写“BGE 全面优于 mmarco/BM25”，也不据此选型到生产。
- 不能把 multi21 和 multi39 当独立重复实验做合并 n；multi39 含 multi21。

## 4. 产物

- `advisor_prompt_rag_multi3_queries.md` / `advisor_reply_rag_multi3_queries.md` / `advisor_multi3_sources.json`
- `queries_multi39.jsonl` / `queries_multi39_annotated.jsonl` / `multi3_validation.json`
- `results_multi39_mmarco.json/.md` / `results_multi39_bgererank.json/.md`
- `multi39_results.md/json` / `multi39_bgeresults.md/json`
- `evidence_units.jsonl`（90 units）
- `parse_multi3.py` / `sample_for_advisor_multi3.py`
