# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请严格审查现有 RAG 统计定义的充要条件与最新 cluster 审计，给最小修正与下一步优先级。
> 
> 背景（2026-12-24）：
> - A 阶段 v3 定义审计完成：9 文件 520 records/588 units canonical vs legacy 0 mismatch；`definitions_spec.md` v3 明确了 normalizer/anchor/D_u/unit 原子性/分母/B 深度等；但统计部分仍主要写 query-level paired exact McNemar + query bootstrap。
> - 你上一轮对 B 设计的审查指出 P0：文档聚类、exact McNemar 独立性假设、盲语义审计、模型锁定等；B 未启动（`advisor_reply_rag_b_replication.md`）。
> - 在 C 单一 post-hoc 诊断（`decomp_c_prereg.md`）中：multi39 的 C score_minmax 合并 all@5=33/39=84.62% vs baseline 28/39=71.79%（b=5,c=0, exact McNemar p=.0625，query bootstrap 95% CI [2.56,23.08]pp）；primary RR vs baseline 32/39=82.05%（b=5,c=1,p=.2188，CI[0,23.08]）；C vs primary +1/-0（R03）p=1.0。
> - 刚做 cluster 审计（`cluster_inference_v3.py`/`cluster_inference_v3_results.json`）：multi39 39 queries 使用 **52 unique docs，26 docs reused ≥2, max reuse=2**（两 endpoint docs 有重叠；另有作者同一 advisor/同一批，不可分离）。按 Owen/Davezies pigeonhole bootstrap（endpoint A 文档与 endpoint B 文档分别有放回抽样，权重 W_A*W_B）：
>   - C vs baseline：mean +12.82pp，pigeonhole CI [0.00, 34.69]，frac_positive .931；leave-one-doc-out diff 10.53–13.51pp 始终正；exact McNemar p=.0625 描述性。
>   - primary vs baseline：+10.26pp，pigeonhole CI [−8.57,34.00]，frac_positive .82；leave-one-doc 7.89–13.51pp 正。
>   - C vs primary：+2.56pp（只有 R03），pigeonhole CI [0.00,15.15]，frac_positive .407（因 R03 两端文档未被抽中时权重为0，59% draws diff=0）；leave-one-doc 0–2.7pp。
>   - 另：single24/para24 共享原 single 事实（改写与原件同簇），不能合并为独立 n；multi39 含旧21+新18复用文档；这些结果此前均标 exploratory，没有称确认性。
> - 现有 v3 registry 的统计段仍写“报告 a_only/b_only、paired exact McNemar、query-cluster bootstrap CI；n=24 不显著不是非劣”等，但没规定共享文档/共享事实时的主推断必须 cluster-aware，也没规定 doc reuse 报告、leave-one-out、以及 query bootstrap 只能作未聚类展示。
> 
> 请回答：
> 1) pigeonhole bootstrap 在这里作为 doc-cluster 敏感性/主推断是否恰当？是否还需 dyadic-robust 修正、cluster permutation、 wild cluster bootstrap、author batch 聚类或分层 help？multi39 doc reuse max2、39 query、52 docs 这种规模下 cluster CI 的可靠性/警告是什么？C vs baseline CI 下界 0、exact p=.0625，应如何写结论（不能称显著/趋势？）。
> 2) 需给 `definitions_spec.md`/`metric_registry.md` v3 增加哪些严格条款（必要/充分条件）：paired exact McNemar 的独立性前提、共享文档/事实如何降级为描述、query bootstrap 与 doc-cluster 主推断分工、leave-one-doc-out 报告、doc reuse 统计、multi-arm multiplicity、n=24 noninferiority 禁止等。是否要把已有数值重算/改名/加 tag（不覆盖历史）？
> 3) C 的 +5/-0 vs baseline 在 cluster CI 下下界=0、p=.0625、leave-one-doc 稳正；它能否支撑“score-aware merge 避免 R03 回退”的机制假设？能写到什么强度？是否应撤回 primary RR 探索性趋势之类旧表述？
> 4) 下一步优先级：B 仍有独立 author/盲审/模型锁 P0；D 是外部 gate；在现有定义层，是否还有必须先修的统计/标签条件（如 author batch clustering、multiplicity 预注册、C 的 post-hoc 声明、p-hacking 边界）？如果资源有限，下一步最小可做的是什么（先冻结统计定义与重算，还是等独立 author）？不要客套。
> 
> 请输出：结论、统计定义逐条修正、重算/报告清单、C 可写强度、下一步与停止条件。

