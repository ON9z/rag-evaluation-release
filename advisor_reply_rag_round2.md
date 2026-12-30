# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-23

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请审下面这个 round-2 计划，指出错误、被 3 个 miss 牵着走的风险、公平性问题、遗漏因素。
> 
> 当前：
> - 500 字 chunk + BGE-small-zh-v1.5 + BM25 top50 + RRF top50 + mmarco rerank top50（CPU）。
> - 28 原始查询：hybrid+rerank doc_hit@5 96.43%、chunk_hit@5 85.71%、evidence@5 89.29%、MRR 0.820。
> - 28 改写查询（同事实）：doc_hit@5 96.43%、evidence@5 89.29%、MRR 0.841。
> - 3 个稳定 miss（原始查询）：q02（gold doc rank 2，但 top5 选错 section）、q16（gold chunk 在 BM25 rank 10 / dense rank 12，rerank 后没进 top5）、q28（gold doc rank 5，但 top5 是 thesis 的 chunks，不是 benchmark 目标 chunk）。
> - 当前 reranker = `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`；计划只换成 `BAAI/bge-reranker-base`，其余固定（同一批候选 top50、同一 chunk、同一 queries），先看 28 原始，再看 28 改写。
> - 决策规则：若两组都不优则停止；小幅且 CI 重叠写未分辨；明显改善才冻结；下一步不再在 28 条上调参，转向扩样。
> 
> 请回答：
> 1) 这个 R1 是不是被 3 个 miss 牵着走？BGE vs mmarco 是否公平（语言、参数、max_length、训练数据）？
> 2) 还漏了什么关键因素会让这个比较无效？（候选 ID 是否相同、token 截断、query 前缀、模型加载/延迟、rerank score 分布、chunk 长度、标题/表格等）
> 3) 如果只能做这一个 reranker 实验，是否值得？还是应该直接扩样？如果要做，怎么设计才算干净？
> 4) 决策规则有什么问题？小幅提升、CI 重叠、两组都优/一优一平该怎么办？
> 5) 失败归因里 q02/q16/q28 这种“gold doc 进 top5 但 chunk 不对”的情况，应该怎么归类、下一步该改 chunk 还是 reranker？

---

## 顾问答复

**结论：这个 R1 计划是高风险“被 3 个 miss 牵着走”的实验，只能算 pilot，不足以冻结模型。** BGE vs mmarco 作为“现成部署 A/B”可以做，但不是受控消融；最大遗漏不是 reranker 本身，而是 **gold chunk 是否真在 RRF top50、截断是否把证据切掉、q28 是否标签/章节歧义、以及 28 条是否被重复用作选模和评估**。

### 1) 是否被 3 个 miss 牵着走；BGE vs mmarco 是否公平

- **是，风险很高。** 当前 `chunk_hit@5=85.71%=24/28`，其实有 **4 个 chunk miss**；`evidence@5=89.29%=25/28` 是 3 个 miss；`doc_hit@5=96.43%=27/28` 是 1 个 miss。q02/q16/q28 只是 3 个稳定 miss，不能代表全部 chunk miss。用这 3 条触发换 reranker，再用同一 28 条判断是否冻结，等于把“发现 miss 的集合”又当测试集，存在选择偏差/测试集泄漏。
- q16 更像是 **candidate 内 rerank 失败**：gold chunk BM25 rank10/dense rank12，若在 RRF top50 内但 rerank 后不进 top5，换 reranker 有可能修。
- q02/q28 更像 **section/chunk/metadata/标签问题**：gold doc 进了 top5 但选错 section，或 thesis chunks 挤掉 benchmark 目标 chunk。reranker 只有在目标 chunk 已在 top50、且输入文本能区分 section 时才可能修；否则换 reranker 无效。
- **公平性：作为部署比较基本公平；作为模型能力消融不公平。** 需要控制/报告：
  - 语言与训练数据：mmarco 是多语言 mMARCO 系；BGE reranker-base 的中英训练数据和语言覆盖不同，不能把差异只归因于“reranker 更好”。
  - 参数量/backbone：mmarco-MiniLMv2-L12-H384 与 BGE reranker-base 不是同参数量/同架构，质量差异可能来自容量；CPU 延迟也要报告。
  - `max_length`/tokenizer：名义都设 512 不代表实际可见文本相同；500 字中文 chunk + query 很可能超长，两个 tokenizer 截断位置不同。
  - 输入格式/query prefix：BGE-small 检索阶段的 query instruction 不要误加到 reranker query；BGE reranker 和 mmarco 各自按模型卡格式输入，并记录实际 query string。
  - 只有做到同一候选 ID、同一文本、同一 query、同一 max_length/截断策略、同一 CPU 线程/batch、eval/no dropout、固定 revision，才是“部署 A/B 公平”；否则只是混杂比较。

### 2) 还漏了什么关键因素

必须补这些审计，否则比较可能无效：

