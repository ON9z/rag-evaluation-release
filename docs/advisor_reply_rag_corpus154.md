# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-23

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。我们准备执行顾问之前排序的 A：distractor-only corpus 扩样 77→154 篇，请审设计/口径并给停止条件。
> 
> 设计：
> - 现有 77 篇（`rag_expanded_bge_v2.db`，7317 chunks，500 名义字符、MIN_CHARS=10、跳过纯标题、overlap=100），保留原顺序与 chunk id。
> - 新增 77 篇 distractor：从 `finagent/docs/*.md` 顶层文件中排除现有 60 篇、排除含任一 required quote（`evidence_units.jsonl` 54 个 quote，whitespace-strip 子串）的文档、排除 >50KB 的文档（避免单篇超长文档独占 chunk 池），固定 seed 20261226 随机抽 77 篇；预计新增 1192 chunks（+16.3%），新 77 篇中位 15 chunks/篇。**注意**：这是 quote-filtered + 50KB-capped random sample，文档数翻倍但 chunk 数只 +16%；不是 length-matched，且不是无偏全量语料代表。
> - 同 chunker/embedding(BGE-small)/BM25/RRF/mmarco rerank；只做 paired 77 vs 154 比较（同 query、同 qrels；现有 gold chunk id 不变需程序验证）。
> - 评测集：orig28、advisor12 single、paraphrase12、multi21 AND（共 73 queries）；主指标 multi21 的 `all_required_units@5` 与 `required_unit_recall@5`，同时报 single/paraphrase hit@5 与 doc_first_occ_hit@5；不报 answer accuracy；不做 corpus-level raw 横比结论。
> 
> 请回答：
> 1) 这个 50KB cap / quote filter / 77 docs 设计是否可接受？chunk +16% 是否足以做 distractor 检验？是否应改用含长文档/更大 chunk 增量，或明确标“doc-count doubled, chunk +16%”即可？
> 2) 必须验证哪些不变量（gold chunk id、chunk 文本、BM25 统计、candidate pool）才算同 qrels？
> 3) 结果如何表述才不妄下断言？给出禁止说法与停止条件（例如 paired Δ CI 宽/无 rank flips）。
> 4) 哪些定义/充要条件仍有问题（如 corpus snapshot、distractor-only 过滤、paired Δ、qrels 有效性）？

---

## 顾问答复

## 审稿结论

**条件接受，但只能作为“标注清楚的探索性臂”**：`quote-filtered + ≤50KB + doc-count doubled` 的 77→154 篇实验。它不能支撑“语料翻倍/大规模 distractor 稳健性”的结论。当前最需要改的是**口径标注、qrels/快照不变量验证、配对统计的停止规则**，而不是再堆文档数。

---

## 1) 50KB cap / quote filter / 77 docs 是否可接受？chunk +16% 是否足够？

**可接受的部分：**
- **quote filter 是必要的**：若不排除含任一 required quote 的新文档，“distractor-only”定义不成立，qrels 会被新增可答文档污染。但必须把 normalization 写死并审计假阴性，不能只说“whitespace-strip 子串”。
- **77 篇随机抽取**可作为“doc-count doubled”臂，但必须固定 seed、sampling frame、无放回、排除规则和脚本版本；不能看完 chunk 数再重抽。
- **50KB cap 只能作为明确的人群限制**：它把实验限定为“短/中篇 distractor”，不是无偏全量语料。50KB 是 bytes 还是 chars、是否含 frontmatter、顶层文件定义都要写清。

**不能接受为“corpus doubling”证据的部分：**
- 现有 7317/77 ≈ **95 chunks/篇**；新增 1192/77 ≈ **15.5 chunks/篇**，中位 15。新增文档长度分布明显更短，且 cap 排除了会产生大量 chunk 的长文档。因此这是**文档数翻倍、chunk 池只 +16.3%、且长度严重不匹配**的操作。
- 检索竞争发生在 **chunk 池**，不是文档数。+16% chunk 增量只能作为“粗略退化检查/负控制”，对小幅效应很可能欠功效。尤其 primary 是 multi21，n=21，一个 query flip 就是 4.8pp。
- 若结论目标只是“在这组 quote-filtered、≤50KB 的额外短 distractor 下是否出现大幅退化”，**明确标注即可**：  
  **“doc-count doubled (77→154), chunk pool +16.3% (7317→8509), quote-filtered, ≤50KB, not length-matched, not representative.”**
