# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 评测审稿人。请严格审查以下「定义一致性审计发现 + 下一步优先级」，不要客套。背景 2026-12-24，77 篇私有文档 v2_77=7317 chunks；所有 query 为 synthetic LLM，非人类盲测。
> 
> 一、刚完成的审计（可复现脚本 `audit_definitions_v3.py` / `audit_definitions_v3_results.json`）确认的问题：
> 1) `definitions_spec.md` 写 `gold_chunks(q;C) = {c∈C: doc(c)=gold_doc(q) ∧ norm(text(c)) 含 norm(keyword(q))}` 且 `acceptable_chunks(q;C) 等同 gold_chunks`。但实际有至少三套规则：
>    - `queries_annotated.jsonl`（orig28/para28/new22/expanded22 等）：gold_doc 内含 gold_keyword（raw `.lower()` 子串）；
>    - `queries_single24_annotated` / `queries_para24_annotated`：gold_doc 内含 advisor `gold_quote` 的“去空白子串”，不是 keyword 规则；
>    - `queries_multi39_annotated`：没有顶层 acceptable_chunks，只有 `required_quotes[*].acceptable_chunks`（每 unit 按 quote 去空白锚定，且只在该 unit 源 doc 内搜索）。
>    当前数据上 quote 规则与 keyword 规则在 single24/para24 恰好给出相同 chunk 集（0 diffs），但定义文本与实现不一致，未来换词/换库会分叉。
> 2) 归一化未定义且实现不一致：annotate_queries.py 用 raw `.lower()` 子串；parse_single2_expand/parse_multi3/eval_evidence_units 用 `re.sub(r'\s+','',s)`（去空白，不 casefold、不 NFKC）。在 v2_77 旧 keyword 50 条记录上 raw-lower vs 折叠空白+lower 差异 0；quote 全局出现检查：multi39 78 units 与 single24/para24 48 units 在 gold_doc 外均无额外出现（outside acceptable=0），所以当前数字不变；但规范没有写明实际归一化函数。
> 3) `queries_single24_annotated.jsonl` 24/24 `gold_keywords[*].occurrences` 为空列表；其中 12 条 `lexical_support_presence="present"` 但 occurrences 为空（不一致）；`para24` 24/24 occurrences 也为空且无 lexical_support_presence 字段。`definitions_spec.md` 却写 gold_keywords 列出全部 occurrence。
> 4) `doc_first_occ_hit@k` 定义依赖完整候选列表深度：multi39 BGE B=50 时 hit@5=36/39、mrr10=0.6186；B=100 时 hit@5=35/39、mrr10=0.6007（字段同名，结果文件 candidate_depth 不同）。规范写“当前实现 depth=50”，但代码 `RAG_TOP_CAND` 改变 depth 后指标名不变 → 跨深度不可直接比。
> 5) `all_required_units@k` 的 registry 写“若 m 个 unit 在同 chunk 需按 unit 去重/布尔公式另记（当前按 quote 分别计）”，语义含糊：当前实现是每个 required unit 独立布尔 covered，all=AND；一个 chunk 同时覆盖两个 unit 时两个 unit 各算 covered，all 成功，不分母去重。需要明确 unit 是覆盖判定的原子，不是独立样本；distinct_source_all@5 只是 doc 来源诊断，不等于 unit 覆盖。
> 6) 其他 stale/格式错误：`evidence_unit_protocol.md` 写“27/28 exact、1/28 whitespace_stripped”，实际 evidence_units.jsonl 90 units=89 exact+1 whitespace_stripped；`annotation_protocol.md` 示例 JSON 中 answerability 出现两次（先 answerable/unanswerable/ambiguous，后又 not_assessed），且示例未包含 multi39 的 `required_quotes` 字段；`metric_registry` 个别说明模糊。
> 
> 二、此前已验证的 RAG 结论（供判断是否受这些定义修订影响）：
> - 77 docs / multi39 BGE baseline `all_required_units@5`=28/39=71.79%，unit recall 66/78=84.62%，distinct_source 71.79%；B100 baseline 28/39=71.79%；union top50 oracle 35/39=89.74%。
> - query decomposition 探索性 primary 32/39=82.05% vs baseline 28/39（+5/-1，exact McNemar p=.2188），按预注册仅探索性趋势；post-hoc union→原 query rerank 29/39；single24/para24 sanity hit@5 100/100、79.17/79.17（n=24 不证非劣）。
> - answer pilot/judge 仅 LLM-LLM consensus（无 human κ），非 answer accuracy。
> 
> 三、请审查并回答：
> 1) 这些定义问题中哪些必须立即修正、哪些只是文档瑕疵？修 `definitions_spec.md`/`metric_registry.md`/`annotation_protocol.md`/`evidence_unit_protocol.md` 并补 `gold_keywords.occurrences` 是否正确？还是应保留历史文件不动、另建 v3 修正版并标 provenance？是否需要重算/改名任何已报数值（尤其 doc_first_occ hit 跨 B50/B100、single24/para24 lexical_support_presence、所有依赖 acceptable_chunks 的指标）？
> 2) “必要/充分条件”层面，还有哪些被混淆或写错的：all_required_units 的 unit 原子性与同 chunk 覆盖、acceptable_chunks 只在 gold_doc 内搜索 vs 全 corpus 出现、keyword vs quote 锚定、any-hit vs recall、distinct_source_all、doc_first_occ 深度依赖、m=0/无 acceptable chunk 分母。请逐项给严格定义修正。
> 3) 下一步优先级：在 prompt 审查后（见 `heldout_prompt_audit.md`），独立 author heldout 现在受模型锁定/独立作者可用性限制（WorkBuddy UI 会回退“均衡”路由、不显示锁定模型；DeepSeek 只能作同作者复现）。您认为下一步最高信息量是：
>    A. 先做定义/标签修订 + 全量重算审计（只改文档/标签，无新模型调用），确认既有数字哪些变/不变；
>    B. 用已修正 prompt v2 做同 author、新 item 的 n≈120 预注册复现（只作探索/效应量估计，不称独立确认），并补 B50/B100/same-k 改写/分解四臂；
>    C. 做 score-aware 子查询合并（需重存子查询 rerank 分数，仅 multi39 post-hoc 诊断，不确认）；
>    D. 暂停新实验，等待真正独立 author/人工校准资源。
>    请排序并给停止条件；若选 B，同 author 结论能写到什么程度？若选 A，修完后还剩什么未解决必要条件？
> 4) 请指出我们知识储备/主次上的盲点：是否还有什么定义或实验设计问题被忽略（例如 hidden test contamination、chunk overlap duplicate evidence slots、answer-level vs retrieval coverage 的边界、LLM author 自偏好）？
> 
> 请输出：结论、逐项定义修正、必须重算/不能重算清单、优先级与停止条件、不能说的话。

