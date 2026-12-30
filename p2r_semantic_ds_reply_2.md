# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。下面每条给出：生成问题 query、两段源文本 text1/text2、以及对应逐字 quote1/quote2。请只依据所给文本判断：
> 1) natural：query 是否自然、自包含、无编号/文本1/文本2/A/B/材料等标签污染？
> 2) one_question：query 是否单一自然问句（只有一个问号/一件事），不是两个独立问题用并/另外/此外/同时/以及/and机械并列，也不是两个子问拼在一起？
> 3) both_required：query 是否必须同时使用 text1 和 text2 的具体事实才能完整回答（单靠任一文本无法完整回答）？
> 4) leakage：query 是否整段照抄/直接泄漏 quote1 或 quote2 长片段？
> 只输出一个 ```json 代码块，数组对象：{"pid":"PP01","natural":true/false,"one_question":true/false,"both_required":"true|false|uncertain","leakage":true/false,"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "pid": "PP24",
>   "query": "在TANQ最佳基线Gemini Flash总体F1仅为60.7并落后人类12.3分的复杂开放域表格问答评估背景下，经DIVER-QA验证的NLI加词面匹配方案在长式问答准确率和计算开销上表现如何，从而可作为低成本评测选择？",
>   "quote1": "Our best-performing baseline, Gemini Flash reaches an overall F1 score of 60.7, lagging behind human performance by 12.3 points.",
>   "quote2": "matches GPT-4o's accuracy (89.9%) on long-form QA, while requiring orders-of-magnitude fewer parameters.",
>   "text1": "TANQ: An open domain dataset of table answered questions\n\nLanguage models, potentially augmented with tool usage such as retrieval are becoming the go-to means of answering questions. Understanding and answering questions in real-world settings often requires retrieving information from different sources, processing and aggregating data to extract insights, and presenting complex findings in form of structured artifacts such as novel tables, charts, or infographics. In this paper, we introduce TANQ, the first open domain question answering dataset where the answers require building tables from information across multiple sources. We release the full source attribution for every cell in the resulting table and benchmark state-of-the-art language models in open, oracle, and closed book setups. Our best-performing baseline, Gemini Flash reaches an overall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead.",
>   "text2": "Revisiting NLI: Towards Cost-Effective and Human-Aligned Metrics for Evaluating LLMs in Question Answering\n\nEvaluating answers from state-of-the-art large language models (LLMs) is challenging: lexical metrics miss semantic nuances, whereas \"LLM-as-Judge\" scoring is computationally expensive. We re-evaluate a lightweight alternative -- off-the-shelf Natural Language Inference (NLI) scoring augmented by a simple lexical-match flag and find that this decades-old technique matches GPT-4o's accuracy (89.9%) on long-form QA, while requiring orders-of-magnitude fewer parameters. To test human alignment of these metrics rigorously, we introduce DIVER-QA, a new 3000-sample human-annotated benchmark spanning five QA datasets and five candidate LLMs. Our results highlight that inexpensive NLI-based evaluation remains competitive and offer DIVER-QA as an open resource for future metric research."
>  },
>  {
>   "pid": "PP08",
>   "query": "在评估大语言模型能力时，以故事情节漏洞检测为核心的 FlawedFictions 与要求按步骤执行字符串匹配指标的 MCBench，在推理对象和评分客观性上有何不同？",
>   "quote1": "state-of-the-art LLMs struggle in accurately solving FlawedFictions regardless of the reasoning effort allowed",
>   "quote2": "execute string-matching NLP metrics by strictly following step-by-step instructions",
>   "text1": "Finding Flawed Fictions: Evaluating Complex Reasoning in Language Models via Plot Hole Detection\n\nStories are a fundamental aspect of human experience. Engaging deeply with stories and spotting plot holes -- inconsistencies in a storyline that break the internal logic or rules of a story's world -- requires nuanced reasoning skills, including tracking entities and events and their interplay, abstract thinking, pragmatic narrative understanding, commonsense and social reasoning, and theory of mind. As Large Language Models (LLMs) increasingly generate, interpret, and modify text, rigorously assessing their narrative consistency and deeper language understanding becomes critical. However, existing benchmarks focus mainly on surface-level comprehension. In this work, we propose plot hole detection in stories as a proxy to evaluate language understanding and reasoning in LLMs. We introduce FlawedFictionsMaker, a novel algorithm to controllably and carefully synthesize plot holes in human-written stories. Using this algorithm, we construct a benchmark to evaluate LLMs' plot hole detection abilities in stories -- FlawedFictions -- , which is robust to contamination, with human filtering ensuring high quality. We find that state-of-the-art LLMs struggle in accurately solving FlawedFictions regardless of the reasoning effort allowed, with performance significantly degrading as story length increases. Finally, we show that LLM-based story summarization and story generation are prone to introducing plot holes, with more than 50% and 100% increases in plot hole detection rates with respect to human-written originals.",
>   "text2": "Metric Calculating Benchmark: Code-Verifiable Complicate Instruction Following Benchmark for Large Language Models\n\nRecent frontier-level LLMs have saturated many previously difficult benchmarks, leaving little room for further differentiation. This progress highlights the need for challenging benchmarks that provide objective verification. In this paper, we introduce MCBench, a benchmark designed to evaluate whether LLMs can execute string-matching NLP metrics by strictly following step-by-step instructions. Unlike prior benchmarks that depend on subjective judgments or general reasoning, MCBench offers an objective, deterministic and codeverifiable evaluation. This setup allows us to systematically test whether LLMs can maintain accurate step-by-step execution, including instruction adherence, numerical computation, and long-range consistency in handling intermediate results. To ensure objective evaluation of these abilities, we provide a parallel reference code that can evaluate the accuracy of LLM output. We provide three evaluative metrics and three benchmark variants designed to measure the detailed instruction understanding capability of LLMs. Our analyses show that MCBench serves as an effective and objective tool for evaluating the capabilities of cutting-edge LLMs."
>  },
>  {
>   "pid": "PP07",
>   "query": "在需要利用多轮历史推进交流的对话系统中，MapDia 的检索增强历史话题机制与 ContingentChat 面向在 100M 词上训练的 BabyLM 的师生后训练，各自侧重培养哪一层面的对话能力？",
>   "quote1": "featuring three modules: Topic Summarization, Topic Retrieval, and Proactive Topic-shifting Detection and Generation",
>   "quote2": "benchmarks and improves multi-turn contingency in a BabyLM trained on 100M words",
>   "text1": "Interpersonal Memory Matters: A New Task for Proactive Dialogue Utilizing Conversational History\n\nProactive dialogue systems aim to empower chatbots with the capability of leading conversations towards specific targets, thereby enhancing user engagement and service autonomy. Existing systems typically target pre-defined keywords or entities, neglecting user attributes and preferences implicit in dialogue history, hindering the development of long-term user intimacy. To address these challenges, we take a radical step towards building a more human-like conversational agent by integrating proactive dialogue systems with long-term memory into a unified framework. Specifically, we define a novel task named Memory-aware Proactive Dialogue (MapDia). By decomposing the task, we then propose an automatic data construction method and create the first Chinese Memory-aware Proactive Dataset (ChMapData). Furthermore, we introduce a joint framework based on Retrieval Augmented Generation (RAG), featuring three modules: Topic Summarization, Topic Retrieval, and Proactive Topic-shifting Detection and Generation, designed to steer dialogues towards relevant historical topics at the right time. The effectiveness of our dataset and models is validated through both automatic and human evaluations. We release the open-source framework and dataset at this https URL.",
>   "text2": "Teacher Demonstrations in a BabyLM's Zone of Proximal Development for Contingent Multi-Turn Interaction\n\nMulti-turn dialogues between a child and a caregiver are characterized by a property called contingency - that is, prompt, direct, and meaningful exchanges between interlocutors. We introduce ContingentChat, a teacher-student framework that benchmarks and improves multi-turn contingency in a BabyLM trained on 100M words. Using a novel alignment dataset for post-training, BabyLM generates responses that are more grammatical and cohesive. Experiments with adaptive teacher decoding strategies show limited additional gains. ContingentChat demonstrates the benefits of targeted post-training for dialogue quality and indicates that contingency remains a challenging goal for BabyLMs."
>  },
>  {
>   "pid": "PP01",
>   "query": "面对 BRIGHT 这类长而推理密集的查询，查询侧 BM25 所揭示的复现差异与 E²Rank 的嵌入式统一重排应如何在检索排序流程中区分作用层面，才不至于把二者误当作同一层面的替代？",
>   "quote1": "BRIGHT's implementation of BM25, which applies BM25 on the query rather than using the standard bag-of-words approach",
>   "quote2": "extends a single text embedding model to perform both high-quality retrieval and listwise reranking",
>   "text1": "Lighting the Way for BRIGHT: Reproducible Baselines with Anserini, Pyserini, and RankLLM\n\nThe BRIGHT benchmark is a dataset consisting of reasoning-intensive queries over diverse domains. We explore retrieval results on BRIGHT using a range of retrieval techniques, including sparse, dense, and fusion methods, and establish reproducible baselines. We then apply listwise reranking with large language models (LLMs) to further investigate the impact of reranking on reasoning-intensive queries. These baselines are integrated into popular retrieval and reranking toolkits Anserini, Pyserini, and RankLLM, with two-click reproducibility that makes them easy to build upon and convenient for further development. While attempting to reproduce the results reported in the original BRIGHT paper, we find that the provided BM25 scores differ notably from those that we obtain using Anserini and Pyserini. We discover that this difference is due to BRIGHT's implementation of BM25, which applies BM25 on the query rather than using the standard bag-of-words approach, as in Anserini, to construct query vectors. This difference has become increasingly relevant due to the rise of longer queries, with BRIGHT's lengthy reasoning-intensive queries being a prime example, and further accentuated by the increasing usage of retrieval-augmented generation, where LLM prompts can grow to be much longer than ''traditional'' search engine queries. Our observation signifies that it may be time to reconsider BM25 approaches going forward in order to better accommodate emerging applications. To facilitate this, we integrate query-side BM25 into both Anserini and Pyserini.",
>   "text2": "$\\text{E}^2\\text{Rank}$: Your Text Embedding can Also be an Effective and Efficient Listwise Reranker\n\nText embedding models serve as a fundamental component in real-world search applications. By mapping queries and documents into a shared embedding space, they deliver competitive retrieval performance with high efficiency. However, their ranking fidelity remains limited compared to dedicated rerankers, especially recent LLM-based listwise rerankers, which capture fine-grained query-document and document-document interactions. In this paper, we propose a simple yet effective unified framework \\text{E}^2\\text{Rank}, means Efficient Embedding-based Ranking (also means Embedding-to-Rank), which extends a single text embedding model to perform both high-quality retrieval and listwise reranking through continued training under a listwise ranking objective, thereby achieving strong effectiveness with remarkable efficiency. By applying cosine similarity between the query and document embeddings as a unified ranking function, the listwise ranking prompt, which is constructed from the original query and its candidate documents, serves as an enhanced query enriched with signals from the top-K documents, akin to pseudo-relevance feedback (PRF) in traditional retrieval models. This design preserves the efficiency and representational quality of the base embedding model while significantly improving its reranking performance. Empirically, \\textrm{E}^2\\text{Rank} achieves state-of-the-art results on the BEIR reranking benchmark and demonstrates competitive performance on the reasoning-intensive BRIGHT benchmark, with very low reranking latency. We also show that the ranking training process improves embedding performance on the MTEB benchmark. Our findings indicate that a single embedding model can effectively unify retrieval and reranking, offering both computational efficiency and competitive ranking accuracy."
>  },
>  {
>   "pid": "PP11",
>   "query": "在RAG中抑制低质量检索干扰时，SR-RAG让模型在外部检索和自身参数知识表达之间作选择，与EDC2-RAG依赖文档间潜在关系清除无关和冗余内容，这两种路线在核心机制上有什么差异？",
>   "quote1": "SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge.",
>   "quote2": "utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content",
>   "text1": "Self-Routing RAG: Binding Selective Retrieval with Knowledge Verbalization\n\nSelective retrieval improves the accuracy and efficiency of retrieval-augmented generation (RAG) by reducing distractions from low-quality retrievals. However, existing approaches underutilize the inherent knowledge of large language models (LLMs), leading to suboptimal retrieval decisions and degraded generation performance. To bridge this gap, we propose Self-Routing RAG (SR-RAG), a novel framework that binds selective retrieval with knowledge verbalization. SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge. To this end, we design a multi-task objective that jointly optimizes an LLM for knowledge source selection, knowledge verbalization, and response generation. SR-RAG further incorporates a nearest neighbor search mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their response accuracy and reduces the inference latency. Compared to the strongest selective retrieval baseline, SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%.",
>   "text2": "Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation\n\nRetrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to their limited ability to exploit fine-grained inter-document relationships, current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content, which may cause error in the generation results. To address these limitations, we propose an Efficient Dynamic Clustering-based document Compression framework (EDC2-RAG) that utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content. We validate our approach, built upon GPT-3.5-Turbo and GPT-4o-mini, on widely used knowledge-QA and Hallucination-Detection datasets. Experimental results show that our method achieves consistent performance improvements across various scenarios and experimental settings, demonstrating strong robustness and applicability. Our code and datasets are available at this https URL."
>  },
>  {
>   "pid": "PP05",
>   "query": "在长篇叙事总结这类长文本生成中，计划引导小模型方案因计划本身也会出现幻觉而未能改善忠实度，这一局限与 LongGuide 用指标指南和输出约束指南补足示例学习对任务分布暴露不足的做法有何不同？",
>   "quote1": "plans are equally likely to contain hallucinations compared to summaries",
>   "quote2": "two parallel streams of guidelines capturing task language and format properties",
>   "text1": "Exploration of Plan-Guided Summarization for Narrative Texts: the Case of Small Language Models\n\nPlan-guided summarization attempts to reduce hallucinations in small language models (SLMs) by grounding generated summaries to the source text, typically by targeting fine-grained details such as dates or named entities. In this work, we investigate whether plan-based approaches in SLMs improve summarization in long document, narrative tasks. Narrative texts' length and complexity often mean they are difficult to summarize faithfully. We analyze existing plan-guided solutions targeting fine-grained details, and also propose our own higher-level, narrative-based plan formulation. Our results show that neither approach significantly improves on a baseline without planning in either summary quality or faithfulness. Human evaluation reveals that while plan-guided approaches are often well grounded to their plan, plans are equally likely to contain hallucinations compared to summaries. As a result, the plan-guided summaries are just as unfaithful as those from models without planning. Our work serves as a cautionary tale to plan-guided approaches to summarization, especially for long, complex domains such as narrative texts. Code available at this https URL",
>   "text2": "Beyond In-Context Learning: Aligning Long-form Generation of Large Language Models via Task-Inherent Attribute Guidelines\n\nIn-context learning (ICL) is an important yet not fully understood ability of pre-trained large language models (LLMs). It can greatly enhance task performance using a few examples, termed demonstrations, without fine-tuning. Although effective in question answering, ICL often underperforms in long-form generation tasks such as summarization. Under appropriately realistic assumptions, we empirically and theoretically show that ICL demonstrations alone are insufficient to teach LLMs the task language and format distributions for generation. We argue for explicit exposure to the task distributions and hypothesize that defining them by prompting enhances model performance. To this end, we present LongGuide, which efficiently generates two parallel streams of guidelines capturing task language and format properties: (i) Metric Guidelines (MGs) that instruct models to optimize self-evaluated metrics; and (ii) Output Constraint Guidelines (OCGs) that constrain generation at both token and sentence levels. LongGuide automatically selects the best combination of guidelines, improving both strong open- and closed-source LLMs by over 5% in both zero- and few-shot settings. We show that LongGuide is generalizable, learnable by weak models to enhance strong ones, and integrates synergistically with automatic prompt optimizers."
>  },
>  {
>   "pid": "PP19",
>   "query": "在评估大语言模型的代码能力时，为什么仅看它能否生成并通过功能校验的跨语言互操作代码，还不足以说明它具备定位程序首个错误的能力？",
>   "quote1": "Results reveal that even the best-performing models struggle with CPL scenarios",
>   "quote2": "can rank a correct line of code above a faulty alternative yet struggle to locate the first error in a program",
>   "text1": "CrossPL: Evaluating Large Language Models on Cross Programming Language Code Generation\n\nAs large language models (LLMs) become increasingly embedded in software engineering workflows, a critical capability remains underexplored: generating correct code that enables cross-programming-language (CPL) interoperability. This skill is essential for building complex systems that integrate components written in multiple languages via mechanisms like inter-process communication (IPC). To bridge this gap, we present CrossPL, the first benchmark designed to systematically evaluate LLMs' ability to generate CPL-interoperating code. CrossPL comprises 1,982 tasks centered around IPC, covering six widely-used programming languages and seven representative CPL techniques. We construct this benchmark by (i) analyzing 19,169 multi-language GitHub repositories using 156 hand-crafted finite state machines (FSMs), and (ii) developing an LLM-based pipeline that automatically extracts CPL code snippets, generates task instructions, and validates functional correctness. We evaluate 14 state-of-the-art general-purpose LLMs and 6 code-oriented LLMs released in the past three years on CrossPL via FSM-based validation. Results reveal that even the best-performing models struggle with CPL scenarios, underscoring the need for more targeted research in this space. Our benchmark and code are available at: this https URL.",
>   "text2": "BalPRM: Balanced Multi-Domain Adaptation of Process Reward Models\n\nA mathematical process reward model (PRM) can rank a correct line of code above a faulty alternative yet struggle to locate the first error in a program. How does adaptation change these abilities when mathematical supervision far outweighs data from new domains? We study tool-assisted scientific reasoning and line-level code verification. On Llama, full fine-tuning with a new classifier improves science verification but weakens mathematical step discrimination and code ranking. BalPRM retains the original reward readout and trains low-rank adapters with mathematical replay. Both proportional and tempered sampling largely preserve math discrimination and code ranking on Llama. At a fixed budget, tempered sampling improves first-error F1 in science and code over proportional sampling on both Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
>  },
>  {
>   "pid": "PP12",
>   "query": "普适超参数缩放律对哪些模型和数据变化保持稳健，与冻结接口上逐层增长方案在何种受约束条件下仍能继续学习，这两者所覆盖的条件范围有何关键差异？",
>   "quote1": "These laws demonstrate remarkable robustness across variations in model sparsity, training data distribution, and model shape.",
>   "quote2": "useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget",
>   "text1": "Predictable Scale: Part I -- Optimal Hyperparameter Scaling Law in Large Language Model Pretraining\n\nThe impressive capabilities of Large Language Models (LLMs) across diverse tasks are now well-established, yet their effective deployment necessitates careful hyperparameter optimization. Through extensive empirical studies involving grid searches across diverse configurations, we discover universal scaling laws governing these hyperparameters: optimal learning rate follows a power-law relationship with both model parameters and data sizes, while optimal batch size scales primarily with data sizes. Our analysis reveals a convex optimization landscape for hyperparameters under fixed models and data size conditions. This convexity implies an optimal hyperparameter plateau. We contribute a universal, plug-and-play optimal hyperparameter tool for the community. Its estimated values on the test set are merely 0.09% away from the globally optimal LLM performance found via an exhaustive search. These laws demonstrate remarkable robustness across variations in model sparsity, training data distribution, and model shape. To our best known, this is the first work that unifies different model shapes and structures, such as Mixture-of-Experts models and dense transformers, as well as establishes optimal hyperparameter scaling laws across diverse data distributions. This exhaustive optimization process demands substantial computational resources, utilizing nearly one million NVIDIA H800 GPU hours to train 3,700 LLMs of varying sizes and hyperparameters from scratch and consuming approximately 100 trillion tokens in total. To facilitate reproducibility and further research, we will progressively release all loss measurements and model checkpoints through our designated repository this https URL",
>   "text2": "Growing Transformers: Modular Composition and Layer-wise Expansion on a Frozen Substrate\n\nWe study a constrained training regime for decoder-only Transformers in which the token interface is fixed, previously trained dense blocks are not reopened, and the active trainable parameter set is kept approximately constant as depth grows. Starting from a shallow model, we stack new blocks and train only the newest blocks and the LM head; optional LoRA phases provide limited global readjustment under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whether this regime matches tuned monolithic pretraining.\nIn a common-protocol 9-layer study on a frozen Unicode substrate, the constructive frozen-Unicode model uses 105.0M active trainable parameters, compared with 180.5M for the interface-matched monolithic frozen baseline and 247.6M for the fully trainable monolithic baseline. We then consider an extreme fixed interface: each token is represented only by a frozen 16-dim binary token-ID code, deterministically lifted to d_model, so the resulting token embedding matrix has rank at most 16. Even in this setting, continued growth remains viable. In a 68.9B-token run on FineWeb-Edu + Cosmopedia, a 16-layer 269.7M model trained above this fixed interface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a clear tradeoff against dense monolithic training in final perplexity."
>  }
> ]

---

## 顾问答复

```json
[
  {
    "pid": "PP24",
    "natural": true,
    "one_question": true,
    "both_required": "false",
    "leakage": false,
    "reason": "问NLI方案表现与低成本，text2即可回答；TANQ仅背景，非必需。"
  },
  {
    "pid": "PP08",
    "natural": true,
    "one_question": true,
    "both_required": "true",
    "leakage": false,
    "reason": "比较两基准的推理对象与评分客观性，需两文事实。"
  },
  {
    "pid": "PP07",
    "natural": true,
    "one_question": true,
    "both_required": "true",
    "leakage": false,
    "reason": "需分别取MapDia与ContingentChat的能力侧重事实。"
  },
  {
    "pid": "PP01",
    "natural": true,
    "one_question": true,
    "both_required": "true",
    "leakage": false,
    "reason": "需BM25查询侧差异与E²Rank统一检索重排机制方可比较。"
  },
  {
    "pid": "PP11",
    "natural": true,
    "one_question": true,
    "both_required": "true",
    "leakage": false,
    "reason": "需两文各自核心机制事实才能比较差异。"
  },
  {
    "pid": "PP05",
    "natural": true,
    "one_question": true,
    "both_required": "true",
    "leakage": false,
    "reason": "需计划引导幻觉局限与LongGuide指南机制两文事实。"
  },
  {
    "pid": "PP19",
    "natural": true,
    "one_question": true,
    "both_required": "true",
    "leakage": false,
    "reason": "需CrossPL功能校验与BalPRM首错定位区别两文事实。"
  },
  {
    "pid": "PP12",
    "natural": true,
    "one_question": true,
    "both_required": "true",
    "leakage": false,
    "reason": "需两文各自稳健条件与受约束继续学习条件来比较范围。"
  }
]
```