- 若目标是“对 distractor 扩展/语料翻倍稳健”，应另设**预注册的 chunk-matched 臂**：用同一 chunker 预估每个候选文档的 chunk 数，按 chunk 数分层抽样，使新增 chunk 接近 +100%（或至少达到预先定义的 MDE）；是否含长文档应作为设计变量。当前臂可保留为“doc-count arm”，不要和 chunk-matched 臂混称。

**建议报告**：实际 final 文档数、chunk 数、每篇 chunk 分布（中位/IQR）、旧/新文档长度分布、抽样框 N、各排除原因计数、抽样比例。不要只报“77→154”。

---

## 2) “同 qrels”必须验证哪些不变量？

核心原则：**qrels 不变 ≠ BM25 统计不变 ≠ candidate pool 不变**。后两者本来就应随 corpus 改变；不变的是证据锚点和评测协议。

### 必须逐字节/逐 ID 不变
1. **旧 chunk ID 与文本**：7317 条旧 chunk 的 `chunk_id, doc_id, chunk_index, text, char_span` 在 77 与 154 两个快照中完全一致；新 chunk 只追加在旧 ID 之后，无 ID 冲突、无重排、无重新切分。
2. **旧 embedding**：BGE-small 模型版本/精度/pooling/normalization 相同；旧 chunk 的向量行不变。若重建索引，必须证明旧行 hash 一致。
3. **qrels 文件与 query 集**：qrels SHA、73 个 query ID/text/split 不变；54 个 evidence unit 到 gold chunk ID 的映射不变；所有 gold chunk ID 在 154 库仍存在且文本相同；新增文档中没有任何 qrel/gold chunk。
4. **评测代码与指标定义**：`all_required_units@5`、`required_unit_recall@5`、`hit@5`、`doc_first_occ_hit@5` 的代码/版本/hash 不变；missing 计 0 而不是丢弃。
5. **检索/重排协议**：BM25 analyzer、k1/b、RRF 常数、dense top-k、RRF candidate depth、mmarco rerank candidate depth、截断长度、batch、tie-break 全部相同。

### 必须重算，不能冻结
1. **BM25 统计**：N、avgdl、df/idf 必须基于完整 154 库重算。若 BM25 在 chunk 级，N=8509；若是 doc 级，N=154。必须确认不是旧索引 append 后沿用旧 idf/旧 avgdl。报告 query term 的 df 变化。
2. **dense 索引**：新向量追加，索引规模变化；ANN 参数不变；旧向量仍可精确比对。
3. **candidate pool**：**不应保持相同**。每臂独立检索；必须记录 pre-rerank top-K、post-rerank top-5、两臂 candidate overlap、gold 是否进入 candidate。candidate depth 不同或 rerank 截断不同才是不变量破坏。

### “同 qrels”有效性判定
必须同时满足：
- 所有 qrel chunk ID 在旧库和新库都存在且文本一致；
- 新库没有新增 qrel；
- 新文档经归一化后不含任一 required quote，或更严格地不含任何 required evidence unit；
- 新文档不是 gold/旧文档的 exact/near duplicate；
- query→required units→gold chunks 的映射完整，无 unit 缺口。
若任何新文档含 required quote，则不是“distractor-only”，必须排除/重抽或改标为“可能 answer-bearing”。

---

## 3) 结果表述、禁止说法与停止条件

### 允许的表述模板
> 在预注册的 quote-filtered、≤50KB、77→154 文档臂中，chunk 池由 7317 增至 8509（+16.3%）。multi21 的 `all_required_units@5` 配对 Δ = x（95% CI [l,u]，n=21；discordant b/c=...）。未观察到 rank flips，但 CI 仍包含约 y 的变化，因此本实验仅说明在这组短文档 distractor 增量下未见大幅退化；不能外推到 chunk 翻倍、长文档 distractor 或无偏全量语料。

