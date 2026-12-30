# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。
> 
> 规则：
> 1) 只依据给出的文本，不引入外部知识。
> 2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
> 3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
> 4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
> 5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
> 6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
> 7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
> {"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}
> 
> 
> 下面是本批源文本：
> 
> ===== AR155 =====
> [文本1]
> Killing Two Birds with One Stone: Unifying Retrieval and Ranking with a Single Generative Recommendation Model
> [文本2]
> Online medical forums have long served as vital platforms where patients seek professional healthcare advice, generating vast amounts of valuable knowledge. However, the informal nature and linguistic complexity of forum interactions pose significant challenges for automated question answering systems, especially when dealing with non-English languages. We present two comprehensive Italian medical benchmarks: \textbf{IMB-QA}, containing 782,644 patient-doctor conversations from 77 medical catego
> 
> ===== AR156 =====
> [文本1]
> We examine how textual features in earnings press releases predict stock returns on earnings announcement days. Using over 138,000 press releases from 2005 to 2023, we compare traditional bag-of-words and BERT-based embeddings. We find that press release content (soft information) is as informative as earnings surprise (hard information), with FinBERT yielding the highest predictive power. Combining models enhances explanatory strength and interpretability of the content of press releases. Stock
> [文本2]
> of LLMs in IR evaluation.
> 
> ===== AR157 =====
> [文本1]
> rained reasoning points, where hidden representations are misaligned with target item embeddings, leading to suboptimal reasoning trajectories.
> Inspired by cognitive neuroscience, which suggests that human multi-step reasoning is guided by intuition as a latent prior, we propose \emph{IntuRec}, a two-stage framework that anchors latent reasoning with \emph{recommendation intuition}. In the extraction stage, the LLM-based recommender generates a top- candidate set based on users' histories as the
> [文本2]
> Large Language Models (LLMs) hold significant potential for advancing fact-checking by leveraging their capabilities in reasoning, evidence retrieval, and explanation generation. However, existing benchmarks fail to comprehensively evaluate LLMs and Multimodal Large Language Models (MLLMs) in realistic misinformation scenarios. To bridge this gap, we introduce RealFactBench, a comprehensive benchmark designed to assess the fact-checking capabilities of LLMs and MLLMs across diverse real-world ta
> 
> ===== AR158 =====
> [文本1]
> ce, limiting expressivity of the resulting programs. To address these limitations, we explore using Large Language Models (LLMs), and in particular, their abilities of doing in-context learning, for conversational code generation. As a first step, we define RATS, the ``Repetitive Assembly Task'', a 2D building task designed to lay the foundation for simulating industry assembly scenarios. In this task, a `programmer' instructs a cobot, using natural language, on how a certain assembly is to be b
> [文本2]
> UniRec: Cross-stage Multi-Task Fusion with Preference Alignment for Cascaded Recommender Systems
> 
> ===== AR159 =====
> [文本1]
> h runs use exactly 1,024 thinking tokens, looping beats matched single-pass models by 4.8 percentage points on 9B and 4.7 on 27B. With a 65K generation budget, our 27B model scores 88.3% across math,... and code, up from 86.0% for the pretrained model, with 50% fewer thinking tokens on average. On 9B, keeping separate recurrent states but sharing one attention cache preserves 91% of the second-pass gain at equal thinking length, with no retraining and no extra attention KV memory per token
> [文本2]
> t. We focus on fMRI responses recorded while participants read concept words in the context of either a full sentence or a picture. Our results reveal that VLM representations correlate more strongly than those by language-only models with activations in brain areas functionally related to language processing. Additionally, we find that transformer-based vision-language encoders -- e.g., LXMERT and VisualBERT -- yield more brain-aligned representations than generative VLMs, whose autoregressive
> 
> ===== AR160 =====
> [文本1]
> Pipelined Decoder for Efficient Context-Aware Text Generation
> [文本2]
> mpute, but their development is not guaranteed, making reward shaping crucial for stabilizing CoT length growth; (3) Scaling verifiable reward signals is critical for RL. We find that leveraging noisy, web-extracted solutions with filtering mechanisms shows strong potential, particularly for out-of-distribution (OOD) tasks such as STEM reasoning; and (4) Core abilities like error correction are inherently present in base models, but incentivizing these skills effectively for complex tasks via RL
> 
> ===== AR161 =====
> [文本1]
> Coding agents are extending code generation beyond software development into media production, interactive world building, and physical control. Across these settings, generated code specifies how a result is produced by defining which operations domain tools perform, in what order, and under what conditions. We argue that these developments can be understood within a common production paradigm, Coding2Anything, in which code serves as an interface for generation and control. We review represent
> [文本2]
> ucing performance. We also show that models can be steered to be more or less risk-averse, optimistic, or pessimistic, which allows researchers to correct or simulate biases. The method is transparent, lightweight, and replicable for empirical research in the social sciences.
> 
> ===== AR162 =====
> [文本1]
> y association, adaptive selection, and retrieval. MemGAS is based on multi-granularity memory units and employs Gaussian Mixture Models to cluster and associate new memories with historical ones. An entropy-based router adaptively selects optimal granularity by evaluating query relevance distributions and balancing information completeness and noise. Retrieved memories are further refined via LLM-based filtering. Experiments on four long-term memory benchmarks demonstrate that MemGAS outperforms
> [文本2]
> ero association with response latency (correlation rEL approximately equal to 0). These findings demonstrate that moral coherence and linguistic safety tend to emerge as stable and interpretable characteristics of model behavior rather than short-term fluctuations. Furthermore, by reframing ethical evaluation as a dynamic, model-agnostic form of moral introspection, MoCoP offers a reproducible foundation for scalable, continuous auditing and advances the study of computational morality in autono
> 
> ===== AR163 =====
> [文本1]
> dress this limitation by proposing Adversarial Preference-based Policy Optimization (APPO), a computationally efficient algorithm for offline PbRL that guarantees sample complexity bounds without relying on explicit confidence sets. By framing PbRL as a two-player game between a policy and a model, our approach enforces conservatism in a tractable manner. Using standard assumptions on function approximation and bounded trajectory concentrability, we derive a sample complexity bound. To our knowl
> [文本2]
> Interpersonal Memory Matters: A New Task for Proactive Dialogue Utilizing Conversational History
> 
> ===== AR164 =====
> [文本1]
> can help predict future answer changes. Together, these results establish stationary accuracy as a principled robustness metric for interactive settings and expose the fragility of models under repeated questioning. Addressing this instability will be essential for deploying LLMs in high-stakes and interactive settings where consistent reasoning is as important as initial accuracy.
> [文本2]
> ootprint and can hinder enterprise adoption. Lastly, the current state of late interaction mechanism does not leverage the approximate neighbor search indexing methods for large speed ups in retrieval process. This paper explores a pragmatic approach to make vision retrieval process scalable and efficient without compromising on performance quality. We propose multi-step custom implementation utilizing widely adopted hybrid search (metadata & embedding) and state of the art late interaction re-r
> 
> ===== AR165 =====
> [文本1]
> itself significantly enhances translation quality by exploring semantically consistent candidates through iterative translations, providing a robust foundation for the framework's succuss.
> [文本2]
> Optimistic Exploration for Risk-Averse Constrained Reinforcement Learning
> 
> ===== AR166 =====
> [文本1]
> on textual questions and below 30% on visual questions. LLM-based evaluation metrics show strong correlation with human judgment, while traditional string-overlap metrics perform surprisingly well due to the prevalence of named entities in answers.
> [文本2]
> Climate Finance Bench
> 
> ===== AR167 =====
> [文本1]
> How Expressive are Knowledge Graph Foundation Models?
> [文本2]
> te that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in reasoning tasks. The code is publicly available at this https URL.
> 
> ===== AR168 =====
> [文本1]
> decision-making process under uncertainty. The doctor agent continuously optimizes its questioning strategy within the RL framework through multi-turn interactions with the patient agent, dynamically adjusting its information-gathering path based on comprehensive rewards from the Consultation Evaluator. This RL fine-tuning mechanism enables LLMs to autonomously develop interaction strategies aligned with clinical reasoning logic, rather than superficially imitating patterns in existing dialogue
> [文本2]
> ting communication costs in direct proportion to both the communication frequency and the reduction in parameters, (3) enhance transformer body plasticity and generalization, improving both average perplexity (up to 20%) and downstream task performance, and (4) enable training with custom optimized vocabularies per data source. We demonstrate DEPT's potential via the first vocabulary-agnostic federated pre-training of billion-scale models, reducing communication costs by orders of magnitude and

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "有项研究提出用单一生成式推荐模型统一检索与排序，它的标题核心表述是什么？另有一个意大利医疗基准IMB-QA，它收录了多少段医患对话、来自多少个医学类别？",
    "answer": "核心表述是以单一生成式推荐模型统一检索与排序；IMB-QA收录782,644段医患对话，来自77个医学类别。",
    "quote1": "Killing Two Birds with One Stone: Unifying Retrieval and Ranking with a Single Generative Recommendation Model",
    "quote2": "Italian medical benchmarks: \\textbf{IMB-QA}, containing 782,644 patient-doctor conversations"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "在收益公告日股票回报预测中，使用哪种嵌入模型时预测力最高，且公告正文的软信息与哪类硬信息的信息量相当？在信息检索评估的语境里，大型语言模型是在哪个环节被讨论的？",
    "answer": "FinBERT的预测力最高；公告正文的软信息与盈余意外这类硬信息相当。大型语言模型是在信息检索评估环节被讨论的。",
    "quote1": "with FinBERT yielding the highest predictive power. Combining models enhances explanatory strength",
    "quote2": "of LLMs in IR evaluation."
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "IntuRec在提取阶段让基于LLM的推荐器依据用户历史生成什么，作为推荐直觉的锚点？RealFactBench主要用来评估哪两类模型的事实核查能力？",
    "answer": "IntuRec在提取阶段生成top-候选集合；RealFactBench用于评估LLMs和MLLMs的事实核查能力。",
    "quote1": "In the extraction stage, the LLM-based recommender generates a top- candidate set based on users' histories as the",
    "quote2": "RealFactBench, a comprehensive benchmark designed to assess the fact-checking capabilities of LLMs and MLLMs"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "在RATS这一用于模拟工业装配场景的二维搭建任务中，程序员如何向协作机器人说明某次装配应怎样构建？UniRec面向级联推荐系统，其标题所说的核心方法是跨阶段的什么融合，并配合什么对齐？",
    "answer": "程序员用自然语言指导协作机器人；UniRec采用跨阶段多任务融合，并配合偏好对齐。",
    "quote1": "RATS, the ``Repetitive Assembly Task'', a 2D building task designed to lay the foundation for simulating industry assembly scenarios.",
    "quote2": "UniRec: Cross-stage Multi-Task Fusion with Preference Alignment for Cascaded Recommender Systems"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "当每次运行恰好使用1,024个思考token时，循环方法在9B和27B模型上分别比匹配的单遍模型领先多少百分点？在fMRI概念词阅读实验中，哪类视觉语言编码器比生成式视觉语言模型产生更贴近大脑的表示，请举出两个例子。",
    "answer": "分别领先4.8和4.7个百分点；基于Transformer的视觉语言编码器更贴近大脑，例如LXMERT和VisualBERT。",
    "quote1": "looping beats matched single-pass models by 4.8 percentage points on 9B and 4.7 on 27B.",
    "quote2": "transformer-based vision-language encoders -- e.g., LXMERT and VisualBERT -- yield more brain-aligned representations"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "Pipelined Decoder旨在提高哪类文本生成的效率？在关于CoT长度增长的发现中，什么对稳定这种增长至关重要，而扩展哪类奖励信号对强化学习很关键？",
    "answer": "Pipelined Decoder面向高效的上下文感知文本生成；奖励塑造对稳定CoT长度增长至关重要，扩展可验证奖励信号对强化学习很关键。",
    "quote1": "Pipelined Decoder for Efficient Context-Aware Text Generation",
    "quote2": "making reward shaping crucial for stabilizing CoT length growth; (3) Scaling verifiable reward signals is critical for RL."
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "Coding2Anything把代码视为生成与控制接口时，代码通过规定哪些操作要素来指定结果的产生方式？另有方法能把模型调得更厌恶风险或更乐观、更悲观，从而帮助研究者对偏差做哪两件事？",
    "answer": "代码规定领域工具执行哪些操作、以什么顺序执行以及在什么条件下执行；该方法可帮助研究者纠正或模拟偏差。",
    "quote1": "generated code specifies how a result is produced by defining which operations domain tools perform, in what order, and under what conditions.",
    "quote2": "models can be steered to be more or less risk-averse, optimistic, or pessimistic, which allows researchers to correct or simulate biases."
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "MemGAS的熵路由器在自适应选择最优粒度时，评估什么分布并权衡哪两个方面？MoCoP把伦理评价重构为哪种形式，以支持可扩展、连续的审计？",
    "answer": "它评估查询相关性分布，并权衡信息完整性与噪声；MoCoP把伦理评价重构为动态、与模型无关的道德内省形式。",
    "quote1": "adaptively selects optimal granularity by evaluating query relevance distributions and balancing information completeness and noise.",
    "quote2": "reframing ethical evaluation as a dynamic, model-agnostic form of moral introspection"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "APPO为离线PbRL提供什么理论保证而不依赖显式置信集，并且把该问题构造成哪两方之间的双人博弈？被称为“Interpersonal Memory Matters”的主动对话新任务强调什么因素，并利用哪类历史？",
    "answer": "APPO保证样本复杂度界且不依赖显式置信集，并把问题构造成策略与模型之间的双人博弈；该主动对话任务强调人际记忆，并利用会话历史。",
    "quote1": "a computationally efficient algorithm for offline PbRL that guarantees sample complexity bounds",
    "quote2": "Interpersonal Memory Matters: A New Task for Proactive Dialogue Utilizing Conversational History"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "在交互式重复提问中，什么指标被提出作为有原则的鲁棒性度量，并揭示了模型怎样的脆弱性？面向视觉检索的可扩展方案采用哪两类混合搜索，以便在不牺牲什么的情况下提升效率？",
    "answer": "平稳准确率被提出作为有原则的鲁棒性度量，并揭示模型在反复提问下表现脆弱；该方案采用元数据和嵌入两类混合搜索，在不牺牲性能质量的情况下提升效率。",
    "quote1": "stationary accuracy as a principled robustness metric for interactive settings",
    "quote2": "widely adopted hybrid search (metadata & embedding)"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "某框架通过迭代翻译探索语义一致的候选，显著改善了哪项指标并为框架成功打下怎样的基础？针对风险规避的约束强化学习，标题所提出的探索方式是什么？",
    "answer": "它显著提升翻译质量，并为框架成功提供稳健基础；所提出的方式是乐观探索。",
    "quote1": "significantly enhances translation quality by exploring semantically consistent candidates through iterative translations",
    "quote2": "Optimistic Exploration for Risk-Averse Constrained Reinforcement Learning"
  },
  {
    "pid": "B012",
    "usable": false,
    "reason": "可用于该条引用的文本仅有“Climate Finance Bench”，去除空白后为19个Unicode字符，低于quote2要求的20字符下限，无法生成合规引用。"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "关于知识图谱基础模型的研究追问它们具有多高的什么性质？SQuARE通过系统性分解查询，明显超过哪两类既有方法，并推进了LLM在哪类任务上的能力？",
    "answer": "该研究追问知识图谱基础模型的表现力；SQuARE超过传统CoT提示和现有的改写再回答方法，并提升LLM的推理任务能力。",
    "quote1": "How Expressive are Knowledge Graph Foundation Models?",
    "quote2": "SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods."
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "医生代理在多轮互动中依据咨询评估器的综合奖励动态调整什么，并通过RL微调让LLM自主形成与临床推理逻辑一致的什么，而不是表面模仿现有对话模式？DEPT通过首个面向十亿规模模型的哪类预训练，将通信成本降低多个数量级？",
    "answer": "医生代理动态调整信息收集路径，并让LLM形成与临床推理逻辑一致的交互策略；DEPT采用首个词汇表无关的联邦预训练，将通信成本降低多个数量级。",
    "quote1": "continuously optimizes its questioning strategy within the RL framework through multi-turn interactions with the patient agent",
    "quote2": "We demonstrate DEPT's potential via the first vocabulary-agnostic federated pre-training of billion-scale models"
  }
]