---

## 顾问答复

## 结论

1. **Pigeonhole bootstrap 作为 doc-cluster 敏感性/主聚类推断是恰当的，但不能把当前 C 的该结果升级为确认性主推断。** 它比 query bootstrap 更符合 52 docs、26 docs 复用、端点文档交叉的依赖结构；但必须用加权比率估计，并补做“同一物理文档同时出现在两端”的 node/shared-doc bootstrap 敏感性。query bootstrap 的 C vs baseline 95% CI [2.56,23.08]pp 在存在 doc 复用时只能标成 `unclustered_display`，不得作为主 CI。
2. **C vs baseline 的结论只能是“方向为正但不确定，不能称显著，也不能称趋势”。** exact McNemar p=.0625 是 two-sided 描述性结果；b+c=5 时 two-sided exact McNemar 的最小 p 本来就是 .0625，α=.05 下不可能显著。cluster CI [0.00,34.69]pp 包含 0；LODO 全正只说明“不由单一文档驱动”，不等于确认有效。`frac_positive=.931` 是 bootstrap 重采样正差比例，不是 P(效应>0)。
3. **C vs primary 只有 R03 一个不一致 query（+1/-0），不能支撑“score-aware merge 避免 R03 回退”的群体机制。** 最多写成“单例机制线索/与机制一致”；不能写成 C 优于 primary，也不能写成机制已被验证。primary RR 的“探索性趋势”类旧表述应撤回，改为“描述性、不确定”。
4. **现有 v3 统计段不够，必须冻结 v3.1 统计条款并重算/加 tag，且不覆盖历史。** 当前最小可做的是“冻结统计定义 + 重算/标注 C 与 multi39”，不必等独立 author；但 **B 仍不能启动**，直到独立 author、盲语义审计、模型锁定和 author/batch 依赖处置到位。D 是外部 gate，不能替代这些前置条件。

---

## 统计定义逐条修正

以下条款应写入 `definitions_spec.md`/`metric_registry.md` v3.1。标注“硬性”的为必要条款；“确认性可用”给出充分条件。

### S0. 依赖单元登记（硬性）
每条 record/unit 必须登记：`doc_id`、`fact_id`、`author_id`、`advisor_id`、`batch_id`、`model_id/checkpoint`、`seed`、`split`。主聚类单元必须在看结果前预注册为最高可识别依赖层：`max(fact, doc, author/batch)` 或明确的多向/嵌套结构。若 fact 与 doc 交叉，不能只按 doc 聚类。

### S1. Paired exact McNemar 的独立性前提（必要/充分条件）
- **确认性使用必要条件**：固定 N、预先指定 primary contrast、paired binary outcome；跨 query 无未建模的共享 doc/fact/author batch/model seed 依赖；零假设下组内标签可交换；不一致对的符号独立且 P(+)=P(−)=1/2；预先指定 two-sided α；无多重比较/选择性报告。
- **充分条件**：以上全部满足且无任何共享文档/事实/作者批次依赖，此时 exact McNemar 可作为确认性检验。
- **硬性降级**：任一共享 doc/fact/author batch 存在且未纳入聚类模型，exact McNemar p 只能标 `descriptive_unclustered`。`b+c=5` 的 two-sided exact p 不可能低于 .0625；不得写“显著”。未预注册的 one-sided p 禁止使用。

### S2. 共享文档/共享事实的降级规则（硬性）
任何跨 query 或跨 arm 的 doc/fact 复用，均触发：
- exact McNemar → `descriptive_unclustered`；
- query bootstrap → `unclustered_display`；
- 主推断 → 必须 cluster-aware；若聚类单元不可识别或有效独立簇过少，整组结果只能 `exploratory_only`，不得确认性表述。
- `single24` 与 `para24` 共享原 single 事实，不得合并为独立 n=48，也不得当作独立重复。

