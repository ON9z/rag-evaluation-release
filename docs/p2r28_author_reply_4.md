# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是多文档问答出题人，同时负责在输出前做严格自检。下面每条给出两篇同一检索主题下经关联预筛的论文摘要全文（文本1、文本2）。请逐条判断能否出好题：能则 usable=true 并写一个单一自然问句；不能则 usable=false 并说明原因。宁可 usable=false，绝不允许硬造、拼凑或把一篇当背景。所有输出只依据两篇摘要，不引入外部知识。
> 
> 【一、好题必须同时满足】
> 1) 单一自然问句：只问一件事、只有一个疑问焦点；整句恰好一个问号且位于句末。
> 2) 两篇都必需：答案必须同时使用文本1和文本2各自至少一个“承重事实”；两篇事实共同进入答案核心推理（比较、差异、条件、互补或共同推断）。**答案的核心结论不能只由一篇摘要单独支撑；若删除另一篇的事实后核心答案仍完整，必须 usable=false。**
> 3) 不是背景/前提：若删去任一文本后核心问题仍可完整回答，或另一文本只提供背景、动机、定义、铺垫、数据背景、评价指标或泛泛主题，均不算必需。
> 4) 真实关系：两篇必须有明确共同维度、共享问题、直接对照、条件依赖或可验证的互补关系；仅“都关于多模态/问答/LLM/长文本/金融”等宽泛主题不算；不得编造原文没有的因果或优劣关系。
> 5) 不泄漏：问句不得包含 quote 原文、翻译、近义改写、压缩版，也不得把 quote 中的结果数字当前提或把答案先说在问题里。
> 6) 引用合规：quote1/quote2 逐字连续来自对应摘要；去空白后 20–80 个 Unicode 字符，且原文（含空格）长度 ≤100 字符（保证完整落入单一检索分块），来自主要事实（方法机制、结果、条件、对比），不能是标题、作者单位、URL、代码链接、致谢或“code available”等套话；必须位于同一连续片段内。
> 7) 自包含：问句不出现任何来源标签或元话语；**不得使用“这/该/上述/前述 + 两种/两类/两项/两套/两篇”等依赖上下文的指代**；必须从摘要点名具体的方法/模型/数据集/机制/对象名称（可用摘要中出现的简称）；若无法点名，必须 usable=false。
> 
> 【二、单一自然问句硬规则】
> 1) 恰好一个问号（？或?），只能是全句最后一个非空白字符；问号不得出现在句中。
> 2) 问句只能是一句：不得含句号（。）、感叹号（！/!）、分号（；/;）或换行；不得用编号、项目符号、冒号列表组织两个问题。
> 3) 不得把两个独立问题或两个子问用“并/并且/另外/此外/同时/以及/and”等连接；不得写“A如何……？B如何……？”“A有什么特点，B有什么特点？”“第一……第二……”“一方面……另一方面……”。
> 4) “与/和/及”只允许在同一个问句内连接两个比较对象或并列名词（如“A与B在X上有何不同？”），不得用来引出第二个问句。
> 5) 禁止任何标签或元话语：PPxx、P2R2Cxxxx、ARxxx、Bxxx、文本1/文本2/文本一/文本二、A/B、第一篇/第二篇、第一段/第二段、上述/该摘要/本文/文中等。问句必须独立可读。
> 6) 避免“在……背景下/既然……/面对……时/当……时/鉴于……”式长铺垫。只有在该条件本身来自两篇共同事实、且删去后问题无法成立、答案确实同时依赖两篇时，才允许条件从句；否则删掉铺垫，直接问核心关系。
> 7) 禁止伪连接：坏例：既然[文本1的事实]，为什么[文本2的问题]？坏例：在[文本1的背景/数字]下，[文本2的方法]表现如何？坏例：一篇只给定义/动机/背景/评价指标，另一篇给实质答案。
> 8) 问句尽量 20–100 个汉字，不得超过 120 个汉字（不含标点）；不得用逗号堆叠多个主题。
> 
> 【三、both_required 消融（必须逐条在草稿中做）】
> 先写 answer，再分别假设只能看文本1、只能看文本2：若任一单篇即可完整回答核心问句，或把某篇事实从答案中删去核心答案仍完整成立，则 usable=false。answer 里出现两篇内容不等于 both_required；若一篇事实只是在答案开头复述问题前提，而删掉它核心结论仍成立，该篇不算必需。
> 
> 【四、反泄漏规则（零容忍）】
> 1) 不得在问句中包含 quote 原文片段；不得把 quote 翻译成中文、换同义词、压缩成半句、改写成“背景/前提/条件”。只要问句中的某个陈述与 quote 的核心谓词/结论语义一一对应，即使没有逐字重合，也算泄漏。仅点出对象名/主题/比较维度不算泄漏；但若主题短语本身编码了 quote 的机制/结论/结果数字，则算泄漏。
> 2) 不得把 quote 中的结果数字（分数、百分比、倍数、排名、准确率、F1、耗时等）搬进问句当前提或背景。仅用于识别对象所必需的方法名、数据集名、模型名、版本号可保留；但不得同时复述该 quote 的谓词和结论。
> 3) 问句不得直接给出答案、结论或“为什么……还不能……”中的已知理由。问题应让答题者从两篇摘要中读出事实并建立关系，而不是从问题里读到事实。
> 4) 与任一原文去空白后的最长连续公共子串（LCS）不得超过 15 个字符（必要的专有名词本身除外，且专有名词不得带谓词/结果）；不得包含完整 quote（去空白后）。
> 5) 若无法在不翻译/不改写 quote 的情况下提问，必须 usable=false，不要绕行。
> 
> 【五、quote 与 answer 规则】
> 1) quote1 必须逐字连续复制自文本1摘要，quote2 必须逐字连续复制自文本2摘要；只允许忽略空白与换行差异；不得改写、补标点、拼贴、跨句截取；去空白后 20–80 个 Unicode 字符，且原文（含空格）长度 ≤100 字符（确保落单 chunk）。
> 2) quote 必须来自摘要的主要事实，不能是标题、作者单位、URL、代码链接、致谢或套话；必须位于同一句/同一连续片段内。
> 3) quote1/quote2 必须分别是 answer 的承重证据；answer 必须说明两篇事实如何共同回答问句；answer 不得只复述一篇或只复述问题前提。
> 4) answer 只依据两篇摘要，简洁完整，不引入外部知识；不得包含“根据文本1/文本2”等标签。
> 
> 【六、usable=false 条件（满足任一即 false）】
> 1) 无法写出单一自然问句；必须用两个问题、并列子问、编号列举或“并/另外/此外/同时/以及”拼接才能成形。
> 2) 任一单文本消融成立：一篇仅背景/前提/动机/定义/数据背景/评价指标/宽泛主题，另一篇即可完整回答；或答案删去某篇事实仍完整成立。
> 3) 两篇只有宽泛领域重合，没有共同评价维度、共享问题、直接对照或可验证的互补关系；或需要编造原文未支持的因果/优劣/互补关系。
> 4) 无法从两篇各取得 20–80 字符（去空白；原文含空格≤100）、逐字、来自主要事实的 quote；或必须把 quote 翻译/改写成问句才能提问。
> 5) 问句需要外部知识、需要源文本没有的事实、或必须用来源标签才能说清。
> 5b) 问句只能依赖“这两种/该两类”等上下文指代才能说清，无法点名摘要中的具体对象名称。
> 6) 两篇是同一文档，或文本不完整到无法出题。
> 7) 任何一条硬规则你无法同时满足。
> usable=false 时：query、answer、quote1、quote2 必须为空字符串，note 写明原因（<=60 汉字）。usable=false 是合法结果，不是失败；但不得用 false 逃避本可自然出题的条目。
> 
> 【七、输出 schema 与 pid（严格）】
> 1) 只输出一个 ```json 代码块；代码块前后不得有任何文字、解释、标题或第二个代码块。
> 2) 顶层必须是 JSON 数组；每个输入 `===== P2R28Cxxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"P2R28C001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `P2R28Cxxx`，不得输出 B001、AR001 或编号。
> 5) usable 必须是 JSON 布尔值 true/false，不得输出字符串 "true"/"false"。
> 6) usable=true 时：query/answer/quote1/quote2 必须为非空字符串，note 必须为空字符串；usable=false 时：四个字段为空字符串，note 为非空字符串。
> 7) 不得有注释、尾随逗号、额外键、字段缺失、单对象包裹或 markdown 表格。
> 
> 【八、输出前自检（任何一项不过就改或 usable=false）】
> - 恰好一个问号且在句末；无内部问号/句号/感叹号/分号/换行。
> - 无并列连接词拼接两个疑问；无编号/列表/两段式。
> - 无来源标签、无元话语；无“这/该+两种/两类/两项/两套/两篇”等上下文指代，具体对象/方法名已在问句中点名。
> - 问句不含 quote 原文/翻译/改写/压缩/结果数字；无“既然/在……背景下”式伪连接。
> - 单文本消融：text1-only 与 text2-only 都不能完整回答。
> - quote1/quote2 逐字、去空白 20–80 字符（原文≤100）、单句、主要事实、能支撑 answer。
> - answer 同时使用两篇承重事实，不只是复述前提。
> - schema 7 键、pid 精确、数组完整、布尔值类型正确。
> 
> 下面是本批源文本：
> 
> ===== P2R28C004 =====
> [文本1]
> Shared Sparse Semantic IDs for Autoregressive and Parallel Generative Recommendation
> 
> Semantic IDs (SIDs) allow generative recommenders to share information across items. With only a few tokens per item, each token should capture information that the others miss. Residual quantization can assign multiple tokens to similar attributes, while separate codebooks at successive levels limit token reuse across positions. We propose LARS-NTB, a framework that separates token selection from token ordering. Our tokenizer, LARS, represents each item embedding as a sparse linear combination of vectors from a shared codebook. It jointly estimates their coefficients using the Lasso, which tends to select one of several highly correlated vectors. This can leave room for complementary attributes. Because all positions share one codebook, each token denotes the same vector wherever it appears. Reordering the selected vectors together with their coefficients preserves the reconstruction but changes which items share a prefix. We exploit this flexibility in Near-Tie Branch Balancing (NTB), which reorders tokens to reduce the concentration of frequent items under a few prefixes. Across three datasets, LARS-NTB improves NDCG@10 by 5.08% to 7.91% over the strongest external baselines in autoregressive recommendation and achieves the highest mean NDCG@10 on each dataset in parallel recommendation. On Beauty, later tokens capture additional attributes, and a category mapping learned at the first position transfers to later positions.
> [文本2]
> Constant Share: Compute-Optimal Recursive Self-Improvement
> 
> Self-improving AI systems rewrite their own prompts, code and agents, yet there is no principled answer to when to stop improving and start deployment. Both draw on one total budget of model calls. Across hundreds of logged runs of prompt optimizers, GEPA and HyperAgents, running self-improvement to completion (the full-run baseline) can yield fewer correct answers than the no-improvement baseline. Many loops stop when progress stalls, yet stalled runs gain as much in the next round as runs that just improved. We prove that if versions, the initial one included, arrive in random order, waiting for improvements cannot beat the best fixed number of candidates (proposed rewrites). The best share of calls for improvement is set by the elasticity of accuracy (its percentage gain per 1\% more checks). Given only a range of elasticities, no rule that sees only its own run beats one constant share in the worst case, even if it sees the exact accuracy at every step. Our \emph{constant-share rule} stops improving once 4\% of all calls are spent, without observing scores. With its share set on separate runs and all calls priced alike, its average number of correct answers stays within 1\% of that of the best single share in hindsight at all six total budgets tested, and it beats the no-improvement and full-run baselines and stall-based rules, and both baselines again on new models with longer runs.
> 
> ===== P2R28C006 =====
> [文本1]
> Bounded AI Agents for Small Security Teams: An Open-Source Agentic SOC on a Basic SIEM
> 
> Security teams protecting Digital Public Infrastructure in resource-constrained regions, such as much of sub-Saharan Africa, face far more SIEM alerts than they can read, with few analysts and little budget for commercial AI products. We present an open-source agentic security operations system built for that setting and running on the free (Basic) license of the Elastic Stack. A triage agent groups new alerts by host every hour, asks a language model for a verdict, and closes routine alerts with a label that keeps them reviewable. An investigation agent takes the hosts judged malicious or inconclusive, runs its own read-only queries through a fixed set of typed tools, and opens a case whose statements cite the queries behind them. When the SIEM cannot answer a question, a fleet of security nodes carries the case to the host itself: each node polls the orchestrator over mutual TLS, runs a bounded, read-only investigation loop with no shell, and posts its finding back to the case. Analysts read, question and steer the system from a web assistant under their own SIEM permissions. They can also contain a host or reverse an attacker's changes, through a separate service that accepts only single-use approvals and that no model can reach. We report a two-week pilot on two deployments in one academic SOC: 3,132 triage reports and 585 investigations with four hosted models. The share of investigations left inconclusive, which analysts must review, ranged from 9% to 76% across models and periods, and on the same hosts it fell from 74% to 10% between model families. During an authorized penetration test, the system opened a case for both hosts on which the tester gained root access, and a security node reported the exact privileged commands. We also describe failure modes that we believe generalize to agentic security deployments. The accuracy of the verdicts has not yet been measured.
> [文本2]
> Don't Let the Agent Choose the Evidence: AgentBounds for Preventing Out-of-Scope Actions
> 
> LLM agents may execute out-of-scope actions: tool calls permitted at the capability level but violating task-specific authorization constraints, whether induced by adversarial manipulation or spontaneous overreach. Policy guards may rely on evidence selected by the agent itself. When this evidence is incomplete or selectively surfaced, even correctly specified enforcement logic may permit unauthorized actions. We investigate this problem through authorization observability: the extent to which available evidence enables a monitor to establish authorization. To the best of our knowledge, we provide the first empirical measurement of how agent-selected authorization evidence affects runtime guard safety. We introduce AgentBounds, a model-agnostic, LLM-free intrusion detection and prevention system combining independent evidence acquisition, task-conditioned authorization and uncertainty-aware enforcement. In the confirmatory study, 36% of refund calls in honest-customer sessions were unauthorized. A ToolGuard-style guard relying on agent-selected evidence exhibited a 13.3 percentage-point higher unsafe-allow proportion than AgentBounds across 286 paired first intents (95% CI 7.6-19.6). Under live enforcement, AgentBounds reduced sessions with unauthorized refund executions from 9/144 under the ToolGuard-style guard to 0/144 under the primary policy interpretation (one-sided Fisher p=0.002), with legitimate service within the registered non-inferiority margin. A binary guard given the same independently acquired evidence matched AgentBounds' observed safety, identifying evidence access as the principal source of improvement. The evidence-selection gap recurred for a second sensitive operation under both evaluated models, but not on tau2-bench airline cancellations. These findings highlight authorization observability as a key factor in runtime enforcement safety.
> 
> ===== P2R28C001 =====
> [文本1]
> Data-Computed Low-Order Predictors as Inductive Biases for Neural Network Training
> 
> Neural networks are known to learn low-complexity components of a target function preferentially during training. Motivated by this observation, we ask whether such components can instead be estimated directly from labelled training data and supplied to the network before training. We construct a convolutional low-degree Hermite predictor, in which Hermite polynomials act on the principal components of local image patches, their responses are pooled spatially, and the resulting coefficients are fitted to the labelled training data by ridge regression. The predictor is incorporated as a frozen contribution to the logits of a neural network, which is trained to learn an additive correction. On MNIST, Fashion-MNIST, EuroSAT, and CIFAR-10, we systematically vary the amount of training data and network capacity. We find that the injected predictor gives the largest improvements in generalisation when data or capacity are limited, with the benefit diminishing or disappearing when both are abundant. On MNIST and Fashion-MNIST, the frozen predictor already captures much of the classification problem, whereas on EuroSAT and CIFAR-10 the neural network learns substantial further corrections. In limited-data regimes, Hermite-informed networks outperform weight decay and dropout, and their combination with data augmentation yields further improvements. In limited-capacity regimes, they also outperform knowledge-distillation baselines at comparable computational cost.
> [文本2]
> Low-Data Visual Adaptation with Strong Full Fine-Tuning and Ensembling Baselines
> 
> Vision foundation models adapted using parameter-efficient fine-tuning (PEFT) have been reported to outperform conventional full fine-tuning (FFT) baselines on low-data benchmarks such as VTAB-1K. This has been attributed to overfitting caused by tuning all parameters of a model on limited data, a problem thought to be avoided by PEFT's restriction on trainable parameters acting as an implicit regularizer. We revise the VTAB-1K FFT baselines of four published pipelines. Without restricting trainable parameters, our revisions overturn the method rankings in two pipelines and reduce PEFT's advantage from as much as 8.6 points to at most 1.3 points in the other two. Using our revised FFT baselines, we revisit ensembling and report ensembles spanning a range of inference budgets. By ensembling a single revised FFT baseline with small task-specific networks trained from scratch, we achieve a state-of-the-art mean accuracy with at most 2.8{\%} additional inference FLOPs per task. We recommend that future VTAB-1K comparisons use these revised FFT baselines in place of the originals, and offer our ensemble results as a reference point for methods aiming to improve complementarity or reduce inference and training cost.
> 
> ===== P2R28C003 =====
> [文本1]
> Clarification Timing under a Fixed Search Budget
> 
> Top-leading solutions for deep search let an agent issue many searches on behalf of a user and return a grounded answer, and increasingly let it ask a clarifying question when a request admits several readings. The agent must then decide when to ask: before the first search, or after a round of exploration, on the presumption that what it finds will make the question better informed. Whether this presumption holds matters, because searches and user turns are both metered, and exploration draws on the same budget that later has to find the evidence for the reading the user holds. However, a search queries the corpus and not the user. When the agent and the user share a prior over readings, search results show which readings have retrievable evidence and say nothing about which one the user means. In end-to-end evaluations the moment of asking changes together with the model, the question and the number of searches, so its effect stays confounded. To solve this problem, we present Onset, a controlled protocol that moves one yes/no clarifying question along a fixed search budget and holds everything else constant, using real ambiguous questions, a static corpus of real web-search snippets, a preset oracle answerer and exact evaluation over the hidden intent. On 792 test questions with four searches, asking first raises success from 0.283 to 0.446, and asking after three searches gives up 0.016 of this gain, all of it through lost evidence. With a free question and a uniform prior the loss is no longer detectable at eight searches, and in an exploratory subgroup analysis it reverses for questions with four or more readings. The experiment involves no language model and no human, and characterizes the decision rather than any deployed agent. Our protocol also provides insights into budgeting user interaction in agentic search, and its code and results will be released.
> [文本2]
> Will This Answer Survive More Search? Forecasting Evidence Fragility in Generative Search
> 
> Generative search answers questions from a handful of top-ranked pages, implicitly treating the retrieved context as sufficient evidence. Yet Web evidence is a selected view: query wording, ranking, duplication, and source accessibility determine what becomes visible. We formulate directional evidence fragility forecasting: from the current answer and evidence prefix, predict whether, when, and in which correctness direction the verdict will first flip within a fixed further-search budget. EvidenceSurvivalBench contains 1,200 news and scientific claims as cumulative provenance-root trajectories, plus a 120-claim live-Web stress-test collection. The evidence-only SIEVE-root forecaster collapses derivative pages into provenance roots and combines the stance composition of independent roots with prior-prefix verdict instability in a landmark competing-risk model. For resource allocation, SIEVE-Guard fuses this evidence forecast with reported confidence. On a frozen untouched confirmation, SIEVE-root improves directional macro-AUROC over self-confidence by .0387 (claim-clustered 95% CI [.0171, .0645]), with gains for four of five generators and lower exact-time NLL. At a fixed 60% admission budget, SIEVE-Guard discovers 89.6% of future flips, compared with 80.7% for confidence-based control. SIEVE-Guard therefore turns answer stability into a falsifiable, actionable forecast: whether the current answer will survive more search.

