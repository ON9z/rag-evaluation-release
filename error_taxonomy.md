# 失败归因：q02 / q16 / q28 与候选审计

对象：`rag_500_bge.db`（500 字 chunk，BGE-small，BM25+RRF top50）。审计脚本：`round2_diag.py`，原始输出 `round2_candidate_audit.json`。

## 总体

- gold chunk（gold_doc 内含 reference_keyword 的 chunk）在 hybrid RRF top50 中：**27 / 28**（96.4%）。
- 唯一不在 top50 的：**q26** → 属于 **candidate miss**，换 reranker 无法修。
- q02 / q16 / q28 的 gold chunk **都在 top50 里**，属于候选已召回、但 top-5 选择错 → **rerank miss / section 混淆**，不是“检索完全失败”。

## 逐条

### q02：FinAgent 只读网关的程序化 API 用什么鉴权？
- 查询 / gold：`finagent/docs/beta-guide.md`，keyword `Bearer key`；gold chunk id 4414（`## 入口`，370 chars）。
- 候选名次：BM25 **1**，dense 未进 50，hybrid **11**。
- 现象：gold chunk 在候选里；mmarco 重排后 top5 是错误 section；BGE reranker 后进入 top5（原始集 miss 从 [q02,q16,q28] 变为 [q16]）。
- 归类：**rerank miss（section 混淆）**，不是 candidate miss，不是 chunk 切断（gold chunk 完整含答案）。

### q16：LLM 多智能体商品期货 Alpha 研究有哪七个角色？
- 查询 / gold：`futures_thesis/thesis_paper.md`，keyword `七个角色`；gold chunk id 5735（`### 4.1 七个角色`，376 chars，含 7 行角色表）。
- 候选名次：BM25 **11**，dense **13**，hybrid **8**。
- 现象：mmarco 和 BGE reranker 都没把它送进 top5（两个 reranker 的剩余 miss 都含 q16）。
- 归类：**候选已召回 + rerank miss**；不是 candidate miss，不是 chunk 切断。可能是 reranker 被摘要/结论类 chunks 的高词频“7 角色”抢走；需要更大模型或 section-aware 特征，暂不靠改 28 条调参。

### q28：FinAgent 对标里多 Agent 有多少角色？
- 查询 / gold：`finagent/docs/benchmark-20261209.md`，keyword `15 角色`；gold chunk id 4424（499 chars，含表格行 `/agents 15 角色、shadow`）。
- 候选名次：BM25 **12**，dense 未进 50，hybrid **25**。
- 现象：gold doc 进 top5（但 top5 的 chunk 来自 thesis 的章节）；mmarco 未把 4424 选进 top5；BGE reranker 后修正（原始/改写两组都修好）。
- 归类：**rerank miss / section 混淆**。同时注意 query 里“对标”是弱提示，若 query 不含“对标”，可能被读成“FinAgent 多 Agent 系统有多少角色” → 扩样时重写清楚或给多 gold。

### q26（对照，不是 rerank 问题）
- 查询 / gold：`llm-lifecycle-marathon-20261028.md`，keyword `16 面`；gold chunks 4725/4752/4767。
- 候选名次：dense / BM25 / hybrid top50 均无 gold chunk。
- 归类：**candidate miss**；需要改查询/切开方式/检索器，换 reranker 不解决。

## 结论

- 这 3 个 miss 中，q02/q28 确实与 reranker 选择有关；q16 两个 reranker 都没修好；q26 根本不是 reranker 能修的。
- 只根据 q02/q16/q28 三个 miss 去推“换 BGE reranker”会有偏；必须看全体 28 条 + 改写 28 条。
- 下一步扩样时必须把“gold chunk 是否在 top50（oracle@5 上限）”和“rerank miss”分开报。
