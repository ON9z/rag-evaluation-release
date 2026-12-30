# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请严格审查一个针对 multi-evidence top-5 完整性的创新方法设计，找定义/充要条件/对照/功效/过拟合问题。不要客套。
> 
> 背景（2026-12-24，77 篇私有文档、multi39 39 条 advisor-authored synthetic 并列双源 query，78 required quote units；非人类盲测）：
> - 现有最强 baseline：BGE-reranker-base 在 RRF top-50 重排取 top5，`all_required_units@5`=71.79%，`required_unit_recall@5`=84.62%；same top50 候选 `all_required_units@50`=82.05%。mmarco rerank all@5=5.13%（top50 同 82.05）。BM25 all@5=64.10、RRF=28.21、dense=2.56。
> - qcover 启发式（top50 内按 query token 覆盖+rank 贪心选5）已证为 post-hoc：BGE 71.79→74.36（1/39，不显著），mmarco 5.13→25.64（仍远低于 BGE）。
> - 新假设：问题在于**单条复合 query 的稠密/rerank 表示被两个子问题混合**；把每条 query 拆成原子子问题（只给 query，不给 doc/gold），每个子查询独立跑同一 BGE+BM25/RRF/rerank top50→top5，再把子查询 top-5 按某种合并规则（如 round-robin 或 RRF-like 跨子查询）选 5 个作为原 query 上下文。文献：TRACE-RAG/DID/TREC RAG 2025 用 query decomposition 处理多 aspect；但也有生物医学消融称无约束分解引入无关子问题、性能降15.5。
> - 计划：WorkBuddy MiniMax-M4（独立于 query 作者/生成器 DeepSeek）对 multi39 每条 query 生成原子子问题（不调数量？允许1-3个，必须无外部知识）；再对子问题跑同一 corpus/pipeline（BGE embedding+BM25+RRF+BGE rerank），记录每个子查询 top50/rerank top5；测试固定合并策略（不调超参：每个子查询 top1/2 轮询 + 剩余按跨子查询 RRF rank 补；另报不合并的 per-subquery oracle/coverage）；在 multi39 上与 baseline BGE top5 配对比较；并测 single24/para24（若分解器返回单子问题应等价 baseline，或单证据伤害检查）。
> - 重要：每个子查询独立 top50 会让候选预算翻倍（vs baseline top50），所以必须报候选池大小/预算不等价、oracle/subquery ceiling、以及是否用同一总候选预算对照。
> 
> 请回答：
> 1) 该设计是否合理创新/是否被分解器偏差或预算不对称污染？需要哪些预注册/对照（同总候选预算？子查询数量控制？分解器固定？）。
> 2) 定义与充要条件：多证据 all_required_units@5 在此方法下怎么定义；合并规则如何避免 selection bias；哪些必要/充分条件被混淆（子查询是否必须对应 gold unit？token coverage vs semantic unit）？
> 3) 应报哪些指标/基线：baseline BGE top5、BGE top5 on 2x budget random? oracle@5 from union top50、subquery oracle、per-subquery recall、abstain/可答？是否需要在 single/para 上做非劣？
> 4) 给出优先级与停止条件：值得做吗？最小可行实验与不能说的话。

---

## 顾问答复

**结论：当前设计只能作为探索性机制诊断，不能作为确认性创新。核心污染不是“分解器是否独立厂商”，而是预算不对称（k×50 vs 50、k 次 rerank）、k 可变、合并规则事后可选、以及用 gold 映射/子查询 oracle 反过来证明分解正确。若不预注册并做同总预算对照，结论不可信。**

## 1) 合理性、污染与预注册/对照

### 合理之处
把复合 query 的稠密/rerank 表示混合问题拆成子查询，再在 final top5 上做合并，机制上可检验。真正的新意只能是：**在严格同总候选/同 rerank 预算下，分解+固定合并能否超过单 query BGE top5 的 multi-evidence 完整性**。Query decomposition 本身不新，TRACE-RAG/DID 等已覆盖；当前不能把“分解器换了厂商”当创新。

### 致命污染
1. **预算不对称**：每个子查询独立 top50，k=2/3 时总候选 100/150、rerank query-doc 对数也 2/3 倍。拿这个和 baseline top50→top5 比，等于把检索深度和 rerank 次数都加上去。必须报同总候选/同 rerank 成本对照。
2. **k 可变本身是信息泄漏/选择变量**：允许 1–3 个，k 分布可能和 query 表面结构、难度、是否双源相关。k=2 的 multi39 相对 k=1 的 single/para 不只是“分解更好”，而是“多查了几次”。必须按每条 query 的实际 k 做 matched-budget baseline。
3. **分解器偏差**：WorkBuddy MiniMax-M4 与 DeepSeek 不同厂商不等于无偏。LLM 会按表面连词拆、会补常识、会改写约束/否定/比较关系、会因 prompt 知道“多证据”而固定输出 2 个。必须模型版本锁定、temperature/seed 固定、只看原始 query、不看 corpus/gold/数据集名、不提示“multi-evidence/两条证据”。所谓“无外部知识”不能靠 prompt 保证，要审计新增实体/约束。
4. **合并规则选择偏差**：round-robin top1/2、RRF-like、跨子查询 rank、去重计数、tie-break、子查询顺序都是超参。不能看 multi39 结果后选最好规则。必须先定一个 primary merge，其余全部 exploratory。
5. **小样本过拟合**：n=39，qcover 已证明 1/39 不显著。任何 1–3 条 query 的改动都是噪声；不能根据 multi39 单条失败改 prompt/merge。

