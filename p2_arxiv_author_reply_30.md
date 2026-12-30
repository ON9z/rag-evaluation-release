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
> ===== AR407 =====
> [文本1]
> Exploiting Complementary Item Information for Generative Recommendation
> [文本2]
> FaithfulRAG: Fact-Level Conflict Modeling for Context-Faithful Retrieval-Augmented Generation
> 
> ===== AR408 =====
> [文本1]
> l lenses. Of the hypotheses considered, we find the most support for the explanation that on problems with a generation-verification gap, (1) it is relatively easy to learn the relatively simple RM (verifier) from the preference data. Then, (2) the downstream RL procedure only returns policies (generators) that are optimal for such relatively simple verifiers. Thus, end-to-end, two-stage online FT only has to search over a reduced subset of the full space of policies, requiring less data than of
> [文本2]
> CrossPL: Evaluating Large Language Models on Cross Programming Language Code Generation
> 
> ===== AR409 =====
> [文本1]
> nalities or differences between sentence embeddings, which are not predictive of their performance on specific tasks. Linguistic information is rather encoded in weighted combinations of different dimensions, which are not reflected in the geometry of the sentence embedding space.
> [文本2]
> ew and existing languages while mitigating catastrophic forgetting.
> 
> ===== AR410 =====
> [文本1]
> e resource-optimized FPGA designs.
> [文本2]
> ation of diseases slightly improves performance, while additional links generate a greater impact. Link prediction methods better explore the semantic richness encoded in knowledge graphs. Although node-pair classification methods identify all true positives, link prediction methods outperform overall.
> 
> ===== AR411 =====
> [文本1]
> . This stands in stark contrast to the hundreds of hours needed for manual collection or the thousands of dollars required for commercial database subscriptions. To foster a more inclusive research community by empowering researchers with limited resources to explore new avenues of inquiry, we share our methodology and the resulting datasets.
> [文本2]
> and reveal a significant vulnerability: many models violate user-defined policies and leak sensitive information. This failure is particularly severe against indirect attacks, highlighting a critical gap in current LLM safety alignment for sensitive applications. Our analysis reveals that while models can often identify the correct answer to a query, they struggle to incorporate policy constraints during generation. In contrast, they exhibit a partial ability to revise outputs when explicitly p
> 
> ===== AR412 =====
> [文本1]
> r than explicit statements. In such cases, traditional retrieval methods fail to capture relevant context, and long-context modeling also becomes inefficient due to numerous complicated persona-related details. To address this gap, we introduce ImplexConv, a large-scale long-term dataset with 2,500 examples, each containing approximately 100 conversation sessions, designed to study implicit reasoning in personalized dialogues. Additionally, we propose TaciTree, a novel hierarchical tree framewor
> [文本2]
> The rapid advancement and adaptability of Large Language Models (LLMs) highlight the need for moral consistency, the capacity to maintain ethically coherent reasoning across varied contexts. Existing alignment frameworks, structured approaches designed to align model behavior with human ethical and social norms, often rely on static datasets and post-hoc evaluations, offering limited insight into how ethical reasoning may evolve across different contexts or temporal scales. This study presents t
> 
> ===== AR413 =====
> [文本1]
> We propose Generative Low-rank language model with Semantic Search (GLoSS), a generative recommendation framework that combines large language models with dense retrieval for sequential recommendation. Unlike prior methods such as GPT4Rec, which rely on lexical matching via BM25, GLoSS uses semantic search to retrieve relevant items beyond lexical matching. For query generation, we employ 4-bit quantized LlaMA-3 models fine-tuned with low-rank adaptation (LoRA), enabling efficient training and i
> [文本2]
> Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information
> 
> ===== AR414 =====
> [文本1]
> o construct fine-grained joint embeddings for prediction. Experiments on two benchmark datasets across both in-domain and cross-domain scenarios demonstrate that KEPLA consistently outperforms state-of-the-art baselines. Furthermore, interpretability analyses based on knowledge graph relations and cross attention maps provide valuable insights into the underlying predictive mechanisms.
> [文本2]
> Old Histories, New Catalogs: Diagnosing Target Reachability in Dormant Recommendation
> 
> ===== AR415 =====
> [文本1]
> We study the robustness of Transformer language models under semantic out-of-distribution (OOD) shifts, where training and test data lie in disjoint latent spaces. Using Wasserstein-1 distance and Gevrey-class smoothness, we derive sub-exponential upper bounds on prediction error. Our theoretical framework explains how smoothness governs generalization under distributional drift. We validate these findings through controlled experiments on arithmetic and Chain-of-Thought tasks with latent permut
> [文本2]
> Dialogue response generation has made significant progress, but most research has focused on dyadic dialogue. In contrast, multi-party dialogues involve more participants, each potentially discussing different topics, making the task more complex. Current methods often rely on graph neural networks to model dialogue context, which helps capture the structural dynamics of multi-party conversations. However, these methods are heavily dependent on intricate graph structures and dataset annotations,
> 
> ===== AR416 =====
> [文本1]
> family of models.
> [文本2]
> Executable program generation provides a verifiable approach to table reasoning, where models produce programs whose executions yield final answers. However, existing answer-only supervision verifies only execution outcomes and treats all answer-correct programs equally, even when they rely on different table evidence. We argue that execution correctness alone does not fully characterize a successfully verified program and introduce execution provenance as an additional source of supervision. Ba
> 
> ===== AR417 =====
> [文本1]
> Intuition-Guided Latent Reasoning for LLM-Based Recommendation
> [文本2]
> JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval
> 
> ===== AR418 =====
> [文本1]
> Overview of the TREC 2025 Retrieval Augmented Generation (RAG) Track
> [文本2]
> MultiConIR: Towards multi-condition Information Retrieval
> 
> ===== AR419 =====
> [文本1]
> ons. It includes both purely textual questions and those requiring visual understanding. We evaluate state-of-the-art LLMs through prompting and complement this with human judgments of answer correctness. Using these human evaluations, we analyze the reliability of existing automatic evaluation metrics. Our baseline results show that even the best open-weight LLMs achieve only around 50% accuracy on textual questions and below 30% on visual questions. LLM-based evaluation metrics show strong cor
> [文本2]
> Equalizer parameter optimization for signal integrity in high-speed Dynamic Random Access Memory systems is crucial but often computationally demanding or model-reliant. This paper introduces a data-driven framework employing learned latent signal representations for efficient signal integrity evaluation, coupled with a model-free Advantage Actor-Critic reinforcement learning agent for parameter optimization. The latent representation captures vital signal integrity features, offering a fast alt
> 
> ===== AR420 =====
> [文本1]
> nsive dialogue histories. The code and datasets are publicly available at this https URL
> [文本2]
> remaining efficient in both training and inference. Moreover, its dense variant, UR-RAG, significantly outperforms the best existing baseline by up to 3%.

