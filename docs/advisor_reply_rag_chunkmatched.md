# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-23

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请审下一个 chunk-matched distractor 臂的设计（承接你之前对 77→154 doc-count 臂的评价：chunk +16.3% 不是 chunk-matched）。
> 
> 设计：
> - 现有 77 篇（7317 chunks，`rag_expanded_bge_v2.db`）作为 base arm；新增 distractor 目标：新增 chunk ≈7317（chunk 池约翻倍至 14634/14669）。
> - 候选文档：`finagent/docs/*.md` 顶层 1024 文件；排除现有顶层 60 篇；排除含任一 required quote（54 quotes，strip 空白子串）的文档；排除 <200 字符；排除单篇 >500 chunks 的超长文档（避免单篇独占 chunk 池；这是明确作者限制）。合格 951 篇/19005 chunks。
> - 固定 seed 20261227 随机打乱，依次加入直到新增 chunks ≥7317：预计选 390 篇、+7352 chunks（总 14669；文档数 77→467）。旧 chunk 顺序/ID/text/embedding 逐字节保留，新 chunks 追加；同 chunker/embedding/BM25/RRF/mmarco 与 candidate depth=50。
> - 评测同 77 vs chunk-matched paired：orig28、advisor12、paraphrase12、multi21；主指标 multi21 `all_required_units@5` 与 `required_unit_recall@5`，次指标 single hit@5；预注册 δ=10pp（若 paired 95% CI 完全落在 ±10pp 才可说“未发现超过10pp差异”；否则 inconclusive；不继续堆 corpus）。
> - 仍为 synthetic/non-blind query、无 generator/answer accuracy；不把 77→467 说成无偏全量，不把 doc count 横比。
> 
> 请回答：
> 1) ≤500 chunks/doc cap 是否可接受/应改？chunk-target 7317 是否合适？随机抽到 390 篇的文档数差异算不算混淆？
> 2) 必须新增/复查哪些不变量、candidate pool 报告、qrels 与旧 chunk id 验证？
> 3) δ=10pp 与 TOST/CI 判据是否合理？n=21/28 下预期功效如何？结果怎么写/禁止什么？
> 4) 定义/充要条件还有哪些问题（distractor-only、chunk-matched、等价 vs 无差异、paired Δ 等）？

---

## 顾问答复

## 总体判断

这个设计可以成为一个**“近似 chunk-count-matched、仅追加非 qrel chunk 的 distractor 扩充臂”**，比之前的 doc-count 臂更接近目标。但按当前文字还不能称为严格 chunk-matched，也不能自动获得“等价”结论。主要风险是：60 与 77 的文档集合不一致、quote 过滤与 chunk 级 qrel 不够严格、新旧文档长度分布差异很大、n=21/28 下等价检验功效很低，以及 95% CI 判据和两个主指标的口径。

---

## 1) cap、chunk target、390 篇文档数差异

**≤500 chunks/doc 的 cap**

- 作为**预先声明的作者限制**可以接受；它不是统计有效性的必要条件，但必须用同一 chunker 计算、在随机化前执行、报告被排除文档数及其 chunk 数。
- 500 很宽松：若新增目标 7317，单篇 500 chunks 仍约占新增池 6.8%，并不能真正“避免单篇独占”。建议至少报告选中池的 max、top-1 share、top-10 share、Herfindahl/集中度；如果设计尚未冻结，可考虑 cap 为新增目标的约 5%（≈366 chunks）或更低，但不要在看完结果后改。
- 这会排除超长文档，因此结论只适用于该候选分布；报告敏感性或至少明确外推限制。

**7317 是否合适**

- 合适：正好把 indexed/live chunk 池从 7317 增到约 14634，即“chunk 池翻倍”。实测 7352，相对旧池 +0.48%，总池 14669，是合理的。
- 但必须在分析前写清容差：例如“新增 chunk 数在 7317 的 ±1% 内视为 chunk-count-matched”。否则只能叫 **chunk-targeted / approximately chunk-matched**，不能叫 exact chunk-matched。
- 不建议为了精确等于 7317 而截断最后一篇文档；那会破坏文档级随机抽样并引入部分文档选择机制。接受预声明的小 overshoot 更好。
- 也不能因为 390 篇是随机得到，就把它说成“无偏全量”；它是单个 seed 下的一个实现。

