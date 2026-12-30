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
> ===== AR071 =====
> [文本1]
> tly limited. This "token democracy" explains why jailbreaks bypass even extensively safety-trained models and why positional shifts erode prompt effectiveness. Our work systematizes practitioners' tacit knowledge into an architectural critique, showing current alignment approaches create mere preferences, not constraints.
> [文本2]
> Predictive analysis is a cornerstone of modern decision-making, with applications in various domains. Large Language Models (LLMs) have emerged as powerful tools in enabling nuanced, knowledge-intensive conversations, thus aiding in complex decision-making tasks. With the burgeoning expectation to harness LLMs for predictive analysis, there is an urgent need to systematically assess their capability in this domain. However, there is a lack of relevant evaluations in existing studies. To bridge t
> 
> ===== AR072 =====
> [文本1]
> Discriminative Representation learning via Attention-Enhanced Contrastive Learning for Short Text Clustering
> [文本2]
> ion supports several retrieval scenarios including: monolingual retrieval in English, Chinese, Persian, or Russian; cross-language retrieval with English as the query language and one of the other three languages as the document language; and multilingual retrieval, again with English as the query language and relevant documents in all three languages. NeuCLIRBench combines the TREC NeuCLIR track topics of 2022, 2023, and 2024. The 250,128 judgments across approximately 150 queries for the monol
> 
> ===== AR073 =====
> [文本1]
> mMute significantly enhances faithfulness across both CoFaithfulQA and the established ConFiQA benchmark, achieving substantial reductions in reliance on parametric memory. These findings underscore the importance of mitigating internal knowledge dominance and provide a new direction for improving LLM trustworthiness in RAG. All codes are available at this https URL.
> [文本2]
> actable one-layer transformer framework that crucially incorporates both self-attention and MLP modules. By tracking its gradient dynamics, we establish convergence and generalization guarantees that illuminate the ability of knowledge acquisition and extraction. We prove that 1) Transformers can achieve near-optimal training loss during pre-training, signifying effective knowledge acquisition; 2) With a large fine-tuning dataset and specific data multiplicity conditions met, transformers can ac
> 
> ===== AR074 =====
> [文本1]
> s reveals that sparse, interpretable features align more closely with policy-relevant signals.
> These findings underscore the importance of integrating textual and structured signals transparently. For monetary policy forecasting, simpler hybrid models can offer both accuracy and interpretability, delivering actionable insights for researchers and decision-makers.
> [文本2]
> Users often assume that large language models (LLMs) share their cognitive alignment of context and intent, leading them to omit critical information in question-answering (QA) and produce ambiguous queries. Responses based on misaligned assumptions may be perceived as hallucinations. Therefore, identifying possible implicit assumptions is crucial in QA. To address this fundamental challenge, we propose Conditional Ambiguous Question-Answering (CondAmbigQA), a benchmark comprising 2,000 ambiguou
> 
> ===== AR075 =====
> [文本1]
> eration. To this end, we introduce the Retrieval Preference Optimization (RPO), a lightweight and effective alignment method to adaptively leverage multi-source knowledge based on retrieval relevance. An implicit representation of retrieval relevance is derived and incorporated into the reward model to integrate retrieval evaluation and response generation into a single model, solving the problem that previous methods necessitate the additional procedure to assess the retrieval quality. Notably,
> [文本2]
> The LongEval lab focuses on the evaluation of information retrieval systems over time. Two datasets are provided that capture evolving search scenarios with changing documents, queries, and relevance assessments. Systems are assessed from a temporal perspective-that is, evaluating retrieval effectiveness as the data they operate on changes. In its third edition, LongEval featured two retrieval tasks: one in the area of ad-hoc web retrieval, and another focusing on scientific article retrieval. W
> 
> ===== AR076 =====
> [文本1]
> x CBS queries that go well-beyond the capabilities of the existing state-of-the-art.
> [文本2]
> on long-form QA, while requiring orders-of-magnitude fewer parameters. To test human alignment of these metrics rigorously, we introduce DIVER-QA, a new 3000-sample human-annotated benchmark spanning five QA datasets and five candidate LLMs. Our results highlight that inexpensive NLI-based evaluation remains competitive and offer DIVER-QA as an open resource for future metric research.
> 
> ===== AR077 =====
> [文本1]
> s during generation. In contrast, they exhibit a partial ability to revise outputs when explicitly prompted. Our findings underscore the urgent need for more robust methods to guarantee contextual security.
> [文本2]
> As large language models (LLMs) become increasingly embedded in software engineering workflows, a critical capability remains underexplored: generating correct code that enables cross-programming-language (CPL) interoperability. This skill is essential for building complex systems that integrate components written in multiple languages via mechanisms like inter-process communication (IPC). To bridge this gap, we present CrossPL, the first benchmark designed to systematically evaluate LLMs' abili
> 
> ===== AR078 =====
> [文本1]
> or personalising conversational agents and investigates the construction of stable, personalised lexical profiles as a basis for lexical alignment. Specifically, we varied the amounts of transcribed spoken data used for construction as well as the number of items included in the profiles per part-of-speech (POS) category and evaluated profile performance across time using recall, coverage, and cosine similarity metrics. It was shown that smaller and more compact profiles, created after 10 min of
> [文本2]
> ent and reliable program synthesis framework.
> 
> ===== AR079 =====
> [文本1]
> sets a new state of the art on the Massive Text Embedding Benchmark (MTEB) and outperforms all models up to its size on a range of generative tasks. By scaling up further, GritLM 8x7B outperforms all open generative language models that we tried while still being among the best embedding models. Notably, we find that GRIT matches training on only generative or embedding data, thus we can unify both at no performance loss. Among other benefits, the unification via GRIT speeds up Retrieval-Augment
> [文本2]
> mmerce datasets, OTTO (1.86M items) and MegaMarket (1.66M items), pool-and-resample improves test Recall@20 over tuned gBCE by 18% and 32%, respectively. When given the same matrix-multiplication cost per training step, it also outperforms top-k selection from the same pool. Compared with full softmax, it improves Recall@20 by 4--5% while using less than a quarter of its training time, with MRR@20 comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the class
> 
> ===== AR080 =====
> [文本1]
> ainable and inclusive artificial intelligence.
> [文本2]
> Retrieval-Augmented Generation (RAG) has emerged as a powerful framework to improve factuality in large language models (LLMs) by grounding their outputs in retrieved documents. However, ensuring perfect retrieval of relevant information remains challenging, and when irrelevant content is passed downstream to an LLM, it can lead to hallucinations. In this work, we propose Finetune-RAG, a simple and effective fine-tuning approach that features the first-of-its-kind RAG training dataset constructe
> 
> ===== AR081 =====
> [文本1]
> benchmarks and tasks) and real-world deployment (e.g., software-related code tasks), including code correctness, security, contextual awareness of large codebases, and integration with development workflows, and map promising research directions to practical needs. Last, we conduct a series of experiments to provide a comprehensive analysis of code pre-training, supervised fine-tuning, and reinforcement learning, covering scaling law, framework selection, hyperparameter sensitivity, model archit
> [文本2]
> or among those evaluated.
> 
> ===== AR082 =====
> [文本1]
> re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set.
> [文本2]
> Implicature in Interaction: Understanding Implicature Improves Alignment in Human-LLM Interaction
> 
> ===== AR083 =====
> [文本1]
> ing in personalized dialogues. Additionally, we propose TaciTree, a novel hierarchical tree framework that structures conversation history into multiple levels of summarization. Instead of brute-force searching all data, TaciTree enables an efficient, level-based retrieval process where models refine their search by progressively selecting relevant details. Our experiments demonstrate that TaciTree significantly improves the ability of LLMs to reason over long-term conversations with implicit co
> [文本2]
> lding on this insight, we propose COTHINK, a simple two-stage pipeline: an instruct model drafts a brief outline, and a thinking model expands it. On GSM8K, MATH500, and AIME24, COTHINK cuts token usage by 21.1% while keeping accuracy on four thinking models, and remains competitive with strong efficiency baselines.
> 
> ===== AR084 =====
> [文本1]
> The rapid advancements in Large Language Models (LLMs) have unlocked transformative possibilities in natural language processing, particularly within the financial sector. Financial data is often embedded in intricate relationships across textual content, numerical tables, and visual charts, posing challenges that traditional methods struggle to address effectively. However, the emergence of LLMs offers new pathways for processing and analyzing this multifaceted data with increased efficiency an
> [文本2]
> ntire graphs. Through comprehensive experiments on 31 diverse benchmarks spanning transductive, inductive, and cross-domain settings, we demonstrate consistent state-of-the-art performance with minimal adaptation, improving the prediction performance by up to 35\% compared to the strongest baselines.

