# P0 修复报告：标注 0-based、chunk 短节覆盖、v2 重跑

日期：2026-12-23。依据：`advisor_reply_rag_expand.md` 的 P0（先修标签/切块/定义），以及用户要求检查所有定义的充要条件/误命名。

## 1. 修了什么

1. **chunk id 口径统一为 0-based**
   - `run_eval.py` 将 SQLite 主键 `id` 读成 `chunks[cid-1]`，结果 `top5_ids` 是 0-based；`annotate_queries.py` 之前直接存了 DB 1-based id，导致 `top5_ids ∩ acceptable_chunks` 系统性偏低（错误结果已废弃，不进入本报告）。
   - 现在 `queries_annotated.jsonl` 同时存 `corpus`/`set` 上下文，`acceptable_chunks` 由该 corpus 的 DB 重算并统一 `cid-1`；`eval_annotations.py` 按 `(corpus,set)` 对齐。

2. **chunk 构建器短节覆盖修复**
   - 旧 `build_corpus.py`：`MIN_CHARS=80` 过滤掉所有短节；77 篇旧 DB 中 `x21` 的 45 字符短节 `# Factor near-miss report\n\nfactors=29 PASS=0` 被丢弃，导致无 acceptable chunk。
   - v2：`MIN_CHARS=10`，并跳过纯标题 chunk（否则加入 440/549 个只有标题的噪声项）；段落打包/硬切保持 100 字符 overlap（名义 500 字符，实际 chunk 10–600 字符；v2 55/77 篇 BGE token max 504，reranker token max 423，over 512 = 0）。
   - v2 55 篇：5775 → **5813 chunks**（跳过 440 纯标题）；v2 77 篇：7251 → **7317 chunks**（跳过 549 纯标题）。x21 的短节现在保留，可被标注与评估。

3. **定义口径修正**
   - `evidence_hit@k` 旧名改为 `keyword_in_topk@k`（keyword 包含代理，不是 accuracy）；新结果 JSON 用 `keyword_in_topk@k`/`keyword_in_top5`。
   - 主指标冻结为 `gold_doc_keyword_chunk_hit@5`（旧称 `evidence_span_hit@5`）= `1[top5_ids ∩ acceptable_chunks ≠ ∅]`；`acceptable_chunks` 是 keyword-anchored（gold_doc 内含 gold_keyword 的 chunk），不是标准 evidence recall，更不是 answer accuracy。
   - `doc_hit@k` 的 spec 改为与实现一致：对完整 top-50 chunk 列表按 doc_id 首次出现去重后取 doc 排名，`doc_hit@5` 不是“top-5 chunk 含 gold_doc”，也不是标准 recall。
   - `answerability` 字段现在带 `answerability_basis=keyword_span_only_not_semantic`；不再把关键词存在冒充语义可答性。

## 2. 仍不能冒称的 P0 项

- 单作者标注：**没有双人独立标注 / Cohen κ**。
- 没有语义可答性判断、不可答/拒答负查询、多证据/多跳 query 类型标注。
- 查询非盲测（作者看过文档），28 原始 + 28 改写共享事实，不是独立样本。
- overlap 消融（500 字符、overlap 0 vs 100）已完成（见 §5）；300/500/800 字符敏感性已跑（见 §4），但 800 有截断混淆。
- 无 LLM generator / answer correctness / citation / faithfulness：当前所有指标都是检索层代理。

## 3. v2 结果（`gold_doc_keyword_chunk_hit@5` 为主；旧称 evidence_span_hit@5；0-based annotation）

固定配置：500 字符 chunk（实际 10–600 字符）、BGE-small-zh-v1.5 + query 指令、BM25(k1=1.5,b=0.75) top-50、RRF(k=60) top-50、mmarco cross-encoder rerank top-50；均在同一 corpus/query set 上配对比较。

