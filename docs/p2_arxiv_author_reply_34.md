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
> ===== AR463 =====
> [文本1]
> l to unseen target lengths. Experiments on two widely used news-summarization benchmarks validate these findings.
> [文本2]
> verall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead.
> 
> ===== AR464 =====
> [文本1]
> , we take a radical step towards building a more human-like conversational agent by integrating proactive dialogue systems with long-term memory into a unified framework. Specifically, we define a novel task named Memory-aware Proactive Dialogue (MapDia). By decomposing the task, we then propose an automatic data construction method and create the first Chinese Memory-aware Proactive Dataset (ChMapData). Furthermore, we introduce a joint framework based on Retrieval Augmented Generation (RAG), f
> [文本2]
> Vision Language Models Cannot Plan, but Can They Formalize?
> 
> ===== AR465 =====
> [文本1]
> ights into the potential harms of KE algorithms, e.g., via performance evaluations on benchmarks, we argue little is understood as to why such destructive failures occur. Is it possible KE methods distort representations of concepts beyond the targeted fact, hence hampering abilities at broad? If so, what is the extent of this distortion? Motivated by such questions, we define a novel synthetic task wherein a Transformer is trained from scratch to internalize a "structured" knowledge graph. The
> [文本2]
> SQuARE: Sequential Question Answering Reasoning Engine for Enhanced Chain-of-Thought in Large Language Models
> 
> ===== AR466 =====
> [文本1]
> LongEval at CLEF 2025: Longitudinal Evaluation of IR Systems on Web and Scientific Data
> [文本2]
> We present ThaiOCRBench, the first comprehensive benchmark for evaluating vision-language models (VLMs) on Thai text-rich visual understanding tasks. Despite recent progress in multimodal modeling, existing benchmarks predominantly focus on high-resource languages, leaving Thai underrepresented, especially in tasks requiring document structure understanding. ThaiOCRBench addresses this gap by offering a diverse, human-annotated dataset comprising 2,808 samples across 13 task categories. We evalu
> 
> ===== AR467 =====
> [文本1]
> alone. More broadly, our findings suggest that explicitly modeling dense local dependencies constitutes an important design principle for developing stable, efficient, and scalable long-context transformer architectures for autoregressive language modeling.
> [文本2]
> r context. Our approach combines semantic search and curated educational sources to retrieve valuable reference materials. Experimental results in a science education dataset demonstrate that our system achieves an improvement in grading accuracy compared to baseline LLM approaches. The findings suggest that RAG-enhanced grading systems can serve as reliable support with efficient performance gains.
> 
> ===== AR468 =====
> [文本1]
> noisy inputs, leading to misalignment between the modalities. In this work, we propose a novel vision-text alignment method, AlignVLM, that maps visual features to a weighted average of LLM text embeddings. Our approach leverages the linguistic priors encoded by the LLM to ensure that visual features are mapped to regions of the space that the LLM can effectively interpret. AlignVLM is particularly effective for document understanding tasks, where scanned document images must be accurately mappe
> [文本2]
> which necessitate learning relation representations based on, e.g., how triples of relations interact with each other. Finally, we empirically validate our theoretical findings, showing that the use of richer motifs results in better performance on a wide range of datasets drawn from different domains.
> 
> ===== AR469 =====
> [文本1]
> ing these findings together, we aim to clarify what these systems share as a generative paradigm. We close with a brief outlook on how this paradigm might support interactive worlds that evolve during use and physical workflows that adapt to new observations.
> [文本2]
> ark designed to assess the fact-checking capabilities of LLMs and MLLMs across diverse real-world tasks, including Knowledge Validation, Rumor Detection, and Event Verification. RealFactBench consists of 6K high-quality claims drawn from authoritative sources, encompassing multimodal content and diverse domains. Our evaluation framework further introduces the Unknown Rate (UnR) metric, enabling a more nuanced assessment of models' ability to handle uncertainty and balance between over-conservati
> 
> ===== AR470 =====
> [文本1]
> Information retrieval plays a crucial role in resource localization. Current dense retrievers retrieve the relevant documents within a corpus via embedding similarities, which compute similarities between dense vectors mainly depending on word co-occurrence between queries and documents, but overlook the real query intents.
> Thus, they often retrieve numerous irrelevant documents. Particularly in the scenarios of complex queries such as \emph{negative-constraint queries}, their retrieval performa
> [文本2]
> Automatic post-editing (APE) aims to correct errors in machine-translated text, enhancing translation quality, while reducing the need for human intervention. Despite advances in neural machine translation (NMT), the development of effective APE systems has been hindered by the lack of large-scale multilingual datasets specifically tailored to NMT outputs. To address this gap, we present and release LangMark, a new human-annotated multilingual APE dataset for English translation to seven languag
> 
> ===== AR471 =====
> [文本1]
> nsuring more stable and geometrically well-defined feature distributions. Empirical evaluations demonstrated that the structured intervention reduced anisotropy, leading to improved representation compactness while preserving semantic fidelity across transformer layers. Clustering analyses indicated that token embeddings exhibited greater feature separability, reinforcing the hypothesis that structured projection techniques enhance internal representation organization without sacrificing linguis
> [文本2]
> Multilingual Vision-Language Models, A Survey
> 
> ===== AR472 =====
> [文本1]
> ## Submission history
> From: Minh Duc Bui [view email]
> [文本2]
> aling: 1) Versus QA, LLMs are much less accurate in RQA for numerical answers, but slightly more accurate in RQA for textual answers; 2) LLMs often answer their own invalid questions from RQA accurately in QA, so RQA errors are not from knowledge gaps alone; 3) RQA errors correlate with question difficulty and inversely correlate with answer frequencies in the Dolma corpus; and 4) LLMs struggle to provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we
> 
> ===== AR473 =====
> [文本1]
> ese-Uyghur and Chinese-Tibetan approaches that of Chinese-English translation. CUTE represents the largest open-source corpus for Uyghur and Tibetan languages to date, and we demonstrate its effectiveness in enhancing LLMs' ability to process low-resource languages while investigating the role of corpus parallelism in cross-lingual transfer learning. The CUTE corpus and related models are made publicly available to the research community.
> [文本2]
> ering track of the Massive Text Embedding Benchmark (MTEB). An analysis of the attention map further shows that fine-tuning shifts focus from prompt tokens to semantically relevant words, indicating more effective compression of meaning into the final hidden state. Our experiments demonstrate that LLMs can be effectively adapted as text embedding models through a combination of prompt engineering and resource-efficient contrastive fine-tuning on synthetically generated positive pairs.
> 
> ===== AR474 =====
> [文本1]
> models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large
> [文本2]
> arch will focus on understanding the ability of LLMs in sophisticated analysis and reasoning within the context of investment decision-making. Our study finds that ChatGPT with CoT prompt can provide more explainable predictions and overcome behavioral biases, which is crucial in finance-related tasks and can achieve higher investment returns.
> 
> ===== AR475 =====
> [文本1]
> ts. Evaluating 12 state-of-the-art LVLMs over 2,409 samples, we examine interpretive variations within and across models, focusing on confidence levels, alignment with dataset labels, and recognition of ambiguous "neutral" cases. Our findings reveal notable discrepancies -- across LVLMs and within the same model under varied prompts. While classification-oriented prompts yield higher internal consistency, models diverge markedly when tasked with interpretive reasoning. These results challenge bi
> [文本2]
> y the research community.
> 
> ===== AR476 =====
> [文本1]
> Forecasting central bank policy decisions remains a persistent challenge for investors, financial institutions, and policymakers due to the wide-reaching impact of monetary actions. In particular, anticipating shifts in the U.S. federal funds rate is vital for risk management and trading strategies. Traditional methods relying only on structured macroeconomic indicators often fall short in capturing the forward-looking cues embedded in central bank communications.
> This study examines whether pre
> [文本2]
> Cross-modal entity linking refers to the ability to align entities and their attributes across different modalities. While cross-modal entity linking is a fundamental skill needed for real-world applications such as multimodal code generation, fake news detection, or scene understanding, it has not been thoroughly studied in the literature. In this paper, we introduce a new task and benchmark to address this gap. Our benchmark, MATE, consists of 5.5k evaluation instances featuring visual scenes

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "新闻摘要研究称，两类常用基准上的实验验证了关于外推到未见目标长度的发现；与此同时，TANQ 的整体 F1 分数为多少，落后人类表现多少个百分点？",
    "answer": "实验验证了外推到未见目标长度的发现；TANQ 的整体 F1 为 60.7，落后人类表现 12.3 个百分点。",
    "quote1": "l to unseen target lengths. Experiments on two widely used news-summarization benchmarks validate these findings.",
    "quote2": "verall F1 score of 60.7, lagging behind human performance by 12.3 points."
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "在把主动对话系统与长期记忆整合为统一框架的工作中，作者定义的新任务和创建的首个中文数据集分别叫什么；另一篇论文的标题则追问视觉语言模型不能规划、但能否做到什么？",
    "answer": "作者定义了 Memory-aware Proactive Dialogue（MapDia）任务，并创建首个中文 Memory-aware Proactive Dataset（ChMapData）；另一篇论文追问视觉语言模型能否形式化。",
    "quote1": "we define a novel task named Memory-aware Proactive Dialogue (MapDia).",
    "quote2": "Vision Language Models Cannot Plan, but Can They Formalize?"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "针对知识编辑可能扭曲目标事实之外概念表示的问题，研究者定义的合成任务要求 Transformer 从头学习内化什么结构；SQuARE 又是什么推理引擎的缩写，面向大语言模型中的什么方法？",
    "answer": "该合成任务要求 Transformer 从头学习内化“结构化”知识图谱；SQuARE 是 Sequential Question Answering Reasoning Engine for Enhanced Chain-of-Thought，面向增强大语言模型中的思维链。",
    "quote1": "we define a novel synthetic task wherein a Transformer is trained from scratch to internalize a \"structured\" knowledge graph.",
    "quote2": "SQuARE: Sequential Question Answering Reasoning Engine for Enhanced Chain-of-Thought in Large Language Models"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "CLEF 2025 的 LongEval 关注哪类系统的纵向评估，而 ThaiOCRBench 为泰文文本丰富的视觉理解任务提供了多少人工标注样本、覆盖多少个任务类别？",
    "answer": "LongEval 关注网络与科学数据上的信息检索系统（IR Systems）的纵向评估；ThaiOCRBench 提供 2,808 个样本，覆盖 13 个任务类别。",
    "quote1": "LongEval at CLEF 2025: Longitudinal Evaluation of IR Systems on Web and Scientific Data",
    "quote2": "ThaiOCRBench addresses this gap by offering a diverse, human-annotated dataset comprising 2,808 samples across 13 task categories."
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "关于长上下文 Transformer 的研究从稳定性、效率和可扩展性角度提出要显式建模什么依赖；而一个 RAG 增强评分系统通过结合语义搜索和精选教育来源检索参考材料，在什么数据集上提高了评分准确率？",
    "answer": "应显式建模密集局部依赖；该 RAG 增强评分系统在科学教育数据集上提高了评分准确率。",
    "quote1": "explicitly modeling dense local dependencies constitutes an important design principle",
    "quote2": "Our approach combines semantic search and curated educational sources to retrieve valuable reference materials."
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "AlignVLM 把视觉特征映射成什么，以便利用大语言模型的语言先验；另一项关于关系表示的研究则经验验证了什么设置能在跨领域数据集上取得更好表现？",
    "answer": "AlignVLM 把视觉特征映射为 LLM 文本嵌入的加权平均；另一项研究验证了使用更丰富的 motifs 能在来自不同领域的广泛数据集上取得更好表现。",
    "quote1": "AlignVLM, that maps visual features to a weighted average of LLM text embeddings.",
    "quote2": "the use of richer motifs results in better performance on a wide range of datasets drawn from different domains."
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "作者在展望某种生成范式时，认为它可能支持哪两类应用；而 RealFactBench 汇集了多少来自权威来源的高质量声明？",
    "answer": "支持使用中演化的交互世界和适应新观测的物理工作流；RealFactBench 汇集 6K 高质量声明。",
    "quote1": "this paradigm might support interactive worlds that evolve during use and physical workflows that adapt to new observations",
    "quote2": "RealFactBench consists of 6K high-quality claims drawn from authoritative sources, encompassing multimodal content and diverse domains."
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "密集检索的相似度主要依赖查询与文档的词共现而忽视真实查询意图，这种情况在否定约束等复杂查询中会带来什么问题；LangMark 是面向英语翻译到多少种语言的人工标注多语言自动后编辑数据集？",
    "answer": "这类检索常会检索到大量不相关文档，复杂查询尤其受影响；LangMark 面向英语翻译到七种语言。",
    "quote1": "but overlook the real query intents. Thus, they often retrieve numerous irrelevant documents.",
    "quote2": "we present and release LangMark, a new human-annotated multilingual APE dataset for English translation to seven languag"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "某结构化投影干预对 Transformer 层表示的各向异性和紧凑性产生了什么效果，并保持了哪方面保真；另一篇综述标题关注的模型类型是什么？",
    "answer": "该干预降低各向异性，提高表示紧凑性，同时保持语义保真；另一篇综述关注多语言视觉语言模型。",
    "quote1": "structured intervention reduced anisotropy, leading to improved representation compactness while preserving semantic fidelity",
    "quote2": "Multilingual Vision-Language Models, A Survey"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "一份投稿记录显示的提交者是谁；同时，关于 RQA 的分析发现其错误与问题难度、以及答案在 Dolma 语料中的频率分别呈什么关系？",
    "answer": "提交者是 Minh Duc Bui；RQA 错误与问题难度相关，并与 Dolma 语料中的答案频率呈反向相关。",
    "quote1": "From: Minh Duc Bui [view email]",
    "quote2": "RQA errors correlate with question difficulty and inversely correlate with answer frequencies in the Dolma corpus"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "CUTE 是迄今哪个语言组合最大的开源语料，并用于研究语料并行性在什么学习中的作用；另有实验表明 LLM 可通过哪两类方法的组合被有效适配为文本嵌入模型？",
    "answer": "CUTE 是维吾尔语和藏语迄今最大的开源语料，用于研究语料并行性在跨语言迁移学习中的作用；LLM 可通过提示工程与资源高效对比微调的组合被有效适配为文本嵌入模型。",
    "quote1": "CUTE represents the largest open-source corpus for Uyghur and Tibetan languages to date",
    "quote2": "effectively adapted as text embedding models through a combination of prompt engineering and resource-efficient contrastive fine-tuning"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "当每题候选池从四个选项扩大到一千个时，最强检索器的 top-1 准确率如何变化；而带 CoT 提示的 ChatGPT 在投资决策中能提供什么预测并克服什么？",
    "answer": "最强检索器的 top-1 准确率从 33% 降至 26%；带 CoT 提示的 ChatGPT 能提供更可解释的预测并克服行为偏差，从而取得更高投资回报。",
    "quote1": "the strongest retriever's top-1 accuracy falls from 33 % to 26 %",
    "quote2": "ChatGPT with CoT prompt can provide more explainable predictions and overcome behavioral biases"
  },
  {
    "pid": "B013",
    "usable": false,
    "reason": "其中一段仅为残缺片段“y the research community.”，没有可核验的独立技术事实，无法构造自然且同时依赖两段摘录的问题。"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "在预测美国联邦基金利率时，仅依赖结构化宏观经济指标的传统方法常难以捕捉什么；而跨模态实体链接基准 MATE 由多少评估实例组成，且这些实例以什么视觉场景为特征？",
    "answer": "传统方法常难以捕捉央行沟通中的前瞻线索；MATE 由 5.5k 评估实例组成，这些实例以视觉场景为特征。",
    "quote1": "often fall short in capturing the forward-looking cues embedded in central bank communications.",
    "quote2": "Our benchmark, MATE, consists of 5.5k evaluation instances featuring visual scenes"
  }
]
