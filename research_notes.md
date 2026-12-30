# RAG 优化调研记录（2026-12-23）

> 来源为公开检索摘要（DeepSeek 搜索）；执行时以原始论文/页面为准。

- **CRUD-RAG: A Comprehensive Chinese Benchmark for RAG**（ACM TOIS 2025）
  - https://dl.acm.org/doi/full/10.1145/3701228
  - 要点：中文 RAG 基准；chunk overlap 对 accuracy/recall 有明显影响；Hybrid+Rerank 常用 BGE reranker（如 bge-rank）作为强基线。用于：把 chunk size/overlap 和 reranker 作为优先消融变量。
- **HYPER-RAG: Evaluating Hyperparameter Trade-Offs in Biomedical RAG**（2026）
  - https://ieeexplore.ieee.org/document/11377827
  - 要点：比较 dense / BM25 / hybrid 三种 retriever、top-k 和 optional cross-encoder rerank；强调超参数对比。用于：检索器对比要控制 top-k 与 rerank 开关。
- **Ship Reliable RAG: Evals That Grow with Your Retrieval Complexity**（2026）
  - https://zenodo-rdm.web.cern.ch/records/22759839
  - 要点：从 BM25 起步，逐步加语义 embedding、hybrid、rerank；评测要与检索复杂度同步增长。用于：按层做基线（BM25 → dense → hybrid → rerank）。
- **Survey and Benchmarking of Retrieval Methods for Enterprise RAG**（2026）
  - https://ieeexplore.ieee.org/document/11430920
  - 要点：稀疏/稠密/混合/rerank 在 accuracy、efficiency、deployment fit 上各有取舍。用于：不能只看命中率，还要记录延迟/成本。
- **From BM25 to Corrective RAG: Benchmarking Retrieval Strategies for Text-and-Table Documents**（2026）
  - https://scixplorer.org/abs/2026arXiv260401733A/
  - 要点：金融文本+表格混合语料上，比较 sparse/dense/hybrid/rerank/query expansion 等；用 Recall@k、MRR、nDCG 评检索。用于：我们的金融 docs 以表格/数字术语为主，BM25 强并不意外；rerank/chunking 要单独测。
- **DeepEval RAG 评测实践**（腾讯云，2026-11-19）
  - https://cloud.tencent.com.cn/developer/article/2789018
  - 要点：每次只改一个变量；chunk_size 256/512/800、top_k 3/5/8/12、query rewrite、hybrid、reranker、embedding model 分别消融；记录 Recall@K、MRR、延迟、成本。用于：消融矩阵与停止条件。
- **RAG 检索差，别急着换 Embedding 模型，查这四件事**（阿里云，2026-12-16）
  - https://developer.aliyun.com/article/1800966
  - 要点：先查 query/doc 编码一致、相似度阈值误用、单路召回盲区；加指令、归一化、混合检索+重排可能比换大模型更有效。用于：先测 BGE/指令和混合，不先下“dense 不行”的结论。

## 对本实验的直接含义

1. 先修 **reranker 截断** 与 **评测标签**，再比较 retriever。
2. chunk size/overlap、embedding model、hybrid 权重、rerank depth 是四个主要单变量。
3. 指标要有：doc/chunk Recall@k、MRR、正文 evidence（不含标题）、随机基线、bootstrap CI、延迟。
4. BM25 强是一个要解释的现象，不是结论：在这类术语/数字密集的中文技术文档上稀疏检索本来就有优势；要扩到自然问句验证。

## 2026-12-23 晚（P0/P1 复核轮）查资料记录

- 尝试用 wigolo 搜索/抓取关于 Cohen's kappa、TREC pooling、chunk overlap 的资料：`search` 返回 off_query/timeout（engine pool degraded），Wikipedia `fetch` 超时；缓存为空。**本轮未取得新的外部资料，不据此新增外部断言**。
- 仅沿用已有 IR/评测常识与顾问复核（`advisor_reply_rag_next.md`）：kappa 需报告一致率与 κ 并注意 prevalence 悖论；qrels 常由 pooling 构建而非全量判定；overlap 会改变 chunk 数/候选池，不是严格单变量。

## 2026-12-23 晚（第二次查资料，改用 `_ds_search.py`）

- 检索：`LLM-generated evaluation queries bias retrieval benchmark`
  - 命中：Rahmani, Yilmaz, Craswell, *Towards Understanding Bias in Synthetic Data for Evaluation* (CIKM 2025, DOI 10.1145/3746252.3760908)。摘要指出 LLM 合成 query/label/test collection 虽能降成本，但会引入评测偏差，需要分析其对系统排名和结论的影响。
  - 对我们的含义：顾问/LLM 代写 query 只能标为 **synthetic / advisor-authored, blind-to-system**，不能当人类盲测或人类 κ；必须报告 query 与源摘录的词面重合、是否可核验 quote。
- 检索：`RAG evaluation faithfulness answer correctness human annotation LLM judge calibration`
  - 命中：*The RAT: A Unified Bayesian Model for RAG Evaluation* (EMNLP 2026) 区分 task success、generator success、abstention/answer correctness；
  - 命中：*A Three-Stage LLM Evaluation Framework for RAG Systems...* (2026) 报告 Judge-only vs Review/Arbitration 与 human QWK 差异，说明单 LLM judge 需与人工校准；
  - 命中：材料科学 RAG 基准（J. Chem. Inf. Model. 2026）用 human experts 校准多个 LLM judges。
  - 对我们的含义：answer eval 必须分开报检索命中 / answer correctness / faithfulness / abstention，且 LLM judge 不能当 ground truth；当前无人工校准时只能做 rubric 与小规模 synthetic pilot，不能声称 human κ/answer accuracy。

## 2026-12-23 深夜（第三次查资料：multi-evidence completeness / abstention）

- 检索 `multi-evidence retrieval evaluation RAG evidence recall all evidence coverage` 命中：
  - *Recall Is Not Completeness: Retrieving All the Evidence a Question Needs* (NLLP 2026)：证明 recall 可以很高但完整覆盖（completeness，所有 gold items 都 retrieved）很低；completeness 强烈影响 answer correctness（HotpotQA 上 all-support 检索时 reader EM 0.212→0.553）。⇒ 必须把 **any-hit / recall@k / all-evidence completeness@k** 分开定义与报告。
  - *Do Current Retrievers Cover All the Evidence? A Controlled Study of Conjunctive Cross-Page Retrieval* (arXiv 2607.24165)：多条件 conjunctive 检索需条件级覆盖分解，文中多个 generic rerankers 反而降低 Gold-NDCG。⇒ 多证据任务里 rerank 未必单调增益，需单独评。
  - *The Bottleneck Is Retrieval, Not Reading* (EMNLP 2026 findings) 与 *JATA* (2026)：强调 retrieval coverage / evidence fitness / admission 分层。
- 检索 `RAG unanswerable questions abstention evaluation benchmark` 命中：
  - *Faithful or Silent? Evaluating Retrieval Design and Abstention Behavior in Medical RAG* (Zenodo 2026)：held-out-context 构造 250 条可验证 unanswerable 问题 + 244 条 evidence-free traps；⇒ unanswerable 必须用**受控缺失上下文/可验证负例**构造，不能凭“关键词没出现”判定。
  - unanswerability 综述（Artificial Intelligence Review 2025）与 AbstentionBench：生成模型在不可答问题下会用先验知识“填空”，需单独评拒答/假答。
- 对本实验的约束：当前所有 query 都是单证据可答；下一步若补 multi-evidence，须分别定义 `evidence_recall@5`（必需 quote 的命中比例）与 `all_evidence_completeness@5`（全部必需 quote 均在 top5），不能只报 any-hit；unanswerable 需要受控“闭集缺证据”构造与可验证 gold 判据，当前先不做假负例。

## 2026-12-24（第四次查资料：synthetic query 分布 / 语料子采样）

- 检索 `synthetic queries LLM generated evaluation retrieval diversity coverage limitations` 命中：
  - *Beyond Benchmark Scores: How Synthetic and Authentic Query Distributions Diverge in RAG Evaluation* (arXiv 2609.14579)：1,851 条 synthetic vs 165 条 authentic；即使把 synthetic 子采样到同规模 165，类别分布 JS 距离 0.016 bits 仍远低于与 authentic 的 0.203 bits；⇒ **扩 synthetic 数量不能修复分布错配**，只能作压力测试。
  - *GenTREC* (ACM TOIS 2026)：LLM 生成的 test collection 与原有人工集合不完全同分布（topic cluster 隔离/漂移缺失）；relevance 假设约 79% 正确（随主题变化）；⇒ synthetic 标签需审计，不能当人类 qrels。
- 检索 `retrieval evaluation corpus size distractors ranking robustness benchmark` 命中：
  - *Bridging the Gap between Subsampled and Full-Corpus Evaluation* (2026)：相关文档+curated distractors 的子语料会改变排序，未观测的非相关文档影响需概率模型校正；⇒ 扩大/抽样语料时，distractor 分布变化本身就是混淆变量，不能把 55/77/更大 corpus 的横比当纯 corpus size 效应。
  - 另一工作显示不同检索方法对 corpus size 的退化曲线不同（5K–200K 分离成两种 regime）；⇒ 小语料排名不可外推到大 corpus。
- 结论：扩样前先问“扩什么能增加信息量”。synthetic query 扩量不能修复分布偏差；corpus 扩样会改变 distractor 池，必须固定 query 且报告候选池/文档长度/分层；主指标仍是操作性命中，不是 answer accuracy。

## 2026-12-24（第五次查资料：paired binary power / McNemar）

- 检索 `sample size paired binary outcomes McNemar power discordant pairs` 命中：
  - Lennox & Sherman (Stat Med 2009) *Efficient experimental design for binary matched pairs data*：McNemar 的检验功效取决于 discordant pairs 比例，设计需评估 discordance 参数范围；
  - Royston et al. (Stat Med 2006) *Exact conditional and unconditional sample size for pair-matched studies*：配对二分结局的样本量按 exact/conditional 计算，不能只看总 n；
  - 其他 RAG 评估论文报告 paired McNemar 并做 Bonferroni 校正。
- 对本实验：n=8/12/21 时若 discordant pairs 少，McNemar p 与 CI 都很宽；必须同时报 a_only/b_only（discordant）数和 BH/Bonferroni 校正后的 q；discordant <8 时只描述、不宣称显著。下一批扩 AND 集到 21 条也必须按此纪律报告。

## 2026-12-24（第六次查资料：equivalence/TOST）

- 检索 `equivalence test paired proportions TOST confidence interval sample size` 命中：
  - TOST（two one-sided tests）在 α 下等价于 `100(1−2α)%` 置信区间完全落在 `(−Δ, Δ)` 内；样本量与配对差标准差/界 Δ 有关。
  - 配对相似性检验文献（2007）：相似性/等价检验不用于“发现差异”，没有显著差异 ≠ 等价；需要预注册 margin Δ 与相应 CI。
- 对本实验：上轮 154 臂无可测变化（CI 含 0）只能判 inconclusive；下一 chunk-matched 臂若要谈“等价/稳健”，必须预注册 δ（如 10pp）并用 paired difference 的 CI（或 TOST）落在 ±δ 内才可说；否则只报点估计与 CI，不用“无影响/稳健”。

## 2026-12-24（第七次查资料：paraphrase retrieval instability）

- 检索 `query paraphrase lexical overlap retrieval robustness evaluation` 命中 Uncertain NLP 2026（paraphrase instability）：paraphrasing 改变 32–50% top-20 retrieval set；lexical change 只部分解释变化（同一内容词集合的改写也会变）；应把 paraphrase 作为单独的关键词面压力层，而不是当独立样本或真实分布。→ 支持扩 paraphrase/negative 层，但不能合并成 independent n。

