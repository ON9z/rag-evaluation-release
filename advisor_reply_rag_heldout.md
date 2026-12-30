# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请严格审查「下一步：独立 held-out multi-evidence 确认实验」的设计，找定义/充要条件/功效/泄漏/对照/优先级问题。不要客套。
> 
> 背景（2026-12-24，77 篇私有文档 v2_77=7317 chunks；所有 query 为 advisor-authored synthetic，非人类盲测）：
> 1) 现有最强 baseline：BGE-small-zh-v1.5 (+query instruction) + BM25/RRF top-50 → BAAI/bge-reranker-base top5。multi39（39 条并列双问，78 个 required quote units）上 `all_required_units@5`=28/39=71.79%，unit recall=66/78=84.62%，distinct-source all=71.79%；同 top50 union oracle=32/39=82.05%；BGE top100 candidate matched budget=28/39。
> 2) 刚完成的探索性 query decomposition（`decomp_report.md`）：
>    - WorkBuddy MiniMax-M4 仅看 query 分解为最多 2 个原子子问题；multi39 39/39、k 全为 2；每个子查询独立 BGE+BM25/RRF top50→BGE rerank top5。
>    - 预注册 primary merge（round-robin S1r1,S2r1,S1r2,S2r2,S1r3；去重；不足用 baseline top5 补）→ 32/39=82.05%，recall 69/78=88.46%，distinct-source 82.05%；相对 baseline +5/-1（净 +4），exact McNemar p=0.2188，bootstrap CI [0.0,23.08]pp；matched B=100 baseline 28/39；union top50 oracle 35/39=89.74%、union rerank top5 oracle 35/39=89.74%。
>    - 按预注册停止条件（净 discordant<6）只能报探索性趋势，不能称显著。
>    - merge loss 3 条（Q11/R03/R06）：两个 unit 已在子查询 top5 并集但 5-slot 合并未同时选入。
>    - post-hoc 二级合并（union top5/top50 → 原 query BGE rerank top5）都只有 29/39=74.36%，低于 primary；提示 per-subquery query-conditioned rerank 是收益来源，候选池大小不是瓶颈；但这是事后分析。
>    - sanity single24/para24：48 条分解 k={1:36,2:12}；k=1 回退原 query，k=2 子查询检索+round-robin；acceptable-chunk hit@5 逐条无变化（single24 100=100；para24 79.17=79.17）；n=24 不能证明非劣。
>    - 尚缺：独立 held-out 测试、same-k paraphrase/重复查询 placebo、盲性分解忠实度审计；无 human κ；无 answer-level 新判断。
> 3) 外部文献核对（`research_notes.md` 第九次）：TREC RAG 2025 Glasgow：显式分解提高 aspect coverage 但平均检索次数 9.71 vs 3.82/query，答案常遗漏 vital nuggets；ChronoQA：Query Decomposition 在 multi-item Recall@10 提升明显、single-item 基本持平；M4DocBench 区分 multi-hop 与 multi-doc，不应把并列双证据叫 multi-hop。
> 
> 拟议下一步（请审查/改设计，别客套）：
> - 目标：对「冻结的 primary query decomposition（MiniMax-M4 + round-robin k≤2 上限）」做独立 held-out 确认，而不是继续在 multi39 上改 merge/prompt。
> - 数据：从同一 77 文档 corpus 的**未使用 chunk 对**采样约 60 对新源片段（每对来自不同文档；不与 multi39/multi21 已用 quote/acceptable chunk 重叠；限制单 doc 重复；保留无答案/不可用过滤）；由 DeepSeek advisor 用与 multi39 相同的出题规则写 60 条并列双问 + 逐字 quote A/B（验证 quote exact/whitespace-stripped、quote 20–120 字、query 不照抄 quote、不出现标签、不含外部知识/不可用项剔除）；全部 query/quote/acceptable_chunks 在**任何检索或分解之前**冻结并写哈希/预注册。
> - 运行（只跑一次，不调 prompt/merge）：baseline B=50；matched B=100；decomp（WorkBuddy MiniMax-M4，冻结 prompt，同样最多 2 子问题，k 可变 1–2，非法/空按失败计）；可选 same-k 安慰剂：对每条原 query 用 MiniMax-M4 生成 k 个**完整 query 改写（非原子分解）**，同预算/同 merge 跑（或重复原 query k 次？请评估哪个能分离“多查/改写”与“分解语义”）。
> - 主 endpoint：held-out `all_required_units@5`（exact quote span 完整落单 chunk；同时报 `required_unit_recall@5`、`distinct_source_all@5`）；配对 exact McNemar + 按 query cluster bootstrap CI；预注册 k 分布、fallback 率、非法分解率、新增实体/约束审计。
> - 功效：观测 multi39 +5/-1（净 +4/39≈10pp）；若 held-out 同效应，n≈60 才可能达到净 discordant≥6 的显著阈值。是否应按预注册功效算 n，而不是拍 60？如果 n=60 在 10pp 效应下功效仍不足，应扩大到多少或改成两阶段/序贯设计（α 消耗）？请给具体建议与停止规则。
> - 定义/充要条件：held-out 是“新 item、同 corpus、同 advisor 出题分布”的 synthetic 确认集——这是否足以支持“冻结分解法优于 baseline”的确认性结论？还缺什么（独立人工/真实 query 分布/不同 author）？如何防止 quote/acceptable chunk 与旧集重叠、查询分布漂移、author 记忆泄漏？是否必须在结果前公开 frozen query 文件与 hash？
> - 优先级：与 answer-level 人工校准、重跑 reranker/score-aware merge 相比，held-out 确认是否是当前最高信息量的一步？如果是，请给出最小可行版本；如果不应这样做，请给出替代实验和理由。
> - 请特别回答：哪些结果可以说/不能说；primary 只冻结让 round-robin，还是还应预注册一个 score-aware merge（当前未保存子查询 rerank 分数）？same-k placebo 最小成本怎么设计？多组比较/多发 testing 如何校正？样本量/停止条件的具体数字。
> 
> 请输出：结论（值得做否）、设计缺陷与修正、功效/样本量建议、必须冻结项、最小可行协议、停止与不能说的话。

