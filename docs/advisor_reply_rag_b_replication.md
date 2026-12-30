# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。A 阶段定义/标签冻结已完成（见 `definitions_v3_audit_report.md`、`canonical_v3_manifest.json`：9 文件 520 records/588 units，v3 canonical vs legacy 0 mismatch；schema validator 0 errors；`canonical_recompute_v3.json` 重算 B50/B100/decomp/oracle/single/para 与旧数一致；doc_first 改 B-tagged docrank；旧 keyword outside occurrence 200/368 仅诊断；single24 12 条 lexical contradiction quarantine；x21 old77 defect/ineligible）。现在按你 A>B>C>D 的顺序拟执行 B：**同 author、新 item、n=120 的四臂探索性复现**，不是独立确认。请严格审查以下预注册草案，指出必须修改项/停止条件；不要客套。
> 
> 拟议 B 设计：
> 1) 数据与采样：从 v2_77 (77 docs/7317 chunks) 重新取**未出现在任何旧 annotated acceptable/quotes、也未出现在任何此前 heldout 候选/尝试源文本中**的 eligible chunks；固定 seed=20261226，eligibility: chunk 文本长度 120–600、alnum>=80、pipe<=0.12、braces<=0.08、对旧 quote 无去空白子串重合、两段来自不同 doc；生成 140 对候选（`sealed_sources_b.json`，60 docs 参与，doc 最多 7 对；已冻结 hash `1a1028...`）。候选源文本不进入任何检索/分解结果之前即冻结。
> 2) 作者：用 DeepSeek advisor API (`deepseek-v4-flash`, domain=other; 与 multi39 author 同家族、相同 provider，**不是独立 author**)，使用中性修正版 prompt v2（`sealed_b_author_prompt_template.md` hash `0752b1...`；不含 RAG/评测/分解字样；不强制双子问；quote1/quote2 逐字/忽略空白、去空白 20–120 Unicode 字符；只输出 JSON 数组；每批 10–15 对；API temperature/seed 由服务默认并记录 metadata）。每批输出按冻结规则验证：usable=true、pid 对齐、quote1/2 在各自源 chunk 中 N_v3 匹配、N_v3 长度 20–120、无 H/Q/文本1/2/A/B 指代、query 不整段包含 quote、query 与源文本最长公共子串报告并在 >30 字符时剔除、两 unit 各自 acceptable nonempty、不同源 doc、重复 pid 剔除。计划保留前 120 个有效 item（若有效>120，固定 seed 随机抽 120；若<120，按同一采样规则补新鲜 source pairs，不按结果择优）。生成 query/quote/acceptable 后冻结 `sealed_b_queries.jsonl` 与 hash，之后才允许任何检索/分解。
> 3) 分解臂（冻结原方法）：WorkBuddy UI 模型 MiniMax-M4，使用冻结 prompt `sealed_b_decomp_prompt_template.md` hash `65732e...`（同 multi39 decomp prompt），每条 query 只分解一次；每次任务输出必须页面显示 MiniMax-M4；若路由不可锁/显示不同，则停止并标 service-level unknown，不冒充固定模型。k∈{1,2}；k=1 按定义回退原 query baseline top5；k=0/空/非法/API失败按 ITT 回退 baseline top5 并报告 invalid/fallback，不人为记 0。
> 4) same-k 完整 query 改写安慰剂：对每条 decomp k=2 的 query，用同一 MiniMax-M4、冻结 `sealed_b_rewrite_prompt_template.md` hash `0932b8...` 生成恰好 2 条**完整问题改写**（保留两方面、实体/数字/约束；不拆成原子子问）；k=1 的 query 按同规则回退 baseline；改写输出在**任何检索之前**生成并冻结 `sealed_b_rewrites.jsonl` 与 hash。Rewrites 合法性：长度>0、不出现子问数组结构/数=2、保留原实体数字（自动审计+报告）。
> 5) 四臂（同一批 120 item，同一 corpus/embedding/BM25/RRF/reranker BGE-reranker-base；GPU 或均 CPU 同一脚本，将记录 device/versions；均为 top5）：
>    - A0 baseline：原 query B=50 → rerank top5。
>    - A1 matched budget：原 query B=100 → rerank top5。
>    - A2 decomp：k_i 个子查询各自 B=50 → rerank top5，冻结 round-robin merge（S1r1,S2r1,S1r2,S2r2,S1r3，去重，不足用原 baseline top5 补；k=1 回退 baseline）。
>    - A3 rewrite placebo：k_i=2 时两条完整改写各自 B=50 → 同 round-robin merge（不足用 baseline补）；k=1 回退 baseline。
> 6) 主 endpoint/统计（唯一 primary）：A2 vs A0 的 held-out `all_required_units@5;B=50`（v3 canonical N；paired exact McNemar two-sided α=.05）；按 query cluster bootstrap 95% CI（5000）；同时报 query 级/文档对 cluster bootstrap 敏感性、b 与 c、unit recall micro/macro、any_unit、distinct_acceptable_source_all、doc_represented、k 分布、fallback/invalid、slot 来源审计。Secondary：A1 vs A0、A2 vs A1、A3 vs A0、A2 vs A3，全部标 exploratory 并 Holm/BH 校正（不作为确认）；不做中途看结果/加样本；不按结果选 merge/prompt/k。n=120 固定：按 multi39 观测 discordance (5/39,1/39) 模拟 exact McNemar power≈0.806（n=90 0.652、n=140 0.868）。
> 7) 限制与不能说的话：同 author 分布、非独立 author/human blind；仅 item-level 新题，非新文档/跨 corpus 泛化；prompt 修正后分布可能不同于 multi39；WorkBuddy 是 UI 服务、模型版本若不可锁定只能 service-level 探索；retrieval coverage 非 answer accuracy；n=120 若不显著不能叫 non-inferior/无差异；不声称 SOTA/生产提升。
> 
> 请回答：
> 1) 这个 B 是否已满足你 A 通过后的最低门槛？哪些必须修改（采样/doc cap7、n=120 vs 140、primary/power、same-k rewrite 定义、ITT、分母、GPU device、作者/重写 prompt）？
> 2) 同 author 的 n≈120 四臂，能写到什么强度？是否值得做，还是直接等独立 author gate D？
> 3) 多选题/二选一：same-k rewrite 应与 decomp k 相同并在 k=1 回退 baseline，对吗？改写 prompt 会不会反过来把完整问题拆成两个子问？如何自动/盲审防偏？
> 4) 请列出必须冻结的 hash/manifest、门控停止条件、以及若主结果 p≥.05 或 A3 胜 A2 时如何收尾（防止事后追调）。
> 5) 我们还有什么定义/充要条件或优先级盲点？
> 
> 请给严格结论与最小修正清单。