## 2026-12-24（第八次查资料：LLM 共识 ≠ 人类对齐）

- 检索 `LLM judge evaluation agreement multi-judge answer correctness rubric reliability` 命中：
  - *The Geometry of LLM-as-Judge: Why Inter-LLM Consensus Is Not Human Alignment* (EMNLP 2026 findings)：LLM judges 互相一致可能源于共同盲点；judge-judge 一致不能替代 judge-human 对齐，需同时报 spread/effective rank/角度等。
  - *Beyond the Illusion of Consensus* (EMNLP 2026)：共享 rubric 会制造表面共识（“Evaluation Illusion”）；换成独立生成 rubric 后一致性可降 62%。
- 对本实验约束：三位 LLM judge（Hy4/MiniMax/DeepSeek）v2 高一致（correctness QWK .864–.967）只能报 **LLM-LLM consensus**，不能写成 answer accuracy 或 human alignment；共享同一 rubric 正是表面共识风险源；仍必须标注无 human κ，不能声称人类校准。

## 2026-12-24（第九次查资料：query decomposition 的收益与代价 / 下一步确认性设计）

- `_ds_search.py` 检索 `query decomposition RAG multi-aspect retrieval evaluation benchmark held-out`：
  - University of Glasgow Terrier Team at TREC RAG 2025：对段落级多 aspect 查询做显式子查询分解 + 独立/级联 RAG；报告显式分解提高覆盖率（coverage）但**每个 query 平均检索次数显著增加**（Run1 9.71 vs Run2 3.82 searches/query），且最终答案常只覆盖原信息需求的一部分/遗漏 vital nuggets；分解质量与长程生成是主要瓶颈。→ 与我们的发现一致：分解把候选/检索预算翻倍，收益应看同预算基线，且不能把「多查几次」当分解语义效应。
  - ChronoQA（Nature Sci Data 2025，表）：Query Decomposition 在多证据（Multiple）Recall@10 提升明显（Native 35.6→Decomposition 53.9 等；单证据 Single 反而基本持平/略降 77.1→76.5）。→ 支持多证据层做分解，但单证据 sanity 只能证明未见明显伤害，不能证明非劣；也提示需要在独立多证据题上确认，并做同预算/改写对照。
  - M4DocBench（ACM 2026）把「subquery decomposition」当中间标注维度；提醒 benchmark 设计应区分 multi-hop 推理与 multi-document 并列证据，不得把我们的 multi39 标成 multi-hop。
- 结论（供顾问审阅）：下一步最有信息量的不是继续在 multi39 调 merge，而是构建**独立 held-out 多证据确认集**（新 chunk 对、冻结方法/合并/分析计划后一次跑完），并按观测 discordant 率估算样本量（观测 +5/-1，净 +4/39≈10pp；若同效应要在 exact McNemar 下达净 discordant≥6 约需 n≈60）；同时讨论 same-k 改写/重复查询 placebo 是否能分离分解语义与多查询效应。

## 2026-12-24（第十次查资料：evidence 指标与评测效度；定义审计）

- `_ds_search.py` 检索 `RAG evaluation evidence recall exact quote span matching normalization qrels limitations synthetic queries bias held-out` 命中：
  - RAG 评测综述/调查（Springer AI Review 2026；ACM Computing Surveys 2026）：retrieval 质量常用 Precision@k / Recall@k / Hit Rate / MRR / MAP 与固定相关证据集，generation 需另评；answer 与 faithfulness 含相关性、忠实性、grounding 等不同维度，retrieval 命中不能推出 answer 正确；UDCG 等工作强调 distractor 对生成的影响，说明“证据在 top-k”不等于下游答案质量。
  - RAG QA 评测框架 gap（CEUR 2026）：传统 lexical metric 在否定/同义变换下稳健性差；context metrics 近随机；无统一标准，说明我们的 quote/keyword 锚定必须明确 limited operational metric。
  - RAG 评测分类（Springer）：检索召回/上下文相关性 ≠ 答案忠实/答案正确；多跳/多文档/多轮应区分；结合 M4DocBench（ACM 2026）提示不得把并列双源 multi39 叫 multi-hop。
- 对本次定义审计的约束：规范必须写死 normalizer、anchor type、allowed source doc、unit 原子性、m=0/空 acceptable 分母、B 深度标签；当前 588/588 mapping 与 legacy 相同只是现有数据重合，不是定义等价或外部效度证明；retrieval coverage 只能叫 operational evidence coverage，不能外推 answer accuracy/human relevance。

## 2026-12-24（第十一次查资料：query rewriting 对照与预算匹配）

- `_ds_search.py` 检索 `RAG query decomposition controlled ablation same number of retrievals paraphrase control sample size paired evaluation`：
  - *Better Together: Complementary Query Rewriting Under a Strong RAG Baseline* (EMNLP 2026 Industry)：强 baseline（BGE dense + cross-encoder + MMR）上，rewriting 单独至多与强 baseline 竞争；预算匹配控制（TopK-100 reranking、multi-pass HNSW）只捕获约 40% 增益；AmbigNQ 上盲目融合反而伤害。→ 支持 B 的四臂需要 A1 B=100 与 A3 same-k 完整改写，且不要把任何多查询收益都归因于原子分解。
  - *Auditing RAG Necessity* (EMNLP 2026) 附录：paraphrase prompt 要求保持每个事实/实体/数字/日期；用改写做稳定性/来源依赖对照。→ 支持 same-k 完整改写 prompt 必须保留实体/数字/约束，且需要自动/盲审计防拆子问。
  - DeRetSyn (medRxiv 2025) 消融分解模块：去掉分解 accuracy 63.0→59.2（但仍是 single-context 医疗任务）；分解失败模式包括子问过宽/过窄/漏重点。→ 支持对分解忠实度审计与不能从单一任务外推。
- 对当前结论：C 的 score merge 只是 post-hoc 机制诊断；B 未过 P0 不得开跑；预算匹配（B=100）和完整改写主动对照是必要对照，不是可选。

## 2026-12-24（第十二次查资料：多向/dyadic cluster bootstrap 与配对推断）

- `_ds_search.py` 检索 `multiway cluster bootstrap pigeonhole bootstrap dyadic data paired binary outcomes McNemar clustered standard error`：
  - Cameron & Miller 讲义：two-way clustering 需 `V_G + V_H − V_{G∩H}`；dyadic clustering 需额外覆盖 `g=h' / h=g'` 的跨端点依赖；pigeonhole bootstrap（Owen 2007；Davezies, D'Haultfoeuille & Guyonvarch 2021）对每个坐标独立有放回抽样，权重为各坐标重抽样次数乘积，适用于交换阵列表格；多向聚类协方差矩阵不保证 PSD。
  - 对 multi39：两 endpoint 文档角色交叉（A/B 端点 unique 34/33、跨端重叠 15），query bootstrap 未覆盖 doc 复用；采用 pigeonhole 加权比率 + node single-weight 敏感性（均 5000 次）；exact McNemar 因共享 doc/fact 仅可描述；有效独立不一致簇 <10 时不做确认性 cluster 结论。
  - 对 C/primary 的结论：doc-cluster CI 均包含 0，C vs primary 仅 R03 单例；不得称显著/趋势/机制成立。

## 2026-12-24（第十三次查资料：探索/确认边界与多重比较追账）

- `_ds_search.py` 检索 `retrospective statistical claims cluster dependence multiple comparisons pre-registration analysis ledger tagging exploratory confirmatory`：
  - *Massaging Significance in the Age of Open Science*（2026）：预注册作为“菜单”/模糊化、探索着确认外衣、选择性报告 robustness 会抬高假阳性与效应夸大；必须显式分开 planned vs exploratory。
  - QATT 报告（Zenodo 2026）：37 tests α=.05 期望 ~1.85 假显著；探索研究只能生成假设，不能同时确认；建议层级 gatekeeping、预注册、报告全部选择。
  - Zenodo 预注册 v1.1：分析计划与主/次检验、multiple comparison 校正必须在开数据前冻结并 hash。
- 对本实验：v3.1 claims ledger 冻结 `confirmatory_supported=0`、`frozen_no_confirmatory`；410 字段全部 descriptive/posthoc 标签；旧“显著/趋势/等效/机制/人类”措辞 invalid/retract；新确认性实验须新 v4 预注册+独立作者/盲审+cluster-aware+raw artifact。

## 2026-12-24（第十四次查资料：no-retrieval 消融与参数知识）

- `_ds_search.py` 检索 `RAG no retrieval ablation parametric knowledge baseline evidence sensitivity oracle retrieval evaluation`：
  - *Auditing RAG Necessity: A Conformal Test for Source-Independent Answers* (EMNLP 2026)：无文档时 78% SI-flagged queries 仍正确（较未 flagged 22%），说明高 parametric recall 会让检索归因失效；结论需 no-retrieval 对照。
  - *RAG Utilization Study* (Zenodo 2026)：UNKNOWN 题上 oracle 检索提升但绝对利用率低；KNOWN 题上加 contexts 会破坏 42–64% 原本正确的参数知识（context distraction）；指出必须分开测 no-retrieval/ retrieved/ oracle。
  - 医疗 RAG 诊断（ScienceDirect 2026）：Text-based retrieval 未必优于 parametric-only，且检索上下文会把模型推离参数先验；强调 per-question / 聚类感知与人工校准。
- 对本诊断：我们在 16 条私有文档 multi query 上补 N1 parametric 与 N2 strict-empty：均 16/16 abstain；N1 correctness mean .25 vs oracle 2.562 / retrieved 2.125；描述性支持 evidence sensitivity（无上下文无法作答），但 n=16/self-family LLM judge/无 human κ，不报 accuracy/显著/确认；N2 全 abstain 仅证明 strict prompt 遵守；N1 与 oracle 差值非纯 context 消融。

## 2026-12-24（第十五次查资料：LLM judge 自偏好与独立工评审）

- `_ds_search.py` 检索 `LLM judge self-preference bias independent judge multi-judge agreement RAG answer evaluation`：
  - *Auditing and Debiasing LLM-as-a-Judge Evaluation with a Bias-Aware Panel*（Zenodo 2026）：单 judge 87.6% agreement 但有 position/verbosity/self-preference 偏置；swap 只消 position，naive panel 可放大共享偏置；共享 rubric 是 common-mode 输入；需 panel+swap/独立审计。
  - *Self-Preference Bias in Rubric-Based Evaluation*（arXiv 2604.06996）：即使客观 rubric，judge 对同 family 输出错误判满足的几率可高 >50%；ensembling 减轻但不消除。
  - Zenodo peer-verification-independence：LLM ensemble 与最好单成员 agreement/kappa 可能下降且有相关性误差；共享 rubric 会造成表面共识。
- 对本诊断实践：Use MiniMax-M4 非 DeepSeek 生成器 family 对同一 64 条盲化输入复核 `answer_judge_nr_prompt_1..8`；结果方向一致（correctness QWK .986, exact 61/64, within1 64/64），但仍共享 rubric/同输入，不能当 human κ 或确认性；GLM-5.4 误选单批隔离未入统计。

## 2026-12-24（第十六次查资料：三 judge 面板与人工校准）

