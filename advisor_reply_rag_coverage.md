# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请审查一个针对“多证据 top-5 完整性塌陷”的创新方法是否成立，并指出定义/对照/功效/过拟合问题。不要客套。
> 
> 背景（2026-12-24，77 篇私有文档、multi39 synthetic 并列双源 39 条/78 必需 unit；advisor-authored、非人类盲测）：
> - 现状：multi39 top50 候选 `all_required_units@50`：BM25 84.62 / RRF 82.05 / mmarco 82.05 / BGE 82.05 / dense 17.95；但 top5 `all_required_units@5`：BM25 64.10 / RRF 28.21 / mmarco 5.13 / BGE 71.79。mmarco 失败在 top5 排序保留。
> - 我做了离线 top-5 选择启发式（不训练、不动 top50 候选；用现有 `top50_ids` 顺序）：
>   1) `qcover_0.5`：贪心选 5 个 chunk，分数 = 0.5*(按 rerank rank 归一化 relevance) + 0.5*(新覆盖的 query jieba token 比例)；无阈值调参。
>   2) `doc_diverse5`：优先选不同 doc。
>   3) `mmr_lam0.7`：用 chunk embedding 余弦做 MMR（λ=0.7）。
>   4) `diverse2`：强制 top5 至少出现 2 个不同 doc。
> - 结果（multi39）：BGE baseline all@5 71.79；qcover 74.36 (+2.56pp，1 gain/0 loss，CI[0,7.69]，p=1.0)；doc_diverse5 64.10 (−7.69)；mmr 71.79；diverse2 71.79。mmarco baseline 5.13；qcover 25.64 (+20.51pp，8/0，CI[7.69,33.33]，p=.0078)；doc_diverse5 15.38 (+10.26，4/0)；mmr 7.69；diverse2 7.69。multi21 BGE：baseline71.43，qcover76.19(+4.76,1/0,p=1), mmr76.19。
> - 查资料：submodular packing 相对 greedy top-k 提高 evidence diversity 约 18%、citation recall 85 vs83；HERO 用 facility location 控 relevance-diversity。当前只是 top-5 选择层启发式，未改 top50 候选，未做端到端生成。
> - 我计划：在 single24/paraphrase24 上只做 BGE rerank 并应用同一 qcover_0.5，检查是否伤害单证据任务；不调 alpha；若无伤害再考虑作为 multi-evidence 候选方法；不能称显著/最优。
> 
> 请回答：
> 1) qcover_0.5 是合理创新还是 post-hoc 过拟合？在 multi39 上用单一 alpha=.5 且无验证集，如何正确表述/需要哪些预注册或对照？
> 2) 必须补哪些定义/充要条件（如 relevance 归一化、query token coverage 的语义、coverage 与正确性的关系、同文档重复 chunk、evidence unit 必须 vs query term 覆盖的必要/充分）？
> 3) 在 single/para 上验证是否足够？是否还需要其他 baseline（BM25 qcover、RRF qcover、oracle top50 coverage 上限）？
> 4) 优先级与停止条件：值得继续把 qcover 做进检索器/生成器吗，还是 BGE rerank 已足够、停在“诊断”？

---

## 顾问答复

**结论：当前 qcover_0.5 不能成立为“创新方法”，只能算事后诊断性启发式。** BGE 上的 +2.56pp 是 1/39 个 query 的 gain、0 loss，CI[0,7.69]、p=1，不显著；mmarco 的 +20.51pp 虽 p=.0078，但它是事后选中、n=39、跨 4 个启发式×多 reranker 的多重比较，而且 qcover 后 25.64 仍远低于 BGE baseline 71.79。不能称显著、最优、方法创新，也不能称“多证据机制成立”。

### 1) 创新还是 post-hoc 过拟合；如何表述与预注册

判定：**post-hoc heuristic / diagnostic，不是已验证创新。** 理由：

- multi39 的 top5 塌陷先被观察，再在同一 multi39 上设计并评估 qcover；没有留出集。
- “无阈值调参”不等于无超参：α=0.5、tokenizer=jieba、stopword、分母、relevance 归一化方式、k=5、启发式族（qcover/doc_diverse/MMR/diverse2）都是选择。
- 多重比较：4 个启发式 × 2 个 reranker × 多个数据集，p=.0078 未做 multiplicity 校正；若按 24 次比较，Bonferroni 阈值约 .002，不显著。
- 功效不足：BGE 只多 1 个 query，CI 宽；mmarco 8/0 仍 n=39，且 mmarco 本身是被诊断出的失败 ranker，存在选择偏差。
- advisor-authored、非人类盲测：unit 定义和 query 构造均可能绑定作者预期；外部效度弱。

正确表述应为：

> 在 multi39 上事后诊断：固定 α=0.5 的 query-token-coverage-biased greedy top5 选择，在固定 top50 候选池内，相对原 top5 在 BGE 上增加 1/39（不显著），在 mmarco 上修复 8/39（事后、未跨 reranker 验证）。该结果只说明弱 reranker 的排序保留问题可能被 token coverage 部分缓解，不证明多证据完整性方法成立。

需要预注册/对照：

- 在未看过的 multi-evidence 留出集上冻结：qcover 公式、relevance 归一化公式、jieba/stopword、coverage 分母、tie-break、k=5、只用 top50_ids 顺序、不调 α。
- 主终点：`all_required_units@5`；次终点：required-unit recall@5、单证据任务伤害、per-query 表。
- 对照必须同候选池：relevance-only greedy（α=1）、coverage-only（α=0）、random-5 from top50、BM25/RRF/mmarco/BGE 各自 +qcover、doc_diverse/MMR、oracle top50 coverage@5。
- α 敏感性曲线 0/0.25/0.5/0.75/1 全报；若调 α，必须 nested CV/独立验证集，不能在测试集选。
- 统计：exact McNemar 的 discordant counts、配对 bootstrap CI、多重比较校正；单证据任务预定义非劣界。
- unit 标注需独立、盲法、双人 adjudication；不能只用 advisor-authored 非盲标签。