---

## 顾问答复

**结论：按现稿不能开跑。** 它作为“同 author 家族、改版 prompt、新 item”的探索性复现方向成立，但还不是可执行的 B；至少存在模型不可锁、采样/文档聚类、主检验独立性、语义资格审计、A3 对照定义与回退、检索环境锁定六类 P0 缺陷。n=120 本身不是核心问题，140 也不是分析样本量。

---

## 1) 是否达到 A 后最低门槛；必须修改项

未达到。必须修改如下，未改完不应生成任何 B author/检索结果。

### P0-必须改

1. **“同 author”标签过强，模型/API/解码未锁死**
   - `deepseek-v4-flash`、provider 同家族不等于同 author；尤其 prompt 已改成 v2，且 temperature/seed 用服务默认。只能先写成“same author model family + revised neutral prompt”，除非能证明与 multi39 的模型快照、端点、prompt 作用、解码参数等价。
   - 必须锁定确切 model snapshot/version、endpoint、temperature/top_p/seed（若服务不能暴露版本，则只能标 service-level author，不可称同 author）。
   - 固定 batch size（不能“10–15”）、批顺序、重试规则。技术传输失败可重试；验证失败不得重写 prompt 再试。保存 raw request/response 和 metadata。
   - 若 multi39 的解码设置未知或不同，必须改标签，不能把 prompt v2 结果写成同 author 精确复现。