---

## 顾问答复

## 结论

当前证据只能支持：在固定私有语料、固定检索流水线和 LLM synthetic query 条件下，作为**内部探索性 retrieval evidence coverage 结果**使用。它不能支持 confirmatory、跨模型、跨候选深度、跨文档库、human relevance 或 answer accuracy 结论。

定义问题分两类：

- **必须立即修，未修不得继续新实验或对外复用数字**：三套 anchor 规则未统一、normalizer 未冻结、unit 原子性与 all/any 语义、allowed source doc 域、m=0/空 acceptable 分母、candidate depth `B` 未进入 metric key、unit 与 doc 诊断被混称、lexical_support_presence 与 occurrences 自相矛盾、annotation schema 重复键和缺 `required_quotes`。
- **文档瑕疵但不会直接改检索数**：`27/28` stale 文本、registry 个别措辞。仍应进 v3 changelog，但不能覆盖历史记录；当前正确数字是 90 units = 89 exact + 1 whitespace_stripped。

正确做法不是原地改历史 JSONL。应当：

1. 规范文档可更新为 v3，但显式写 `supersedes`、生效日期、definition id；旧版保留可读。
2. 历史 annotation/results 原样冻结；另建 `v3` 派生文件或 sidecar，记录 `schema_version`、`definition_version`、`normalizer_id`、`anchor_type`、`allowed_doc_ids`、源文件 SHA、派生脚本、created_at、diff manifest。
3. `gold_keywords.occurrences` 不应原地补空。若按新 normalizer 计算，只写 `occurrences_derived_v3`，并注明是机器派生，不是原 annotator 记录。`lexical_support_presence="present"` 与 occurrences 空不是“补上 occurrence 就一致”：必须先定义 presence 是“作者声称有 lexical support”还是“机器在 allowed doc 中检出 anchor”。两者不同；在裁定前，12 条矛盾记录应从 lexical-support 分析中 quarantine，para24 缺字段应记 unknown/NA，不能默认 false。
4. 所有 metric output 加 `metric_id`、`B`、`k`、模型/reranker/index hash 和 definition version。规范应配可执行测试，不只写 prose。