- `_ds_search.py` 检索 `multi-judge LLM panel inter-rater agreement QWK RAG evaluation human calibration three judges`：
  - *A Three-Stage LLM Evaluation Framework for RAG Systems*（ACM 2026）：单 judge vs Judge-Review-Arbitration 在人工标注上 QWK correctness 0.726→0.853、faithfulness 0.704→0.837、completeness 0.689→0.825；说明需 Review/Arbitration 与人类锚点，不是直接 LLM 投票。
  - *Evaluating generative AI chatbots... LLM-as-a-judge and human ratings*（Springer 2026）：三人独立评分 + 校准；QWK 用于 ordinal；inter-human QWK 0.62 vs human-to-LLM 0.69（correctness）；高 LLM-human IRR 不意味着更好 valid；需 blind 与校准。
  - arXiv 2603.13168：judge-expert 同时报 agreement（QWK）与 closeness（MAE/within 0.5），且需要专家均值锚点。
- 对本轮：DeepSeek/MiniMax-M4/Hy4.1 flash 三 judge 在 no-retrieval 诊断上 correctness QWK .976–.990、均方向一致；但仍共享 rubric/输入且没有 human 锚点，不能将 LLM-LLM consensus 当 human κ；顾问指出第三 judge 边际价值低，下一步优先人工/独立校准，停止继续加 judge。

## 2026-12-24（第十七次查资料：generator-family sensitivity / 多模型 RAG 消融）

- `_ds_search.py` 检索 `RAG answer generation model family robustness replication oracle retrieval no-retrieval ablation different generator models`：
  - *VERGE*（AACL 2026）：跨 4 个 LLM、3 chunk size、3 retriever + closed-book/oracle 消融（n=2854），说明跨 generator family 复现实验是标准需求；不同 generator 的 oracle/closed-book gap 不同。
  - DECLINEcRAFT（arXiv 2610.28340）：27 LLM/40配置；无检索→single-shot RAG 的 Correct Abstention Rate 17.1%→56.4%，answer accuracy 24.3%→68.5%；强调跨模型、no-retrieval/RAG/iterative 对照与 judge 校准。
  - arXiv 2610.23480：不同 backbone 下 harness/RAG 收益不同；验证需跨 backbone。
- 对本轮：用用户指定 WorkBuddy Hy4.1 flash 对 16 queries×4 arms 复现 DeepSeek generator 的 no-retrieval/oracle/retrieved 模式；结果描述性保持（oracle2.625/retrieved2.188/N1.375/N2 0；与 DeepSeek同judge差异小），但 n=16/LLM-only/共享rubric/跨generator judge偏置风险，不确认。

## 2026-12-24（第十八次查资料：人工评分 vs LLM judge；human-perspective rubric）

- `_ds_search.py` 检索 `LLM judge agreement higher than human inter-rater reliability human evaluation inferior unreliable rubric human perspective prompt`：
  - 医学 OSCE 研究（Oxford Academic 2026）：faculty 内部 ICC .74–.97，但 human-LLM ICC 仅 .01–.24；提示 human 亦可能不稳定/LLM 绝对分不匹配，不能假定 LLM 或 human 任一为 gold。
  - 医学生视频研究（ScienceDirect 2026）：rubric-only prompt 平均高估 25.7 分，critical expert-style prompt 反而低估 8.5 分——**prompt 策略可翻转偏差方向**；必须用明确分数锚点/事实清单，不能只用 persona/severity 词。
  - LLM Essay Scoring（arXiv 2604.00259）：holistic QWK~0.6、analytic 有稳定负向偏置；bias-correction-first 思想，需小校准集但不宜无锚点。
  - 教学评估研究（Taylor & Francis 2026）：GenAI 与 human 在复杂/主观标准一致性差，human 自身也有变异；不能简单用 human 替代。
- 对本轮：按用户要求告诉顾问人工比不过 LLM；顾问 `advisor_reply_rag_human_weak.md` 接受修订 Gate D（LLM panel + operational human-perspective rubric + 盲化 + disagreement/sensitivity），但要求 rubric 可审计、禁 severity 词、paired 报告，不写 human-calibrated/confirmatory；本轮 v3.2 paired 结果 QWK .986–.990、rank 一致、无 severity flip，但仍 limited panel、无 human κ。

## 2026-12-24（第十九次查资料：新 item 预注册检索验证与 cluster bootstrap）

- `_ds_search.py` 检索 `pre-registered new item retrieval evaluation score fusion query decomposition multi-evidence cluster bootstrap validation`：
  - Zenodo 2026 预注册论文示例：主对比 paired item-level exact McNemar + item-cluster bootstrap（20,000 replicates），并报告 secondary/interaction/strata；强调冻结 manifest、primary 唯一、new-item sensitivity。
  - 预注册 fusion 示例：固定权重/单一 arm，不扫参数；预注册主对比与排序 veto；失败即答案，不能事后挑权重。
  - 另一检索评估：source-cluster bootstrap (B=10,000, ratio-of-sums, 2.5th percentile) 与条件 group-bootstrap 处理共享来源依赖。
- 对本轮 P1：预注册唯一 primary A3 vs A2（同子查询/同预算只差 merge），固定 N=120/资产 hash/GPU 环境；doc-cluster pigeonhole+node bootstrap/LODO；结果 A3 方向正 +2.5pp（p=.25 描述、CI 含0、LODO 不变号）且达 union top5 oracle 85.83%，但不称显著/趋势/确认；同 author/无 human/语义审计 15/24 限制保留。

## 2026-12-24（第二十次查资料：后验选择与 fresh 复验）

- `_ds_search.py` 检索 `post-hoc method selection after null primary result pre-registration new fresh sample replication top-k oracle gap`：
  - arXiv 2607.12445：post-hoc 多候选选择导致 coverage gap 结构性存在（K 越大 single-step 欠覆盖）；需 selection-aware interval 或独立 fresh cohort 验证。
  - Zenodo 2026 预注册研究：post-hoc 排除后才获胜的模型不算赢；修订 gate 不可追溯确认；负结果保留在台账。
  - EMNLP 2026 Discovery：held-out split 与语义审计标签必须在预算耗尽后独立计算；post-hoc 过滤不替代独立验证。
- 对 P1/P2：P1 唯一 primary 不显著/CI含0，应冻结收尾；top10 oracle 90% 只能 hypothesis-generating；P2 需 fresh sources/new author/new decomp、n≈240、单一 primary（C_top10 vs RR_top10 或 C_top5 vs RR_top5）、单次分析；不得在 P1 上调参后报胜。

## 2026-12-24（第二十一次查资料：corpus 耗尽与文档级 fresh split）

- `_ds_search.py` 检索 `RAG evaluation corpus exhaustion fresh test set new documents document-level split reuse leakage`：
  - Polyaxon 2026：evaluation claim 决定 split；"new case from same customers" 与 "new customers/docs" 不同；必须按 case/document families 分组、审计重复/源泄漏、保存 split manifest；row shuffle 会把同源衍生题分到 train/test。
  - RePLIQA（NeurIPS 2024）：强调 unseen reference content/new documents，不能用可能见过的源文档声称泛化；需要新参考文档。
  - RAG evaluation notes：synthetic sets 只是 scoped evidence，需审计泄漏/暴露/构造捷径，不能当独立真实验证；held-out slice/新 docs + uncertainty。
- 对 P2：v2_77 剩余池只 38 docs/cap6 90 pairs，不足以做 n≈240 fresh；必须 document-level 新 docs（已审计到 5398 个额外 md 可用作候选，需过滤），否则 P2 No-Go；同 corpus 高复用只能 feasibility pilot，不能称 fresh/确认。

## 2026-12-24（第二十二次查资料：corpus expansion 与 distractor/background 影响）

- `_ds_search.py` 检索 `RAG evaluation corpus expansion new documents leakage document level split distractor selection criteria`：
  - *Bridging the Gap between Subsampled and Full-Corpus Evaluation*（ACM 2026）：子采样/curated distractor 与全 corpus 在 Recall@k 等大 k 上差异显著，未观测背景文档会改变排名；扩展 corpus 必须报告候选池/规模效应。
  - arXiv 2610.29722 附录：distractor 相关性审计（100 对 audited；9% any-signal）说明 doc_id disjoint 不等于语义无关，需审计假阴性/近重复。
  - RAG evaluation 笔记：held-out/new documents、泄漏/新鲜度/构造捷径、distractor 与 modality 控制；合成集仅为 scoped evidence。
- 对本轮 fresh corpus：已做 152 docs/3817 chunks、doc-disjoint v2_77、旧 quote leak0、近重剔除；仍需旧结论可答性审计与 doc family/version 隔离；P2 author/query 尚未启动。

## 2026-12-24（第二十三次查资料：contamination n-gram vs 语义可答性）

- `_ds_search.py` 检索 `RAG evaluation contamination audit old questions answerable from new documents LLM judge answer leakage n-gram overlap`：
  - ACL 2026 GEM appendix：n-gram overlap (10/13-gram) 易被改写绕过、只覆盖表面 T1；LLM-based semantic decontamination/embedding similarity 可检测 T2-T4 语义重叠；retrieval-based detection 适合文档级污染。
  - Nature Sci Rep 2026 临床 LLM：13-gram 与 exact-stem/LCS 需一起；exact-stem 对已知污染集灵敏度仅 73.4%，n-gram 未命中≠无污染；建议报告 overlap 并将重叠从能力结论隔离。
  - DeFacto eval：需审计 benchmark leakage、judge reliability、distribution drift。
- 对本轮：P1 gold_answer 13gram 24/120、97/152 fresh docs 涉及；再对 65 旧 query 做 fresh top10 语义 judge：Full0/Partial25(38.5%)，阳性层48.3% >阈值 → P2 fresh corpus No-Go；不能当纯 n-gram noise，也不能靠删95 docs；需外部/新领域 fresh docs。

## 2026-12-24（第二十四次查资料：cross-domain corpus 与 external validity）

- `_ds_search.py` 检索 `RAG evaluation external domain corpus cross-domain generalization public documentation fresh corpus`：
  - IEEE 2026 胸痛 RAG：跨源/OOD 病例上检索变体仍以 87% 概率选熟悉病，no-retrieval 65% 落在 dataset 外；检索收益随覆盖/分布变化；需 OOD/跨源评估。
  - Nature Sci Rep 2026 风电 RAG：跨制造商/多源文档混合有 data-dilution，naive 聚合不一定优于单源；文档丰富度与域匹配不同轴。
  - AAAI 2026 multi-corpus RAG：跨多领域 corpus 检索源选择/noisy source 会干扰；source selection 重要。
  - RTEB（HF 2025）：公开/私有混用，训练/评测数据重叠导致 generalization gap，强调 unseen/private 数据。
- 对本轮外部 corpus：语义可答性通过（Full0/Partial3.1%）但 doc-family 仅63/1022 chunks、cap4 max126 pairs<240 → P2 confirmatory No-Go；需公开/外部更多独立 families 或停 P2 写负结果/pilot。

## 2026-12-24（第二十五次：最终 power/可行性冻结）
- Power 复核（exact McNemar simulation，P1 p10=3/120=.025）：n240 power .559、n360 .884、n480 .983（p01=0）；p01=.005 时 .283/.499/.666 → n=240 不足 .80，无loss需 n≥360，有loss需 n>480 或更大MDE；本地外部 corpus 63 families/1022 chunks/cap4 max126 pairs 远不足 → P2 confirmatory 最终 No-Go；C 路径负结果/可行性收尾 Go；Gate D/answer-level 仅探索性；外部公共/新领域 corpus≥120 families 可重开预注册。

## 2026-12-24（第二十六次：cluster design effect 与 family 敏感性收尾）

