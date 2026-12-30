# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts**能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts支持旧gold_answer全部关键answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分key unit或泛结论但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的chunk_id；若full/partial但找不到明确支持chunk，改not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AP01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "采用可证等价的批处理方案时，行序、分组方式以及 loss 归一必须满足什么条件，且 k 应按什么顺序尝试；交易端等待成交和追价又受怎样的默认时长与次数限制？",
>   "gold_answer": "批处理方案要求行序与分组逐字不变，loss 按非 pad token 归一，从而与 batch=1 的 16 行均值数学等价；先试 k=2，只有 k=2 不 OOM 且显存有余时才考虑 k≥4。交易端默认等待 90 秒、最多重报价 1 次，即约 3 分钟。",
>   "contexts": [
>    {
>     "chunk_id": 683,
>     "text": "k (UMNN), which can learn arbitrary monotonic functions with great modeling power. This approach significantly relaxes the constraints on the calibrator, improving its flexibility and expressiveness while avoiding excessively distorting the original predictions by requiring monotonicity. Furthermore, to optimize this highly flexible network for calibration, we introduce a novel additional loss function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a necessary condition for achie"
>    },
>    {
>     "chunk_id": 671,
>     "text": "In recommendation systems, the traditional multi-stage paradigm, which includes retrieval and ranking, often suffers from information loss between stages and diminishes performance. Recent advances in generative models, inspired by natural language processing, suggest the potential for unifying these stages to mitigate such loss. This paper presents the Unified Generative Recommendation Framework (UniGRF), a novel approach that integrates retrieval and ranking into a single generative model. By"
>    },
>    {
>     "chunk_id": 539,
>     "text": "ken in the cross-entropy loss computation. The proposed methodology is agnostic to architecture and decoding algorithms and orthogonal to other inference-time techniques to control the generation length. We tested it with encoder-decoder and modern GPT-style LLMs, and show that this method can control generation length, often without affecting the quality of the summary."
>    },
>    {
>     "chunk_id": 1382,
>     "text": "n-learned compression achieves substantial index size reduction, even on up to 100M passages, with statistically insignificant performance loss. However, selecting the optimal compression method remains challenging, as performance varies across models. Such variability highlights the necessity of CoRECT to enable consistent comparison and informed selection of compression methods. All code, data, and results are available on GitHub and HuggingFace."
>    },
>    {
>     "chunk_id": 699,
>     "text": "entary components. A candidate aggregation encoder summarizes offline candidate embeddings using K-means clustering and conditions the LLM on compact global candidate information; ranking then uses inner-product scores with cached candidate embeddings. A graph-based test-time scaling mechanism allocates additional inference computation to partition-conditioned query embeddings and ensembles their ranking scores. This separates the ability to score large candidate pools from the use of additional"
>    },
>    {
>     "chunk_id": 112,
>     "text": "ion over the top-k blocks and produces a bounded residual correction to block scores. TIR introduces only a small number of parameters and operates on top-k blocks, keeping query-time overhead low. Experiments on long-document reranking benchmarks (TREC DL and MLDR-zh) show that block representations substantially improve over single-vector encoders, and TIR provides consistent additional gains over strong long-document reranking baselines while maintaining practical reranking latency. For examp"
>    },
>    {
>     "chunk_id": 1396,
>     "text": "Variations in Relevance Judgments and the Shelf Life of Test Collections"
>    },
>    {
>     "chunk_id": 113,
>     "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
>    },
>    {
>     "chunk_id": 1117,
>     "text": "ms, that allows better sample efficiency. Empirically, we show that our objective effectively optimizes max@k metric in off-policy scenarios, aligning the model with the Best-of-N inference strategy."
>    },
>    {
>     "chunk_id": 375,
>     "text": "essively release all loss measurements and model checkpoints through our designated repository this https URL"
>    }
>   ],
>   "jid": "AP01"
>  },
>  {
>   "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
>   "gold_answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
>   "contexts": [
>    {
>     "chunk_id": 173,
>     "text": "roach enhances both retrieval and OpenQA performance compared to baseline models, achieving results comparable to models fine-tuned with human-labeled data."
>    },
>    {
>     "chunk_id": 720,
>     "text": "JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval"
>    },
>    {
>     "chunk_id": 416,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 616,
>     "text": "the relationship between reasoning length and model performance across a diverse range of compression instructions (e.g. 'use 10 words or less' or 'remove all punctuation'). In doing so, we discover a universal tradeoff between reasoning length and accuracy that persists across even very distinct reasoning chains. We demonstrate that this tradeoff emerges from a sharp threshold behavior at the question level: each task has an intrinsic 'token complexity' - a minimal number of tokens required fo"
>    },
>    {
>     "chunk_id": 1037,
>     "text": "cement learning, covering scaling law, framework selection, hyperparameter sensitivity, model architectures, and dataset comparisons."
>    },
>    {
>     "chunk_id": 190,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "chunk_id": 157,
>     "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
>    },
>    {
>     "chunk_id": 152,
>     "text": "keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval called CoRank. The framework involves three stages: (i) offline extraction of document-level features, (ii) coarse reranking using these compact representations, and (iii) fine-grained reranking on full texts of the top candidates from stage (ii). This hybrid design provides a high-level abstraction of document semantics, expands candidate coverage, and retains critical details required for precis"
>    },
>    {
>     "chunk_id": 998,
>     "text": "or personalising conversational agents and investigates the construction of stable, personalised lexical profiles as a basis for lexical alignment. Specifically, we varied the amounts of transcribed spoken data used for construction as well as the number of items included in the profiles per part-of-speech (POS) category and evaluated profile performance across time using recall, coverage, and cosine similarity metrics. It was shown that smaller and more compact profiles, created after 10 min of"
>    },
>    {
>     "chunk_id": 1349,
>     "text": "thodology using GPT-4o-mini within a Retrieval-Augmented Generation (RAG) framework to collect data from corporate disclosures. Our approach achieves human-level accuracy in collecting CEO pay ratios from approximately 10,000 proxy statements and Critical Audit Matters (CAMs) from more than 12,000 10-K filings, with LLM processing times of 9 and 40 minutes respectively, each at a cost under US $10. This stands in stark contrast to the hundreds of hours needed for manual collection or the thousan"
>    }
>   ],
>   "jid": "AP02"
>  },
>  {
>   "query": "核验清单里哪两条脚本因评测入口缺少参数而未真正运行、退出码是多少，要真正核实需补做什么；另外，COMEX 的哪一级历史数据拿不到，因而使哪项现象无法检验？",
>   "gold_answer": "C152 和 C153 未真正运行，原因是 evals/run.py 缺参数、退出码为 2；要真核必须带参数跑一次评测，但本轮不做。COMEX 拿不到分钟级历史，只有日线，因此“夜盘内漂移”测不了。",
>   "contexts": [
>    {
>     "chunk_id": 1406,
>     "text": "FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking"
>    },
>    {
>     "chunk_id": 1409,
>     "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
>    },
>    {
>     "chunk_id": 343,
>     "text": "RealFactBench: A Benchmark for Evaluating Large Language Models in Real-World Fact-Checking"
>    },
>    {
>     "chunk_id": 299,
>     "text": "ble portion of samples in the widely used factuality benchmarks are outdated, leading to unreliable assessments of LLM factuality. We hope our work can provide a testbed to assess the reliability of a benchmark for LLM factuality evaluation and inspire more research on the benchmark aging issue. Codes are available in this https URL."
>    },
>    {
>     "chunk_id": 1224,
>     "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
>    },
>    {
>     "chunk_id": 1434,
>     "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
>    },
>    {
>     "chunk_id": 142,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 88,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 190,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "chunk_id": 1425,
>     "text": "QDER: Query-Specific Document and Entity Representations for Multi-Vector Document Re-Ranking"
>    }
>   ],
>   "jid": "AP03"
>  },
>  {
>   "query": "在文档清单中，哪份条目记载了 R1–R4 的模型剖析和 10 题、30 条 trace 的旧模型实验，哪份 36 格详细审计因体积大而需按节读且未列入本轮哈希表；另外，训练里能够使用 logits_to_keep 的唯一结构性依据是什么？",
>   "gold_answer": "前者是 docs/mc4-anatomy-r-20261212.md；后者是 docs/research/anatomy-thoroughness-audit-20261126.md。唯一结构性依据是 encode() 把监督段放在末尾连续区间，因此切最后 R 个位置恰好覆盖监督标签。",
>   "contexts": [
>    {
>     "chunk_id": 1481,
>     "text": "nd simple baseline models."
>    },
>    {
>     "chunk_id": 892,
>     "text": "t task specific auxiliary or end to end training enabling KEEP to support multiple downstream applications and model architectures. Evaluations on structured EHR from UK Biobank and MIMIC IV demonstrate that KEEP outperforms both traditional and Language Model based approaches in capturing semantic relationships and predicting clinical outcomes. Moreover, KEEP's minimal computational requirements make it particularly suitable for resource constrained environments."
>    },
>    {
>     "chunk_id": 889,
>     "text": "KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings"
>    },
>    {
>     "chunk_id": 153,
>     "text": "of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly improves reranking performance across different LLM backbones, increasing nDCG@10 from 32.0 to 39.7. Overall, these results highlight the value of information extraction for reranking in scientific retrieval."
>    },
>    {
>     "chunk_id": 157,
>     "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
>    },
>    {
>     "chunk_id": 113,
>     "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
>    },
>    {
>     "chunk_id": 353,
>     "text": "rrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarcity of real-world proofs. We propose an efficient, randomized procedure for synthesizing valid proofs and introduce Template Transformation, a data augmentation technique that enhances the model's ability to handle complex logical expressions. The central evaluation question is whether an LLM has indeed learned to reason. We propose tests to measure the reasoning ability of a black-box LLM. By the"
>    },
>    {
>     "chunk_id": 183,
>     "text": "tasets. We perform our tests using several LLMs and manual annotation under different settings and demonstrate the constituency of both evaluations. Our results demonstrate that the Llama-3 70B Instruct model demonstrates the best results for summary evaluation, while GPT-4 is the best for answering comparative questions. All used data, code, and evaluation results are publicly available\\footnote{\\url{this https URL}}."
>    },
>    {
>     "chunk_id": 891,
>     "text": "efined Embedding Process), an efficient framework that bridges this gap by combining knowledge graph embeddings with adaptive learning from clinical data. KEEP first generates embeddings from knowledge graphs, then employs regularized training on patient records to adaptively integrate empirical patterns while preserving ontological relationships. Importantly, KEEP produces final embeddings without task specific auxiliary or end to end training enabling KEEP to support multiple downstream applic"
>    },
>    {
>     "chunk_id": 227,
>     "text": "Keep Security! Benchmarking Security Policy Preservation in Large Language Model Contexts Against Indirect Attacks in Question Answering"
>    }
>   ],
>   "jid": "AP04"
>  },
>  {
>   "query": "在一个同时涉及模型接入和训练数据冻结的上线检查里，删掉模型 key 对应变量并重启后，接口与手动草稿工坊各是什么状态？另外 Freeze v1.3 应由哪个文件取代 v1.2，并包含哪些记录项？",
>   "gold_answer": "删除该变量并重启后，接口返回 503，手动草稿工坊不受影响。Freeze v1.3 由 `_v2_freeze_1_3.json` 取代 v1.2，包含 split_v2、D1、step_records、cot_raw、ds_clean/raw、eval prereg、pit map、contamination，以及 compliance hashes 和 stats snapshot。",
>   "contexts": [
>    {
>     "chunk_id": 416,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 88,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 464,
>     "text": "LangMark: A Multilingual Dataset for Automatic Post-Editing"
>    },
>    {
>     "chunk_id": 508,
>     "text": "ters their vector embeddings, generates a summary for each cluster that represents a key idea in the document, and constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas."
>    },
>    {
>     "chunk_id": 1010,
>     "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
>    },
>    {
>     "chunk_id": 92,
>     "text": "f document expansion on both training and evaluation. Overall, our findings highlight both the promise and limitations of LLM-driven document expansion, positioning Tool-DE, along with the proposed Tool-Embed and Tool-Rank, as a foundation for future research in tool retrieval."
>    },
>    {
>     "chunk_id": 1022,
>     "text": "Towards No-Code Programming of Cobots: Experiments with Code Synthesis by Large Code Models for Conversational Programming"
>    },
>    {
>     "chunk_id": 1005,
>     "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
>    },
>    {
>     "chunk_id": 1089,
>     "text": "framework for data curation designed as a downstream stage of from-scratch synthesis pipelines. BridgeSQL introduces two core mechanisms: (1) Code-Driven Database Population, which transforms empty schemas into realistic, large-scale databases via LLM-generated code, and (2) Execution-Grounded Peer Review, which uses multi-model agreement over execution results to screen candidates and construct training targets. The resulting curated datasets naturally support both Supervised Fine-Tuning and Re"
>    },
>    {
>     "chunk_id": 152,
>     "text": "keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval called CoRank. The framework involves three stages: (i) offline extraction of document-level features, (ii) coarse reranking using these compact representations, and (iii) fine-grained reranking on full texts of the top candidates from stage (ii). This hybrid design provides a high-level abstraction of document semantics, expands candidate coverage, and retains critical details required for precis"
>    }
>   ],
>   "jid": "AP05"
>  },
>  {
>   "query": "按既定方式运行 Qwen2.5-7B 学生评测时，臂与基座能否在开跑后更换，主要评测入口和输出文件是什么？若研究用到公告和指数数据，公告从何时开始有覆盖、此前状态如何，能否用记忆补，指数接口又覆盖哪些字段和标的？",
>   "gold_answer": "学生侧的臂与基座在开跑前写死，跑完不许更换；入口为 `exam_v4_student_eval.py`，使用 R_nf4 臂、指定 L0 的 adapter 和 Qwen2.5-7B-Instruct 快照，最大新生成 8192，输出到 `logs/tmp/_mc4/exam_v5_student_L0_s<seed>.json`。公告表 apocdata_announcements 只覆盖 2026-05-18 起，此前为 unknown，且不能用记忆补公告；指数接口覆盖 close、change_pct、pe、pb 且按 as_of，标的包括上证 000001 和创业板 399006。",
>   "contexts": [
>    {
>     "chunk_id": 831,
>     "text": ". Key findings: (1) Positional bias is model-driven, with language-specific variations -- Qwen2.5-7B favors late positions, challenging assumptions of early-token bias; (2) Explicit positional guidance (e.g., correct context is at position X) reduces accuracy across languages, undermining prompt-engineering practices; (3) Aligning context with positional bias increases entropy, yet minimal entropy does not predict accuracy. (4) We further uncover that LLMs differently impose dominant word order"
>    },
>    {
>     "chunk_id": 1066,
>     "text": "M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\\times and 1.14\\times throughput, respectively. Code: this https URL & Model: this https URL"
>    },
>    {
>     "chunk_id": 830,
>     "text": "Large language models exhibit positional bias -- systematic neglect of information at specific context positions -- yet its interplay with linguistic diversity remains poorly understood. We present a cross-linguistic study across five typologically distinct languages (English, Russian, German, Hindi, Vietnamese), examining how positional bias interacts with model uncertainty, syntax, and prompting. Key findings: (1) Positional bias is model-driven, with language-specific variations -- Qwen2.5-7B"
>    },
>    {
>     "chunk_id": 416,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 847,
>     "text": "in structured CoT prompting is often based on heuristics from non-domain experts. In this study, we investigate each prompting approach in FinNLP. We evaluate the three main prompting styles and FinCoT on CFA-style questions spanning ten financial domains. We observe that FinCoT improves performance from 63.2% to 80.5% and Qwen-2.5-7B-Instruct from 69.7% to 74.2%, while reducing generated tokens eight-fold compared to structured CoT prompting. Our findings show that domain-aligned structured pro"
>    },
>    {
>     "chunk_id": 889,
>     "text": "KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings"
>    },
>    {
>     "chunk_id": 649,
>     "text": "e limitations, we propose R1-Compress, a two-stage chunk-level compression framework that preserves both local information and coherence. Our method segments Long-CoT into manageable chunks, applies LLM-driven inner-chunk compression, and employs an inter-chunk search mechanism to select the short and coherent sequence. Experiments on Qwen2.5-Instruct models across MATH500, AIME24, and GPQA-Diamond demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reason"
>    },
>    {
>     "chunk_id": 1065,
>     "text": "context for further generation. The 7B conversion uses approximately 1.1B additional training tokens, about 1/41 of ELF's OpenWebText training budget. Across seven benchmarks spanning code generation, mathematics, instruction following, and knowledge-intensive QA, our 1.5B and 7B models achieve overall scores of 46.8 and 63.89, outperforming their AR initializers, AR fine-tuning controls, Fast-dLLM v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by"
>    },
>    {
>     "chunk_id": 1090,
>     "text": "raining targets. The resulting curated datasets naturally support both Supervised Fine-Tuning and Reinforcement Learning from Verifiable Rewards. Using the same SFT recipe on a 7B model, BridgeSQL-48k achieves 60.1% average execution accuracy across seven cross-domain benchmarks, surpassing the 58.2% achieved by SynSQL-2.5M; GRPO-based RLVR further raises its performance to 61.7%."
>    },
>    {
>     "chunk_id": 1128,
>     "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
>    }
>   ],
>   "jid": "AP06"
>  },
>  {
>   "query": "复盘里尚未突破的两处自我局限是什么：一阶矩试过几个形成期，哪类外部数据尚未接入；为了让新旧输出契约并行并避免切换 prompt/schema 后与旧冻结盲测、v9、base、PGRS 混淆，需要配合哪些机制？",
>   "gold_answer": "一阶矩只试了 4 个形成期，仓单、席位、宏观等外部数据尚未接入；需要适配器和双评分回归来支持新旧契约并行并避免混淆。",
>   "contexts": [
>    {
>     "chunk_id": 1257,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 142,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 575,
>     "text": "CriSPO: Multi-Aspect Critique-Suggestion-guided Automatic Prompt Optimization for Text Generation"
>    },
>    {
>     "chunk_id": 60,
>     "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
>    },
>    {
>     "chunk_id": 1380,
>     "text": "Dense retrieval systems have proven to be effective across various benchmarks, but require substantial memory to store large search indices. Recent advances in embedding compression show that index sizes can be greatly reduced with minimal loss in ranking quality. However, existing studies often overlook the role of corpus complexity -- a critical factor, as recent work shows that both corpus size and document length strongly affect dense retrieval performance. In this paper, we introduce CoRECT"
>    },
>    {
>     "chunk_id": 655,
>     "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
>    },
>    {
>     "chunk_id": 803,
>     "text": "S2LPP: Small-to-Large Prompt Prediction across LLMs"
>    },
>    {
>     "chunk_id": 1372,
>     "text": "ress this, we propose a more robust retrieval evaluation protocol designed to reduce score variation. It consists of: (1) High-Precision Scoring (HPS), which upcasts the final scoring step to higher precision to resolve tied candidates with minimal computational cost; and (2) Tie-aware Retrieval Metrics (TRM), which report expected scores, range, and bias to quantify order uncertainty of tied candidates. Our experiments test multiple models with three scoring functions on two retrieval datasets"
>    },
>    {
>     "chunk_id": 1044,
>     "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
>    },
>    {
>     "chunk_id": 72,
>     "text": ". In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor first uses answer-containing sentences as fine-tuning targets, aiming to extract sufficient potential clues; (2) The reranker is trained to prioritize effective clues based on real LLM feedback; (3) The truncator uses the truncated text containing the minimum sufficient clues for answering the question as fine-tuning t"
>    }
>   ],
>   "jid": "AP07"
>  },
>  {
>   "query": "系统研究层已有25因子、10闸门回测和研究员化组件，为什么评测盘点说服务化/观测这一面缺的不是HTTP通路而是一个计时器，它在哪里，HTTP客户端又在哪？",
>   "gold_answer": "研究层包含 factor_library 的25因子、factor_backtester 的10闸门和 factor_researcher 研究员化，并被称为唯一活 alpha 杠杆。服务化/观测面列有 evals/run_p3.py 里的一个计时器，但状态是没做，缺的是计时器而不是通路；HTTP 客户端在 :491。",
>   "contexts": [
>    {
>     "chunk_id": 655,
>     "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
>    },
>    {
>     "chunk_id": 60,
>     "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
>    },
>    {
>     "chunk_id": 1422,
>     "text": "LongEval at CLEF 2025: Longitudinal Evaluation of IR Systems on Web and Scientific Data"
>    },
>    {
>     "chunk_id": 157,
>     "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
>    },
>    {
>     "chunk_id": 216,
>     "text": "different ASR systems and LLMs for SQA and present our findings. We released the data at (this https URL) and the experimental scripts at (this https URL) for the research community."
>    },
>    {
>     "chunk_id": 167,
>     "text": "sets to facilitate benchmarking, available at Huggingface (this https URL). To encourage adoption and ease of integration, we provide comprehensive documentation (this http URL), an open-source implementation on GitHub(this https URL), and a PyPI package for effortless installation(this https URL). By providing a unified and lightweight framework, Rankify allows researchers and practitioners to advance retrieval and re-ranking methodologies while ensuring consistency, scalability, and ease of us"
>    },
>    {
>     "chunk_id": 153,
>     "text": "of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly improves reranking performance across different LLM backbones, increasing nDCG@10 from 32.0 to 39.7. Overall, these results highlight the value of information extraction for reranking in scientific retrieval."
>    },
>    {
>     "chunk_id": 1257,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 142,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 190,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    }
>   ],
>   "jid": "AP08"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"AP01","verdict":"not","cited_chunk_ids":[],"reason":"上下文仅涉及通用检索、校准或损失片段，未支持批处理等价、k尝试顺序及交易时长限制。"},
  {"jid":"AP02","verdict":"not","cited_chunk_ids":[],"reason":"无WorkBuddy、i问财记录，也未涉及硬条件代码执行与软判断分工。"},
  {"jid":"AP03","verdict":"not","cited_chunk_ids":[],"reason":"上下文为事实核查检索论文，未提及C152/C153、退出码或COMEX数据。"},
  {"jid":"AP04","verdict":"not","cited_chunk_ids":[],"reason":"未出现所述文档清单、审计条目或logits_to_keep的结构性依据。"},
  {"jid":"AP05","verdict":"not","cited_chunk_ids":[],"reason":"未提及删key后的接口状态、手动草稿工坊或Freeze v1.3文件。"},
  {"jid":"AP06","verdict":"not","cited_chunk_ids":[],"reason":"仅在模型名称等术语上重合，未支持学生评测入口、公告覆盖或指数接字段。"},
  {"jid":"AP07","verdict":"not","cited_chunk_ids":[],"reason":"未涉及一阶矩形成期、外部数据接入或新旧输出契约并行机制。"},
  {"jid":"AP08","verdict":"not","cited_chunk_ids":[],"reason":"未提及25因子、10闸门、计时器缺口或HTTP客户端位置。"}
]
```