---

## 顾问答复

[
  {
    "pid": "AR071",
    "usable": true,
    "query": "为什么即使经过广泛安全训练的大语言模型仍可能被越狱、且提示位置变化会削弱效果；而在把大语言模型用于预测分析时，为什么又亟需系统评估其能力？",
    "answer": "前者可由“token democracy”解释，现有对齐方式形成的只是偏好而不是约束，因此越狱及提示位置变化仍会削弱效果；后者是因为预测分析是决策基石，大语言模型虽能支持复杂决策，但现有研究缺乏相关评估，需要系统检验其在该领域的能力。",
    "quote1": "\"token democracy\" explains why jailbreaks bypass even extensively safety-trained models",
    "quote2": "there is an urgent need to systematically assess their capability in this domain."
  },
  {
    "pid": "AR072",
    "usable": true,
    "query": "一种面向短文本聚类的判别性表示学习通过什么增强的对比学习实现；而若在NeuCLIRBench中考察相关检索场景，该基准的单语检索覆盖哪些语言、又合并了哪些年份的TREC主题？",
    "answer": "该类表示学习是通过注意力增强的对比学习进行的判别性表示学习，用于短文本聚类；NeuCLIRBench的单语检索覆盖英语、中文、波斯语和俄语，并合并2022、2023和2024年的TREC NeuCLIR主题。",
    "quote1": "Discriminative Representation learning via Attention-Enhanced Contrastive Learning for Short Text Clustering",
    "quote2": "monolingual retrieval in English, Chinese, Persian, or Russian"
  },
  {
    "pid": "AR073",
    "usable": true,
    "query": "为提升RAG忠实性，mMute在哪些问答基准上增强了忠实度、减少了对哪类记忆的依赖；而包含自注意力和MLP模块的单层Transformer在预训练阶段达到接近最优训练损失说明了什么？",
    "answer": "mMute在CoFaithfulQA和ConFiQA上均显著提升忠实度，并大幅减少对参数记忆的依赖；对单层Transformer的梯度动态分析表明，其预训练时能达到接近最优的训练损失，意味着实现了有效的知识获取。",
    "quote1": "mMute significantly enhances faithfulness across both CoFaithfulQA and the established ConFiQA benchmark",
    "quote2": "Transformers can achieve near-optimal training loss during pre-training, signifying effective knowledge acquisition"
  },
  {
    "pid": "AR074",
    "usable": true,
    "query": "在货币政策预测中，稀疏且可解释的特征为何更贴近政策相关信号、简单混合模型为何仍有价值；在问答交互中，用户默认双方共享语境与意图的认知时为何会出问题，识别隐含假设又为何关键？",
    "answer": "稀疏且可解释的特征更贴近政策相关信号，同时应透明地整合文本与结构化信号；简单混合模型可兼顾准确性和可解释性，为研究者和决策者提供可行动洞见。问答中用户可能因认知不对齐而省略关键信息、形成歧义查询，相关回答会被视为幻觉，因此识别可能的隐含假设很关键。",
    "quote1": "sparse, interpretable features align more closely with policy-relevant signals.",
    "quote2": "identifying possible implicit assumptions is crucial in QA."
  },
  {
    "pid": "AR075",
    "usable": true,
    "query": "RPO如何把检索质量评估与答案生成合到一起，从而省去什么；而LongEval如何从时间角度评估检索系统，第三版又包含哪两类检索任务？",
    "answer": "RPO把检索相关性的隐式表示纳入奖励模型，将检索评估与响应生成整合进单一模型，省去此前额外评估检索质量的步骤；LongEval按数据随时间变化来考察检索有效性，第三版包含ad-hoc网页检索和科学文章检索两类任务。",
    "quote1": "integrate retrieval evaluation and response generation into a single model",
    "quote2": "Systems are assessed from a temporal perspective-that is, evaluating retrieval effectiveness as the data they operate on changes."
  },
  {
    "pid": "AR076",
    "usable": true,
    "query": "当CBS查询已经超出既有最先进方法的能力时，为严格检验长文本问答指标与人类偏好的对齐，DIVER-QA给出了多少样本、覆盖了哪些范围，并发现哪种低成本评估仍具竞争力？",
    "answer": "CBS查询确实超出既有最先进方法的能力；DIVER-QA是含3000个人工标注样本的基准，横跨5个问答数据集和5个候选LLM，并表明廉价的基于NLI的评估仍然具有竞争力。",
    "quote1": "queries that go well-beyond the capabilities of the existing state-of-the-art.",
    "quote2": "we introduce DIVER-QA, a new 3000-sample human-annotated benchmark spanning five QA datasets and five candidate LLMs."
  },
  {
    "pid": "AR077",
    "usable": true,
    "query": "大语言模型在明确提示时对输出只能进行何种程度的修正，因此为何需要更强健的上下文安全保障；在软件工程中，CrossPL要系统评估的跨语言互操作能力又具体指什么？",
    "answer": "模型即使在明确提示下也只表现出部分修正输出的能力，因此亟需更稳健的方法保障上下文安全；CrossPL关注生成能使跨编程语言互操作的代码，以支持通过进程间通信等机制整合多语言组件的复杂系统。",
    "quote1": "they exhibit a partial ability to revise outputs when explicitly prompted",
    "quote2": "generating correct code that enables cross-programming-language (CPL) interoperability"
  },
  {
    "pid": "AR078",
    "usable": false,
    "reason": "可用的程序合成信息只剩残缺短语，与个性化词汇档案的结论也无法建立自然联系。"
  },
  {
    "pid": "AR079",
    "usable": true,
    "query": "统一生成与嵌入训练的GRIT在性能不损失方面有什么特点；在OTTO和MegaMarket的电商检索中，池化重采样策略相对调优后的gBCE以及同成本下的top-k选择又表现如何？",
    "answer": "GRIT只训练生成数据或嵌入数据时表现相当，因此可无损统一两类训练；在OTTO和MegaMarket上，池化重采样相对调优gBCE把测试Recall@20分别提高18%和32%，在相同矩阵乘法成本下也优于从同一候选池做top-k选择。",
    "quote1": "GRIT matches training on only generative or embedding data, thus we can unify both at no performance loss.",
    "quote2": "pool-and-resample improves test Recall@20 over tuned gBCE by 18% and 32%, respectively."
  },
  {
    "pid": "AR080",
    "usable": false,
    "reason": "关于可持续与包容人工智能的内容仅为句尾碎片，无法与RAG微调方法的事实构成自然且可核验的同一问题。"
  },
  {
    "pid": "AR081",
    "usable": false,
    "reason": "关于代码任务评估的片段虽含较多事实，但另一处仅剩句尾短语，缺少可表述对象或结论，无法共同支撑问题。"
  },
  {
    "pid": "AR082",
    "usable": false,
    "reason": "一处讨论检索分数披露与高斯噪声条件，另一处仅有关于含意理解改善人机对齐的标题，二者无法自然结合为同时依赖具体事实的可核验问题。"
  },
  {
    "pid": "AR083",
    "usable": true,
    "query": "TaciTree如何利用分层结构改进长时对话中的检索；COTHINK的两阶段流程分别由哪类模型完成什么，并在哪些数学基准上节省了多少token而保持准确率？",
    "answer": "TaciTree把对话历史组织成多层摘要，并采用按层级推进的检索，让模型逐步选择相关细节；COTHINK先由指令模型起草简要提纲，再由思考模型扩写，在GSM8K、MATH500和AIME24上把token用量减少21.1%，同时在四个思考模型上保持准确率。",
    "quote1": "TaciTree enables an efficient, level-based retrieval process where models refine their search",
    "quote2": "an instruct model drafts a brief outline, and a thinking model expands it."
  },
  {
    "pid": "AR084",
    "usable": true,
    "query": "金融数据横跨文本、数值表和可视图表并形成复杂关系时，大语言模型为何提供了新路径；而在涵盖转导、归纳和跨域设置的31个基准上，对整图进行预测相对最强基线最多提升了多少？",
    "answer": "金融数据往往嵌入在文本内容、数值表和可视图表之间的复杂关系中，传统方法难以有效处理，而大语言模型为更高效地处理和分析这种多面数据提供了新路径；在覆盖转导、归纳和跨域设置的31个多样基准上，该方法以极少适配取得一致的SOTA表现，预测性能相对最强基线最高提升35%。",
    "quote1": "Financial data is often embedded in intricate relationships across textual content, numerical tables, and visual charts",
    "quote2": "31 diverse benchmarks spanning transductive, inductive, and cross-domain settings"
  }
]
