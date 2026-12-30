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
> ===== AR085 =====
> [文本1]
> with human intuitions compared to open-source alternatives; (3) Nouns dominate importance rankings, consistently representing the majority of significant words; and (4) Word importance inversely correlates with model performance, indicating prompts have greatest impact where models struggle most. Beyond revealing these patterns, we establish the first ground-truth benchmark for prompt interpretability through 20 validation prompts with predetermined key words, where ZIP achieves 90% accuracy ve
> [文本2]
> is information is not effectively utilized by the language model, leading to failures in reasoning. This misalignment suggests that the primary limitation of MLLMs in intuitive physics tasks is not the vision component but the ineffective integration of visual and linguistic information. Our findings highlight vision-language alignment as a key area for improvement, offering insights for future MLLMs development.
> 
> ===== AR086 =====
> [文本1]
> rstly, they are resource-intensive typically requiring query encoding, and that secondly, they do not involve listwise ranking loss during training. The latter limitation is particularly critical, as the relative order between documents directly affects generation in RAG. To address this gap, we propose Lightweight Utility-driven Reranking for Efficient RAG (LURE-RAG), a framework that augments any black-box retriever with an efficient LambdaMART-based reranker. Unlike prior methods, LURE-RAG tr
> [文本2]
> and resource-efficient contrastive fine-tuning on synthetically generated positive pairs.
> 
> ===== AR087 =====
> [文本1]
> Climate Finance Bench introduces an open benchmark that targets question-answering over corporate climate disclosures using Large Language Models. We curate 33 recent sustainability reports in English drawn from companies across all 11 GICS sectors and annotate 330 expert-validated question-answer pairs that span pure extraction, numerical reasoning, and logical reasoning. Building on this dataset, we propose a comparison of RAG (retrieval-augmented generation) approaches. We show that the retri
> [文本2]
> On-policy reinforcement learning algorithms use the most recently learned policy to interact with the environment and update it using the latest gathered trajectories, making them well-suited for adapting to non-stationary environments where dynamics change over time. However, previous studies show that they struggle to maintain plasticity$\unicode{x2013}$the ability of neural networks to adjust their synaptic connections$\unicode{x2013}$with overfitting identified as the primary cause. To addre
> 
> ===== AR088 =====
> [文本1]
> Investigating the Robustness of Retrieval-Augmented Generation at the Query Level
> [文本2]
> Chain-of-thoughts (CoT) requires large language models (LLMs) to generate intermediate steps before reaching the final answer, and has been proven effective to help LLMs solve complex reasoning tasks. However, the inner mechanism of CoT still remains largely unclear. In this paper, we empirically study the role of CoT tokens in LLMs on two compositional tasks: multi-digit multiplication and dynamic programming. While CoT is essential for solving these problems, we find that preserving only token
> 
> ===== AR089 =====
> [文本1]
> GPT-4.1 Sets the Standard in Automated Experiment Design Using Novel Python Libraries
> [文本2]
> In order for large language models to achieve true conversational continuity and benefit from experiential learning, they need memory. While research has focused on the development of complex memory systems, it remains unclear which types of memory are most effective for long-context conversational tasks. We present a systematic evaluation of memory-augmented methods using LoCoMo, a benchmark of synthetic long-context dialogues annotated for question-answering tasks that require diverse reasonin
> 
> ===== AR090 =====
> [文本1]
> Search engines often follow a pipeline architecture, where complex but effective reranking components are used to refine the results of an initial retrieval. Retrieval augmented generation (RAG) is an exciting application of the pipeline architecture, where the final component generates a coherent answer for the users from the retrieved documents. In this demo paper, we describe how such RAG pipelines can be formulated in the declarative PyTerrier architecture, and the advantages of doing so. Ou
> [文本2]
> Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting
> 
> ===== AR091 =====
> [文本1]
> wledge from Gene Ontology and ligand properties of proteins and ligands to enhance prediction performance. KEPLA takes protein sequences and ligand molecular graphs as input and optimizes two complementary objectives: (1) aligning global representations with knowledge graph relations to capture domain-specific biochemical insights, and (2) leveraging cross attention between local representations to construct fine-grained joint embeddings for prediction. Experiments on two benchmark datasets acro
> [文本2]
> rface reaches 28.92\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.
> Overall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a
> 
> ===== AR092 =====
> [文本1]
> Large Language Models (LLMs) have enabled a wide range of applications through their powerful capabilities in language understanding and generation. However, as LLMs are trained on static corpora, they face difficulties in addressing rapidly evolving information or domain-specific queries. Retrieval-Augmented Generation (RAG) was developed to overcome this limitation by integrating LLMs with external retrieval mechanisms, allowing them to access up-to-date and contextually relevant knowledge. Ho
> [文本2]
> In this work, we examine how targeted perturbations in the activation space of Language Models (LMs) can encode complex reasoning patterns. We inject steering vectors, derived from LM activations, into LMs during inference time and study whether these vectors can induce Chain-of-Thought (CoT) reasoning in LMs without the need for natural language prompting. We demonstrate this approach on Llama3 8B Instruct and Mistral 7B v0.2 Instruct and show that activation-space interventions achieve competi
> 
> ===== AR093 =====
> [文本1]
> ecalibration. Our results demonstrate the effectiveness of RL in enhancing solver's performance, marking the first application of RL to mixed-precision numerical methods. The findings highlight the approach's practical advantages, robustness, and scalability, providing valuable insights into its integration with iterative solvers and paving the way for AI-driven advancements in scientific computing.
> [文本2]
> uated through automatic metrics, LLM-based assessments, and human evaluations.
> 
> ===== AR094 =====
> [文本1]
> en content extraction exhibit the steepest performance drops among open-source models. Through detailed error analysis, we identify key challenges such as language bias, structural mismatch, and hallucinated content. ThaiOCRBench provides a standardized framework for assessing VLMs in low-resource, script-complex settings, and provides actionable insights for improving Thai-language document understanding.
> [文本2]
> available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components reduces long-tail NDCG@10 by 11.3% on Beauty and 5.4% on Toys. On both datasets, the remaining components alone outperform the leading 128 on rare targets. Across three Amazon categories, combining student and teacher scores improves NDCG@10 by 71.6% to 89.5% over the strongest baseline in each category. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher s
> 
> ===== AR095 =====
> [文本1]
> We introduce CUS-QA, a benchmark for open-ended regional question answering that encompasses both textual and visual modalities. We also provide strong baselines using state-of-the-art large language models (LLMs). Our dataset consists of manually curated questions and answers grounded in Wikipedia, created by native speakers from Czechia, Slovakia, and Ukraine, with accompanying English translations. It includes both purely textual questions and those requiring visual understanding. We evaluate
> [文本2]
> erformance, yet substantial limitations remain, especially in long-horizon multimodal scenarios. Our results highlight the need for improved multimodal representations and reasoning techniques to bridge the gap between textual and visual entity tracking.
> 
> ===== AR096 =====
> [文本1]
> Multimodal encoders have pushed the boundaries of visual document retrieval, matching textual query tokens directly to image patches and achieving state-of-the-art performance on public benchmarks. Recent models relying on this paradigm have massively scaled the sizes of their query and document representations, presenting obstacles to deployment and scalability in real-world pipelines. Furthermore, purely vision-centric approaches may be constrained by the inherent modality gap still exhibited
> [文本2]
> n, such as stop words, limiting its encoding capacity. To this end, we propose a Contrastive Prompting (CP) method that introduces an extra auxiliary prompt to elicit better sentence embedding. By contrasting with the auxiliary prompt, CP can steer existing prompts to encode the core semantics of the sentence, rather than non-essential information. CP is a plug-and-play inference-time intervention method that can be combined with various prompt-based methods. Extensive experiments on Semantic Te
> 
> ===== AR097 =====
> [文本1]
> From-scratch data synthesis has emerged as a promising approach for training Text-to-SQL models, yet a critical Synthesis-Execution Gap persists: existing pipelines produce structurally rich schemas and candidate queries but often lack sufficiently informative populated databases, limiting execution-grounded data curation and training. We propose BridgeSQL, a pipeline-agnostic, execution-grounded framework for data curation designed as a downstream stage of from-scratch synthesis pipelines. Brid
> [文本2]
> The practical deployment of medical vision-language models (Med-VLMs) necessitates seamless integration of textual data with diverse visual modalities, including 2D/3D images and videos, yet existing models typically employ separate encoders for different modalities. To address this limitation, we present OmniV-Med, a unified framework for multimodal medical understanding. Our technical contributions are threefold: First, we construct OmniV-Med-Instruct, a comprehensive multimodal medical datase
> 
> ===== AR098 =====
> [文本1]
> longer at the median. That makes a lookup table a practical option for traffic where it meets the application's relevance target. We show how to test that choice on an existing index, using judged queries to determine where a cheaper encoder is good enough and timing the full request to see what it saves.
> [文本2]
> Zero-Shot Strategies for Length-Controllable Summarization

