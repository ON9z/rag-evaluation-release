# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "当净改善 net=b−c、且 b≤16 时，要使 net≥16 在操作上意味着干净契约面必须 16/16 全修好，同时说明此时 p 门为何恒真；这些口径的关闭是否代表可以立即启动训练，还受什么条件阻挡？",
>   "gold_answer": "net≥16 等价于 c=0 且 b=16，即契约面必须 16/16 全修好；此时 p=P(Bin(16,.5)≥16)=1/65536≈1.526e-05<0.05，恒真，所以两门中 p 门冗余。关闭口径不等于启动训练，启动仍被单卡和四臂链挡着。",
>   "contexts": [
>    {
>     "chunk_id": 73,
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 1565,
>     "text": "What Do Named Embedding Scores Measure? A Framework for Validating Their Interpretation in Psychological Measurement"
>    },
>    {
>     "chunk_id": 689,
>     "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
>    },
>    {
>     "chunk_id": 236,
>     "text": "effectiveness of ParSeR."
>    },
>    {
>     "chunk_id": 1574,
>     "text": "arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.34377\nJournal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 \nRelated DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800"
>    },
>    {
>     "chunk_id": 1157,
>     "text": "The Best of N Worlds: Aligning Reinforcement Learning with Best-of-N Sampling via max@k Optimisation"
>    },
>    {
>     "chunk_id": 1124,
>     "text": "ficient and reliable program synthesis framework."
>    },
>    {
>     "chunk_id": 113,
>     "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
>    },
>    {
>     "chunk_id": 1391,
>     "text": "HARLF: Hierarchical Reinforcement Learning and Lightweight LLM-Driven Sentiment Integration for Financial Portfolio Optimization"
>    }
>   ],
>   "jid": "AA33"
>  },
>  {
>   "query": "检验段尚不足 60 日时运行预注册验收脚本会发生什么，是否给出统计量；另外面对仓库中 D2 的两套编号，该表按哪一套解释、只把哪个面标为 `PENDING-D2`，若按另一套又涉及哪个面且它当前为何不是由 D2 造成？",
>   "gold_answer": "检验段不足 60 日时，脚本返回 `rc=3`，打印“未判定”，并说明本次运行不产生任何数、检验段保持干净，然后退出，连一个统计量都不给。仓库中的 D2 按训练臂 `D0/D1/D2/D3…` 这套理解，只把 `蒸馏` 标为 `PENDING-D2`；若按马拉松已知坏行那套，则 `评测/课程` 也要标，但它目前是缺数据的 `RUNTIME-BLOCKED`，不是 D2 引起。",
>   "contexts": [
>    {
>     "chunk_id": 418,
>     "text": "DEPT: Decoupled Embeddings for Pre-training Language Models"
>    },
>    {
>     "chunk_id": 1118,
>     "text": "35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors accepted the pipeline's text in all 196 sampled exact matches and 29 of 104 sampled mismatches, judging 42 errors substantive (51 by at least one).\nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.35459 [cs.CL] \n(or arXiv:2612.35459v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framewor"
>    },
>    {
>     "chunk_id": 1119,
>     "text": ".48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website."
>    },
>    {
>     "chunk_id": 1267,
>     "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
>    },
>    {
>     "chunk_id": 200,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 822,
>     "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
>    },
>    {
>     "chunk_id": 980,
>     "text": "s and generate timely responses that align with those intervals. Experimental results show that Timer outperforms prompting-based LLMs and other fine-tuned baselines in both turn-level and dialogue-level evaluations. We publicly release our data, model, and code."
>    },
>    {
>     "chunk_id": 113,
>     "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
>    },
>    {
>     "chunk_id": 1492,
>     "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
>    }
>   ],
>   "jid": "AA34"
>  },
>  {
>   "query": "主样本外只有 45 个月（不足 60 个月）这一限制，与检验段不足 60 日时三支命令全部返回 rc=3、零统计量如何分别处理？同时说明 mom250 的 IC t 和净 10 读数，以及 mom120 与另外两支的置换 p 差异。",
>   "gold_answer": "主样本外 45 个月不足 60，改用 69 个月滚动前推替代但更差；检验段不足 60 日时 slowband、mom120、mom250 三支全部 rc=3、零统计量，保持检验段干净。mom250 的 IC t 为 +4.02、净 10 为 +8.12%，三段全正且无 2020–23 负段；mom120 是三者中唯一过置换闸的，p=0.0005，而 slow 与 mom250 的置换 p 分别为 0.0370、0.0255，说明 IC t 不等于置换 p。",
>   "contexts": [
>    {
>     "chunk_id": 167,
>     "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
>    },
>    {
>     "chunk_id": 246,
>     "text": "Evaluating Long-Term Memory for Long-Context Question Answering"
>    },
>    {
>     "chunk_id": 116,
>     "text": "ion over the top-k blocks and produces a bounded residual correction to block scores. TIR introduces only a small number of parameters and operates on top-k blocks, keeping query-time overhead low. Experiments on long-document reranking benchmarks (TREC DL and MLDR-zh) show that block representations substantially improve over single-vector encoders, and TIR provides consistent additional gains over strong long-document reranking baselines while maintaining practical reranking latency. For examp"
>    },
>    {
>     "chunk_id": 200,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "chunk_id": 1047,
>     "text": "n overall score of 67.0\\%, establishing a new state-of-the-art performance for open-source models and outperforming a 14B baseline by 10.2\\%. Ablation studies show temporal consistency and evidence grounding rewards jointly contribute to a 15.0\\% performance gain. Moreover, Memory-T1 maintains robustness up to 128k tokens, where baseline models collapse, proving effectiveness against noise in extensive dialogue histories. The code and datasets are publicly available at this https URL"
>    },
>    {
>     "chunk_id": 117,
>     "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
>    },
>    {
>     "chunk_id": 740,
>     "text": "available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components reduces long-tail NDCG@10 by 11.3% on Beauty and 5.4% on Toys. On both datasets, the remaining components alone outperform the leading 128 on rare targets. Across three Amazon categories, combining student and teacher scores improves NDCG@10 by 71.6% to 89.5% over the strongest baseline in each category. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher s"
>    },
>    {
>     "chunk_id": 1482,
>     "text": "The LongEval lab focuses on the evaluation of information retrieval systems over time. Two datasets are provided that capture evolving search scenarios with changing documents, queries, and relevance assessments. Systems are assessed from a temporal perspective-that is, evaluating retrieval effectiveness as the data they operate on changes. In its third edition, LongEval featured two retrieval tasks: one in the area of ad-hoc web retrieval, and another focusing on scientific article retrieval. W"
>    },
>    {
>     "chunk_id": 786,
>     "text": "nd exceeded the fraction of visits retained in every case. Median fractions relative to exhaustive search were 15.85% for visits, 34.36% for the bound and 81.90% and 92.20% for observed peaks under random placement and balanced clustering, respectively. Both peaks strictly exceeded the bound in all 45 cases where every query skipped at least one block. At equal total visits, clustering retained more reference identifiers in every case and left a higher peak in 61. Workload concentration does not"
>    },
>    {
>     "chunk_id": 157,
>     "text": "of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly improves reranking performance across different LLM backbones, increasing nDCG@10 from 32.0 to 39.7. Overall, these results highlight the value of information extraction for reranking in scientific retrieval."
>    }
>   ],
>   "jid": "AA35"
>  },
>  {
>   "query": "当Q3d被标为无法计算时，为什么最终闭行判断不受计划中两处相反口径影响？研究对流程贡献与Alpha贡献分别下了什么结论？",
>   "gold_answer": "因为另有硬门把Q3d=not_computable单列为不许闭行条件，所以两处口径冲突不影响最终不可闭；研究结论是流程贡献成立、Alpha贡献不成立。",
>   "contexts": [
>    {
>     "chunk_id": 73,
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "chunk_id": 1570,
>     "text": "oices, and performance on another bank remains untested."
>    },
>    {
>     "chunk_id": 296,
>     "text": "d model on AttriData, which is the first general-purpose judge model capable of simultaneously generating score, misattribution, and feedback. Extensive experiments and analyses are conducted to confirm the effectiveness and robustness of our proposed method."
>    },
>    {
>     "chunk_id": 822,
>     "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
>    },
>    {
>     "chunk_id": 1559,
>     "text": "this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced, which measures the average cosine similarity of an instance to any other instance within a representative data set. We show this measure can be accurately estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we fin"
>    },
>    {
>     "chunk_id": 1082,
>     "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
>    },
>    {
>     "chunk_id": 1079,
>     "text": "ing these findings together, we aim to clarify what these systems share as a generative paradigm. We close with a brief outlook on how this paradigm might support interactive worlds that evolve during use and physical workflows that adapt to new observations."
>    },
>    {
>     "chunk_id": 630,
>     "text": "Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information"
>    },
>    {
>     "chunk_id": 200,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "chunk_id": 1565,
>     "text": "What Do Named Embedding Scores Measure? A Framework for Validating Their Interpretation in Psychological Measurement"
>    }
>   ],
>   "jid": "AA36"
>  },
>  {
>   "query": "公告数据里带公告语义的时间字段在库中长度是多少、是否逐行与公告日期一致，所谓原样入库说明它以上游什么形态出现；题面口径修订又要求补写哪三类信息，且哪句写进后让同族题准确率从 0.84 升到 1.00？",
>   "gold_answer": "该字段是 publish_time，库内 3,109/3,109 条长度均为 10，并与 ann_date 逐行相同；它以未归一形态入库，说明这就是上游本来的形态。修订要求把运算顺序、基数和月份折算写进题面；写明“每一步以上一步为基数”后，同族题准确率从 0.84 升到 1.00，k=2 到 8 全绿。",
>   "contexts": [
>    {
>     "chunk_id": 410,
>     "text": "Is your batch size the problem? Revisiting the Adam-SGD gap in language modeling"
>    },
>    {
>     "chunk_id": 1492,
>     "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
>    },
>    {
>     "chunk_id": 1118,
>     "text": "35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors accepted the pipeline's text in all 196 sampled exact matches and 29 of 104 sampled mismatches, judging 42 errors substantive (51 by at least one).\nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.35459 [cs.CL] \n(or arXiv:2612.35459v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framewor"
>    },
>    {
>     "chunk_id": 980,
>     "text": "s and generate timely responses that align with those intervals. Experimental results show that Timer outperforms prompting-based LLMs and other fine-tuned baselines in both turn-level and dialogue-level evaluations. We publicly release our data, model, and code."
>    },
>    {
>     "chunk_id": 1104,
>     "text": "M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\\times and 1.14\\times throughput, respectively. Code: this https URL & Model: this https URL"
>    },
>    {
>     "chunk_id": 1505,
>     "text": "hat on out-of-domain data, the quality of resulting embeddings is substantially below the supervised state-of-the-art models, but for in-domain data, self-supervised fine-tuning can produce high-quality text embeddings after very short fine-tuning. Finally, we show that representation quality increases towards the last transformer layers, which undergo the largest change during fine-tuning; and that fine-tuning only those last layers is sufficient to reach similar embedding quality."
>    },
>    {
>     "chunk_id": 127,
>     "text": "blishes KeyB2+ as a practical and effective solution for scalable long-document reranking with LLMs."
>    },
>    {
>     "chunk_id": 114,
>     "text": "Dense encoders and LLM-based rerankers struggle with long documents: single-vector representations dilute fine-grained relevance, while cross-encoders are often too expensive for practical reranking. We present an efficient long-document reranking framework based on block-level embeddings. Each document is segmented into short blocks and encoded into block embeddings that can be precomputed offline. Given a query, we encode it once and score each candidate document by aggregating top-k query-blo"
>    },
>    {
>     "chunk_id": 145,
>     "text": "pecifically, we introduce two novel techniques, \\emph{logic alignment} and \\emph{connective constraint}, to rerank candidate documents, thereby enhancing retrieval relevance.\nFurthermore, we construct a new dataset \\textbf{NegConstraint} including negative-constraint queries to evaluate our NS-IR's performance on such complex IR scenarios.\nOur extensive experiments demonstrate that NS-IR not only achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, bu"
>    },
>    {
>     "chunk_id": 1475,
>     "text": "data diverge temporally from training data, LongEval seeks to advance the understanding of temporal dynamics in IR systems. The 2025 edition aims to engage the IR and NLP communities in addressing the development of adaptive models that can maintain retrieval quality over time in the domains of web search and scientific retrieval."
>    }
>   ],
>   "jid": "AA37"
>  },
>  {
>   "query": "八个因子只使用当月及之前的信息、以次月收益为标签时，每月横截面如何处理？另外，在 v5 预注册实验中，老师跑完后的准确率仍高于多少，结果会被直接判作废且不得再解释成学生不够强？",
>   "gold_answer": "每月横截面做 1%/99% winsor 处理并做 z 标准化；同时所有因子仅用当月及以前信息，next_ret 是次月收益。若 v5 跑完后老师准确率仍高于 0.99，就判为 VOID，且不得再解释成学生不够强。",
>   "contexts": [
>    {
>     "chunk_id": 741,
>     "text": "gory. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets. This explains why the student achieves the highest NDCG while the combined model achieves the highest recall. Code is available at this https URL."
>    },
>    {
>     "chunk_id": 1171,
>     "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
>    },
>    {
>     "chunk_id": 1168,
>     "text": "The ability of reinforcement learning algorithms to learn effective policies is determined by the rewards available during training. However, for practical problems, obtaining large quantities of reward labels is often infeasible due to computational or financial constraints, particularly when relying on human feedback. When reinforcement learning must proceed with limited feedback -- only a fraction of samples get rewards labeled -- a fundamental question arises: which samples should be labeled"
>    },
>    {
>     "chunk_id": 1492,
>     "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
>    },
>    {
>     "chunk_id": 1169,
>     "text": "ion of samples get rewards labeled -- a fundamental question arises: which samples should be labeled to maximize policy performance? We formalize this problem of reward selection for reinforcement learning from limited feedback (RLLF), introducing a new problem formulation that facilitates the study of strategies for selecting impactful rewards. Two types of selection strategies are investigated: (i) heuristics that rely on reward-free information such as state visitation and partial value funct"
>    },
>    {
>     "chunk_id": 235,
>     "text": "with human judgments. Experimental results show that ParSeR consistently outperforms strong baselines, achieving the best results across multiple LLMs. Notably, compared to standard retrieval with GPT-4o, ParSeR achieves +37.91 higher F1 and +30.81 higher LF-Eval. Further analyses reveal that ParSeR efficiently delivers consistent performance across reasoning depths, with ablations confirming the effectiveness of ParSeR."
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 1170,
>     "text": "(i) heuristics that rely on reward-free information such as state visitation and partial value functions, and (ii) strategies pre-trained using auxiliary evaluative feedback. We find that critical subsets of rewards are those that (1) guide the agent along optimal trajectories, and (2) support recovery toward near-optimal behavior after deviations. Effective selection methods yield near-optimal policies with significantly fewer reward labels than full supervision, establishing reward selection a"
>    },
>    {
>     "chunk_id": 753,
>     "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
>    },
>    {
>     "chunk_id": 994,
>     "text": "tions, the performance of a strong assistant (GPT-4o) drops from 74.6% to 57.4%, confirming that more realistic simulation environments lead to assistant struggles as they fail to cope with the nuances of users in multi-turn setups."
>    }
>   ],
>   "jid": "AA38"
>  },
>  {
>   "query": "WorkBuddy 的 v2d 允许调用 data_fund_flow，但结果只作丢弃处理，不得用于评分、结论或阻塞冲突，且 10 条候选未人工签字前不得训练。若某候选据此声称能带来稳健收益或低回撤，按铁律应先把它视为什么，只有哪两类来源才可例外判为结构性？",
>   "gold_answer": "应先默认视作 regime 顺风，直到证明它是结构性的。可判为结构性的只有国债负相关（债券避险是制度性的）和现金 0 回撤（定义性的）。",
>   "contexts": [
>    {
>     "chunk_id": 441,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 445,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 420,
>     "text": "communication-efficient pre-training framework, DEPT. Our method decouples embeddings from the transformer body while simultaneously training the latter on multiple data sources without requiring a shared vocabulary. DEPT can: (1) train robustly and effectively under significant data heterogeneity, (2) minimize token embedding parameters to only what the data source vocabulary requires, while cutting communication costs in direct proportion to both the communication frequency and the reduction"
>    },
>    {
>     "chunk_id": 1106,
>     "text": "Program synthesis methods, whether formal or neural-based, lack fine-grained control and flexible modularity, which limits their adaptation to complex software development. These limitations stem from rigid Domain-Specific Language (DSL) frameworks and neural network incorrect predictions. To this end, we propose the Chain of Logic (CoL), which organizes the synthesis process into an activity flow and provides heuristic control to guide the process. Furthermore, by integrating neural networks wi"
>    },
>    {
>     "chunk_id": 1343,
>     "text": "ared three state-of-the-art methods: Latent Dirichlet Allocation (LDA), Top2Vec, and BERTopic. Our findings reveal that LDA with 20 topics produces the most interpretable results for human users and demonstrates higher robustness in topic assignments when the number of topics varies, while Top2Vec shows superior classification performance. Second, we establish a novel quantitative framework linking document sentiment to fund performance, transforming qualitative information traditionally requiri"
>    },
>    {
>     "chunk_id": 459,
>     "text": "Compensating for Data with Reasoning: Low-Resource Machine Translation with LLMs"
>    },
>    {
>     "chunk_id": 68,
>     "text": "LLMs are Biased Evaluators But Not Biased for Retrieval Augmented Generation"
>    },
>    {
>     "chunk_id": 1188,
>     "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
>    },
>    {
>     "chunk_id": 1341,
>     "text": "Unveiling Hedge Funds: Topic Modeling and Sentiment Correlation with Fund Performance"
>    },
>    {
>     "chunk_id": 163,
>     "text": "e on the MTEB benchmark. Our findings indicate that a single embedding model can effectively unify retrieval and reranking, offering both computational efficiency and competitive ranking accuracy."
>    }
>   ],
>   "jid": "AA39"
>  },
>  {
>   "query": "当聚合时采用的单位与判据所依据的单位不一致时，报告只能给出什么、还必须并列哪两个分母？在补跑四项此前已声明却未执行的稳健性对照后，原判决和新增的口径缺陷分别是什么？",
>   "gold_answer": "A：只能输出候选集而非计数，并同时给题面 n 与事实 n。B：冻结判决“不足”维持，新增口径缺陷 D-6。",
>   "contexts": [
>    {
>     "chunk_id": 73,
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "chunk_id": 88,
>     "text": "Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation"
>    },
>    {
>     "chunk_id": 388,
>     "text": "proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a clear tradeoff against dense monolithic training in final perplexity."
>    },
>    {
>     "chunk_id": 78,
>     "text": "lysis confirms its robustness to unreliable retrieval and generalization across different scenarios, offering a scalable and cost-efficient solution for web-scale RAG applications."
>    },
>    {
>     "chunk_id": 1486,
>     "text": "ting similarity scores on aggregated embeddings, we maintain individual token and entity representations throughout the ranking process, performing aggregation only at the final scoring stage - an approach we call \"late aggregation.\" We first transform these fine-grained representations through learned attention patterns, then apply carefully chosen mathematical operations for precise matches. Experiments across five standard benchmarks show that QDER achieves significant performance gains, with"
>    },
>    {
>     "chunk_id": 600,
>     "text": "Progress Ratio Embeddings: An Impatience Signal for Robust Length Control in Neural Text Generation"
>    },
>    {
>     "chunk_id": 187,
>     "text": "How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?"
>    },
>    {
>     "chunk_id": 1559,
>     "text": "this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced, which measures the average cosine similarity of an instance to any other instance within a representative data set. We show this measure can be accurately estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we fin"
>    },
>    {
>     "chunk_id": 1100,
>     "text": "Into the Continuum: Efficient Semi-Continuous Diffusion LLMs"
>    },
>    {
>     "chunk_id": 164,
>     "text": "Single-Turn LLM Reformulation Powered Multi-Stage Hybrid Re-Ranking for Tip-of-the-Tongue Known-Item Retrieval"
>    }
>   ],
>   "jid": "AA40"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"AA33","verdict":"not","cited_chunk_ids":[],"reason":"上下文均为无关检索/LLM摘要，未支持契约面、p门或训练阻塞条件。"},
  {"jid":"AA34","verdict":"not","cited_chunk_ids":[],"reason":"无任何片段涉及预注册验收脚本、rc=3、D2编号或PENDING-D2。"},
  {"jid":"AA35","verdict":"not","cited_chunk_ids":[],"reason":"上下文未涉及45个月样本、mom250读数、置换p或rc=3。"},
  {"jid":"AA36","verdict":"not","cited_chunk_ids":[],"reason":"无片段提及Q3d、闭行硬门、流程贡献或Alpha贡献。"},
  {"jid":"AA37","verdict":"not","cited_chunk_ids":[],"reason":"无publish_time、3109条、题面修订或0.84升至1.00信息。"},
  {"jid":"AA38","verdict":"not","cited_chunk_ids":[],"reason":"无八个因子、winsor/z标准化或v5老师准确率0.99阈值。"},
  {"jid":"AA39","verdict":"not","cited_chunk_ids":[],"reason":"无WorkBuddy、data_fund_flow、regime顺风或例外面信息。"},
  {"jid":"AA40","verdict":"not","cited_chunk_ids":[],"reason":"无聚合单位、两个分母、冻结判决或D-6口径缺陷信息。"}
]
```