---

## 顾问答复

## 结论：值得做，但现稿不是确认性实验

方向对：**停止在 multi39 上调 merge/prompt，转向独立 item 的前瞻性确认**，是当前对“冻结分解法是否优于现有 baseline”信息量最高的一步。继续优化 score-aware merge 或重跑 reranker，只会增加对 multi39 的过拟合风险。

但现稿只能算**大号探索性复现**，不能称 held-out confirmation：

1. n≈60 功效不足；按观测到 +5/-1 的效应，n=60 只有约 50% 功效。
2. “同 corpus、同 advisor、同出题规则”只是**新 item 留出**，不是 corpus、author 或真实 query 分布留出；不能支持一般性“query decomposition 有效”。
3. 同一 advisor 出题有分布漂移和记忆/选择偏倚风险；必须换独立出题者或至少全新上下文、盲于方法和结果。
4. 端点、quote 匹配、chunk 边界、acceptable_chunks、非法分解处理尚未定义到可复现。
5. 只有 B=100 不足以分离“候选预算/多次检索/改写”与“原子分解语义”；必须加 same-k 完整 query 改写安慰剂。重复原 query 不是安慰剂，因为检索和 rerank 是确定性的，只会得到相同 top5，最多测试去重代码。
6. 现稿没有明确单一 primary、多重比较规则、停止规则和公开冻结 hash；这些不补齐，不能称确认性。

**可接受的最小确认版本：n=120–140 条最终可评 query，独立作者、全量预冻结、四臂（B50、B100、same-k rewrite、decomp），一个 primary，一次正式分析。**

---

## 设计缺陷与修正

### 1. “held-out”定义过宽
可支持的结论最多是：

> 在这个 77 篇私有 corpus、同一 synthetic 并列双问分布、同一检索/rerank pipeline、冻结 MiniMax-M4 分解和 round-robin merge 下，冻结分解法相对 baseline 的 exact-quote 覆盖率是否提高。

不能支持：真实用户 query、跨 corpus、answer-level 正确率、multi-hop、一般 query decomposition 优越性。

