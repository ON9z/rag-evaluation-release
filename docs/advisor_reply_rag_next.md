# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-23

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请严格检查下面“下一步”设计的定义、充要条件、逻辑跳跃与可执行性，给出优先级和停止条件；不要客套。
> 
> 背景（2026-12-23，小 pilot，非盲、单作者）：
> - 语料：55 篇私有技术文档（后扩到 77 篇），Markdown 切节再切 chunk。
> - 已完成 P0 修复：
>   1) 修正 chunk id 0-based/1-based 错位；按 corpus 重算 acceptable_chunks；主检索指标冻结为 evidence_span_hit@5（top5 chunk 是否命中 gold_doc 内含 gold_keyword 的 chunk）。
>   2) v2 chunk 构建：MIN_CHARS=10 并跳过纯标题 chunk；55 篇 5813 chunks，77 篇 7317 chunks；x21 的 45 字符短节恢复可评。
>   3) 定义修正：旧 evidence_hit 实为 keyword_in_topk；doc_hit@5 实现是“对完整 top-50 chunk 列表按 doc_id 首次出现去重后的 doc 排名命中”，不是 top-5 chunk 命中，也不是标准 recall；answerability 仅 keyword_span_only_not_semantic。
>   4) v2 结果（mmarco rerank, 500 字符 chunk）：orig28 span@5: dense 53.57, BM25 75.0, RRF 64.29, rerank 85.71；paraphrase28: 42.86/67.86/71.43/85.71；new22: 36.36/77.27/54.55/86.36；77 篇 expanded22: 54.55/68.18/72.73/81.82；77 篇 orig28: 53.57/71.43/60.71/82.14。rerank 相对 RRF 方向一致，部分配对 p≈.03/.04 但未校正多重比较且 n≈22–28，查询非盲。
>   5) 300/500/800 字符 chunk 敏感性（55 篇 orig28 mmarco, span@5）：rerank 82.14/85.71/89.29，各方法差异均 ≤3.57pp；但 800 有截断（BGE-small 373/3959 token>512，mmarco 168/3959 token>512），300/500 截断 0。
> - 仍缺：双人独立标注/Cohen κ（当前只有单作者）、独立作者盲测查询（现有 28+28+22+22 都由同一作者看过文档写成；28 改写与原 28 共享事实）、不可答/拒答负查询、多证据 query 标注、overlap 消融、LLM generator 与 answer accuracy/citation/faithfulness 校准。
> - 当前没有第二位人类标注者；不能伪造双人 κ 或“独立盲测”。
> 
> 请回答：
> 1) 上述定义/口径还有哪些错误、循环论证、必要/充分条件混淆、知识储备不足？特别检查：evidence_span_hit@5、doc_hit@5（top-50 去重口径）、keyword_in_topk、answerability、gold_spans、mrr@10（实际 doc-MRR）是否命名/定义不一致。
> 2) 下一步优先级：A) 先做 500 字符 chunk 的 overlap=0 vs overlap=100 消融；B) 用同一作者写新 query 集（无法盲测）；C) 用 LLM 生成“半盲”查询或 LLM 二次标注（只能标为 synthetic/LLM-agreement，不能当人类 κ）；D) 先做小规模 answer eval rubric/gold answer 设计；E) 其他。请给出排序和每一步的准入/停止条件。
> 3) 在无第二位人类标注者、无可靠盲测作者的约束下，怎样在论文/报告中诚实呈现当前证据，哪些话不能说？如果要得到一个最小但可发表的结论，最低还需要补什么？
> 4) 请指出任何“代理指标被误当 ground truth”或“比较条件不等价”的风险（如改 overlap 会改 chunk 数/候选池，是否还能叫单变量；800 截断如何表述）。

---

## 顾问答复

## 1) 定义、口径与逻辑问题

### 1.1 建议的指标命名与精确口径

当前最大问题不是数值，而是名字比实际口径大。必须把“词面命中”“doc 首次出现排名”“语义证据命中”“答案可回答性”分开。

| 现名 | 实际是什么 | 建议改名/口径 |
|---|---|---|
| `evidence_span_hit@5` | top5 chunk 中是否存在 `doc_id=gold_doc` 且 chunk 文本包含 `gold_keyword` 的 chunk | `gold_doc_keyword_chunk_hit@5`。明确：归一化规则、子串/词边界、是否 any gold keyword、多 gold doc 是 any 还是 all、重复 chunk 是否去重。它不是 span hit。 |
| 旧 `evidence_hit` | 实为 `keyword_in_topk` | `keyword_presence_hit@k_anydoc` 或 `gold_doc_keyword_hit@k`，取决于是否要求 gold doc。不能叫 evidence。 |
| `doc_hit@5` | 在完整 top-50 chunk 列表上按 doc_id 首次出现去重，doc 排名≤5 | `doc_first_occurrence_hit@5_from_top50_chunks`。不是 top-5 chunk，不是标准 doc recall@5，也不是全库 doc 排名。 |
| `mrr@10` | 实际是上述 top50 chunk 去重后的 doc-first MRR | `doc_first_occurrence_MRR@10_from_top50_chunks`。必须写 cutoff 和候选池。 |
| `answerability` | 仅 keyword span 存在，非语义 | `lexical_support_presence`，不能叫 answerability。 |
| `gold_spans` | 若只有 keyword 字符串，则不是 span | 要么改叫 `gold_keywords`；要么补 `(doc_id,start,end,role,supports_answer)` 字符偏移。 |

