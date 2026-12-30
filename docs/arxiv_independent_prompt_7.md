你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "一项评估既想避免把回测幻觉当成系统有效性，又要守住训练题复用闸门：策略层指标在什么前提下才能作辅助？如果闸门漏掉实际用于训练学生的语料目录，修补后分母与题量会怎样变化，复核结果又如何？",
  "gold_answer": "收益、Sharpe、回撤等策略指标只能辅助，且必须先通过 PIT、交易摩擦与 DSR/PBO 门槛。补齐漏扫目录后，分母由 14 个增至 18 个、题干由 5424 条增至 10272 条，并新增 arms_L0、L16、L31、L48；复核得到 id_overlap=0、input_overlap=0、复用旧题=0、最大覆盖率 0.130。",
  "contexts": [
   {
    "chunk_id": 98,
    "text": "ictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Taken together, these findings reveal a systematic trade-off introduced by contrastive learning for retrievers: gains in semantic retrieval are paid for with losses in parametric factual knowledge......"
   },
   {
    "chunk_id": 1151,
    "text": "Rectified Robust Policy Optimization for Model-Uncertain Constrained Reinforcement Learning without Strong Duality"
   },
   {
    "chunk_id": 138,
    "text": "Logical Consistency is Vital: Neural-Symbolic Information Retrieval for Negative-Constraint Queries"
   },
   {
    "chunk_id": 1399,
    "text": "needed if top-effectiveness requires overfitting to a single interpretation of relevance. We run a reproducibility study and re-annotate the relevance judgments of the 2019~TREC Deep Learning track. We can reproduce prior work in the neural retrieval setting, showing that assessor disagreement does not affect system rankings. However, we observe that some models substantially degrade with our new relevance judgments, and some have already reached the effectiveness of humans as rankers, providin"
   },
   {
    "chunk_id": 705,
    "text": "tem and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components"
   },
   {
    "chunk_id": 1373,
    "text": "idates. Our experiments test multiple models with three scoring functions on two retrieval datasets to demonstrate that HPS dramatically reduces tie-induced instability, and TRM accurately recovers expected metric values. This combination enables a more consistent and reliable evaluation system for lower-precision retrievals."
   },
   {
    "chunk_id": 20,
    "text": "systems, comprehensive evaluation becomes crucial. To this end, we propose FRAMES (Factuality, Retrieval, And reasoning MEasurement Set), a high-quality evaluation dataset designed to test LLMs' ability to provide factual responses, assess retrieval capabilities, and evaluate the reasoning required to generate final answers. While previous work has provided datasets and benchmarks to evaluate these abilities in isolation, FRAMES offers a unified framework that provides a clearer picture of LLM"
   },
   {
    "chunk_id": 1125,
    "text": "The ability of reinforcement learning algorithms to learn effective policies is determined by the rewards available during training. However, for practical problems, obtaining large quantities of reward labels is often infeasible due to computational or financial constraints, particularly when relying on human feedback. When reinforcement learning must proceed with limited feedback -- only a fraction of samples get rewards labeled -- a fundamental question arises: which samples should be labeled"
   },
   {
    "chunk_id": 97,
    "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
   },
   {
    "chunk_id": 1372,
    "text": "ress this, we propose a more robust retrieval evaluation protocol designed to reduce score variation. It consists of: (1) High-Precision Scoring (HPS), which upcasts the final scoring step to higher precision to resolve tied candidates with minimal computational cost; and (2) Tie-aware Retrieval Metrics (TRM), which report expected scores, range, and bias to quantify order uncertainty of tied candidates. Our experiments test multiple models with three scoring functions on two retrieval datasets"
   }
  ],
  "jid": "IA49"
 },
 {
  "query": "计算中证1000成分市值分位时为何缺少可用成分表，数据库里只有哪类概念表？mom120与慢复合分的正交性用什么指标衡量，相关值多少？",
  "gold_answer": "market_data.db全库没有指数成分股表，只有概念成分快照concept_member_snapshot，index_daily也无成分名单；mom120与slow用逐日rank相关衡量，值仅+0.0073，近乎正交。",
  "contexts": [
   {
    "chunk_id": 69,
    "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
   },
   {
    "chunk_id": 903,
    "text": "tance and their structural positions, the influence of semantic node types, and how graph metrics correspond to the influence of components within the explanations process."
   },
   {
    "chunk_id": 243,
    "text": "verall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead."
   },
   {
    "chunk_id": 932,
    "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
   },
   {
    "chunk_id": 1501,
    "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
   },
   {
    "chunk_id": 281,
    "text": "PE estimates each model's unique position-bias distribution. It then redistributes the answer slot according to the inverse-bias distribution, thereby equalizing the lucky-rate, the probability of selecting the correct answer by chance. Furthermore, it prevents semantically similar distractors from being placed adjacent to the answer, thereby blocking near-miss guesses based on superficial proximity cues. Across multiple benchmark experiments, SCOPE consistently outperformed existing debiasing m"
   },
   {
    "chunk_id": 1172,
    "text": "bound in the episodic setting of $\\tilde{\\Omega}(S^2)$ showcasing the near-optimality of our algorithm with respect to the state space $S$."
   },
   {
    "chunk_id": 389,
    "text": "e study SignSGD as the simplest algorithm that exhibits the relevant batch-size dependence. Combining intuition from stochastic differential equations with nonconvex bounds, we isolate a simple mechanism directly affecting convergence rates: signed methods have a batch-dependent mean update, whereas unclipped SGD's drift is unchanged by batch size."
   },
   {
    "chunk_id": 1433,
    "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
   },
   {
    "chunk_id": 66,
    "text": "listic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored and model-generated passages, emulating the \\textit{pointwise reranking phase}. The second phase involves conducting pairwise reading comprehension tests to simulate the \\textit{generation phase}. Contrary to previous findings indicating a self-preference in rating tasks, our results reveal no significant self-preferenc"
   }
  ],
  "jid": "IA50"
 },
 {
  "query": "当前引用面级合计应指向哪份复核位置？真正写龙虎榜的代码文件和另一个端点分别是什么？",
  "gold_answer": "当前面级合计应引§复核58（docs/lifecycle-face-census-20261018.md:4848）；真正的龙虎榜写者是src/data/market/dragon_tiger.py，使用另一个端点RPT_DAILYBILLBOARD_DETAILSNEW。",
  "contexts": [
   {
    "chunk_id": 1425,
    "text": "QDER: Query-Specific Document and Entity Representations for Multi-Vector Document Re-Ranking"
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 622,
    "text": "te that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in reasoning tasks. The code is publicly available at this https URL."
   },
   {
    "chunk_id": 1424,
    "text": "ks: one in the area of ad-hoc web retrieval, and another focusing on scientific article retrieval. We present an overview of this year's tasks and datasets, as well as the participating systems. A total of 19 teams submitted their approaches, which we evaluated using nDCG and a variety of measures that quantify changes in retrieval effectiveness over time."
   },
   {
    "chunk_id": 152,
    "text": "keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval called CoRank. The framework involves three stages: (i) offline extraction of document-level features, (ii) coarse reranking using these compact representations, and (iii) fine-grained reranking on full texts of the top candidates from stage (ii). This hybrid design provides a high-level abstraction of document semantics, expands candidate coverage, and retains critical details required for precis"
   },
   {
    "chunk_id": 1053,
    "text": "fully verified program and introduce execution provenance as an additional source of supervision. Based on this idea, we propose \\textbf{Provenance-Grounded Preference (PGP)}, a provenance-aware supervision framework that traces cell-level accesses during program execution and compares them with reference supporting evidence. PGP combines answer correctness with evidence coverage to distinguish programs that would otherwise receive identical training signals. The resulting signal can be directly"
   },
   {
    "chunk_id": 1087,
    "text": "BridgeSQL: Bridging the Synthesis-Execution Gap in Text-to-SQL with Execution-Grounded Data Curation"
   },
   {
    "chunk_id": 151,
    "text": "entional listwise reranking uses the full text of candidate documents in the context window, limiting the number of candidates that can be considered. As a result, many relevant documents are excluded before reranking, which constrains overall retrieval performance. To address these challenges, we explore compact document representations based on semantic features such as categories, sections, and keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval"
   },
   {
    "chunk_id": 508,
    "text": "ters their vector embeddings, generates a summary for each cluster that represents a key idea in the document, and constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas."
   },
   {
    "chunk_id": 169,
    "text": "W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering"
   }
  ],
  "jid": "IA51"
 },
 {
  "query": "在一次核对语料条目与脚本引用是否真实存在或被执行时，为什么单看某次检索得到的“0 条”或命中数，容易把读取错误、旧副本和工具函数导入误当成结论？请结合具体的字段读取错法和引用检索控制方式说明。",
  "gold_answer": "字段名读错会造成静默空：对两批臂的 y_hard 结构，一处是直接 answer、一处是 answer 包装，却统一用 y.get('answer') or y.get('tool_answer') 去取，结果都得到 None，于是误报 0 条；题面字段实际叫 input，却用 prompt 去取，也会得到空串并误报题面 0 条。引用检索还要看短名控制组：version_face_reading.py 的短名命中来自 _bak 旧副本的 usage 行；four_arm_verdict.py 另有 9 处只是 import 工具函数，并不是执行判决。",
  "contexts": [
   {
    "chunk_id": 461,
    "text": "can reflect the representation of a language within the model. Then, we demonstrate that the encoder transfers the source language to the representational subspace of the target language instead of the language-agnostic state. Thus, the zero-shot translation deficiency arises because the representation of a translation is entangled with other languages and not transferred to the target language effectively. Based on our findings, we propose two methods: 1) low-rank language-specific embedding at"
   },
   {
    "chunk_id": 1455,
    "text": "First, CASE creates an embedding for the condition using a Large Language Model (LLM), where the sentence influences the attention scores computed for the tokens in the condition during pooling. Next, a supervised nonlinear projection is learned to reduce the dimensionality of the LLM-based text embeddings. We show that CASE significantly outperforms previously proposed Conditional Semantic Textual Similarity (C-STS) methods on an existing standard benchmark dataset. We find that subtracting the"
   },
   {
    "chunk_id": 793,
    "text": "Control Illusion: The Failure of Instruction Hierarchies in Large Language Models"
   },
   {
    "chunk_id": 1499,
    "text": "Contrastive Language-Image Pre-Training (CLIP) is highly instrumental in machine learning applications within a large variety of domains. We investigate the geometry of this embedding, which is still not well understood. We examine the raw unnormalized embedding and show that text and image reside on linearly separable ellipsoid shells, not centered at the origin. We explain the benefits of having this structure, allowing to better embed instances according to their uncertainty during contrastiv"
   },
   {
    "chunk_id": 85,
    "text": "Retrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to their limited ability to exploit fine-grained inter-document relationships, current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content, which may cause error in the generation results. To address these limitations, we propose an Efficient Dynamic Clustering-based doc"
   },
   {
    "chunk_id": 283,
    "text": "Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework"
   },
   {
    "chunk_id": 463,
    "text": "y improving language transfer capacity, thereby providing practical evidence to support our conclusions. Codes are available at this https URL."
   },
   {
    "chunk_id": 459,
    "text": "Languages Transferred Within the Encoder: On Representation Transfer in Zero-Shot Multilingual Translation"
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   }
  ],
  "jid": "IA52"
 },
 {
  "query": "在严格主判口径下，学生与教师的分差集中在什么现象，双方口语名比例各是多少？工具失败或未授权时应输出什么，且禁止哪种检索方式？",
  "gold_answer": "严格主判下学生为212/200/194、教师67，差异集中于口语名：教师60/240（25.0%），学生4/240（1.7%）；工具失败或无授权应写unknown，并禁止浏览器WorkBuddy/live无日期WebSearch。",
  "contexts": [
   {
    "chunk_id": 1255,
    "text": "n. We demonstrate that cultural background significantly affects multimodal hate speech annotation in our dataset. The average pairwise agreement among countries is just 74%, significantly lower than that of randomly selected annotator groups. Our qualitative analysis indicates that the lowest pairwise label agreement-only 67% between the USA and India-can be attributed to cultural factors. We then conduct experiments with 5 large VLMs in a zero-shot setting, finding that these models align more"
   },
   {
    "chunk_id": 793,
    "text": "Control Illusion: The Failure of Instruction Hierarchies in Large Language Models"
   },
   {
    "chunk_id": 500,
    "text": "trongly correlate with task accuracy at the language level, the sample-level alignment often fails to distinguish correct from incorrect predictions, exposing alignment as a necessary but insufficient condition for success."
   },
   {
    "chunk_id": 705,
    "text": "tem and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components"
   },
   {
    "chunk_id": 385,
    "text": "Is your batch size the problem? Revisiting the Adam-SGD gap in language modeling"
   },
   {
    "chunk_id": 1249,
    "text": "perform well on textual equations, they fail on visually grounded counterparts. To understand this gap, we decompose the task into coefficient counting and variable recognition, and find that counting is the primary bottleneck, even when recognition is accurate. We also observe that composing recognition and reasoning introduces additional errors, highlighting challenges in multi-step visual reasoning. Finally, as equation complexity increases, symbolic reasoning itself becomes a limiting facto"
   },
   {
    "chunk_id": 1400,
    "text": "relevance judgments, and some have already reached the effectiveness of humans as rankers, providing evidence that test collections can expire."
   },
   {
    "chunk_id": 1507,
    "text": "Psychometrics measures people from their responses but usually describes the materials they respond to by experts' codes or word counts. Named scores derived from text embeddings describe each text on many named coordinates, yet the usual evidence, accurate prediction of item difficulty, reproducibility and correspondence with learners' responses, would remain unchanged if the names were reassigned. This study proposes a framework of three perspectives, Foundation, Interpretation and Application"
   },
   {
    "chunk_id": 273,
    "text": "on validation, and requirement-based evaluation using English requirements as semantic anchors across languages. Extensive experiments with various LLMs not only quantify performance disparities across resource levels but also provide detailed insights into how language resources, constraint categories, instruction complexity, and cultural specificity influence multilingual instruction-following. Our code and data are available at this https URL."
   },
   {
    "chunk_id": 459,
    "text": "Languages Transferred Within the Encoder: On Representation Transfer in Zero-Shot Multilingual Translation"
   }
  ],
  "jid": "IA53"
 },
 {
  "query": "对 61 个因子做普查时，月度决策日数量与范围、分组权重、中性化口径和 t 窗口是什么？二阶段本应让 h=1 复现月度结果却出现偏差时，偏差比事前容忍大多少、触发什么动作；若没有这条自证，p=0.0060 可能被误读成什么？",
  "gold_answer": "普查采用 34 个月度决策日（2024-01 至 2026-11）、Top 10% 等权、行业加规模代理中性化、T=61。h=1 的 rankIC 为 +0.0830，而应有 +0.0521，差异 0.031，远大于事前容忍 0.001，规则触发中止。若没有自证，p=0.0060 会被误认为从未见过的低 p，并可能据此判断慢频或逐月有效甚至调整策略；实际它是换样本后的错结果，且 0.0060 本就高于门槛 0.002。",
  "contexts": [
   {
    "chunk_id": 753,
    "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
   },
   {
    "chunk_id": 752,
    "text": "nd exceeded the fraction of visits retained in every case. Median fractions relative to exhaustive search were 15.85% for visits, 34.36% for the bound and 81.90% and 92.20% for observed peaks under random placement and balanced clustering, respectively. Both peaks strictly exceeded the bound in all 45 cases where every query skipped at least one block. At equal total visits, clustering retained more reference identifiers in every case and left a higher peak in 61. Workload concentration does not"
   },
   {
    "chunk_id": 69,
    "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
   },
   {
    "chunk_id": 1104,
    "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
   },
   {
    "chunk_id": 788,
    "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
   },
   {
    "chunk_id": 243,
    "text": "verall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead."
   },
   {
    "chunk_id": 1418,
    "text": "so in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices."
   },
   {
    "chunk_id": 389,
    "text": "e study SignSGD as the simplest algorithm that exhibits the relevant batch-size dependence. Combining intuition from stochastic differential equations with nonconvex bounds, we isolate a simple mechanism directly affecting convergence rates: signed methods have a batch-dependent mean update, whereas unclipped SGD's drift is unchanged by batch size."
   },
   {
    "chunk_id": 779,
    "text": "ility through 20 validation prompts with predetermined key words, where ZIP achieves 90% accuracy versus LIME's 60%. Our findings advance prompt science, the study of how language shapes model behavior, providing both practical insights for prompt engineering and theoretical understanding of word-level effects in LLMs."
   },
   {
    "chunk_id": 96,
    "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
   }
  ],
  "jid": "IA54"
 },
 {
  "query": "当交易所涨跌停价字段为空时，校验边界如何按参考价计算、容差多少？语料版本到训练步数的换算为何只能算“有生产者无消费者”？",
  "gold_answer": "字段为空时按round(ref×(1±幅度),2)现算边界，比较容差1e-6；预检闸对该符号0命中，现状是有生产者无消费者，并非已接入。",
  "contexts": [
   {
    "chunk_id": 1291,
    "text": "interpretability and reveals the nuanced role of language in price formation."
   },
   {
    "chunk_id": 730,
    "text": "Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction"
   },
   {
    "chunk_id": 1352,
    "text": "While Large Language Models have been used to produce interpretable stock forecasts, they mainly focus on analyzing textual reports but not historical price data, also known as Technical Analysis. This task is challenging as it switches between domains: the stock price inputs and outputs lie in the time-series domain, while the reasoning step should be in natural language. In this work, we introduce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning to pr"
   },
   {
    "chunk_id": 1290,
    "text": "ng models enhances explanatory strength and interpretability of the content of press releases. Stock prices fully reflect the content of press releases at market open. If press releases are leaked, it offers predictive advantage. Topic analysis reveals self-serving bias in managerial narratives. Our framework supports real-time return prediction through the integration of online learning, provides interpretability and reveals the nuanced role of language in price formation."
   },
   {
    "chunk_id": 389,
    "text": "e study SignSGD as the simplest algorithm that exhibits the relevant batch-size dependence. Combining intuition from stochastic differential equations with nonconvex bounds, we isolate a simple mechanism directly affecting convergence rates: signed methods have a batch-dependent mean update, whereas unclipped SGD's drift is unchanged by batch size."
   },
   {
    "chunk_id": 733,
    "text": "the head is dropped at inference, leaving serving unchanged. Offline, under an unchanged serving score on business~A (HoME), CEOS lifts pCVR AUC from 0.7812\nto 0.7874 and cuts its calibration deviation from 2.43\\% to 1.48\\%; a one-week online A/B test lifts revenue by 2.3--4.1\\% and attributed GMV by 3.8--6.6\\% across three businesses."
   },
   {
    "chunk_id": 1501,
    "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
   },
   {
    "chunk_id": 1360,
    "text": "Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment"
   },
   {
    "chunk_id": 177,
    "text": "How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?"
   },
   {
    "chunk_id": 1194,
    "text": "the weighting assigned to the cost value is increased or decreased if it exceeds or falls below the safety constraint value. This way the policy is encouraged to explore uncertain regions of the environment to discover high reward states whilst still satisfying the safety constraints. Our experimental results demonstrate that the ORAC approach prevents convergence to sub-optimal policies and improves significantly the reward-cost trade-off in various continuous control tasks such as Safety-Gymn"
   }
  ],
  "jid": "IA55"
 },
 {
  "query": "记录 analyst_upside 的 buggy/fixed 及按年拆分的文件是哪一个？在约束随 regime 动态的方案里，哪些选择、阈值和分面要接入市场状态日表的宽度维度，因子要在什么条件下才算 PASS？",
  "gold_answer": "记录该内容的是 data/combined_rerun_20260904.json。动态方案要把 selection、COVERAGE_MIN 和 regime 分面接入 market_state_daily 的宽度维度，并在指数失真时降权；因子必须在每个 regime 桶里都净正才 PASS，否则降级为只在特定 regime 部署的条件因子。",
  "contexts": [
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 387,
    "text": "momentum, and gradient clipping affect rankings. The resulting picture is not a monolithic Adam-SGD separation: at a fixed token budget, SGD is inefficient compared to Adam when common batch size values are used; however, while Adam's performance is only marginally affected when reducing the batch size, well-tuned SGD quickly catches up in this regime, drastically shrinking the gap. Interestingly, SignSGD with momentum behaves similarly to Adam as the batch size varies. We revisit existing expla"
   },
   {
    "chunk_id": 366,
    "text": "t under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whether this regime matches tuned monolithic pretraining.\nIn a common-protocol 9-layer study on a frozen Unicode substrate, the constructive frozen-Unicode model uses 105.0M active trainable parameters, compared with 180.5M for the interface-matched monolithic frozen baseline and 247.6M for the fully trainable monolithic baseline. We then consider an extreme fixed interface: each token is represented on"
   },
   {
    "chunk_id": 1104,
    "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 365,
    "text": "We study a constrained training regime for decoder-only Transformers in which the token interface is fixed, previously trained dense blocks are not reopened, and the active trainable parameter set is kept approximately constant as depth grows. Starting from a shallow model, we stack new blocks and train only the newest blocks and the LM head; optional LoRA phases provide limited global readjustment under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whethe"
   },
   {
    "chunk_id": 730,
    "text": "Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction"
   },
   {
    "chunk_id": 655,
    "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
   },
   {
    "chunk_id": 109,
    "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
   }
  ],
  "jid": "IA56"
 }
]