| corpus | query set | n | method | kwd_chunk_hit@5 | doc_first_occ_hit@5 | keyword_in_top5 |
|---|---|---:|---|---:|---:|---:|
| v2_55 | orig28 | 28 | dense | 53.57% | 78.57% | 67.86% |
| v2_55 | orig28 | 28 | BM25 | 75.00% | 96.43% | 75.00% |
| v2_55 | orig28 | 28 | hybrid_rrf | 64.29% | 89.29% | 71.43% |
| v2_55 | orig28 | 28 | hybrid_rerank(mmarco) | **85.71%** | 96.43% | 89.29% |
| v2_55 | paraphrase28 | 28 | dense | 42.86% | 71.43% | 53.57% |
| v2_55 | paraphrase28 | 28 | BM25 | 67.86% | 96.43% | 71.43% |
| v2_55 | paraphrase28 | 28 | hybrid_rrf | 71.43% | 89.29% | 75.00% |
| v2_55 | paraphrase28 | 28 | hybrid_rerank(mmarco) | **85.71%** | 96.43% | 89.29% |
| v2_55 | new22 | 22 | dense | 36.36% | 86.36% | 45.45% |
| v2_55 | new22 | 22 | BM25 | 77.27% | 90.91% | 81.82% |
| v2_55 | new22 | 22 | hybrid_rrf | 54.55% | 95.45% | 72.73% |
| v2_55 | new22 | 22 | hybrid_rerank(mmarco) | **86.36%** | 95.45% | 95.45% |
| v2_77 | expanded22 | 22 | dense | 54.55% | 95.45% | 59.09% |
| v2_77 | expanded22 | 22 | BM25 | 68.18% | 100.0% | 72.73% |
| v2_77 | expanded22 | 22 | hybrid_rrf | 72.73% | 100.0% | 77.27% |
| v2_77 | expanded22 | 22 | hybrid_rerank(mmarco) | **81.82%** | 100.0% | 90.91% |
| v2_77 | orig28 | 28 | dense | 53.57% | 67.86% | 67.86% |
| v2_77 | orig28 | 28 | BM25 | 71.43% | 85.71% | 75.00% |
| v2_77 | orig28 | 28 | hybrid_rrf | 60.71% | 89.29% | 71.43% |
| v2_77 | orig28 | 28 | hybrid_rerank(mmarco) | **82.14%** | 92.86% | 89.29% |

- x21 在旧 77 篇 DB 无 acceptable chunk（excluded）；v2_77 有，且 hybrid_rrf / hybrid_rerank 的 top-1 chunk 均命中 `acceptable_chunks=[6244]`。v2_77 expanded22 的 81.82% = 18/22；旧 DB 排除 x21 后是 17/21=80.95%。
- 55 篇旧 vs v2：orig28/para28/new22 的 acceptable chunk 集合只有 ID 平移、数量不变（38 个新增短 chunk 不改变 gold 集）；v2 orig28 的 span hit 逐条与旧版完全一致；v2 new22 dense span 从 31.82→36.36（1 条变化，仍 pilot）。
- `hybrid_rerank` 相对 `hybrid_rrf` 的 `gold_doc_keyword_chunk_hit@5`：v2_55 orig +21.43pp（CI [+7.14,+35.71]，McNemar p=.031，BH q=.138）、para +14.29pp（CI [0,+32.14], p=.219, q=.345）、new22 +31.82pp（CI [+9.09,+54.55], p=.039, q=.154）、v2_77 expanded22 +9.09pp（CI [-9.09,+27.27], p=.625, q=.662）、v2_77 orig28 +21.43pp（CI [+7.14,+35.71], p=.031, q=.138）。方向在所有集合一致，但所有比较为探索性、BH q 均不显著、n≈22–28、查询非盲且 orig/paraphrase 共享事实；不能声称“显著证明 rerank 最优”。完整表见 `paired_comparisons.md`（含 BH q）。
- BGE-reranker-base 的 v2 全量未重跑（旧 55 篇同 28 条：`gold_doc_keyword_chunk_hit@5` 85.71→89.29，keyword 89.29→96.43，延迟约 2.8–3×）；该对照仍见 `next_step_decision.md`，v2 只重跑了 mmarco 主配置。

## 4. Chunk size sensitivity（55 篇、orig28、mmarco、`gold_doc_keyword_chunk_hit@5`）

| method | 500% | 300% | 300−500 pp (95% CI) | 800% | 800−500 pp (95% CI) |
|---|---:|---:|---|---:|---|
| dense | 53.57% | 50.00% | −3.57 [−10.71,+0.00] | 53.57% | +0.00 [−10.71,+10.71] |
| BM25 | 75.00% | 75.00% | +0.00 [−14.29,+14.29] | 75.00% | +0.00 [0.00,0.00] |
| hybrid_rrf | 64.29% | 60.71% | −3.57 [−17.86,+10.71] | 60.71% | −3.57 [−17.86,+7.14] |
| hybrid_rerank | 85.71% | 82.14% | −3.57 [−17.86,+10.71] | 89.29% | +3.57 [+0.00,+10.71] |