2. **采样规则有内部矛盾和依赖风险**
   - “保留前 120 个有效”与“有效>120 随机抽 120”矛盾。必须改成：冻结候选池→对全部候选做 author→按预注册过滤→在全部有效中固定 seed 随机抽固定 N；不得按批次先后截取。
   - 若有效<120，补充不能在看到结果后临时找源文本。应**预先冻结备用 source-pair 池**、补充块大小、seed、最大补充轮次；补到固定 N 或达到最大上限后停止。不得因下游检索结果补样。
   - 排除旧 acceptable/quotes、旧 heldout 候选/尝试源文本要落成可核查的 ID/文本 hash 清单，并做近重复/重叠窗口排除；只比 chunk ID 或精确子串不够。
   - `doc 最多 7 对` 可以保留，但必须承认共享文档造成强聚类；当前却用独立 item 的 exact McNemar 做主检验，不匹配。最小修正：分散到全部 77 docs、doc 参与上限降到 ≤4（或至少显著低于 7），并把主要推断改为文档聚类稳健。若做不到，就不能把 exact McNemar 当 primary。
   - 还应排除候选之间的近重复 chunk/quote，避免同一文本换窗口变成多个 item。

3. **语义资格审计缺失**
   现规则只验证 quote 逐字、长度、acceptable 非空、不同 doc、LCS 等，但不能保证“两道题确实都需要两个源 chunk”。必须增加冻结前的盲审/独立复核：
   - query 是自然可检索问题；
   - 两个 source/acceptable unit 都是回答所必需，不能只靠其中一个完成；
   - query 不直接泄漏 quote/acceptable/source 长片段；不能是源文本机械改写；
   - acceptable 确实支持该 unit，不是泛词。
   - 需要预先规定失败率阈值和剔除规则。系统性失败（如 both-required 审计失败>5–10%）应停止并重做 prompt，不得在检索后补标。
   - query 防泄漏阈值要收紧：quote 最短 20 字符时，“不整段包含 quote + LCS≤30”仍可泄漏近 20 字符。应预先规定归一化后的 quote 不得成为 query 子串，且与源 chunk 的 LCS 同时满足绝对/相对阈值。

4. **主检验的独立性假设不成立**
   - 120 item 来自约 60 docs 且 doc 复用，author 还按批生成；item 不是独立样本。exact McNemar 的独立 discordant-pair 假设被破坏；doc-pair bootstrap 也不能处理共享单个 doc 的依赖。
   - 必须预注册 cluster-aware primary：至少按 source-doc 多重聚类做稳健配对检验/多向 cluster bootstrap，报告有效样本量和设计效应；author batch 作为敏感性聚类。query bootstrap 只能作未聚类展示，不能当唯一 CI。
   - 若无法实现文档聚类推断，主结论只能报点估计和未校正 CI，不能以 exact McNemar p<.05 作主要推断。

5. **A3 的“placebo/合法/失败回退”未定义完整**
   - 同 k 改写方向正确，但它是**主动对照**，不是 placebo。必须改名并解释：它控制 k 与候选预算，但不控制改写带来的词汇多样性。
   - 必须明确 rewrite 只接收原 query，不接收 decomp 子查询内容；k 由 decomp 决定。k=1 时与 A2 一样回退 A0 baseline。
   - decomp k=2 但 rewrite 非法/API失败时，必须预注册回退。建议回退到 A0 baseline（不得回退到 A1 B=100，也不得记 0，不得重试择优），并单独报告 rewrite invalid/fallback。
   - 自动审计不能只查“两个字符串”。JSON 两元素数组既可表示两个子问也可表示两个完整改写，结构本身无法区分。必须做语义保留审计：每条改写是否单独保留原问题的两方面、实体、数字、否定/比较/范围约束，而不是两条互补子问。建议全量或预注册抽样的双人盲审、随机顺序、看不到 decomp 内容和检索结果，分歧裁决；自动审计只作初筛。
   - 若系统性子问化或实体丢失超过预注册阈值，停止 A3，不得看结果后改 rewrite prompt。

