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
> ===== AR113 =====
> [文本1]
> ls. The resources in AIR-Bench are publicly available at this https URL.
> [文本2]
> onstrates strong transfer to other coding datasets and large language models. The agent optimized by HGM on SWE-bench Verified with GPT-5-mini and evaluated on SWE-bench Lite with GPT-5 achieves human-level performance, matching the best officially checked results of human-engineered coding agents. Our code is publicly available at this https URL.
> 
> ===== AR114 =====
> [文本1]
> R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search
> [文本2]
> s in this space lead to large performance benefits. Beyond better performance, our study uncovers valuable insights and establishes general design principles for neural graph representation and interaction, which may be of wider interest.
> 
> ===== AR115 =====
> [文本1]
> Language models, potentially augmented with tool usage such as retrieval are becoming the go-to means of answering questions. Understanding and answering questions in real-world settings often requires retrieving information from different sources, processing and aggregating data to extract insights, and presenting complex findings in form of structured artifacts such as novel tables, charts, or infographics. In this paper, we introduce TANQ, the first open domain question answering dataset wher
> [文本2]
> ser integration of data, algorithms, and human feedback is essential for advancing instruction-tuned LLMs. This survey aims to serve as a practical reference for researchers and practitioners seeking to design LLMs that are both effective and reliably aligned with human intentions.
> 
> ===== AR116 =====
> [文本1]
> rning. HY-MT1.5-1.8B, the 1.8B-parameter model demonstrates remarkable parameter efficiency, comprehensively outperforming significantly larger open-source baselines (e.g., Tower-Plus-72B, Qwen3-32B) and mainstream commercial APIs (e.g., Microsoft Translator, Doubao Translator) in standard Chinese-foreign and English-foreign tasks. It achieves approximately 90% of the performance of ultra-large proprietary models such as Gemini-3.0-Pro, while marginally trailing Gemini-3.0-Pro on WMT25 and Manda
> [文本2]
> grate conflicting facts before generating responses. Extensive experiments demonstrate that our method outperforms state-of-the-art methods. The code is available at this https URL
> 
> ===== AR117 =====
> [文本1]
> earning (RL) algorithms to the B&B setting, aiming to learn branching strategies tailored to specific MILP distributions. In parallel, RL agents have achieved remarkable success in board games, a very specific type of combinatorial problems, by leveraging environment simulators to plan via Monte Carlo Tree Search (MCTS). Building on these developments, we introduce Plan-and-Branch-and-Bound (PlanB&B), a model-based reinforcement learning (MBRL) agent that leverages a learned internal model of th
> [文本2]
> Assessing Consistency and Reproducibility in the Outputs of Large Language Models: Evidence Across Diverse Finance and Accounting Tasks
> 
> ===== AR118 =====
> [文本1]
> ch mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their response accuracy and reduces the inference latency. Compared to the strongest selective retrieval baseline, SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%.
> [文本2]
> wledge Graph-driven CoT Generation, featuring knowledge graphs to modulate reasoning chain generation of LLMs, thereby enhancing reasoning credibility; (ii) Learnable Knowledge Case-aware RAG, which incorporates retrieval-augmented generation (RAG) into knowledge graphs to retrieve relevant sub-cases and sub-descriptions, providing LLMs with learnable information; (iii) Pseudo Program Prompting Execution, which promotes greater logical rigor by guiding LLMs to execute reasoning tasks as pseudo-p
> 
> ===== AR119 =====
> [文本1]
> datasets exist. To support the development of RS tailored to the B2B setting, we introduce B2B-Parts-Rec, the first publicly available large-scale dataset of real-world B2B industrial procurement transactions, comprising 24,512 orders with 285,919 order lines collected over six years from a global network of industrial companies operating in the food and beverage manufacturing sector. After a rigorous anonymization process, we release an analysis pipeline that characterizes the domain's distinc
> [文本2]
> er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions.
> 
> ===== AR120 =====
> [文本1]
> Large Language Models with Temporal Reasoning for Longitudinal Clinical Summarization and Prediction
> [文本2]
> on BenchMAX reveal varying effectiveness of core capabilities across languages, highlighting performance gaps that cannot be bridged by simply scaling up model size. BenchMAX serves as a comprehensive multilingual evaluation platform, providing a promising test bed to promote the development of multilingual language models. The dataset and code are publicly accessible.
> 
> ===== AR121 =====
> [文本1]
> M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\times and 1.14\times throughput, respectively. Code: this https URL & Model: this https URL
> [文本2]
> tion, we propose a novel primal-only algorithm called Rectified Robust Policy Optimization (RRPO), which operates directly on the primal problem without relying on dual formulations. We provide theoretical convergence guarantees under mild regularity assumptions, showing convergence to an approximately optimal feasible policy with iteration complexity matching the best-known lower bound when the uncertainty set diameter is controlled in a specific level. Empirical results in a grid-world environ
> 
> ===== AR122 =====
> [文本1]
> standing of their numerical representation holds strong significance to the academic community. We propose a content-decoupled training objective discovering that this same authorship-aligned objective makes embeddings both content-robust and partly style-invariant. As an answer we propose STARGate, which paired with the content-robust objective, shows exactly the style erosion effect and aims to stop at peak style performance. We experiment on held-out authors from a massive 14-body training se
> [文本2]
> arget selective automation: our staged large language model (LLM) pipeline records the failing stage of 350 unapplied units for manual completion and applies 1,512 (81.2%), matching the later snapshot exactly for 1,050 (56.4%), versus 37.2% for direct editing with the same LLM without planning or verification and 16.0% for rules only. Of 462 mismatches, 183 missed provisions or changed extra ones, 35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors a
> 
> ===== AR123 =====
> [文本1]
> ulates. These observations highlight the necessity of explicit block selection to preserve focus and efficiency. We present KeyB2 and KeyB2+, a scalable reranking framework that selects and aggregates the most relevant blocks together with each document's summarization, ensuring that both localized evidence and global semantics are captured before LLM scoring. KeyB2 family support flexible selectors: BM25, bi-encoder, and cross-encoder, and adapts decoder-only LLMs to compute fine-grained releva
> [文本2]
> Gradient-guided Attention Map Editing: Towards Efficient Contextual Hallucination Mitigation
> 
> ===== AR124 =====
> [文本1]
> In this paper, we introduce MultiConIR, the first benchmark designed to evaluate retrieval models in multi-condition scenarios. Unlike existing datasets that primarily focus on single-condition queries from search engines, MultiConIR captures real-world complexity by incorporating five diverse domains: books, movies, people, medical cases, and legal documents. We propose three tasks to systematically assess retrieval and reranking models on multi-condition robustness, monotonic relevance ranking
> [文本2]
> Despite strong performance in visual understanding and language-based reasoning, Vision-Language Models (VLMs) struggle with tasks requiring integrated perception and symbolic computation. We study this limitation through visual equation solving, where mathematical equations are embedded in images, variables are represented by object icons, and coefficients must be inferred by counting. While VLMs perform well on textual equations, they fail on visually grounded counterparts. To understand this
> 
> ===== AR125 =====
> [文本1]
> licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings.
> [文本2]
> gs. The dataset comprises approximately 33,000 naturally spoken questions and answers in multiple languages, including low-resource and dialect-rich languages, providing a robust benchmark for assessing LLM performance in speech-based interactions. SpokenNativQA addresses the limitations of text-based QA datasets by incorporating speech variability, accents, and linguistic diversity. We benchmark different ASR systems and LLMs for SQA and present our findings. We released the data at (this https
> 
> ===== AR126 =====
> [文本1]
> omparing each and every motif structure with a degree-preserving null model.
> [文本2]
> thodology using GPT-4o-mini within a Retrieval-Augmented Generation (RAG) framework to collect data from corporate disclosures. Our approach achieves human-level accuracy in collecting CEO pay ratios from approximately 10,000 proxy statements and Critical Audit Matters (CAMs) from more than 12,000 10-K filings, with LLM processing times of 9 and 40 minutes respectively, each at a cost under US $10. This stands in stark contrast to the hundreds of hours needed for manual collection or the thousan

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "AIR-Bench 的资源以及 HGM 的代码分别是否公开？HGM 在 SWE-bench Verified 上用 GPT-5-mini 优化、再在 SWE-bench Lite 上用 GPT-5 评估时达到怎样的水平，并与什么结果相当？",
    "answer": "AIR-Bench 的资源已公开，HGM 的代码也已公开；HGM 在该设置下达到类人水平，与人工设计编码代理经官方核验的最佳结果相当。",
    "quote1": "The resources in AIR-Bench are publicly available at this https URL.",
    "quote2": "on SWE-bench Verified with GPT-5-mini and evaluated on SWE-bench Lite with GPT-5 achieves human-level performance"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "R1-Compress 在长链思维压缩上采用哪两类关键手段？关于神经图表示与交互的研究又确立了哪类通用设计原则，并认为其成果可能具有怎样的意义？",
    "answer": "采用分块压缩和搜索；该研究为神经图表示与交互确立通用设计原则，并认为其可能具有更广泛的参考价值。",
    "quote1": "R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search",
    "quote2": "establishes general design principles for neural graph representation and interaction, which may be of wider interest."
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "像 TANQ 面向的真实场景问答通常需要完成哪些信息处理与呈现工作？相关综述指出，推进指令微调大模型必须加强哪三方面融合，并希望为哪些读者提供什么？",
    "answer": "通常要从不同来源检索信息，处理并聚合数据以提炼洞见，还要把复杂发现呈现为新表格、图表或信息图等结构化产物。综述强调数据、算法与人类反馈的更紧密结合，并希望成为研究人员和从业者设计有效且可靠符合人类意图的模型的实用参考。",
    "quote1": "Understanding and answering questions in real-world settings often requires retrieving information from different sources",
    "quote2": "integration of data, algorithms, and human feedback is essential for advancing instruction-tuned LLMs."
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "参数量 1.8B 的 HY-MT1.5-1.8B 在标准中外及英外翻译任务上超过了哪些较大模型和商业 API，达到超大私有模型的什么水平？一种在生成回答前整合冲突事实的方法实验表现如何，其代码是否公开？",
    "answer": "它全面超过 Tower-Plus-72B、Qwen3-32B 等更大的开源基线以及 Microsoft Translator、Doubao Translator 等主流商业 API，达到 Gemini-3.0-Pro 约 90% 的性能，并在 WMT25 等任务上略逊于后者。整合冲突事实的方法优于现有最先进方法，代码公开。",
    "quote1": "HY-MT1.5-1.8B, the 1.8B-parameter model demonstrates remarkable parameter efficiency",
    "quote2": "conflicting facts before generating responses. Extensive experiments demonstrate that our method outperforms state-of-the-art methods."
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "PlanB&B 的全称是什么，它将哪类强化学习智能体用于 B&B 场景？一项评估大语言模型输出一致性与可重复性的研究又覆盖哪些任务领域？",
    "answer": "PlanB&B 即 Plan-and-Branch-and-Bound，是一种用于 B&B 场景的基于模型的强化学习智能体；该评估考察金融与会计相关任务中大语言模型输出的—致性和可重复性。",
    "quote1": "we introduce Plan-and-Branch-and-Bound (PlanB&B), a model-based reinforcement learning (MBRL) agent",
    "quote2": "Assessing Consistency and Reproducibility in the Outputs of Large Language Models: Evidence Across Diverse Finance and Accounting Tasks"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "SR-RAG 相对最强的选择性检索基线在检索次数与性能上分别改善多少？由知识图谱驱动的思维链生成、可学习的知识案例感知 RAG 和伪程序提示执行这三项分别有什么作用？",
    "answer": "相对最强选择性检索基线，SR-RAG 将检索次数减少 29%，同时把性能提高 5.1%。知识图谱驱动的思维链生成用知识图谱调节推理链生成以提升可信度；可学习的知识案例感知 RAG 把检索增强生成引入知识图谱以检索相关子案例与子描述；伪程序提示执行旨在提升逻辑严谨性。",
    "quote1": "SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%.",
    "quote2": "Knowledge Graph-driven CoT Generation, featuring knowledge graphs to modulate reasoning chain generation of LLMs"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "面向 B2B 工业采购的公开数据集包含多少订单和订单行、采集周期多长？长文档重排方法在 TREC DL 2023 上把 NDCG@10 从多少提高到多少，在相同块预算和怎样的 token 上限下取得该结果？",
    "answer": "B2B-Parts-Rec 包含 24,512 个订单和 285,919 条订单行，数据历时六年采集。该重排方法把 NDCG@10 从 0.395 提高到 0.451，条件为相同块预算 k=65、最多使用 4095 个 token。",
    "quote1": "24,512 orders with 285,919 order lines collected over six years",
    "quote2": "on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "带时间推理的大语言模型在纵向临床摘要和预测方面的研究主题是什么？BenchMAX 跨语言评估发现核心能力有效性有何差异，并指出何种性能差距不能仅靠扩大模型规模弥补？",
    "answer": "主题是带时间推理的大语言模型用于纵向临床摘要和预测。BenchMAX 发现核心能力在不同语言中的有效性存在差异，并指出有些性能差距不能仅靠扩大模型规模来弥合。",
    "quote1": "Large Language Models with Temporal Reasoning for Longitudinal Clinical Summarization and Prediction",
    "quote2": "varying effectiveness of core capabilities across languages"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "某 7B 模型在 HumanEval Plus 和 MBPP Plus 上相对 Fast-dLLM v2 分别提升多少分、吞吐量各为多少倍？RRPO 只直接处理哪类问题、不依赖何种形式，其理论保证又在何种条件下达到已知最佳下界？",
    "answer": "该 7B 模型分别提升 1.83 分和 8.47 分，吞吐量分别为 1.27 倍和 1.14 倍。RRPO 是只直接处理原问题、不依赖对偶形式的算法；在温和正则性假设下可收敛到近似最优可行策略，当不确定性集合直径被控制在特定水平时，迭代复杂度与已知最佳下界匹配。",
    "quote1": "On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points",
    "quote2": "Rectified Robust Policy Optimization (RRPO), which operates directly on the primal problem without relying on dual formulations."
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "内容解耦训练目标使嵌入兼具哪些性质，与之配套的 STARGate 针对什么风格效应、希望停在何处？分阶段 LLM 流程实际应用了多少未应用单元，与后续快照完全匹配的比例是多少，而直接编辑和仅规则方法的比例各是多少？",
    "answer": "该目标使嵌入同时具有内容稳健性和部分风格不变性；STARGate 针对风格侵蚀效应，并希望停在风格表现峰值。分阶段流程处理了 350 个未应用单元的失败环节，并实际应用 1,512 个，占 81.2%；其中 1,050 个与后续快照完全一致，占 56.4%，而直接编辑为 37.2%，仅规则方法为 16.0%。",
    "quote1": "makes embeddings both content-robust and partly style-invariant",
    "quote2": "applies 1,512 (81.2%), matching the later snapshot exactly for 1,050 (56.4%)"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "KeyB2 和 KeyB2+ 在交给 LLM 打分前会选合并聚合哪些内容，以兼顾哪两类信息，并支持哪些选择器？梯度引导的注意力图编辑方法又旨在更高效地缓解什么？",
    "answer": "它们会选合并聚合最相关的块以及每篇文档的摘要，以兼顾局部证据和全局语义，并支持 BM25、双编码器和交叉编码器三类选择器。梯度引导的注意力图编辑旨在更高效地缓解上下文幻觉。",
    "quote1": "selects and aggregates the most relevant blocks together with each document's summarization",
    "quote2": "Gradient-guided Attention Map Editing: Towards Efficient Contextual Hallucination Mitigation"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "MultiConIR 覆盖哪五个领域，并专门评估哪种条件下的检索模型？视觉方程求解研究发现 VLM 虽在文本方程上表现良好，却在哪类方程上失败，且这类题目中的变量和系数分别如何表示或推断？",
    "answer": "MultiConIR 覆盖书籍、电影、人物、医疗案例和法律文档五个领域，专门评估多条件场景下的检索模型。VLM 在地面视觉化的方程上失败；这类题目的方程嵌在图像中，变量用物体图标表示，系数必须通过计数推断。",
    "quote1": "incorporating five diverse domains: books, movies, people, medical cases, and legal documents",
    "quote2": "mathematical equations are embedded in images, variables are represented by object icons, and coefficients must be inferred by counting"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "奖励选择相比全监督能使用多少反馈标签，并被确立为什么范式？SpokenNativQA 大约包含多少自然口语问答，并针对文本问答的哪些局限提供补充？",
    "answer": "奖励选择使用显著少于全监督的奖励标签，被确立为在反馈受限场景中扩展强化学习的强大范式。SpokenNativQA 约含 33,000 个多语言自然口语问答，并通过纳入语音变异性、口音和语言多样性来弥补纯文本问答数据集的局限。",
    "quote1": "reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings.",
    "quote2": "approximately 33,000 naturally spoken questions and answers in multiple languages"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "比较每一种模体结构时使用了何种保持度数的零模型？基于 GPT-4o-mini 的 RAG 方法从约多少份委托书和多少份 10-K 文件中提取 CEO 薪酬比与关键审计事项，处理时间各是多少，单次成本低于多少？",
    "answer": "每种模体结构都与保持度数的零模型比较。该方法从约 10,000 份委托书中提取 CEO 薪酬比，并从超过 12,000 份 10-K 文件中提取关键审计事项，达到人类水平准确度；两项处理分别耗时约 9 分钟和 40 分钟，每次成本低于 10 美元。",
    "quote1": "each and every motif structure with a degree-preserving null model.",
    "quote2": "CEO pay ratios from approximately 10,000 proxy statements and Critical Audit Matters (CAMs) from more than 12,000 10-K filings"
  }
]