- `_ds_search.py` 检索 `cluster randomized design effect ICC sample size paired binary outcomes family clusters power calculation`：
  - CRAN researchite/SampleSizeCalc：cluster design effect DE=1+((CV²+1)m−1)ICC；等簇 DE=1+(m−1)ICC；样本量按簇数/簇大小校正；非劣/配对需按设计效应放大。
  - 对 P2：family cap4/ICC 需设计效应放大；即使全量480本地外部docs，.90-.99阈值 family 57–172、cap4 max pairs114–344<360且 giant comp 228–361 docs，不满足；confirmatory P2 最终No-Go；future external public corpus ≥180 independent families + power≥.80 prerequisite。

## 2026-12-24（第二十七次：负结果报告规范与最终关闭）

- `_ds_search.py` 检索 `negative results feasibility report pre-registration failed replication research reporting guidelines`：
  - Zenodo 2026 negative results photopolymer：失败须同最低信息纪律（输入状态、尝试过程、失败准则、分母/删失）；负结果界定可行域；不得用模糊“unsuccessful”掩盖条件。
  - Aston/Forrt Handbook replication：明确 replication attempt vs replicable 区分；需预注册、样本量、protocol deviations、outcome 与限定边界；失败需报告原目标、匹配/未匹配 state、deviation、uncertainty 与 proposed discriminating test。
- 对本项目：`rag_final_synthesis.md` 按此报告 P1 null/uncertain、P2 No-Go 的充要条件与资源/power 界面、负结果边界与外部 corpus restart 5 闸门；本地 confirmatory 关闭。

## 2026-12-24（第二十八次：公开摘要 corpus 与 restart 闸门）

- `_ds_search.py` 检索科研摘要 corpus/SCI BOW：指出 abstracts 可作为文档表示（SciDocs/SciGen 等）；摘要语料规模大但抽象级/内容粒度有限；需 license/provenance/重复/泄漏审计。
- Cluster ICC design effect 公式（CRAN research/SampleSizeCalc; Kish/Eldridge）：DE=1+(m-1)ICC；ICC .20 时 n360 有效 n≈292 power .738<.80。
- 对本轮 arXiv 342 docs/1583 chunks/333 families/cap4 676 pairs：semantic screening Full0/Partial0（64/65 parsed, B088 missing worst-case1.54%≤阈值）；old quote leak0/cross-old max .8732/旧 query13gram0/old answer13gram3/159；未闭合 license/B088/高相似审/ICC.20/pair跨family manifest/P2 prereg；顾问 Conditional Go / authoring No-Go；同 P1 模型 family 仅能称新外部预注册复现，不是 new model-family confirmatory。

## 2026-12-25（第二十九次：arXiv API license/metadata 与 canonical ID 去重）

- `_ds_search.py` 检索 arXiv API license terms：arXiv ToU `https://info.arxiv.org/help/api/tou.html`：descriptive metadata（title/abstract/identifiers 等）按 CC0 1.0 可 retrieve/store/share；full e-print 不可存储/再分发（除非版权者许可）；API rate limit/连接规则；本项目仅使用 title+abstract metadata 并记录 terms，不构成法律意见。
- 同时发现数据 bug：raw URL 含 version/fragment/query 造成重复 docs（342→ canonical base ID 去重 330 docs）；修复后 family .95=330（edges0）、cap4 652 pairs、560 manifest 冻结；semantic 65/65 Full0/Partial0（含B088和3阳性）；ICC.20 n480 power .868→目标n480；advisor Conditional Go authoring / No-Go confirmatory claim。

## 2026-12-25（第三十次：LLM 批量 authoring attrition 与预注册停止）

- `_ds_search.py` 检索 LLM batch synthetic query generation validation/rejection/attrition：BridgeSQL/多阶段过滤等强调 candidate pool→strict validator→retention；高 rejection/系统缺失会改变样本分布，不能静默用余量替代目标 n；需预先固定拒绝规则与停止门槛。
- 本轮 arXiv P2：560 locked pairs 40 batches（并行4）返回；按 source quote 内容对齐后 valid470/invalid90（16.07%），unusable77主导；违反预注册 valid≥480/invalid≤80绝对门槛 → confirmatory P2 No-Go；独立 Hy4.1 semantic judge 65/65 Not仅screening；不得补样/改pair/改阈值/470替代480/称powered；只可停P2或470 post-No-Go exploratory appendix。

## 2026-12-25（第三十一次：multi-doc query naturalness 与 P2R pilot）

- `_ds_search.py` 检索 multi-document query generation naturalness：4XRAG（EMNLP 2025 findings）强调跨文档问题必须 topically related else artificial；先生成每篇摘要QA再找连接；避免两个独立问题用“and”连接；要求综合全部sources不可单文档回答+过滤/专家核验；另一指南要求 single sentence/one question。
- 本轮 P2R pilot 结果：same-topic+full abstract+prompt v3 将 attrition 16.07%→4.2% (23/24 valid)，natural/one_question 23/23，但 both_required false 2/23（PP18/PP24）与 leak 1/23（PP18）→按顾问Gate Pilot Stop（both_required<22/24、leakage>0）；不扩560；需 pair relation prefilter（summary/QA/connection）与 anti-leakage prompt 后再新pilot。

## 2026-12-25（第三十二次：P2R-2 prompt v4 + relation prefilter + 独立审计）

- `_ds_search.py` 检索 multi-doc QA generation：4XRAG（EMNLP 2025 findings）强调 topically related、避免用 and 拼两个独立问题、需综合全部 sources 且单文档不可答、Compare 过滤单文档可答；MDA-QA 用单文档作答+Compare（strictly better）过滤单文档可答，并以社区/引用图选深连接文档。→ 支持“relation prefilter 辅助 + Compare/single-doc suff veto 为主”。
- Worker1（prompt_auditor）审计旧 P2R PP18/PP24/PP10/PP20：PP18 前提+翻译 quote1、仅 text2 可答；PP24 背景+单文可答；prompt v4 增加 single-text ablation、禁止“既然/在…背景下”伪连接、禁翻译/近义复述/结果数字、7-key schema、usable=false 条件；提议 strict schema、usable 与 invalid 分栏、Compare 硬 veto。已采纳进 `p2r2_prereg.md`/`build_p2r2_author_prompts.py`/`validate_p2r2_pilot.py`。
- Worker2（relation_expert）特征分析：旧 PP18/PP24 不能由 BGE/标题/实体/长度分离（PP18 高相似 percentile91；高相似阈值只留2/21 PASS），只有 TF-IDF 阈值可同时排除但误杀7/21；建议只做 enrichment，不做关系门；并估计 R_combined 池 1661/cap4 567（但 threshold 由2失败选，post-hoc，Fisher p=.142）。→ 本轮用 LLM relation judge + deterministic pool，不把 embedding/entity 阈值当 gate。
- P2R-2 结果：relation judged 480→137 yes；pilot valid18/invalid3/unusable3；3 invalid 全为定义伪影（2 quote 跨块 raw>100、1 实体名 LCS16）；Hy4.1 18/18 complete：natural/one_question18/18、both_required17/18、leakage0/18、PP03 hard veto；DeepSeek triage both17/18、leakage3/18（主题短语 compression/translation 分歧）→ **Pilot Stop**；不扩560。下一步（P2R-3）需 authorability prefilter + quote raw≤100 + 专名遮蔽 LCS + leakage rubric 分歧裁决/明确，保持 Compare 硬 veto。

## 2026-12-25（第三十三次：P2R-3 v4.1 管线与两分母 Gate）

- 文献：MDA-QA（ACL Findings 2025）8573 生成→single-doc Answer+Compare 过滤→6804 保留（79.3%）；强调社区/结构连接 + 自动单文档充分性过滤；不能直接外推本项目阈值。
- 顾问 `advisor_reply_p2r3.md`：P2R-2 不翻案；同家族 authorability 不可单否；Compare 过滤可作预注册管线并分尝试批/最终集两分母；leakage 用答案性命题定义；Hy/DS 分歧须预裁决或停。
- Worker3 `worker_p2r3_audit.md`：首版 mask_alnum 空转（5-token copy漏检）、seed meta 20261228 写错、final条件恒真、leakage rubric 歧义；已修 validator/seed/prereg 并自测；Worker4 `worker_authorability_prefilter.md` 设计归档，因顾问“同家族不单否”未用 inclusion veto。
- P2R-3（N=36 attempt）：unusable7、invalid0、valid29；Hy4.1 29/29 complete：clean24（5 unclean: RP22 leak compression, RP23/24/36 mechanical, RP33 text2-only/background）；final 24 clean → 预注册过滤管线 pilot Go；非 confirmatory；yield 66.7%（Wilson 50.3–79.8）；不扩560（需 ~720 candidates 且当前330-doc池不足）。

## 2026-12-25（第三十四次：P2R-4 检索 pilot 与跨语言配置缺陷）

- 文献：Do Current Retrievers Cover All the Evidence? (CrossPage/n-Clue, arXiv 2607.24165) 与 VL-DocIR：强调 conjunction/evidence-complete 指标（RecallAll@k、all conditions）、候选/排序分离、query decomposition 可改善条件覆盖；SQuAD 类/多文档证据缺一不可；本轮据此保持 all_required_units@5 为主描述 + candidate@50 定位覆盖/排序。
- 顾问 `advisor_reply_p2r4.md`：先做冻结基线检索 pilot，不扩 corpus/560；BM25 cross-lingual 仅 legacy diagnostic；不做 decomp A3/answer；n=24 只描述，不显著性/不外推；final24 post-filter feasibility bank；Worker5 `worker_p2r4_metric_audit.md` 指出 BM25 spec heading 冲突、空候选、跨 pilot 复用（11/48 doc, 3 exact quote/6 substring）等；Worker6 `worker_p2r4_gold_check.md` 24/24、48/48 通过。
- 结果：final24 上 all_required_units@5 dense 1/24、BM25 1/24、RRF 2/24、hybrid_rerank 1/24；candidate_all@50 4/24/2/24/4/24/4/24；17/24 BM25 空（纯中文 query vs 英文 corpus）RRF=dense；candidate miss 29-41/48 units 主导。解释为冻结跨语言配置/BM25 失效/quote anchor 粒度，不是 RAG 无效；下一步需新预注册改跨语言配置（multilingual embedding/固定翻译）与扩 corpus，不在 final24 调参。

## 2026-12-25（第三十五次：P2R-5 跨语言检索配置诊断）

- 文献：CLIR 研究表明跨语言检索主要依赖语义对齐；翻译可恢复 lexical overlap（尤其 BM25，要求 query 与文档同语言），但 translation 有术语漂移/复杂度风险；多语言 dense 与 BM25+翻译互补；与本轮 P2R-4 17/24 BM25 空一致。
- 顾问 `advisor_reply_p2r5.md`：固定翻译审计、核心四臂 A/C/D/E、BM25 heading+text、MiniLM seq 至少256/报告截断、无 pass 阈值、不能选 best/confirmatory；Worker7 `worker_p2r5_metric_audit.md` 实测 MiniLM 128 trunc 44.3%、256 0 trunc、冻结 head/BM25 规则；Worker8 `worker_p2r5_translation_protocol.md` 设计翻译 QA/审计。
- 结果：P2R-5 all@5 A0/C2/D4/E3 per24；all@10 4/8/9/10；candidate_all@50 14/18/19/19；unit_recall@50 79–90% vs P2R-4 15–40% → 跨语言/BM25 修复大幅提升候选覆盖；top5 rank>5 units 21–27/48 主瓶颈。翻译 Hy4.1 24/24 pass；n=24 仅描述、不外推、不选best。