**390 篇造成的文档数差异是不是混淆**

- 对“总 chunk 数近似相同的 distractor 扩充”这一对比，**文档数不是需要控制的混淆变量**，而是由“按 chunk 数停止抽取”自然产生的共变量；不能拿 77→467 的 doc count 作横向解释。
- 但它也不是“只有 chunk 数变化”。旧池平均约 95 chunks/doc，而新增合格文档约 20 chunks/doc，选中约 18.9 chunks/doc；两条臂在文档数、文档长度分布、chunk 所属文档结构上差异很大。因此：
  - 可以说“在总 chunk 数近似匹配下追加 distractor”；
  - 不能说“仅改变总 chunk 数”；
  - 不能解释为 doc-count effect；
  - 查询级 paired CI 也不包含“随机抽到哪批 distractor 文档”的语料抽样方差。若想外推到随机 distractor 超总体，需要多 seed 或多重随机抽样，或至少报告该 seed 的条件结论。

---

## 2) 必须新增/复查的不变量、candidate pool、qrels 和旧 chunk id

### A. 语料与旧 chunk 不变量

建立 before/after manifest，至少包含：

- 旧库：chunk 总数 7317、唯一 chunk_id 数、doc_id 数 77、schema、每个旧 chunk 的 `chunk_id → sha256(text), sha256(embedding_blob), doc_id, ordinal, metadata, rowid/顺序`。
- 新库：旧 7317 个 ID 全部且仅出现一次；文本、embedding blob、维度、dtype、doc_id、ordinal、metadata 与旧 manifest 一致；旧 chunk 的存储顺序不被重排；新 chunk ID 与旧 ID 零冲突；新 chunks 追加在后；总数等于 14669 且无重复 ID。
- “旧 chunk 逐字节保留”只能指**行内容/文本/embedding/ID/顺序**；SQLite 文件本身不可能逐字节不变。不要写“DB 文件字节相同”。
- 同一 chunker 版本、embedding 模型 revision/归一化/精度、BM25 tokenizer/stopwords/k1/b、RRF k、mmarco revision/max length/batch、候选深度语义、top-5、并列打破规则全部冻结并记录代码 commit。
- 注意：旧 embedding 不变不等于检索分数不变。若 BM25 全局重建，IDF/平均文档长度统计会随新语料变化；若是近似 ANN 索引，添加向量也可能改变图结构。这属于处理效应，必须承认并固定索引构建算法/seed；能验证的 dense 距离不变性只在 exact/固定向量文件层面成立。
- 查询文本、qrels、评测代码和指标实现应有 checksum。

### B. 候选池与随机抽样报告

必须报告完整流程图，而不是只报 951/19005：

1. 顶层 1024 篇如何映射到 base 77 篇。**当前“排除现有顶层 60 篇”与 base 77 篇不一致，必须解释 17 篇在哪里**；排除应按 base 文档的 canonical path/doc_id/内容 hash，而不是只按 60 个顶层文件名。
2. 各排除步骤的文档数、chunk 数及重叠情况：existing、含 required quote、<200 chars、>500 chunks。quote 匹配要报告标准化规则（NFKC、大小写、空白折叠、Markdown/换行/转义处理），不能只用“strip 空白子串”而不说明。
3. 用同一 chunker 对候选文档实际切出的 chunk 数，确认 19005 不是另一种切法。
4. 选中 390 篇的：新增 chunks=7352、overshoot=35、chunk size 分布、doc-level chunk 数分布、max/top share、选中文档与旧文档的 exact duplicate/near-duplicate 比例。
5. **随机抽样的停止规则**：按 seed 20261227 打乱后取到累计 ≥7317。需要说明 RNG 实现和 Python/库版本，保存选中 document list 的 hash。
6. 由于只排除了含 required quote 的文档，仍可能有语义近重复或改写答案文档。至少报告与旧 chunk、与查询/required unit 的 max cosine、BM25 overlap、字符 shingle Jaccard 等；可预先定义高相似度排除规则或作为敏感性分析。

### C. 检索时 candidate pool 报告

“candidate depth=50”必须明确是 dense top-50、BM25 top-50、各自 top-50 后并集，还是 rerank 前共 50 个。每个 query、每条臂至少报告：

