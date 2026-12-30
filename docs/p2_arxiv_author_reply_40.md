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
> ===== AR547 =====
> [文本1]
> egeneration. In addition, we design \textbf{Parallel Multilingual Prompting (PMP)}, which leverages typologically related auxiliary languages to enhance cross-lingual transfer. Through rigorous data curation and refined adaptation strategies, LMT achieves SOTA performance among models of comparable language coverage, with our 4B model (LMT-60-4B) surpassing the much larger Aya-101-13B and NLLB-54B models by a substantial margin. We release LMT in four sizes (0.6B/1.7B/4B/8B) to catalyze future r
> [文本2]
> Accurate prediction of protein-ligand binding affinity is critical for drug discovery. While recent deep learning approaches have demonstrated promising results, they often rely solely on structural features, overlooking valuable biochemical knowledge associated with binding affinity. To address this limitation, we propose KEPLA, a novel deep learning framework that explicitly integrates prior knowledge from Gene Ontology and ligand properties of proteins and ligands to enhance prediction perfor
> 
> ===== AR548 =====
> [文本1]
> request while keeping the same index.
> On a binary-quantized index of one million MS MARCO passages, Stella took a median of 21.3 ms for query encoding and search. Zero took 1.1 ms, a 19x speedup, and retained 85% of Stella's relevance score. Nano took 2.5 ms, an 8.6x speedup, and retained 95%.
> In a matched test on the same workload, Zero scored 24.5% higher than BM25 on relevance and took 0.45 ms longer at the median. That makes a lookup table a practical option for traffic where it meets the a
> [文本2]
> as the embedding of a random token from the sentence. We explore whether there is a correlation between the distance between sentence embedding variations and their performance on linguistic tasks, and whether despite their distances, they do encode the same information in the same manner.
> The results show that the cosine similarity -- which treats dimensions shallowly -- captures (shallow) commonalities or differences between sentence embeddings, which are not predictive of their performance o
> 
> ===== AR549 =====
> [文本1]
> Towards No-Code Programming of Cobots: Experiments with Code Synthesis by Large Code Models for Conversational Programming
> [文本2]
> atterns, post hoc rationalization, and sycophantic settings. Models switch to the answer implied by the bias, without mentioning the effect of the bias in the CoT.
> To mitigate this biased reasoning problem, we introduce bias-augmented consistency training (BCT), an unsupervised fine-tuning scheme that trains models to give consistent reasoning across prompts with and without biasing features. We construct a suite testing nine forms of biased reasoning on seven question-answering tasks, and find
> 
> ===== AR550 =====
> [文本1]
> Digital Transformation and Corporate Financial Asset Allocation: Evidence from China
> [文本2]
> Recent thinking models trained with reinforcement learning and backward-checking CoT often suffer from overthinking: they produce excessively long outputs even on simple problems, wasting computation. Existing evaluations, based on token efficiency, give an incomplete view as they neglect problem difficulty and intermediate computation costs. We formalize reasoning efficiency as a relative measure between thinking and instruct models, treating instruct models as the minimal-effort baseline. A sy
> 
> ===== AR551 =====
> [文本1]
> The Best of N Worlds: Aligning Reinforcement Learning with Best-of-N Sampling via max@k Optimisation
> [文本2]
> LLM-Evaluation Tropes: Perspectives on the Validity of LLM-Evaluations
> 
> ===== AR552 =====
> [文本1]
> cument-document interactions. In this paper, we propose a simple yet effective unified framework \text{E}^2\text{Rank}, means Efficient Embedding-based Ranking (also means Embedding-to-Rank), which extends a single text embedding model to perform both high-quality retrieval and listwise reranking through continued training under a listwise ranking objective, thereby achieving strong effectiveness with remarkable efficiency. By applying cosine similarity between the query and document embeddings
> [文本2]
> Many of the world's languages have insufficient data to train high-performing general neural machine translation (NMT) models, let alone domain-specific models, and often the only available parallel data are small amounts of religious texts. Hence, domain adaptation (DA) is a crucial issue faced by contemporary NMT and has, so far, been underexplored for low-resource languages. In this paper, we evaluate a set of methods from both low-resource NMT and DA in a realistic setting, in which we aim t
> 
> ===== AR553 =====
> [文本1]
> Task-oriented dialogue (ToD) systems are designed to help users achieve specific goals through natural language interaction. While recent advances in large language models (LLMs) have significantly improved linguistic fluency and contextual understanding, building effective and emotionally intelligent ToD systems remains a complex challenge. Effective ToD systems must optimise for task success, emotional understanding and responsiveness, and precise information conveyance, all within inherently
> [文本2]
> charted. We undertake the first comprehensive exploration of this space, featuring such axes as attention-based vs. soft permutation-based interaction between query and corpus graphs, aligning nodes vs. edges, and the form of the final scoring network that integrates neural representations of the graphs. Our extensive experiments reveal that judicious and hitherto-unexplored combinations of choices in this space lead to large performance benefits. Beyond better performance, our study uncovers va
> 
> ===== AR554 =====
> [文本1]
> the subsequent feature interactions, which hinders the co-scaling of sequential behaviors and non-sequential features. In this work, using the advantages of UniMixer's unified theoretical framework, we propose UniMixer-V2, which includes a normalized UniMixer (nUniMixer) framework to relax the constraints on the global and local mixing matrices, an nUniMixer-Seq architecture to achieve the co-scaling of feature interaction and sequence modeling within a single module, and a UI-nUniMixer-Seq arch
> [文本2]
> achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL.
> 
> ===== AR555 =====
> [文本1]
> nsive review of existing sentence embedding extraction and refinement methods, we thoroughly test different combinations and our original extensions of the most promising ones on pretrained models. Namely, given 110 M parameters, BERT's hidden representations from multiple layers, and many tokens, we try diverse ways to extract optimal sentence embeddings. We test various token aggregation and representation post-processing techniques. We also test multiple ways of using a general Wikitext datas
> [文本2]
> Foundation models have demonstrated remarkable capabilities across various domains, but developing analogous models for knowledge graphs presents unique challenges due to their dynamic nature and the need for cross-domain reasoning. To address these issues, we introduce \textbf{\textsc{GraphOracle}}, a relation-centric foundation model that unifies reasoning across knowledge graphs by converting them into Relation-Dependency Graphs (RDG), explicitly encoding compositional patterns with fewer edg
> 
> ===== AR556 =====
> [文本1]
> models on language tasks. This mathematical analysis offers a novel theoretical perspective on how information is embedded through self-attention, thereby improving the interpretability of Transformer models.
> [文本2]
> Previous multilingual benchmarks focus primarily on simple understanding tasks, but for large language models(LLMs), we emphasize proficiency in instruction following, reasoning, long context understanding, code generation, and so on. However, measuring these advanced capabilities across languages is underexplored. To address the disparity, we introduce BenchMAX, a multi-way multilingual evaluation benchmark that allows for fair comparisons of these important abilities across languages. To maint
> 
> ===== AR557 =====
> [文本1]
> Large language models (LLMs) have demonstrated strong performance in sentence-level machine translation, but scaling to document-level translation remains challenging, particularly in modeling long-range dependencies and discourse phenomena across sentences and paragraphs. In this work, we propose a method to improve LLM-based long-document translation through targeted fine-tuning on high-quality document-level data, which we curate and introduce as DocBlocks. Our approach supports multiple tran
> [文本2]
> ng the forward-looking cues embedded in central bank communications.
> This study examines whether predictive accuracy can be enhanced by integrating structured data with unstructured textual signals from Federal Reserve communications. We adopt a multi-modal framework, comparing traditional machine learning models, transformer-based language models, and deep learning architectures in both unimodal and hybrid settings.
> Our results show that hybrid models consistently outperform unimodal baselines.
> 
> ===== AR558 =====
> [文本1]
> Our analysis reveals that most LRMs exhibit overthinking in handling easy questions, generating unnecessarily lengthy reasoning chains. While many LRMs demonstrate high CoT quality, several suffer from low efficiency. We hope that Think-Bench can serve as a robust foundation for advancing research into LRMs.
> [文本2]
> Reinforcement Learning for Accelerated Aerodynamic Shape Optimisation
> 
> ===== AR559 =====
> [文本1]
> Coding2Anything: Code as an Interface for Generation
> [文本2]
> In the rapidly evolving field of Natural Language Processing, Large Language Models (LLMs) are tasked with increasingly complex reasoning challenges. Traditional methods like chain-of-thought prompting have shown promise but often fall short in fully leveraging a model's reasoning capabilities. This paper introduces SQuARE (Sequential Question Answering Reasoning Engine), a novel prompting technique designed to improve reasoning through a self-interrogation paradigm. Building upon CoT frameworks
> 
> ===== AR560 =====
> [文本1]
> ire protein knowledge graph during training, which allows it to capture broader relational nuances and dependencies beyond mere triplets as done in previous work. We perform a comprehensive evaluation on several downstream tasks demonstrating that GOProteinGNN consistently outperforms previous methods, showcasing its effectiveness and establishing it as a state-of-the-art solution for protein representation learning.
> [文本2]
> tured projection techniques enhance internal representation organization without sacrificing linguistic coherence. Gradient magnitude distributions suggested that the method introduced a smoother optimization trajectory, potentially contributing to more stable parameter updates throughout training. Computational overhead associated with the projection operations remained minimal, ensuring that the refinements did not introduce significant trade-offs in model efficiency or inference speed. Compar

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "LMT 采用的并行多语言提示机制利用哪类辅助语言增强跨语言迁移，而 KEPLA 为提升蛋白质-配体结合亲和力预测显式整合了哪些先验知识？",
    "answer": "LMT 的并行多语言提示机制利用类型学相关的辅助语言增强跨语言迁移；KEPLA 则显式整合来自 Gene Ontology 的知识以及配体性质这两类先验知识来改进蛋白质-配体结合亲和力预测。",
    "quote1": "which leverages typologically related auxiliary languages to enhance cross-lingual transfer.",
    "quote2": "explicitly integrates prior knowledge from Gene Ontology and ligand properties of proteins and ligands"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "在百万级 MS MARCO 段落的二值量化索引基准中，哪种方案以 2.5 ms 保留 95% 的相关性分数，而句子嵌入分析认为仅按维度浅层处理的余弦相似度能否预测语言任务表现？",
    "answer": "Nano 以 2.5 ms 达到 8.6 倍加速并保留 95% 的相关性分数；句子嵌入分析则认为，仅按维度浅层处理嵌入的余弦相似度虽能捕捉浅层共性与差异，却不能预测语言任务表现。",
    "quote1": "Nano took 2.5 ms, an 8.6x speedup, and retained 95%.",
    "quote2": "captures (shallow) commonalities or differences between sentence embeddings, which are not predictive of their performance"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "面向协作机器人对话式编程的无代码研究在标题中提出用哪类模型做代码合成，而用于缓解偏置推理的 BCT 又通过怎样的无监督微调目标让模型保持一致？",
    "answer": "该研究提出使用大型代码模型进行代码合成；BCT 是一种无监督微调方案，训练模型在包含和不包含偏置特征的提示之间给出一致推理。",
    "quote1": "Towards No-Code Programming of Cobots: Experiments with Code Synthesis by Large Code Models for Conversational Programming",
    "quote2": "bias-augmented consistency training (BCT), an unsupervised fine-tuning scheme that trains models to give consistent reasoning"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "关于数字化转型与企业金融资产配置的中国证据研究关注哪两个核心概念，而在评估会过度思考的推理模型时，作者把推理效率形式化成什么样的相对指标？",
    "answer": "前者研究数字化转型与企业金融资产配置，并以中国为证据；后者把推理效率形式化为思考模型与指令模型之间的相对度量，并以指令模型作为最低努力基线。",
    "quote1": "Digital Transformation and Corporate Financial Asset Allocation: Evidence from China",
    "quote2": "formalize reasoning efficiency as a relative measure between thinking and instruct models"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "一项关于强化学习与 Best-of-N 采样对齐的研究采用什么优化目标，而关于 LLM 评估效度的讨论又把相关评估问题概括为什么？",
    "answer": "前者通过 max@k 优化把强化学习与 Best-of-N 采样对齐；后者把相关讨论概括为“LLM-Evaluation Tropes: Perspectives on the Validity of LLM-Evaluations”。",
    "quote1": "The Best of N Worlds: Aligning Reinforcement Learning with Best-of-N Sampling via max@k Optimisation",
    "quote2": "LLM-Evaluation Tropes: Perspectives on the Validity of LLM-Evaluations"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "当低资源语言只有少量宗教文本平行语料时，神经机器翻译面临的关键问题是什么；而 E²Rank 又通过何种继续训练让单一文本嵌入模型同时承担哪些排序任务？",
    "answer": "低资源语言因平行数据不足，使域适应成为神经机器翻译的关键且尚未充分探索的问题；E²Rank 则通过列表式排序目标下的继续训练，让单一文本嵌入模型同时完成高质量检索和列表式重排。",
    "quote1": "perform both high-quality retrieval and listwise reranking through continued training under a listwise ranking objective",
    "quote2": "Many of the world's languages have insufficient data to train high-performing general neural machine translation"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "情感智能的任务型对话系统需要同时优化哪三类目标，而查询图与语料图交互的系统性探索又覆盖了哪些关键设计轴？",
    "answer": "任务型对话系统需同时优化任务成功、情感理解与响应，以及精确的信息传达；图交互探索涵盖基于注意力与基于软置换的交互方式、节点与边的对齐，以及整合图神经表示的最终评分网络形式等设计轴。",
    "quote1": "must optimise for task success, emotional understanding and responsiveness, and precise information conveyance",
    "quote2": "attention-based vs. soft permutation-based interaction between query and corpus graphs, aligning nodes vs. edges"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "UniMixer-V2 用哪一架构把特征交互与序列建模放在同一模块中共同扩展；另一个检索方法又在哪些零样本检索任务和哪类查询上表现更好？",
    "answer": "UniMixer-V2 使用 nUniMixer-Seq 架构；另一个检索方法在网页搜索和低资源检索任务上零样本表现更优，并且在负约束查询上也表现更好。",
    "quote1": "an nUniMixer-Seq architecture to achieve the co-scaling of feature interaction and sequence modeling within a single module",
    "quote2": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "在只有 110M 参数的 BERT 上探索最佳句嵌入时，研究考察了哪些表示来源和抽取环节；而 GraphOracle 通过把知识图谱转换成什么图来统一推理？",
    "answer": "该研究考察 BERT 多层的隐藏表示、大量词元，并测试词元聚合与表示后处理等抽取方式；GraphOracle 则把知识图谱转换为关系依赖图，以统一跨知识图谱的推理。",
    "quote1": "BERT's hidden representations from multiple layers, and many tokens, we try diverse ways to extract optimal sentence embeddings",
    "quote2": "unifies reasoning across knowledge graphs by converting them into Relation-Dependency Graphs (RDG)"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "对自注意力的数学分析为 Transformer 可解释性提供了什么新理论视角，而 BenchMAX 为跨语言公平比较又重点衡量哪些高级能力？",
    "answer": "该数学分析从信息如何通过自注意力嵌入这一角度提供了新的理论视角；BenchMAX 重点覆盖指令遵循、推理、长上下文理解和代码生成等高级能力。",
    "quote1": "This mathematical analysis offers a novel theoretical perspective on how information is embedded through self-attention",
    "quote2": "we emphasize proficiency in instruction following, reasoning, long context understanding, code generation"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "为改进基于 LLM 的长文档翻译，DocBlocks 被用来做哪类微调并针对哪些跨句篇章难题；在结合结构化数据与美联储通信文本信号的预测中，混合模型相较单模态基线表现如何？",
    "answer": "DocBlocks 是精心整理的高质量文档级数据，用于有针对性的微调，以处理跨句和跨段的长程依赖及篇章现象；在结合结构化数据与美联储文本信号的预测中，混合模型始终优于单模态基线。",
    "quote1": "targeted fine-tuning on high-quality document-level data, which we curate and introduce as DocBlocks",
    "quote2": "Our results show that hybrid models consistently outperform unimodal baselines."
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "对大型推理模型的分析发现，它们在处理哪类问题时会出现过度思考并生成不必要地冗长的推理链；另一项研究标题又提出用强化学习加速哪类形状优化？",
    "answer": "这些模型在处理简单问题时会出现过度思考，并生成不必要的冗长推理链；另一项研究提出用强化学习加速空气动力学形状优化。",
    "quote1": "most LRMs exhibit overthinking in handling easy questions, generating unnecessarily lengthy reasoning chains",
    "quote2": "Reinforcement Learning for Accelerated Aerodynamic Shape Optimisation"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "名为 Coding2Anything 的工作把代码视为生成过程中的什么，而 SQuARE 采用哪种自询问式提示范式来提升推理？",
    "answer": "Coding2Anything 把代码视为生成的接口；SQuARE 是顺序问答推理引擎，通过自我询问范式提升推理，并建立在思维链框架之上。",
    "quote1": "Coding2Anything: Code as an Interface for Generation",
    "quote2": "a novel prompting technique designed to improve reasoning through a self-interrogation paradigm"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "GOProteinGNN 在训练中借助什么知识图谱来捕捉超越三元组的更广关系，而结构化投影在保持语言连贯性的同时，对计算开销和推理速度有何影响？",
    "answer": "GOProteinGNN 在训练中使用蛋白质知识图谱，以捕捉超越三元组的更广泛关系细节与依赖；结构化投影不会牺牲语言连贯性，其计算开销保持很低，并未对模型效率或推理速度造成显著取舍。",
    "quote1": "protein knowledge graph during training, which allows it to capture broader relational nuances and dependencies",
    "quote2": "remained minimal, ensuring that the refinements did not introduce significant trade-offs in model efficiency or inference speed"
  }
]