---

## 顾问答复

[
  {
    "pid": "AR407",
    "usable": true,
    "query": "利用互补物品信息开展生成式推荐的研究，与为上下文忠实型检索增强生成进行事实级冲突建模的 FaithfulRAG，各自围绕什么任务和目标展开？",
    "answer": "前者研究如何利用互补物品信息进行生成式推荐；FaithfulRAG 面向上下文忠实型检索增强生成，侧重事实层面的冲突建模。",
    "quote1": "Exploiting Complementary Item Information for Generative Recommendation",
    "quote2": "FaithfulRAG: Fact-Level Conflict Modeling for Context-Faithful Retrieval-Augmented Generation"
  },
  {
    "pid": "AR408",
    "usable": true,
    "query": "为什么在存在生成—验证差距的问题上，两阶段在线微调可因策略搜索范围缩小而减少数据需求？而 CrossPL 评测的是大语言模型在哪一类代码生成任务上的表现？",
    "answer": "因为从偏好数据中学习较简单的 RM（验证器）相对容易，随后强化学习只返回对这些简单验证器最优的生成器策略，于是端到端的两阶段在线微调只需在完整策略空间的较小子集中搜索，因而需要更少数据。CrossPL 评测大语言模型的跨编程语言代码生成。",
    "quote1": "it is relatively easy to learn the relatively simple RM (verifier) from the preference data.",
    "quote2": "CrossPL: Evaluating Large Language Models on Cross Programming Language Code Generation"
  },
  {
    "pid": "AR409",
    "usable": true,
    "query": "为什么句子嵌入空间的几何不能直接反映语言信息，嵌入间差异也不足以预测具体任务表现？在处理现有语言及相关语言时，又应重点缓解哪类遗忘问题？",
    "answer": "因为语言信息主要编码在若干维度的加权组合中，而这种组合并不体现在句子嵌入空间的几何结构里，所以嵌入间差异不能预测具体任务表现；处理现有语言及相关对象时需要缓解灾难性遗忘。",
    "quote1": "Linguistic information is rather encoded in weighted combinations of different dimensions",
    "quote2": "and existing languages while mitigating catastrophic forgetting."
  },
  {
    "pid": "AR410",
    "usable": true,
    "query": "一项聚焦资源优化型 FPGA 设计的工作涉及哪类设计；在疾病相关链接的知识图谱设置中，增加额外链接会带来多大影响，链接预测与节点对分类的整体表现又如何？",
    "answer": "前者涉及资源优化型 FPGA 设计；增加额外链接会产生更大影响，虽然节点对分类方法能识别所有真阳性，链接预测方法整体表现更优。",
    "quote1": "resource-optimized FPGA designs.",
    "quote2": "Although node-pair classification methods identify all true positives, link prediction methods outperform overall."
  },
  {
    "pid": "AR411",
    "usable": true,
    "query": "在构建研究数据集时，与人工收集或商业数据库订阅相比，其成本优势体现在哪里，公开方法与所得数据集又为了什么？另一项模型安全分析发现，模型在间接攻击下尤其容易出现什么问题，且即使能识别正确答案，也难以在生成时做到什么？",
    "answer": "人工收集需数百小时、商业数据库订阅需数千美元，而所提方式与之形成鲜明对比；公开方法与数据旨在促成更包容的研究群体，让资源有限的研究者也能探索新方向。安全分析发现许多模型会违反用户定义策略并泄露敏感信息，间接攻击下尤为严重；即使模型常能识别查询的正确答案，也仍难以在生成时纳入策略约束。",
    "quote1": "hundreds of hours needed for manual collection or the thousands of dollars required for commercial database subscriptions",
    "quote2": "while models can often identify the correct answer to a query, they struggle to incorporate policy constraints during generation."
  },
  {
    "pid": "AR412",
    "usable": true,
    "query": "当个性化对话中的信息以隐含而非明示方式出现时，传统检索和长上下文建模各自面临什么问题，而 ImplexConv 的规模与用途是什么？为让大语言模型在不同情境中保持伦理一致的推理，现有对齐框架又因依赖什么而难以洞察其跨情境或时间尺度的演变？",
    "answer": "传统检索方法无法捕获相关上下文，长上下文建模则因繁杂的人设相关细节而低效；ImplexConv 含 2,500 个示例，每个约 100 段会话，用于研究个性化对话中的隐含推理。现有对齐框架常依赖静态数据集和事后评估，因而对伦理推理如何跨不同情境或时间尺度演变洞察有限。",
    "quote1": "long-context modeling also becomes inefficient due to numerous complicated persona-related details.",
    "quote2": "often rely on static datasets and post-hoc evaluations"
  },
  {
    "pid": "AR413",
    "usable": true,
    "query": "GLoSS 相比依赖 BM25 词法匹配的 GPT4Rec 采用什么检索方式，并用哪类模型及微调技术生成查询？名为 Focused Chain-of-Thought 的工作又要实现哪类推理效率目标、利用什么形式的输入信息？",
    "answer": "GLoSS 使用语义搜索来检索相关物品，超越词法匹配，并采用经低秩适配微调的 4 位量化 LLaMA-3 模型生成查询；Focused Chain-of-Thought 旨在借助结构化输入信息实现高效的大语言模型推理。",
    "quote1": "GLoSS uses semantic search to retrieve relevant items beyond lexical matching.",
    "quote2": "Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information"
  },
  {
    "pid": "AR414",
    "usable": true,
    "query": "一项关于休眠推荐的研究用“旧历史、新目录”诊断什么可达性；KEPLA 在多少个基准及哪些域设置上优于现有最佳基线，并借助哪两类可解释性分析解释预测机制？",
    "answer": "该研究诊断休眠推荐中的目标可达性；KEPLA 在两个基准的域内和跨域场景中均持续优于现有最佳基线，并借助知识图谱关系与交叉注意力图的可解释性分析揭示预测机制。",
    "quote1": "interpretability analyses based on knowledge graph relations and cross attention maps",
    "quote2": "Old Histories, New Catalogs: Diagnosing Target Reachability in Dormant Recommendation"
  },
  {
    "pid": "AR415",
    "usable": true,
    "query": "对语义分布外偏移下的 Transformer 语言模型，研究用什么距离和平滑性类别导出何种预测误差上界？多参与方对话的图神经网络方法虽然能捕捉结构动态，却高度依赖哪些条件？",
    "answer": "研究使用 Wasserstein-1 距离和 Gevrey 类平滑性，导出预测误差的次指数上界；多参与方对话中的这类方法高度依赖复杂图结构和数据集标注。",
    "quote1": "Using Wasserstein-1 distance and Gevrey-class smoothness, we derive sub-exponential upper bounds on prediction error.",
    "quote2": "these methods are heavily dependent on intricate graph structures and dataset annotations"
  },
  {
    "pid": "AR416",
    "usable": false,
    "reason": "可从前一段摘录中连续复制的文本去除空白后仅约15个 Unicode 字符，无法满足 quote1 至少20个字符的要求。"
  },
  {
    "pid": "AR417",
    "usable": true,
    "query": "直觉引导的潜在推理如何服务于基于大语言模型的推荐，JevRerank 又把哪类决策模型用作信息检索中的重排代理？",
    "answer": "前一类工作以直觉引导的潜在推理支持基于大语言模型的推荐；JevRerank 把类型化决策模型作为信息检索中的重排代理。",
    "quote1": "Intuition-Guided Latent Reasoning for LLM-Based Recommendation",
    "quote2": "JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval"
  },
  {
    "pid": "AR418",
    "usable": true,
    "query": "TREC 2025 的检索增强生成赛道综述覆盖什么主题，MultiConIR 又面向怎样的信息检索条件？",
    "answer": "前者是 TREC 2025 检索增强生成赛道的综述；MultiConIR 面向多条件信息检索。",
    "quote1": "Overview of the TREC 2025 Retrieval Augmented Generation (RAG) Track",
    "quote2": "MultiConIR: Towards multi-condition Information Retrieval"
  },
  {
    "pid": "AR419",
    "usable": true,
    "query": "在同时包含纯文本问题和需视觉理解问题的评测中，最佳开放权重模型两类问题的正确率大约各是多少，人工判断又用于分析什么？另一项高速 DRAM 信号完整性工作为高效评估与参数优化，分别采用什么潜在表示和哪类强化学习代理？",
    "answer": "最佳开放权重模型在纯文本问题上约 50% 正确、在视觉问题上不足 30%；人工判断用于分析现有自动评测指标的可靠性。该 DRAM 工作使用学习得到的潜在信号表示进行高效信号完整性评估，并采用无模型的 Advantage Actor-Critic 强化学习代理优化参数。",
    "quote1": "even the best open-weight LLMs achieve only around 50% accuracy on textual questions and below 30% on visual questions.",
    "quote2": "learned latent signal representations for efficient signal integrity evaluation"
  },
  {
    "pid": "AR420",
    "usable": true,
    "query": "在涉及对话历史的工作中，代码和数据集如何提供；一个在训练和推理中保持高效的方法，其稠密变体 UR-RAG 相比最佳现有基线最高提升多少？",
    "answer": "代码和数据集已公开提供；相关方法在训练与推理中保持高效，其稠密变体 UR-RAG 相比最佳现有基线最高提升 3%。",
    "quote1": "The code and datasets are publicly available at this https URL",
    "quote2": "Moreover, its dense variant, UR-RAG, significantly outperforms the best existing baseline by up to 3%."
  }
]
