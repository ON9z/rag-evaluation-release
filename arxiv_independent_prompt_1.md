你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "WorkBuddy 的 v2d 允许调用 data_fund_flow，但结果只作丢弃处理，不得用于评分、结论或阻塞冲突，且 10 条候选未人工签字前不得训练。若某候选据此声称能带来稳健收益或低回撤，按铁律应先把它视为什么，只有哪两类来源才可例外判为结构性？",
  "gold_answer": "应先默认视作 regime 顺风，直到证明它是结构性的。可判为结构性的只有国债负相关（债券避险是制度性的）和现金 0 回撤（定义性的）。",
  "contexts": [
   {
    "chunk_id": 416,
    "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
   },
   {
    "chunk_id": 395,
    "text": "communication-efficient pre-training framework, DEPT. Our method decouples embeddings from the transformer body while simultaneously training the latter on multiple data sources without requiring a shared vocabulary. DEPT can: (1) train robustly and effectively under significant data heterogeneity, (2) minimize token embedding parameters to only what the data source vocabulary requires, while cutting communication costs in direct proportion to both the communication frequency and the reduction"
   },
   {
    "chunk_id": 1334,
    "text": "Large language models (LLMs) are increasingly being used to extract structured knowledge from unstructured financial text. Although prior studies have explored various extraction methods, there is no universal benchmark or unified evaluation framework for the construction of financial knowledge graphs (KG). We introduce FinReflectKG - EvalBench, a benchmark and evaluation framework for KG extraction from SEC 10-K filings. Building on the agentic and holistic evaluation principles of FinReflectKG"
   },
   {
    "chunk_id": 1068,
    "text": "Program synthesis methods, whether formal or neural-based, lack fine-grained control and flexible modularity, which limits their adaptation to complex software development. These limitations stem from rigid Domain-Specific Language (DSL) frameworks and neural network incorrect predictions. To this end, we propose the Chain of Logic (CoL), which organizes the synthesis process into an activity flow and provides heuristic control to guide the process. Furthermore, by integrating neural networks wi"
   },
   {
    "chunk_id": 1300,
    "text": "ared three state-of-the-art methods: Latent Dirichlet Allocation (LDA), Top2Vec, and BERTopic. Our findings reveal that LDA with 20 topics produces the most interpretable results for human users and demonstrates higher robustness in topic assignments when the number of topics varies, while Top2Vec shows superior classification performance. Second, we establish a novel quantitative framework linking document sentiment to fund performance, transforming qualitative information traditionally requiri"
   },
   {
    "chunk_id": 430,
    "text": "Compensating for Data with Reasoning: Low-Resource Machine Translation with LLMs"
   },
   {
    "chunk_id": 64,
    "text": "LLMs are Biased Evaluators But Not Biased for Retrieval Augmented Generation"
   },
   {
    "chunk_id": 1145,
    "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
   },
   {
    "chunk_id": 1298,
    "text": "Unveiling Hedge Funds: Topic Modeling and Sentiment Correlation with Fund Performance"
   },
   {
    "chunk_id": 1157,
    "text": "the observed optimization results for interpretation of the discovered extrema in terms of their role in achieving the desired flow-field.\nBy a sequence of local optimized parameter changes around intermediate CFD simulations acting as ground truth, it is possible to speed up the global optimization if (a) the local neighbourhoods of the parameters in which the changed parameters must reside are sufficiently large to compete with the grid-sized steps and its large number of simulations, and (b)"
   }
  ],
  "jid": "IA01"
 },
 {
  "query": "制定可落成判据的测试件时，流程里引用了哪些模型或统计方法（包含 t 阈值和交叉验证方式）？当前组合层依据什么阈值判定不得部署方向性仓位，并把没有边归结为哪三件事？",
  "gold_answer": "流程引用了 Bailey/López de Prado 的 DSR/PBO/MinBTL、Harvey/Liu/Zhu 的 t≥3，以及 purged/embargo CV。当前组合层没有任何口径达到 |t| ≥ 3.2，因此不得部署任何方向性仓位；没有边不是没有信号，而是摩擦吃光、层与层互相抵消、近段环境在变。",
  "contexts": [
   {
    "chunk_id": 66,
    "text": "listic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored and model-generated passages, emulating the \\textit{pointwise reranking phase}. The second phase involves conducting pairwise reading comprehension tests to simulate the \\textit{generation phase}. Contrary to previous findings indicating a self-preference in rating tasks, our results reveal no significant self-preferenc"
   },
   {
    "chunk_id": 330,
    "text": "Scaling test-time computation, or affording a generator large language model (LLM) extra compute during inference, typically employs the help of external non-generative evaluators (i.e., reward models). Concurrently, LLM-judges, models trained to generate evaluations and critiques (explanations) in natural language, are becoming increasingly popular in automatic evaluation. Despite judge empirical successes, their effectiveness as evaluators in test-time scaling settings is largely unknown. In t"
   },
   {
    "chunk_id": 1400,
    "text": "relevance judgments, and some have already reached the effectiveness of humans as rankers, providing evidence that test collections can expire."
   },
   {
    "chunk_id": 788,
    "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
   },
   {
    "chunk_id": 1479,
    "text": "resentation post-processing techniques. We also test multiple ways of using a general Wikitext dataset to complement BERT's sentence embeddings. All methods are tested on eight Semantic Textual Similarity (STS), six short text clustering, and twelve classification tasks. We also evaluate our representation-shaping techniques on other static models, including random token representations. Proposed representation extraction methods improve the performance on STS and clustering tasks for all models"
   },
   {
    "chunk_id": 407,
    "text": "With a large fine-tuning dataset and specific data multiplicity conditions met, transformers can achieve low generalization error when tested on factual knowledge learned during pre-training but not reinforced during the fine-tuning, indicating successful knowledge extraction; 3) When the conditions are not satisfied, transformers exhibit high generalization loss, resulting in hallucinations. Our analysis includes both full fine-tuning and low-rank fine-tuning. Furthermore, our analysis offers"
   },
   {
    "chunk_id": 172,
    "text": "t benefit the task. Specifically, we rerank the top-k passages retrieved via BM25 by assessing the probability that the LLM will generate the correct answer for a question given each passage. The highest-ranking passages are then used as positive fine-tuning examples for dense retrieval. We conduct comprehensive experiments across four publicly available OpenQA datasets to demonstrate that our approach enhances both retrieval and OpenQA performance compared to baseline models, achieving results"
   },
   {
    "chunk_id": 1227,
    "text": "to exploit the rich interactions within each model's representation space. To address this, we introduce Guided Query Refinement (GQR), a novel test-time optimization method that refines a primary retriever's query embedding using guidance from a complementary retriever's scores. Through extensive experiments on visual document retrieval benchmarks, we demonstrate that GQR allows vision-centric models to match the performance of models with significantly larger representations, while being up t"
   },
   {
    "chunk_id": 402,
    "text": "t learning. Furthermore, our preliminary experiments validate our theoretical analysis. Our findings reveal that the Transformer architecture possesses a stronger in-context learning capability than previously understood, offering new insights into the mechanisms behind LLMs and potentially guiding the better design of efficient inference algorithms for LLMs."
   },
   {
    "chunk_id": 1447,
    "text": "at fine-tuning only those last layers is sufficient to reach similar embedding quality."
   }
  ],
  "jid": "IA02"
 },
 {
  "query": "判断面的软判断分对理由引用给定字段有什么要求？若按0.65对0.50的配对胜率设MDE，最终最少要有多少可评配对，默认可评率下抽样总数又至少多少？",
  "gold_answer": "软判断分要求理由必须引用给定字段以便核验，并覆盖催化、风险等要素且rubric预注册；功效上硬要求最终可评配对≥107，默认可评率e=0.80时总抽样≥135，5层各≥27。",
  "contexts": [
   {
    "chunk_id": 587,
    "text": "and numeric perturbation. We observe that while certain modifications severely degrade performance (with accuracy drops up to -42.1%), others surprisingly improve model accuracy by up to 35.3%, suggesting sensitivity not only to semantics but also to surface-level prompt dynamics. These findings expose the fragility and unpredictability of current reasoning systems, underscoring the need for more principles approaches to reasoning alignments and prompting robustness. We release our perturbation"
   },
   {
    "chunk_id": 843,
    "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
   },
   {
    "chunk_id": 1182,
    "text": "Performance Optimization of Ratings-Based Reinforcement Learning"
   },
   {
    "chunk_id": 1099,
    "text": "ng to performance decreases of up to 30 percentage points. We further demonstrate that LLMs prioritize semantically meaningful identifier names over formatting conventions, with language-specific preferences regarding identifier verbosity. Additionally, our investigation into ICL's potential for enhancing reflection and inference capabilities reveals that current LLMs struggle to extract generalizable problem-solving insights from similar code solutions, despite being capable of utilizing direct"
   },
   {
    "chunk_id": 702,
    "text": "to million-scale LLM ranking, with test-time computation providing an additional means of improving ranking effectiveness."
   },
   {
    "chunk_id": 622,
    "text": "te that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in reasoning tasks. The code is publicly available at this https URL."
   },
   {
    "chunk_id": 719,
    "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
   },
   {
    "chunk_id": 579,
    "text": "ummarization and 5 QA datasets. Extensive experiments show 3-4% ROUGE score improvement on summarization and substantial improvement of various metrics on QA. Code available at this https URL"
   },
   {
    "chunk_id": 96,
    "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
   },
   {
    "chunk_id": 654,
    "text": "ecution, which promotes greater logical rigor by guiding LLMs to execute reasoning tasks as pseudo-programs. Evaluations on nine public datasets spanning three reasoning tasks reveal significant accuracy gains-ranging from 4.0% to 44.3%-over state-of-the-art methods. Furthermore, tests on four domain-specific datasets demonstrate exceptional accuracy and efficient execution, underscoring its practical applicability and scalability. Our code and data are available at https: //github.com/hustlfy12"
   }
  ],
  "jid": "IA03"
 },
 {
  "query": "公告数据里带公告语义的时间字段在库中长度是多少、是否逐行与公告日期一致，所谓原样入库说明它以上游什么形态出现；题面口径修订又要求补写哪三类信息，且哪句写进后让同族题准确率从 0.84 升到 1.00？",
  "gold_answer": "该字段是 publish_time，库内 3,109/3,109 条长度均为 10，并与 ann_date 逐行相同；它以未归一形态入库，说明这就是上游本来的形态。修订要求把运算顺序、基数和月份折算写进题面；写明“每一步以上一步为基数”后，同族题准确率从 0.84 升到 1.00，k=2 到 8 全绿。",
  "contexts": [
   {
    "chunk_id": 385,
    "text": "Is your batch size the problem? Revisiting the Adam-SGD gap in language modeling"
   },
   {
    "chunk_id": 1433,
    "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
   },
   {
    "chunk_id": 1080,
    "text": "35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors accepted the pipeline's text in all 196 sampled exact matches and 29 of 104 sampled mismatches, judging 42 errors substantive (51 by at least one).\nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.35459 [cs.CL] \n(or arXiv:2612.35459v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framewor"
   },
   {
    "chunk_id": 942,
    "text": "s and generate timely responses that align with those intervals. Experimental results show that Timer outperforms prompting-based LLMs and other fine-tuned baselines in both turn-level and dialogue-level evaluations. We publicly release our data, model, and code."
   },
   {
    "chunk_id": 1066,
    "text": "M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\\times and 1.14\\times throughput, respectively. Code: this https URL & Model: this https URL"
   },
   {
    "chunk_id": 1446,
    "text": "hat on out-of-domain data, the quality of resulting embeddings is substantially below the supervised state-of-the-art models, but for in-domain data, self-supervised fine-tuning can produce high-quality text embeddings after very short fine-tuning. Finally, we show that representation quality increases towards the last transformer layers, which undergo the largest change during fine-tuning; and that fine-tuning only those last layers is sufficient to reach similar embedding quality."
   },
   {
    "chunk_id": 123,
    "text": "blishes KeyB2+ as a practical and effective solution for scalable long-document reranking with LLMs."
   },
   {
    "chunk_id": 110,
    "text": "Dense encoders and LLM-based rerankers struggle with long documents: single-vector representations dilute fine-grained relevance, while cross-encoders are often too expensive for practical reranking. We present an efficient long-document reranking framework based on block-level embeddings. Each document is segmented into short blocks and encoded into block embeddings that can be precomputed offline. Given a query, we encode it once and score each candidate document by aggregating top-k query-blo"
   },
   {
    "chunk_id": 141,
    "text": "pecifically, we introduce two novel techniques, \\emph{logic alignment} and \\emph{connective constraint}, to rerank candidate documents, thereby enhancing retrieval relevance.\nFurthermore, we construct a new dataset \\textbf{NegConstraint} including negative-constraint queries to evaluate our NS-IR's performance on such complex IR scenarios.\nOur extensive experiments demonstrate that NS-IR not only achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, bu"
   },
   {
    "chunk_id": 1421,
    "text": "data diverge temporally from training data, LongEval seeks to advance the understanding of temporal dynamics in IR systems. The 2025 edition aims to engage the IR and NLP communities in addressing the development of adaptive models that can maintain retrieval quality over time in the domains of web search and scientific retrieval."
   }
  ],
  "jid": "IA04"
 },
 {
  "query": "当聚合时采用的单位与判据所依据的单位不一致时，报告只能给出什么、还必须并列哪两个分母？在补跑四项此前已声明却未执行的稳健性对照后，原判决和新增的口径缺陷分别是什么？",
  "gold_answer": "A：只能输出候选集而非计数，并同时给题面 n 与事实 n。B：冻结判决“不足”维持，新增口径缺陷 D-6。",
  "contexts": [
   {
    "chunk_id": 69,
    "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
   },
   {
    "chunk_id": 84,
    "text": "Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation"
   },
   {
    "chunk_id": 369,
    "text": "proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a clear tradeoff against dense monolithic training in final perplexity."
   },
   {
    "chunk_id": 74,
    "text": "lysis confirms its robustness to unreliable retrieval and generalization across different scenarios, offering a scalable and cost-efficient solution for web-scale RAG applications."
   },
   {
    "chunk_id": 1427,
    "text": "ting similarity scores on aggregated embeddings, we maintain individual token and entity representations throughout the ranking process, performing aggregation only at the final scoring stage - an approach we call \"late aggregation.\" We first transform these fine-grained representations through learned attention patterns, then apply carefully chosen mathematical operations for precise matches. Experiments across five standard benchmarks show that QDER achieves significant performance gains, with"
   },
   {
    "chunk_id": 571,
    "text": "Progress Ratio Embeddings: An Impatience Signal for Robust Length Control in Neural Text Generation"
   },
   {
    "chunk_id": 177,
    "text": "How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?"
   },
   {
    "chunk_id": 1500,
    "text": "this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced, which measures the average cosine similarity of an instance to any other instance within a representative data set. We show this measure can be accurately estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we fin"
   },
   {
    "chunk_id": 1062,
    "text": "Into the Continuum: Efficient Semi-Continuous Diffusion LLMs"
   },
   {
    "chunk_id": 154,
    "text": "Single-Turn LLM Reformulation Powered Multi-Stage Hybrid Re-Ranking for Tip-of-the-Tongue Known-Item Retrieval"
   }
  ],
  "jid": "IA05"
 },
 {
  "query": "复盘里尚未突破的两处自我局限是什么：一阶矩试过几个形成期，哪类外部数据尚未接入；为了让新旧输出契约并行并避免切换 prompt/schema 后与旧冻结盲测、v9、base、PGRS 混淆，需要配合哪些机制？",
  "gold_answer": "一阶矩只试了 4 个形成期，仓单、席位、宏观等外部数据尚未接入；需要适配器和双评分回归来支持新旧契约并行并避免混淆。",
  "contexts": [
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 575,
    "text": "CriSPO: Multi-Aspect Critique-Suggestion-guided Automatic Prompt Optimization for Text Generation"
   },
   {
    "chunk_id": 60,
    "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
   },
   {
    "chunk_id": 1380,
    "text": "Dense retrieval systems have proven to be effective across various benchmarks, but require substantial memory to store large search indices. Recent advances in embedding compression show that index sizes can be greatly reduced with minimal loss in ranking quality. However, existing studies often overlook the role of corpus complexity -- a critical factor, as recent work shows that both corpus size and document length strongly affect dense retrieval performance. In this paper, we introduce CoRECT"
   },
   {
    "chunk_id": 655,
    "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
   },
   {
    "chunk_id": 803,
    "text": "S2LPP: Small-to-Large Prompt Prediction across LLMs"
   },
   {
    "chunk_id": 1372,
    "text": "ress this, we propose a more robust retrieval evaluation protocol designed to reduce score variation. It consists of: (1) High-Precision Scoring (HPS), which upcasts the final scoring step to higher precision to resolve tied candidates with minimal computational cost; and (2) Tie-aware Retrieval Metrics (TRM), which report expected scores, range, and bias to quantify order uncertainty of tied candidates. Our experiments test multiple models with three scoring functions on two retrieval datasets"
   },
   {
    "chunk_id": 1044,
    "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
   },
   {
    "chunk_id": 72,
    "text": ". In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor first uses answer-containing sentences as fine-tuning targets, aiming to extract sufficient potential clues; (2) The reranker is trained to prioritize effective clues based on real LLM feedback; (3) The truncator uses the truncated text containing the minimum sufficient clues for answering the question as fine-tuning t"
   }
  ],
  "jid": "IA06"
 },
 {
  "query": "准备以 seed 20261019、arm 为 `arms_L0_rat`、tag 为 `rat_r1` 运行之前，应预期原始明细落到哪里、相关目录是否已存在或会被静默跳过；同时读取上一交易日数据时，窗口覆盖或未覆盖该日对已武装状态和成交洁净判断分别怎样处理？",
  "gold_answer": "应预期明细落到 `logs/tmp/_mc4/_raw/s20261019_rat_r1_arms_L0_rat/details_raw.jsonl`；`rat_r1` 与 `rat_v6` 目录尚未落盘，且 `_ruler_runs/*rat*` 和 `_raw/*rat*` 都不存在，所以不会被 `:94` 静默跳过，但尚未实跑，跑后以实际落盘为准。上一交易日由注入日历用 `is_trading_day` 回退求得，并读 `days[0][\"clean\"]`；窗口覆盖该日则按该日已武装处理成交，使用 `allow_live_fills`，与 21:10 gate 一致；窗口未覆盖，例如今天才武装，则该日成交仍算 unclean。",
  "contexts": [
   {
    "chunk_id": 647,
    "text": "R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search"
   },
   {
    "chunk_id": 1406,
    "text": "FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking"
   },
   {
    "chunk_id": 169,
    "text": "W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering"
   },
   {
    "chunk_id": 1384,
    "text": "Overview of the TREC 2025 Retrieval Augmented Generation (RAG) Track"
   },
   {
    "chunk_id": 1416,
    "text": "A range of approaches have been proposed for estimating the accuracy or robustness of the measured performance of IR methods. One is to use bootstrapping of test sets, which, as we confirm, provides an estimate of variation in performance. For IR methods that rely on a seed, such as those that involve machine learning, another approach is to use a random set of seeds to examine performance variation. Using three different IR tasks we have used such randomness to examine a range of traditional st"
   },
   {
    "chunk_id": 1407,
    "text": "The field of automated fact-checking increasingly depends on retrieving web-based evidence to determine the veracity of claims in real-world scenarios. A significant challenge in this process is not only retrieving relevant information, but also identifying evidence that can both support and refute complex claims. Traditional retrieval methods may return documents that directly address claims or lean toward supporting them, but often struggle with more complex claims requiring indirect reasoning"
   },
   {
    "chunk_id": 792,
    "text": "mplementation details and experimental results will be provided in future versions."
   },
   {
    "chunk_id": 1409,
    "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
   },
   {
    "chunk_id": 36,
    "text": "Zero-RAG: Towards Retrieval-Augmented Generation with Zero Redundant Knowledge"
   },
   {
    "chunk_id": 1010,
    "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
   }
  ],
  "jid": "IA07"
 },
 {
  "query": "一套交易研究流程既要核对执行侧剧本，也要决定研究信号能否并列。剧本里的日志文件名能否凭记忆写，实测真名与剧本路径差在哪里？两个 SUE 口径在原始分子和标准化后的秩相关分别是多少，按给定阈值能否并列？",
  "gold_answer": "写进剧本的路径、命令和参数必须当场核一手：剧本所写 `_fcup_journal*.jsonl` 实际不存在，真名是 `_fcup_trade_journal.jsonl`。原始分子与标准化后的 Spearman 相关分别为 0.7493 和 0.7423；二者都未超过 0.9，也未低于 0.7，题干所述规则没有给出中间区间的直接处置，不能据“低于 0.7”判为可并列。",
  "contexts": [
   {
    "chunk_id": 560,
    "text": "hs and limitations of these models in processing various text types."
   },
   {
    "chunk_id": 557,
    "text": "Evaluating LLMs and Pre-trained Models for Text Summarization Across Diverse Datasets"
   },
   {
    "chunk_id": 1501,
    "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
   },
   {
    "chunk_id": 1396,
    "text": "Variations in Relevance Judgments and the Shelf Life of Test Collections"
   },
   {
    "chunk_id": 1056,
    "text": "Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity"
   },
   {
    "chunk_id": 146,
    "text": "with remarkable efficiency. By applying cosine similarity between the query and document embeddings as a unified ranking function, the listwise ranking prompt, which is constructed from the original query and its candidate documents, serves as an enhanced query enriched with signals from the top-K documents, akin to pseudo-relevance feedback (PRF) in traditional retrieval models. This design preserves the efficiency and representational quality of the base embedding model while significantly imp"
   },
   {
    "chunk_id": 139,
    "text": "Information retrieval plays a crucial role in resource localization. Current dense retrievers retrieve the relevant documents within a corpus via embedding similarities, which compute similarities between dense vectors mainly depending on word co-occurrence between queries and documents, but overlook the real query intents.\nThus, they often retrieve numerous irrelevant documents. Particularly in the scenarios of complex queries such as \\emph{negative-constraint queries}, their retrieval performa"
   },
   {
    "chunk_id": 609,
    "text": "For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy. However, it significantly increases the time and tokens needed to generate a response."
   },
   {
    "chunk_id": 1087,
    "text": "BridgeSQL: Bridging the Synthesis-Execution Gap in Text-to-SQL with Execution-Grounded Data Curation"
   },
   {
    "chunk_id": 788,
    "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
   }
  ],
  "jid": "IA08"
 }
]
