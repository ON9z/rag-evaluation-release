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
> ===== AR533 =====
> [文本1]
> CriSPO: Multi-Aspect Critique-Suggestion-guided Automatic Prompt Optimization for Text Generation
> [文本2]
> Don't Command, Cultivate: An Exploratory Study of System-2 Alignment
> 
> ===== AR534 =====
> [文本1]
> t lightweight OCR-VLM ensembles, when paired with precise prompt strategies and cross-lingual augmentation, can outperform heavier end-to-end models in high-stakes, multilingual educational settings.
> [文本2]
> We study the problem of zero-shot link prediction on knowledge graphs (KGs), which requires models to generalize over novel entities and novel relations. Knowledge graph foundation models (KGFMs) address this task by enforcing equivariance over both nodes and relations, learning from structural properties of nodes and relations, which are then transferable to novel graphs with similar structural properties. However, the conventional notion of deterministic equivariance imposes inherent limits on
> 
> ===== AR535 =====
> [文本1]
> g graphs and dense indexes. Its effectiveness has been validated in extensive experiments, but notable gaps remain, highlighting the challenges presented by our FinTMMBench.
> [文本2]
> l reward prompt design. It yields performance on par with or better than models guided by extensively hand-crafted reward prompts. Furthermore, we show that MPO maintains its effectiveness across diverse tasks, from essay writing to mathematical reasoning, without requiring specialized reward designs. Beyond standard RLAIF, MPO's meta-learning formulation is readily extensible to higher-level alignment frameworks. Overall, this method addresses theoretical and practical challenges in reward-base
> 
> ===== AR536 =====
> [文本1]
> diverse datasets, model families, and scales. Our method not only improves the effectiveness of MLLM training but also shows exceptional generalization capabilities, making it a robust approach for vision-language alignment. Our code is available at this https URL.
> [文本2]
> ments and hinder their ability to achieve satisfactory performance. Retrieval-augmented generation (RAG) emerges as a promising solution by enabling LLMs to access relevant domain-specific knowledge during assessment. In this work, we propose an adaptive RAG framework for automated grading that dynamically retrieves and incorporates domain-specific knowledge based on the question and student answer context. Our approach combines semantic search and curated educational sources to retrieve valuabl
> 
> ===== AR537 =====
> [文本1]
> Post-Training Loops Work in Hybrid LLMs
> [文本2]
> sets to facilitate benchmarking, available at Huggingface (this https URL). To encourage adoption and ease of integration, we provide comprehensive documentation (this http URL), an open-source implementation on GitHub(this https URL), and a PyPI package for effortless installation(this https URL). By providing a unified and lightweight framework, Rankify allows researchers and practitioners to advance retrieval and re-ranking methodologies while ensuring consistency, scalability, and ease of us
> 
> ===== AR538 =====
> [文本1]
> onstrating the practical value of attribution-based explainability in guiding LLM behavior.
> [文本2]
> Large Language Models (LLMs) have recently demonstrated strong capabilities in tool use, yet progress in tool retrieval remains hindered by incomplete and heterogeneous tool documentation. To address this challenge, we introduce Tool-DE, a new benchmark and framework that systematically enriches tool documentation with structured fields to enable more effective tool retrieval, together with two dedicated models, Tool-Embed and Tool-Rank. We design a scalable document expansion pipeline that leve
> 
> ===== AR539 =====
> [文本1]
> n end-to-end question answering setting, using both general-domain and domain-specific datasets. Additionally, we propose an evaluation framework to systematically assess the query-level robustness of RAG pipelines and offer actionable recommendations for practitioners based on the results of more than 1092 experiments we performed.
> [文本2]
> Toward Multi-Session Personalized Conversation: A Large-Scale Dataset and Hierarchical Tree Framework for Implicit Reasoning
> 
> ===== AR540 =====
> [文本1]
> and introduce a novel self-supervised method for generating a training set of unfaithful samples. We then refine the model using a training process that encourages the generation of grounded outputs over unfaithful ones, drawing on preference-based training. Our approach leads to significantly more grounded text generation, outperforming existing self-supervised techniques in faithfulness, as evaluated through automatic metrics, LLM-based assessments, and human evaluations.
> [文本2]
> Natural language chain-of-thought (N-CoT) and Program chain-of-thought (P-CoT) have emerged as two primary paradigms for large language models (LLMs) to solve mathematical reasoning problems. Current research typically endeavors to achieve unidirectional enhancement: P-CoT enhanced N-CoT or N-CoT enhanced P-CoT. In this paper, we seek to fully unleash the two paradigms' strengths for mutual enhancement and ultimately achieve simultaneous improvements. We conduct a detailed analysis of the error
> 
> ===== AR541 =====
> [文本1]
> This paper presents a novel reinforcement learning (RL) framework for dynamically optimizing numerical precision in the preconditioned conjugate gradient (CG) method. By modeling precision selection as a Markov Decision Process (MDP), we employ Q-learning to adaptively assign precision levels to key operations, striking an optimal balance between computational efficiency and numerical accuracy, while ensuring stability through double-precision scalar computations and residual computing. In pract
> [文本2]
> In this report, we introduce our latest translation models, HY-MT1.5-1.8B and HY-MT1.5-7B, a new family of machine translation models developed through a holistic training framework tailored for high-performance translation. Our methodology orchestrates a multi-stage pipeline that integrates general and MT-oriented pre-training, supervised fine-tuning, on-policy distillation, and reinforcement learning. HY-MT1.5-1.8B, the 1.8B-parameter model demonstrates remarkable parameter efficiency, compreh
> 
> ===== AR542 =====
> [文本1]
> Evaluating Long-Term Memory for Long-Context Question Answering
> [文本2]
> w that combining gene expression datasets and domain-specific knowledge improves patient diagnosis in all three settings.
> 
> ===== AR543 =====
> [文本1]
> Integrating Chain-of-Thought for Multimodal Alignment: A Study on 3D Vision-Language Learning
> [文本2]
> ons are threefold: First, we construct OmniV-Med-Instruct, a comprehensive multimodal medical dataset containing 252K instructional samples spanning 14 medical image modalities and 11 clinical tasks. Second, we devise a rotary position-adaptive encoder that processes multi-resolution 2D/3D images and videos within a unified architecture, diverging from conventional modality-specific encoders. Third, we introduce a medical-aware token pruning mechanism that exploits spatial-temporal redundancy in
> 
> ===== AR544 =====
> [文本1]
> oint, IntuRec efficiently explores the preference space along more accurate reasoning trajectories. Extensive experiments on multiple real-world datasets demonstrate that IntuRec consistently outperforms state-of-the-art baselines. We release our code at this https URL.
> [文本2]
> nk vectors ignores word order and syntactic roles. We therefore add a small Transformer encoder over the raw Bloch-vector sequence and attach a CCG-based type embedding to each chunk. This hybrid design preserves physically interpretable semantic axes of quantum tokens while allowing the classical side to model word order and long-range dependencies. The sequence model improves test macro-F1 over the averaging baseline and chunk-level attribution further shows that evidential mass concentrates o
> 
> ===== AR545 =====
> [文本1]
> ormation to learn location-aware embeddings of entities. Our approach expands different nodes by flooding the graph from geographic nodes, ensuring that each reachable node is considered. Based on the resulting flooded graph, we apply a modified version of RDF2Vec that biases graph walks using spatial weights. Through evaluations on multiple benchmark datasets, we demonstrate that our approach outperforms both non-location-aware RDF2Vec and GeoTransE.
> [文本2]
> o accurately identify the correct answer from these candidates. Extensive experiments on three standard MMKG benchmarks demonstrate HERGC's effectiveness and robustness, achieving superior performance over existing methods.
> 
> ===== AR546 =====
> [文本1]
> The primary goal of reinforcement learning is to develop decision-making policies that prioritize optimal performance, frequently without considering safety. In contrast, safe reinforcement learning seeks to reduce or avoid unsafe behavior. This paper views safety as taking actions with more predictable consequences under environment stochasticity and introduces a temporal difference algorithm that uses optimal transport theory to quantify the uncertainty associated with actions. By integrating
> [文本2]
> conversational data analysis with the \textit{ParShift} library, and synthetic data generation and clustering using \textit{pyclugen} and \textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "CriSPO 所代表的文本生成自动提示优化方向，与强调不靠命令而靠培育的系统2对齐研究，各自的准确题目和核心关注点是什么？",
    "answer": "前者题目是“CriSPO: Multi-Aspect Critique-Suggestion-guided Automatic Prompt Optimization for Text Generation”，关注以多方面批评—建议引导文本生成的自动提示优化；后者题目是“Don't Command, Cultivate: An Exploratory Study of System-2 Alignment”，核心是系统2对齐的探索性研究，强调培育而非命令。",
    "quote1": "CriSPO: Multi-Aspect Critique-Suggestion-guided Automatic Prompt Optimization for Text Generation",
    "quote2": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "要让轻量 OCR-VLM 集成在高风险、多语言教育环境中胜过更重的端到端模型，需要搭配哪些策略；而知识图谱基础模型为泛化到新实体和新关系，又依赖怎样的节点与关系等变机制？",
    "answer": "轻量 OCR-VLM 集成需要配合精确的提示策略和跨语言增强；知识图谱基础模型则对节点和关系同时施加等变约束，学习可迁移到结构性质相似的新图的结构性质，从而处理新实体和新关系。",
    "quote1": "lightweight OCR-VLM ensembles, when paired with precise prompt strategies and cross-lingual augmentation",
    "quote2": "Knowledge graph foundation models (KGFMs) address this task by enforcing equivariance over both nodes and relations"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "围绕 FinTMMBench 的评估显示，即使某方法已在大量实验中被验证有效，仍存在怎样的突出缺口；而 MPO 在无需专门奖励设计时，于奖励提示效果和跨任务表现上又取得什么结果？",
    "answer": "相关方法虽经大量实验验证有效，但仍有明显缺口，这也凸显了 FinTMMBench 带来的挑战。MPO 的表现可与广泛手工设计的奖励提示所指导的模型相当或更好，并且从文章写作到数学推理等不同任务上都能保持有效，无需专门的奖励设计。",
    "quote1": "validated in extensive experiments, but notable gaps remain, highlighting the challenges presented by our FinTMMBench.",
    "quote2": "It yields performance on par with or better than models guided by extensively hand-crafted reward prompts."
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "面向自动评分时，自适应 RAG 框架会依据什么动态检索并融入领域知识；而一种用于视觉—语言对齐的 MLLM 训练方法，除提升训练效果外还展现了怎样的泛化能力？",
    "answer": "该自适应 RAG 框架会依据问题和学生答案的语境动态检索并融入领域特定知识，并结合语义搜索与精选教育来源。面向视觉—语言对齐的 MLLM 训练方法不仅提高了训练效果，还表现出优异的泛化能力，因而是稳健的对齐方法。",
    "quote1": "Our method not only improves the effectiveness of MLLM training but also shows exceptional generalization capabilities",
    "quote2": "dynamically retrieves and incorporates domain-specific knowledge based on the question and student answer context"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "混合 LLM 中的后训练循环是否有效，而 Rankify 通过哪些公开资源和一个怎样的统一框架来推动检索与重排序方法的采用与集成？",
    "answer": "后训练循环在混合 LLM 中是有效的。Rankify 提供 Huggingface 上的数据集、完整文档、GitHub 开源实现和便于安装的 PyPI 包，并以统一、轻量的框架帮助研究者和实践者推进检索与重排序研究，同时保证一致性、可扩展性和易用性。",
    "quote1": "Post-Training Loops Work in Hybrid LLMs",
    "quote2": "we provide comprehensive documentation (this http URL), an open-source implementation on GitHub(this https URL), and a PyPI package"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "归因式可解释性在引导 LLM 行为方面能体现什么实际价值；面对工具文档不完整且异质所造成的工具检索难题，Tool-DE 又如何通过文档扩充与专用模型加以应对？",
    "answer": "归因式可解释性在引导 LLM 行为方面具有实际价值。针对工具文档不完整、异质的问题，Tool-DE 以结构化字段系统地扩充工具文档以改善工具检索，并配有 Tool-Embed 和 Tool-Rank 两个专用模型，以及可扩展的文档扩充流水线。",
    "quote1": "practical value of attribution-based explainability in guiding LLM behavior.",
    "quote2": "systematically enriches tool documentation with structured fields to enable more effective tool retrieval"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "一个基于超过 1092 次实验、用于评估 RAG 管线查询级鲁棒性的框架，会给实践者提供什么类型的建议；面向多会话个性化对话隐式推理的研究又提出了怎样的数据集和层级树框架？",
    "answer": "该评估框架会系统评估 RAG 管线的查询级鲁棒性，并依据超过 1092 次实验的结果向实践者提供可操作的建议。面向多会话个性化对话的隐式推理研究则提出了一个大规模数据集和一个层级树框架。",
    "quote1": "propose an evaluation framework to systematically assess the query-level robustness of RAG pipelines",
    "quote2": "Toward Multi-Session Personalized Conversation: A Large-Scale Dataset and Hierarchical Tree Framework for Implicit Reasoning"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "一种用自监督方式构造不忠实样本、再以偏好式训练促使生成更有依据的方法，在忠实性评估上取得了什么效果；而数学推理中自然语言与程序思维链的研究又试图怎样改变此前的单向增强格局？",
    "answer": "该方法先构造不忠实样本训练集，再以偏好式训练鼓励生成有依据的输出，显著提升了生成文本的依据性，并在自动指标、LLM 评估和人工评估的忠实性上优于现有自监督技术。数学推理方面，研究针对 N-CoT 与 P-CoT 之间此前的单向增强，转而力求发挥两者优势、相互增强并最终实现同步提升。",
    "quote1": "introduce a novel self-supervised method for generating a training set of unfaithful samples",
    "quote2": "seek to fully unleash the two paradigms' strengths for mutual enhancement and ultimately achieve simultaneous improvements"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "在预条件共轭梯度法中动态选择数值精度时，Q 学习如何分配精度等级以平衡效率与准确性；而 HY-MT1.5 系列翻译模型的整体训练流程又整合了哪些阶段？",
    "answer": "该方法把精度选择建模为马尔可夫决策过程，用 Q 学习为关键操作自适应分配精度等级，以兼顾计算效率与数值精度，并通过双精度标量计算和残差计算保证稳定性。HY-MT1.5 系列的整体训练流程整合了通用与机器翻译导向的预训练、监督微调、在策略蒸馏和强化学习。",
    "quote1": "we employ Q-learning to adaptively assign precision levels to key operations",
    "quote2": "integrates general and MT-oriented pre-training, supervised fine-tuning, on-policy distillation, and reinforcement learning"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "围绕长上下文问答中的长期记忆评估，研究关注点是什么；把基因表达数据集与领域知识结合用于患者诊断，又在三项设定中得出了什么结论？",
    "answer": "相关研究聚焦于评估长上下文问答中的长期记忆。把基因表达数据集与领域特定知识结合起来，在全部三项设定中都能改善患者诊断。",
    "quote1": "Evaluating Long-Term Memory for Long-Context Question Answering",
    "quote2": "combining gene expression datasets and domain-specific knowledge improves patient diagnosis in all three settings."
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "一项把思维链引入 3D 视觉—语言多模态对齐的研究，其核心主题是什么；面向多模态医学场景构建的大规模指令数据集包含多少样本，并采用了哪些架构设计？",
    "answer": "前者是“Integrating Chain-of-Thought for Multimodal Alignment: A Study on 3D Vision-Language Learning”，研究把思维链整合到 3D 视觉—语言多模态对齐中。后者构建了 OmniV-Med-Instruct，含 252K 条指令样本，覆盖 14 种医学图像模态和 11 类临床任务；并采用可处理多分辨率 2D/3D 图像与视频的旋转位置自适应编码器，以及利用时空冗余的医学感知 token 剪枝机制。",
    "quote1": "Integrating Chain-of-Thought for Multimodal Alignment: A Study on 3D Vision-Language Learning",
    "quote2": "a comprehensive multimodal medical dataset containing 252K instructional samples spanning 14 medical image modalities"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "IntuRec 如何沿更准确的推理轨迹探索偏好空间并在真实数据集上表现如何；而针对仅用向量会忽略词序和句法角色的缺陷，混合设计加入了什么结构并带来什么收益？",
    "answer": "IntuRec 沿更准确的推理轨迹有效探索偏好空间，在多个真实世界数据集上持续优于最先进的基线。混合设计在原始 Bloch 向量序列上加入一个小型 Transformer 编码器，并为每个块附加基于 CCG 的类型嵌入；这样既保留量子 token 在物理上可解释的语义轴，又使经典侧能够建模词序和长程依赖，并在测试宏 F1 上优于平均基线。",
    "quote1": "IntuRec efficiently explores the preference space along more accurate reasoning trajectories",
    "quote2": "add a small Transformer encoder over the raw Bloch-vector sequence and attach a CCG-based type embedding to each chunk"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "一种从地理节点泛洪图、并用空间权重偏置图游走的位置感知实体嵌入方法，在基准测试上优于哪些基线；HERGC 在三个标准 MMKG 基准中又取得了怎样的表现？",
    "answer": "该方法从地理节点对图进行泛洪扩展，再以空间权重偏置 RDF2Vec 的图游走，在多个基准数据集上优于非位置感知的 RDF2Vec 和 GeoTransE。HERGC 在三个标准 MMKG 基准上的广泛实验表明其有效且稳健，并优于现有方法。",
    "quote1": "we apply a modified version of RDF2Vec that biases graph walks using spatial weights",
    "quote2": "Extensive experiments on three standard MMKG benchmarks demonstrate HERGC's effectiveness and robustness"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "把安全看作环境随机性下后果更可预测的行动，并借助最优传输量化动作不确定性的时序差分方法，核心思路是什么；用 ParShift、pyclugen 和 scikit-learn 开展的两项实验，在提示设置和结果评估上有什么共同做法？",
    "answer": "安全强化学习把安全视为在环境随机性下采取后果更可预测的行动，并用基于最优传输的时序差分算法量化动作相关的不确定性。两项实验都采用结构化、零样本提示，详细说明要求但不提供上下文示例；结果既在多次运行中定量评估功能正确性和提示遵循程度，也在代码执行失败时定性分析错误。",
    "quote1": "temporal difference algorithm that uses optimal transport theory to quantify the uncertainty associated with actions",
    "quote2": "Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples."
  }
]