---

## 逐项定义修正

记完整索引为 \(C\)，rerank/retrieval 候选池为 \(C_B\subseteq C\)，query \(q\) 在深度 \(B\) 下的 top-\(k\) 为 \(R_{B,k}(q)\)。以下必须版本化。

### 1. Normalizer

必须冻结一个唯一字符串函数；不能再同时保留 raw `.lower()` 与去空白作为规范。建议 v3 明确为例如：

\[
N(s)=\operatorname{remove\_unicode\_ws}(\operatorname{NFKC}(\operatorname{casefold}(s)))
\]

并记录 Python/Unicode 版本。旧实现的 `raw.lower()` 和 `re.sub(r'\s+','',s)` 只作为 `legacy_matcher` 供复现。是否采用 NFKC/casefold 前必须全库 audit；当前只证明了 raw-lower 与“去空白+lower”在旧 keyword 50 条上 0 diff，没有证明 NFKC/casefold 也 0 diff。不能把“0 diff”写成对所有 normalizer 的保证。

### 2. Anchor 与 acceptable_chunks

对每个 required unit \(u\) 单独定义：

\[
A_u(C)=\{c\in C:\ doc(c)\in D_u \land \operatorname{match}(N(text(c)),N(anchor(u)))\}
\]

其中：

- `anchor_type(u) ∈ {required_quote, gold_keyword}` 必须显式存在；不能把一个 query 的三套规则合成一个 `keyword` 公式。
- `D_u` 是该 unit 允许的 source doc 集合，通常 singleton。acceptable 只在 \(D_u\) 内搜索；全 corpus 出现只作 `outside_occurrence` 诊断，不得自动并入 \(A_u\)。若未来允许 any-doc evidence，必须另立 `any_doc` 版本和指标，不能混。
- quote 是 canonical evidence anchor；存在 quote 时不得把 keyword 与 quote 做 union，否则会放宽 acceptable、系统性抬高 recall。若两者不一致，报告两套版本或采用预注册的 quote-first，不能择优。
- 多个 gold keywords 时必须声明 quantifier 是 any 还是 all；不能靠“公式看起来像一个 keyword”隐含。
- `gold_chunks` 旧定义最多只能定义为 legacy query-level union；不能叫每个 unit 的 acceptable。query-level 可检索集合是 \(\bigcup_u A_u\)，但 full coverage 必须逐 unit 判定，不能用 union 代替 all。
- 本轮数据 quote 与 keyword 在 single24/para24 恰好同 chunk 集、outside occurrence=0，只说明**当前数据巧合一致**，不说明定义等价。

### 3. All required / unit recall / any-hit

定义 unit coverage：

\[
\operatorname{cov}_u(k;B,q)=1\!\left[R_{B,k}(q)\cap A_u(C)\ne\varnothing\right]
\]

这里 \(A_u(C)\) 在完整索引上定义；候选池 \(C_B\) 没把 acceptable chunk 放进 rerank，是检索 miss，不是 label 缺失。