修正：
- 改名称为“**独立 item 的预注册内部确认**”，不要叫 held-out generalization。
- 出题者不要用原 advisor；至少用**独立模型或人类作者**，全新上下文，不给 multi39/multi21 query、结果、merge 方案或假设。
- 出题者只需按规则写并列双问，不知道实验分组。
- 保留同 corpus 可以，但明确不能声称跨文档/corpus 泛化；multi39 可能已覆盖多数文档，不能排除文档级相关。

### 2. 目标片段采样与出题选择偏倚
先选 chunk pair 再写 query，作者看得到目标 quote，容易无意中写出**目标实体显著、两问天然可拆**的题。这会系统性偏向分解法。

修正：
- 用固定随机种子从 eligible chunk pairs 抽样；eligibility 只看长度、单 chunk 完整包含、非重复、非旧集、非表格/残片等，不看可分解性。
- 多生成候选（如 200 对），只按预定义质量/无答案/不可用规则剔除，最后取前 n 条合格项；记录全部淘汰原因和数量。
- 出题后做盲审计：query 不照抄 quote、不出现 A/B 标签、不含外部知识、同时问两个独立方面、不能由单一目标文档同时回答。
- 与 multi39 做分布核对：长度、实体数、问句个数、两问是否独立、quote 长度、来源文档频次、query–quote 词面重叠。漂移大就报告，不要假装同分布。

### 3. quote/chunk/acceptable_chunks 定义必须收紧
“exact quote/whitespace-stripped、20–120 字”不够。

必须预先定义：
- 归一化：如 Unicode NFKC、拉丁大小写折叠、仅删除空白还是也处理标点；不要含糊。
- quote 必须在**单个索引 chunk** 内完整出现；若跨 chunk 边界，该 item 在冻结前剔除。
- 在全 corpus 中搜索 quote 的所有出现位置，得到 acceptable chunk IDs；若 quote 太泛、跨文档多次出现，必须要么把所有出现 chunk 纳入 acceptable 集，要么剔除该 item。不能只认作者指定的那个 chunk。
- 同一 quote 出现在重叠 chunk 中时，任何包含它的 chunk 都算 hit；检索列表先去重 chunk ID 再取 @5。
- acceptable_chunks 分两层：主 endpoint 只认 exact quote 所在 chunk；语义 paraphrase 可答题 chunk 只作 secondary，且要独立盲标，不能混入 primary。
- quote 长度以归一化后的 Unicode code point 计；禁止由多个不相邻片段拼成 quote。

### 4. 主 endpoint 与“distinct-source”要分层
- Primary 只能是 query-level binary `all_required_units@5`：两个 required quote units 都至少各落入一个 top5 chunk。
- `unit recall@5` 报告 micro（总命中单位/2N）和 macro（逐 query 平均）二者。
- `distinct_source_all@5` 只是“两个来源文档各有一 chunk 进 top5”，不等于两个 required units 命中；只能作诊断，不能替代 primary。
- 不得声称 answer correctness；quote 命中不是答案正确，也不是 vital nugget coverage。

### 5. 非法/k=1/补位规则自相矛盾
“非法/空按失败计”与“不足用 baseline top5 补”冲突。必须选一个 ITT 规则并在冻结前写死。

建议：
- k=2 且合法：严格按冻结的 `S1r1,S2r1,S1r2,S2r2,S1r3` 去重，5 个不同 chunk；不足再用 baseline top5 依序补。
- k=1：按旧 sanity 规则回退原 query，即等同 baseline top5；记录 fallback。
- k=0/空/非法/API 失败：回退 baseline top5，**primary 仍按实际返回结果计**，同时报告 invalid/fallback 率；不要把结果人为记 0。这样是 ITT，也避免“失败即零”造成的解释混乱。
- 若坚持“非法=失败=0”，就禁止 baseline 补位；二选一。
- 预先定义“两个子查询相同/近重复/一个包含另一个”是否算非法；否则事后可争。