6. **ITT、分母和回退要写死**
   - 主分母必须是冻结后的全部入选 item 数（含 decomp/rewrite invalid、k=1、API失败回退者），不是 complete-case。所有 invalid/fallback 按 A0 baseline 进入 A2/A3 ITT。
   - 同时报 per-protocol，但只能次要。不得因 fallback 多而事后改分母。
   - 主 endpoint 仍为 A2 vs A0 的 item-level `all_required_units@5`，但要先冻结 acceptable occurrence map 和 top5 tie-break；不能检索后再决定哪个 occurrence 算命中。

7. **检索环境不能“GPU 或 CPU二选一”**
   - 预先固定 CPU 或单一 GPU UUID；固定 CUDA/cuDNN/PyTorch/transformers、模型 revision/hash、tokenizer、batch size、max length、dtype、tie-break、随机种子和确定性开关。所有臂同环境同脚本运行；运行中 device/版本变化即停。
   - 固定 BM25 tokenizer/stopwords/k1/b、embedding revision、RRF 参数、reranker revision、B 的定义。
   - round-robin merge 必须写完整：k=2 时按 `S1r1,S2r1,...,S1r50,S2r50` 合并、按 chunk ID 去重保留首次、候选池上限、何时用 baseline 补、先补后 rerank 还是 rerank 后补、以及 rerank top5 的 tie-break。现稿的省略写法不能执行。

### 非 P0 但需改

- secondary 5 个比较必须预先选定一种校正（建议 Holm 固定 family；BH 只能作敏感性），不能写“Holm/BH”。
- power≈0.806 只适用于“无文档聚类、无 attrition、multi39 点估计、prompt 不变”的乐观情形。必须给 b/c 敏感性、k=2 暴露比例、fallback 比例和聚类设计效应下的 power；不能把 0.806 当门槛。
- n=120 vs 140：**140 是 author 前候选缓冲，不是分析 n。** n=120 作为探索性固定样本可以保留，但必须承认聚类后有效 power 更低；不要把 140 说成 n=140。如果所有 140 都有效再随机扔掉 20，只会浪费信息；要么固定目标 120，要么预注册固定目标 140 并预冻更多候选，不能临时决定。
- 需预注册 k=2 最低暴露比例/fallback 最高比例作为可行性门槛；若 k=2 太低，A2 ITT 基本等于 A0，主比较没有信息。阈值应在看结果前按 power 计算写死。

---

## 2) 同 author、n≈120 四臂能写到什么强度；是否值得做

**能写到的最高强度：**
- “在同 author 模型家族、修订中性 prompt、同一 corpus/v2_77、新 item、同检索栈下的探索性内部复现/可行性实验。”
- 可报点估计、配对 discordance、聚类 CI、fallback/attrition，并用作假设生成或给 D 估样本量。

**不能写：**
- 独立复现、独立 author 验证、确认性结论、non-inferiority、无差异、 superiority、SOTA、生产提升、跨文档/跨 corpus 泛化、人类盲法验证。
- 即使 p<.05，也只能说探索性信号；若 A1 或 A3 不差于 A2，更不能把结果归因于“分解结构”。

**是否值得：**
- 若目的是**降低 D 的工程风险**（模型路由、prompt 稳定性、both-required 审计、k=2 比例、fallback、discordance 估样本量），值得，但先修 P0；否则会浪费 120 条。
- 若目的是替代 D 或据此声称确认性有效，**不值得，直接等独立 author gate D**。
- 若 WorkBuddy UI 模型无法显示/稳定 MiniMax-M4，或 author API 版本无法锁，最多做小规模 service-level QA，不建议直接烧 120 条正式四臂。

