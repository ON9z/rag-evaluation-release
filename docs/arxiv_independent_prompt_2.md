你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "部署推理时，工具调用结果必须显式带上什么信息，才能避免模型面对长列表时数不清；语义映射实验要判定超越，内部 held-out 与外部 v4 各需达到什么 strict 门槛，外部还要满足哪项统计条件？",
  "gold_answer": "工具调用结果必须带显式 count/value；内部 held-out 的 strict 须≥70%，外部 v4 须≥114/240（超过老师 47.5%）且 McNemar 净翻正≥2σ。",
  "contexts": [
   {
    "chunk_id": 965,
    "text": "ems by allowing them to filter out irrelevant context and retain critical discourse information for more accurate response retrieval."
   },
   {
    "chunk_id": 1447,
    "text": "at fine-tuning only those last layers is sufficient to reach similar embedding quality."
   },
   {
    "chunk_id": 735,
    "text": "Generative recommenders decode items as semantic IDs (SIDs) from interaction history, yet users often express immediate preferences in natural language, including negations and mixed requests like \"something lighthearted, no politics.\" Fine-tuning the recommender on such requests causes request misreading: in diagnostic probes, polarity accuracy on held-out negation idioms falls from 67.6% to 40.0%, and single-polarity controllers cannot express mixed constraints. We propose ReqSteer, which keep"
   },
   {
    "chunk_id": 802,
    "text": "in a training dataset, validating the final approach in a holdout set. This procedure offers a practical, systematic, and theory-driven method for optimizing LLM prompts in settings where alignment with expert judgment is critical."
   },
   {
    "chunk_id": 1446,
    "text": "hat on out-of-domain data, the quality of resulting embeddings is substantially below the supervised state-of-the-art models, but for in-domain data, self-supervised fine-tuning can produce high-quality text embeddings after very short fine-tuning. Finally, we show that representation quality increases towards the last transformer layers, which undergo the largest change during fine-tuning; and that fine-tuning only those last layers is sufficient to reach similar embedding quality."
   },
   {
    "chunk_id": 1044,
    "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
   },
   {
    "chunk_id": 516,
    "text": "s, LLMs struggle to provide faithful answers to a given context, often adding information or generating errors. One underlying cause of this issue is that LLMs rely on statistical patterns learned from their training data. This reliance can interfere with the model's ability to stay faithful to a provided context, leading to the generation of ungrounded information. We build upon this observation and introduce a novel self-supervised method for generating a training set of unfaithful samples. We"
   },
   {
    "chunk_id": 151,
    "text": "entional listwise reranking uses the full text of candidate documents in the context window, limiting the number of candidates that can be considered. As a result, many relevant documents are excluded before reranking, which constrains overall retrieval performance. To address these challenges, we explore compact document representations based on semantic features such as categories, sections, and keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval"
   },
   {
    "chunk_id": 1523,
    "text": "stop at peak style performance. We experiment on held-out authors from a massive 14-body training set, as well as the STEB benchmark. Our results demonstrate leading authorship-task AUC on held-out authors (.943 against .877 for STAR) and content-conflict AUC (.863 against .742), 52.45 Operational STEB while maintaining competitive Definitional at 48.76."
   },
   {
    "chunk_id": 1085,
    "text": "e updates can be inspected, replayed, and locally patched with zero LLM calls inside the frozen predictor itself. Across ten AgentGym and BALROG interfaces, PatchWorld-BeliefExec achieves the highest code-based observation fidelity among evaluated methods at 0.795 held-out macro Token F1, outperforms model-free and single-program baselines in shared-instance live lookahead, and matches a multi-expert programmatic ensemble online. Comparing symbolic programs against surface lookup and selection-g"
   }
  ],
  "jid": "IA09"
 },
 {
  "query": "系统研究层已有25因子、10闸门回测和研究员化组件，为什么评测盘点说服务化/观测这一面缺的不是HTTP通路而是一个计时器，它在哪里，HTTP客户端又在哪？",
  "gold_answer": "研究层包含 factor_library 的25因子、factor_backtester 的10闸门和 factor_researcher 研究员化，并被称为唯一活 alpha 杠杆。服务化/观测面列有 evals/run_p3.py 里的一个计时器，但状态是没做，缺的是计时器而不是通路；HTTP 客户端在 :491。",
  "contexts": [
   {
    "chunk_id": 655,
    "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
   },
   {
    "chunk_id": 60,
    "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
   },
   {
    "chunk_id": 1422,
    "text": "LongEval at CLEF 2025: Longitudinal Evaluation of IR Systems on Web and Scientific Data"
   },
   {
    "chunk_id": 157,
    "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
   },
   {
    "chunk_id": 216,
    "text": "different ASR systems and LLMs for SQA and present our findings. We released the data at (this https URL) and the experimental scripts at (this https URL) for the research community."
   },
   {
    "chunk_id": 167,
    "text": "sets to facilitate benchmarking, available at Huggingface (this https URL). To encourage adoption and ease of integration, we provide comprehensive documentation (this http URL), an open-source implementation on GitHub(this https URL), and a PyPI package for effortless installation(this https URL). By providing a unified and lightweight framework, Rankify allows researchers and practitioners to advance retrieval and re-ranking methodologies while ensuring consistency, scalability, and ease of us"
   },
   {
    "chunk_id": 153,
    "text": "of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly improves reranking performance across different LLM backbones, increasing nDCG@10 from 32.0 to 39.7. Overall, these results highlight the value of information extraction for reranking in scientific retrieval."
   },
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   }
  ],
  "jid": "IA10"
 },
 {
  "query": "默认服务端 LLM 配置里模型名和接口基址分别是什么？R1–R4 可复算金融计算实验比较了哪两种模型设置，且金标由什么产生、明确不把什么当作金标？",
  "gold_answer": "默认模型名是 deepseek-flash，接口基址是 https://api.deepseek.com/v1。R1–R4 实验比较的是 Qwen2.5-7B-Instruct 4-bit（base）与 trace pilot adapter（30 条/1 epoch）；金标由代码复算，老师答案不被当作金标。",
  "contexts": [
   {
    "chunk_id": 1339,
    "text": "A Financial Brain Scan of the LLM"
   },
   {
    "chunk_id": 647,
    "text": "R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search"
   },
   {
    "chunk_id": 703,
    "text": "DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation"
   },
   {
    "chunk_id": 1030,
    "text": ", covering applications from finite state machines to financial computing. Our open-source evaluation framework automatically tests LLMs by generating Verilog code, verifying correctness, and measuring resource usage. The experiments, which primarily analyze Lookup Table (LUT) usage, reveal significant differences among LLMs, demonstrating ResBench's capability to identify models that generate more resource-optimized FPGA designs."
   },
   {
    "chunk_id": 75,
    "text": "Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation"
   },
   {
    "chunk_id": 149,
    "text": "LLM-Based Compact Reranking with Document Features for Scientific Retrieval"
   },
   {
    "chunk_id": 1027,
    "text": "ResBench: A Resource-Aware Benchmark for LLM-Generated FPGA Designs"
   },
   {
    "chunk_id": 596,
    "text": "Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information"
   },
   {
    "chunk_id": 122,
    "text": "rs: BM25, bi-encoder, and cross-encoder, and adapts decoder-only LLMs to compute fine-grained relevance scores on the selected content. Experiments demonstrate that abstract-augmented block selection consistently improves retrieval effectiveness over strong baselines while substantially lowering inference cost, achieving new SOTA result on TREC DL 2019 document track (0.738 for NDCG@10). This establishes KeyB2+ as a practical and effective solution for scalable long-document reranking with LLMs."
   },
   {
    "chunk_id": 518,
    "text": "uated through automatic metrics, LLM-based assessments, and human evaluations."
   }
  ],
  "jid": "IA11"
 },
 {
  "query": "在复核 `sam_guard13` 的 `s20261013_evalcf6.json` 应落到哪个 Windows 目录时，也不能把档 C 的“没数据”等同于“测过为零”：对 USDCNY 重新取数后返回什么形态、含哪项、覆盖到哪段日期？",
  "gold_answer": "`s20261013_evalcf6.json` 对应的 Windows 目录是 `C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_scale71_arm_7b\\s20261013`。档 C 的“没数据”不等于“测过为零”，该轴必须复核取数；USDCNY 被记为档 C 是因取数失败，但复测通过 `ak.currency_boc_sina('美元', …)` 能取得 `(3,193, 6)`，含央行中间价，覆盖 2015-01-29 至 2026-10-16。",
  "contexts": [
   {
    "chunk_id": 416,
    "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
   },
   {
    "chunk_id": 1429,
    "text": "n entity-aware retrieval."
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 486,
    "text": "59 dataset. Our code is available at this https URL."
   },
   {
    "chunk_id": 1010,
    "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
   },
   {
    "chunk_id": 434,
    "text": "imited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release our code and the retrieval corpora."
   },
   {
    "chunk_id": 1373,
    "text": "idates. Our experiments test multiple models with three scoring functions on two retrieval datasets to demonstrate that HPS dramatically reduces tie-induced instability, and TRM accurately recovers expected metric values. This combination enables a more consistent and reliable evaluation system for lower-precision retrievals."
   },
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 974,
    "text": ". We release the open-source framework and dataset at this https URL."
   },
   {
    "chunk_id": 625,
    "text": "c programming. While CoT is essential for solving these problems, we find that preserving only tokens that store intermediate results would achieve comparable performance. Furthermore, we observe that storing intermediate results in an alternative latent form will not affect model performance. We also randomly intervene some values in CoT, and notice that subsequent CoT tokens and the final answer would change correspondingly. These findings suggest that CoT tokens may function like variables in"
   }
  ],
  "jid": "IA12"
 },
 {
  "query": "在文档清单中，哪份条目记载了 R1–R4 的模型剖析和 10 题、30 条 trace 的旧模型实验，哪份 36 格详细审计因体积大而需按节读且未列入本轮哈希表；另外，训练里能够使用 logits_to_keep 的唯一结构性依据是什么？",
  "gold_answer": "前者是 docs/mc4-anatomy-r-20261212.md；后者是 docs/research/anatomy-thoroughness-audit-20261126.md。唯一结构性依据是 encode() 把监督段放在末尾连续区间，因此切最后 R 个位置恰好覆盖监督标签。",
  "contexts": [
   {
    "chunk_id": 1481,
    "text": "nd simple baseline models."
   },
   {
    "chunk_id": 892,
    "text": "t task specific auxiliary or end to end training enabling KEEP to support multiple downstream applications and model architectures. Evaluations on structured EHR from UK Biobank and MIMIC IV demonstrate that KEEP outperforms both traditional and Language Model based approaches in capturing semantic relationships and predicting clinical outcomes. Moreover, KEEP's minimal computational requirements make it particularly suitable for resource constrained environments."
   },
   {
    "chunk_id": 889,
    "text": "KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings"
   },
   {
    "chunk_id": 153,
    "text": "of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly improves reranking performance across different LLM backbones, increasing nDCG@10 from 32.0 to 39.7. Overall, these results highlight the value of information extraction for reranking in scientific retrieval."
   },
   {
    "chunk_id": 157,
    "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
   },
   {
    "chunk_id": 113,
    "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
   },
   {
    "chunk_id": 353,
    "text": "rrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarcity of real-world proofs. We propose an efficient, randomized procedure for synthesizing valid proofs and introduce Template Transformation, a data augmentation technique that enhances the model's ability to handle complex logical expressions. The central evaluation question is whether an LLM has indeed learned to reason. We propose tests to measure the reasoning ability of a black-box LLM. By the"
   },
   {
    "chunk_id": 183,
    "text": "tasets. We perform our tests using several LLMs and manual annotation under different settings and demonstrate the constituency of both evaluations. Our results demonstrate that the Llama-3 70B Instruct model demonstrates the best results for summary evaluation, while GPT-4 is the best for answering comparative questions. All used data, code, and evaluation results are publicly available\\footnote{\\url{this https URL}}."
   },
   {
    "chunk_id": 891,
    "text": "efined Embedding Process), an efficient framework that bridges this gap by combining knowledge graph embeddings with adaptive learning from clinical data. KEEP first generates embeddings from knowledge graphs, then employs regularized training on patient records to adaptively integrate empirical patterns while preserving ontological relationships. Importantly, KEEP produces final embeddings without task specific auxiliary or end to end training enabling KEEP to support multiple downstream applic"
   },
   {
    "chunk_id": 227,
    "text": "Keep Security! Benchmarking Security Policy Preservation in Large Language Model Contexts Against Indirect Attacks in Question Answering"
   }
  ],
  "jid": "IA13"
 },
 {
  "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
  "gold_answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
  "contexts": [
   {
    "chunk_id": 173,
    "text": "roach enhances both retrieval and OpenQA performance compared to baseline models, achieving results comparable to models fine-tuned with human-labeled data."
   },
   {
    "chunk_id": 720,
    "text": "JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval"
   },
   {
    "chunk_id": 416,
    "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
   },
   {
    "chunk_id": 616,
    "text": "the relationship between reasoning length and model performance across a diverse range of compression instructions (e.g. 'use 10 words or less' or 'remove all punctuation'). In doing so, we discover a universal tradeoff between reasoning length and accuracy that persists across even very distinct reasoning chains. We demonstrate that this tradeoff emerges from a sharp threshold behavior at the question level: each task has an intrinsic 'token complexity' - a minimal number of tokens required fo"
   },
   {
    "chunk_id": 1037,
    "text": "cement learning, covering scaling law, framework selection, hyperparameter sensitivity, model architectures, and dataset comparisons."
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 157,
    "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
   },
   {
    "chunk_id": 152,
    "text": "keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval called CoRank. The framework involves three stages: (i) offline extraction of document-level features, (ii) coarse reranking using these compact representations, and (iii) fine-grained reranking on full texts of the top candidates from stage (ii). This hybrid design provides a high-level abstraction of document semantics, expands candidate coverage, and retains critical details required for precis"
   },
   {
    "chunk_id": 998,
    "text": "or personalising conversational agents and investigates the construction of stable, personalised lexical profiles as a basis for lexical alignment. Specifically, we varied the amounts of transcribed spoken data used for construction as well as the number of items included in the profiles per part-of-speech (POS) category and evaluated profile performance across time using recall, coverage, and cosine similarity metrics. It was shown that smaller and more compact profiles, created after 10 min of"
   },
   {
    "chunk_id": 1349,
    "text": "thodology using GPT-4o-mini within a Retrieval-Augmented Generation (RAG) framework to collect data from corporate disclosures. Our approach achieves human-level accuracy in collecting CEO pay ratios from approximately 10,000 proxy statements and Critical Audit Matters (CAMs) from more than 12,000 10-K filings, with LLM processing times of 9 and 40 minutes respectively, each at a cost under US $10. This stands in stark contrast to the hundreds of hours needed for manual collection or the thousan"
   }
  ],
  "jid": "IA14"
 },
 {
  "query": "关于构念准入与师生比预算，哪些规则保持不变，双方必须满足哪些同预算条件？部署面改为复合面记账后，下一轮应以多少面作分母，旧的五数快照如何处理？",
  "gold_answer": "准入规则 c ≥ 3 与判分口径保持不变，已落盘读数不需重打分；面级须达到 ≥6/8 构念准入才算一把尺，T1/T2 不计入分子。老师和学生必须同预算，包括 max_tokens、max_turns、temperature=0、同工具集，且老师的 n_required 与学生同式。部署面改为复合面后，下一轮以 T15=15 面为分母，2026-11-01 读数缺口为 10，并单列部署面；旧数字 12·3·0·10·11 原样保留为 2026-11-01 快照，不删不重算。",
  "contexts": [
   {
    "chunk_id": 69,
    "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
   },
   {
    "chunk_id": 177,
    "text": "How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?"
   },
   {
    "chunk_id": 71,
    "text": "iently extracting and organizing answer-relevant clues from large-scale documents while reducing LLM reasoning costs remains a challenge for RAG. Inspired by Occam's razor, we frame LLM-centric retrieval as a MinMax optimization: maximizing the extraction of potential clues and reranking them for well-organization, while minimizing reasoning costs by truncating to the smallest sufficient clues set. In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, cons"
   },
   {
    "chunk_id": 864,
    "text": "that the expressive power of KGFMs directly depends on the motifs that are used to learn the relation representations. We then observe that the most typical motifs used in the existing literature are binary, as the representations are learned based on how pairs of relations interact, which limits the model's expressiveness. As part of our study, we design more expressive KGFMs using richer motifs, which necessitate learning relation representations based on, e.g., how triples of relations intera"
   },
   {
    "chunk_id": 811,
    "text": "ly depend on context, producing reliable effects in forced-choice tasks but limited influence in open-ended generation or when additional context is present in the prompt."
   },
   {
    "chunk_id": 843,
    "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
   },
   {
    "chunk_id": 788,
    "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
   },
   {
    "chunk_id": 807,
    "text": "Linear Personality Probing and Steering in LLMs: A Big Five Study"
   },
   {
    "chunk_id": 1011,
    "text": "Towards Multi-Granularity Memory Association and Selection for Long-Term Conversational Agents"
   },
   {
    "chunk_id": 386,
    "text": "Adam is often observed to significantly outperform Stochastic Gradient Descent~(SGD) on Transformer-based language models, a phenomenon that has puzzled optimization researchers for years and for which several explanations have been proposed. In this work, we revisit this ``optimizer gap'' by training over 1000 Transformer language models and studying how batch size, training budget, model scale, momentum, and gradient clipping affect rankings. The resulting picture is not a monolithic Adam-SGD"
   }
  ],
  "jid": "IA15"
 },
 {
  "query": "在一个同时涉及模型接入和训练数据冻结的上线检查里，删掉模型 key 对应变量并重启后，接口与手动草稿工坊各是什么状态？另外 Freeze v1.3 应由哪个文件取代 v1.2，并包含哪些记录项？",
  "gold_answer": "删除该变量并重启后，接口返回 503，手动草稿工坊不受影响。Freeze v1.3 由 `_v2_freeze_1_3.json` 取代 v1.2，包含 split_v2、D1、step_records、cot_raw、ds_clean/raw、eval prereg、pit map、contamination，以及 compliance hashes 和 stats snapshot。",
  "contexts": [
   {
    "chunk_id": 416,
    "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 464,
    "text": "LangMark: A Multilingual Dataset for Automatic Post-Editing"
   },
   {
    "chunk_id": 508,
    "text": "ters their vector embeddings, generates a summary for each cluster that represents a key idea in the document, and constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas."
   },
   {
    "chunk_id": 1010,
    "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
   },
   {
    "chunk_id": 92,
    "text": "f document expansion on both training and evaluation. Overall, our findings highlight both the promise and limitations of LLM-driven document expansion, positioning Tool-DE, along with the proposed Tool-Embed and Tool-Rank, as a foundation for future research in tool retrieval."
   },
   {
    "chunk_id": 1022,
    "text": "Towards No-Code Programming of Cobots: Experiments with Code Synthesis by Large Code Models for Conversational Programming"
   },
   {
    "chunk_id": 1005,
    "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
   },
   {
    "chunk_id": 1089,
    "text": "framework for data curation designed as a downstream stage of from-scratch synthesis pipelines. BridgeSQL introduces two core mechanisms: (1) Code-Driven Database Population, which transforms empty schemas into realistic, large-scale databases via LLM-generated code, and (2) Execution-Grounded Peer Review, which uses multi-model agreement over execution results to screen candidates and construct training targets. The resulting curated datasets naturally support both Supervised Fine-Tuning and Re"
   },
   {
    "chunk_id": 152,
    "text": "keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval called CoRank. The framework involves three stages: (i) offline extraction of document-level features, (ii) coarse reranking using these compact representations, and (iii) fine-grained reranking on full texts of the top candidates from stage (ii). This hybrid design provides a high-level abstraction of document semantics, expands candidate coverage, and retains critical details required for precis"
   }
  ],
  "jid": "IA16"
 }
]