### 6. 对照臂不够
- **B=100**：只控制候选池大小，不控制两次查询、两次 rerank、query lexical diversity。其定义应是原 query 的 BGE+BM25/RRF top100 → BGE rerank top5，和 baseline 同 query。
- **重复原 query k 次**：由于检索/rerank 确定，只得到同一列表；不是有效安慰剂。可作代码 sanity，不作机制对照。
- **same-k 完整 query 改写**：正确方向。每条原 query 用同一 MiniMax-M4、同 temperature/seed/token cap，生成 k 个**保留两个方面的完整问题改写**，不分解成原子子问；用同样 top50→rerank top5 和同样 RR merge。若 decomp 规定 k=1 回退 baseline，安慰剂 k=1 也回退 baseline，保持调用预算一致。
- 需自动检查改写是否保留原实体/数字/约束、是否明显拆成两个独立子问；再对全部或至少 20% 做独立盲审。违规率作为结果报告，不能看到检索结果后重生成。
- 解释：decomp 胜 B50 但不胜 B100 → 可能只是候选预算；decomp 胜 B50 但不超过 rewrite → 可能是多 query/query expansion；只有 decomp 超过 B100 和 same-k rewrite，才可说“原子分解语义”有额外价值。

### 7. 缺少盲性审计和 κ
- 分解忠实度审计必须在**任何检索结果产生前**完成：是否遗漏原 query 约束、是否新增实体/限制、两个子问是否覆盖两方面。
- 出题者、审计者不看检索结果和分组；人工双标时报告 Cohen κ；κ<0.6 的审计不能当强证据。
- 审计只描述，不得根据审计结果事后删 item 或改 prompt；除非冻结前已定义质量淘汰规则。

### 8. 多重比较与统计
- 只设一个 primary：decomp vs B50 的 `all_required_units@5`，two-sided exact McNemar，α=0.05（若做序贯则用 α spending）。
- B100、rewrite、unit recall、distinct-source 全部 secondary/exploratory；如需正式比较，用固定顺序 gatekeeping 或 Holm 校正。Bootstrap CI 不是多重比较校正。
- 每个 query 是一个 endpoint cluster；主 CI 按 query cluster bootstrap。由于同一文档会被多条 query 使用，另做按文档/文档对的双向 cluster bootstrap 敏感性分析。
- 报告 `b`（decomp 胜 baseline 的 discordant）和 `c`（baseline 胜），不能只报净差。

### 9. “净 discordant≥6”不是停止/显著规则
净 discordant=6 在不同总 discordant 下 p 不同：例如 b=6,c=0 时可显著；b=7,c=1 时不显著。停止规则必须基于 pre-registered exact p/α spending，而不是净 discordant 数。

### 10. score-aware merge 不得混入 primary
- Primary 必须冻结为已经探索过的 round-robin；不能现在把 score-aware 重新包装成 co-primary。
- 可在新 run 中保存 rerank 分数，把 score-aware 预注册成**一个 secondary/exploratory 分析**，明确公式（如 max score、归一化 RRF 等只有一个公式），不给确认性结论。
- 如果 score-aware 结果好，必须再用第三套独立 item 确认，不能在同一 held-out 上挑赢家。

---

## 功效/样本量建议

按 multi39 的观测：π10=5/39≈0.128，π01=1/39≈0.026，净差约 10.3pp，总 discordance 15.4%。以下为近似 two-sided exact McNemar、α=0.05；精确离散检验通常还要再留 10–20% 余量。

| n | 对 10.3pp 效应近似功效 | 约可 80% 功效检出的净差 |
|---:|---:|---:|
| 60 | ~0.45–0.55 | ~13–14pp |
| 90 | ~0.72 | ~11pp |
| 110 | ~0.80 | ~10pp |
| 120 | ~0.83–0.85 | ~9.5–10pp |
| 140 | ~0.88–0.90 | ~9pp |
| 180–200 | ~0.80 at 8pp | ~8pp |

结论：
- **n=60 不应称确认性实验**；只能作 pilot/feasibility。
- 默认建议 **n=120 最终可评 query**；若要给精确 McNemar 离散性和文档聚类留余量，建议 **n=140**。
- 若最小可接受效应是 8pp，则 n 约需 **200–220**。
- n=140 时 77 文档平均每 doc 出现约 3.6 个 unit，不能还限制“每 doc ≤2”；建议每 doc≤4–5，并把文档聚类纳入保守分析。
- 生成至少 180–200 个候选 chunk pair，冻结前筛到目标 n；冻结后不得因结果替换。API 持续失败按 ITT 计，不补样。