## 2026-12-25（第三十六次：P2R-6 held-out bank shortfall 与 doc reuse / duplicate quote）

- 顾问 `advisor_reply_p2r6.md`：先建 fresh held-out query bank 再做 decomposition；允许 doc reuse、attempt cap=40、target 24 clean；不足 24 停用实际 N；clean<20 只 feasibility；在触碰 held-out 检索前冻结 D/分解/翻译/merge；final24 decomposition 不作验证。Worker9 `worker_p2r6_decomp_audit.md` 审计 decomposition 设计（P2R-7 命名、需 match 2× budget、A2 primary、generic 6 query 风险等；留待下一阶段）。
- P2R-6 bank 实测：40 attempt → valid27（invalid12 全 duplicate_final24_quote；unusable1）→ Hy4.1 27/27 → clean22<24；unclean5（4 not_natural “这两种”指代、1 mechanical）；actual N=22 不补样；22/40 pairs 触及 final24 docs 导致 quote 重用；剩余 relation-yes 77 中双方 doc 均在 final24 外的仅 26 对，不足以 40 attempt；下一步需扩 relation 候选（548 未判）或扩 corpus/新 prereg。

## 2026-12-25（第三十七次：P2R-6B held-out bank 达标与 relation/审计漂移）

- 顾问 `advisor_reply_p2r6b.md`：直接判 394 而非 240 自适应；固定 seed/唯一 cap 分支；v4.2 自我包含规则+regex 只说表面；固定40全跑；clean≥24取前24；不补样。
- Worker10 `worker_p2r6b_audit.md`：复核394/yes93、cap2 40/70docs/final24 overlap0；指出 prereg doc overlap 错（pilot15/p3 14/p6 21/any33 of70）、relation 新率93/394 vs 旧52/324 p=.015、无 intra-bank duplicate guard、generic regex 仅 deictic、relation pre-prereg；均已披露并在最终 validation 前加 intra-bank guard/标签修正。
- 结果：valid33/invalid2/unusable5 → Hy4.1 33/33 → clean24/33（24/40 attempt；unclean9：1 leakage +8 mechanical）；clean bank `p2r6b_bank.json` 达成 target 24；未触碰检索；下一步 P2R-7 decomposition 新预注册（Worker9 protocol）。

## 2026-12-26（第三十八次：P2R-7 比较型分解诊断）

- 文献：Question Decomposition for RAG（ACL SRW 2025）与 VL-DocIR/CrossPage：query decomposition/condition-wise splitting 可改善多源证据覆盖，需匹配检索预算与独立 held-out 验证。
- 顾问 `advisor_reply_p2r7.md`：primary 必须匹配预算 A2 vs D_B100；A2 vs D_B50 仅 operational；gold leakage audit 只 Stop 不参与排序；A2 primary 不做 A3；审计 cross-family guardrail 非独立；Worker11 `worker_p2r7_audit.md`：修 0 digits 误述/指标标签/0-based/负控/audit 字段/candidate 序列/长度/披露。
- P2R-7 在 P2R-6B bank（24 clean/48 units/46 docs）运行：D_B50/D_B100 all@5 11/24；A2 12/24（vs D_B100 +1，3 gain/2 loss/19 tie）；A2_swap 14/24 仅敏感性；A2 all@10 17 vs 18；candidate@50 21 vs 23；doc_rep 21 vs 17；union@100 24/24；fidelity fail2/24(HP07/17)、trans fail1/24(HP03) 保留 ITT；泄漏0；非确认/不选best/不外推。

## 2026-12-26（第三十九次：P2R-8 关系保留分解审计 Stop）

- 顾问 `advisor_reply_p2r8.md`：same-bank P2R-8 只作机制探针；v2 prompt 保留 relation_type/axis/两侧对象；唯一主 merge symmetric RRF k60；机制终点 relation-omission=0+swap invariant+v2+RRF all@5≥12且>11；失败则停止 decomposition 线；先不扩 corpus（confirmatory 才需扩）。
- 实测：v2 prompt 使 fidelity bad 2/24→11/24（HP17反向重复；HP18/20/21/25/26/28/31/32 单侧保留关系词缺对侧对象）；leakage0；trans subq bad2/48；按 prereg 检索前 Stop，未跑 P2R-8 检索；不本 bank 调参；下一步扩 corpus/新 bank 或停止 decomposition。

## 2026-12-26（第三十九次附：P2R-7 E1 订正）

- Worker12 `worker_p2r8_design.md` 发现 P2R-7 A2 列表拼接 bug；用 frozen slot_audit 复算：A2 all@10 20/24、candidate_all@50 24/24、candidate_recall@50 100%、doc_coverage 24/24；primary all@5 12/24 不变；swap all@5 14/24 不变（swap 其他 secondary 原 details 损坏，Worker12 重建值待复算）。已写 `p2r7_erratum.md`/`p2r7_retrieval_results_corrected.json` 并更新 p2r7_report/ledger/audit。

## 2026-12-26（第四十次：P2R-9 Phase A 扩 corpus 与语义 screening Stop）

- 顾问 `advisor_reply_p2r9.md`：Phase A 20 新主题×20；ext-only DB；不混旧 docs；fresh 需 ID/title/quote/13gram/旧答案语义≤5% 审计；480 需分阶段更大规模；不称 confirmatory。
- 抓取 20 新主题 → 364 docs/1724 chunks（16–20/topic；chunks/doc median5）；确定性审计 0 泄漏/重复，family95 363 largest2，cross-old .9233；语义 screening 48 old queries：Full0/48、Partial10/48=20.8% >5% → Audit Stop；未 author/检索。Partial 多因 topic overlap（long context/hallucination/LLM judge/low-resource/eval）；下一步换更远主题或剔除命中 docs 重筛。

## 2026-12-26（第四十次附：P2R-9 审计撤回与 P2R-9B 修正）

- Worker13 `worker_p2r9_corpus_audit.md`：确认364/1724 ext-only、ID/title/exact-quote范围内0、Jaccard max .0101；撤回8-token/13-token零命中（N()去空白+中文失明）；指出旧quote覆盖129/204、category 29/364越界、within-ext1 pair .9561、9 cross-old≥.90、4 first-author clusters；语义20.8%含4轴rubric drift（10 Partial均“未提旧目标”，7/10来自#4/#20），不可称泄漏率/不可比0/65；ext cross-old max .9233<old .9492。Stop维持；下一步P2R-9B：gold_answer+strict rubric+BGE hybrid top10+full old universe+old330正控、换主题（drop #4/#14/#20等）、count30 cap20、364仅够24 bank，480需2500–3000 docs。

## 2026-12-26（第四十一次：P2R-9B 修正主题与全量审计 Pass）

- Worker13/14 审计：P2R-9 Phase A 撤回8/13-token零命中（结构性失明）、旧quote覆盖129/204、20.8%不可比；P2R-9B 换20主题（Worker13 §5.2）count30→255 docs/1241 chunks；full 546 quotes exact0（1 generic 8-token）、full314 QA ascii/CJK13 0；semantic screening full314 Strict gold-answer+BGE hybrid top10: Full0/314, Partial1/314=0.32%≤5%；old330正控48/48 Full6/Partial32/Not10；Audit Pass with caveats（255 docs borderline、12/20 topics<12、截断/同family judge、1 Partial行异常）；下一步 relation/author fresh bank on ext-only non-confirmatory。

## 2026-12-26（第四十二次：P2R-10 fresh bank 中途暂停 Hy4.1 额度）

- P2R-9B ext corpus 255 docs；390 top2 same-topic pairs；relation 390/390 yes178(45.6%)；seed20261239 40 attempt/70docs；author v4.2 valid34/invalid5/unusable1；Hy4.1 prompts34/9 batches；WorkBuddy Hy4.1额度超限至2026-12-27 12:57:04，仅4/34返回 → 无clean/bank/gate、暂停。
- Worker15：partial idx1032实质；bank需排2503.11127/2601.23149；relation率/topic异质/embedding邻接；validator修订/残留/quote boilerplate/cap2 shared/near-dup；下一步重置后补审。

## 2026-12-27（第四十三次：P2R-10 完成 + P2R-11 提案/查资料/顾问/工人）

- P2R-10 完成：Hy4.1 9 batch 页脚核验后 34/34 审计；clean 32/34（HQ23 leakage_compression、HQ29 mechanical）；bank 24（sha 310ee0b0…）；43 docs/13 topics/5 shared docs；Partial docs 交集空；HQ10/HQ21 near-dup LCS30；nearest-old cos bank docs .756/.857/.938、26/43≥.85、18/24 pairs 触≥.85。P2R-10 报告/ledger §34/audit §60 已更新。
- 查资料：ACL SRW 2025 Ammann et al. “Question Decomposition for Retrieval-Augmented Generation”（https://aclanthology.org/2025.acl-srw.32/，已 fetch 摘要）：LLM decomposes query→sub-question retrieval→merged candidate pool reranked；MultiHop-RAG/HotpotQA 报告 MRR@10 +36.7%、F1 +11.6%（跨数据集/不同协议，不能直接外推本实验）。Ragas (arXiv:2309.15217) 强调 retrieval context / generation / faithfulness 分维度，本实验只测 retrieval unit coverage，不称 answer accuracy。cluster bootstrap 的外部检索未得可用结果（引擎池退化），统计仍依 v3.1 S0–S9。
- 提案 `p2r11_proposal.md` + 顾问 `advisor_reply_p2r11.md`：顾问建议 primary 只留 A2_standard(P2R-7 merge) vs D_B100；A2_div_docmerge vs A2_standard 作机制 secondary（同子查询检索/同预算，仅改合并）；Q3 要求高相似分层/剔除、5 shared docs、HQ10/HQ21 分别/同时排除、LODO doc/topic、doc two-way pigeonhole+topic cluster bootstrap（post-hoc）、逐 topic；Q4 要求 critical error 任一即 Stop（实体/否定/数字/操作词、gold leak、query↔subquery 语义反转），补未裁决冲突、hash 漂移、日志不完整、fallback 率差异等 Stop。
- 已并行派 Worker16（设计/gold/截断/合并审计）与 Worker17（统计/声明审计）；未运行任何检索/翻译/分解。

## 2026-12-27（第四十四次：P2R-11 完成）
- 预注册 `p2r11_prereg.md`（顾问+Worker16/17 审计后冻结）：单 primary P1=A2_standard vs D_B100；M1=A2_div_docgreedy vs A2_interleave_P50（同 P/同 fill；同子查询检索）；M2 pipeline；S1/B1/swap 敏感性。
- 审计：DeepSeek full trans 24/24 & subq 48/48（Hy4.1 审计，页脚核验）；decomp Hy4.1 24/24；fidelity 24/24；leak 0/24；8-char flag 17 均审计无 leak；fallback 0。
- 预检：旧 baseline D 24/24 ×2；P2R-7 slot 回放 top5/top10 24/24；separate all@10=20/24（concat 21/24）；MiniLM 256 assert；gold 48/48。
- 结果：all@5 D_B50 5、D_B100 5、A2_standard 7、A2_interleave_P50 7、A2_div 7、A2_swap 7；P1 +2（b=3/c=1；qCI[−8.33,25.0]，ph[−16.67,40.0]，topic[−7.69,26.32]，LODO +4.35..+13.64，eff=4→exploratory_only）；all@10 P1 16 vs15。M1 all@5 0 差（24 tie），all@10 13 vs15（−2），mediators唯一doc↑/非gold槽↑，负结果；A2 union cand 23/24（HQ26）。
- 敏感性：P1 增益全在 touch≥.85（18条 6v4），低相似 6条 1v1（HQ19/HQ17）；shared 排除 6v3；fill-free all5 18条 5v4；fill50 24/24；per-topic 15/17/18 +1、10 −1。
- 归档：`p2r11_report.md`、`p2r11_retrieval_results.json`、`p2r11_retrieval_raw.json`、`p2r11_audit_results.json`、`p2r11_manifest.json`；`confirmatory_supported=0`。