补充硬性要求：

- **多证据 query**：必须区分 `any`、`all`、`recall@k`。当前“命中任一 keyword chunk”不能代表多证据可回答。
- **chunk 跨界**：keyword 若被切到两个 chunk，`keyword_chunk_hit` 会假阴性；这是 chunk-boundary artifact，不是证据不存在。
- **重复 chunk**：overlap 会产生近重复 chunk，top5 可被同一证据占多个槽。必须同时报 raw top5 和去重 top5/unique-evidence 命中。
- **统计单位**：orig28 与 paraphrase28 共享事实，不能当 56 个独立样本。p 值应按 fact family 聚类或只取一版作主分析。否则 p≈.03/.04 过于乐观。
- **多重比较**：方法×query set×指标×chunk size 多次比较，必须报未校正和 Holm/BH 校正，或明确全部为探索性。不能用原始 p≈.03/.04 写“显著优于”。
- **候选池不等价**：BM25/dense top5 与 RRF→rerank top5 是 pipeline 比较；若 rerank 先取 top50，必须写明 rerank 有更大的候选池，不能把差异全归因于 reranker。
- **55 vs 77 不可直接横比**：语料扩展改变 distractor 池。`77 expanded22` 与 `55 new22` 若 query 集不同，不能比较；`55 orig28` 与 `77 orig28` 也只能说“同 query 在不同语料下的 exploratory 变化”。
- **800 截断与“≤3.57pp”矛盾**：rerank 82.14→85.71→89.29，300 与 800 差 7.15pp，不是 ≤3.57pp。若“各方法差异”指某个别的比较，必须给完整表，不能概括。

### 1.2 必要/充分条件混淆

- “gold doc 内出现 gold keyword”是**操作性命中**的充分条件，按定义即可判 hit；但它不是语义证据支持的充分条件。keyword 可能在无关句中。
- keyword 存在也不是 answerability 的充分条件；甚至不是必要条件：同义改写、跨 chunk 推理、表/图、上下文隐含都可能支持答案而不含该 keyword。
- “query 由作者看过文档后写成，且 gold keyword 从文档选”造成构造循环：BM25 的高分可能部分来自 query 与 gold keyword 的词面重合，而不是证据定位能力。
- `doc_first_occurrence_hit@5` 与 chunk hit 不是同一层：chunk top5 命中 ⇒ doc first rank≤5；反向不成立，因为 gold doc 可在 chunk rank 6–50 首次出现但仍排进去重后的前 5 个 doc。不能互相替代。
- `answerability=keyword_span_only_not_semantic` 不能用于筛负查询或判断拒答，因为 keyword 缺失不代表不可答，keyword 存在也不代表可答。

### 1.3 仍缺的知识/标注

除背景已列，还缺：gold span 字符偏移、跨 chunk 证据规则、多 gold doc/keyword any/all、负查询/拒答判定、多证据充分性、query 事实簇去重、重复 chunk 规则、tie 规则、每方法候选深度、tokenizer/截断规则、每 query 配对差与 CI、预注册主指标、成本/延迟。没有这些，当前只能叫探索性 lexical retrieval pilot。

---

## 2) 下一步优先级与准入/停止条件

排序：**P0 指标冻结 → P1 A overlap 消融 → P2 D answer rubric/gold 设计 → P3 B 同作者新 query → P4 C LLM synthetic → 需要独立盲测/人类 κ 的主张直接停止。**

| 优先级 | 动作 | 准入条件 | 停止/降级条件 |
|---|---|---|---|
| P0 | 冻结 metric registry/protocol | 写死上述指标名、归一化、any/all、top50 来源、去重、tie、query set hash、主指标；主分析按 fact family 聚类；预注册多重比较方案 | 任何指标无法从现有标注计算，就标 unavailable，不得用别名继续写结论 |
| P1 | A：500 字符 overlap=0 vs 100 | 同语料版本、同 v2 参数、同 chunk 最大字符、同模型、同候选深度、同 query 集；分别索引；报 chunk 数、总字符、top5 重复率、unique evidence、成本/延迟；主指标 `gold_doc_keyword_chunk_hit@5`，辅以 doc-first 指标；配对聚类 bootstrap/McNemar + 校正 | 预注册最小有意义差异（如主指标 +5pp；不要看后改）；若 CI 含 0 且成本/重复率上升，停止，不再扫 overlap 网格；若 top5 重复率过高或 55/77 方向翻转，结论降为“无稳健 overlap 效应”。不能叫严格单变量 |
| P2 | D：小规模 answer rubric/gold answer 设计 | 选小 subset（如 20–30 query，含可答/不可答/多证据）；定义 gold answer、必要证据 span、引用充分性、faithfulness 四档；先冻结 rubric 再评 | 若 span 边界/充分性无法一致判定，标 unresolved；无 generator 就停在 rubric/gold 设计，不得用 LLM 自动分当 ground truth；不得由同一 keyword 同时定义 query 和评分 |
| P3 | B：同作者新 query | 先写 query 和 gold span，再看检索结果；冻结 hash；尽量新增事实簇，不复制现有 gold keyword；含负查询/多证据；标签写“author-authored nonblind” | 若大部分是原 query 改写/同事实簇，或 exact gold keyword 泄漏明显，停止，不叫独立测试；仍不得叫 blind |
| P4 | C：LLM 生成/二次标注 | 固定 prompt/seed/模型；全部标 synthetic/LLM；人工审计抽样；报 LLM-author agreement，不叫 human κ | 若 LLM query 明显复制 gold keyword、分布不匹配、标签无法审计，停止作为主证据，只能压力测试 |
| — | 独立盲测/第二人类 κ | 当前无第二标注者即不可执行 | 任何需要“独立盲测/人类 κ/人类 adjudication”的主张立即停止，不伪造；只能降级为 limitation 或招人后重做 |

