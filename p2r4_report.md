# P2R-4 检索 pilot 报告（2026-12-25）→ 描述性结果：预注册锁定基线在 final24 上覆盖很低（非 confirmatory）

> 预注册 `p2r4_prereg.md`；顾问 `advisor_reply_p2r4.md`；查询 `p2r3_final24.json`（P2R-3 过滤后 24 clean query/48 required units；48 unique docs，与旧 P2R-2 pilot 文档重叠 11/48）；语料 `rag_p2_arxiv_bge.db` 330 docs/1524 chunks（英文摘要；query 中文）。
> **性质：post-filter feasibility bank 上的一次性探索性检索 pilot；非 confirmatory；不代表总体 query 分布；不验证 P2R-3 原始构念效度；不翻案 P2R-2 Stop。**

## 1. 预注册锁定配置（仅跑一次；未调参）
- Dense：`models/bge-small-zh-v1.5`，query prefix `为这个句子生成表示以用于检索相关文章：`（同 P1）；CUDA；B=50。
- BM25：jieba k1=1.5,b=0.75（中文 query vs 英文摘要，仅作 locked legacy diagnostic）。
- RRF：k=60（dense+BM25 top50 →50）。
- Hybrid+Rerank：RRF top50 → `models/bge-reranker-base` CrossEncoder（原 query 文本+chunk text，CUDA）→ top50。
- **Audit timing（诚实披露）**：worker5 的 metric audit 在本脚本运行之后才返回；其核心检查（gold mapping、assets、metric logic）与运行结果一致，主要补了报告口径（BM25 heading conflict、空 BM25/candidate 长度、跨 pilot doc/quote 重合、恒真项、CI 措辞）；未据此重跑/调参，结果保持一次运行原样；下列补充诊断均从已保存 JSON 派生（`p2r3_retrieval_diagnostics.json`）。
- Gold unit 复核：脚本重算 acceptable chunks 与 validation acc1/acc2 **0 mismatch**；无缺失 unit。Worker6 独立复核（`worker_p2r4_gold_check.md`）：24/24 queries、48/48 units 全部通过；48 slots=48 distinct docs（reuse 0）；quote outside occurrences 0；title-only 0；acc 0-based 与 DB id-1 一致；5 个非阻断异常（RP16 masked_spans 集合顺序 hash 依赖；RP05 title-embedded chunk；RP19/RP27 quote 跨 overlap 两 chunk 均接受；3 个非 final24 文档 corpus header 残留；comment vs code 的 25% cap 注释）均不影响 gold binding/clean。
- 运行用 Python 3.11（默认 python3.14 无 jieba/sentence_transformers/torch）。

## 2. 结果（exact 24-query mean；%）
| method | all_required_units@5;B=50 | all@10 | unit_recall_micro@5 | unit_recall_macro@5 | any_unit@5 | doc_represented@5 | candidate_all_units@50 | candidate_unit_recall_micro@50 | candidate_any_unit@50 | candidate_doc_represented@50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dense | 4.17 | 4.17 | 18.75 | 18.75 | 33.33 | 12.50 | 16.67 | 37.50 | 58.33 | 45.83 |
| bm25 | 4.17 | 8.33 | 10.42 | 10.42 | 16.67 | 16.67 | 8.33 | 14.58 | 20.83 | 16.67 |
| hybrid_rrf | 8.33 | 12.50 | 20.83 | 20.83 | 33.33 | 12.50 | 16.67 | 39.58 | 62.50 | 45.83 |
| hybrid_rerank | 4.17 | 12.50 | 27.08 | 27.08 | 50.00 | 33.33 | 16.67 | 39.58 | 62.50 | 45.83 |