---

## 3) same-k rewrite 与防“反拆子问”

**是。** same-k 应以 decomp 的 k 为准：
- k=2：A3 两条完整问题改写，各 B=50，同 merge，同 top5；
- k=1：A2 已按定义回退 baseline，A3 也必须回退 baseline，不能生成一条改写来补偿；
- decomp invalid/fallback：A3 同样按 A0 baseline ITT；
- decomp k=2 但 rewrite invalid：预注册回退 A0 baseline，报告 invalid，不重试。

**会反向拆成两个子问。** 风险真实存在，尤其 prompt 若出现“two questions / split / subquery / atomic”等词。防偏必须同时做：
- prompt 只接收原 query（不接收 decomp 输出），要求“两条各自独立、完整、保留原问题全部实体/数字/约束的改述”，明确反例：不得一条只问 A、另一条只问 B；
- 自动检查：恰为两条非空字符串；每条都含原 query 的数字/引号实体/关键约束；报告两条相似度、长度、实体覆盖；不得以“数组长度=2”判断是否子问，因为两种输出结构相同；
- 盲审：对改写做双人/独立评审，随机顺序、隐藏 decomp 内容、臂标签和检索结果；判定每条是“完整问题”还是“互补子问”，以及是否遗漏约束。全量 n≤240 条可做，不做随机 LLM 同家族自判替代；
- 预先规定失败率阈值和 fallback；超过阈值停止 A3，不得检索后改 prompt。

---

## 4) 必须冻结的 hash/manifest、停止条件、收尾规则

### 必须冻结
- A 阶段：`definitions_v3`、canonical manifest、validator、recompute、旧排除清单及 hash。
- Corpus/index：77 docs/7317 chunks 的 ID 与文本 hash、chunk 脚本；embedding/BM25/RRF/reranker 的精确 revision、tokenizer、参数；device/UUID、CUDA/驱动/库版本；检索脚本 hash。
- 采样：候选 source pair manifest（已给 1a1028…）、排除/近重复清单、doc incidence、seed、采样/补充代码 hash。
- Author：prompt hash 0752b1…、模型/端点/参数/raw outputs hash、batch 分配、验证代码 hash、过滤日志、最终 120 item manifest、acceptables occurrence map、语义审计表。
- Decomp：prompt hash 65732e…、每 query 一次生成的 raw output、模型显示/时间戳、parser/validator、k/fallback manifest。
- Rewrite：prompt hash 0932b8…、raw output、自动审计、盲审随机表/评分、adjudication、fallback manifest。
- Retrieval/analysis：四臂脚本、merge/fallback 代码、各臂 top5 列表 hash、分析计划 hash、bootstrap seed、secondary 校正 family、排除/attrition 表、最终报告全部 deviation。

### 停止条件
- A canonical/validator/旧排除 manifest 不符；
- 候选源文本与旧 quote/旧 heldout/近重复重合，或 hash 不符；
- author 模型版本/端点/参数不可锁且你仍要声称同 author；
- author 验证后可用 item 不足，且在预冻备用池/最大补充轮次内仍不能达到固定 N；
- 语义审计系统性失败（both-required、泄漏、泛 acceptable）超过预注册阈值；
- WorkBuddy 页面显示不是 MiniMax-M4 或发生切换；若仅“显示但不可锁底层版本”，只能继续为 service-level unknown，不能称固定模型；
- rewrite 系统性子问化/丢实体/丢约束超阈值，或 A3 fallback 比例超阈值；
- 检索模型/device/库版本变化，或重复运行 top5 hash 不一致且不能解释；
- k=2 暴露比例低于预注册可行性门槛，导致主 ITT 比较无信息；
- 任何看检索结果后的补样、改 merge、改 prompt、改 B、改 k、改分母。

