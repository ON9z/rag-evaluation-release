你是 RAG 实验审稿人。请严格审查「下一步：独立 held-out multi-evidence 确认实验」的设计，找定义/充要条件/功效/泄漏/对照/优先级问题。不要客套。

背景（2026-12-24，77 篇私有文档 v2_77=7317 chunks；所有 query 为 advisor-authored synthetic，非人类盲测）：
1) 现有最强 baseline：BGE-small-zh-v1.5 (+query instruction) + BM25/RRF top-50 → BAAI/bge-reranker-base top5。multi39（39 条并列双问，78 个 required quote units）上 `all_required_units@5`=28/39=71.79%，unit recall=66/78=84.62%，distinct-source all=71.79%；同 top50 union oracle=32/39=82.05%；BGE top100 candidate matched budget=28/39。
2) 刚完成的探索性 query decomposition（`decomp_report.md`）：
   - WorkBuddy MiniMax-M4 仅看 query 分解为最多 2 个原子子问题；multi39 39/39、k 全为 2；每个子查询独立 BGE+BM25/RRF top50→BGE rerank top5。
   - 预注册 primary merge（round-robin S1r1,S2r1,S1r2,S2r2,S1r3；去重；不足用 baseline top5 补）→ 32/39=82.05%，recall 69/78=88.46%，distinct-source 82.05%；相对 baseline +5/-1（净 +4），exact McNemar p=0.2188，bootstrap CI [0.0,23.08]pp；matched B=100 baseline 28/39；union top50 oracle 35/39=89.74%、union rerank top5 oracle 35/39=89.74%。
   - 按预注册停止条件（净 discordant<6）只能报探索性趋势，不能称显著。
   - merge loss 3 条（Q11/R03/R06）：两个 unit 已在子查询 top5 并集但 5-slot 合并未同时选入。
   - post-hoc 二级合并（union top5/top50 → 原 query BGE rerank top5）都只有 29/39=74.36%，低于 primary；提示 per-subquery query-conditioned rerank 是收益来源，候选池大小不是瓶颈；但这是事后分析。
   - sanity single24/para24：48 条分解 k={1:36,2:12}；k=1 回退原 query，k=2 子查询检索+round-robin；acceptable-chunk hit@5 逐条无变化（single24 100=100；para24 79.17=79.17）；n=24 不能证明非劣。
   - 尚缺：独立 held-out 测试、same-k paraphrase/重复查询 placebo、盲性分解忠实度审计；无 human κ；无 answer-level 新判断。
3) 外部文献核对（`research_notes.md` 第九次）：TREC RAG 2025 Glasgow：显式分解提高 aspect coverage 但平均检索次数 9.71 vs 3.82/query，答案常遗漏 vital nuggets；ChronoQA：Query Decomposition 在 multi-item Recall@10 提升明显、single-item 基本持平；M4DocBench 区分 multi-hop 与 multi-doc，不应把并列双证据叫 multi-hop。

拟议下一步（请审查/改设计，别客套）：
- 目标：对「冻结的 primary query decomposition（MiniMax-M4 + round-robin k≤2 上限）」做独立 held-out 确认，而不是继续在 multi39 上改 merge/prompt。
- 数据：从同一 77 文档 corpus 的**未使用 chunk 对**采样约 60 对新源片段（每对来自不同文档；不与 multi39/multi21 已用 quote/acceptable chunk 重叠；限制单 doc 重复；保留无答案/不可用过滤）；由 DeepSeek advisor 用与 multi39 相同的出题规则写 60 条并列双问 + 逐字 quote A/B（验证 quote exact/whitespace-stripped、quote 20–120 字、query 不照抄 quote、不出现标签、不含外部知识/不可用项剔除）；全部 query/quote/acceptable_chunks 在**任何检索或分解之前**冻结并写哈希/预注册。
- 运行（只跑一次，不调 prompt/merge）：baseline B=50；matched B=100；decomp（WorkBuddy MiniMax-M4，冻结 prompt，同样最多 2 子问题，k 可变 1–2，非法/空按失败计）；可选 same-k 安慰剂：对每条原 query 用 MiniMax-M4 生成 k 个**完整 query 改写（非原子分解）**，同预算/同 merge 跑（或重复原 query k 次？请评估哪个能分离“多查/改写”与“分解语义”）。
- 主 endpoint：held-out `all_required_units@5`（exact quote span 完整落单 chunk；同时报 `required_unit_recall@5`、`distinct_source_all@5`）；配对 exact McNemar + 按 query cluster bootstrap CI；预注册 k 分布、fallback 率、非法分解率、新增实体/约束审计。
- 功效：观测 multi39 +5/-1（净 +4/39≈10pp）；若 held-out 同效应，n≈60 才可能达到净 discordant≥6 的显著阈值。是否应按预注册功效算 n，而不是拍 60？如果 n=60 在 10pp 效应下功效仍不足，应扩大到多少或改成两阶段/序贯设计（α 消耗）？请给具体建议与停止规则。
- 定义/充要条件：held-out 是“新 item、同 corpus、同 advisor 出题分布”的 synthetic 确认集——这是否足以支持“冻结分解法优于 baseline”的确认性结论？还缺什么（独立人工/真实 query 分布/不同 author）？如何防止 quote/acceptable chunk 与旧集重叠、查询分布漂移、author 记忆泄漏？是否必须在结果前公开 frozen query 文件与 hash？
- 优先级：与 answer-level 人工校准、重跑 reranker/score-aware merge 相比，held-out 确认是否是当前最高信息量的一步？如果是，请给出最小可行版本；如果不应这样做，请给出替代实验和理由。
- 请特别回答：哪些结果可以说/不能说；primary 只冻结让 round-robin，还是还应预注册一个 score-aware merge（当前未保存子查询 rerank 分数）？same-k placebo 最小成本怎么设计？多组比较/多发 testing 如何校正？样本量/停止条件的具体数字。

请输出：结论（值得做否）、设计缺陷与修正、功效/样本量建议、必须冻结项、最小可行协议、停止与不能说的话。