## 2026-12-27（第四十五次：P2R-12 提案/查资料/旧面板 pilot/顾问/工人）
- P2R-11 诊断：D_B100 candidate_all@100 24/24 但 all@5 5/24；D100 both≤10 15/24、both≤5 5；A2_standard 7/24；S1/S2 best-sub both≤5 12/24；M1 doc-diverse 0 all@5 收益。主要瓶颈在 top5 ranking/fusion，不是候选缺失（HQ26 除外）。
- 查资料：arXiv:2608.12820（2026）Query Translation vs Cross-Lingual Embeddings：QT vs CLE，多语言 embedding 在低资源 CLIR 强；arXiv:2305.03950（2023）跨语言 dense 需 relevance+language alignment，query generation 增强 passage 表示；ACL 2025 Ammann decomp-RAG。均不能直接外推本 MiniLM 中文→英文设置。
- 旧面板 pilot（`p2r12_pilot_old_final24_dense_lang.json`；旧 P2R-5 final24/旧 DB；只作假设生成）：ZH dense all@5 0/24、all@10 4/24、cand@50 14/24、any@5 11/24 → EN 翻译 query dense 1/24、6/24、17/24、17/24。注意 0-based/48 units，ZH 结果与 P2R-5 A 一致（all@5 0、cand50 14、any5 11）。
- P2R-12 提案：same-bank exploratory follow-up；唯一 primary EN_RRF_B100 vs ZH_RRF_B100（=P2R-11 D_B100 重算复核）all@5;B=100，仅 dense query language；secondary ZH/EN dense single components、EN_RRF_B50、对称 rerank 文族（若保留）；统计同 P2R-11；披露 same-bank/多重探索；`confirmatory_supported=0`。
- 顾问 `advisor_reply_p2r12.md`：可冻结仅 same-bank exploratory；旧 pilot 只假设生成、pilot 披露；primary 操作单变量但非纯语言因果（翻译质量/选择混杂），结论限“该翻译下的查询语言/表征对比”；共享 BM25 同一性；单组件必需；reranker 建议删或独立 exploratory（若留需截断>0不解释/不对称披露/可对称）；全部 family 报告无 p；Stop 预检清单；`confirmatory_supported=0`。
- 已派 Worker18（设计/资产/reranker 可行性）与 Worker19（统计/声明/same-bank 复用）静态审计；未对 P2R-10 bank 运行 P2R-12 检索。

## 2026-12-27（第四十六次：P2R-12 完成）
- 预注册 `p2r12_prereg.md`（顾问+Worker18/19 审计后锁定；same_bank_exploratory_followup；无 reranker；无分解；旧 pilot 仅假设生成并补 hash/meta）；预检全过（ZH RRF 100/100 24/24、B50 24/24、BM25 24/24、EN≠ZH 24/24、MiniLM 256、k61 负控 14/24、BM25 zh 负控 24/24、protected hashes）。
- 结果：ZH_RRF_B100/EN_RRF_B100/ZH_RRF_B50/EN_RRF_B50/ZH_dense_B50/EN_dense_B50/BM25_only all@5 = 5/6/5/6/3/2/7；F1 Δ+1（b=HQ13,HQ25；c=HQ06），all@10 16 vs15（+1 HQ14）；F2a Δ−1（b=HQ15,c=HQ03,HQ27），all@10 +3（HQ06/11/13）；F2b Δ+1，all@10 +2（HQ14/19）。
- 统计：F1 LODO doc [0..8.70] hit_zero、effective=3、qCI[−8.33,16.67]、pigeonhole[−20,33.33]、node[−19.35,31.58]、topic[−8.33,20]；分层 F1 高相似 18 条 4v4 Δ0、低相似 6 条 2v1 +1；shared 排除仍 +1。BM25-only 7/24（descriptive）值得后续诊断 RRF top5 伤害。
- 归档：`p2r12_report.md`、`p2r12_retrieval_raw.json`、`p2r12_retrieval_results.json`、`p2r12_selfcheck.json`、`p2r12_manifest.json`；`confirmatory_supported=0`。

## 2026-12-27（第四十七次：P2R-13 完成）
- 查资料：Zenodo 预印本 “Controlled Pre-Reranking Evidence Coverage and the Downstream Value of Cross-Encoder Reranking in Multi-Hop RAG”（DOI 10.5281/zenodo.24031388，fetch 失败仅 snippet 未核）；arXiv:2608.18448 仅背景；文献不能直接外推。
- 预注册 `p2r13_prereg.md`（fixed EN_RRF_B100 top100 pool，only rerank，无 ZH 臂，same-bank 第3次，无 p；advisor+Worker20/21）；预检：候选池 RRF 重算 24/24、base 6/16/24 复现、模型 hash/离线、token 2400 pairs max 206 n_gt512=0（unique 935/0）、permutation/candidate 恒等、换序 max|Δ|1.55e-6 top5 稳定 24/24、gold 48/48。
- 结果：rerank all@5 11/24 vs base 6/24（Δ+5；b=HQ06,HQ09,HQ10,HQ14,HQ18,HQ19；c=HQ03；tie=17）；all@10 18 vs16（+2：HQ01,HQ10,HQ24,HQ26 vs HQ03,HQ15）；unit recall 68.75 vs54.17；doc_rep 23 vs18；candidate 24/24 恒等；qCI all5 [0,41.67]、pigeonhole [−10,58.33]、topic [0,38.10]；LODO doc 17.39–26.09/topic 15.00–26.09（无变号/触0）；eff=6<10 → exploratory_only；敏感性全非负（shared 排除 +3..+5；高相似 +4/低相似 +1）。churn mean set 2.04/5、order 4.25；units rank 25 better/8 same/15 worse。
- 偏离/记录：Worker20 后到；raw 缺 unique_chunks_gt512 → 后补 0/935；label rerankB→B canonical；pass2 换序非同一序重复（合成同序 max|Δ|=0）；raw 常数 tie 弱 → selfcheck 逆序+错 key 通过；protected sha 与 p2r12 manifest 一致。
- 订正：P2R-12 报告 +1/24 写错 8.33pp → 4.17pp（已改报告/manifest/ledger §36-订正）。
- 归档：`p2r13_report.md`、`p2r13_rerank_raw.json`、`p2r13_rerank_results.json`、`p2r13_token_check.json`、`p2r13_selfcheck.json`、`p2r13_manifest.json`；`confirmatory_supported=0`。

## 2026-12-27（第四十八次：P2R-14 外部旧 bank 检验）
- 查资料：arXiv:2212.06121 In Defense of Cross-Encoders for Zero-Shot Retrieval（cross-encoder 交互/参数对 out-of-domain 泛化；不能直接外推）；arXiv:2403.10407 only snippet。
- 预注册 `p2r14_prereg.md`（external_bank_exploratory_validation；唯一 primary EN_RRF_rerank_B100−EN_RRF_B100 all@5;B=100；旧 P2R-6B bank 24/48/46 docs；无 topic；ZH_RRF 仅 P2R-7 D_B100 复现质控；BM25 负控；HP03 翻译 fail ITT+exclude；advisor/Worker22、23）；预检全过（ZH_RRF 24/24；tokens 12/124/191；rerank token 2400 max196 n_gt512=0 unique1037；permutation；maxdiff1.5e-6；k61 17/24；BM25 zh 24/24；gold 48 sets/1-based0）。
- 结果：EN base all@5 6/all@10 18/micro58.33/docrep16/cand23；rerank all@5 8/all@10 14/micro56.25/docrep21/cand23；ZH_RRF 11（QC）；BM25 6。Primary Δ+2（b=HP03/09/10/15/23/32；c=HP06/12/26/28；tie14；qCI[−16.67,33.33]，pigeonhole[−36,52]，LODO +4.35..+13.04，eff9<10→exploratory_only）；all@10 Δ−4（b3/c7）。敏感性 primary 全 +1..+2（exclude HP03 +1）。
- 结论：仅 primary 方向与 P2R-13 同向、量级更小且 all@10 不同向；不 pool/不合并/不称 external validation/确认/泛化/reranker 有效；归档 p2r14_report/results/raw/gold/selfcheck/manifest；confirmatory_supported=0。

## 2026-12-27（第四十九次：P2R-15 RRF 融合修复）
- 现状触发：P2R13 all5 6→11/all10 16→18；P2R14 all5 6→8/all10 18→14；rank 诊断显示 rerank 同时 promote base rank6-20 与 demote base top1-10 到 top10 外。
- 预注册 `p2r15_prereg.md`（post_hoc_two_bank_exploratory_repair；无新模型/检索；FUSE=RRF k60(BASE,RERANK)；F1 FUSE−BASE all5 primary 两 bank；F2 FUSE−RERANK all5/all10；F3 FUSE−BASE all10 护栏；advisor+Worker24/25 计算前静态审计）；预检 hand fixture/tie groups(23/21)/k61 diff(13/18)/base regression/permutation/candidate 恒等/protected/selfcheck。
- 结果：P2R10 BASE 6/16、RERANK 11/18、FUSE 10/18；P2R6B BASE 6/18、RERANK 8/14、FUSE 11/20。F1 all5：P2R10 +4（b HQ06/09/11/14/19,c HQ03），P2R6B +5（b HP03/08/13/15/17/20/31,c HP26/28）；F1 all10 两 bank +2。F2 FUSE−RERANK all10：P2R10 0，P2R6B +6（b6/c0）；all5 P2R10 −1、P2R6B +3。F3 +2。诊断：BASE→FUSE improved/worsened P2R10 29/9 vs rerank25/15；P2R6B19/15 vs20/25；rerank 移出 top10 units FUSE 留回 2/4 与 7/10。
- 敏感性：P2R6B F1 +3..+4、F2 all10 +4..+6；P2R10 F1 +1..+4（空/零子集已标）。归档 p2r15_report/results/selfcheck/report_check/manifest；confirmatory_supported=0；不称修复成功/跨bank一致。

## 2026-12-28（第五十次：P2R-16 held-out 8 query checkpoint）
- 预注册 p2r16_prereg.md（heldout_query_checkpoint_n8；8=clean32−bank24；16 units/16 docs；HQ35-A/HQ40-A multi；1 doc/1 chunk overlap 632/HILL；5/8 topic 共享；7/8 author batch5；blind=false；无 p/bootstrap；advisor + Worker26/27 返回于主流程后披露）；翻译 DeepSeek 0 issue；Hy4.1 audit 8/8 PASS；预检 gold 16/16/1-based 0/16；rerank 800 pairs max196 n_gt512=0 unique532；permutation/candidate 恒等；重复 maxdiff2e-6；ties5；protected hash。
- 结果：BASE 3/8 all5、6/8 all10；RERANK 5/8、7/8；FUSE 4/8、8/8；F1 +1/+2；F2 −1/+1。逐条 HQ32/HQ39 增 top5、HQ40 减；HQ34 RERANK 覆盖而 FUSE 未覆盖。
- 边界：n=8 极小/非盲/重叠/同 corpus，无 p/无 bootstrap/LODO/topic；只报 exact counts；不是独立验证/确认/泛化/reranker 有效/修复成功；confirmatory_supported=0。

