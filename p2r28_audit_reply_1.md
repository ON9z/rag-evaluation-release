# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R28C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R28C001",
>   "文本1": "Data-Computed Low-Order Predictors as Inductive Biases for Neural Network Training\n\nNeural networks are known to learn low-complexity components of a target function preferentially during training. Motivated by this observation, we ask whether such components can instead be estimated directly from labelled training data and supplied to the network before training. We construct a convolutional low-degree Hermite predictor, in which Hermite polynomials act on the principal components of local image patches, their responses are pooled spatially, and the resulting coefficients are fitted to the labelled training data by ridge regression. The predictor is incorporated as a frozen contribution to the logits of a neural network, which is trained to learn an additive correction. On MNIST, Fashion-MNIST, EuroSAT, and CIFAR-10, we systematically vary the amount of training data and network capacity. We find that the injected predictor gives the largest improvements in generalisation when data or capacity are limited, with the benefit diminishing or disappearing when both are abundant. On MNIST and Fashion-MNIST, the frozen predictor already captures much of the classification problem, whereas on EuroSAT and CIFAR-10 the neural network learns substantial further corrections. In limited-data regimes, Hermite-informed networks outperform weight decay and dropout, and their combination with data augmentation yields further improvements. In limited-capacity regimes, they also outperform knowledge-distillation baselines at comparable computational cost.",
>   "文本2": "Low-Data Visual Adaptation with Strong Full Fine-Tuning and Ensembling Baselines\n\nVision foundation models adapted using parameter-efficient fine-tuning (PEFT) have been reported to outperform conventional full fine-tuning (FFT) baselines on low-data benchmarks such as VTAB-1K. This has been attributed to overfitting caused by tuning all parameters of a model on limited data, a problem thought to be avoided by PEFT's restriction on trainable parameters acting as an implicit regularizer. We revise the VTAB-1K FFT baselines of four published pipelines. Without restricting trainable parameters, our revisions overturn the method rankings in two pipelines and reduce PEFT's advantage from as much as 8.6 points to at most 1.3 points in the other two. Using our revised FFT baselines, we revisit ensembling and report ensembles spanning a range of inference budgets. By ensembling a single revised FFT baseline with small task-specific networks trained from scratch, we achieve a state-of-the-art mean accuracy with at most 2.8{\\%} additional inference FLOPs per task. We recommend that future VTAB-1K comparisons use these revised FFT baselines in place of the originals, and offer our ensemble results as a reference point for methods aiming to improve complementarity or reduce inference and training cost.",
>   "query": "在低数据视觉学习中，低阶 Hermite 预测器注入与修订后的强全参数微调基线对约束模型自由度的必要性给出了什么不同证据？",
>   "answer": "低阶 Hermite 预测器作为冻结贡献加入 logits，其泛化增益在数据或容量受限时最大，并在有限数据下优于权重衰减和 dropout，支持提供外部低复杂度结构；修订后的强 FFT 基线则推翻两条流水线的方法排序，把 PEFT 优势从最高 8.6 点缩至至多 1.3 点，削弱了把限制可训练参数视为低数据适配必要条件的依据，并使强 FFT 与小型从头训练网络的集成具有高准确率和低额外推理成本。",
>   "quote1": "gives the largest improvements in generalisation when data or capacity are limited",
>   "quote2": "reduce PEFT's advantage from as much as 8.6 points to at most 1.3 points in the other two"
>  },
>  {
>   "pid": "P2R28C003",
>   "文本1": "Clarification Timing under a Fixed Search Budget\n\nTop-leading solutions for deep search let an agent issue many searches on behalf of a user and return a grounded answer, and increasingly let it ask a clarifying question when a request admits several readings. The agent must then decide when to ask: before the first search, or after a round of exploration, on the presumption that what it finds will make the question better informed. Whether this presumption holds matters, because searches and user turns are both metered, and exploration draws on the same budget that later has to find the evidence for the reading the user holds. However, a search queries the corpus and not the user. When the agent and the user share a prior over readings, search results show which readings have retrievable evidence and say nothing about which one the user means. In end-to-end evaluations the moment of asking changes together with the model, the question and the number of searches, so its effect stays confounded. To solve this problem, we present Onset, a controlled protocol that moves one yes/no clarifying question along a fixed search budget and holds everything else constant, using real ambiguous questions, a static corpus of real web-search snippets, a preset oracle answerer and exact evaluation over the hidden intent. On 792 test questions with four searches, asking first raises success from 0.283 to 0.446, and asking after three searches gives up 0.016 of this gain, all of it through lost evidence. With a free question and a uniform prior the loss is no longer detectable at eight searches, and in an exploratory subgroup analysis it reverses for questions with four or more readings. The experiment involves no language model and no human, and characterizes the decision rather than any deployed agent. Our protocol also provides insights into budgeting user interaction in agentic search, and its code and results will be released.",
>   "文本2": "Will This Answer Survive More Search? Forecasting Evidence Fragility in Generative Search\n\nGenerative search answers questions from a handful of top-ranked pages, implicitly treating the retrieved context as sufficient evidence. Yet Web evidence is a selected view: query wording, ranking, duplication, and source accessibility determine what becomes visible. We formulate directional evidence fragility forecasting: from the current answer and evidence prefix, predict whether, when, and in which correctness direction the verdict will first flip within a fixed further-search budget. EvidenceSurvivalBench contains 1,200 news and scientific claims as cumulative provenance-root trajectories, plus a 120-claim live-Web stress-test collection. The evidence-only SIEVE-root forecaster collapses derivative pages into provenance roots and combines the stance composition of independent roots with prior-prefix verdict instability in a landmark competing-risk model. For resource allocation, SIEVE-Guard fuses this evidence forecast with reported confidence. On a frozen untouched confirmation, SIEVE-root improves directional macro-AUROC over self-confidence by .0387 (claim-clustered 95% CI [.0171, .0645]), with gains for four of five generators and lower exact-time NLL. At a fixed 60% admission budget, SIEVE-Guard discovers 89.6% of future flips, compared with 80.7% for confidence-based control. SIEVE-Guard therefore turns answer stability into a falsifiable, actionable forecast: whether the current answer will survive more search.",
>   "query": "在固定搜索预算下，Onset 与 SIEVE-Guard 所处理的不确定性来源有何差异？",
>   "answer": "Onset 针对用户意图的多重解读，指出搜索查询的是语料而不是用户，因此在固定预算内先澄清可避免后续探索挤占证据检索；SIEVE-Guard 针对当前答案在继续搜索后发生判定翻转的证据脆弱性，把未来翻转预测与置信度融合用于资源分配。",
>   "quote1": "a search queries the corpus and not the user",
>   "quote2": "predict whether, when, and in which correctness direction the verdict will first flip"
>  },
>  {
>   "pid": "P2R28C006",
>   "文本1": "Bounded AI Agents for Small Security Teams: An Open-Source Agentic SOC on a Basic SIEM\n\nSecurity teams protecting Digital Public Infrastructure in resource-constrained regions, such as much of sub-Saharan Africa, face far more SIEM alerts than they can read, with few analysts and little budget for commercial AI products. We present an open-source agentic security operations system built for that setting and running on the free (Basic) license of the Elastic Stack. A triage agent groups new alerts by host every hour, asks a language model for a verdict, and closes routine alerts with a label that keeps them reviewable. An investigation agent takes the hosts judged malicious or inconclusive, runs its own read-only queries through a fixed set of typed tools, and opens a case whose statements cite the queries behind them. When the SIEM cannot answer a question, a fleet of security nodes carries the case to the host itself: each node polls the orchestrator over mutual TLS, runs a bounded, read-only investigation loop with no shell, and posts its finding back to the case. Analysts read, question and steer the system from a web assistant under their own SIEM permissions. They can also contain a host or reverse an attacker's changes, through a separate service that accepts only single-use approvals and that no model can reach. We report a two-week pilot on two deployments in one academic SOC: 3,132 triage reports and 585 investigations with four hosted models. The share of investigations left inconclusive, which analysts must review, ranged from 9% to 76% across models and periods, and on the same hosts it fell from 74% to 10% between model families. During an authorized penetration test, the system opened a case for both hosts on which the tester gained root access, and a security node reported the exact privileged commands. We also describe failure modes that we believe generalize to agentic security deployments. The accuracy of the verdicts has not yet been measured.",
>   "文本2": "Don't Let the Agent Choose the Evidence: AgentBounds for Preventing Out-of-Scope Actions\n\nLLM agents may execute out-of-scope actions: tool calls permitted at the capability level but violating task-specific authorization constraints, whether induced by adversarial manipulation or spontaneous overreach. Policy guards may rely on evidence selected by the agent itself. When this evidence is incomplete or selectively surfaced, even correctly specified enforcement logic may permit unauthorized actions. We investigate this problem through authorization observability: the extent to which available evidence enables a monitor to establish authorization. To the best of our knowledge, we provide the first empirical measurement of how agent-selected authorization evidence affects runtime guard safety. We introduce AgentBounds, a model-agnostic, LLM-free intrusion detection and prevention system combining independent evidence acquisition, task-conditioned authorization and uncertainty-aware enforcement. In the confirmatory study, 36% of refund calls in honest-customer sessions were unauthorized. A ToolGuard-style guard relying on agent-selected evidence exhibited a 13.3 percentage-point higher unsafe-allow proportion than AgentBounds across 286 paired first intents (95% CI 7.6-19.6). Under live enforcement, AgentBounds reduced sessions with unauthorized refund executions from 9/144 under the ToolGuard-style guard to 0/144 under the primary policy interpretation (one-sided Fisher p=0.002), with legitimate service within the registered non-inferiority margin. A binary guard given the same independently acquired evidence matched AgentBounds' observed safety, identifying evidence access as the principal source of improvement. The evidence-selection gap recurred for a second sensitive operation under both evaluated models, but not on tau2-bench airline cancellations. These findings highlight authorization observability as a key factor in runtime enforcement safety.",
>   "query": "AgentBounds 与运行于 Elastic Stack 免费 Basic 许可的开源代理式 SOC 在限制代理行动范围的控制机制上有何关键差异？",
>   "answer": "AgentBounds 不让代理自行选择授权证据，而是通过独立证据采集、任务条件授权和不确定性感知执行来约束越权行为；运行于 Elastic Basic 的开源代理式 SOC 则依靠固定类型化只读工具、无 shell 的受限调查循环，以及模型无法触及且只接受单次审批的隔离服务来控制代理行动。",
>   "quote1": "runs a bounded, read-only investigation loop with no shell",
>   "quote2": "independent evidence acquisition, task-conditioned authorization"
>  },
>  {
>   "pid": "P2R28C008",
>   "文本1": "When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation\n\nMultimodal advertisement generation aims to synthesize coordinated and user-engaging advertisement image-title pairs. However, existing decoupled paradigms often suffer from limited multimodal synergy and unimodal reward bias. Motivated by the insight that images speak with titles, we propose CoDiA, the first Cooperative Diffusion-Autoregressive paradigm for generating high-CTR image-text advertisements. Within this paradigm, an autoregressive semantic planner (AR planner) jointly predicts advertisement titles and visual priors, organizing textual messages and visual semantics within a shared multimodal perception space. These semantic signals then condition a diffusion-based visual renderer (DM renderer) to synthesize semantically aligned, high-fidelity advertisement images. To enhance multimodal synergy, we introduce Self-Evaluation Coordination (SEC). It reuses the AR planner to self-assess the coordination quality of the generated title and visual priors, and revises suboptimal plans before image synthesis, thereby avoiding costly post-rendering correction. Furthermore, to mitigate unimodal reward bias, we directly model reduced-bias click-through rate (CTR) feedback from image-title pairs, and develop Multimodal Group Relative Policy Optimization (MGRPO) to jointly optimize the AR planner and DM renderer toward user preferences. Additionally, we construct MAd, a large-scale Multimodal Advertisement dataset tailored for high-CTR advertisements, covering over 3.27 million advertisement image-title pairs and 351 million real user interactions. Offline and online experiments show that CoDiA achieves state-of-the-art multimodal generation quality and real-world advertisement effectiveness.",
>   "文本2": "The Company You Keep: Modeling Product Context for Search Advertising Image Generation\n\nIn e-commerce search systems, an advertising image is displayed alongside competing products-the company it keeps, yet existing methods generate ad images from the target product alone, ignoring contextual impact. We formulate a context-aware advertising image generation paradigm for e-commerce search, where historically co-displayed products are aggregated to represent the target product's potential competitive environment and guide image generation. Our framework first introduces a Context Modeling Module that models multimodal context information, predicts target-dependent relevance scores to reweight and denoise multimodal context features, encodes interactions into a context memory, and queries the memory with the target product to extract target-specific competitive features. These features are then processed by a Context Comparative Strategist, specialized through supervised fine-tuning to make two context-conditioned decisions: (i) determining a semantic plan for image generation, and (ii) predicting the click-through rate ranking of generated rollouts. The semantic plan is decoded into an advertising image by a diffusion decoder, while the predicted ranking is converted into relative rewards for Group Relative Policy Optimization to generate images with higher expected click-through rates. We further construct ContextAd, the first large-scale search-context advertising dataset, containing more than 7 million target-context associations and 22 million click records. Extensive offline and online evaluations demonstrate the effectiveness of the proposed paradigm for reward learning and ad image generation for e-commerce search.",
>   "query": "CoDiA与采用Context Comparative Strategist的搜索广告图像生成方法在利用点击表现信号上有何不同？",
>   "answer": "CoDiA直接从图文配对中建模降偏点击率反馈，并用MGRPO联合优化AR规划器和扩散渲染器以贴近用户偏好；采用Context Comparative Strategist的搜索广告方法则先预测生成候选项的点击率排序，再把排序转为相对奖励供GRPO生成更高预期点击率的图像。",
>   "quote1": "we directly model reduced-bias click-through rate (CTR) feedback from image-title pairs",
>   "quote2": "predicting the click-through rate ranking of generated rollouts"
>  },
>  {
>   "pid": "P2R28C009",
>   "文本1": "CodeVFX: Programmable Proxies for Controllable and Editable Visual Effects\n\nVisual effects (VFX) integrate synthetic events into filmed or generated scenes. However, existing video generation methods lack fine-grained controllability and editability, often requiring repeated sampling without guaranteeing satisfactory results. We introduce CodeVFX, a novel framework that unifies fine-grained control and multi-round editing of visual effects through programmable proxies. Our key insight is to encode an effect's timing, placement, and appearance in an executable program that both guides diffusion rendering and preserves creative decisions across revisions. To teach the renderer to translate simplified animations into detailed effects, we reconstruct executable Three.js scenes from finished VFX shots and pair their rendered RGB proxies with the original videos. We use the resulting VFXProxy40K dataset of approximately 40K temporally aligned pairs to adapt MiniMax-H3 to follow proxy dynamics while synthesizing fine visual detail. For new shots, a coding agent programs the effect from a first frame and a text instruction. To help the agent encode cues that the renderer can reliably reproduce, we introduce Inference Harness Evolution. It uses feedback from a small set of rendered development shots to refine the agent's reusable programming guidelines once before inference. The rendered proxy serves as both a preview for the artist and a visual condition for diffusion rendering. Artists can iteratively refine the generated shot through natural language feedback. At each round, the agent modifies the parts of the existing program that govern the requested change and updates the prompt to preserve earlier requirements that still apply. The revised proxy and prompt then guide the next rendering of the shot.",
>   "文本2": "Code2Pref: Visual Code as an Interface for Constructing Multimodal Preference\n\nReward models are essential for evaluating and aligning visual generative models, and their reliability is largely determined by the preference data used to train them. Human preference datasets are costly to collect and typically rely on post-hoc comparisons of sampled images, which provide limited supervision on specific failure modes. Meanwhile, recent methods that extract rubrics or synthesize negatives through natural language offer no direct check in the visual space. To address these limitations, we introduce Code2Pref, which uses visual code as an interface for constructing multimodal preference data. Building on SVG programs that render directly into images while exposing visual attributes as editable structure, Code2Pref derives executable constraints from a prompt, generates preference pairs through controlled edits of a program or constraint-based ranking of independent samples, and screens the pairs through code and visual checks. The code-level differences further supervise the reward model's reasoning during training. Experiments show that code-constructed preferences transfer to general visual domains: (1) as an evaluator, Code2Pref improves the overall accuracy of two VLM backbones across five preference benchmarks, outperforming counterparts trained on human preference data and matching or surpassing leading open-source generative reward models; and (2) as an RL reward, it consistently improves a diffusion model in text-to-image generation.",
>   "query": "CodeVFX与Code2Pref在把可执行程序表示用于生成流程时所服务的目标上有何不同？",
>   "answer": "CodeVFX把特效时序、位置和外观编码为可执行Three.js程序，以渲染代理指导扩散生成并在多轮编辑中保留既有创作决定，目标是可控且可编辑的视觉特效生成；Code2Pref则利用可编辑的SVG程序从提示推导约束，通过受控编辑或约束排序生成并筛选偏好对，为奖励模型提供训练信号，目标是构造多模态偏好数据。",
>   "quote1": "encode an effect's timing, placement, and appearance in an executable program",
>   "quote2": "generates preference pairs through controlled edits of a program"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R28C001",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "Query为单一自然问句，要求综合两篇论文关于低数据视觉学习中模型自由度约束必要性的不同证据；回答需两篇内容，query未泄漏答案，两文存在真实可比较关系，两条quote均逐字来自对应文本并支撑回答。"
  },
  {
    "pid": "P2R28C003",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "Query询问固定搜索预算下两个系统所处理不确定性来源的差异，需两篇共同回答；问题未泄漏答案，两文均涉及固定搜索预算下的不确定性，quote逐字对应并支撑用户意图歧义与答案翻转风险的区别。"
  },
  {
    "pid": "P2R28C006",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "Query为单一自然问句，比较两类系统限制代理行动范围的控制机制，回答必须涵盖两篇；未泄漏答案，两文确有代理行为边界与安全控制的可比较关系，两条quote均逐字来自文本并支撑回答。"
  },
  {
    "pid": "P2R28C008",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "Query询问两种广告图像生成方法利用点击表现信号的差异，需两篇共同回答；问题未泄漏具体答案，两文存在真实可比较关系，quote1和quote2逐字对应并支撑直接CTR反馈与CTR排序转奖励的对比。"
  },
  {
    "pid": "P2R28C009",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "Query比较CodeVFX与Code2Pref将可执行程序表示用于生成流程时的目标差异，需综合两篇；未泄漏答案，两文确有程序化表示与视觉生成的可比较关系，两条quote均逐字来自对应文本并支撑各自目标。"
  }
]
