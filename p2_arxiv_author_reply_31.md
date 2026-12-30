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
> ===== AR421 =====
> [文本1]
> ss improves embedding performance on the MTEB benchmark. Our findings indicate that a single embedding model can effectively unify retrieval and reranking, offering both computational efficiency and competitive ranking accuracy.
> [文本2]
> nt, reproducibility challenges, and inconsistencies in assessment methodologies. To address these concerns, we propose tests to quantify adverse effects, guardrails, and a collaborative framework for constructing reusable test collections that integrate LLM judgments responsibly. By providing perspectives from academia and industry, this work aims to establish best practices for the principled use of LLMs in IR evaluation.
> 
> ===== AR422 =====
> [文本1]
> h integrates two key concepts: late word-level interactions between queries and documents, and a morphology-based tokenization coupled with two-tier transformer encoding. This methodology results in lexically grounded contextual embeddings that are both fine-grained and self-contained. Our evaluation results indicate that KinyaColBERT outperforms strong baselines and leading commercial text embedding APIs on a Kinyarwanda agricultural retrieval benchmark. By adopting this retrieval strategy, we
> [文本2]
> somorphism-invariant link-level functions over KGs. Empirically, Flock perfectly solves our new diagnostic dataset Petals where current KGFMs fail, and achieves state-of-the-art performances on entity- and relation prediction tasks on 54 KGs from diverse domains.
> 
> ===== AR423 =====
> [文本1]
> nsional LLM feedback on summaries of varying quality across diverse domains. Our experiments show how feedback quality, dimensionality, and granularity influence preference learning, revealing that high-quality, multi-dimensional, fine-grained feedback significantly improves summary generation. We also compare two methods for using this feedback: supervised fine-tuning and direct preference optimization. Finally, we introduce SummLlama3-8b, a model that outperforms the nearly 10x larger Llama3-7
> [文本2]
> RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation
> 
> ===== AR424 =====
> [文本1]
> SCOPE: Stochastic and Counterbiased Option Placement for Evaluating Large Language Models
> [文本2]
> IMB: An Italian Medical Benchmark for Question Answering
> 
> ===== AR425 =====
> [文本1]
> Chain-of-Thought Tokens are Computer Program Variables
> [文本2]
> narios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications.
> 
> ===== AR426 =====
> [文本1]
> es optimal hyperparameter scaling laws across diverse data distributions. This exhaustive optimization process demands substantial computational resources, utilizing nearly one million NVIDIA H800 GPU hours to train 3,700 LLMs of varying sizes and hyperparameters from scratch and consuming approximately 100 trillion tokens in total. To facilitate reproducibility and further research, we will progressively release all loss measurements and model checkpoints through our designated repository this
> [文本2]
> # Title:The Law in Force, Not Yet Online: A Staged Evaluation of German Legislative Consolidation
> We link 1,862 amendment units from 130 Federal Law Gazette (German: Bundesgesetzblatt) documents to changes across 149 dated LotI snapshot pairs of four statutes (June 2019 to July 2025). Among 1,776 units effective on or after publication,...Because automatic consolidation is not yet error-free, we target selective automation: our staged large language model (LLM) pipeline records the failing stage
> 
> ===== AR427 =====
> [文本1]
> ms state-of-the-art reranking methods while achieving latency that is nearly comparable to non-autoregressive models. Additionally, GReF has also been deployed in a real-world video app Kuaishou with over 300 million daily active users, significantly improving online recommendation quality.
> [文本2]
> improve its capability for conversational planning. Furthermore, we propose an efficient variant SAPIENT for trade-off between training efficiency and performance. Extensive experiments on four benchmark datasets validate the effectiveness of our approach, showing that SAPIENT outperforms the state-of-the-art baselines. Our code and data are accessible through this https URL.
> 
> ===== AR428 =====
> [文本1]
> Conditions for Catastrophic Forgetting in Multilingual Translation
> [文本2]
> amework combining retrieval-augmented generation, consistency relevance evaluation, and structured summarization. The system first retrieves relevant news documents from a vector database, maps them to complete news items, and assigns consistency relevance scores based on large language model evaluations. These documents are then reranked according to relevance, with low-quality items filtered out. The framework proceeds to generate graded summaries based on relevance scores, which guide the lar
> 
> ===== AR429 =====
> [文本1]
> ce on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Furthermore, Ours outperforms other baselines by an average of 3.3, demonstrating its effectiveness.
> [文本2]
> ines can be formulated in the declarative PyTerrier architecture, and the advantages of doing so. Our PyTerrier-RAG extension for PyTerrier provides easy access to standard RAG datasets and evaluation measures, state-of-the-art LLM readers, and using PyTerrier's unique operator notation, easy-to-build pipelines. We demonstrate the succinctness of indexing and RAG pipelines on standard datasets (including Natural Questions) and how to build on the larger PyTerrier ecosystem with state-of-the-art
> 
> ===== AR430 =====
> [文本1]
> Text generation has become more accessible than ever, and the growing interest in these systems, especially those using large language models, has spurred a surge in related publications. We provide a systematic literature review comprising 257 papers, covering the period from January 2017 to December 2025. This review categorizes text generation contributions into five main tasks: open-ended text generation, summarization, translation, paraphrasing, and question answering. For each task in our
> [文本2]
> Reproducing NevIR: Negation in Neural Information Retrieval
> 
> ===== AR431 =====
> [文本1]
> Continuous diffusion language models refine partially resolved token representations across denoising steps, but learning this generation mechanism typically requires substantial training. We present Semi-Continuous Diffusion Language Model (SC-dLLM), the first low-data conversion of pretrained autoregressive (AR) LLMs to blockwise continuous-state generation. Joint endpoint reconstruction and interior denoising adapt the same predictor to MASK inputs, continuous states, and clean-token context.
> [文本2]
> n-learned compression achieves substantial index size reduction, even on up to 100M passages, with statistically insignificant performance loss. However, selecting the optimal compression method remains challenging, as performance varies across models. Such variability highlights the necessity of CoRECT to enable consistent comparison and informed selection of compression methods. All code, data, and results are available on GitHub and HuggingFace.
> 
> ===== AR432 =====
> [文本1]
> Chain of Thought (CoT) reasoning enhances language models' performance but often leads to inefficient "overthinking" on simple problems. We identify that existing approaches directly penalizing reasoning length fail to account for varying problem complexity. Our approach constructs rewards through length and quality comparisons, guided by theoretical assumptions that jointly enhance solution correctness with conciseness. Moreover, we further demonstrate our method to fuzzy tasks where ground tru
> [文本2]
> Performance Consistency of Learning Methods for Information Retrieval Tasks
> 
> ===== AR433 =====
> [文本1]
> Scaling test-time computation, or affording a generator large language model (LLM) extra compute during inference, typically employs the help of external non-generative evaluators (i.e., reward models). Concurrently, LLM-judges, models trained to generate evaluations and critiques (explanations) in natural language, are becoming increasingly popular in automatic evaluation. Despite judge empirical successes, their effectiveness as evaluators in test-time scaling settings is largely unknown. In t
> [文本2]
> Large Language Models (LLMs), when used for conditional text generation, often produce hallucinations, i.e., information that is unfaithful or not grounded in the input context. This issue arises in typical conditional text generation tasks, such as text summarization and data-to-text generation, where the goal is to produce fluent text based on contextual input. When fine-tuned on specific domains, LLMs struggle to provide faithful answers to a given context, often adding information or generat
> 
> ===== AR434 =====
> [文本1]
> to million-scale LLM ranking, with test-time computation providing an additional means of improving ranking effectiveness.
> [文本2]
> offers new pathways for processing and analyzing this multifaceted data with increased efficiency and insight. Despite the fast pace of innovation in LLM research, there remains a significant gap in their practical adoption within the finance industry, where cautious integration and long-term validation are prioritized. This disparity has led to a slower implementation of emerging LLM techniques, despite their immense potential in financial applications. As a result, many of the latest advanceme

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "一项研究认为单个嵌入模型可兼顾检索与重排，这种判断基于它在哪个基准上的表现，又带来哪两方面的好处；而在把LLM判断用于信息检索评估时，为应对可复现性和评估方法不一致，提出了哪些测试、防护措施与协作框架？",
    "answer": "该判断基于模型在MTEB基准上改善嵌入性能，所强调的好处是兼具计算效率和有竞争力的排序准确率。针对可复现性挑战和评估方法不一致，提出的方案包括量化不良影响的测试、护栏，以及构建负责任地整合LLM判断的可复用测试集的协作框架。",
    "quote1": "Our findings indicate that a single embedding model can effectively unify retrieval and reranking",
    "quote2": "we propose tests to quantify adverse effects, guardrails, and a collaborative framework for constructing reusable test collections"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "KinyaColBERT结合了哪两类关键机制，并在何种语言和领域的检索基准上优于强基线及商业嵌入API？Flock在多少个知识图谱的实体与关系预测任务上达到最先进水平，并在哪个新诊断数据集上解决了现有知识图谱基础模型失败的问题？",
    "answer": "KinyaColBERT结合查询与文档间的后置词级交互，以及形态学分词加两层Transformer编码，在基尼亚卢旺达语农业检索基准上优于强基线和领先的商业文本嵌入API。Flock在来自不同领域的54个知识图谱上于实体预测和关系预测任务取得最先进表现，并在新的诊断数据集Petals上完美解决现有知识图谱基础模型会失败的问题。",
    "quote1": "integrates two key concepts: late word-level interactions between queries and documents",
    "quote2": "Flock perfectly solves our new diagnostic dataset Petals where current KGFMs fail"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "摘要生成研究考察了反馈质量、维度和粒度如何影响偏好学习，其中哪类反馈能显著改进摘要，监督微调与直接偏好优化被比较用于什么，所提出模型相对近10倍大的模型表现如何；检索增强生成中的RPO又代表哪一完整优化策略名称？",
    "answer": "高质量、多维度且细粒度的反馈能显著改进摘要生成；研究比较了监督微调和直接偏好优化这两种利用反馈的方法，并提出SummLlama3-8b，其表现优于体积近10倍大的模型。RPO的全称是Retrieval Preference Optimization for Robust Retrieval-Augmented Generation。",
    "quote1": "high-quality, multi-dimensional, fine-grained feedback significantly improves summary generation",
    "quote2": "RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "SCOPE通过怎样的选项放置策略来评估大语言模型，而IMB针对什么语言和领域的问答任务构建基准？",
    "answer": "SCOPE采用随机且反偏置的选项放置策略来评估大语言模型；IMB是面向意大利语医学领域的问答基准。",
    "quote1": "SCOPE: Stochastic and Counterbiased Option Placement for Evaluating Large Language Models",
    "quote2": "IMB: An Italian Medical Benchmark for Question Answering"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "关于思维链标记与计算机程序变量的关系，标题性结论是什么；而面向真实世界RAG应用的工作宣称能为LLM的哪类回应提供有效解决方案？",
    "answer": "标题性结论是思维链标记就是计算机程序变量；相关成果宣称能为真实世界RAG应用中的LLM可信回应提供有效解决方案。",
    "quote1": "Chain-of-Thought Tokens are Computer Program Variables",
    "quote2": "Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications."
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "为获取跨不同数据分布的最优超参数缩放规律，一项工作动用了近100万NVIDIA H800 GPU小时，从零训练3,700个不同规模与超参数的LLM，并计划公开哪些材料以促进复现？而德国立法合并评估工作把联邦法律公报文件中的1,862个修订单元链接到多少个有日期的快照对和多少部法规上？",
    "answer": "该缩放规律工作计划逐步公开全部损失测量值和模型检查点；德国立法合并评估将1,862个修订单元从130份联邦法律公报文件链接到149个有日期的LotI快照对，涉及4部法规，时间范围为2019年6月至2025年7月。",
    "quote1": "we will progressively release all loss measurements and model checkpoints through our designated repository",
    "quote2": "We link 1,862 amendment units from 130 Federal Law Gazette (German: Bundesgesetzblatt) documents"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "GReF的时延接近哪类模型，并已在哪个日活用户超过3亿的视频应用中显著改善了线上推荐质量？面向对话规划能力提升而提出的高效变体SAPIENT，用于权衡训练效率与性能，并在多少个基准数据集上被验证优于最先进基线？",
    "answer": "GReF的时延接近非自回归模型，并已部署在日活用户超过3亿的短视频应用快手，显著改善线上推荐质量。SAPIENT是为权衡训练效率与性能而提出的高效变体，在四个基准数据集上的广泛实验验证其优于最先进基线。",
    "quote1": "GReF has also been deployed in a real-world video app Kuaishou with over 300 million daily active users",
    "quote2": "Extensive experiments on four benchmark datasets validate the effectiveness of our approach"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "多语翻译中的灾难性遗忘研究关注哪些发生条件；一个结合检索增强生成、一致性相关性评估和结构化摘要的系统，先从向量数据库检索新闻文档后如何映射为完整新闻条目，再怎样评分、重排并生成分级摘要？",
    "answer": "相关研究关注多语翻译中灾难性遗忘的发生条件。该新闻系统先从向量数据库检索相关新闻文档并映射为完整新闻条目，再依据大语言模型评估赋予一致性相关性分数，按相关性重排并过滤低质量条目，最后依据相关性分数生成分级摘要。",
    "quote1": "Conditions for Catastrophic Forgetting in Multilingual Translation",
    "quote2": "The system first retrieves relevant news documents from a vector database, maps them to complete news items"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "在MULTITAT上，非英语数据相对英语的平均性能下降幅度是多少，这一结果被用来说明什么必要性；而PyTerrier-RAG扩展通过PyTerrier的哪种特殊记号便于搭建RAG流水线，并能让用户使用哪些标准数据集、评估指标和LLM阅读器？",
    "answer": "非英语数据相对英语平均下降19.4%，这一结果证明了MULTITAT的必要性。PyTerrier-RAG扩展利用PyTerrier独特的算符记号方便搭建RAG流水线，并提供对标准RAG数据集、评估指标以及最先进LLM阅读器的便捷访问，示例数据集包括Natural Questions。",
    "quote1": "on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT",
    "quote2": "easy access to standard RAG datasets and evaluation measures, state-of-the-art LLM readers"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "一份文本生成系统综述涵盖多少篇论文、时间跨度如何，并把相关贡献归入哪五类任务；NevIR复现工作又聚焦神经信息检索中的什么语言现象？",
    "answer": "该综述覆盖257篇论文，时间从2017年1月至2025年12月，并将文本生成贡献分为开放式文本生成、摘要、翻译、改写和问答五类任务。NevIR复现工作聚焦神经信息检索中的否定现象。",
    "quote1": "This review categorizes text generation contributions into five main tasks",
    "quote2": "Reproducing NevIR: Negation in Neural Information Retrieval"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "SC-dLLM如何以较少数据把预训练自回归LLM转换为分块连续状态生成，并通过哪两项训练目标让同一预测器适配MASK输入、连续状态和干净词元上下文；当不同模型上的压缩表现出现差异时，CoRECT为何被认为必要，且其代码、数据和结果公开在哪里？",
    "answer": "SC-dLLM是首个把预训练自回归LLM以低数据方式转换为分块连续状态生成的方法，它通过联合端点重建和内部去噪，使同一预测器适配MASK输入、连续状态及干净词元上下文。由于压缩方法的最优选择会随模型而变化，CoRECT被认为有助于进行一致比较并据此明智选择压缩方法；相关代码、数据和结果公开在GitHub和HuggingFace。",
    "quote1": "the first low-data conversion of pretrained autoregressive (AR) LLMs to blockwise continuous-state generation",
    "quote2": "Such variability highlights the necessity of CoRECT to enable consistent comparison and informed selection of compression methods."
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "为缓解简单问题上的思维链过度推理，一项方法为什么不直接惩罚推理长度，而要通过长度与质量比较来构造奖励，并希望同时改善什么；而关于信息检索学习方法的研究关注其什么性质？",
    "answer": "直接惩罚推理长度无法考虑问题复杂度的变化，因此该方法按长度和质量比较构造奖励，并在理论假设指导下同时提升解答正确性与简洁性。关于信息检索学习方法的研究关注其表现一致性。",
    "quote1": "Our approach constructs rewards through length and quality comparisons, guided by theoretical assumptions",
    "quote2": "Performance Consistency of Learning Methods for Information Retrieval Tasks"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "扩展测试时计算通常借助哪类外部非生成式评估器，而LLM-judges在自动评价中虽渐受欢迎，其作为测试时扩展评估器的有效性目前究竟如何？当LLM用于摘要和数据到文本等条件文本生成时，常出现哪类不忠实于输入的问题，特别是在特定领域微调后为何仍难给出忠实答案？",
    "answer": "测试时扩展通常借助奖励模型这类外部非生成式评估器；尽管LLM-judges在自动评价中日益流行，但其在测试时扩展设置中作为评估器的有效性仍很大程度上未知。条件文本生成中的LLM常产生幻觉，即不忠实或未以输入上下文为依据的信息；在特定领域微调后，它们仍难以针对给定上下文给出忠实答案，常添加信息或生成偏离上下文的内容。",
    "quote1": "their effectiveness as evaluators in test-time scaling settings is largely unknown",
    "quote2": "often produce hallucinations, i.e. information that is unfaithful or not grounded in the input context."
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "在百万规模LLM排序中，测试时计算可作为一种额外手段来改善什么；而在金融行业，LLM研究创新与实际采用之间的显著落差体现在什么优先取向上，并导致何种落地后果，尽管其应用潜力巨大？",
    "answer": "测试时计算可额外用于改善排序效果。金融行业优先考虑谨慎集成和长期验证，这种研究创新与实际采用之间的落差导致新兴LLM技术落地较慢，尽管它们在金融应用中具有巨大潜力。",
    "quote1": "with test-time computation providing an additional means of improving ranking effectiveness",
    "quote2": "there remains a significant gap in their practical adoption within the finance industry"
  }
]