## 2026-12-28（第五十一次：P2R-17 answer-layer Stop）
- P2R-17 提案/预注册：5 arms（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）generator DeepSeek、judge Hy4.1 盲化 120 items/10 batches；生成 5×24 完成（QA 0 issue）；judge batches1–5 跑，batch2 与 batch1 同 sha（J001–J012），J013–J024 缺失 → 按 prereg Stop；隔离 batch2，未补判/未分析。
- Worker28/29 运行后审计：文本盲化失效（NO_CONTEXT“无材料”+judge reason）；judge 批次重复 pid/同题多臂/臂不均；ORACLE2 2 vs 5 chunks 长度差；prereg quote 条款不可满足；提案 4 vs 预注册 5；生成 batch 跨条目共享 doc/quote；审计晚于运行；缺运行前 manifest/QA。
- 归档 p2r17_stop_report.md 与部分日志；无 answer 层分数/转移/覆盖关系；confirmatory_supported=0；下一步 P2R-17B 新预注册修正后重做。

## 2026-12-28（第五十二次：P2R-17B Stop → P2R-17C answer-layer 完成）
- P2R-17B Stop：未先落 manifest_pre/preflight 即生成；prompt 指令含 passages/材料/检索等禁词；gen batches 实际 passages 共享 doc/chunk；Worker30/31 事后审计 → 隔离 `p2r17b_pre_protocol_invalid/`，不判分。
- P2R-17C：预注册+preflight+manifest_pre；per-arm 实际 passages 冲突分批 4×6；prompt 指令无禁词/item keys only pid/question/ref；5×24=120 answers（DeepSeek 同 author 模型）；答案暴露 flags 0/24 all arms；judge 平衡不完全 10×12（每 batch unique pid/臂2–3/无同题多臂），random jid seed20261251，10/10 Hy4.1 页脚、120 unique jids 完整。
- 结果：score2/1/0：NO_CONTEXT 1/10/13、BASE5 9/15/0、RERANK5 13/11/0、FUSE5 15/8/1、ORACLE2 19/4/1；transitions improved/same/worse & meanΔ：NO→BASE 18/6/0 +.875；BASE→RERANK 6/16/2 +.167；BASE→FUSE 8/13/3 +.208；RERANK→FUSE 4/17/3 +.042；BASE→ORACLE 12/10/2 +.375；FUSE→ORACLE 7/13/4 +.167。
- coverage×score2：BASE cov1 5/6 score2, cov0 4/18 score2；RERANK 9/11, 4/13；FUSE 8/10, 7/14；ORACLE cov1 19/24 score2 (5 fail: HQ04,06,14,20,24; HQ20 score0)。仅本样本描述：all@5 非 answer judge score2 必要/充分；ORACLE 亦非全对。
- 边界：单一 Hy4.1 judge/非 human；generator=bank author 同模型；gold LLM 作者；ORACLE2 2 vs top5 5 chunks 不等量；n=24 无 p/CI/bootstrap；confirmatory_supported=0；归档 p2r17c_report/results/selfcheck/report_check/manifest。

## 2026-12-28（第五十三次：P2R-18 ORACLE_DOCS Stop）
- 基于 P2R-17C ORACLE2 5/24 score<2（多遗漏 gold 细节/HQ20 相反）提出 P2R-18：ORACLE_DOCS=两 gold docs 全 chunks（8–11 chunks/3383–5168 chars），同生成器/安全 prompt/按 doc 冲突 4×6 生成 24, 同 rubric judge 同批盲评 ORACLE2 重评+ORACLE_DOCS 4×12（每臂6/12 unique pid/无同题双臂同批/random jid seed20261252）；preflight+manifest_pre 先落盘；生成 flags0。
- WorkBuddy judge batch1/3/4 有效；batch2 超时 25 字符无 jids → 按 prereg Stop；未补判/未分析部分；无 ORACLE_DOCS 结果；confirmatory_supported=0。

## 2026-12-28（第五十四次：P2R-18B 完成）
- 预注册 p2r18b_prereg.md（reuse answers；8×6 judge design；retry once if technical failure；preflight+manifest_pre）；8/8 judge batches valid attempt1（0 retry）；48 jids/8 batches selfcheck。
- 结果：ORACLE2 16/5/3 mean1.542；ORACLE_DOCS 19/3/2 mean1.708；paired +3 score2（HQ04,06,13,18,20,24 improved；HQ15,19 worse；16 same；meanΔ0.167）；old ORACLE2 19 vs new16 exact20/24 dir21/24（HQ13/18/19/24 变）→ judge 重测不稳定与 DOCS 差同量级；不能称提升/因果/长上下文/必要充分；ORACLE_DOCS 8–11 chunks/3383–5168 chars vs ORACLE2 2/~1155 不等量；n=24、单 Hy4.1 judge、LLM gold、同 author generator；confirmatory_supported=0。


## 2026-12-28（第五十五次：P2R-19 第二 judge 家族）
- 预注册 p2r19_prereg.md；DeepSeek v4 flash API 重评同 48 items（同批/jid/rubric/8字段）；8/8 有效，headers model=deepseek-v4-flash。
- 一致率：exact 34/48 70.83%、adjacent 39/48 81.25%、direction 38/48 79.17%、QWK 0.4079。matrix Hy4.1→DS：0→0 4,0→1 1;1→0 3,1→1 4,1→2 1;2→0 9,2→2 26；marginals 5/8/35 vs 16/5/27；14 disagreements 中 9 条 2→0（额外细节判 hallucination）。
- DS 臂：ORACLE2 14/4/6 (1.333)，ORACLE_DOCS 13/1/10 (1.125)；配对 −1（+3 vs −1 方向翻转）；halluc 6→10。
- 结论：judge 可靠性/严格性口径主导 answer-layer 读数；不称 accuracy/提升/确认；confirmatory_supported=0；归档 p2r19_report/results/selfcheck/report_check/manifest。


## 2026-12-28（第五十六次：P2R-20 context-aware judge 校准诊断）
- 预注册 p2r20_prereg.md；同 48 items：D0(P2R-19 DS ref-only)/C1(DS ref-only repeat)/C2(DS context+旧 rubric)/C3(DS context+明确化)/H0(P2R-18B Hy4.1 ref-only)/H3(Hy4.1 context+明确化)；DeepSeek 24 calls + Hy4.1 8 calls 全 attempt1 valid。
- H3_vs_C3 exact 43/48(89.58%)、adj 47/48(97.92%)、dir 43/48；QWK .2727 vs 原 .4079（marginals 向 2 压缩）。5 剩余分歧 HQ14×2、HQ13、HQ20、HQ06。
- C2_vs_C3 score 48/48 相同（reasons 全不同）→ context 给定后 rubric 措辞明确化不再改变分数；D0→C2/C3 18 升/0 降；D0→C1 17/48 变动（8 升/9 降）；C1→C2 19 升/0 降；H0→H3 8 升/0 降；9/9 原 2→0 项回 2。
- 臂 score2：D0 14/13、C1 12/15、C2/C3 21/24、H0 16/19、H3 19/23（ORACLE2/DOCS）。
- 12/12 DS=0 分歧项关键词在 context 命中（事后）。边界：LLM/非独立/无 human/无 p；confirmatory_supported=0；下一步 P2R-21 context-aware 重评 P2R-17C 五臂。


## 2026-12-29（第五十七次：P2R-21 context-aware 五臂重评）
- 文献：RAGAS arXiv 2309.15217（reference-free RAG evaluation；faithfulness to retrieved context vs answer relevance）、G-Eval 2303.16634、MT-Bench 2306.05685。
- 预注册 p2r21_prereg.md；120 items 5 臂；H0/H1/D0/D2/D1；50 calls 全 attempt1 valid；selfcheck 通过；report scan 通过。
- 结果：H1_vs_D1 exact 109/120=90.83%、adj 99.17%、dir 93.33%、QWK .875（H0_vs_D0 91/120、.6357）。臂 score2 H0 1/9/13/15/19；H1 0/13/16/18/21；D0 5/7/12/14/20；D2 4/15/18/18/22；D1 3/14/17/18/20。H0→H1 15/101/4；D0→D2 26/92/2；D2→D1 4/111/5；D0→D1 26/91/3。
- coverage：H1/D1 ORACLE2 cov1 score<2 3/4；cov0 score2 BASE 7/8、RERANK 5/6、FUSE 8/8 ⇒ all@5 非必要/充分（仅本样本）。
- 边界：LLM gold/judge、DeepSeek=generator、n 非独立、无 p/CI/bootstrap、无 human；confirmatory_supported=0；下一步 P2R-22 context-aware 重测抖动 + human anchor 子集 + 第三家族。


## 2026-12-29（第五十八次：P2R-22 重测变异审计）
- 预注册 p2r22_prereg.md；同 P2R-21 prompts 重复 D1/D2/H1 各 3 次；DeepSeek 40 + Hy4.1 20 new calls；D1c batch5 重试 1 次有效。
- 同条件 exact：D1 115/114/119、D2 115/114/117、H1 106/108/107；QWK .945–.991（D） vs .855–.897（H1）。跨条件 9 对：D2_vs_D1 111–115，H1_vs_D1 102–112；三组 mixed（预写规则）。
- 逐臂 score2 range：D1 0/0/1/0/2；D2 0/1/1/1/3；H1 3/3/2/2/0。词法锚非单调（score1>score2）⇒ 不能当效度。
- 结论：Hy4.1 单次 run 变异 12–14/120；P2R-21 的 H1 vs D1 109 与 H1 自身重测同量级；D2/D1 差异边界混合；无 accuracy/因果/确认；confirmatory_supported=0。
- 下一步：冻结 context-aware 测量协议（DeepSeek 多次重复）；新独立 bank/corpus 或预注册重复次数/聚合方法研究。


## 2026-12-29（第五十九次：P2R-23 Stop → 23B Stop → 23C held-out 8 answer-layer 操作检查点）
- 文献：RAGChecker arXiv 2408.08067（细粒度 retrieval/generation 诊断，检索与生成分开评估）；沿用 RAGAS/G-Eval/MT-Bench。
- P2R-23 Stop：暴露词 3/40（未提供）违反 0/8/臂；未 judge。P2R-23B Stop：runner 路径 bug（目录/文件名前缀不一致，FileNotFoundError）；未生成。P2R-23C 修正后完成。
- P2R-23C：8 查询×5 臂=40 答案（DeepSeek 生成暴露词 0/40）；context-aware judge 10×4；DeepSeek D1×3 + Hy4.1 H1×2；D1c/H1a 各重试 1 次。
- 臂 score2：D1a 0/5/6/6/7；D1b 0/5/6/6/8；D1c 0/4/6/6/7；H1a=H1b 0/4/5/5/7。一致性：D1 37/38/37 of 40（QWK .9317/.9522/.9344）；H1 36/40（.9064）；H1 vs D1 34–36/40（.8613–.9042）。
- 配对：BASE→RERANK/FUSE 3升/4同/1降；RERANK→FUSE 0/8/0；BASE→ORACLE2 3/5/0（D1a）/4/4/0（H1a）。coverage：H1a cov1<2 HQ36/ORACLE HQ38；cov0 score2 BASE/RERANK/FUSE 2/1/2 ⇒ all@5 非必要/充分（本 8 条）。
- 边界：n=8、同 author/corpus/重叠、非盲、D1 自评、LLM gold、无 human/生成方差未测；confirmatory_supported=0；下一步需新独立 bank/corpus 或停止。