### 必须预注册/对照
- **固定**：模型版本、prompt、温度/seed、k 上限、非法分解处理、fallback、去重、tie-break、primary merge、primary endpoint、统计检验、排除规则。
- **盲化**：分解器只拿原始 query；评估脚本不看分解器；不得用 gold 决定子查询数或合并权重。
- **预算对照至少两套**：
  1. **固定总预算 B=50**：k 个子查询按预注册均分/配额分这 50 个候选，总 rerank 50；对原 baseline top50。
  2. **固定每子查询 top50 的 matched-compute**：对每条 query 用其实际 k，baseline 单 query 跑 B=50k 的 RRF 重排 top5；同时报 B=50 曲线和 B=100/150 曲线。  
  主结论必须在预注册的一套里成立；不能拿 50 vs 50k 当主结论。
- **同 k 多查询安慰剂**：用 k 个同义改写/固定模型改写的原 query，按同 merge、同预算跑，用来分离“分解语义”与“多查几次”。不要用“随机候选”当预算对照；随机抽候选只增加方差，不是公平预算基线。
- **分解质量审计**：k 分布、空分解/超上限率、新增实体/约束率、原 query 是否被合取子问题重建、重复子问题率。非法分解按失败计入分母，不得剔除。
- **统计**：query-level 配对 exact McNemar；单位级 recall 必须按 query cluster bootstrap，不能把 78 units 当独立。基线 28/39；要显著改善，若零损失也至少需要 6 条“仅新方法成功”的 discordant（b=6,c=0 时双侧 exact p≈0.031；b=5,c=0 p≈0.0625）。有损失则更多。

## 2) 定义与充要条件

### 定义
对 query q，预注册 gold quote unit 集 \(U(q)\)，本数据 \(|U|=2\)，共 78。final top5 为 \(S(q)\)，大小≤5。覆盖关系必须是预注册的：同一文档/chunk 内 exact/normalized quote span 命中；若允许语义等价判定，必须盲评并预注册。不能事后改“命中”。

\[
all\_required\_units@5(q)=1[\forall u\in U(q),\exists d\in S(q): d\ covers\ u]
\]

\[
required\_unit\_recall@5(q)=\frac{|\{u\in U(q):\exists d\in S(q),d\ covers\ u\}|}{|U(q)|}
\]

若任务真是“并列双源”，还必须加 **distinct-source 条件**：存在 \(d_1\ne d_2\in S\) 分别覆盖两个 unit。否则一个文档同时含两个 quote 会被算完成，但不再是 multi-source completeness。建议同时报 simple coverage 和 distinct-source coverage。

新方法下，最终 \(S_M(q)\) 是合并后的原 query top5，不是“每个子查询各自 top5”，也不是“所有子查询都命中”。中间量另报：子查询候选 \(C_i^{(50)}\)、子查询 rerank top5 \(R_i^{(5)}\)、并集 \(C_\cup=\cup_i C_i\)、\(R_\cup=\cup_i R_i\)。

### 必要/充分条件不要混淆
- **实际成功充要条件**：final \(S_M(q)\) 覆盖全部 \(U(q)\)（若双源则含 distinct-source）。这是唯一的 final 成功定义。
- **分解法成功的必要候选条件**：并集候选池里存在一个≤5 文档的覆盖集。否则任何 merge 都不可能成功。注意这只是候选必要条件，不是 top5 成功充分条件。
- **merge 充分条件**：候选池含覆盖集，且 merge/rerank 把某个覆盖集选进 final top5。若每个 unit 都落在某子查询的 \(R_i^{(5)}\) 且 merge 强制纳入这些文档，则是充分条件；但这不是必要条件。
- **“子查询必须对应 gold unit”不是必要条件**：一个子查询可同时召回两个 unit；一个 unit 也可由多个子查询召回；gold unit 是答案证据，不必然等于 query aspect。用 gold 给子查询做一对一映射只能做 oracle 诊断，不能做方法依据，更不能用来选 merge。
- **token coverage 既非必要也非充分**：token 重合高可没有语义 unit；语义命中可零 token 重合。qcover 已显示 token 覆盖启发式只多 1/39，不显著。需要的是 query 语义忠实分解 + gold unit 的实际覆盖，不是 token 覆盖。
- **“每个子查询 top5 都有东西”不充分**：额外/幻觉子查询会占 slot，反而破坏最终完整性。