- `all_required_units@k;B = 1[∀u∈U(q), cov_u=1]`，仅当 \(m(q)=|U(q)|>0\) 可定义。
- `unit_recall@k;B = (1/m) Σ_u cov_u`。必须同时说明是 micro（跨 query 汇总 units，如 66/78）还是 query-macro；两者不能混。CI 必须按 query 聚类，78 units 不是 78 个独立样本。
- `any_hit@k;B = 1[∃u, cov_u=1]`，这是 OR，不是 recall，更不是 all。它只是完整覆盖的必要非充分条件。
- `all_required` 对“在该 unit 模型下 top-k 覆盖全部 required units”是定义上的充分必要条件；它不是 answer correctness 的充分条件，也不证明证据独立。
- 同一 chunk 可以同时令多个 \(u\) 的 `cov` 为真，这是允许的，因为判定原子是 unit，不是 chunk。当前实现不要求 distinct chunk；若协议要“多跳必须不同文档/不同 chunk”，必须另加约束 `require_distinct_docs/chunks`，否则不能把 `all_required` 解释成独立多证据。需报告 `units_per_chunk_concentration` 或 `single_chunk_all` 作为诊断。

### 4. 全 corpus 出现 vs gold_doc 内 acceptable

`outside_occurrence(u)=1` 只表示 quote/keyword 在 \(D_u\) 外出现；它是索引重复/串库/歧义诊断。它既不是 acceptable，也不是覆盖。只有 \(doc(c)\in D_u\) 的匹配才进入 \(A_u\)。若未来出现 outside occurrence，不能以“retriever 找到了同文 chunk”直接算命中；必须先有版本化 source policy。

### 5. distinct_source_all

必须先定两种不同诊断：

- `doc_represented@k;B`: top-k 中存在任意来自该 source doc 的 chunk；
- `acceptable_source_represented@k;B`: top-k 中存在该 doc 的至少一个 acceptable chunk（任一 unit）。

建议 registry 明确 `distinct_source_all` 采用哪一种，并只作诊断。令 \(D(q)=\bigcup_u D_u\)：

\[
\operatorname{distinct\_source\_all}=1[\forall d\in D(q),\ \exists c\in R_{B,k}(q):doc(c)=d]
\]

在“任意 chunk 代表 doc”定义下，它对于 all required 是**必要非充分**：全部 unit 覆盖必然使每个 source doc 被代表，但一个 doc 的任意 chunk 出现不能保证其 quote 被覆盖；同一 doc 有多个 units 时更明显。它不等于 unit 覆盖，也不能当 multi-hop 成功的替代指标。

### 6. doc_first_occ_hit 与深度

`doc_first_occ_hit@k` 必须改名或加完整 key：`doc_first_occ_hit@k;B,reranker_id`。同时必须写清 target 是什么：

- 若是“文档内最早出现 anchor 的那个 chunk 必须进 top-k”，则
  \[
  T_u=\text{首个 occurrence chunk},\quad Hit=1[\exists c\in R_{B,k}(q)\cap T_u]
  \]
  其他 occurrence 命中不算。该定义会把“只检索到后续 occurrence”判 miss，是故意保守。
- 若是“top-k 最早出现任一 acceptable 的 rank”，那它是 MRR/hit 的一种，不是 doc first occurrence，不应同名。
- 候选池从 B=50 改到 B=100 会改变 \(C_B\) 和 rerank top-k，指标不必单调，且不是同一 pipeline 下可忽略的“深度设置”。B50 的 36/39 与 B100 的 35/39 只能作为两个预声明配置分别报告；没有 paired ranking 和配对检验时，不能说 B100 更差或 B50 更优。

同理，所有 `@k` retrieval 指标都受 B 影响；表中必须带 B 或由 run manifest 固定，不能只给 `@5`。

### 7. m=0 与无 acceptable chunk

- \(m(q)=0\)：`all_required` 在数学上是空集上的 vacuous true，但工程上必须返回 `NA`，从 all/recall 的分母排除并单列 `n_m0`。`any_hit` 也不应记 0 或 1 后混入均值；同样 NA。Unanswerable query 另立 abstention/answerability 指标。
- \(m>0\) 但某 \(u\) 在完整索引 \(C\) 中 \(A_u(C)=\varnothing\)：这是 label/index defect，不是模型 miss。必须在看结果前约定：
  - primary 分母只用所有 units 都有 \(A_u(C)\ne\varnothing\) 的 eligible queries，同时报告被排除数和题面；
  - 或保留 query 并把不可定位 unit 记 0（intention-to-evaluate），但必须同时报告 label-defect 数和两种敏感性分析。
  不能静默删掉“无法定位的 hard case”。
- \(A_u(C)\ne\varnothing\) 但 top-k 没找到，是正常 miss，记 0。