必须同时报：配对 Discordant 数、方向、CI、每 query 分布、single/paraphrase 的描述性结果、candidate overlap、gold-in-candidate 变化。主指标应预先指定；若两个主指标并列，要说明多重比较处理，secondary 只作描述。

### 禁止说法
- “语料翻倍后性能不变 / RAG 对 distractor 扩展稳健”；
- “chunk 池翻倍/大规模 distractor 稳健”；
- “无显著差异 = 等价/无影响”（除非有预注册 equivalence margin 且 CI 落在边界内）；
- “无 rank flips 说明无效应”；
- “BM25/rerank 不受影响”仅凭聚合指标；
- “无偏样本/代表全量语料”；
- “same qrels”但未验证新文档无 evidence；
- 把 154 结果与别的 raw corpus-level run 横比；
- 用 answer accuracy 口吻描述检索指标。

### 停止条件（必须预注册）
**硬停止/作废：**
- 任一旧 chunk ID/text/embedding 变化，qrel ID 缺失或文本变化，新文档含 required quote，query/split/metric 代码变化，BM25 未重算，candidate/rerank depth 不同，ID 冲突或旧文档被重切分。

**统计停止：**
- 预先定义最小可接受/等价界 δ（如 10pp）。若 primary 的 paired 95% CI 跨过 ±δ 或 half-width > δ，判为 **inconclusive**，停止扩展到 154→308，不得靠 secondary 指标继续找显著。
- 若 primary 无 discordant pairs：n=21 下 exact 95% upper bound 约 13pp（`1-0.05^(1/21)`），所以“0 flips”不能排除 ~13pp 的 `all_required_units@5` 变化；不能称等价。
- 若 CI 完全落在 ±δ 内，才可说“在该臂和该 δ 下未发现超过 δ 的差异”；仍不能外推。
- 若 degradation 的 CI lower bound 超过预注册容忍度（如 >5pp），停止 scale-up 并诊断。

---

## 4) 仍存在问题的定义/充要条件

1. **corpus snapshot 不一致**：文中“现有 77 篇”与“排除现有 60 篇”冲突。必须说明 77 中哪 60 来自 `finagent/docs/*.md`、另 17 来自何处；排除应按**全部现有文档的 path/content hash**，不是只排除 60。记录源 repo commit、文件 hash、DB schema、选择脚本、RNG 版本/seed。
2. **distractor-only 的充分性**：只做 exact quote substring 是**必要但不充分**。答案/evidence unit 可能以改写形式出现；需审计假阴性，至少报告每个新文档对 54 个 quote 的归一化匹配、近重复检测（shingle/MinHash）和人工抽查。归一化要明确 NFKC、大小写、标点、Unicode whitespace。太短 quote 会导致过排除，也要报告。
3. **50KB cap 定义**：bytes vs chars、是否包含 frontmatter、是否只取 immediate top-level、是否排除 README/隐藏文件；cap 改变文档长度分布，必须报告。
4. **paired Δ 定义**：Δ 必须逐 query 配对，`Δ_q = metric_154(q) - metric_77(q)`；bootstrap 在 query 层、按 query family 分层，不能 chunk 级重采样。二值指标用 exact McNemar/discordant 计数；连续 recall 报 mean paired Δ 和 CI。missing metric 计 0。
5. **qrels 有效性**：需证明每个 required unit 对应到至少一个 gold chunk，且 qrel chunk 文本确实含该 unit/quote；否则“same qrels”只是文件没变，不是证据锚点有效。
6. **candidate pool 角色**：不能要求相同；但必须报告 candidate overlap 和 gold 进入率，否则无法区分是 rerank 变化还是 candidate 被新 distractor 挤出。
7. **抽样后不能按 chunk 数重抽**：若当前抽到的 77 篇 chunk 少于预期，不能因结果重抽；要改就另立预注册 chunk-matched 臂。