停止规则具体化：
- 首选：**单次固定 n=140，无中期看结果**。
- 若必须两阶段：n=70 做一次中期；只有 exact two-sided p≤0.005 且方向为正才提前停；否则继续到 n=140；最终用 O’Brien–Fleming/Lan–DeMets 边界，最终 nominal 约 p≤0.045。不要用未校正的 p<0.05 中期停。
- 不做“看到不显著就加到 200”的 optional stopping；要加样只能另开新独立集。
- 完整性失败（hash 不符、quote 越界、旧集重叠>0、索引变了）直接作废，不是统计停止。

---

## 必须冻结项

在任何检索/分解之前，至少冻结并记录 hash：

1. corpus/chunk manifest（7317 chunks）、索引文件、embedding/BM25/reranker 版本与参数、RRF 常数、query instruction、top50/top5。
2. 采样种子、eligible chunk pair 规则、所有候选及淘汰日志。
3. query 文本、两个 quote、可接受 chunk 集、来源 doc、归一化规则、质量审计结果。
4. MiniMax-M4 模型版本/快照、prompt、temperature、seed/max tokens、k 规则、非法处理。
5. 所有 decomp 输出与 same-k placebo 改写输出，也应在任何检索前生成并冻结，防止看 baseline 后重生成。
6. baseline B50/B100、decomp RR merge、fill、去重、k=1/非法 fallback 的代码 commit。
7. primary endpoint、secondary、exact McNemar、bootstrap 方案、多重比较、样本量、α spending、停止规则。
8. 分析代码、原始 API 返回、检索 top5 列表 JSON。
9. 公开或第三方时间戳：能公开 query 就公开 query/quote/hash；私有 corpus 至少公开注册文档、hash 和加密 escrow，结果后解封。**没有结果前可验证的冻结，就不应称确认性。**

---

## 最小可行协议

1. 随机抽 200 个 eligible 新 chunk pair；排除任何与 multi39/multi21 的 required/acceptable chunk 重叠的项。
2. 用**非原 advisor** 的独立作者按冻结规则写并列双问与 quote；盲于方法；独立盲审筛到 **140 条**；冻结 hash。
3. 在任何检索前生成全部 decomp 和 same-k 完整 query 改写，冻结。
4. 一次脚本跑四臂：B50、B100、rewrite-k、decomp-RR；同 query 配对。
5. 主分析只做 decomp vs B50 的 `all_required_units@5` exact McNemar；二次分析全部标注 exploratory；文档聚类敏感性。
6. 若主结果成功，再拿一个小子集做 answer-level 人工评估；若失败，停止该 frozen method，不再在本题集上改 merge。

优先级：**先做这个窄 retrieval 确认；answer-level 人工校准和 reranker/score-aware merge 都排在后面。** 后者不能在本题集上改完再报同一题集。

---

## 哪些能说 / 不能说

能说（仅当 pre-registered primary 显著且预算/安慰剂支持）：
- “在预先冻结的、同一 corpus、同一 synthetic 并列双问分布、独立出题者生成的 n 条 item 上，冻结 decomp+RR 相对 B50 的 exact-quote all_required_units@5 提高了 X pp，配对 discordant b/c，95% CI [L,U]，exact McNemar p=…。”
- 若同时胜 B100 和 same-k rewrite：可说“收益不能仅由候选预算或一般多 query 改写解释，至少在此协议下存在原子分解的额外关联”。

不能说：
- 真实用户、跨 corpus、一般 RAG、multi-hop、answer correctness。
- n=60 不显著时不能说“无差异/非劣/只有趋势可推广”。
- 没有 same-k placebo 不能说“收益来自分解语义”；没有 B100 不能说“不是候选预算”。
- k=1 sanity 无变化不能说 noninferiority。
- `distinct-source_all` 不能当作 required evidence 命中。
- 事后 score-aware 或其他 merge 的结果不能在本 held-out 上叫确认。
- “held-out”不能写成跨 corpus 或人类盲测确认。

**一句话：做，但把 n 提到 120–140、换独立作者、全量预冻结、补 B100 和 same-k rewrite、只留一个 primary；否则这稿只是 multi39 之后的大号探索。**