### 8. MRR/hit 多 acceptable 时的定义

若保留 MRR，必须明确是 query-level（最早命中任一 \(A_u\)）还是 unit-level（每 unit 最早命中后再平均），两者数值不同；且标明 B、k、是否截断。不能把 query-level any-hit MRR 叫 unit recall/MRR。

---

## 必须重算/改名与不能重算清单

### 必须做，但不需要新模型调用

1. **全量 canonical acceptable/unit mapping 重算**：用 v3 normalizer、anchor type、\(D_u\)、quote-first 规则生成每 query/unit 的 set hash，和 legacy 比较。然后对现有 rankings 重算 `all_required_units`、unit recall micro/macro、any-hit、distinct_source、MRR/hit 等所有依赖 acceptable/unit 的数。若 v3 与 legacy set hash 逐项相同，数字可保持，但必须附“canonical recompute identical”记录；不能只凭抽样 0 diff 宣布。
2. **重命名/重打 tag 所有 B 相关指标**，尤其 `doc_first_occ_hit@5;B=50` 与 `...;B=100`。结果文件把 `candidate_depth` 放到独立列不够，metric row 必须不可混淆。
3. **single24/para24 的 hit@5、lexical_support 相关数**：若 hit@5 是 acceptable/anchor-based，纳入 canonical 重算；若只是 doc-level，需明确。`lexical_support_presence` 12 条矛盾未裁定前，不重算也不得引用为支持率。
4. **multi39 baseline、decomposition 32/39、union 35/39、post-hoc 29/39、B100 baseline、unit recall、distinct_source**：全部在 v3 mapping 下重算或证明 hash 等价。预期多数不变，但“预期”不是审计结论。跨 B 的 28/39 相等不能合并成更强的重复证据。
5. **evidence protocol 数字更正**：当前应写 90 units 中 89 exact + 1 whitespace_stripped；27/28 若仅指旧子集必须标旧版本，不能作当前统计。
6. **schema 修复**：duplicate JSON key 必须由 duplicate-key-rejecting validator 拒绝；`answerability` 只保留一个语义字段或拆成 retrieval answerability/evaluation status；multi39 示例必须含 `required_quotes`。在 B 的 v3 annotation 上先跑 validator。
7. **occurrences 派生**：生成 `occurrences_derived_v3`，记录 normalizer/scope；保留原空值。不要将派生 occurrence 冒充原作者标注。

### 不能追溯重算/不能恢复

1. **没有保存 raw candidate ranking/score 时**：不能重算 B50/B100 的配对差异或任何新 k；只能保留原始 B-tagged aggregate。不能从汇总数反推“同深度归一化后”的结论。
2. **不能恢复原始 WorkBuddy 路由/锁定模型**：若 UI 回退且未记录模型，事后不能补成“同模型复现”；只能记 service snapshot/unknown。
3. **不能把机器补的 occurrences 说成原 annotation occurrence**。
4. **不能从 LLM-LLM consensus 推出 human κ、answer accuracy 或人类可接受性**。
5. **不能把单个 post-hoc union/score-merge 数当成可确认效应**。
6. **不能把 n=24 sanity hit@5 100/79.17 说成 non-inferiority**；无预注册 margin、n=24 无功效，且这不是 equivalence 设计。
7. **不能把未提供的 `heldout_prompt_audit.md` 当已审通过**：本审未看到其内容，B 以该文件无 critical failure 为硬门槛。

---

## 下一步优先级与停止条件

在 `heldout_prompt_audit.md` 审查之后，排序为：

**A → B → C → 外部确认 gate（D）**

### A：先做定义/标签冻结与全量重算（最高优先级）

理由：B 的 schema、分母、unit 语义、B 深度标签和 prompt/item 版本都依赖 A；A 不需要新模型调用，成本低，能先消除“数字是否改”的不确定性。未完成 A 就跑 B，会把 denominator/metric-name 错误复制到 n≈120，并造成事后修补。

**A 停止条件**：

