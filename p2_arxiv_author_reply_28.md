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
> ===== AR379 =====
> [文本1]
> Demystifying Long Chain-of-Thought Reasoning in LLMs
> [文本2]
> strong monolingual OCR ability while learning to translate text across languages. Comprehensive experiments demonstrate the proposed SSR learning helps mitigate catastrophic forgetting, improving the generalization ability of MLLMs on both OCR and DIMT tasks.
> 
> ===== AR380 =====
> [文本1]
> The evolution of conversational agents has been driven by the need for more contextually aware systems that can effectively manage dialogue over extended interactions. To address the limitations of existing models in capturing and utilizing long-term conversational history, we propose a novel framework that integrates Deep Canonical Correlation Analysis (DCCA) for discourse-level understanding. This framework learns discourse tokens to capture relationships between utterances and their surroundi
> [文本2]
> Contrastive learning has gained significant attention in short text clustering, yet it has an inherent drawback of mistakenly identifying samples from the same category as negatives and then separating them in the feature space (false negative separation), which hinders the generation of superior representations. To generate more discriminative representations for efficient clustering, we propose a novel short text clustering method, called Discriminative Representation learning via \textbf{A}tt
> 
> ===== AR381 =====
> [文本1]
> ollaboration. CoR generates multiple potential answers via different reasoning paradigms and synthesizes them into a coherent final solution. We propose a Progressive Paradigm Training (PPT) strategy for models to progressively master these paradigms, leading to CoR-Math-7B. Experimental results demonstrate that CoR-Math-7B significantly outperforms current SOTA models, achieving up to a 41.0% absolute improvement over GPT-4o in theorem proving and a 15.0% improvement over RL-based methods on th
> [文本2]
> Modeling and Predicting Multi-Turn Answer Instability in Large Language Models
> 
> ===== AR382 =====
> [文本1]
> ns. Although gene expression data can provide valuable insights, challenges arise because the number of patients in expression datasets is usually limited, and the data from different datasets with different gene expressions cannot be easily combined. This work proposes a novel methodology to address these challenges by integrating multiple gene expression datasets and domain-specific knowledge using knowledge graphs, a unique tool for biomedical data integration. Then, vector representations ar
> [文本2]
> otional understanding and responsiveness, and precise information conveyance, all within inherently noisy and ambiguous conversational environments. In this work, we investigate architectural, representational, optimisational as well as emotional considerations of ToD systems. We set up systems covering these design considerations with a challenging evaluation environment composed of a natural-language user simulator coupled with an imperfect natural language understanding module. We propose \te
> 
> ===== AR383 =====
> [文本1]
> ile ensuring stability through double-precision scalar computations and residual computing. In practice, the algorithm is trained on a set of data and subsequently performs inference for precision selection on out-of-sample data, without requiring re-analysis or retraining for new datasets. This enables the method to adapt seamlessly to new problem instances without the computational overhead of recalibration. Our results demonstrate the effectiveness of RL in enhancing solver's performance, mar
> [文本2]
> t under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whether this regime matches tuned monolithic pretraining.
> In a common-protocol 9-layer study on a frozen Unicode substrate, the constructive frozen-Unicode model uses 105.0M active trainable parameters, compared with 180.5M for the interface-matched monolithic frozen baseline and 247.6M for the fully trainable monolithic baseline. We then consider an extreme fixed interface: each token is represented on
> 
> ===== AR384 =====
> [文本1]
> further improve the LLM's utilization of internal knowledge with pruned corpus. Experimental results show that Zero-RAG prunes the Wikipedia corpus by 30\% and accelerates the retrieval stage by 22\%, without compromising RAG's performance.
> [文本2]
> ress this, we propose a more robust retrieval evaluation protocol designed to reduce score variation. It consists of: (1) High-Precision Scoring (HPS), which upcasts the final scoring step to higher precision to resolve tied candidates with minimal computational cost; and (2) Tie-aware Retrieval Metrics (TRM), which report expected scores, range, and bias to quantify order uncertainty of tied candidates. Our experiments test multiple models with three scoring functions on two retrieval datasets
> 
> ===== AR385 =====
> [文本1]
> oning. Finally, as equation complexity increases, symbolic reasoning itself becomes a limiting factor. These findings reveal key weaknesses in current VLMs and point toward future improvements in visually grounded mathematical reasoning.
> [文本2]
> Towards Multi-Granularity Memory Association and Selection for Long-Term Conversational Agents
> 
> ===== AR386 =====
> [文本1]
> e limitations, we propose R1-Compress, a two-stage chunk-level compression framework that preserves both local information and coherence. Our method segments Long-CoT into manageable chunks, applies LLM-driven inner-chunk compression, and employs an inter-chunk search mechanism to select the short and coherent sequence. Experiments on Qwen2.5-Instruct models across MATH500, AIME24, and GPQA-Diamond demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reason
> [文本2]
> lebrity. Finally, also in terms of proving the advantages of the proposed method over existing services incorporating RAG functions, we show that the proposed method of judging good/evil of aspects/descriptions of each celebrity significantly outperform an existing service incorporating RAG functions.
> 
> ===== AR387 =====
> [文本1]
> World models for interactive text agents must typically be learned from observation-action trajectories alone. The environment returns natural-language observations after each action, but exposes neither a ground-truth latent state nor an inspectable transition model. A research gap remains in how to induce executable code as a world model in this black-box setting for prediction and closed-loop decision making. We introduce PatchWorld, a gradient-free framework that turns offline trajectories i
> [文本2]
> ally, our LLM is not fine-tuned for ToT or specific domains, demonstrating that gains stem from our prompting strategy rather than model specialization. Rewritten queries feed a multi-stage pipeline: sparse retrieval (BM25), dense/late-interaction reranking (Contriever, E5-large-v2, ColBERTv2), monoT5 cross-encoding, and list-wise reranking (Qwen 2.5 72B). Experiments on 2025 TREC-ToT datasets show that while raw queries yield poor performance, our lightweight pre-retrieval transformation improv
> 
> ===== AR388 =====
> [文本1]
> finement is guided by a fitness function that evaluates answer correctness, coherence, and effective knowledge utilization. This results in a high-quality CoT dataset tailored for scientific reasoning. We employ this evolved dataset to fine-tune a compact model, which achieves state-of-the-art performance on scientific reasoning benchmarks. Our work establishes a scalable approach to synthesizing high-fidelity scientific reasoning data from diverse and fallible LLMs.
> [文本2]
> S2LPP: Small-to-Large Prompt Prediction across LLMs
> 
> ===== AR389 =====
> [文本1]
> OmniV-Med: Scaling Medical Vision-Language Model for Universal Visual Understanding
> [文本2]
> When Benchmarks Age: Temporal Misalignment through Large Language Model Factuality Evaluation
> 
> ===== AR390 =====
> [文本1]
> SpokenNativQA: Multilingual Everyday Spoken Queries for LLMs
> [文本2]
> Pixels to Principles: Probing Intuitive Physics Understanding in Multimodal Language Models
> 
> ===== AR391 =====
> [文本1]
> Trans-Zero: Self-Play Incentivizes Large Language Models for Multilingual Translation Without Parallel Data
> [文本2]
> listic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored and model-generated passages, emulating the \textit{pointwise reranking phase}. The second phase involves conducting pairwise reading comprehension tests to simulate the \textit{generation phase}. Contrary to previous findings indicating a self-preference in rating tasks, our results reveal no significant self-preferenc
> 
> ===== AR392 =====
> [文本1]
> The increasing volume and complexity of scientific literature demand robust methods for organizing and understanding research documents. In this study, we explore how structured knowledge, specifically, subject-predicate-object triples, can enhance the clustering and classification of scientific papers. We propose a modular pipeline that combines unsupervised clustering and supervised classification over multiple document representations: raw abstracts, extracted triples, and hybrid formats that
> [文本2]
> COOL: Efficient and Reliable Chain-Oriented Objective Logic with Neural Networks Feedback Control for Program Synthesis

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "一项以揭示大语言模型长链思维推理为主题的研究，与一项报告 SSR 学习能减轻灾难性遗忘并提升多模态大模型 OCR、DIMT 泛化能力的工作，在并列介绍时，前者标题表达的核心主题是什么，后者又是在保持哪种 OCR 能力的同时学习跨语言翻译？",
    "answer": "前者聚焦揭示大语言模型中的长链思维推理；后者是在保持较强的单语 OCR 能力的同时学习跨语言文本翻译。",
    "quote1": "Demystifying Long Chain-of-Thought Reasoning in LLMs",
    "quote2": "strong monolingual OCR ability while learning to translate text across languages."
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "一个为长时对话历史建模而引入深度典型相关分析、以学习话语级关系表示的对话代理框架，与一项处理短文本聚类中同类别样本被误当负例并在特征空间中被拉开的问题的方法相比，前者用哪类 token 捕捉话语关系，后者把这种缺陷称为什么？",
    "answer": "前者学习 discourse tokens（话语 token）来捕捉话语关系；后者将这种缺陷称为 false negative separation（假阴性分离）。",
    "quote1": "integrates Deep Canonical Correlation Analysis (DCCA) for discourse-level understanding.",
    "quote2": "samples from the same category as negatives and then separating them in the feature space (false negative separation)"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "一项通过不同推理范式生成多个候选答案、再将其综合成连贯解并用渐进范式训练得到 CoR-Math-7B 的工作，与一篇研究大语言模型多轮回答不稳定性的论文并列时，前者在定理证明上相对 GPT-4o 的最高绝对提升是多少，后者标题把什么问题作为建模与预测对象？",
    "answer": "前者在定理证明上相对 GPT-4o 的最高绝对提升为 41.0%；后者研究与预测大语言模型的多轮回答不稳定性。",
    "quote1": "achieving up to a 41.0% absolute improvement over GPT-4o in theorem proving",
    "quote2": "Modeling and Predicting Multi-Turn Answer Instability in Large Language Models"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "一项借助知识图谱融合多套基因表达数据与领域知识的方法要应对哪两类数据限制，而一项任务型对话研究在设置自然语言用户模拟器与不完美理解模块时，把系统置于怎样的对话环境？",
    "answer": "前者要应对表达数据集中患者数量通常有限、且基因表达不同的数据集难以直接合并这两类限制；后者把系统置于内生噪声且歧义的对话环境中。",
    "quote1": "the data from different datasets with different gene expressions cannot be easily combined.",
    "quote2": "all within inherently noisy and ambiguous conversational environments."
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "一项以双精度标量计算和残差计算保持稳定、并在样本外数据上为精度选择做推断而无需重新分析或训练的 RL 方法，与一项在 9 层冻结 Unicode 底座上比较活动可训练参数的研究相比，后者构造式冻结 Unicode 模型使用多少活动可训练参数，而前者面对新问题实例时是否需要重新校准？",
    "answer": "后者使用 105.0M 个活动可训练参数；前者无需重新校准，也无需为新数据集重新分析或训练。",
    "quote1": "performs inference for precision selection on out-of-sample data, without requiring re-analysis or retraining for new datasets.",
    "quote2": "the constructive frozen-Unicode model uses 105.0M active trainable parameters"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "一种通过剪枝维基百科语料并加速检索而无损 RAG 表现的方案，与一个以高精度评分和并列感知检索指标减少评分波动的评测协议相比，前者报告的语料剪枝比例和检索加速幅度各是多少，后者用哪个指标给出期望分数、范围和偏差以量化并列候选的排序不确定性？",
    "answer": "前者剪枝 30% 的维基百科语料并使检索阶段加速 22%；后者用 Tie-aware Retrieval Metrics（TRM）报告期望分数、范围和偏差，以量化并列候选的排序不确定性。",
    "quote1": "Zero-RAG prunes the Wikipedia corpus by 30\\% and accelerates the retrieval stage by 22\\%, without compromising RAG's performance.",
    "quote2": "Tie-aware Retrieval Metrics (TRM), which report expected scores, range, and bias to quantify order uncertainty of tied candidates."
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "一项考察视觉语言模型数学推理、发现方程复杂度上升后某一环节本身会成为限制因素的研究，和一篇讨论长期对话智能体多粒度记忆关联与选择的论文相比，前者指出哪一推理环节会受限，后者标题聚焦哪种记忆机制？",
    "answer": "前者指出符号推理本身会成为限制因素；后者聚焦多粒度记忆的关联与选择。",
    "quote1": "as equation complexity increases, symbolic reasoning itself becomes a limiting factor.",
    "quote2": "Towards Multi-Granularity Memory Association and Selection for Long-Term Conversational Agents"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "一项名为 R1-Compress、将长链思维拆块压缩并在块间搜索短而连贯序列的方法，与一项判断每位名人各方面或描述善恶并与带 RAG 功能现有服务比较的工作并列时，前者在哪些基准上验证并降低了什么，后者宣称在哪类判断上优于现有服务？",
    "answer": "前者在 MATH500、AIME24 和 GPQA-Diamond 上验证，能够显著减少 token 使用量并保持可比推理表现；后者宣称在判断每位名人各方面或描述的善/恶上显著优于现有带 RAG 功能的服务。",
    "quote1": "R1-Compress, a two-stage chunk-level compression framework that preserves both local information and coherence.",
    "quote2": "judging good/evil of aspects/descriptions of each celebrity significantly outperform an existing service incorporating RAG functions."
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "一项在只能获取自然语言观察和动作轨迹、没有真实潜在状态或可检查转移模型的条件下，提出无梯度框架把离线轨迹转成可执行代码世界模型的研究，与一项声称收益来自提示策略而非任务或领域微调、并用改写查询驱动稀疏检索与多阶段重排的方案相比，前者要填补什么研究缺口，后者实验使用哪组数据集？",
    "answer": "前者要研究在无法检查转移模型的黑盒环境中，如何把可执行代码诱导为世界模型以进行预测和闭环决策；后者使用 2025 TREC-ToT 数据集进行实验。",
    "quote1": "how to induce executable code as a world model in this black-box setting for prediction and closed-loop decision making",
    "quote2": "Experiments on 2025 TREC-ToT datasets show that while raw queries yield poor performance"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "一项用适应度函数从答案正确性、连贯性和知识有效利用三方面筛选演化高质量科学推理思维链数据并微调紧凑模型的工作，与一篇标题为 S2LPP 的论文并列时，前者生成这类数据的总体目标是什么，后者标题指向跨大语言模型的哪类提示预测问题？",
    "answer": "前者旨在从多样且易出错的大语言模型中可扩展地合成高保真科学推理数据；后者聚焦跨大语言模型的小到大提示预测（Small-to-Large Prompt Prediction）。",
    "quote1": "evaluates answer correctness, coherence, and effective knowledge utilization",
    "quote2": "S2LPP: Small-to-Large Prompt Prediction across LLMs"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "在介绍一项名为 OmniV-Med、扩展医学视觉语言模型以追求通用视觉理解的研究，以及一项通过大语言模型事实性评估探讨基准随时间老化与时间错位的工作时，前者面向哪类模型和何种理解目标，后者聚焦基准的哪类问题？",
    "answer": "前者面向医学视觉语言模型，目标是扩展其通用视觉理解；后者聚焦基准老化所造成的时间错位问题。",
    "quote1": "OmniV-Med: Scaling Medical Vision-Language Model for Universal Visual Understanding",
    "quote2": "When Benchmarks Age: Temporal Misalignment through Large Language Model Factuality Evaluation"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "一个名为 SpokenNativQA、面向大语言模型的多语言日常口语查询资源，和一篇探讨多模态语言模型直觉物理理解的论文并列时，前者提供的是哪类查询，后者检验的是哪一领域的理解能力？",
    "answer": "前者提供面向大语言模型的多语言日常口语查询；后者检验多模态语言模型的直觉物理理解能力。",
    "quote1": "SpokenNativQA: Multilingual Everyday Spoken Queries for LLMs",
    "quote2": "Pixels to Principles: Probing Intuitive Physics Understanding in Multimodal Language Models"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "一项名为 Trans-Zero、主张自博弈可使大语言模型在没有平行数据时实现多语种翻译的研究，与一项模拟 RAG 重排序和生成阶段、检验模型评分是否有自我偏好的工作相比，前者不依赖哪类数据，后者在评分任务中是否得到显著自我偏好的结果？",
    "answer": "前者不依赖平行数据；后者未发现显著的自我偏好，这与以往评分任务中存在自我偏好的发现相反。",
    "quote1": "Trans-Zero: Self-Play Incentivizes Large Language Models for Multilingual Translation Without Parallel Data",
    "quote2": "Contrary to previous findings indicating a self-preference in rating tasks, our results reveal no significant self-preferenc"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "一项研究如何利用主谓宾三元组增强科学论文聚类与分类、并比较原始摘要、抽取三元组及混合表示的模块化流程，与一篇名为 COOL 的论文并列时，前者采用什么结构化知识，后者针对程序合成提出哪类目标逻辑与反馈控制？",
    "answer": "前者采用主谓宾三元组（subject-predicate-object triples）；后者提出面向链条的目标逻辑，并利用神经网络反馈控制，用于程序合成。",
    "quote1": "subject-predicate-object triples, can enhance the clustering and classification of scientific papers.",
    "quote2": "COOL: Efficient and Reliable Chain-Oriented Objective Logic with Neural Networks Feedback Control for Program Synthesis"
  }
]