- 相对 500 的差异均 ≤3.57pp；但 **300 与 800 之间 rerank 差 7.15pp（82.14 vs 89.29）**，且三档的 chunk 数/候选池/token 预算不等价（5813/10036/3959 chunks），不能概括为“所有尺寸差异≤3.57pp”。逐条会翻转（rerank 300 vs 500：2 得 3 失；800 vs 500：1 得 0 失），28 条非盲、CI 宽、McNemar p=1.0；只能说“相对 500 的聚合差异小”，不能叫严格单变量或 500 最优。
- **800 的混淆**：`rag_800_bge_v2.db` 共 3959 chunks；BGE-small token >512 有 373/3959（9.4%），mmarco token >512 有 168/3959（4.2%），因此 800 的结果混入截断效应，不能当纯 chunk-size 因果比较。300 与 500 均 0 截断（BGE max 327/504；mmarco max 287/423）。
- 完整数据见 `chunk_sensitivity.md`、`chunk_token_check.json`；overlap 消融见 §5。

## 5. Overlap ablation（500 字符，overlap 0 vs 100；mmarco pipeline）

固定 55 篇、同 query set、同 BGE-small/BM25/RRF/mmarco、`MAX_CHARS=500`、`MIN_CHARS=10`、跳过纯标题。**注意**：overlap=0 会改变 chunk 数/候选池（5813 → 5380 chunks；总字符 2,104,313 → 1,828,520），因此只是固定其他设置下的 chunking-policy 消融，**不是严格单变量**。同时修复了 `chunk_section` 在 `OVERLAP_CHARS=0` 时 `cur[-0:]` 返回整串的 bug（未修时会产生最长 6995 字符的 chunk）。

| set | method | ov100% | ov0% | ov0−ov100 pp (95% CI) | McNemar p | 唯一文档 100/0 | 重复槽位% 100/0 | gold acceptable 槽位 100/0 |
|---|---|---:|---:|---|---:|---|---|---|
| orig28 | dense | 53.57 | 53.57 | 0.00 [−10.71,+10.71] | 1.0 | 2.75/2.89 | 45.0/42.14 | 0.68/0.71 |
| orig28 | BM25 | 75.00 | 67.86 | −7.14 [−17.86,+0.00] | 0.5 | 2.57/2.57 | 48.57/48.57 | 1.00/0.93 |
| orig28 | hybrid_rrf | 64.29 | 53.57 | −10.71 [−25.00,+0.00] | 0.25 | 2.64/2.86 | 47.14/42.86 | 0.86/0.71 |
| orig28 | hybrid_rerank | 85.71 | 85.71 | 0.00 [−10.71,+10.71] | 1.0 | 2.79/2.86 | 44.29/42.86 | 1.29/1.21 |
| paraphrase28 | dense | 42.86 | 39.29 | −3.57 [−17.86,+7.14] | 1.0 | 2.61/2.79 | 47.86/44.29 | 0.54/0.46 |
| paraphrase28 | BM25 | 67.86 | 67.86 | 0.00 [−14.29,+14.29] | 1.0 | 2.86/3.00 | 42.86/40.00 | 0.89/0.86 |
| paraphrase28 | hybrid_rrf | 71.43 | 64.29 | −7.14 [−17.86,+0.00] | 0.5 | 2.64/2.71 | 47.14/45.71 | 0.93/0.86 |
| paraphrase28 | hybrid_rerank | 85.71 | 82.14 | −3.57 [−10.71,+0.00] | 1.0 | 2.61/2.71 | 47.86/45.71 | 1.18/1.11 |

- 结论：overlap 0 没有带来一致收益；rerank 在 orig28 持平、paraphrase28 低 3.57pp；BM25/RRF 在 orig28 反而更低（但 n=28、CI 宽、不显著）。top5 重复槽位 ~42–49%，unique docs ~2.6–3.0；overlap=100 的 gold acceptable 槽位略高（同一 gold 证据被多占槽）。不能据此宣称 overlap 最优；只能说在该设置下 overlap=0 无可测收益，停止继续扫 overlap 网格。
- 完整数据：`overlap_ablation.md/json`；结构/token 截断见 `chunk_token_check.json`。overlap=0 无截断（BGE-small token max 463，mmarco token max 416，over 512=0）。

## 6. 仍待完成

（见 `annotation_protocol.md`、`metric_registry.md` 与 `definitions_audit.md` §8–9；下一步先做双人标注/κ、独立盲测与 answer eval 校准，再扩样。）