1. **候选 ID 是否逐条相同**：导出每个 query 的 RRF top50 chunk ID、文本、doc/section、原始 BM25/dense/RRF rank；两个 reranker 必须吃完全相同的 50 个 ID。不是“都是 top50”就够了。
2. **gold chunk/evidence 是否在 RRF top50**：算 `gold chunk recall@50` 和“完美 reranker 的 oracle@5”。若 q02/q28 的 gold chunk 不在 top50，reranker 实验对它们不可能有效；若 q16 在 top50，才是 rerank 问题。
3. **token 截断**：记录每个模型下 query+chunk token 数、截断率、gold evidence 是否在截断尾部。若 BGE 截得更多/更少，比较不公平。
4. **标题/章节/表格**：chunk 是否包含 doc title、section heading、表头；q28 的 thesis vs benchmark 很可能需要 section metadata。表格 chunk 的序列化和截断也要检查。
5. **chunk 长度与边界**：500 字是否把证据切开、是否无 overlap、是否同一 doc 多个相似 chunk；q02 可能不是 reranker 排序，而是 chunk 边界/重复 section。
6. **rerank score 分布**：不能比较两个模型的原始分数绝对值；报告 top1-top5 margin、tie rate、score entropy、rank flip、gold rank 变化。跨模型分数未校准。
7. **模型加载/延迟/内存**：BGE reranker-base 在 CPU 上可能更慢；报告 p50/p95 latency、内存、batch/threads/dtype。质量小幅提升若延迟翻倍，决策不同。
8. **query 集独立性**：28 改写与 28 原始同事实，不是独立样本；应把改写按原 query 聚类，不能当 56 条独立证据。
9. **标签歧义/多 gold**：q28 要确认 thesis chunk 是否也相关；若 query 没明确“benchmark”，可能是标签问题，不是 reranker 问题。
10. **指标定义**：MRR@?、evidence@5 是 any evidence 还是 all evidence、多 chunk 证据怎么算；doc_hit 已接近天花板，不应作为主指标。

### 3) 只做这一个 reranker 实验是否值得？还是直接扩样？

**如果只能做一个实验，我优先建议先做“候选/截断/标签审计 + 扩样”，而不是直接换 reranker。** 因为 q02/q28 很可能不是 reranker 能修的；若 gold chunk 不在 top50 或证据被切开，换 BGE 只是浪费一次实验。

只有在以下条件成立时，reranker swap 才值得作为 pilot：
- q16 类“gold 在 top50 但 rerank 后 >5”的失败占主导；
- q02/q28 的 gold chunk 确实在 top50；
- 截断没有系统性吃掉 gold evidence；
- 有独立 held-out 查询或至少明确只把 28 条当 dev。

**干净设计：**
- 预注册主指标（建议 `evidence@5` 或 `chunk_hit@5`；`doc_hit@5` 只作 guardrail，MRR 次要）。
- 冻结 query、标签、RRF top50 候选 ID/文本；两模型逐条 assert 候选集合相同。
- 同一 `max_length` 和截断策略，保留完整 query；记录 token 数和 gold evidence 截断标志。按模型卡决定是否加 prefix。
- 固定 revision、CPU 线程、batch、dtype、eval/no dropout。
- 输出每 query 的 top5、gold rank、score margin；做配对差值：hit 用 exact McNemar，MRR/连续指标用 paired bootstrap，改写按原 query 聚类。
- 分层报告：gold 是否在 top50、是否 q16 型 rerank miss、是否 q02/q28 型 section 混淆、chunk 长度/表格/标题。
- 若没有独立 held-out，只能写“pilot candidate”，不能 freeze；下一步扩独立原始查询，而不是同事实改写。

### 4) 决策规则的问题

- **“两组都不优则停止”**：停止在 28 条上调参可以；但不能据此拒绝模型或停止研究。N=28 功效很低，1 个 hit 变化就是 3.57pp，没检出差异≠没差异。
- **“CI 重叠写未分辨”方法不对**：两个边际 CI 重叠不代表差异不显著；应看 **配对差值 Δ 的 CI 是否包含 0**。应写“未能检出差异/仍不确定”，不是“无差异”。
- **“明显改善才冻结”没有操作定义**：需预注册主指标、最小实际差异、guardrail（doc_hit 不降、延迟可接受、非 miss 查询不退化）。而且不能在用于选模的 28 条上冻结。
- **两优/一优一平处理**：
  - 两优：只能算 pilot 通过，进入 held-out/扩样；仍不能直接 freeze。
  - 一优一平：若“优”的是原始主指标，且改写组非劣（差值 CI 下限高于 -margin），可进入扩样；若只有改写优、原始平，不采纳。
  - 一优一劣：拒绝或明确 tradeoff；检查是否只救了 q02/q16/q28 却伤了非 miss 查询。
  - 两平：未分辨，扩样，不是停止。
  - 两劣：拒绝。
- 还要看 **per-query wins/losses**，不能只看均值；若提升只来自 3 个 miss，不能外推。

### 5) q02/q16/q28 的归因

不要统一叫“gold doc 进 top5 但 chunk 不对”。应分阶段归类：

1. **标签/query 歧义**：q28 的 thesis chunk 是否也相关？若 query 未明确 benchmark，先重标。
2. **chunk 边界/证据切开**：没有任何 chunk 完整包含 evidence，或证据跨 chunk。
3. **候选 miss**：gold chunk 不在 RRF top50 → 不是 reranker，改 chunk/检索。
4. **rerank miss**：gold chunk 在 top50，但 rerank 后 rank>5 → reranker 问题，q16 若在 top50 属此类。
5. **section/metadata 混淆**：gold doc 对、chunk 错，且是 thesis vs benchmark 这种同 doc 多 section → 优先加 title/section heading 到 chunk、做 metadata-aware chunk/检索；reranker 只有在能看到 section 文本时才可能修。
6. **doc retrieval miss**：gold doc 不在 top5，另算。

**下一步：先算 q02/q16/q28 的 gold chunk 是否在 RRF top50，并检查 evidence 是否被 chunk 切开、q28 标签是否唯一。**  
- q16：若在 top50，归“rerank miss”，可做 reranker 实验。  
- q02：若在 top50，归 rerank/section 混淆；若不在，归 chunk/candidate miss。  
- q28：更像 section/metadata 或标签歧义；若 benchmark chunk 不在 top50，改 chunk/metadata，不是换 reranker。  

不要同时改 chunk 和 reranker；先隔离阶段，再决定。