### S3. Query bootstrap 与 doc-cluster 主推断分工（硬性）
- query bootstrap 仅在 query 间独立时有效；存在复用只能作未聚类展示，不能作为主 CI。
- doc-cluster 推断：两端文档交叉依赖用 two-way pigeonhole bootstrap；统计量必须是加权比率估计  
  \[
  \hat\Delta=\frac{\sum_i W_{A(a_i)}W_{B(b_i)}d_i}{\sum_i W_{A(a_i)}W_{B(b_i)}},
  \]
  不得简单除以固定 39。必须报告分母为零/零权重 draws、B、seed、CI 类型和分布原子。
- 同一物理文档同时出现在两端时，必须补做“shared physical doc 单权重 bootstrap”或 node-level bootstrap；若与 pigeonhole 结论不同，两者并列，不得择优。
- two-way/dyadic-robust CRVE 只能作交叉核验，不能替代 bootstrap 或改变点估计。
- cluster permutation 只有在预注册的簇级可交换性和非重叠簇分配成立时可用；当前 dyad 跨 doc 簇且 C vs primary 只有 1 个不一致 query，不能靠 permutation 补救。exact sign-flip 仍等价于独立 McNemar 假设。
- wild cluster bootstrap 对简单配对均值不是主方法；只能作为回归模型敏感性，且不能凭空增加 5 个不一致对/1 个 R03 的信息量。

### S4. Doc reuse、LODO 与有效信息量（硬性）
所有 cluster-aware 结果必须同时报告：
- unique docs、复用 docs 数、max reuse、端点 A/B 各自 unique 数、跨端重叠 doc 数；
- 每 doc 的 query 数、每 doc 涉及的不一致 query 数；
- 总不一致 query 数以及涉及的独立 doc/fact 簇数；
- leave-one-doc-out 的最小/最大值、是否变号；LODO 是稳健性描述，不是 CI/p 值。
若任一 doc 删除导致符号变化，或有效独立不一致簇 <10，禁止确认性聚类结论；10–19 只作描述/敏感性并显式警告。

### S5. Author/batch 聚类与分层（硬性）
author/advisor/batch 是高于 doc 的依赖层。若可分离且簇数足够，主聚类必须上移到 author/batch；若同一 advisor/同一批不可分离或簇数过少，必须写 `author_batch_dependence_unidentifiable`，不得声称 author-cluster robust。按 author/batch 分层 bootstrap/置换只作为敏感性；层数少或无层内对照时不能提供有效“help”。

### S6. Multi-arm multiplicity（硬性）
预注册 primary contrast 和 family。所有 pairwise contrast 均报告；确认性 family 用 Holm/Bonferroni/层级 gatekeeping 并报告调整前后 p。post-hoc 选择的 C vs baseline 不得进入确认性 family，不得因 p 较小改称 primary。C vs baseline、primary vs baseline、C vs primary 三者并列报告，禁止只报有利对比。

### S7. Noninferiority 禁止条款（硬性）
“不显著”不等于“非劣/等效”。NI 必须预先指定 margin δ、样本量/功效、并证明 cluster-aware CI 完全落在非劣界内。n=24 且共享事实的 `single24/para24` 禁止作 NI 结论；只能写“NI 未建立”。

### S8. Post-hoc 与 p-hacking 边界（硬性）
C 全部标 `posthoc_exploratory`；禁止事后切换聚类单元、bootstrap 方案、单/双侧、排除规则、终点或分母。禁止 `trend/marginal/接近显著` 表述；禁止用 `frac_positive` 当后验概率。历史数值加 tag，不覆盖；新结果另存并带 hash/seed。

### S9. 报告字段（硬性）
每个对比至少报告：`b,c`、two-sided exact p（若 McNemar 仅描述则 tag）、query bootstrap CI（标 unclustered）、doc-cluster CI、LODO 范围、doc reuse、discordant doc 数、多比较 family、posthoc 标签、有效簇警告。

---

## 重算/报告清单

对 multi39 三个对比全部重算并并列输出，**不覆盖历史字段**：