- corpus 总 chunks；
- dense candidates 数、BM25 candidates 数、并集/去重后数、实际进入 rerank 的 50 个；
- dense/BM25 重合数、被截断的 gold 数；
- **oracle candidate recall@50**：每个 required unit 的 gold chunk 是否进入 candidate pool；
- top-5 中旧 chunk / 新 distractor chunk 的数量和比例；
- 若有 unit 级 gold，候选池中每 unit 有多少 acceptable chunks。

加入 distractor 后 candidate 池的相对深度减半；绝对 depth=50 固定，这是合理的检索预算，但必须报告 oracle recall@50 是否下降，否则 top-5 变化可能只是 gold 被挡在候选池外。

### D. qrels 与 quote 验证

- qrels 冻结并有 hash；只能指向 base 77 篇中的旧 chunk ID；不得出现新 chunk ID。
- 每个 required unit 至少有一个 base chunk 支持；定义“支持”是 quote 完整落在该 chunk 内，还是只需该 chunk 所属文档含 quote。**若 quote 跨 chunk 边界，必须单独处理并报告**；否则会出现文档含 quote 但任何 chunk 都不含完整 quote 的 qrel 漏洞。
- 若同一 quote 出现在多个 base 文档/多个 chunk，明确 acceptable qrel 集合及 recall 的“任一命中”规则。
- 所有新 chunk 不得属于任何 qrel；用标准化后的 54 个 quote 检查新文档/新 chunk 零命中，并报告标准化边界造成的潜在假阴性。quote 排除是必要条件，不足以证明语义上“无答案支持”；报告近重复/改写检测。
- 检查 required units 是否有重复、空集合、互相包含、同一 query 下 unit 数分布；multi21 的 `all_required_units@5` 与 `required_unit_recall@5` 要写成明确公式。例如 recall 是否先对 query 内 unit 取比例、再对 21 个 query 等权平均；不能把 unit 当独立样本。

---

## 3) δ=10pp、TOST/CI 和 n=21/28 功效

**判据本身**

- “95% CI 完全落在 ±10pp 才称无超过 10pp 差异”是一个**保守的等价判据**，不是标准 α=.05 TOST 的通常表述。标准 TOST 是两条单侧 α=.05 检验，等价于报告 **90% CI** 落在 ±δ 内；用 95% CI 是更严的保守版本，可以，但要叫“保守等价判据”，不要混称标准 TOST。
- δ=10pp 必须预先论证是最小重要差异（MID）。若基线 recall 很高（如 0.9），±10pp 很粗；若约 0.5–0.6，10pp 较合理。绝对 pp 与相对变化不要混用。
- 两个主指标 `all_required_units@5` 和 `required_unit_recall@5` 是 co-primary。若声称“等价”要求两者都过，这是交集-并集式共同主要终点，可以不给 alpha 分割，但必须两者都报告且不能只挑一个过；若允许任一过就宣称，必须做多重性控制。secondary single hit@5 不能升级。
- multi 分析单位应是 query（n=21）。若 `required_unit_recall@5` 在 unit 层汇总，必须按 query 聚类 bootstrap/聚类稳健 CI，不能把几十个 unit 当独立 n。single 指标若合并 orig28+advisor12+paraphrase12=52 条，也是另一分析集，不能和 n=21 混池。

**功效：很低，尤其 n=21**

近似配对连续指标 95% CI 半宽为 \(t_{.975,n-1}s_d/\sqrt n\)。n=21 约 \(0.455 s_d\)，n=28 约 \(0.388 s_d\)。要让整个 CI 落在 ±0.10，不只是半宽 <0.10，还要求观测到的 \(|\hat\Delta|\) 加上半宽 ≤0.10。若真实 Δ=0：

- \(s_d=0.20\)：半宽约 0.091 / 0.078；近似通过概率约 16% / 45%；
- \(s_d=0.15\)：半宽约 0.068 / 0.058；约 67% / 86%；
- \(s_d=0.25\)：约接近 0% / 5%。