### 主结果 p≥.05 时
- 只能报“未观察到统计上明确的探索性信号/CI 仍包含何种差异”，**不能称 non-inferior 或“无差异”**。
- 报 b/c、聚类 CI、fallback、attrition、k 分布、A1/A3/A2 关系。
- 不加样、不换 seed、不改 endpoint、不删 fallback、不换 merge。收尾为 B 阴性/不确定；若要扩大样本，必须新建预注册 B'，不能把 B 延长伪装成同一次。
- D 的 go/no-go 应预注册：例如主效应方向为正、cluster-aware CI 下界>0、A2>A1、A2>A3、且 fallback/k 暴露达标才建议进 D；否则停止或重新设计。p≥.05 默认不因“差一点”进 D。

### A3 胜 A2 时
- 不能声称 decomposition-specific benefit；这提示“完整改写+同 k 检索”至少不差于拆分。
- 检查 invalid/fallback、k 分布、实体保留、两条改写相似度、token 长度、rewrite 是否真的完整；但这些只能解释，不能检索后改 rewrite prompt 重跑。
- 若 A1≥A2，也说明 matched budget/原 query 已解释效果，不再把 A2 当分解机制证据。
- 结论收为“分解相对完整改写无优势/不确定”，停止把 D 作为 decomposition 验证；若要继续，必须重新设计带 exact-duplicate/active-control 的新协议。

---

## 5) 仍存在的定义/充要条件/优先级盲点

优先级从高到低：
1. **文档聚类与设计效应**：这是当前最大统计缺陷；doc cap7 + exact McNemar 不可接受。
2. **k=2 暴露率与 fallback 率**：若 decomp 大多给 k=1，A2 ITT 接近 A0，n=120 名义样本不等于有效暴露。
3. **“同 author”定义**：模型+prompt+解码任一不同就不是精确同 author；必须降级标签。
4. **A3 是 active comparator 不是 placebo**；缺少 exact-duplicate 或更严格的结构对照，因此 A2 vs A3 也不能完全隔离“拆分结构”。
5. **acceptable 泛化/外部 occurrence**：旧实验已有 outside occurrence 问题；B 必须在冻结 occurrence map 后报告 occurrence 分布，并做“仅源 chunk 命中”敏感性，否则 all_required 可能被泛匹配抬高。
6. **主指标地板/天花板**：`all_required_units@5` 需要两个不同 doc 都在 top5，基线成功率可能很低；power 不能只看 multi39 discordance，必须看绝对 base rate、k=2 率和 fallback。
7. **query 泄漏阈值偏松**：20–30 字符 quote 可绕过“整段包含+LCS>30”。
8. **author batch/time 漂移**：固定 batch、批次顺序、时间戳；若服务版本漂移即停。
9. **reranker 确定性/tie**：未写 top5 tie-break 和重复 chunk 去重，可能改变 endpoint。
10. **secondary 校正 family 未定**、无预注册最小有意义效应；导致事后解释空间过大。
11. **无盲法语义审计**：只有自动验证不能证明“两个 unit 都是必需”；同家族自动 judge 不能替代盲审。
12. **D 的独立 author gate 不应由 B 替代**：B 即使显著，也只是决定是否值得做 D。

### 最小修正清单（P0）
1. 锁定 author/decomp/rewrite 模型、版本、解码、batch、重试；不能锁则降级标签或停。
2. 重写采样：冻结排除/近重复清单、预冻备用池、固定 N 的随机选择；降低 doc 复用或预注册文档多重聚类主推断。
3. 加 both-required/泄漏/acceptable 语义审计并在检索前冻结标签与 occurrence map。
4. exact McNemar 降为未校正描述；主推断改 cluster-aware。
5. A3 明确为 active comparator；只读原 query；same-k；invalid 回退 A0；做完整问题/实体保留盲审。
6. ITT 分母固定为冻结 N，所有 fallback 进主分析；secondary 固定 Holm 或 BH。
7. 固定 CPU/单一 GPU 与环境；写死 merge、top5 tie、fallback。
8. 预注册 k=2/fallback 可行性门槛、power 敏感性、以及 p≥.05 和 A3>A2 的收尾规则。
