你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "这套编排器中的约束校验与反馈调度属于什么模块，模块名是什么？外部检索池复测出现了什么故障，并被升级为什么性质的问题？",
  "gold_answer": "约束校验与反馈调度是确定性模块，对应constraints_adapter.py和feedback.py，并非额外LLM agent；检索池复测仍healthy=1/5且pool_collapsed，连Bing调用也dedup_kept为0，同一现象在两个时点重现，性质从一次性升为复发性。",
  "contexts": [
   {
    "chunk_id": 1128,
    "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
   },
   {
    "chunk_id": 965,
    "text": "ems by allowing them to filter out irrelevant context and retain critical discourse information for more accurate response retrieval."
   },
   {
    "chunk_id": 1162,
    "text": "llows the same update rule as MPPI."
   },
   {
    "chunk_id": 1281,
    "text": "Vision-language models (VLMs), which process image and text inputs, are increasingly integrated into chat assistants and other consumer AI applications. Without proper safeguards, however, VLMs may give harmful advice (e.g. how to self-harm) or encourage unsafe behaviours (e.g. to consume drugs). Despite these clear hazards, little work so far has evaluated VLM safety and the novel risks created by multimodal inputs. To address this gap, we introduce MSTS, a Multimodal Safety Test Suite for VLMs"
   },
   {
    "chunk_id": 838,
    "text": "Concept-Level Explainability for Auditing & Steering LLM Responses"
   },
   {
    "chunk_id": 984,
    "text": "Personalizing Student-Agent Interactions Using Log-Contextualized Retrieval Augmented Generation (RAG)"
   },
   {
    "chunk_id": 72,
    "text": ". In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor first uses answer-containing sentences as fine-tuning targets, aiming to extract sufficient potential clues; (2) The reranker is trained to prioritize effective clues based on real LLM feedback; (3) The truncator uses the truncated text containing the minimum sufficient clues for answering the question as fine-tuning t"
   },
   {
    "chunk_id": 717,
    "text": "re at each step, the model scores a large candidate pool without backpropagating through it, then samples the training negatives from that pool using importance resampling. The resulting loss is an importance-weighted approximation to the full softmax. We also propose rank-band, a resampling proposal that combines broad coverage of the pool with a small number of hard negatives. On two public e-commerce datasets, OTTO (1.86M items) and MegaMarket (1.66M items), pool-and-resample improves test Re"
   },
   {
    "chunk_id": 715,
    "text": "Sequential recommender systems use a user's interaction history, such as clicks, views or purchases, to predict what the user will interact with next. They are commonly trained with a softmax that scores the observed next item against every other item in the catalog. For large catalogs containing millions of items, computing this full softmax is very expensive, so these models are usually trained against a small sample of negative items, i.e., other catalog items that the model learns to rank be"
   },
   {
    "chunk_id": 1227,
    "text": "to exploit the rich interactions within each model's representation space. To address this, we introduce Guided Query Refinement (GQR), a novel test-time optimization method that refines a primary retriever's query embedding using guidance from a complementary retriever's scores. Through extensive experiments on visual document retrieval benchmarks, we demonstrate that GQR allows vision-centric models to match the performance of models with significantly larger representations, while being up t"
   }
  ],
  "jid": "IA41"
 },
 {
  "query": "为避免用覆盖子集冒充全市场因子、并把脏数据当信号，因子闸门对覆盖率、缺失机制和数据契约各有什么要求？又与当前评测预注册文档的版本和所含条款如何对应，该文档存在什么候选不一致？",
  "gold_answer": "覆盖率哨兵要求覆盖不低于20%；缺失机制须随机，覆盖子集不能在市值、行业或ST上有系统偏倚；数据契约要求时点宇宙、价格健全、因子有限，任一违反即视为数据bug。配套的docs/mc4-eval-preregistration-20261216.md为v1.5、时间02:20，包含样本量、阈值和judge条款，但有候选不一致。",
  "contexts": [
   {
    "chunk_id": 1000,
    "text": "ical profiles, taking into account minimal data requirements, serving as a foundational step toward lexical alignment strategies in conversational agents."
   },
   {
    "chunk_id": 173,
    "text": "roach enhances both retrieval and OpenQA performance compared to baseline models, achieving results comparable to models fine-tuned with human-labeled data."
   },
   {
    "chunk_id": 1128,
    "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
   },
   {
    "chunk_id": 307,
    "text": "nical <Procedure, Relation, Value> triplet. This grammar enables the systematic generation of a diverse dataset through a multi-stage, human-in-the-loop pipeline and facilitates objective verification via a transparent, programmatic engine. We release our dataset and open-source evaluation tools to facilitate further research into the controllability and reliability of LLMs."
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 169,
    "text": "W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering"
   },
   {
    "chunk_id": 447,
    "text": "Improving MLLM's Document Image Machine Translation via Synchronously Self-reviewing Its OCR Proficiency"
   },
   {
    "chunk_id": 195,
    "text": "Question answering over mixed sources, like text and tables, has been advanced by verbalizing all contents and encoding it with a language model. A prominent case of such heterogeneous data is personal information: user devices log vast amounts of data every day, such as calendar entries, workout statistics, shopping records, streaming history, and more. Information needs range from simple look-ups to queries of analytical nature. The challenge is to provide humans with convenient access with sm"
   },
   {
    "chunk_id": 1350,
    "text": ". This stands in stark contrast to the hundreds of hours needed for manual collection or the thousands of dollars required for commercial database subscriptions. To foster a more inclusive research community by empowering researchers with limited resources to explore new avenues of inquiry, we share our methodology and the resulting datasets."
   },
   {
    "chunk_id": 197,
    "text": "tion of the operator tree yields a traceable answer. We further release the PerQA benchmark, with persona-based data and questions, covering a diverse spectrum of realistic user needs."
   }
  ],
  "jid": "IA42"
 },
 {
  "query": "八个因子只使用当月及之前的信息、以次月收益为标签时，每月横截面如何处理？另外，在 v5 预注册实验中，老师跑完后的准确率仍高于多少，结果会被直接判作废且不得再解释成学生不够强？",
  "gold_answer": "每月横截面做 1%/99% winsor 处理并做 z 标准化；同时所有因子仅用当月及以前信息，next_ret 是次月收益。若 v5 跑完后老师准确率仍高于 0.99，就判为 VOID，且不得再解释成学生不够强。",
  "contexts": [
   {
    "chunk_id": 707,
    "text": "gory. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets. This explains why the student achieves the highest NDCG while the combined model achieves the highest recall. Code is available at this https URL."
   },
   {
    "chunk_id": 1128,
    "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
   },
   {
    "chunk_id": 1125,
    "text": "The ability of reinforcement learning algorithms to learn effective policies is determined by the rewards available during training. However, for practical problems, obtaining large quantities of reward labels is often infeasible due to computational or financial constraints, particularly when relying on human feedback. When reinforcement learning must proceed with limited feedback -- only a fraction of samples get rewards labeled -- a fundamental question arises: which samples should be labeled"
   },
   {
    "chunk_id": 1433,
    "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
   },
   {
    "chunk_id": 1126,
    "text": "ion of samples get rewards labeled -- a fundamental question arises: which samples should be labeled to maximize policy performance? We formalize this problem of reward selection for reinforcement learning from limited feedback (RLLF), introducing a new problem formulation that facilitates the study of strategies for selecting impactful rewards. Two types of selection strategies are investigated: (i) heuristics that rely on reward-free information such as state visitation and partial value funct"
   },
   {
    "chunk_id": 225,
    "text": "with human judgments. Experimental results show that ParSeR consistently outperforms strong baselines, achieving the best results across multiple LLMs. Notably, compared to standard retrieval with GPT-4o, ParSeR achieves +37.91 higher F1 and +30.81 higher LF-Eval. Further analyses reveal that ParSeR efficiently delivers consistent performance across reasoning depths, with ablations confirming the effectiveness of ParSeR."
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 1127,
    "text": "(i) heuristics that rely on reward-free information such as state visitation and partial value functions, and (ii) strategies pre-trained using auxiliary evaluative feedback. We find that critical subsets of rewards are those that (1) guide the agent along optimal trajectories, and (2) support recovery toward near-optimal behavior after deviations. Effective selection methods yield near-optimal policies with significantly fewer reward labels than full supervision, establishing reward selection a"
   },
   {
    "chunk_id": 719,
    "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
   },
   {
    "chunk_id": 956,
    "text": "tions, the performance of a strong assistant (GPT-4o) drops from 74.6% to 57.4%, confirming that more realistic simulation environments lead to assistant struggles as they fail to cope with the nuances of users in multi-turn setups."
   }
  ],
  "jid": "IA43"
 },
 {
  "query": "在清单治理与判决统计的安排里，统计判决使用哪些检验/门槛、采用什么登记方式；而在按 C0 到 C3 逐级追加约束的契约阶梯中，某构念在 C3 达到哪一比例就会被判为 CONTRACT_FIXES_IT，从而不能再作靶子？",
  "gold_answer": "统计判决采用 McNemar、净≥2σ、三值，并做预注册；某构念在 C3 达到 0.95 及以上时判为 CONTRACT_FIXES_IT，不再作靶子。",
  "contexts": [
   {
    "chunk_id": 69,
    "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
   },
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 1104,
    "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
   },
   {
    "chunk_id": 60,
    "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
   },
   {
    "chunk_id": 281,
    "text": "PE estimates each model's unique position-bias distribution. It then redistributes the answer slot according to the inverse-bias distribution, thereby equalizing the lucky-rate, the probability of selecting the correct answer by chance. Furthermore, it prevents semantically similar distractors from being placed adjacent to the answer, thereby blocking near-miss guesses based on superficial proximity cues. Across multiple benchmark experiments, SCOPE consistently outperformed existing debiasing m"
   },
   {
    "chunk_id": 655,
    "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
   },
   {
    "chunk_id": 74,
    "text": "lysis confirms its robustness to unreliable retrieval and generalization across different scenarios, offering a scalable and cost-efficient solution for web-scale RAG applications."
   },
   {
    "chunk_id": 932,
    "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
   },
   {
    "chunk_id": 796,
    "text": "int types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on model behavior than system/user roles, suggesting that pretraining-derived social structures function as latent behavioral priors with potentially greater impact than post-training guardrails."
   },
   {
    "chunk_id": 1515,
    "text": "arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.34377\nJournal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 \nRelated DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800"
   }
  ],
  "jid": "IA44"
 },
 {
  "query": "构造需真实执行、不能手写中间参数的金标工具链时，若工具返回空结果，这类题如何处理；另外系统列出的学习器具体有哪五个？",
  "gold_answer": "空返回的题必须当场丢弃并计数，不能留在分母里。列出的五个学习器是 trade_learner、sina_learner、web_learner、ant_learner 和 bilibili_learner。",
  "contexts": [
   {
    "chunk_id": 1096,
    "text": "What Builds Effective In-Context Examples for Code Generation?"
   },
   {
    "chunk_id": 1044,
    "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
   },
   {
    "chunk_id": 443,
    "text": "WA-based label projection methods in MT-based XLT for token classification."
   },
   {
    "chunk_id": 1118,
    "text": "Multi-Phase Spacecraft Trajectory Optimization via Transformer-Based Reinforcement Learning"
   },
   {
    "chunk_id": 1133,
    "text": "only has to search over a reduced subset of the full space of policies, requiring less data than offline FT."
   },
   {
    "chunk_id": 518,
    "text": "uated through automatic metrics, LLM-based assessments, and human evaluations."
   },
   {
    "chunk_id": 1026,
    "text": "-art LLMs for synthesising this kind of code, given in-context examples. Evaluating in a simulated environment, we find that LLMs are capable of generating accurate `first order code' (instruction sequences), but have problems producing `higher-order code' (abstractions such as functions, or use of loops)."
   },
   {
    "chunk_id": 1172,
    "text": "bound in the episodic setting of $\\tilde{\\Omega}(S^2)$ showcasing the near-optimality of our algorithm with respect to the state space $S$."
   },
   {
    "chunk_id": 119,
    "text": "KeyB2+: Summary-Augmented Block Selection for Scalable Long-Document Reranking with LLMs"
   },
   {
    "chunk_id": 347,
    "text": "The underlying structures of self-attention: symmetry, directionality, and emergent dynamics in Transformer training"
   }
  ],
  "jid": "IA45"
 },
 {
  "query": "一次自动核验中，给损坏训练器做的自检应当出现哪种结果、实际又是什么结果；论文附录的行数订正里，32 与 27 多出的五条分别是什么、有没有因此删表行，整篇未被引用的读数变了吗？",
  "gold_answer": "自检要求必须 RED，实际也为 RED，同时退出码为 0、自测 PASS。多出的五条是 C54、C68、C69、C107、C108，均已在正文拿到标签；没有删除任何表行。量具读数未变，仍为 45/1/6/0，未被引用仍为 27，属于改论文而非改表。",
  "contexts": [
   {
    "chunk_id": 98,
    "text": "ictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Taken together, these findings reveal a systematic trade-off introduced by contrastive learning for retrievers: gains in semantic retrieval are paid for with losses in parametric factual knowledge......"
   },
   {
    "chunk_id": 1497,
    "text": "form similarity-guided contrastive learning, effectively addressing the false negative separation issue. Experimental results demonstrate that the proposed \\textbf{AECL} outperforms state-of-the-art methods. If the paper is accepted, we will open-source the code."
   },
   {
    "chunk_id": 352,
    "text": "This paper investigates the logical reasoning capabilities of large language models (LLMs). For a precisely defined yet tractable formulation, we choose the conceptually simple but technically complex task of constructing proofs in Boolean logic. A trained LLM receives as input a set of assumptions and a goal, and produces as output a proof that formally derives the goal from the assumptions. Incorrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarc"
   },
   {
    "chunk_id": 1080,
    "text": "35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors accepted the pipeline's text in all 196 sampled exact matches and 29 of 104 sampled mismatches, judging 42 errors substantive (51 by at least one).\nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.35459 [cs.CL] \n(or arXiv:2612.35459v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framewor"
   },
   {
    "chunk_id": 109,
    "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
   },
   {
    "chunk_id": 353,
    "text": "rrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarcity of real-world proofs. We propose an efficient, randomized procedure for synthesizing valid proofs and introduce Template Transformation, a data augmentation technique that enhances the model's ability to handle complex logical expressions. The central evaluation question is whether an LLM has indeed learned to reason. We propose tests to measure the reasoning ability of a black-box LLM. By the"
   },
   {
    "chunk_id": 376,
    "text": "An Extra RMSNorm is All You Need for Fine Tuning to 1.58 Bits"
   },
   {
    "chunk_id": 97,
    "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
   },
   {
    "chunk_id": 183,
    "text": "tasets. We perform our tests using several LLMs and manual annotation under different settings and demonstrate the constituency of both evaluations. Our results demonstrate that the Llama-3 70B Instruct model demonstrates the best results for summary evaluation, while GPT-4 is the best for answering comparative questions. All used data, code, and evaluation results are publicly available\\footnote{\\url{this https URL}}."
   },
   {
    "chunk_id": 283,
    "text": "Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework"
   }
  ],
  "jid": "IA46"
 },
 {
  "query": "工具调用题出现3条失败、DeepSeek选股首轮只有22%命中、评分器又出现0重叠时，怎样区分题面或金标错误、推理预算耗尽和格式归一化问题，各自怎么处理？",
  "gold_answer": "3条失败全是题面缺陷、零真错：v1的TSLA和0700.HK只写“某只股票”且题面未限定A股，调用query_market_data可由题面推出，修法是在全部tool_call题面写覆盖范围，不能只写进不调用的题面；v2中get_latest_policies(limit=10)与工具描述一致，两个工具都成立，应让tools接受两者并只钉limit=10。DeepSeek首轮22%不是老师弱，而是reasoning吃光300 token导致content为空，修预算后98%。评分器0重叠来自裸码与带后缀金标不匹配，归一化后31/50；新评分器须先用已知坏样本自证。",
  "contexts": [
   {
    "chunk_id": 235,
    "text": "provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning."
   },
   {
    "chunk_id": 247,
    "text": "anslation pipeline powered by DeepSeek and GPT-4o, achieving high translation fidelity with a median BLEU score of 60.19 as validated through back-translation. The benchmark includes 2,916 professionally annotated question-answering pairs across four tasks designed to evaluate nuanced table reasoning capabilities. Experiments on state-of-the-art LLMs reveal critical insights into cross-lingual generalization, demonstrating that synthetically generated, unannotated QA data can significantly boost"
   },
   {
    "chunk_id": 183,
    "text": "tasets. We perform our tests using several LLMs and manual annotation under different settings and demonstrate the constituency of both evaluations. Our results demonstrate that the Llama-3 70B Instruct model demonstrates the best results for summary evaluation, while GPT-4 is the best for answering comparative questions. All used data, code, and evaluation results are publicly available\\footnote{\\url{this https URL}}."
   },
   {
    "chunk_id": 381,
    "text": "In this paper, we introduce the Curse of Depth, a concept that highlights, explains, and addresses the recent observation in modern Large Language Models (LLMs) where nearly half of the layers are less effective than expected. We first confirm the wide existence of this phenomenon across the most popular families of LLMs such as Llama, Mistral, DeepSeek, and Qwen. Our analysis, theoretically and empirically, identifies that the underlying reason for the ineffectiveness of deep layers in LLMs is"
   },
   {
    "chunk_id": 753,
    "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
   },
   {
    "chunk_id": 234,
    "text": "aling: 1) Versus QA, LLMs are much less accurate in RQA for numerical answers, but slightly more accurate in RQA for textual answers; 2) LLMs often answer their own invalid questions from RQA accurately in QA, so RQA errors are not from knowledge gaps alone; 3) RQA errors correlate with question difficulty and inversely correlate with answer frequencies in the Dolma corpus; and 4) LLMs struggle to provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we"
   },
   {
    "chunk_id": 579,
    "text": "ummarization and 5 QA datasets. Extensive experiments show 3-4% ROUGE score improvement on summarization and substantial improvement of various metrics on QA. Code available at this https URL"
   },
   {
    "chunk_id": 1360,
    "text": "Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment"
   },
   {
    "chunk_id": 311,
    "text": "thin a self-sustaining architecture that autonomously generates, evaluates, and refines ethical scenarios without external supervision. Our empirical results on GPT-4-Turbo and DeepSeek suggest that MoCoP effectively captures longitudinal ethical behavior, revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001) and a near-zero association with response latency (correlation rEL approximately equal to 0). These findings dem"
   },
   {
    "chunk_id": 233,
    "text": "Question answering (QA), giving correct answers to questions, is a popular task, but we test reverse question answering (RQA): for an input answer, give a question with that answer. Past work tests QA and RQA separately, but we test them jointly, comparing their difficulty, aiding benchmark design, and checking reasoning consistency. We run 16 LLMs on QA and RQA with trivia questions/answers, revealing: 1) Versus QA, LLMs are much less accurate in RQA for numerical answers, but slightly more acc"
   }
  ],
  "jid": "IA47"
 },
 {
  "query": "在构造评估中，为什么题量、教师准确率和多数票参考会决定某些题轴提前饱和或免于可采纳门？与此同时，从清洗到评测的管线又设置了哪些与泄漏、序列长度、拒答比例和预注册有关的具体约束？",
  "gold_answer": "在 48 项且教师接近 0.97 时，0.97^48 = 0.23，约四分之一构造会在考虑任何学生之前饱和。保留下来的轴是单调用对单调用成本比较；它没有可采纳门，因为其参考不是教师多数票。管线方面，清洗只在 train 上做，设置两层泄漏隔离（strict quarantine / repair-audit 池），权重归一保留 raw，重算 self_check，检查 Call1 与 CoT/跨师一致，并按 pubDate/statDate/修订做 DB-PIT，missing 走 refusal，还保留负池与 manifest。语料层把 D1-schema 完整 memo JSON/字段块与 D1-CoT step_records（S1–S11 按 target_step 计 loss）分开，回放 10–15%，负样本/拒答至少 15–20%，并有 prompt+target+system≤seq 的硬闸、按桶丢弃和分布/多样性/独立组统计。评测层要求协议预注册、同题对盲测、规则金标加人评且双盲 κ≥0.6。",
  "contexts": [
   {
    "chunk_id": 908,
    "text": "study also moderates the relative impact of various time encoding on GCN performance."
   },
   {
    "chunk_id": 965,
    "text": "ems by allowing them to filter out irrelevant context and retain critical discourse information for more accurate response retrieval."
   },
   {
    "chunk_id": 843,
    "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
   },
   {
    "chunk_id": 609,
    "text": "For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy. However, it significantly increases the time and tokens needed to generate a response."
   },
   {
    "chunk_id": 848,
    "text": "ight-fold compared to structured CoT prompting. Our findings show that domain-aligned structured prompts not only improve performance and reduce inference costs but also yield more interpretable and expert-aligned reasoning traces."
   },
   {
    "chunk_id": 96,
    "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
   },
   {
    "chunk_id": 1434,
    "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
   },
   {
    "chunk_id": 97,
    "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
   },
   {
    "chunk_id": 1127,
    "text": "(i) heuristics that rely on reward-free information such as state visitation and partial value functions, and (ii) strategies pre-trained using auxiliary evaluative feedback. We find that critical subsets of rewards are those that (1) guide the agent along optimal trajectories, and (2) support recovery toward near-optimal behavior after deviations. Effective selection methods yield near-optimal policies with significantly fewer reward labels than full supervision, establishing reward selection a"
   },
   {
    "chunk_id": 98,
    "text": "ictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Taken together, these findings reveal a systematic trade-off introduced by contrastive learning for retrievers: gains in semantic retrieval are paid for with losses in parametric factual knowledge......"
   }
  ],
  "jid": "IA48"
 }
]
