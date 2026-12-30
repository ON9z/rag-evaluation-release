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
> ===== AR323 =====
> [文本1]
> TULUN: Transparent and Adaptable Low-resource Machine Translation
> [文本2]
> g stage alone, and cross-stage methods often align with a downstream-derived score, leaving joint optimization of fusion modules across cascaded stages largely unexplored.
> We propose UniRec, a Unified Cross-stage Recommendation Fusion model. First, the two fusion agents partially share input embeddings in a single computation graph, allowing gradients from either stage to propagate through the shared representations. Second, a dual-axis preference alignment objective coordinates the two stages:
> 
> ===== AR324 =====
> [文本1]
> FinTMMBench: Benchmarking Temporal-Aware Multi-Modal RAG in Finance
> [文本2]
> document-level data, which we curate and introduce as DocBlocks. Our approach supports multiple translation paradigms, including direct document-to-document and chunk-level translation, by integrating instructions both with and without surrounding context. This enables models to better capture cross-sentence dependencies while maintaining strong sentence-level translation performance. Experimental results show that incorporating multiple translation paradigms improves document-level translation
> 
> ===== AR325 =====
> [文本1]
> SCOPE: A Self-supervised Framework for Improving Faithfulness in Conditional Text Generation
> [文本2]
> ies. These baselines are integrated into popular retrieval and reranking toolkits Anserini, Pyserini, and RankLLM, with two-click reproducibility that makes them easy to build upon and convenient for further development. While attempting to reproduce the results reported in the original BRIGHT paper, we find that the provided BM25 scores differ notably from those that we obtain using Anserini and Pyserini. We discover that this difference is due to BRIGHT's implementation of BM25, which applies
> 
> ===== AR326 =====
> [文本1]
> size of the articles results in a task suitable for evaluating models' abilities to utilize large text contexts in answering questions. Furthermore, the data was collected directly in each language variety, without the use of translation, in order to avoid issues of cultural relevance. We present performance of two baseline models, and release our code and data to facilitate further improvement by the research community.
> [文本2]
> Multimodal large language models (MLLMs) have gained significant attention due to their impressive ability to integrate vision and language modalities. Recent advancements in MLLMs have primarily focused on improving performance through high-quality datasets, novel architectures, and optimized training strategies. However, in this paper, we identify a previously overlooked issue, language prior conflict, a mismatch between the inherent language priors of large language models (LLMs) and the lang
> 
> ===== AR327 =====
> [文本1]
> This study provides the first comprehensive assessment of consistency and reproducibility in Large Language Model (LLM) outputs in finance and accounting research. We evaluate how consistently LLMs produce outputs given identical inputs through extensive experimentation with 50 independent runs across five common tasks: classification, sentiment analysis, summarization, text generation, and prediction. Using three OpenAI models (GPT-3.5-turbo, GPT-4o-mini, and GPT-4o), we generate over 3.4 milli
> [文本2]
> Enhancing Dialogue Systems with Discourse-Level Understanding Using Deep Canonical Correlation Analysis
> 
> ===== AR328 =====
> [文本1]
> Mixed-Precision Conjugate Gradient Solvers with RL-Driven Precision Tuning
> [文本2]
> Retrieving known items from vague descriptions, Tip-of-the-Tongue (ToT) retrieval, remains a significant challenge. We propose using a single call to a generic 8B-parameter LLM for query reformulation, bridging the gap between ill-formed ToT queries and specific information needs. This method is particularly effective where standard Pseudo-Relevance Feedback fails due to poor initial recall. Crucially, our LLM is not fine-tuned for ToT or specific domains, demonstrating that gains stem from our
> 
> ===== AR329 =====
> [文本1]
> s and 234 translation directions. During development, we identify a previously overlooked phenomenon of \textbf{directional degeneration}, where symmetric multi-way fine-tuning data overemphasize reverse directions (X $\to$ En/Zh), leading to excessive many-to-one mappings and degraded translation quality. We propose \textbf{Strategic Downsampling}, a simple yet effective method to mitigate this degeneration. In addition, we design \textbf{Parallel Multilingual Prompting (PMP)}, which leverages
> [文本2]
> s search space. Late interaction mechanism over visual language models has shown state of the art performance in retrieval-based vision augmented Q&A tasks. There are yet few challenges using it for RAG based multi-modal Q&A. Firstly, many popular and widely adopted vector databases do not support native multi-vector retrieval. Secondly, late interaction requires computation which inflates space footprint and can hinder enterprise adoption. Lastly, the current state of late interaction mechanism
> 
> ===== AR330 =====
> [文本1]
> The Law in Force, Not Yet Online: A Staged Evaluation of German Legislative Consolidation
> [文本2]
> Logical Consistency is Vital: Neural-Symbolic Information Retrieval for Negative-Constraint Queries
> 
> ===== AR331 =====
> [文本1]
> Revisiting NLI: Towards Cost-Effective and Human-Aligned Metrics for Evaluating LLMs in Question Answering
> [文本2]
> Transfer reinforcement learning aims to derive a near-optimal policy for a target environment with limited data by leveraging abundant data from related source domains. However, it faces two key challenges: the lack of performance guarantees for the transferred policy, which can lead to undesired actions, and the risk of negative transfer when multiple source domains are involved. We propose a novel framework based on the pessimism principle, which constructs and optimizes a conservative estimat
> 
> ===== AR332 =====
> [文本1]
> While there has been a lot of research recently on robots in household environments, at the present time, most robots in existence can be found on shop floors, and most interactions between humans and robots happen there. ``Collaborative robots'' (cobots) designed to work alongside humans on assembly lines traditionally require expert programming, limiting ability to make changes, or manual guidance, limiting expressivity of the resulting programs. To address these limitations, we explore using
> [文本2]
> study also moderates the relative impact of various time encoding on GCN performance.
> 
> ===== AR333 =====
> [文本1]
> odel reusability. We further examine the challenges of evaluating faithfulness, utility, and safety across multilingual and multimodal scenarios, highlighting the emergence of domain-specific benchmarks in healthcare, legal, and financial applications. Finally, we discuss promising directions for automated data generation, adaptive optimization, and robust evaluation frameworks, arguing that a closer integration of data, algorithms, and human feedback is essential for advancing instruction-tuned
> [文本2]
> gions, state-owned enterprises, and larger firms are more responsive in short-term allocation, whereas eastern regions, non-state-owned enterprises, and small and medium-sized enterprises benefit more in long-term allocation. Our findings provide micro-level evidence and mechanistic insights into how digital transformation reshapes corporate financial decision-making, offering important implications for both policymakers and firms.
> 
> ===== AR334 =====
> [文本1]
> re fully open sourced for community use.
> [文本2]
> xt clinical summarization and prediction. We examine their ability to synthesize structured and unstructured Electronic Health Records (EHR) data while reasoning over temporal coherence, by re-engineering existing tasks, including discharge summarization and diagnosis prediction from two publicly available EHR datasets. Our results indicate that long context windows improve input integration but do not consistently enhance clinical reasoning, and LLMs are still struggling with temporal progressi
> 
> ===== AR335 =====
> [文本1]
> Retrieval-Augmented Generation (RAG) augments Large Language Models (LLMs) with external knowledge to improve factuality. However, existing RAG systems frequently underutilize the retrieved documents, failing to extract and integrate the key clues needed to support faithful and interpretable reasoning, especially in cases where relevant evidence is implicit, scattered, or obscured by noise. To address this issue, we propose ClueAnchor, a novel framework for enhancing RAG via clue-anchored reason
> [文本2]
> Evaluation plays a crucial role in the advancement of information retrieval (IR) models. However, current benchmarks, which are based on predefined domains and human-labeled data, face limitations in addressing evaluation needs for emerging domains both cost-effectively and efficiently. To address this challenge, we propose the Automated Heterogeneous Information Retrieval Benchmark (AIR-Bench). AIR-Bench is distinguished by three key features: 1) Automated. The testing data in AIR-Bench is auto
> 
> ===== AR336 =====
> [文本1]
> Due to their architecture and vast pre-training data, large language models (LLMs) demonstrate strong text classification performance. However, LLM output - here, the category assigned to a text - depends heavily on the wording of the prompt. While literature on prompt engineering is expanding, few studies focus on classification tasks, and even fewer address domains like psychology, where constructs have precise, theory-driven definitions that may not be well represented in pre-training data. W
> [文本2]
> W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "一个名为TULUN的低资源机器翻译方案强调哪些特性，而UniRec通过怎样的输入嵌入共享来打通两阶段梯度？",
    "answer": "TULUN定位为透明且可适应的低资源机器翻译方案；UniRec的两个融合代理在单一计算图中部分共享输入嵌入，使任一阶段的梯度都能经共享表示传播。",
    "quote1": "TULUN: Transparent and Adaptable Low-resource Machine Translation",
    "quote2": "First, the two fusion agents partially share input embeddings in a single computation graph"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "面向金融时序感知多模态RAG的FinTMMBench属于哪类评测工作，而文档级翻译数据DocBlocks支持哪两种翻译范式？",
    "answer": "FinTMMBench是金融领域时序感知多模态RAG的基准；DocBlocks支持文档到文档的直接翻译和分块级翻译。",
    "quote1": "FinTMMBench: Benchmarking Temporal-Aware Multi-Modal RAG in Finance",
    "quote2": "supports multiple translation paradigms, including direct document-to-document and chunk-level translation"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "自监督框架SCOPE旨在提升哪类文本生成的什么性质，而复现BRIGHT时观察到的BM25得分差异被归因于什么？",
    "answer": "SCOPE用于提升条件文本生成的忠实性；BRIGHT的BM25得分差异被归因于BRIGHT自己对BM25的实现。",
    "quote1": "SCOPE: A Self-supervised Framework for Improving Faithfulness in Conditional Text Generation",
    "quote2": "this difference is due to BRIGHT's implementation of BM25"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "一个直接在各类语言变体中采集、避免文化相关性问题的问答任务主要考察模型哪方面能力，而多模态大模型研究把大模型固有语言先验与另一语言因素之间的不匹配称为什么此前被忽视的问题？",
    "answer": "该问答任务利用较大的文章规模来考察模型在回答问题时利用长文本上下文的能力；上述不匹配被称为语言先验冲突。",
    "quote1": "the data was collected directly in each language variety, without the use of translation, in order to avoid issues of cultural relevance.",
    "quote2": "a previously overlooked issue, language prior conflict, a mismatch between the inherent language priors of large language models (LLMs)"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "在金融和会计领域首次全面评估LLM输出一致性与可复现性时，研究采用了多少次独立运行并覆盖哪五类任务，而改进对话系统的研究在标题中提出用何种方法实现话语层理解？",
    "answer": "该评估进行了50次独立运行，覆盖分类、情感分析、摘要、文本生成和预测五类任务；对话系统研究提出使用深度典型相关分析实现话语层理解。",
    "quote1": "through extensive experimentation with 50 independent runs across five common tasks: classification, sentiment analysis, summarization",
    "quote2": "Enhancing Dialogue Systems with Discourse-Level Understanding Using Deep Canonical Correlation Analysis"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "混合精度共轭梯度求解器研究用强化学习调节什么，而面向ToT检索的方法为何能借助一次通用8B模型调用弥补初始召回不足？",
    "answer": "前者用强化学习驱动精度调节；后者通过一次通用8B模型调用改写查询，在模糊的ToT查询与具体信息需求之间建立联系，因此在标准伪相关反馈因初始召回差而失效时仍有效。",
    "quote1": "Mixed-Precision Conjugate Gradient Solvers with RL-Driven Precision Tuning",
    "quote2": "using a single call to a generic 8B-parameter LLM for query reformulation, bridging the gap between ill-formed ToT queries"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "在多语翻译训练里被称作定向退化的现象有什么成因和后果，而多模态RAG采用晚交互机制时除向量数据库支持不足外，还因什么计算开销影响企业采用？",
    "answer": "定向退化源于对称多向微调数据过度强调X到英语或中文等反向方向，造成过多多对一映射并降低翻译质量；晚交互机制的计算会膨胀空间占用，从而妨碍企业采用。",
    "quote1": "phenomenon of \\textbf{directional degeneration}, where symmetric multi-way fine-tuning data overemphasize reverse directions",
    "quote2": "Secondly, late interaction requires computation which inflates space footprint and can hinder enterprise adoption."
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "对德国立法汇编整合进行分阶段评估的研究关注什么，而强调逻辑一致性的神经符号信息检索研究面向哪类查询？",
    "answer": "前者对德国立法汇编的整合进行分阶段评估；后者面向带负约束的查询。",
    "quote1": "The Law in Force, Not Yet Online: A Staged Evaluation of German Legislative Consolidation",
    "quote2": "Logical Consistency is Vital: Neural-Symbolic Information Retrieval for Negative-Constraint Queries"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "重访NLI以评估大模型问答的研究想提供哪类指标，而采用悲观原则的迁移强化学习框架希望处理哪两项挑战？",
    "answer": "该研究追求成本更低且与人类对齐的大模型问答评估指标；迁移强化学习框架针对迁移策略缺乏性能保证及其可能导致不当动作，以及多源域情形下的负迁移风险。",
    "quote1": "Revisiting NLI: Towards Cost-Effective and Human-Aligned Metrics for Evaluating LLMs in Question Answering",
    "quote2": "we propose a novel framework based on the pessimism principle, which constructs and optimizes a conservative estimat"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "协作机器人传统上依赖专家编程或人工示教时各自限制了什么，而相关GCN性能研究还指出不同时间编码的相对影响受什么调节？",
    "answer": "专家编程限制作出改变的能力，人工示教限制所得程序的可表达性；该研究还调节各种时间编码对GCN性能的相对影响。",
    "quote1": "expert programming, limiting ability to make changes, or manual guidance, limiting expressivity",
    "quote2": "study also moderates the relative impact of various time encoding on GCN performance."
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "相关评估综述指出医疗、法律和金融等应用出现了哪类基准，而数字化转型影响企业财务决策的微观证据中，哪些区域、所有制和规模的企业在长期资金配置上受益更多？",
    "answer": "这些应用领域正在出现领域专用基准；在长期资金配置中，东部地区企业、非国有企业和中小企业受益更多。",
    "quote1": "highlighting the emergence of domain-specific benchmarks in healthcare, legal, and financial applications.",
    "quote2": "eastern regions, non-state-owned enterprises, and small and medium-sized enterprises benefit more in long-term allocation."
  },
  {
    "pid": "B012",
    "usable": false,
    "reason": "其中一段只有“re fully open sourced for community use.”这一缺少主语的残句，无法确定被完全开源的对象；另一段讨论电子健康记录总结与预测，两者也不存在可自然整合的共同事实，因此无法写出同时依赖两段具体事实的自包含可核验问题。"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "为应对RAG没有充分利用检索文档的问题，ClueAnchor通过什么思路增强推理，而AIR-Bench区别于既有基准的首要特征是什么？",
    "answer": "ClueAnchor通过线索锚定推理增强RAG；AIR-Bench的首要区别特征是自动化。",
    "quote1": "we propose ClueAnchor, a novel framework for enhancing RAG via clue-anchored reason",
    "quote2": "To address this challenge, we propose the Automated Heterogeneous Information Retrieval Benchmark (AIR-Bench)."
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "研究指出大模型分类结果会高度依赖什么，并特别提到心理学构念的哪类定义可能未被预训练数据充分表示，而W-RAG在开放域问答的RAG中采用何种监督方式做稠密检索？",
    "answer": "大模型给出的类别高度依赖提示措辞；心理学构念具有精确且由理论驱动的定义，可能未被预训练数据充分表示；W-RAG采用弱监督方式进行稠密检索。",
    "quote1": "LLM output - here, the category assigned to a text - depends heavily on the wording of the prompt.",
    "quote2": "W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering"
  }
]