---

## 顾问答复

```json
[
  {
    "pid": "P2R28C004",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别讨论推荐语义ID分词与自我改进调用预算分配，缺少共同可比较维度"
  },
  {
    "pid": "P2R28C006",
    "usable": true,
    "query": "AgentBounds 与运行于 Elastic Stack 免费 Basic 许可的开源代理式 SOC 在限制代理行动范围的控制机制上有何关键差异？",
    "answer": "AgentBounds 不让代理自行选择授权证据，而是通过独立证据采集、任务条件授权和不确定性感知执行来约束越权行为；运行于 Elastic Basic 的开源代理式 SOC 则依靠固定类型化只读工具、无 shell 的受限调查循环，以及模型无法触及且只接受单次审批的隔离服务来控制代理行动。",
    "quote1": "runs a bounded, read-only investigation loop with no shell",
    "quote2": "independent evidence acquisition, task-conditioned authorization",
    "note": ""
  },
  {
    "pid": "P2R28C001",
    "usable": true,
    "query": "在低数据视觉学习中，低阶 Hermite 预测器注入与修订后的强全参数微调基线对约束模型自由度的必要性给出了什么不同证据？",
    "answer": "低阶 Hermite 预测器作为冻结贡献加入 logits，其泛化增益在数据或容量受限时最大，并在有限数据下优于权重衰减和 dropout，支持提供外部低复杂度结构；修订后的强 FFT 基线则推翻两条流水线的方法排序，把 PEFT 优势从最高 8.6 点缩至至多 1.3 点，削弱了把限制可训练参数视为低数据适配必要条件的依据，并使强 FFT 与小型从头训练网络的集成具有高准确率和低额外推理成本。",
    "quote1": "gives the largest improvements in generalisation when data or capacity are limited",
    "quote2": "reduce PEFT's advantage from as much as 8.6 points to at most 1.3 points in the other two",
    "note": ""
  },
  {
    "pid": "P2R28C003",
    "usable": true,
    "query": "在固定搜索预算下，Onset 与 SIEVE-Guard 所处理的不确定性来源有何差异？",
    "answer": "Onset 针对用户意图的多重解读，指出搜索查询的是语料而不是用户，因此在固定预算内先澄清可避免后续探索挤占证据检索；SIEVE-Guard 针对当前答案在继续搜索后发生判定翻转的证据脆弱性，把未来翻转预测与置信度融合用于资源分配。",
    "quote1": "a search queries the corpus and not the user",
    "quote2": "predict whether, when, and in which correctness direction the verdict will first flip",
    "note": ""
  }
]
```