### 合并规则避免 selection bias
预注册唯一 primary merge：明确是 top1 还是 top2 轮询、子查询顺序、重复文档算一次还是多次、RRF 常数、跨子查询归一化、tie-break、union<5 是否补。报告 slot audit：final 5 个 slot 来自哪个子查询、重复率、与 baseline top5 重叠、被额外子查询占用的 slot 数。多个 merge 只能探索性报告并标 multiplicity，不能选最优当主结果。

## 3) 应报指标/基线

**Primary**：
- final query-level `all_required_units@5`，配对差、exact McNemar、query bootstrap 95% CI。
- `required_unit_recall@5`，按 query cluster bootstrap。

**Baseline/对照**：
- 原 BGE top5 on top50：28/39，recall 66/78。
- 同预算 BGE top5：按每条 query 的 k，跑 B=50k 单 query RRF→BGE rerank top5；另报 B=50/100/150 曲线。**不要 random 抽候选。**
- 原 baseline top50 oracle：32/39（在此 2-unit/query 下，top50 全含基本等价于从 top50 可选出≤5 覆盖集；若 distinct-source 另算）。
- 新方法两个 oracle：
  1. 子查询 top50 并集 oracle：∪\(C_i^{(50)}\) 中能否选≤5 覆盖全部 unit（检索上限）。
  2. 子查询 rerank top5 并集 oracle：∪\(R_i^{(5)}\) 中能否选≤5 覆盖全部（merge 上限）。  
  两者与 final 的差分别是“检索/分解损失”和“合并损失”。
- `per-subquery recall@5/@50`：只能报“任一子查询命中该 unit”的 union coverage，以及 gold-oracle 映射下的诊断值；必须注明 k 越多越容易虚高，不能当主指标。
- 分解质量：k 分布、invalid/abstain、新增实体/约束率、重复率、原 query 重建忠实度。
- 候选池审计：总检索数、总 rerank 对数、并集大小、重复率、每子查询贡献 slot。
- single24/para24：报 `all@5`、recall、k 分布、配对差和 CI。若 k=1，方法必须逐条等价原 baseline；若 k>1，报伤害。**n=24 不能证明非劣，只能排除大伤害；“不显著”不是非劣。**
- Abstain/可答：空分解/非法分解按失败计入 primary denominator；若 fallback baseline，报 fallback 率。可答性不要另造指标，除非明确定义；`all_required_units@5` 本身就是可答完整性。

## 4) 优先级与停止条件

**值得做吗**：值得做最小可行性机制诊断；不值得按当前设计直接做确认性论文实验。优先顺序：
1. P0：预注册 + 锁模型/prompt/merge + 同总预算 baseline + 分解质量审计。
2. P1：先算 union top50 oracle 和 union rerank top5 oracle。没有候选 headroom，merge 不用做。
3. P2：只跑一个 primary merge，报 exact McNemar 和 slot audit。
4. P3：single/para  sanity；不宣称非劣。

**最小可行实验**：冻结后对 multi39 每条只分解一次；按实际 k 跑新方法与 B=50k matched baseline，同时报 B=50 原 baseline；先报两个 union oracle，再报 primary merge final；single/para 只做等价/伤害检查；不调 prompt、不调 merge、不改 k 上限。

**停止条件**：
- 预注册不完整或模型/prompt 未锁：不得做确认性结论。
- 分解审计出现系统性新增约束/空分解/超上限（例如 >10% query 实质不忠实）：停止或回炉。
- union top50 oracle <34/39：即使 merge 完美也不能达到 6 条净改善，停止“显著优于 baseline”的确认性 claim；若 ≤32/39，连相对 baseline top50 的候选 headroom 都没有，直接停止。
- matched-budget B=50k baseline ≥ 新方法：预算归因死亡，不能说是分解收益。
- single/para 出现系统性多拆或明显伤害：停止推广。
- final 净 discordant 不足 6 条：不能说显著；只能报探索性趋势。

**不能说的话**：
- 不能说“分解器独立厂商所以无偏”。
- 不能说 50 vs 150 的增益证明分解有效。
- 不能把 union oracle / gold 映射 / per-subquery oracle 当方法结果。
- 不能说“子查询对应 gold unit”是必要条件；也不能用 token coverage 代替语义 unit。
- 不能说 single/para“不显著=非劣”。
- 不能从 39 条 synthetic multi39 宣称泛化、SOTA 或解决 multi-evidence。
- 不能在看到 multi39 后改 k、prompt、merge 再报 primary。
