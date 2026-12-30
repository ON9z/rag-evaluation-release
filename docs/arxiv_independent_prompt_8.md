你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "记录一次未通过的预注册检验时，实际观察到的方向与事先预测哪里相反、D3 与 D1 各有多少条记录表现为谓词给 `na` 而标注者看到了结构；生命周期表里哪些面算“实测”，两列为何不能相减，逐面日志在哪里？",
  "gold_answer": "事先预计的是谓词与标注在 D1 上系统性单向分歧、且为谓词假阳；实际方向相反，是谓词返回 `na` 而标注者看到了结构，D3 有 32/41、D1 有 24/41。三个“实测”面是 `量化/压缩`、`评测/课程`、`持续学习`，另计 `设计` 的部分准入；两列不许相减，也不能把准入列件数填进第三列，因为第三列是 A5 的读数。逐面日志是 `logs/tmp/_mc4/lifecycle_faces_perface_20261030.log`，整表日志是 `logs/tmp/_mc4/lifecycle_faces_20261030.log`。",
  "contexts": [
   {
    "chunk_id": 1400,
    "text": "relevance judgments, and some have already reached the effectiveness of humans as rankers, providing evidence that test collections can expire."
   },
   {
    "chunk_id": 1396,
    "text": "Variations in Relevance Judgments and the Shelf Life of Test Collections"
   },
   {
    "chunk_id": 138,
    "text": "Logical Consistency is Vital: Neural-Symbolic Information Retrieval for Negative-Constraint Queries"
   },
   {
    "chunk_id": 26,
    "text": "ization. Experiments show that ClueAnchor significantly outperforms prior RAG baselines in the completeness and robustness of reasoning. Further analysis confirms its strong resilience to noisy or partially relevant retrieved content, as well as its capability to identify supporting evidence even in the absence of explicit clue supervision during inference. All codes are available at this https URL."
   },
   {
    "chunk_id": 1434,
    "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
   },
   {
    "chunk_id": 124,
    "text": "A Survey of Long-Document Retrieval in the PLM and LLM Era"
   },
   {
    "chunk_id": 922,
    "text": "o construct fine-grained joint embeddings for prediction. Experiments on two benchmark datasets across both in-domain and cross-domain scenarios demonstrate that KEPLA consistently outperforms state-of-the-art baselines. Furthermore, interpretability analyses based on knowledge graph relations and cross attention maps provide valuable insights into the underlying predictive mechanisms."
   },
   {
    "chunk_id": 903,
    "text": "tance and their structural positions, the influence of semantic node types, and how graph metrics correspond to the influence of components within the explanations process."
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 856,
    "text": "ntire graphs. Through comprehensive experiments on 31 diverse benchmarks spanning transductive, inductive, and cross-domain settings, we demonstrate consistent state-of-the-art performance with minimal adaptation, improving the prediction performance by up to 35\\% compared to the strongest baselines."
   }
  ],
  "jid": "IA57"
 },
 {
  "query": "一个候选因子要满足“可归因”，需要满足什么增量与中性化后的条件？配套的功效/样本量脚本在本轮自测通过后，MDE 为 0.15 与 0.10 的评估对分别是多少，其中 0.15 含 20% 余量时又是多少？",
  "gold_answer": "可归因要求它不能是别的因子的马甲，即组合增量要大于 0，且中性化后仍存活。功效/样本量脚本自测给出 MDE 0.15 时评估对为 84.8，含 20% 余量为 107；MDE 0.10 时为 193.8。",
  "contexts": [
   {
    "chunk_id": 188,
    "text": "ers accordingly. Experiments demonstrate that models considering conditions before answering improve answer accuracy by 11.75%, with an additional 7.15% gain when conditions are explicitly provided. These results highlight that apparent hallucinations may stem from inherent query ambiguity rather than model failure, and demonstrate the effectiveness of condition reasoning in QA, providing researchers with tools for rigorous evaluation."
   },
   {
    "chunk_id": 932,
    "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
   },
   {
    "chunk_id": 220,
    "text": "ce on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Furthermore, Ours outperforms other baselines by an average of 3.3, demonstrating its effectiveness."
   },
   {
    "chunk_id": 53,
    "text": "ch mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their response accuracy and reduces the inference latency. Compared to the strongest selective retrieval baseline, SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%."
   },
   {
    "chunk_id": 650,
    "text": "d demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reasoning accuracy. On MATH500, R1-Compress achieves an accuracy of 92.4%, with only a 0.6% drop compared to the Long-CoT baseline, while reducing token usage by about 20%. Source code will be available at this https URL"
   },
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 1501,
    "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
   },
   {
    "chunk_id": 719,
    "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
   },
   {
    "chunk_id": 1344,
    "text": "decisions based on market data and sentiment analysis. Evaluated on data from 2018 to 2024, after training on 2000-2017, the framework achieves a 26% annualized return and a Sharpe ratio of 1.2, outperforming equal-weighted and S&P 500 benchmarks. Key contributions include scalable cross-modal integration, a hierarchical RL structure for enhanced stability, and open-source reproducibility."
   },
   {
    "chunk_id": 69,
    "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
   }
  ],
  "jid": "IA58"
 },
 {
  "query": "策略扫描中选股比例被固定成多少，只测过哪两端而还有哪些分位或权重方案没扫；数据审核里老师批量照抄哪两个自报字段、出现多少条自报不实，使 i问财 fast 不能用作哪类训练数据？",
  "gold_answer": "选股比例固定为 0.10，只测过 top/bottom 10%，遗漏了 top 5%、top 20%、市值权和逆波动率权。老师仍照抄 weights_sum:100、dates_after_cutoff:0，共出现 10 条 self_report_false；严格口径下 i问财 fast 不能作为 D1 SFT 训练数据。",
  "contexts": [
   {
    "chunk_id": 425,
    "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
   },
   {
    "chunk_id": 370,
    "text": "Predictable Scale: Part I -- Optimal Hyperparameter Scaling Law in Large Language Model Pretraining"
   },
   {
    "chunk_id": 1344,
    "text": "decisions based on market data and sentiment analysis. Evaluated on data from 2018 to 2024, after training on 2000-2017, the framework achieves a 26% annualized return and a Sharpe ratio of 1.2, outperforming equal-weighted and S&P 500 benchmarks. Key contributions include scalable cross-modal integration, a hierarchical RL structure for enhanced stability, and open-source reproducibility."
   },
   {
    "chunk_id": 424,
    "text": "raining datasets with a controlled proportions of contextually relevant examples. We demonstrate a strong association between training data sparsity and model performance confirming sparsity as a key bottleneck. Importantly, we reveal that improvements in one contextual phenomenon do no generalize to others. While we observe some cross-lingual transfer, it is not significantly higher between languages within the same sub-family. Finally, we propose and empirically evaluate two training strategie"
   },
   {
    "chunk_id": 1066,
    "text": "M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\\times and 1.14\\times throughput, respectively. Code: this https URL & Model: this https URL"
   },
   {
    "chunk_id": 1342,
    "text": "HARLF: Hierarchical Reinforcement Learning and Lightweight LLM-Driven Sentiment Integration for Financial Portfolio Optimization"
   },
   {
    "chunk_id": 1433,
    "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
   },
   {
    "chunk_id": 173,
    "text": "roach enhances both retrieval and OpenQA performance compared to baseline models, achieving results comparable to models fine-tuned with human-labeled data."
   },
   {
    "chunk_id": 1126,
    "text": "ion of samples get rewards labeled -- a fundamental question arises: which samples should be labeled to maximize policy performance? We formalize this problem of reward selection for reinforcement learning from limited feedback (RLLF), introducing a new problem formulation that facilitates the study of strategies for selecting impactful rewards. Two types of selection strategies are investigated: (i) heuristics that rely on reward-free information such as state visitation and partial value funct"
   },
   {
    "chunk_id": 1130,
    "text": "From a first-principles perspective, it may seem odd that the strongest results in foundation model fine-tuning (FT) are achieved via a relatively complex, two-stage training procedure. Specifically, one first trains a reward model (RM) on some dataset (e.g., human preferences) before using it to provide online feedback as part of a downstream reinforcement learning (RL) procedure, rather than directly optimizing the policy parameters on said dataset via offline maximum likelihood estimation. In"
   }
  ],
  "jid": "IA59"
 },
 {
  "query": "开源回测组件为什么不能脱离FinAgent一键运行，真正公开的是什么？同时beta API key怎样列出或吊销，服务端保存什么，key可见次数以及失效、缺少read权限时返回什么状态码？",
  "gold_answer": "factor_backtester和factor_library依赖pandas、numpy及本地SQLite市场数据库，不能脱离FinAgent独立运行，数据也不在仓库里，所以公开的是标准和结论，而非可一键跑通的独立回测器。API key可用py -3.11 -m scripts.beta_setup --list-api-keys列出，用--revoke-api-key <id>吊销；服务端只存SHA256，key只打印一次；revoked为真或过期后立即401，没有read scope返回403。",
  "contexts": [
   {
    "chunk_id": 1010,
    "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 1038,
    "text": "Coding2Anything: Code as an Interface for Generation"
   },
   {
    "chunk_id": 769,
    "text": "longer at the median. That makes a lookup table a practical option for traffic where it meets the application's relevance target. We show how to test that choice on an existing index, using judged queries to determine where a cheaper encoder is good enough and timing the full request to see what it saves."
   },
   {
    "chunk_id": 1409,
    "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 777,
    "text": "led perturbations including synonym replacement, co-hyponym substitution, and strategic removal. Our analysis across four flagship models, seven widely-adopted prompts, and multiple task domains reveals four key findings: (1) Task-specific word hierarchies exist where mathematical problems prioritize \"step-by-step\" while reasoning tasks favor \"think\"; (2) Proprietary models show superior alignment with human intuitions compared to open-source alternatives; (3) Nouns dominate importance rankings,"
   },
   {
    "chunk_id": 508,
    "text": "ters their vector embeddings, generates a summary for each cluster that represents a key idea in the document, and constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas."
   },
   {
    "chunk_id": 974,
    "text": ". We release the open-source framework and dataset at this https URL."
   },
   {
    "chunk_id": 753,
    "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
   }
  ],
  "jid": "IA60"
 },
 {
  "query": "需要重新生成 v4 试卷并确认本机 FinAgent 计划任务数量：生成入口是什么？任务计数为何不能用常规命令行筛选，必须改用哪种 shell 和查询方式？",
  "gold_answer": "生成入口是虚拟环境中的 Python 执行 `evals/_gen_exam_v4.py`，使用 `-X utf8`，生成过程包含语料与探针复用守卫。任务计数必须用 PowerShell 的 `Get-ScheduledTask` 按 TaskName 匹配 FinAgent 后取 Count，因为本机 `schtasks | grep` 实测会错误返回 0。",
  "contexts": [
   {
    "chunk_id": 1224,
    "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
   },
   {
    "chunk_id": 720,
    "text": "JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval"
   },
   {
    "chunk_id": 788,
    "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
   },
   {
    "chunk_id": 1398,
    "text": "eds have no descriptions or narratives. Under these changes, it is unclear whether assessor disagreement remains negligible for system comparisons. We investigate this aspect under the additional condition that the few modern test collections are heavily re-used. Given more possible query interpretations due to less formalized information needs, an ``expiration date'' for test collections might be needed if top-effectiveness requires overfitting to a single interpretation of relevance. We run a"
   },
   {
    "chunk_id": 1425,
    "text": "QDER: Query-Specific Document and Entity Representations for Multi-Vector Document Re-Ranking"
   },
   {
    "chunk_id": 1039,
    "text": "Coding agents are extending code generation beyond software development into media production, interactive world building, and physical control. Across these settings, generated code specifies how a result is produced by defining which operations domain tools perform, in what order, and under what conditions. We argue that these developments can be understood within a common production paradigm, Coding2Anything, in which code serves as an interface for generation and control. We review represent"
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 1038,
    "text": "Coding2Anything: Code as an Interface for Generation"
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 1227,
    "text": "to exploit the rich interactions within each model's representation space. To address this, we introduce Guided Query Refinement (GQR), a novel test-time optimization method that refines a primary retriever's query embedding using guidance from a complementary retriever's scores. Through extensive experiments on visual document retrieval benchmarks, we demonstrate that GQR allows vision-centric models to match the performance of models with significantly larger representations, while being up t"
   }
  ],
  "jid": "IA61"
 },
 {
  "query": "域枚举的金融域必查项里，交易日历之外还要覆盖哪些与复权、停牌和退市有关的内容；核对预注册中公告日未分盘前盘后的风险时，为何说所引用的 P10 诊断悬空，最接近的替代检查是什么，勘误时能否改预注册文字？",
  "gold_answer": "金融域必查项包括交易日历、前/后/不复权及复权因子校验、停牌/复牌、ST/退市/幸存者偏差等。预注册只有一处提到 §10 的 P10 诊断，但 §10 输出契约字段清单没有任何 P10 字段，只列出 `benchmark_used` 等至 `pit_audit_pass` 的字段，所以该缓解措施在契约里没有对应字段、引用悬空；最接近的是盘前/盘中/盘后分类检查。预注册不能改字，只能勘误留底，并要求 hash 不变及勘误块说明 §10 无 P10、§1.4 悬空且预注册未改。",
  "contexts": [
   {
    "chunk_id": 557,
    "text": "Evaluating LLMs and Pre-trained Models for Text Summarization Across Diverse Datasets"
   },
   {
    "chunk_id": 1360,
    "text": "Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment"
   },
   {
    "chunk_id": 560,
    "text": "hs and limitations of these models in processing various text types."
   },
   {
    "chunk_id": 848,
    "text": "ight-fold compared to structured CoT prompting. Our findings show that domain-aligned structured prompts not only improve performance and reduce inference costs but also yield more interpretable and expert-aligned reasoning traces."
   },
   {
    "chunk_id": 1342,
    "text": "HARLF: Hierarchical Reinforcement Learning and Lightweight LLM-Driven Sentiment Integration for Financial Portfolio Optimization"
   },
   {
    "chunk_id": 124,
    "text": "A Survey of Long-Document Retrieval in the PLM and LLM Era"
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 1510,
    "text": "was ordinary among those sets. Searching the bank by name placed 5.02 target items among the first ten, against 1.31 for reassigned names and 3.29 for word counts, and at least one of an item's three highest of 42 declared names matched its recorded subjects for .816 of items, against .568 for word counts, whereas a raw embedding classified items by content better. The item bank informed model choices, and performance on another bank remains untested."
   },
   {
    "chunk_id": 1352,
    "text": "While Large Language Models have been used to produce interpretable stock forecasts, they mainly focus on analyzing textual reports but not historical price data, also known as Technical Analysis. This task is challenging as it switches between domains: the stock price inputs and outputs lie in the time-series domain, while the reasoning step should be in natural language. In this work, we introduce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning to pr"
   },
   {
    "chunk_id": 732,
    "text": "genuine purchase intent, but click-space losses truncate it to a negative. We propose \\textsc{Ceos}, which extends supervision beyond the click space while keeping the serving score inside it. On a shared backbone, an auxiliary head trained on un-clicked exposures is coupled to the click path by a decomposition-consistency loss, so un-clicked orders become positive supervision for the first time; the head is dropped at inference, leaving serving unchanged. Offline, under an unchanged serving sc"
   }
  ],
  "jid": "IA62"
 },
 {
  "query": "这份汇总39轮工作、并声明旧文档冲突时以它为准的最终交付，若复现工具注册查询，为什么必须先说明Python解释器？哪个环境带有structlog，裸python会怎样，注册表中共有多少个工具？",
  "gold_answer": "该交付被声明为唯一权威汇总，其他60多份文档只是过程留痕，冲突时以它为准。get_tool_registry需要structlog；只有指定虚拟环境中的Python 3.11.9具备，裸python 3.14.6会报ModuleNotFoundError，所以报告rc前必须先说明所用解释器。工具注册表共有13个工具。",
  "contexts": [
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 163,
    "text": "Rankify: A Comprehensive Python Toolkit for Retrieval, Re-Ranking, and Retrieval-Augmented Generation"
   },
   {
    "chunk_id": 1145,
    "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
   },
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 416,
    "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
   },
   {
    "chunk_id": 439,
    "text": "TransAlign: Machine Translation Encoders are Strong Word Aligners, Too"
   },
   {
    "chunk_id": 1262,
    "text": "ss 12 general datasets while using as low as half the total training tokens. We find that simply increasing sufficiently diverse text-only data enables transfer of instruction following ability and domain knowledge across modalities while being more efficient than the vision-language approach."
   },
   {
    "chunk_id": 434,
    "text": "imited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release our code and the retrieval corpora."
   },
   {
    "chunk_id": 1042,
    "text": "GPT-4.1 Sets the Standard in Automated Experiment Design Using Novel Python Libraries"
   },
   {
    "chunk_id": 1005,
    "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
   }
  ],
  "jid": "IA63"
 },
 {
  "query": "按既定方式运行 Qwen2.5-7B 学生评测时，臂与基座能否在开跑后更换，主要评测入口和输出文件是什么？若研究用到公告和指数数据，公告从何时开始有覆盖、此前状态如何，能否用记忆补，指数接口又覆盖哪些字段和标的？",
  "gold_answer": "学生侧的臂与基座在开跑前写死，跑完不许更换；入口为 `exam_v4_student_eval.py`，使用 R_nf4 臂、指定 L0 的 adapter 和 Qwen2.5-7B-Instruct 快照，最大新生成 8192，输出到 `logs/tmp/_mc4/exam_v5_student_L0_s<seed>.json`。公告表 apocdata_announcements 只覆盖 2026-05-18 起，此前为 unknown，且不能用记忆补公告；指数接口覆盖 close、change_pct、pe、pb 且按 as_of，标的包括上证 000001 和创业板 399006。",
  "contexts": [
   {
    "chunk_id": 831,
    "text": ". Key findings: (1) Positional bias is model-driven, with language-specific variations -- Qwen2.5-7B favors late positions, challenging assumptions of early-token bias; (2) Explicit positional guidance (e.g., correct context is at position X) reduces accuracy across languages, undermining prompt-engineering practices; (3) Aligning context with positional bias increases entropy, yet minimal entropy does not predict accuracy. (4) We further uncover that LLMs differently impose dominant word order"
   },
   {
    "chunk_id": 1066,
    "text": "M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\\times and 1.14\\times throughput, respectively. Code: this https URL & Model: this https URL"
   },
   {
    "chunk_id": 830,
    "text": "Large language models exhibit positional bias -- systematic neglect of information at specific context positions -- yet its interplay with linguistic diversity remains poorly understood. We present a cross-linguistic study across five typologically distinct languages (English, Russian, German, Hindi, Vietnamese), examining how positional bias interacts with model uncertainty, syntax, and prompting. Key findings: (1) Positional bias is model-driven, with language-specific variations -- Qwen2.5-7B"
   },
   {
    "chunk_id": 416,
    "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
   },
   {
    "chunk_id": 847,
    "text": "in structured CoT prompting is often based on heuristics from non-domain experts. In this study, we investigate each prompting approach in FinNLP. We evaluate the three main prompting styles and FinCoT on CFA-style questions spanning ten financial domains. We observe that FinCoT improves performance from 63.2% to 80.5% and Qwen-2.5-7B-Instruct from 69.7% to 74.2%, while reducing generated tokens eight-fold compared to structured CoT prompting. Our findings show that domain-aligned structured pro"
   },
   {
    "chunk_id": 889,
    "text": "KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings"
   },
   {
    "chunk_id": 649,
    "text": "e limitations, we propose R1-Compress, a two-stage chunk-level compression framework that preserves both local information and coherence. Our method segments Long-CoT into manageable chunks, applies LLM-driven inner-chunk compression, and employs an inter-chunk search mechanism to select the short and coherent sequence. Experiments on Qwen2.5-Instruct models across MATH500, AIME24, and GPQA-Diamond demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reason"
   },
   {
    "chunk_id": 1065,
    "text": "context for further generation. The 7B conversion uses approximately 1.1B additional training tokens, about 1/41 of ELF's OpenWebText training budget. Across seven benchmarks spanning code generation, mathematics, instruction following, and knowledge-intensive QA, our 1.5B and 7B models achieve overall scores of 46.8 and 63.89, outperforming their AR initializers, AR fine-tuning controls, Fast-dLLM v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by"
   },
   {
    "chunk_id": 1090,
    "text": "raining targets. The resulting curated datasets naturally support both Supervised Fine-Tuning and Reinforcement Learning from Verifiable Rewards. Using the same SFT recipe on a 7B model, BridgeSQL-48k achieves 60.1% average execution accuracy across seven cross-domain benchmarks, surpassing the 58.2% achieved by SynSQL-2.5M; GRPO-based RLVR further raises its performance to 61.7%."
   },
   {
    "chunk_id": 1128,
    "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
   }
  ],
  "jid": "IA64"
 }
]