### 2) 必须补的定义/充要条件

必须写清：

- **候选池与选择**：top50_ids 来自哪个 ranker/reranker；是否去重；rank 1..50 的定义；ties；baseline 是否就是前 5 个 chunk；qcover 是否只做子集选择。
- **relevance 归一化**：必须给公式。例如 rank 归一化 `r_i=(50-rank_i)/49`，还是 rerank score min-max，还是 `1/rank`。不同公式改变 α=.5 的实际含义。若按 top50 rank 归一化，top5 的 relevance 只在约 [0.92,1]，α=.5 并非“50% relevance/50% coverage”的语义。必须报告 scale 依赖。
- **query token coverage 语义**：jieba token set 是否去停用词、标点、大小写、重复 token；分母是 |unique query tokens| 还是带权 IDF；chunk 端如何 tokenize；“new coverage”是否 union；是否按 chunk 长度归一化。query token coverage 是表面 token 覆盖，不是语义 evidence 覆盖。
- **evidence unit 定义**：每个 query 的 required unit ID/span/来源；unit 跨 chunk 如何处理；同一 unit 在多个 chunk 出现是否只计一次；overlap chunk 是否算同一证据；dual-source 是否要求每个 source 至少一个 chunk。`all_required_units@k` 必须定义为“每个 required unit 至少被一个 selected chunk 覆盖”，并同时报 unit recall 与 all-or-nothing。
- **coverage 与正确性关系**：token coverage 既非 required unit 覆盖的必要条件，也非充分条件。chunk 可含 query token 却无 required unit；也可含 required unit 但无 query token。必须给 token coverage 与 unit recall 的混淆矩阵/相关，不得用 token coverage 代替 completeness。
- **同文档重复 chunk**：qcover 可能反复选同 doc 的高 token coverage chunk。必须报告 selected top5 的 doc 数、同 doc chunk 数、overlap；若任务要求 dual-source，则应定义 source-aware coverage，而不是一般 doc diversity。doc_diverse5 在 BGE 上 −7.69 已说明“强制 doc 多样”不是通用必要条件。
- **必要/充分**：对 `all_required_units@5` 而言，五个 chunk 覆盖全部 required units 是定义上的充要条件；但 qcover token coverage 不是充要条件。relevance top5 也不是。必须把“候选池 recall@50”和“选择层 completeness@5”分开：@50 是上限，@5 是选择结果。

### 3) single/para 验证是否足够；还需哪些 baseline

不够。single24/paraphrase24 只能检查“是否伤害单证据”，不能证明多证据泛化。必须补：

- **跨 reranker**：BM25+qcover、RRF+qcover、mmarco+qcover、BGE+qcover 全做；否则无法区分“多证据方法”与“弱 reranker 修复”。若只在 mmarco 有效而 mmarco+qcover 仍低于 BGE baseline，就不能作为部署方法。
- **oracle 上限**：每个 query 在 top50 中选 5 个 chunk 能覆盖的最大 required units（oracle top50 coverage@5），聚合为 oracle@5。用它分离候选池不足与选择层不足。BGE all@50=82.05、all@5=71.79，oracle@5 是必须报的 ceiling；mmarco all@50=82.05、qcover=25.64，说明排序保留问题巨大，但不能用 qcover 结果冒充接近上限。
- **随机与消融对照**：random-5 from top50、shuffled top50、relevance-only、coverage-only、doc-diverse、MMR、同复杂度 greedy relevance+coverage。缺 coverage-only 就不能说明收益来自 coverage；缺 relevance-only 就不能说明不是 greedy 重排。
- **多证据留出集**：multi39 不能既 discovery 又 confirmation；multi21 若同源同作者，也不算独立。需要独立 multi-evidence 集、不同 query 长度/required unit 数/文档结构；最好人类盲标。
- **生成端不是当前必需**：在检索选择层未过留出验证前，不做端到端生成，否则只是把未成立的选择收益包装成 RAG 方法。

### 4) 优先级与停止条件

优先级：

1. **P0 定义与上限**：冻结 qcover 公式；补 oracle@5、random-5、α=0/1、同候选池对照；报 per-query discordant 和 exact CI；重写结论为“诊断性观察”。
2. **P1 跨 ranker + 留出验证**：在独立 multi-evidence 留出集上只测冻结 qcover；同时在 single24/para24 做非劣。若 BGE+qcover 无留出增益，或仅 mmarco 增益且 mmarco+qcover < BGE baseline，停止。
3. **P2 才考虑选择层方法化**：只有留出集上相对 BGE rerank 稳定增益、单证据不伤害、且显著缩小 oracle gap，才可称候选选择策略。仍不应直接改 retriever/generator。

停止条件建议：

- BGE+qcover 在独立 multi 集上 CI 包含 0 或增益 < 预定义最小实用值；
- 单证据/paraphrase 伤害超过预定义非劣界；
- qcover 只修复 mmarco 但绝对值仍低于 BGE rerank；
- oracle@5 与 baseline 差距很小，说明选择层不是瓶颈；
- 需要靠调 α 才成立。

**当前建议：停在“诊断”层。** BGE rerank 已是现有最强实用 baseline；qcover 在 BGE 上只多 1 个 query，不显著；mmarco 的改善不能改变 BGE 更优的事实。把 qcover 做进检索器/生成器现在不成立；最多继续做固定启发式的留出验证和 oracle 分析。
