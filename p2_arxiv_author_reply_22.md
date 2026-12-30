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
> ===== AR295 =====
> [文本1]
> Scientific retrieval is essential for advancing academic discovery. Within this process, document reranking plays a critical role by refining first-stage retrieval results. However, large language model (LLM) listwise reranking faces unique challenges in the scientific domain. First-stage retrieval is often suboptimal in the scientific domain, so relevant documents are ranked lower. Moreover, conventional listwise reranking uses the full text of candidate documents in the context window, limitin
> [文本2]
> FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking
> 
> ===== AR296 =====
> [文本1]
> contrastive learning, while cultural awareness depends on diverse data. Two-thirds of evaluation benchmarks use translation-based approaches prioritizing semantic consistency, though recent work incorporates culturally grounded content. We find discrepancies in cross-lingual capabilities and gaps between training objectives and evaluation goals.
> [文本2]
> re at each step, the model scores a large candidate pool without backpropagating through it, then samples the training negatives from that pool using importance resampling. The resulting loss is an importance-weighted approximation to the full softmax. We also propose rank-band, a resampling proposal that combines broad coverage of the pool with a small number of hard negatives. On two public e-commerce datasets, OTTO (1.86M items) and MegaMarket (1.66M items), pool-and-resample improves test Re
> 
> ===== AR297 =====
> [文本1]
> Large Language Models (LLMs) have revolutionized natural language processing with their remarkable capabilities in text generation and reasoning. However, these models face critical challenges when deployed in real-world applications, including hallucination generation, outdated knowledge, and limited domain expertise. Retrieval And Structuring (RAS) Augmented Generation addresses these limitations by integrating dynamic information retrieval with structured knowledge representations. This surve
> [文本2]
> only has to search over a reduced subset of the full space of policies, requiring less data than offline FT.
> 
> ===== AR298 =====
> [文本1]
> domain-specific models (SciBERT, SPECTER) in clustering, while SciBERT excels in structured-input classification. These findings highlight the complementary benefits of combining unstructured text with structured knowledge, offering new insights into knowledge-infused representations for semantic organization of scientific documents.
> [文本2]
> eration, question generation, summarization, and detoxification and compare it with various generative paradigms. Cosmos achieves comparable or superior generation quality while offering more than $2\times$ faster inference. Code is released at \href{this https URL}{GitHub}
> 
> ===== AR299 =====
> [文本1]
> Progress Ratio Embeddings: An Impatience Signal for Robust Length Control in Neural Text Generation
> [文本2]
> are difficult to summarize faithfully. We analyze existing plan-guided solutions targeting fine-grained details, and also propose our own higher-level, narrative-based plan formulation. Our results show that neither approach significantly improves on a baseline without planning in either summary quality or faithfulness. Human evaluation reveals that while plan-guided approaches are often well grounded to their plan, plans are equally likely to contain hallucinations compared to summaries. As a
> 
> ===== AR300 =====
> [文本1]
> Inspired by the success of large language models, there is a trend toward developing graph foundation models to conduct diverse downstream tasks in various domains. However, current models often require extra fine-tuning to apply their learned structural and semantic representations to new graphs, which limits their versatility. Recent breakthroughs in zero-shot inductive reasoning on knowledge graphs (KGs), offer us a new perspective on extending KG reasoning to general graph applications. In t
> [文本2]
> sting programmatic benchmarks, while objective, often lack the expressiveness to test intricate, compositional constraints at a granular level. To address these limitations, we introduce LexInstructEval, a new benchmark and evaluation framework for fine-grained lexical instruction following. Our framework is built upon a formal, rule-based grammar that deconstructs complex instructions into a canonical <Procedure, Relation, Value> triplet. This grammar enables the systematic generation of a dive
> 
> ===== AR301 =====
> [文本1]
> the observed optimization results for interpretation of the discovered extrema in terms of their role in achieving the desired flow-field.
> By a sequence of local optimized parameter changes around intermediate CFD simulations acting as ground truth, it is possible to speed up the global optimization if (a) the local neighbourhoods of the parameters in which the changed parameters must reside are sufficiently large to compete with the grid-sized steps and its large number of simulations, and (b)
> [文本2]
> d, we introduce a medical-aware token pruning mechanism that exploits spatial-temporal redundancy in volumetric data (e.g., consecutive CT slices) and medical videos, effectively reducing 60\% of visual tokens without performance degradation. Empirical evaluations demonstrate that OmniV-Med-7B achieves state-of-the-art performance on 7 benchmarks spanning 2D/3D medical imaging and video understanding tasks. Notably, our lightweight variant (OmniV-Med-1.5B) attains comparable performance while re
> 
> ===== AR302 =====
> [文本1]
> Can you map it to English? The Role of Cross-Lingual Alignment in Multilingual Performance of LLMs
> [文本2]
> , DALI, being most effective. We follow up with a small human evaluation of DALI, which shows that there is still a need for more careful investigation of how to accomplish DA for low-resource NMT.
> 
> ===== AR303 =====
> [文本1]
> FinReflectKG - EvalBench: Benchmarking Financial KG with Multi-Dimensional Evaluation
> [文本2]
> Growing Transformers: Modular Composition and Layer-wise Expansion on a Frozen Substrate
> 
> ===== AR304 =====
> [文本1]
> % while maintaining competitive accuracy. Memory architecture complexity should scale with model capability, with small foundation models benefitting most from RAG, and strong instruction-tuned reasoning model gaining from episodic learning through reflections and more complex agentic semantic memory. In particular, episodic memory can help LLMs recognise the limits of their own knowledge.
> [文本2]
> ingly comprehensive evaluation benchmark for community developers. We develop a reliable and robust data generation pipeline to automatically create diverse and high-quality evaluation datasets based on real-world corpora. Our findings demonstrate that the generated testing data in AIR-Bench aligns well with human-labeled testing data, making AIR-Bench a dependable benchmark for evaluating IR models. The resources in AIR-Bench are publicly available at this https URL.
> 
> ===== AR305 =====
> [文本1]
> rves the efficiency and representational quality of the base embedding model while significantly improving its reranking performance. Empirically, \textrm{E}^2\text{Rank} achieves state-of-the-art results on the BEIR reranking benchmark and demonstrates competitive performance on the reasoning-intensive BRIGHT benchmark, with very low reranking latency. We also show that the ranking training process improves embedding performance on the MTEB benchmark. Our findings indicate that a single embeddi
> [文本2]
> stop at peak style performance. We experiment on held-out authors from a massive 14-body training set, as well as the STEB benchmark. Our results demonstrate leading authorship-task AUC on held-out authors (.943 against .877 for STAR) and content-conflict AUC (.863 against .742), 52.45 Operational STEB while maintaining competitive Definitional at 48.76.
> 
> ===== AR306 =====
> [文本1]
> eralization, demonstrating that synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages. M3T-Bench establishes a new standard for multilingual table understanding, providing both a challenging evaluation platform and a scalable methodology for future research.
> [文本2]
> lities, which several cognitive and neuroscience studies showed to be reflected in human meaning representations. Here, we leverage current pre-trained vision-language models (VLMs) to investigate whether the integration of visuo-linguistic information they operate leads to representations that are more aligned with human brain activity than those obtained by models trained with language-only input. We focus on fMRI responses recorded while participants read concept words in the context of eithe
> 
> ===== AR307 =====
> [文本1]
> tensive, while existing benchmarks often rely on synthetic data, restrict the task to yes/no questions, or apply unverified automated annotation. To advance research in this area, we extend the conflict-aware MAQA setting to require models not only to identify all valid answers, but also to detect specific conflicting answer pairs, if any. To support this task, we introduce a novel cost-effective methodology for leveraging fact-checking datasets to construct NATCONFQA, a new benchmark for realis
> [文本2]
> nal integrity metric for optimization, a robust model-free reinforcement learning strategy, and validated superior performance for complex equalizer architectures.
> 
> ===== AR308 =====
> [文本1]
> w prompt preference consistency across LLMs of different sizes. We also show that this consistency extends to other tasks, such as Natural Language Inference. Utilizing this consistency, we propose a method to use a smaller model to select effective prompt templates for a larger model. We show that our method substantially reduces the cost of prompt engineering while consistently matching performance with optimal prompts among candidates. More importantly, our experiment shows the efficacy of ou
> [文本2]
> Entity tracking is a fundamental challenge in natural language understanding, requiring models to maintain coherent representations of entities. Previous work has benchmarked entity tracking performance in purely text-based tasks. We introduce MET-Bench, a multimodal entity tracking benchmark designed to evaluate the ability of vision-language models to track entity states across modalities. Using two structured domains, Chess and the Shell Game, we assess how effectively current models integrat

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "面对科学文献检索中初检结果不理想、候选全文进入上下文窗口又受到限制的情况，LLM 列表重排分别面临什么具体问题？FactIR 被提出作为哪类面向事实核查的检索基准？",
    "answer": "在科学领域，初检结果常非最优，导致相关文档排名偏低；传统列表重排把候选文档全文放入上下文窗口，因而受到窗口容量限制。FactIR 是一个面向事实核查的真实世界零样本开放域检索基准。",
    "quote1": "First-stage retrieval is often suboptimal in the scientific domain, so relevant documents are ranked lower.",
    "quote2": "FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "跨语言与文化评测中，多数基准采用哪类取向，近期又如何补充文化内容，现有结果暴露了哪些差距？在一种不反传大型候选池、改以重要性重采样抽取训练负例的损失近似里，rank-band 采样提议希望同时兼顾什么，并在哪两个公开电商数据集上验证？",
    "answer": "约三分之二的评测基准采用偏向语义一致性的翻译式方法，近期研究才开始纳入有文化根基的内容；结果显示出跨语言能力差异，以及训练目标与评测目标之间的落差。该损失方案每步只给大型候选池打分而不反传，再用重要性重采样抽取训练负例；rank-band 试图兼顾对候选池的广泛覆盖与少量困难负例，并在 OTTO（约186万物品）和 MegaMarket（约166万物品）两个公开电商数据集上验证。",
    "quote1": "Two-thirds of evaluation benchmarks use translation-based approaches prioritizing semantic consistency",
    "quote2": "a large candidate pool without backpropagating through it, then samples the training negatives from that pool"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "为应对幻觉、知识过期和领域专业能力不足，RAS 增强生成把哪两类信息结合起来？当一种方法只需在完整策略空间的缩减子集内搜索时，相比离线 FT 对数据量有什么要求？",
    "answer": "RAS 增强生成把动态信息检索与结构化知识表示结合起来，以应对幻觉生成、知识过时和领域专长有限等问题。只在完整策略空间的较小子集内搜索的方法所需数据少于离线 FT。",
    "quote1": "including hallucination generation, outdated knowledge, and limited domain expertise.",
    "quote2": "only has to search over a reduced subset of the full space of policies, requiring less data than offline FT."
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "把非结构化文本与结构化知识结合用于科学文档语义组织时，SciBERT 和 SPECTER 这类领域专用模型在聚类上有什么表现，SciBERT 又在哪类分类任务中突出？Cosmos 在多项生成任务上与多种生成范式相比，其生成质量和推理速度如何？",
    "answer": "SciBERT 与 SPECTER 这类领域专用模型在聚类中有所表现，其中 SciBERT 在结构化输入分类中更突出；这些结果说明非结构化文本与结构化知识具有互补收益。Cosmos 可达到与多种生成范式相当或更优的生成质量，同时推理速度超过两倍。",
    "quote1": "domain-specific models (SciBERT, SPECTER) in clustering, while SciBERT excels in structured-input classification.",
    "quote2": "Cosmos achieves comparable or superior generation quality while offering more than $2\\times$ faster inference."
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "Progress Ratio 嵌入方法为神经文本生成提供哪类信号、用于实现什么控制？考察细粒度计划引导与更高层叙事式计划两类摘要方案时，它们能否在摘要质量和忠实性上超过无计划基线，计划本身与摘要发生幻觉的可能性相比又如何？",
    "answer": "Progress Ratio 嵌入把“不耐烦”信号用于神经文本生成中的稳健长度控制。两类计划引导方案都没有在摘要质量或忠实性上显著超过无计划基线；它们通常能较好地贴合计划，但计划与摘要一样可能出现幻觉。",
    "quote1": "Progress Ratio Embeddings: An Impatience Signal for Robust Length Control in Neural Text Generation",
    "quote2": "neither approach significantly improves on a baseline without planning in either summary quality or faithfulness."
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "当图基础模型要把已学到的结构与语义表示迁移到新图时，通常需要额外进行什么，为什么会限制通用性？针对现有程序化基准难以细粒度检验复杂组合约束的问题，LexInstructEval 依据哪种规则化文法把复杂指令拆成怎样的三元组？",
    "answer": "现有图基础模型通常需要额外微调才能把学到的结构与语义表示用于新图，这限制了通用性。LexInstructEval 基于形式化的规则文法，把复杂指令拆成规范的 <Procedure, Relation, Value> 三元组，以支持细粒度词汇指令遵循评测。",
    "quote1": "extra fine-tuning to apply their learned structural and semantic representations to new graphs, which limits their versatility.",
    "quote2": "LexInstructEval, a new benchmark and evaluation framework for fine-grained lexical instruction following."
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "在需要降低计算开销时，围绕中间 CFD 模拟做局部参数调整来加速全局优化，对所调整参数所在的局部邻域有什么规模要求？医学多模态模型又会利用哪类时空冗余来剪枝，可减少多少视觉 token 而不降低性能？",
    "answer": "局部参数邻域必须足够大，能与网格大小的步长及其大量模拟相竞争，才可能加速全局优化。医学感知 token 剪枝利用体数据（如连续 CT 切片）和医学视频中的时空冗余，可减少 60% 的视觉 token 而不造成性能下降。",
    "quote1": "the local neighbourhoods of the parameters in which the changed parameters must reside are sufficiently large",
    "quote2": "medical-aware token pruning mechanism that exploits spatial-temporal redundancy in volumetric data"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "围绕多语言语言技术的跨语言迁移，有研究问能否把什么映射到英语，并考察跨语言对齐在多语言 LLM 表现中扮演什么角色？在低资源神经机器翻译的数据增强探索里，哪种方法最有效，后续小规模人工评估又表明仍需仔细研究什么？",
    "answer": "相关题目问的是能否将内容映射为英语，并考察跨语言对齐在多语言 LLM 性能中的作用。低资源 NMT 的数据增强中 DALI 被显示为最有效；针对 DALI 的小规模人工评估表明，如何实现低资源 NMT 的数据增强仍需更仔细调查。",
    "quote1": "Can you map it to English? The Role of Cross-Lingual Alignment in Multilingual Performance of LLMs",
    "quote2": "a small human evaluation of DALI, which shows that there is still a need for more careful investigation of how to accomplish DA"
  },
  {
    "pid": "B009",
    "usable": false,
    "reason": "所给内容只有两篇技术文档的标题，分别涉及金融知识图谱多维评测与冻结基底上的 Transformer 模块化组合和逐层扩展，缺乏足够的具体事实来组成既自然又共同依赖两者的可核验问题。"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "随着模型能力变化，记忆架构的复杂度应如何调整，小型基础模型与强指令微调推理模型各自更受益于什么？AIR-Bench 用什么基于真实世界语料的数据生成流程构建评测集，其生成测试数据与人工标注数据的吻合情况又说明它适合评估哪类模型？",
    "answer": "记忆架构复杂度应随模型能力扩展：小型基础模型最受益于 RAG；强指令微调推理模型可从通过反思获得的情景学习及更复杂的代理式语义记忆获益，情景记忆还能帮助模型认识自身知识边界。AIR-Bench 用可靠、稳健的自动数据生成流程从真实世界语料创建多样且高质量的评测集；其生成测试数据与人工标注测试数据吻合良好，因此适合可靠地评估 IR 模型。",
    "quote1": "Memory architecture complexity should scale with model capability, with small foundation models benefitting most from RAG",
    "quote2": "Our findings demonstrate that the generated testing data in AIR-Bench aligns well with human-labeled testing data"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "一种在保持基础嵌入模型效率与表示质量的同时改进重排的方案，在 BEIR、BRIGHT 和 MTEB 上分别表现出什么？另一项面向作者身份与风格的分析，在从大规模 14-body 训练集留出的作者及 STEB 上，作者任务 AUC 和内容冲突 AUC 各是多少，并与 STAR 如何比较？",
    "answer": "该重排方案在 BEIR 重排基准上取得最先进结果，在推理密集的 BRIGHT 上表现有竞争力且重排延迟很低；其排序训练过程还提升了嵌入模型在 MTEB 上的表现。作者身份与内容冲突任务的 AUC 分别为 .943 和 .863，高于 STAR 的 .877 和 .742；STEB 的 Operational 指标为 52.45，Definitional 为 48.76。",
    "quote1": "achieves state-of-the-art results on the BEIR reranking benchmark and demonstrates competitive performance",
    "quote2": "leading authorship-task AUC on held-out authors (.943 against .877 for STAR)"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "在低资源语言上，合成生成且未标注的 QA 数据能对性能带来什么提升，M3T-Bench 又为多语言表格理解提供什么？另一项研究借助预训练视觉-语言模型，考察同时整合视觉与语言信息所得表示是否比仅用语言输入的模型更接近什么？",
    "answer": "合成生成且未标注的 QA 数据能显著提升性能，尤其在低资源语言上；M3T-Bench 为多语言表格理解提供了更具挑战性的评测平台和可扩展方法，并树立新标准。该视觉-语言研究考察整合视觉与语言信息后的表示是否比仅以语言训练的模型表示更接近人脑活动，尤其是参与者阅读概念词时的 fMRI 响应。",
    "quote1": "synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages.",
    "quote2": "representations that are more aligned with human brain activity than those obtained by models trained with language-only input."
  },
  {
    "pid": "B013",
    "usable": false,
    "reason": "一边是冲突感知多答案问答基准的构建与任务要求，另一边只是关于复杂均衡器架构优化指标和强化学习策略的片段，两者没有自然共同语境；强行合问会变成机械并列的两个独立问题。"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "利用不同规模 LLM 在提示偏好上的一致性，可以用较小模型为较大模型做什么，从而降低哪项成本并保持怎样的表现？MET-Bench 则针对视觉-语言模型在什么能力和哪些结构化领域中接受评估？",
    "answer": "这种一致性可用于让较小模型替较大模型筛选有效提示模板，在显著降低提示工程成本的同时，持续达到候选最佳提示的性能；这种一致性还延伸到自然语言推理等任务。MET-Bench 是面向视觉-语言模型的多模态实体跟踪基准，评估其跨模态跟踪实体状态的能力，并使用国际象棋和贝壳游戏两个结构化领域。",
    "quote1": "we propose a method to use a smaller model to select effective prompt templates for a larger model.",
    "quote2": "multimodal entity tracking benchmark designed to evaluate the ability of vision-language models to track entity states across modalities"
  }
]
