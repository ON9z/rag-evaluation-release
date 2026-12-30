# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请快速审查 v3.1 依赖登记与 claims ledger（`dependency_registry_v3_1.json` / `claims_ledger_v3_1.md`）是否符合你上一轮 S0–S9 条款，尤其：
> - 依赖摘要：orig28/para28 共享28 facts、docs22(max reuse3); single24/para24 共享24 facts、同docs; multi39 39q/52docs/26 reused max2，且包含 multi21 21条与multi_synth8条；new22/expanded22独立24? 22 docs; P值清单17 JSON 410统计字段全部标 descriptive_unclustered/posthoc。
> - 历史 claim 归类：BGE vs mmarco +66.67 p<1e-7 标描述大效应非确认；qcover/mmarco p=.0078 标 posthoc 诊断；decomp p=.2188 撤回趋势；C p=.0625 cluster CI[0,34.69] 方向正不确定；single24/para24 NI 禁止；distractor inconclusive；LLM judge 仅 LLM-LLM diagnostic；确认性 supported=0。
> - 未存 raw ranking/author checkpoint/batch/fact_id 标不可恢复。
> 请指出：1) 哪些标签过度/不足（尤其 multi39 含 multi21 子集、orig28/para28、single24/para24）；2) 是否还应把旧 claim 归类为 invalid/retract（除了“趋势”外）；3) 是否存在我们漏掉的 RAG 定义充要条件/统计假设 문제；4) 下一步若资源只够做一件事，是继续等待独立 author/D gate，还是先冻结 v3.1 ledger 并停止？请简短严格列出必须修改项。

---

## 顾问答复

结论：方向基本正确，但**原样不能冻结**。`confirmatory supported=0`、`posthoc/descriptive`、`不可恢复`三项应保留；但依赖、字段标签和旧 claim 还需先改。以下基于你给的摘要，未见原 JSON/MD。

### 1) 标签过度/不足
- **multi39：明显不足。** 必须标为“派生/父集”，显式写 `contains multi21(21)`、`contains multi_synth8(8)`，余 10 条单列；**不得把 39 当独立 n=39**，不得与 multi21/multi_synth8 同池或重复计数。`52 docs / 26 reused max2` 只能说明最大复用，不能证明独立；需 doc-level overlap 矩阵。
- **orig28/para28：不足。** 必须标“共享 28 facts、同 22 docs、doc max reuse 3、配对/非独立”；合并 56 也不是独立样本；须按 fact/doc 聚类或配对，且防跨 split 泄漏。
- **single24/para24：不足。** 同上：共享 24 facts、同 docs、配对非独立；合并 48 不等于独立。`NI 禁止`正确，但还要加“不得由不显著推出等效/ parity”。
- **new22/expanded22：计数未闭合且独立标签不足。** “24? / 22 docs”必须写清问题数、fact 数、doc 数及 `expanded` 是否含 `new`；未给交集前不得标“独立”。
- **410 个统计字段全部标 `descriptive_unclustered/posthoc`：过度统一且不足。** 应拆分：纯描述字段；探索性 posthoc p 字段；任何 confirmatory（应为 0）；并逐字段记聚类单位、cluster 数、配对/交叉、是否校正、是否被挑选。C 的 cluster CI 与“unclustered p”不能混标。
- **BGE vs mmarco +66.67, p<1e-7：** “非确认”正确；“large effect”过度，需改“观察到的描述性差异”，给绝对差/CI/分母；p<1e-7 只能作描述性/探索性，不得作优越性证据。
- **qcover/mmarco p=.0078：** `posthoc diagnostic` 可保留，但须加“未校正/依赖未建模，不作显著性支持”。
- **decomp p=.2188：** 撤回趋势正确；另加“不是无效应/等效证据，仅 inconclusive”。
- **C p=.0625, cluster CI[0,34.69]：** “方向正”应改“**方向不可判/不确定**”；CI 含 0，不得写正趋势；p 与 CI 必须同模型/同聚类口径。
- **single24/para24 NI 禁止、distractor inconclusive、LLM judge 仅 LLM-LLM diagnostic、confirmatory supported=0：** 方向正确；LLM-LLM 不得作 RAG 质量/效度或人类真值。

### 2) 除“趋势”外还应 invalid/retract 的旧 claim
应增加 `invalid` 与 `retract` 双字段：
- 基于未聚类 p、共享 facts/docs 的**推断性优效/显著/正趋势**：BGE 优越性、qcover 显著改善、C 正向/显著，均应 **invalid 推断表述**；描述值可留，显著性措辞撤回。
- `single24/para24` 的任何 **NI/等效/parity** 断言：invalid + retract。
- 把 `multi39` 当独立 39、或把 multi21/multi_synth8 当独立重复：invalid + retract。
- 把 orig28+para28 当 56 独立、single24+para24 当 48 独立：invalid + retract。
- distractor 若写成“无效应/negligible”：retract，保留 inconclusive。
- LLM-LLM judge 推导 RAG 质量/有效性：invalid + retract。
- 把 410 个 posthoc p 中任一小 p 写成“supported”：invalid + retract。
- 依赖缺失 raw ranking/checkpoint/batch/fact_id 的可复算性/可复现性断言：标 `unrecoverable`；若为头条结论则 retract。
- `decomp` 趋势已 retract；C 的“正方向”也应撤回为“不确定”。

### 3) 漏掉的 RAG 定义/统计假设
有。至少补：
- **RAG 操作定义：** 外部非参数语料/索引、查询时检索、证据注入生成、生成对证据敏感；否则只能叫 LLM+context/retriever-only。要声称“检索增益”，须同生成器下 no-retrieval / oracle-retrieval 消融；oracle 单列。检索指标与生成指标分开，LLM judge 不作真值。
- **统计假设：** fact/doc 聚类或交叉随机效应；paired/paraphrase 不得独立合并；全局 fact/doc overlap 与跨 split 泄漏；multi39 与子集双计；410 字段多重性与挑选；cluster 数/ICC/小簇 bootstrap；p 与 cluster CI 同口径；NI 需预注册 margin；不显著≠等效；缺失 batch/fact_id 使随机化/批次/配对不可核验；缺失 raw ranking 使指标不可复算。max reuse 2/3 本身不足以保证独立。

### 4) 只够做一件事
**先修正并冻结 v3.1 ledger，然后停止；不要继续等待 author/D gate。** 因 raw ranking/checkpoint/batch/fact_id 已不可恢复，独立 gate 无法把现有 posthoc/unclustered 结果升级为确认性；继续等待只会增加循环分析风险。若 gate 只能提供新预注册数据，那是新实验，不是 v3.1。

### 冻结前必须修改项
1. 加全局 fact/doc overlap 矩阵；multi39 标派生父集并禁与 multi21/multi_synth8 同池。
2. orig28/para28、single24/para24 标配对非独立；合并 n 全部禁用。
3. 闭合 new22/expanded22 的 24 vs 22 计数与包含关系。
4. 410 字段逐项拆 descriptive/posthoc/confirmatory 与聚类口径；C 的 p/CI 同口径。
5. BGE/qcover/C 的显著性/优效/正趋势措辞改 invalid 或 retract；保留描述/探索。
6. single24/para24 NI、distractor 无效应、LLM-LLM 质量推断全部 retract。
7. 增加 RAG 操作定义与 no-retrieval/oracle 消融要求。
8. 缺失 provenance 一律 `unrecoverable`，禁止可复现/确认性声明。
9. 最终状态写死：`confirmatory_supported=0`，`frozen_no_confirmatory`。