- v3 规范唯一 normalizer、anchor type、allowed doc、unit quantifier、m=0/空 acceptable 策略、B/k key 已冻结；
- 全量 canonical set diff ledger 已生成；每个旧数字有 `unchanged/ changed/ invalid` 标记；
- schema validator 通过，duplicate key 被拒，multi39 required_quotes 完整；
- lexical_support_presence/occurrences 矛盾已裁定，未裁定的字段隔离；
- 所有结果表带 definition version 和 B；
- 仍有任何 unit 无 source doc、anchor 无法版本化、canonical mapping 无法复现、或 ranking 丢失导致数字不可审计，则不得启动 B。

A 完成后仍未解决的必要条件：独立 author/human、模型路由锁定、answer-level validity、隐藏污染控制、原始 ranking/score 归档、doc-level split、CLI/CI 审计。A 只能修内部一致性，不能修外部效度。

### B：同 author、新 item、n≈120 的预注册探索复现（A 通过后最高信息量）

可以补 B50/B100、same-k rewrite、decomposition 四臂，但必须：

- 新 item 密封抽样，不复用 multi39 调参；若仍用同一批 docs，只能声明“新 query、非新文档泛化”；要做文档泛化必须预注册 document-level holdout 并重算 index，不能混。
- 四臂同一批 item，预先指定**一个** primary contrast（例如同一 B、同一 k 下 decomposition vs baseline），其余为 secondary/exploratory；否则 multiplicity 会制造假阳性。
- B50/B100 分别报告，不混合、不把两次相等当重复确认；same-k rewrite 与 decomposition 也不得事后择优。
- 记录 prompt v2 hash、模型路由、时间、温度、index/chunk hash、retriever/reranker 版本。WorkBuddy 路由不可锁且中途漂移时，停止或只作 service-level 探索，不能叫固定模型复现。
- 样本量固定为 n≈120；分析用 paired item-level 效应量和 CI，按 doc 聚类；不得“做到显著就停”或“不显著加样本”。
- 若 prompt audit 有 critical、数据泄漏、schema 失败、路由漂移、预算/服务中断，停止；否则按预注册一次分析收尾。

**B 可写到的程度**：同 author、同模型服务/同 prompt 家族下的探索性复现、效应量和失败模式；可检验提示词/分解信号在**新 item 上是否仍同方向**，给后续确认设计做样本量估计。**不能写** independent confirmation、模型无关、跨文档库泛化、human-valid、非劣或 production improvement。

### C：score-aware 子查询合并（后置、纯机制诊断）

只在 A 后、且有子查询 rerank 分数可存时做；multi39 上限定为 post-hoc 单一诊断，不能迭代多种 merge 直到好看，也不能替代 B 的新 item 泛化。停止条件：按预声明 merge 规则跑完一次并报告，不再在同一 39 上追调。

### D：真正独立 author/人工校准 gate

D 不是可以靠“多跑点实验”绕过的 gate，而是**任何独立确认/人类相关性/answer accuracy/外部推广声明的前置条件**。若组织只需要决策级外部 claim，则 B 之后仍必须等 D；等待期间可把 B 标为探索性，不可把它冒充 D。

---

## 知识储备/主次盲点

除已列问题外，至少还有这些未解决或易被忽略：