对二元 `all_required_units@5`，若 discordant 比例 \(q=P(d_i\ne0)\) 且 Δ≈0，则 \(s_d≈\sqrt q\)。若 q=5%，n=21 的半宽约 0.102，基本不可能通过，n=28 也仅约 20%；q=2% 时 n=21 约 75%、n=28 约 91%。这些是正态近似/计划值，精确二项方法只会更苛刻。结论：**n=21 对 ±10pp 等价检验严重欠功效，除非配对差异非常小；n=28 也偏弱。**因此“CI 不落在 ±10pp”应预期为常态，不能把 inconclusive 解释为有害或无效。

**结果怎么写/禁止什么**

- CI 完全在 ±10pp 内：可写“在本预注册的保守判据下，对 21 条 multi query 的配对 Δ 在 ±10pp 内建立了等价；结论条件于该 seed 抽到的 distractor 臂。”不能写“两臂完全相同”或“distractor 无影响”。
- CI 跨出任一边界：写“inconclusive，不能排除 >10pp 的差异”，不能写“无差异”。若只有上界/下界一侧满足，只能声明相应方向的非劣/非优，不能声明等价。
- 禁止：p>0.05 当“无差异”；把 n=21/28/52 混成 77 条独立样本；用 secondary 指标替代失败的 co-primary；事后改 δ；把“未观察到超过 10pp”写成“证明没有影响”；把 77→467 说成 doc-count 匹配；把该随机实现说成无偏全量；声称 generator/answer accuracy；继续堆 corpus 作为“补救显著性”（设计已禁止，应坚持）。

---

## 4) 定义/充要条件还需明确什么

1. **distractor-only**
   - 操作定义应是：新增 chunks 只追加、旧 chunks 和 qrels 不变、所有新增 chunks 不在任何 qrel 中、不包含任何 required unit 的标准化 quote、且不是已知近重复答案证据。
   - 这是“non-qrel added chunks”的充分操作条件，不是“语义上完全无关”的证明。严格说应叫“non-qrel distractor-only arm”；否则需要近重复/语义相关性报告。

2. **chunk-matched**
   - 必要：同一 chunker/index 配置，旧 chunks 不变，新增 chunks 非 qrel，最终 live chunk 总数在预声明容差内，检索 depth/top-k 相同。
   - 这足以支持“chunk-count-matched within tolerance”，但不保证 token 数、chunk 长度、doc 长度、文档数分布匹配。由于旧文档平均 95 chunks/doc、新文档约 19，必须明确不是 full distribution matching。

3. **等价 vs 无差异**
   - 等价是“Δ 的 CI 落在预注册 ±δ 内”；无差异是零假设检验不拒绝，不能作为证据。δ 是临床/实验意义上的最小重要差异，不是 0。
   - 若只关心“加入 distractor 不使 recall 下降 >10pp”，单侧非劣检验更贴切；若关心两方向都 ≤10pp，才用双侧等价/Tost。

4. **paired Δ 的定义**
   - 明确 \(\Delta = M_{\text{expanded}}-M_{\text{base}}\)（或相反）并固定；同一 query、同一 qrels、同一检索配置下计算每 query 指标，再取 21 条 query 的等权平均。
   - `all_required_units@5` 是每 query 二元；`required_unit_recall@5` 是先 query 内 unit 比例再 query 平均，配对 CI 按 query；若有聚类，用 query-level cluster bootstrap。
   - 报告 discordant pair（b/c）、点估计、CI、每 split 分开；不能只报 top-5 aggregate。

5. **其他缺口**
   - candidate depth=50 的精确阶段定义与 oracle recall@50；
   - required quote 到 chunk ID 的映射和跨 chunk 情形；
   - 60 vs 77 文档排除不一致；
   - BM25 IDF/ANN 索引重建属于处理效应；
   - 单一 seed 下 CI 只条件于该语料实现；
   - `all_required_units@5` 与 unit recall 的公式、query 内 unit 权重、overlap 处理；
   - 若 quote 在一个 chunk 中多次出现或一个 chunk 支持多个 unit，是否重复计分。

**简言之**：可以作为“seed 固定、约 1% 容差内 chunk-count-matched 的 non-qrel distractor 扩充臂”执行，但分析前必须补齐文档集合/quote/qrel 验证和 candidate-pool 报告；结论只能写成条件于该实现的保守等价或 inconclusive，不能写成严格 chunk-only 因果、无差异或全量外推。