1. **C vs baseline**：+5/−0；two-sided exact p=.0625 标 `descriptive_unclustered`；query CI [2.56,23.08]pp 标 `unclustered_display`；pigeonhole CI [0.00,34.69]pp 标 `doc_cluster_sensitivity_posthoc`；LODO 10.53–13.51pp；报告不一致 query 涉及的独立 doc/fact 数。
2. **primary vs baseline**：+10.26pp；exact p=.2188 描述性；cluster CI [−8.57,34.00]pp；LODO 7.89–13.51pp；撤回“趋势”。
3. **C vs primary**：+2.56pp，仅 R03；exact p=1.0 描述性；cluster CI [0.00,15.15]pp；frac_positive=.407 仅作重采样比例；LODO 0–2.7pp；标 `single_discordant_case`。
4. **Doc reuse 审计补全**：multi39 应有 52 unique docs、26 docs 复用且 max=2、26 docs 单次；必须补报端点 A/B unique 数、跨端重叠 doc 数、每个不一致 query 的文档是否复用、以及作者/advisor/batch 计数。
5. **single24/para24**：按 fact 簇登记；禁止合并 n；所有 exact p 标描述性；禁止 NI。
6. **字段/改名**：新增 `cluster_aware_v3_1` 结果块和历史 `legacy_query_level` 块；把裸 `p_value`/`CI` 改成带语义字段，如 `mcnemar_p_descriptive_unclustered`、`query_bootstrap_CI_unclustered`、`pigeonhole_CI_doc_cluster`。保留旧值并加 `superseded_by`/`reason`。

---

## C 可写强度

可写为：

> 在 post-hoc 单一诊断中，multi39 的 C score_minmax 相对 baseline 为 33/39（84.62%）vs 28/39（71.79%），不一致对 +5/−0；two-sided exact McNemar p=.0625（描述性），doc-cluster pigeonhole 95% CI [0.00,34.69]pp，LODO 差值为 10.53–13.51pp 且始终为正。该结果方向为正但不确定，兼容零效应和较大正效应；不构成确认性疗效证据，不称显著，不称趋势。query bootstrap CI [2.56,23.08]pp 仅为未聚类展示，不能作为主推断。

机制部分只能写：

> C vs primary 仅在 R03 上为 +1/−0；doc-cluster CI [0.00,15.15]pp，LODO 0–2.7pp。该观察与“score-aware merge 在 R03 上避免 primary 回退”的机制假设一致，但仅属单例线索，不能证明该机制具有群体性，也不能支持 C 优于 primary。

应撤回：
- “primary RR 相对 baseline 有探索性趋势/接近显著”；
- 任何把 C vs baseline 写成“显著改善/稳健改善”的表述；
- 任何把 LODO 全正写成“稳健有效”的表述；
- 任何把 C vs primary 写成“避免回退机制成立”的表述。

---

## 下一步与停止条件

**优先级：**
1. **现在做，且不依赖独立 author**：冻结 v3.1 统计条款；给 C/multi39 全部加 `posthoc_exploratory`、`descriptive_unclustered`、`doc_cluster_sensitivity` 等 tag；重算 cluster-aware、LODO、doc reuse、跨端重叠和 discordant-doc 数；写 C 的 post-hoc 更正说明并撤回趋势表述。资源有限时这就是最小可做项。
2. **B 的 P0 gate**：独立 author、盲语义审计、模型锁定、预注册 primary contrast、聚类单元（含 author/batch）、multiplicity family、NI margin（若有）、bootstrap/置换方案和停止规则。author/batch 不可分离或簇数不足时，B 只能降为探索性或先改设计凑足独立批次。
3. **D**：在 B 的 P0 和统计冻结之后走外部 gate；D 不能替代独立 author 或统计修正。

**停止条件：**
- 独立 author/盲审/模型锁定未到位：不启动 B。
- author/batch 依赖不可识别且无充分独立批次：不做确认性作者级推断。
- 有效独立不一致簇 <10：不写确认性 cluster-aware 结论。
- 任何“显著/趋势/非劣/机制成立”表述出现在 C 或 multi39：停止发布并改标签。
- 未预注册而事后切换聚类单元、bootstrap、单双侧或排除规则：判 p-hacking，只保留描述性。
- n=24 或共享 fact 的对比试图作 NI：停止并撤回。
- D 外部 gate 未过：不进入下一确认阶段。