1. **chunk overlap 与重复 evidence slot**：同一 quote 会在多个重叠 chunk 中出现。unit-level coverage 应只算一次，但 duplicates 会占 top-k 槽位、扭曲 MRR/hit 和 doc 诊断。必须报告每个 unit 的 acceptable chunk 数、重复率、overlap 参数，并禁止把多个重复 chunk 当多个证据。是否允许一个跨多个 required quote 的大 chunk 同时覆盖多 unit 要明文规定；若不允许，需 distinct-chunk/doc 约束。
2. **quote 跨 chunk 边界**：去空白子串要求 quote 完整落在单 chunk；若 chunking 把 quote 切断，\(A_u(C)=∅\)。必须审计“anchor 不存在”究竟是真缺证还是切块边界问题。
3. **hidden test contamination/作者泄漏**：synthetic author 看过文档、可能复制 quote/keyword，使 lexical anchor 与 query 构造耦合；同一 author 生成新 item 仍有分布内泄漏。新 item 必须密封，prompt 不得含旧测试答案/证据；若 API 服务可能留存数据，需记录隐私/训练使用政策，不能轻称 hidden test。
4. **LLM author 自偏好与 judge 共偏**：同一模型/同家族生成 query、回答、judge，会共享 lexical/style preference。LLM-LLM consensus 只证明模型间一致，不消除共享偏差，也不等于 human κ。至少需要跨家族 judge + 小样本人工校准；否则 answer pilot 只能叫 internal LLM preference。
5. **answer-level vs retrieval coverage 边界**：all_required/unit recall 只说明证据是否进 top-k；不说明答案是否使用证据、是否被反证、是否可回答、是否引用正确。未做答案级人工评估前，不能说 RAG accuracy 或 hallucination reduction。
6. **统计层级**：78 units 嵌套于 39 queries、再嵌套于 docs；unit recall 的 66/78 不是 n=78 独立样本。CI 和检验必须 query 聚类/doc cluster，multi-arm multiplicity 必须控制。exact McNemar p=.2188 只能作探索性描述，不能写 trend toward significance 作为证据。
7. **oracle 不可实现性**：union top50 oracle 35/39 是诊断上界，不是可部署方法；post-hoc union→rerank 29/39 是再选择结果，不能与 28 vs32 混成确认。
8. **m=0/unanswerable 与分母漂移**：若不同 arm 排除了不同 query，或空 acceptable 的 query 被静默删除，跨 arm 比较失效。所有分母必须相同并单列 NA/defect。
9. **候选深度可观测性**：不仅 doc_first_occ，任何 top-k 指标都依赖 reranker 的 candidate pool B。现在若不存 raw score/ranking，未来无法做同一 ranking 下的 cutoff 审计。
10. **模型路由不可锁**：WorkBuddy “均衡”回退会让同一 UI 下实际模型不同；DeepSeek 只能作同 author 复现，不能弥补独立 author。没有 route log 的“复现”不能归因于 prompt。
11. **field 语义重复**：`answerability` 在示例中重复说明 annotation 同时混了 “query 可否由证据回答” 与 “是否已评估状态”。应拆成 `retrieval_answerability` 与 `annotation_status`，否则 schema 会把 not_assessed 覆盖 answerable 语义。

---

## 不能说的话

- 不能说“定义修订已经证明所有旧数字不变”；只能说在当前审计子集 0 diff，必须在 v3 canonical set hash 和全量重算后才可写 unchanged。
- 不能说 keyword 规则与 quote 规则“等价”；只能说本轮 single24/para24 的 chunk 集暂时相同，未来会分叉。
- 不能说 outside occurrence=0 就可以不定义 source-domain；它只是当前数据现象。
- 不能说 `distinct_source_all` 等于 unit coverage 或 multi-hop 覆盖；它必要非充分，且取决于“doc represented”定义。
- 不能说同一 chunk 覆盖两个 unit 是两次独立证据；也不能在没有 distinct 约束时把 all_required 叫独立多跳验证。
- 不能说 B50 的 36/39 与 B100 的 35/39 是同一指标下的性能下降；必须写 `doc_first_occ_hit@5;B=...`，且无配对 ranking 不做优劣检验。
- 不能说 m=0 的 all_required 因 vacuous true 算成功；必须 NA/排除并报 count。
- 不能说 occurrences 空但 `lexical_support_presence=present` 的 12 条“已经补全一致”；未裁定前是矛盾标签。
- 不能说 evidence unit exact 是 27/28；当前 artifact 是 90 units 中 89 exact + 1 whitespace_stripped。
- 不能说 decomposition 32/39 vs 28/39 “显著提升”；p=.2188 且预注册为探索性，只能报 +5/-1、效应量与 CI。
- 不能说 post-hoc union→rerank 29/39、oracle 35/39 是确认性改进或可达上界。
- 不能说 single24/para24 的 n=24 sanity 证明非劣或等价。
- 不能说 LLM-LLM consensus 是 human κ、answer accuracy 或人类盲评。
- 不能说 B 的 same-author n≈120 是 independent confirmation、hidden test 泛化或模型无关复现；最多是探索性同 author 复现和效应量估计。
- 不能说未审阅的 `heldout_prompt_audit.md` 已通过，也不能把不可记录的 WorkBuddy 路由说成模型锁定。