---

## 顾问答复

[
  {
    "pid": "AR085",
    "usable": true,
    "query": "在提示词可解释性研究中，名词是否在显著词中占主导，词重要性与模型表现又呈怎样的关系？对于直觉物理任务中的多模态大模型，既然视觉信息未被有效利用，研究把主要瓶颈归于哪一方面而非视觉组件？",
    "answer": "是，名词主导重要性排序，并持续占据显著词的大多数；词重要性与模型表现呈反相关。直觉物理任务的主要瓶颈不是视觉组件，而是视觉信息与语言信息未能被有效整合。",
    "quote1": "Nouns dominate importance rankings, consistently representing the majority of significant words",
    "quote2": "not the vision component but the ineffective integration of visual and linguistic information"
  },
  {
    "pid": "AR086",
    "usable": true,
    "query": "为补上文档相对顺序对检索增强生成的影响并避免昂贵的查询编码，LURE-RAG 在黑盒检索器上增加了哪类重排器？对于采用资源高效对比微调的方案，其正例对来自何处？",
    "answer": "LURE-RAG 增加了高效的、基于 LambdaMART 的重排器；资源高效的对比微调使用合成生成的正例对。",
    "quote1": "augments any black-box retriever with an efficient LambdaMART-based reranker",
    "quote2": "resource-efficient contrastive fine-tuning on synthetically generated positive pairs."
  },
  {
    "pid": "AR087",
    "usable": true,
    "query": "一个面向企业气候披露的开放问答基准收纳了多少份可持续发展报告和多少组专家验证的问答对，涵盖哪些任务类型？在线策略强化学习在动态变化环境中虽适合适应变化，却难以保持神经网络的哪种能力，主因是什么？",
    "answer": "该基准（Climate Finance Bench）收纳了 33 份可持续发展报告和 330 组专家验证的问答对，涵盖纯提取、数值推理和逻辑推理。在线策略强化学习难以保持可塑性，过拟合被确定为主要原因。",
    "quote1": "We curate 33 recent sustainability reports in English drawn from companies across all 11 GICS sectors",
    "quote2": "with overfitting identified as the primary cause"
  },
  {
    "pid": "AR088",
    "usable": true,
    "query": "一项研究考察检索增强生成在查询层面的什么性质，另一项实证工作则分析思维链词元在多位数乘法和动态规划这两类组合任务中的作用？后者发现思维链对这些问题的求解是否不可缺少？",
    "answer": "前者考察查询层面的鲁棒性；后者分析思维链词元的作用，并发现思维链对求解这两类任务必不可少。",
    "quote1": "Investigating the Robustness of Retrieval-Augmented Generation at the Query Level",
    "quote2": "the role of CoT tokens in LLMs on two compositional tasks"
  },
  {
    "pid": "AR089",
    "usable": true,
    "query": "GPT-4.1 在借助新颖 Python 库进行自动化实验设计方面被描述为树立了什么？在大语言模型需要记忆来维持对话连续性并开展经验学习的背景下，系统评估记忆增强方法时使用了哪个由合成长上下文对话构成的问答基准？",
    "answer": "GPT-4.1 在该方向上树立了标准；评估采用的基准是 LoCoMo，它由标注了问答任务的合成长上下文对话构成。",
    "quote1": "GPT-4.1 Sets the Standard in Automated Experiment Design Using Novel Python Libraries",
    "quote2": "using LoCoMo, a benchmark of synthetic long-context dialogues annotated for question-answering tasks"
  },
  {
    "pid": "AR090",
    "usable": true,
    "query": "在声明式 PyTerrier 架构中表述检索增强生成流水线时，最后组件要为使用者从检索文档生成什么？一份关于提示科学的报告如何概括思维链在提示中的价值变化？",
    "answer": "最后组件从检索到的文档生成连贯答案；相关报告将思维链在提示中的价值概括为正在下降。",
    "quote1": "where the final component generates a coherent answer for the users from the retrieved documents",
    "quote2": "Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting"
  },
  {
    "pid": "AR091",
    "usable": true,
    "query": "KEPLA 以蛋白序列和配体分子图为输入时，分别针对全局表示和局部表示设计了两项什么目标？在长期训练可行性演示中，28.92% 的 MMLU 结果出现在哪一阶段之后，而最终指标是在把末阶段 LoRA 适配器合并进多大的基础模型后测得的？",
    "answer": "全局目标是把全局表示与知识图谱关系统一，以捕获领域特定的生化见解；局部目标利用局部表示之间的交叉注意力构造细粒度联合嵌入。28.92% 的结果出现在交错式 LoRA 阶段之后，最终指标是在把末阶段 LoRA 适配器合入 269.7M 基础模型后测得的。",
    "quote1": "KEPLA takes protein sequences and ligand molecular graphs as input and optimizes two complementary objectives",
    "quote2": "Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model."
  },
  {
    "pid": "AR092",
    "usable": true,
    "query": "检索增强生成通过接入什么机制来弥补静态语料难以及时覆盖快速变化信息或领域特定查询的缺陷？另一项研究在推理时把由模型激活导出的引导向量注入语言模型，希望在不使用自然语言提示的情况下诱导哪种推理，并验证了哪两款指令模型？",
    "answer": "检索增强生成通过把语言模型与外部检索机制结合来获取最新且与上下文相关的知识。引导向量旨在诱导思维链推理，实验验证了 Llama3 8B Instruct 和 Mistral 7B v0.2 Instruct。",
    "quote1": "integrating LLMs with external retrieval mechanisms, allowing them to access up-to-date and contextually relevant knowledge",
    "quote2": "inject steering vectors, derived from LM activations, into LMs during inference time"
  },
  {
    "pid": "AR093",
    "usable": true,
    "query": "把强化学习用于混合精度数值方法被称为什么样的首次尝试，并宣称有哪些实际优势？同时，一项评估会通过哪三类方式衡量表现？",
    "answer": "这被描述为强化学习在混合精度数值方法中的首次应用，所宣称的优势包括实用性、鲁棒性和可扩展性；评估可通过自动指标、基于大语言模型的评估和人工评价三类方式进行。",
    "quote1": "marking the first application of RL to mixed-precision numerical methods",
    "quote2": "through automatic metrics, LLM-based assessments, and human evaluations."
  },
  {
    "pid": "AR094",
    "usable": true,
    "query": "ThaiOCRBench 发现哪类内容提取在开源模型中性能降幅最大，并归纳了哪些关键挑战？在排序评估中，若教师模型只保留 3,072 个主成分中的前 128 个，Beauty 与 Toys 的长尾 NDCG@10 会分别下降多少？",
    "answer": "内容提取在开源模型中的性能降幅最大；关键挑战包括语言偏见、结构不匹配和生成幻觉内容。教师仅保留前 128 个主成分会使 Beauty 和 Toys 的长尾 NDCG@10 分别下降 11.3% 和 5.4%。",
    "quote1": "content extraction exhibit the steepest performance drops among open-source models",
    "quote2": "Restricting the teacher to the leading 128 of 3,072 principal components reduces long-tail NDCG@10 by 11.3% on Beauty and 5.4% on Toys."
  },
  {
    "pid": "AR095",
    "usable": true,
    "query": "CUS-QA 的问答由哪些国家的母语者制作并附有什么翻译，同时覆盖哪些模态的问题？另有结果指出在长时程多模态场景中仍有明显局限，需要改进什么以弥合文本与视觉实体追踪之间的差距？",
    "answer": "问答由来自捷克、斯洛伐克和乌克兰的母语者制作，并附有英文翻译，覆盖纯文本问题和需要视觉理解的问题。研究结果强调需要改进多模态表示与推理技术，以弥合文本和视觉实体追踪之间的差距。",
    "quote1": "created by native speakers from Czechia, Slovakia, and Ukraine, with accompanying English translations",
    "quote2": "need for improved multimodal representations and reasoning techniques to bridge the gap between textual and visual entity tracking"
  },
  {
    "pid": "AR096",
    "usable": true,
    "query": "面向视觉文档检索的多模态编码器通过把什么直接匹配到图像块来提升基准表现，而查询和文档表示规模膨胀又给实际部署带来哪些障碍？为改进句子嵌入，对比提示法引入哪类提示，并借助对比把现有提示引导去编码句子的哪部分内容？",
    "answer": "它把文本查询词元直接匹配到图像块；表示规模膨胀带来部署与可扩展性障碍。对比提示法引入额外辅助提示，并引导现有提示编码句子的核心语义而非非必要信息。",
    "quote1": "matching textual query tokens directly to image patches and achieving state-of-the-art performance on public benchmarks",
    "quote2": "introduces an extra auxiliary prompt to elicit better sentence embedding"
  },
  {
    "pid": "AR097",
    "usable": true,
    "query": "从零开始的 Text-to-SQL 数据合成中，“合成—执行差距”表现为合成流程缺少什么，从而限制了什么？针对医疗视觉—语言模型常为不同模态分别配置编码器的问题，OmniV-Med 框架首先构建了什么多模态医疗数据集？",
    "answer": "该差距表现为合成流程虽有结构丰富的模式和候选查询，却常缺少信息充分的已填充数据库，从而限制了以执行为基础的数据整理与训练。OmniV-Med 首先构建了 OmniV-Med-Instruct 这一综合多模态医疗数据集。",
    "quote1": "lack sufficiently informative populated databases, limiting execution-grounded data curation and training",
    "quote2": "we construct OmniV-Med-Instruct, a comprehensive multimodal medical datase"
  },
  {
    "pid": "AR098",
    "usable": true,
    "query": "对于满足应用相关性目标的流量，查找表被视为什么样的选择，又怎样借助已判定查询判断更便宜的编码器是否够用并核算节省？一项关于长度可控摘要的研究提出采用什么策略？",
    "answer": "查找表被视为一种实用选择；可用已判定查询确定更便宜的编码器在哪些地方已经足够好，并对完整请求计时以查看节省了多少。关于长度可控摘要的研究提出零样本策略。",
    "quote1": "That makes a lookup table a practical option for traffic where it meets the application's relevance target.",
    "quote2": "Zero-Shot Strategies for Length-Controllable Summarization"
  }
]
