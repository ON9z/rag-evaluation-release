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
> ===== AR127 =====
> [文本1]
> ating practical value in assisting clinical consultations. this https URL
> [文本2]
> with remarkable efficiency. By applying cosine similarity between the query and document embeddings as a unified ranking function, the listwise ranking prompt, which is constructed from the original query and its candidate documents, serves as an enhanced query enriched with signals from the top-K documents, akin to pseudo-relevance feedback (PRF) in traditional retrieval models. This design preserves the efficiency and representational quality of the base embedding model while significantly imp
> 
> ===== AR128 =====
> [文本1]
> First, CASE creates an embedding for the condition using a Large Language Model (LLM), where the sentence influences the attention scores computed for the tokens in the condition during pooling. Next, a supervised nonlinear projection is learned to reduce the dimensionality of the LLM-based text embeddings. We show that CASE significantly outperforms previously proposed Conditional Semantic Textual Similarity (C-STS) methods on an existing standard benchmark dataset. We find that subtracting the
> [文本2]
> ning user trust and engagement. We present the Humanlike Multi-user Agent (HUMA), an LLM-based facilitator that participates in multi-party conversations using human-like strategies and timing. HUMA extends prior multi-user chatbot work with an event-driven architecture that handles messages, replies, reactions and introduces realistic response-time simulation. HUMA comprises three components-Router, Action Agent, and Reflection-which together adapt LLMs to group conversation dynamics.
> We evalua
> 
> ===== AR129 =====
> [文本1]
> rks that incorporate explicit decomposition strategies. Our analysis suggests that task decomposition approaches like ExeDec hold significant potential for advancing program synthesis, though further work is needed to clarify when and why these strategies are most effective.
> [文本2]
> ritical open challenges such as efficiency trade-offs, multimodal alignment, and faithfulness. This survey aims to provide both a consolidated reference and a forward-looking agenda for advancing long-document retrieval in the era of foundation models.
> 
> ===== AR130 =====
> [文本1]
> This survey examines multilingual vision-language models that process text and images across languages. We review 33 models and 23 benchmarks, spanning encoder-only and generative architectures, and identify a key tension between language neutrality (consistent cross-lingual representations) and cultural awareness (adaptation to cultural contexts). Current training methods favor neutrality through contrastive learning, while cultural awareness depends on diverse data. Two-thirds of evaluation be
> [文本2]
> istency, models diverge markedly when tasked with interpretive reasoning. These results challenge binary labeling paradigms by highlighting sarcasm's subjectivity. We advocate moving beyond rigid annotation schemes toward multi-perspective, uncertainty-aware modeling, offering deeper insights into multimodal sarcasm comprehension. Our code and data are available at: this https URL
> 
> ===== AR131 =====
> [文本1]
> Large language models have significantly advanced Multilingual Machine Translation (MMT), yet the broad language coverage, consistent translation quality, and English-centric bias remain open challenges. To address these challenges, we introduce \textbf{LMT}, a suite of \textbf{L}arge-scale \textbf{M}ultilingual \textbf{T}ranslation models centered on both Chinese and English, covering 60 languages and 234 translation directions. During development, we identify a previously overlooked phenomenon
> [文本2]
> Knowledge Graph Foundation Models (KGFMs) are at the frontier for deep learning on knowledge graphs (KGs), as they can generalize to completely novel knowledge graphs with different relational vocabularies. Despite their empirical success, our theoretical understanding of KGFMs remains very limited. In this paper, we conduct a rigorous study of the expressive power of KGFMs. Specifically, we show that the expressive power of KGFMs directly depends on the motifs that are used to learn the relatio
> 
> ===== AR132 =====
> [文本1]
> al. The accuracy is significantly improved with our proposed multi-step retrieval pipeline, achieving an accuracy of 0.66 (>50% improvement). We hope our work will help bridge evaluation gaps and assist in developing more robust and capable RAG systems.
> [文本2]
> results in failures in cost estimation. Building on these insights, we propose a novel method to enable OPE and constrained RL through semi-gradient DICE. Our method ensures accurate cost estimation and achieves state-of-the-art performance on the offline constrained RL benchmark, DSRL.
> 
> ===== AR133 =====
> [文本1]
> s across multiple domains. Our results show substantial performance gains over existing foundation models and supervised baselines, highlighting the efficacy and adaptability of our approach.
> [文本2]
> sing requests in unique ways, sometimes putting in partial effort at each turn and refining on the fly. To evaluate LM performance in realistic settings, prior work simulated users in multi-turn conversations, often prompting an LLM originally trained to be a helpful assistant to act as a user. However, we show that assistant LMs make for poor user simulators, with the surprising finding that better assistants yield worse simulators. Instead, we introduce purpose-built User Language Models (User
> 
> ===== AR134 =====
> [文本1]
> Bio-KGvec2go: Serving up-to-date Dynamic Biomedical Knowledge Graph Embeddings
> [文本2]
> rrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarcity of real-world proofs. We propose an efficient, randomized procedure for synthesizing valid proofs and introduce Template Transformation, a data augmentation technique that enhances the model's ability to handle complex logical expressions. The central evaluation question is whether an LLM has indeed learned to reason. We propose tests to measure the reasoning ability of a black-box LLM. By the
> 
> ===== AR135 =====
> [文本1]
> A mathematical process reward model (PRM) can rank a correct line of code above a faulty alternative yet struggle to locate the first error in a program. How does adaptation change these abilities when mathematical supervision far outweighs data from new domains? We study tool-assisted scientific reasoning and line-level code verification. On Llama, full fine-tuning with a new classifier improves science verification but weakens mathematical step discrimination and code ranking. BalPRM retains t
> [文本2]
> mplex interdependencies and collaborative interactions among the modules. To overcome these limitations, we propose treating the complex RAG pipeline with multiple components as a multi-agent cooperative task, in which each component can be regarded as an RL agent. Specifically, we present MMOA-RAG, Multi-Module joint Optimization Algorithm for RAG, which employs multi-agent reinforcement learning to harmonize all agents' goals toward a unified reward, such as the F1 score of the final answer. E
> 
> ===== AR136 =====
> [文本1]
> t task specific auxiliary or end to end training enabling KEEP to support multiple downstream applications and model architectures. Evaluations on structured EHR from UK Biobank and MIMIC IV demonstrate that KEEP outperforms both traditional and Language Model based approaches in capturing semantic relationships and predicting clinical outcomes. Moreover, KEEP's minimal computational requirements make it particularly suitable for resource constrained environments.
> [文本2]
> 1 accuracy of 84.00%, demonstrating the effectiveness of retrieval, model collaboration, and self-refinement for low-resource Bangla code generation.
> 
> ===== AR137 =====
> [文本1]
> Argument-Based Comparative Question Answering Evaluation Benchmark
> [文本2]
> Collaborative dialogue offers rich insights into students' learning and critical thinking. This is essential for adapting pedagogical agents to students' learning and problem-solving skills in STEM+C settings. While large language models (LLMs) facilitate dynamic pedagogical interactions, potential hallucinations can undermine confidence, trust, and instructional value. Retrieval-augmented generation (RAG) grounds LLM outputs in curated knowledge, but its effectiveness depends on clear semantic
> 
> ===== AR138 =====
> [文本1]
> rios of Kuaishou, a short video recommendation platform with hundreds of millions of daily active users, achieving a 1.39% increase in overall App Stay Time and a 0.196% increase in 7-day user Lifetime(LT7), which are substantial improvements.
> [文本2]
> alignments with MT models is largely limited to exploiting cross-attention in encoder-decoder architectures, yielding poor WA results. In this work, in contrast, we propose TransAlign, a novel word aligner that utilizes the encoder of a massively multilingual MT model. We show that TransAlign not only achieves strong WA performance but substantially outperforms popular WA and state-of-the-art non-WA-based label projection methods in MT-based XLT for token classification.
> 
> ===== AR139 =====
> [文本1]
> pproach. Inspired by cognitive psychology, we introduce Focused Chain-of-Thought (F-CoT), which separates information extraction from the reasoning process. F-CoT first organizes the essential information from a query into a concise, structured context and then guides the model to reason exclusively over this context. By preventing attention to irrelevant details, F-CoT naturally produces shorter reasoning paths. On arithmetic word problems, F-CoT reduces generated tokens by 2-3x while maintaini
> [文本2]
> that they are safe because they fail to understand even simple test prompts. We translate MSTS into ten languages, showing non-English prompts to increase the rate of unsafe model responses. We also show models to be safer when tested with text only rather than multimodal prompts. Finally, we explore the automation of VLM safety assessments, finding even the best safety classifiers to be lacking.
> 
> ===== AR140 =====
> [文本1]
> Multi-turn dialogues between a child and a caregiver are characterized by a property called contingency - that is, prompt, direct, and meaningful exchanges between interlocutors. We introduce ContingentChat, a teacher-student framework that benchmarks and improves multi-turn contingency in a BabyLM trained on 100M words. Using a novel alignment dataset for post-training, BabyLM generates responses that are more grammatical and cohesive. Experiments with adaptive teacher decoding strategies show
> [文本2]
> have their own challenges. To solve these challenges, we propose QA-prompting - a simple prompting method for summarization that utilizes question-answering as an intermediate step prior to summary generation. Our method extracts key information and enriches the context of text to mitigate positional biases and improve summarization in a single LM call per task without requiring fine-tuning or pipelining. Experiments on multiple datasets belonging to different domains using ten state-of-the-art

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "利用余弦相似度统一排序、并以原始查询和候选文档构造列表式排序提示时，这种提示如何充当增强查询？该设计在保持基础嵌入模型效率与表示质量的同时，又可在哪类实际咨询场景中体现应用价值？",
    "answer": "列表式排序提示由原始查询及其候选文档构造，作为携带 top-K 文档信号的增强查询，作用类似传统检索中的伪相关反馈；相关能力在协助临床问诊方面具有实用价值，且该设计能保持基础嵌入模型的效率与表示质量。",
    "quote1": "practical value in assisting clinical consultations. this https URL",
    "quote2": "the listwise ranking prompt, which is constructed from the original query and its candidate documents"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "CASE 在生成条件嵌入时，句子如何影响池化阶段为条件中的词元计算的注意力分数，随后又如何压缩大语言模型文本嵌入的维度？而 HUMA 通过什么架构处理消息、回复和反应，并由哪些组件共同适应群组对话动态？",
    "answer": "CASE 让句子影响池化时为条件中的各词元计算的注意力分数，并学习一个有监督非线性投影来降低基于大语言模型的文本嵌入维度；HUMA 以事件驱动架构处理消息、回复和反应并模拟真实响应时间，由 Router、Action Agent 和 Reflection 三个组件共同适应群组对话动态。",
    "quote1": "where the sentence influences the attention scores computed for the tokens in the condition during pooling",
    "quote2": "an event-driven architecture that handles messages, replies, reactions and introduces realistic response-time simulation"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "对于将任务显式分解用于程序合成的研究，ExeDec 被认为具有很大潜力，但还需要弄清哪些适用时机和原因？在基础模型时代的长文档检索方面，相关综述希望同时提供什么参考资料和前瞻性议程，并列出哪些开放挑战？",
    "answer": "ExeDec 这类任务分解方法被认为对推进程序合成很有潜力，但仍需进一步明确这些策略何时以及为何最有效；相关综述旨在提供整合性参考和前瞻性议程，并指出效率权衡、多模态对齐与忠实性等开放挑战。",
    "quote1": "Our analysis suggests that task decomposition approaches like ExeDec hold significant potential for advancing program synthesis",
    "quote2": "a consolidated reference and a forward-looking agenda for advancing long-document retrieval in the era of foundation models"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "多语言视觉—语言模型综述在语言中立性与文化意识之间发现了什么张力，并指出当前训练方法分别依赖什么手段？多模态讽刺研究发现模型在解释性推理上表现分化、讽刺具有主观性后，为什么主张超越僵化标注，转向多视角且考虑不确定性的建模？",
    "answer": "该综述发现语言中立性（一致的跨语言表示）与文化意识（适应文化语境）之间存在关键张力；当前训练方法主要通过对比学习偏向中立性，而文化意识依赖多样化数据。多模态讽刺研究显示模型在解释性推理上明显分化，且讽刺具有主观性，这挑战了二元标注范式，因此主张采用多视角、考虑不确定性的建模。",
    "quote1": "Current training methods favor neutrality through contrastive learning, while cultural awareness depends on diverse data.",
    "quote2": "moving beyond rigid annotation schemes toward multi-perspective, uncertainty-aware modeling"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "为同时覆盖中英文并缓解多语机器翻译中的广泛覆盖、翻译质量和英语中心偏差问题，LMT 覆盖多少种语言和翻译方向？而关于可泛化到具有不同关系词表的新知识图谱的知识图谱基础模型，其表达能力被证明直接取决于什么？",
    "answer": "LMT 覆盖 60 种语言和 234 个翻译方向；知识图谱基础模型的表达能力直接取决于用于学习关系时所采用的 motifs。",
    "quote1": "covering 60 languages and 234 translation directions",
    "quote2": "we show that the expressive power of KGFMs directly depends on the motifs that are used to learn the relatio"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "所提出的多步检索流程把准确率提高到多少，并带来多大比例的提升？为在离线受限强化学习中启用 OPE 并准确估计成本，基于半梯度的 DICE 方法在哪一基准上取得了最先进性能？",
    "answer": "多步检索流程把准确率提高到 0.66，提升超过 50%；半梯度 DICE 方法在离线受限强化学习基准 DSRL 上达到最先进性能。",
    "quote1": "achieving an accuracy of 0.66 (>50% improvement)",
    "quote2": "Building on these insights, we propose a novel method to enable OPE and constrained RL through semi-gradient DICE."
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "在一项跨多个领域的方法评测中，它相比现有基础模型和有监督基线取得了怎样的结果？在真实的多轮对话评估中，用原本训练成有用助手的语言模型充当模拟用户有什么问题，甚至出现了什么反直觉现象？",
    "answer": "该方法在多个领域相对现有基础模型和有监督基线取得显著性能提升，显示出有效性与适应性；助手型语言模型并不适合模拟用户，而且出现了越强的助手反而成为越差模拟器的反直觉现象。",
    "quote1": "substantial performance gains over existing foundation models and supervised baselines",
    "quote2": "we show that assistant LMs make for poor user simulators, with the surprising finding that better assistants yield worse simulators."
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "Bio-KGvec2go 提供的是哪类持续更新的知识图谱嵌入服务？为应对训练形式化证明时真实证明稀缺这一障碍，研究者提出了怎样的有效证明合成程序和哪项模板变换技术，并把什么作为核心评估问题？",
    "answer": "Bio-KGvec2go 提供持续更新的动态生物医学知识图谱嵌入；为缓解真实证明稀缺，研究者提出一种高效随机程序来合成有效证明，并引入 Template Transformation 数据增强技术以处理复杂逻辑表达式；核心评估问题是 LLM 是否真正学会了推理。",
    "quote1": "Bio-KGvec2go: Serving up-to-date Dynamic Biomedical Knowledge Graph Embeddings",
    "quote2": "the scarcity of real-world proofs. We propose an efficient, randomized procedure for synthesizing valid proofs"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "当数学过程奖励模型面对数学监督远多于新领域数据的情况时，在 Llama 上用新分类器进行全量微调，会分别改善和削弱哪些能力？把由多个组件构成的复杂 RAG 流程视为多智能体协作任务后，MMOA-RAG 采用什么学习方式来协调各代理目标，并以什么作为统一奖励的例子？",
    "answer": "在 Llama 上用新分类器全量微调会改善科学验证，但削弱数学步骤判别和代码排序；MMOA-RAG 采用多智能体强化学习协调各代理目标朝统一奖励靠拢，例如以最终答案的 F1 分数作为奖励。",
    "quote1": "full fine-tuning with a new classifier improves science verification but weakens mathematical step discrimination and code ranking.",
    "quote2": "multi-agent reinforcement learning to harmonize all agents' goals toward a unified reward, such as the F1 score of the final answer."
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "KEEP 在结构化电子健康记录上的评估覆盖哪些数据集，并在哪两类任务表现优于传统和语言模型方法？另一项面向低资源孟加拉语代码生成的方法达到多少准确率，并展示哪三项机制有效？",
    "answer": "KEEP 在来自 UK Biobank 和 MIMIC IV 的结构化电子健康记录上评估，在捕捉语义关系和预测临床结果方面优于传统方法及基于语言模型的方法；低资源孟加拉语代码生成方法达到 84.00% 的准确率，体现了检索、模型协作和自我修正三项机制的有效性。",
    "quote1": "traditional and Language Model based approaches in capturing semantic relationships and predicting clinical outcomes",
    "quote2": "demonstrating the effectiveness of retrieval, model collaboration, and self-refinement for low-resource Bangla code generation."
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "用于论点式比较问答的评估基准名称是什么？在 STEM+C 协作对话中，为了依据学生的学习和问题解决能力调整教学代理，大语言模型可能因什么风险削弱信任与教学价值，而检索增强生成的效果又取决于什么？",
    "answer": "该基准是 Argument-Based Comparative Question Answering Evaluation Benchmark；大语言模型的潜在幻觉会削弱信心、信任和教学价值，而检索增强生成的效果取决于清晰的语义信号。",
    "quote1": "Argument-Based Comparative Question Answering Evaluation Benchmark",
    "quote2": "Retrieval-augmented generation (RAG) grounds LLM outputs in curated knowledge, but its effectiveness depends on clear semantic"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "在拥有数亿日活用户的快手短视频推荐平台上，所提方案使整体应用停留时长和 7 日用户生命周期各提升了多少？与以往主要利用编码器—解码器交叉注意力的方法相比，TransAlign 改用大规模多语翻译模型的哪一部分做词对齐，并在哪项下游任务中超过现有方法？",
    "answer": "整体应用停留时长提升 1.39%，7 日用户生命周期 LT7 提升 0.196%；TransAlign 利用大规模多语翻译模型的编码器，在基于机器翻译的跨语言迁移词元分类任务中超过流行的词对齐方法和最先进的非词对齐标签投影方法。",
    "quote1": "achieving a 1.39% increase in overall App Stay Time and a 0.196% increase in 7-day user Lifetime(LT7)",
    "quote2": "we propose TransAlign, a novel word aligner that utilizes the encoder of a massively multilingual MT model."
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "F-CoT 通过什么方式把信息提取与推理分开，从而在算术文字题上把生成词元减少多少倍？在多模态安全测试中，把 MSTS 翻译成十种语言后，非英语提示会怎样影响不安全回答比例，并且纯文本与多模态提示哪种测试下模型更安全？",
    "answer": "F-CoT 先把查询中的关键信息组织成简洁、结构化的上下文，再让模型仅在该上下文上推理，从而把算术文字题的生成词元减少 2–3 倍；非英语提示会提高模型给出不安全回答的比例，而纯文本提示测试下模型比多模态提示更安全。",
    "quote1": "organizes the essential information from a query into a concise, structured context",
    "quote2": "We translate MSTS into ten languages, showing non-English prompts to increase the rate of unsafe model responses."
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "ContingentChat 用多少词训练的 BabyLM，并通过哪类框架和新对齐数据集来改善多轮连续性、使回答在语法和连贯性上更好？而 QA-prompting 如何在摘要生成前利用问答作为中间步骤，并借此缓解什么偏差且避免哪些额外步骤？",
    "answer": "ContingentChat 使用在 1 亿词上训练的 BabyLM，采用教师—学生框架，并用新的后训练对齐数据集提升多轮连续性，使回答更符合语法且更连贯；QA-prompting 在生成摘要前先用问答提取关键信息并丰富上下文，以缓解位置偏差，同时每个任务只需一次语言模型调用，无需微调或流水线处理。",
    "quote1": "ContingentChat, a teacher-student framework that benchmarks and improves multi-turn contingency in a BabyLM trained on 100M words",
    "quote2": "a simple prompting method for summarization that utilizes question-answering as an intermediate step"
  }
]