- Exact counts：all_required_units@5 = dense **1/24**、BM25 **1/24**、RRF **2/24**、hybrid_rerank **1/24**；all@10 = 1/24、2/24、3/24、3/24；candidate_all@50 = 4/24、2/24、4/24、4/24；any_unit@5 = 8/24、4/24、8/24、12/24；doc_represented@5 = 3/24、4/24、3/24、8/24。描述性 Wilson 95%（仅描述、非推断）：all@5 dense 0.7–20.2%、RRF 2.3–25.8%。
- `n=24` queries / 48 units；unit_recall micro=macro（每条 m=2 且无缺失）。`doc_represented` 必要非充分。units_missing_by_50：dense 30/48、BM25 41/48、RRF/rerank 29/48；candidate-covered but rank>5：dense 9、BM25 2、RRF 9、rerank 6（其中 rerank 6 个 unit 属排名/截断损失；29 个属 candidate miss；19 个 top5 covered）。
- **BM25 实测与 RRF 退化**：17/24 query 为纯中文（无 ASCII alnum），BM25 空列表（非空仅 7/24；top50 长度 min 0/max 50）；RRF 在 17/24 上与 dense top50 完全相同（仅 7 条受 BM25 影响）→ BM25 不能作通用词法/跨语言基线，RRF 结果不是独立混合优势证据。
- 逐条（hybrid_rerank）：top5 all 仅 RP05=1；candidate@50 all=1 的 4 条为 RP05/RP09/RP14/RP34（其中 RP09/RP14/RP34 在 top5 未同时覆盖：unit first ranks [8,4]/[1,42]/[3,6] → candidate 阶段已有但 top5 排序未保住；其余 20 条 candidate 阶段就没有两个 unit 全覆盖）。详细 `p2r3_retrieval_results.json` / `p2r3_retrieval_report.md`。
- 解释边界：BM25(jieba) 中文 query 对英文摘要几乎不匹配（17/24 空列表；41/48 unit 未进 top50）是 locked legacy diagnostic，不据此说 BM25 弱/稠密优/RRF 有效；Dense/Hybrid+Rerank 的候选覆盖也只有 39.58% unit recall@50，与 cross-lingual 配置（中文查询/英文摘要+BGE-small-zh-v1.5；query instruction）和 quote-anchor 粒度有关；**不是 RAG 无效/模型无效证据**，也不把 candidate vs ranking 的差作因果机制归因。
- 依赖/重合（worker5 实测）：final24 内 48 docs 互异；48 units 嵌套 24 queries、5 author batches（final24 分 7/4/4/7/2）、13 topic batches、8 semantic audit batches——不当独立观测。与旧 P2R-2 pilot：doc 11/48（8/24 queries 受影响，RP18/19/34 双 doc 均重叠）、pair 0/24、normalized query 0、quote exact 3/48（RP08/q2=PP01/q2、RP20/q1=PP13/q2、RP34/q1=PP19/q1）、substring 6/48；只能称 pair-level held-out，不是 fresh docs/quotes。RP26 保留 `multi_interrogative_suspect` flag，不事后删除；`p2r3_pilot_validation.json` 的 `semantic_audit="pending"` 是过期字段，审计 provenance 用 `p2r3_semantic_audit_results.json`。
- 口径核查（设计文档已查；记忆库已查）：`run_eval.py:1-2` 明确该脚本是 dense vs BM25 vs hybrid vs rerank 小实验；`build_arxiv_public_corpus.py:62` 记录语料用 `bge-small-zh-v1.5` 编码；`p2r4_prereg.md:12` 已把 BM25 标为 locked legacy diagnostic。记忆库检索仅见通用 BM25/校准条目（`work-style-instrument-calibration-first.md`），无把本语料中文 query/英文摘要 BM25 无匹配判为代码故障的既有结论。因此本报告将其记为**已预注册的配置限制**，不是实现缺陷断言。
- 定义口径提示（worker5）：`definitions_spec.md` §2 说 BM25 索引含 heading；P1 `run_eval.py` 与本脚本均只用 chunk `text`（P1-faithful），本报告按 **text-only locked legacy diagnostic** 记，并标注与 spec 措辞不一致，不改写历史；后续若改 heading-included 须作为新配置。

## 3. 定义/充要条件与局限
- `all_required_units@5` 只表示两 quote-anchor chunks 均进 top5；**不是 answer correctness / semantic sufficiency**；也不是普遍必要条件；quote 只是 synthetic anchor。
- `doc_represented@5` 必要非充分；acceptable multi-chunk 已按任一命中计 unit hit（validation acc 多 chunk 已用）。
- n=24 小；只报 exact 描述性均值 + 逐条；未报显著性/未外推；final24 是 P2R-3 过滤后子集（post-filter bank），存在选择偏倚；不能代表 P2R 构念总体。
- BM25 与 RRF 的解释受跨语言词法失效污染；dense/rerank 的解释受预注册锁定的 BGE-small-zh-v1.5/query instruction 配置限制；本轮不换模型/不翻译 query/不调权重。

## 4. 可以/不能说的话
- 能说：在这 24 条过滤后 clean query 上，预注册锁定 P1 检索基线几乎无法在 top5 同时覆盖两个 required units（dense/rerank all@5 4.17%，BM25 4.17%，RRF 8.33%）；候选 top50 的 all=16.67%；主要限制在候选覆盖（29-30/48 units 未进 top50）与少量排序损失（RP09/RP14/RP34）；这是探索性描述。
- 不能说：P2R-4 验证 P2R-3 构念；final24 代表总体；BM25 弱证明 dense 好；all@5=1 等于答对/语义充分；doc_represented 足够；n=24 是 confirmatory；可外推 560；P2R-2 Stop 翻案；不能把低分归因为模型能力/RAG 无效（配置/跨语言/锚点粒度混淆未解）。

## 5. 下一步建议（新预注册，不在 final24 上调参）
- 若继续检索线：先明确构造缺陷——中文 query/英文摘要 + BGE-small-zh-v1.5（Chinese model）是否适合 P2 语料；另立新预注册比较预置的跨语言配置（如 multilingual embedding / 固定 query 翻译）或构造语言一致的 query；不能在 final24 上挑模型。
- 若继续 P2 confirmatory：需要扩 corpus（330-doc/1028 候选池不足 560/480），并先解决语言/检索配置与 answer-level 评测；当前 only 24 final clean 仅 feasibility bank。
- 保持：不改阈值/不补样/不重选；所有新配置新 seed 新预注册。

## 6. 文件
`p2r4_prereg.md`, `advisor_reply_p2r4.md`, `eval_p2r3_retrieval.py`, `p2r3_retrieval_results.json`, `p2r3_retrieval_report.md`, worker files `worker_p2r4_*`（若完成）。