A 之所以排 D 前：A 直接检验当前主指标的 chunking 稳健性和成本，低标注成本。D 必须在 B/C 前，否则新 query 仍没有 answerability/证据充分性标准，只会扩大循环。

---

## 3) 诚实呈现、不能说的话、最低补充

### 可诚实呈现

- 明确写：小 pilot、单作者、非盲、query 非独立、无第二人类标注、无人类 κ。
- 只报操作性词面指标：`gold_doc_keyword_chunk_hit@5`；报 query 数、方法、候选池、chunk 参数、截断率、原始 p 和校正后结果、配对差和 CI。
- 结论限定为：**在这些私有文档、这些单作者非盲 query 集、500 字符 v2 chunk 的操作性词面指标上，rerank 的点估计较高；这是探索性检索证据，不是语义证据命中、答案正确、引用忠实或可拒答证据。**
- 55/77、orig/paraphrase/new/expanded 分开报，不合并成“总 n”。

### 不能说

- 不能说 `evidence_span_hit` 是 semantic evidence span hit；不能说 answerability 已验证。
- 不能说 `doc_hit@5` 是 doc recall@5，`mrr@10` 是标准 doc MRR。
- 不能说 rerank“显著优于”RRF/BM25（未校正/小 n/共享事实）；最多说方向一致、探索性。
- 不能说 paraphrase28 是独立测试；不能说 LLM 标注是半盲人类标注或 human κ。
- 不能说 800 字符 chunk 敏感性干净；必须写“800 字符 + 512 token 截断条件下”。BGE-small 截断 373/3959≈9.4%，mmarco 168/3959≈4.2%。
- 不能说 overlap 是单变量因果效应；不能说 55 与 77 的可比结果未控制 query/distractor。
- 不能说当前支持 answer accuracy/citation/faithfulness/拒答。

### 最小但可发表的结论

分两层：

1. **检索-only pilot（technical report/workshop 可接受的最低线）**：补 metric registry 改名冻结、overlap 0/100 受控消融、按事实簇聚类和多重校正的配对统计、完整截断/重复 chunk/成本报告、明确 limitation。结论只写词面 chunk 命中方向性。
2. **若要声称 RAG answer/answerability**：最低还需独立 gold answer 与证据 span、负查询/多证据、固定 generator、答案正确性与 citation/faithfulness rubric、可拒答评测，以及至少第二人类标注者/真正盲测 query。当前约束下此层不可完成；不能靠 LLM 标注替代人类 κ，也不能靠同作者新 query 冒充盲测。

---

## 4) 代理指标误当 ground truth 与比较条件不等价

- **keyword containment 当 evidence ground truth**：会把同义证据、跨 chunk 证据、表格/隐含证据判错；也会把无关句中的 keyword 判对。
- **doc-first top50 去重当 doc recall/MRR**：受 chunk 数、overlap、每 doc chunk 密度和 top50 截断影响；不是全库 doc 排名。
- **lexical support 当 answerability**：既非必要也非充分。
- **LLM-author agreement 当 human κ**：只能叫 synthetic/LLM agreement。
- **overlap 消融不是严格单变量**：overlap=100 会改 chunk 数、索引大小、候选池、每 doc chunk 密度、top5 重复槽和 doc-first 排名。只能叫“固定最大字符和检索设置下的 chunking-policy 受控消融”；必须报结构变量，并同时看 dedup top5。
- **300/500/800 不是等价比较**：chunk 数、top5 总 token 预算、候选池、truncation 都变。应同时报 top-k chunk 和固定 token 预算结果；800 只能表述为“带模型截断的 800 字符条件”。
- **rerank vs BM25/dense 不是纯模型比较**：若 rerank 基于更大候选池，应写 pipeline 比较。
- **55 vs 77、new22 vs expanded22**：distractor 数和 query 集都可能不同，不能当同条件重复实验。
- **orig28+paraphrase28 非独立**：共享事实使配对检验和 n 被高估，必须聚类或分主/敏感性分析。