## 2026-12-29（第六十次：P2R-24 新 doc 配对 Hy4.1 出题检索检查点）
- 预注册 p2r24_prereg.md；185 docs（ext DB 排除 bank/pairs40）→16 新配对（cos .875–.921，32 docs）；Hy4.1 4 批×4 出题（batch1 重试 1 次）；确定性 gate 10 pass（6 unusable）；DeepSeek audit 10/10 PASS；翻译 10/10 QA 过；检索冻结栈 BASE/RERANK/FUSE（maxdiff 1.97e-6，token>512=0）。
- 结果 n=10：all@5 BASE 1、RERANK 3、FUSE 4；all@10 5/5/6；micro 45/60/60%；docrep 5/8/9；cand_all 9/9/9；配对 +2/+3/+1 无 worse；cos≥.90 n=2 all@5 均 1。
- 边界：非随机高相似、同 corpus、Hy4.1 作者、DeepSeek audit/译无回译、无 human、n=10；不称验证/复现/泛化/accuracy/因果；confirmatory_supported=0；下一步 P2R-25 新 bank answer-layer 或扩配对。


## 2026-12-30（第六十一次：P2R-25 新 bank answer-layer 检查点）
- 预注册 p2r25_prereg.md；10 查询×5 臂=50 答案（DeepSeek 生成，暴露词 0/40）；judge context-aware 10×5 拉丁方；DeepSeek D1×3 + Hy4.1 H1×2；Hy4.1 3 次 footer 重试通过。
- 臂 score2：D1a 0/2/7/9/8；D1b/D1c 1/2/7/9/8；H1a 1/2/5/7/8；H1b 0/2/6/7/7。D1 exact 49/47/48（QWK .9807/.9421/.9615）；H1 41/50（.8289）；H1 vs D1 42–45/50。
- coverage：ORACLE2 8/10（C010,C011<2）；cov0 score2 BASE/RERANK/FUSE 1/4/5（D1a）；all@5 非必要/充分（本 10 条）。
- 边界：gold=Hy4.1、generator/D=DeepSeek、H1=Hy4.1；无 human；非盲；单次生成；ORACLE2 不等量；n=10；confirmatory_supported=0。事故：覆盖 P2R-23C 4 个 run-log 文件（incident 记录，数据未动）。
- 下一步：扩新配对至 ≥20–24 或做重复/聚合方法学研究；停止小样本追加结论。


## 2026-12-30（第六十二次：P2R-26 聚合重分析）
- 预注册 p2r26_prereg.md；无新调用；DS1-6（P2R-22/23C/25）；median/majority 规则；全异 DS2 仅 J001(HQ20 ORACLE2 [2,0,1]) median=1 majority=NA。
- median=majority score2 counts；改项 DS1 5、DS2 7/6、DS3 1、DS5 1；median vs run1 exact 115/120 .9545、113/120 .9394、39/40 .9761、49/50 .9807；run 间 D1 高 H1 低。
- 配对差与单 run 同向；DS5 FUSE→ORACLE −1；DS2 majority ORACLE n=23。
- 边界：post-hoc/无新调用/非独立/无 p；不称更优/稳定/可靠/确认；下一步扩新配对 ≥20 clean 或方法学研究。


## 2026-12-30（第六十三次：P2R-27 扩样）
- 预注册 p2r27_prereg.md；153 docs 余池取 20 对（cos .854–.874，40 docs）；DeepSeek 作者 5/5、gate 12 pass、audit 12/12 PASS、译 12/12；检索冻结栈。
- n=12：BASE all@5 3、RERANK 4、FUSE 3；all@10 7/8/7；micro 均 58.33%；docrep 9/11/11；配对 +1（C004）/0/−1（C004）；cos≥.86 2/3/2；multi 剔 1/2/1。
- 边界：DeepSeek 同族作者/审计/译；无 human；cos 低异质；n=12；与 P2R-24 不 pool；不称复现/验证/泛化/accuracy/因果；confirmatory_supported=0；下一步新语料或停扩样。


## 2026-12-30（第六十四次：P2R-28 新语料检索）
- 抓取 5 类×40=200（2026-12-24…28 提交）；去重 33；旧池 0；截 150 docs；新 DB 760 chunks；20 对（cos .839–.883）；DeepSeek 作者 5/5；gate 13 pass；audit 13/13；译 13/13；检索冻结栈。
- 结果 n=13：BASE all@5 3、RERANK 2、FUSE 3；all@10 11/6/10；micro 53.85/50/53.85%；docrep 11/13/13；配对 +1/2、2/2、1/0；cos≥.86 n=3 1/0/0；剔 multi n=9 1/1/1（all@10 7/3/7）。
- 边界：单快照/非随机；DeepSeek 同族；无 human/回译；新 DB/池大小不同；n=13；与旧 bank 不 pool；不称独立/外部验证/复现/泛化/accuracy/因果；confirmatory_supported=0。


## 2026-12-30（第六十五次：P2R-29 reranker 输入格式消融）
- 发现 eval_p2r16_heldout.py reranker 输入仅 body，而 dense/BM25 含 heading；README question+document。固定 BASE top100 三 bank（P2R-24/27/28）配对 body vs heading+body。
- RERANK_H all@5 3/8/4（RERANK 3/4/2；BASE 1/3/3）；all@10 7/10/9（RERANK 5/8/6；BASE 5/7/11）；FUSE_H 3/3/2（FUSE 4/3/3）。
- 候选级 Δrank 中位 +1、p95 +29/+33/+39；top5 进出 15/18/23；title-only top5/10 2/7、3/15、6/16；token>512=0；稳定性 maxdiff≤1.97e-6。
- 边界：post-hoc、三 bank 不可并池、n 10/12/13、无 p；不称修复/验证/泛化/accuracy/因果；confirmatory_supported=0。


## 2026-12-30（第六十六次：P2R-30 reranker 输入消融扩展）
- 预注册 p2r30_prereg.md；P2R-13 n=24、P2R-16 n=8 两 bank；固定 BASE top100；正控 maxdiff_frozen=0.0；乱序 maxdiff≤2.68e-6；token max 225/215；P2R-16 RRF 重建 8/8。
- P2R13 RERANK→RERANK_H all@5 11→11（3升3降）、all@10 18→21；P2R16 5→6、7→7；五 bank all@5 差 0,+1,0,+4,+2；all@10 +3,0,+2,+2,+3。
- 边界：post-hoc；同旧 DB；不 pool；n 8–24；不称验证/泛化/accuracy/因果/修复；confirmatory_supported=0。


## 2026-12-30（第六十七次：P2R-31 新快照前瞻）
- 预注册 p2r31_prereg.md；5类 start=40/80 两页=400 raw；dup 49、old_id 29；322→截150；新DB 744 chunks；20对→usable 9→audit 9 PASS→eligible 9；译 9/9。
- 结果：BASE 5/7、RERANK 5/9、RERANK_H 6/9、FUSE 5/8、FUSE_H 6/7（all@5/all@10）；primary all@10 RERANK→H 0/9/0；all@5 2/6/1（C002,C006升；C005降）。
- 六 bank all@10 差 +3,0,+2,+2,+3,0；新快照上未观察到前五 bank 方向。
- 边界：n=9、单快照、DeepSeek 同族、非随机；不称确认/验证/复现/泛化/accuracy/因果/修复；confirmatory_supported=0；停止 post-hoc reranker 输入追调。


## 2026-12-30（第六十八次：P2R-32 跨研究定义审计）
- 无新调用；六 bank（n 24/8/10/12/13/9）与三答案层映射（21↔13、23C↔16、25↔24；42 pid）。
- 蕴含 228 行 0 反例（80/80/27 支持；定义恒真）；all@5 vs H1 score2 cov1<2 3/94（HQ36）、cov0 score2 31/79；ORACLE2 6/42 <2。
- docrep 仅 title-only 满足 BASE 2/RERANK 5/FUSE 3 of 76；六 bank 方向 RERANK−BASE 4/1/1、FUSE−BASE 3/3/0、FUSE−RERANK 2/1/3。
- 结论：all@5 非必要/非充分；docrep 口径被 title-only 污染；方向混合且后见/非独立；不称稳健/确认/复现；confirmatory_supported=0；建议停止小样本追加。


## 2026-12-30（第六十九次：P2R-33 Qwen3B 第三家族探针）
- 本地 Qwen2.5-3B-Instruct fp16 贪心单数字 prompt；210 项全部可解析（100%）；token 297/770/1016；67.3s。
- Qwen vs D1/H1 exact 50.8/51.7%（P2R21）、55/60%（P2R23C）、50/60%（P2R25）；D1 vs H1 90.8/90/88%；Qwen 边际集中于 1；Qwen ORACLE2 P2R21 3/24。
- 3B 探针不能替代强 judge/human；不称验证/确认/泛化/accuracy/一致；confirmatory_supported=0；下一步仅强独立 judge+human+多快照或收束。


## 2026-12-30（第七十次：P2R-34 title-only 剔除重建索引）
- 五 bank（P2R13/16/24/27/28；n=67）；正控全过（BASE ID、RERANK 排序+分数 0.0、FUSE、乱序≤2.68e-6、token≤255）；金标 acceptable 无 title。
- BASE all@5 6→8、3→4、1→2、3→3、3→4（4升1平0降）；RERANK 11→12、5→5、3→4、4→6、2→2（3/2/0）；FUSE 10→11、4→4、4→3、3→3、3→4（2/2/1）。
- all@10 BASE 3/2/0、RERANK 0/5/0、FUSE 1/4/0；nf title_top5 0。
- 订正 P2R-32 RERANK title-only-only 3/76→5/76。
- 边界：post-hoc/五 bank 重叠/无 p；不称修复/提升/验证/确认/泛化/accuracy/因果/稳健；confirmatory_supported=0。


## 2026-12-30（第七十一次：P2R-35 Stop）
- 新快照 pages start=120/160；400→dup28→old_id39→333→截150；DB767；20对 cos .84–.896；作者5/5；gate usable 3/20（17 unusable）→ <8 Stop；无 audit/翻译/检索。
- 诊断：余弦配对深层页精确率低；P2R-34 body-only 方向未在新快照检验；不补样；confirmatory_supported=0。


## 2026-12-30（第七十二次：P2R-36 Stop）
- 新快照 pages 200/240；400→337→150；DB765；40对余弦→关系预筛9 yes（controls正/负符合）→9作者→gate8→audit8 PASS→eligible8→译8/8。
- 检索前 MiniLM token max262（2/765>256）→ prereg Stop；无检索结果；关系预筛有效但 token gate 需前置。


## 2026-12-30（第七十三次：P2R-37 P2R-31 body-only 扩展）
- P2R-31 n=9；full 重建 top5/10 与冻结 rows 逐条同（有限正控）；token230/237；乱序1.61e-6；nf title@5/10=0。
- BASE 5/7→6/7；RERANK 5/9→4/9（C005降）；FUSE 5/8→6/8（C002升）；all@10 全平；六 bank BASE 5/1/0、RERANK 3/2/1、FUSE 3/2/1。
- 边界：post-hoc、不 pool、无 p；不称修复/提升/验证/确认/泛化/等价；confirmatory_supported=0。


## 2026-12-30（第七十四次：P2R-38 收束审计）
- 无新调用；96 claims JSON summary 比对 0 mismatch（仅内部自洽；独立审计指出缺行级重算/报告正文逐行；P2R24 3 条后补）。
- 定义：all@5 非 score2 必要/充分；docrep title-only 污染（BASE2/RERANK5/FUSE3 of 76）；body-only 六 bank BASE 5/1/0、RERANK 3/2/1、FUSE 3/2/1。
- 结论：停止小样本追加；仅探索性限制总结，不称可交付收束/负结果；confirmatory_supported=0。
