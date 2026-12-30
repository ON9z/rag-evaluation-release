# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "准备以 seed 20261019、arm 为 `arms_L0_rat`、tag 为 `rat_r1` 运行之前，应预期原始明细落到哪里、相关目录是否已存在或会被静默跳过；同时读取上一交易日数据时，窗口覆盖或未覆盖该日对已武装状态和成交洁净判断分别怎样处理？",
>   "gold_answer": "应预期明细落到 `logs/tmp/_mc4/_raw/s20261019_rat_r1_arms_L0_rat/details_raw.jsonl`；`rat_r1` 与 `rat_v6` 目录尚未落盘，且 `_ruler_runs/*rat*` 和 `_raw/*rat*` 都不存在，所以不会被 `:94` 静默跳过，但尚未实跑，跑后以实际落盘为准。上一交易日由注入日历用 `is_trading_day` 回退求得，并读 `days[0][\"clean\"]`；窗口覆盖该日则按该日已武装处理成交，使用 `allow_live_fills`，与 21:10 gate 一致；窗口未覆盖，例如今天才武装，则该日成交仍算 unclean。",
>   "contexts": [
>    {
>     "chunk_id": 681,
>     "text": "R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search"
>    },
>    {
>     "chunk_id": 1460,
>     "text": "FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking"
>    },
>    {
>     "chunk_id": 179,
>     "text": "W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering"
>    },
>    {
>     "chunk_id": 1438,
>     "text": "Overview of the TREC 2025 Retrieval Augmented Generation (RAG) Track"
>    },
>    {
>     "chunk_id": 1470,
>     "text": "A range of approaches have been proposed for estimating the accuracy or robustness of the measured performance of IR methods. One is to use bootstrapping of test sets, which, as we confirm, provides an estimate of variation in performance. For IR methods that rely on a seed, such as those that involve machine learning, another approach is to use a random set of seeds to examine performance variation. Using three different IR tasks we have used such randomness to examine a range of traditional st"
>    },
>    {
>     "chunk_id": 1461,
>     "text": "The field of automated fact-checking increasingly depends on retrieving web-based evidence to determine the veracity of claims in real-world scenarios. A significant challenge in this process is not only retrieving relevant information, but also identifying evidence that can both support and refute complex claims. Traditional retrieval methods may return documents that directly address claims or lean toward supporting them, but often struggle with more complex claims requiring indirect reasoning"
>    },
>    {
>     "chunk_id": 826,
>     "text": "mplementation details and experimental results will be provided in future versions."
>    },
>    {
>     "chunk_id": 1463,
>     "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
>    },
>    {
>     "chunk_id": 36,
>     "text": "Zero-RAG: Towards Retrieval-Augmented Generation with Zero Redundant Knowledge"
>    },
>    {
>     "chunk_id": 1048,
>     "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
>    }
>   ],
>   "jid": "AA17"
>  },
>  {
>   "query": "在评估行业槽相关能力时，为什么必须区分“不同题面数”和“训练行数”，并且哪些组的结果才能支持泛化？无行业槽组和污染审计语料又提示了什么？",
>   "gold_answer": "因为 3 条指不同题面数，即 0045、0046、0047；训练行数却是 4，因为 norm_tax_0459 与 0045 逐字重复。所以预注册的“3 条”没过期，过期的只有“14→35”。泛化证据方面，A 组的名字逐字在训练里，不能当泛化证据；只有 B 组（名字从未出现在行业训练行）支持泛化；D 组是无行业槽，学生落后。实体数还要看 JSON 的 _entities，避免把同一实体的 N 种措辞当独立样本。v3 污染审计所用语料 magnet_corpus_v3_contract_20261026 含 102 个 (industry,sw) 槽对、280 条行业训练行。",
>   "contexts": [
>    {
>     "chunk_id": 881,
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "chunk_id": 541,
>     "text": "pelining. Experiments on multiple datasets belonging to different domains using ten state-of-the-art pre-trained models demonstrate that QA-prompting outperforms baseline and other state-of-the-art methods, achieving up to 29% improvement in ROUGE scores. This provides an effective and scalable solution for summarization and highlights the importance of domain-specific question selection for optimal performance."
>    },
>    {
>     "chunk_id": 258,
>     "text": "eralization, demonstrating that synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages. M3T-Bench establishes a new standard for multilingual table understanding, providing both a challenging evaluation platform and a scalable methodology for future research."
>    },
>    {
>     "chunk_id": 876,
>     "text": "Concept-Level Explainability for Auditing & Steering LLM Responses"
>    },
>    {
>     "chunk_id": 1565,
>     "text": "What Do Named Embedding Scores Measure? A Framework for Validating Their Interpretation in Psychological Measurement"
>    },
>    {
>     "chunk_id": 429,
>     "text": "Modern large language models excel in knowledge-intensive tasks, yet how transformers acquire (store) knowledge during pre-training and extract (retrieve) it during post-fine-tuning inference remains theoretically opaque. While prior theoretical work has begun to investigate these questions through the analysis of training dynamics, such studies are limited to single-layer, attention-only architectures. However, most existing studies suggest that MLPs are the most contributing components for sto"
>    },
>    {
>     "chunk_id": 454,
>     "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
>    },
>    {
>     "chunk_id": 1560,
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
>    },
>    {
>     "chunk_id": 1245,
>     "text": "contrastive learning, while cultural awareness depends on diverse data. Two-thirds of evaluation benchmarks use translation-based approaches prioritizing semantic consistency, though recent work incorporates culturally grounded content. We find discrepancies in cross-lingual capabilities and gaps between training objectives and evaluation goals."
>    },
>    {
>     "chunk_id": 453,
>     "text": "raining datasets with a controlled proportions of contextually relevant examples. We demonstrate a strong association between training data sparsity and model performance confirming sparsity as a key bottleneck. Importantly, we reveal that improvements in one contextual phenomenon do no generalize to others. While we observe some cross-lingual transfer, it is not significantly higher between languages within the same sub-family. Finally, we propose and empirically evaluate two training strategie"
>    }
>   ],
>   "jid": "AA18"
>  },
>  {
>   "query": "构造需真实执行、不能手写中间参数的金标工具链时，若工具返回空结果，这类题如何处理；另外系统列出的学习器具体有哪五个？",
>   "gold_answer": "空返回的题必须当场丢弃并计数，不能留在分母里。列出的五个学习器是 trade_learner、sina_learner、web_learner、ant_learner 和 bilibili_learner。",
>   "contexts": [
>    {
>     "chunk_id": 1139,
>     "text": "What Builds Effective In-Context Examples for Code Generation?"
>    },
>    {
>     "chunk_id": 1082,
>     "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
>    },
>    {
>     "chunk_id": 472,
>     "text": "WA-based label projection methods in MT-based XLT for token classification."
>    },
>    {
>     "chunk_id": 1161,
>     "text": "Multi-Phase Spacecraft Trajectory Optimization via Transformer-Based Reinforcement Learning"
>    },
>    {
>     "chunk_id": 1176,
>     "text": "only has to search over a reduced subset of the full space of policies, requiring less data than offline FT."
>    },
>    {
>     "chunk_id": 547,
>     "text": "uated through automatic metrics, LLM-based assessments, and human evaluations."
>    },
>    {
>     "chunk_id": 1064,
>     "text": "-art LLMs for synthesising this kind of code, given in-context examples. Evaluating in a simulated environment, we find that LLMs are capable of generating accurate `first order code' (instruction sequences), but have problems producing `higher-order code' (abstractions such as functions, or use of loops)."
>    },
>    {
>     "chunk_id": 1215,
>     "text": "bound in the episodic setting of $\\tilde{\\Omega}(S^2)$ showcasing the near-optimality of our algorithm with respect to the state space $S$."
>    },
>    {
>     "chunk_id": 357,
>     "text": "The underlying structures of self-attention: symmetry, directionality, and emergent dynamics in Transformer training"
>    },
>    {
>     "chunk_id": 127,
>     "text": "blishes KeyB2+ as a practical and effective solution for scalable long-document reranking with LLMs."
>    }
>   ],
>   "jid": "AA19"
>  },
>  {
>   "query": "这套编排器中的约束校验与反馈调度属于什么模块，模块名是什么？外部检索池复测出现了什么故障，并被升级为什么性质的问题？",
>   "gold_answer": "约束校验与反馈调度是确定性模块，对应constraints_adapter.py和feedback.py，并非额外LLM agent；检索池复测仍healthy=1/5且pool_collapsed，连Bing调用也dedup_kept为0，同一现象在两个时点重现，性质从一次性升为复发性。",
>   "contexts": [
>    {
>     "chunk_id": 1171,
>     "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
>    },
>    {
>     "chunk_id": 1003,
>     "text": "ems by allowing them to filter out irrelevant context and retain critical discourse information for more accurate response retrieval."
>    },
>    {
>     "chunk_id": 1205,
>     "text": "llows the same update rule as MPPI."
>    },
>    {
>     "chunk_id": 1324,
>     "text": "Vision-language models (VLMs), which process image and text inputs, are increasingly integrated into chat assistants and other consumer AI applications. Without proper safeguards, however, VLMs may give harmful advice (e.g. how to self-harm) or encourage unsafe behaviours (e.g. to consume drugs). Despite these clear hazards, little work so far has evaluated VLM safety and the novel risks created by multimodal inputs. To address this gap, we introduce MSTS, a Multimodal Safety Test Suite for VLMs"
>    },
>    {
>     "chunk_id": 876,
>     "text": "Concept-Level Explainability for Auditing & Steering LLM Responses"
>    },
>    {
>     "chunk_id": 1022,
>     "text": "Personalizing Student-Agent Interactions Using Log-Contextualized Retrieval Augmented Generation (RAG)"
>    },
>    {
>     "chunk_id": 76,
>     "text": ". In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor first uses answer-containing sentences as fine-tuning targets, aiming to extract sufficient potential clues; (2) The reranker is trained to prioritize effective clues based on real LLM feedback; (3) The truncator uses the truncated text containing the minimum sufficient clues for answering the question as fine-tuning t"
>    },
>    {
>     "chunk_id": 751,
>     "text": "re at each step, the model scores a large candidate pool without backpropagating through it, then samples the training negatives from that pool using importance resampling. The resulting loss is an importance-weighted approximation to the full softmax. We also propose rank-band, a resampling proposal that combines broad coverage of the pool with a small number of hard negatives. On two public e-commerce datasets, OTTO (1.86M items) and MegaMarket (1.66M items), pool-and-resample improves test Re"
>    },
>    {
>     "chunk_id": 749,
>     "text": "Sequential recommender systems use a user's interaction history, such as clicks, views or purchases, to predict what the user will interact with next. They are commonly trained with a softmax that scores the observed next item against every other item in the catalog. For large catalogs containing millions of items, computing this full softmax is very expensive, so these models are usually trained against a small sample of negative items, i.e., other catalog items that the model learns to rank be"
>    },
>    {
>     "chunk_id": 1270,
>     "text": "to exploit the rich interactions within each model's representation space. To address this, we introduce Guided Query Refinement (GQR), a novel test-time optimization method that refines a primary retriever's query embedding using guidance from a complementary retriever's scores. Through extensive experiments on visual document retrieval benchmarks, we demonstrate that GQR allows vision-centric models to match the performance of models with significantly larger representations, while being up t"
>    }
>   ],
>   "jid": "AA20"
>  },
>  {
>   "query": "计算中证1000成分市值分位时为何缺少可用成分表，数据库里只有哪类概念表？mom120与慢复合分的正交性用什么指标衡量，相关值多少？",
>   "gold_answer": "market_data.db全库没有指数成分股表，只有概念成分快照concept_member_snapshot，index_daily也无成分名单；mom120与slow用逐日rank相关衡量，值仅+0.0073，近乎正交。",
>   "contexts": [
>    {
>     "chunk_id": 73,
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "chunk_id": 941,
>     "text": "tance and their structural positions, the influence of semantic node types, and how graph metrics correspond to the influence of components within the explanations process."
>    },
>    {
>     "chunk_id": 253,
>     "text": "verall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead."
>    },
>    {
>     "chunk_id": 970,
>     "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
>    },
>    {
>     "chunk_id": 1560,
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
>    },
>    {
>     "chunk_id": 291,
>     "text": "PE estimates each model's unique position-bias distribution. It then redistributes the answer slot according to the inverse-bias distribution, thereby equalizing the lucky-rate, the probability of selecting the correct answer by chance. Furthermore, it prevents semantically similar distractors from being placed adjacent to the answer, thereby blocking near-miss guesses based on superficial proximity cues. Across multiple benchmark experiments, SCOPE consistently outperformed existing debiasing m"
>    },
>    {
>     "chunk_id": 1215,
>     "text": "bound in the episodic setting of $\\tilde{\\Omega}(S^2)$ showcasing the near-optimality of our algorithm with respect to the state space $S$."
>    },
>    {
>     "chunk_id": 414,
>     "text": "e study SignSGD as the simplest algorithm that exhibits the relevant batch-size dependence. Combining intuition from stochastic differential equations with nonconvex bounds, we isolate a simple mechanism directly affecting convergence rates: signed methods have a batch-dependent mean update, whereas unclipped SGD's drift is unchanged by batch size."
>    },
>    {
>     "chunk_id": 1492,
>     "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
>    },
>    {
>     "chunk_id": 374,
>     "text": "Learning In-context $\\pmb{n}$-grams with Transformers: Sub-$\\pmb{n}$-grams Are Near-stationary Points"
>    }
>   ],
>   "jid": "AA21"
>  },
>  {
>   "query": "一套交易研究流程既要核对执行侧剧本，也要决定研究信号能否并列。剧本里的日志文件名能否凭记忆写，实测真名与剧本路径差在哪里？两个 SUE 口径在原始分子和标准化后的秩相关分别是多少，按给定阈值能否并列？",
>   "gold_answer": "写进剧本的路径、命令和参数必须当场核一手：剧本所写 `_fcup_journal*.jsonl` 实际不存在，真名是 `_fcup_trade_journal.jsonl`。原始分子与标准化后的 Spearman 相关分别为 0.7493 和 0.7423；二者都未超过 0.9，也未低于 0.7，题干所述规则没有给出中间区间的直接处置，不能据“低于 0.7”判为可并列。",
>   "contexts": [
>    {
>     "chunk_id": 589,
>     "text": "hs and limitations of these models in processing various text types."
>    },
>    {
>     "chunk_id": 586,
>     "text": "Evaluating LLMs and Pre-trained Models for Text Summarization Across Diverse Datasets"
>    },
>    {
>     "chunk_id": 1560,
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
>    },
>    {
>     "chunk_id": 1450,
>     "text": "Variations in Relevance Judgments and the Shelf Life of Test Collections"
>    },
>    {
>     "chunk_id": 1094,
>     "text": "Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity"
>    },
>    {
>     "chunk_id": 150,
>     "text": "with remarkable efficiency. By applying cosine similarity between the query and document embeddings as a unified ranking function, the listwise ranking prompt, which is constructed from the original query and its candidate documents, serves as an enhanced query enriched with signals from the top-K documents, akin to pseudo-relevance feedback (PRF) in traditional retrieval models. This design preserves the efficiency and representational quality of the base embedding model while significantly imp"
>    },
>    {
>     "chunk_id": 161,
>     "text": "efficiency. By applying cosine similarity between the query and document embeddings as a unified ranking function, the listwise ranking prompt, which is constructed from the original query and its candidate documents, serves as an enhanced query enriched with signals from the top-K documents, akin to pseudo-relevance feedback (PRF) in traditional retrieval models. This design preserves the efficiency and representational quality of the base embedding model while significantly improving its rera"
>    },
>    {
>     "chunk_id": 643,
>     "text": "For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy. However, it significantly increases the time and tokens needed to generate a response."
>    },
>    {
>     "chunk_id": 1130,
>     "text": "BridgeSQL: Bridging the Synthesis-Execution Gap in Text-to-SQL with Execution-Grounded Data Curation"
>    },
>    {
>     "chunk_id": 822,
>     "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
>    }
>   ],
>   "jid": "AA22"
>  },
>  {
>   "query": "用 `--date` 重放改动前已部分跑过的历史日期时，步骤编号应如何查才不会错位，`preopen` 与 `decision` 的步数各变成多少；另外判断 WindowsApps 下的 `python.exe` 是否可用时，它的真身和版本是什么、该环境为何不是缺解释器而是缺什么库，Python311 环境里的 numpy 与 pandas 版本又是什么？",
>   "gold_answer": "重放改动前已部分跑过的历史日期，编号会像既往 append-only 历史日期一样错位，因此应按 agent 名查状态，不能写死 `step_no`；此次 `preopen` 由 8 步变 9 步，`decision` 由 5 步变 6 步。WindowsApps 下的 `python.exe` 实际指向 Python 3.14.6，不是桩解释器；该环境有 numpy 2.5.0 但没有 pandas，所以先前称它为桩不准确。Python311 环境则是 numpy 2.4.6、pandas 3.0.5。",
>   "contexts": [
>    {
>     "chunk_id": 173,
>     "text": "Rankify: A Comprehensive Python Toolkit for Retrieval, Re-Ranking, and Retrieval-Augmented Generation"
>    },
>    {
>     "chunk_id": 1188,
>     "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
>    },
>    {
>     "chunk_id": 1127,
>     "text": "ecision making. We introduce PatchWorld, a gradient-free framework that turns offline trajectories into standalone Python world models through contrastive transition mining, parser-gated synthesis, and counterexample-guided replay repair across strictly disjoint splits. Rather than predicting the next observation with a black-box neural model, PatchWorld induces symbolic belief-state programs whose updates can be inspected, replayed, and locally patched with zero LLM calls inside the frozen pred"
>    },
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 754,
>     "text": "JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval"
>    },
>    {
>     "chunk_id": 803,
>     "text": "longer at the median. That makes a lookup table a practical option for traffic where it meets the application's relevance target. We show how to test that choice on an existing index, using judged queries to determine where a cheaper encoder is good enough and timing the full request to see what it saves."
>    },
>    {
>     "chunk_id": 1012,
>     "text": ". We release the open-source framework and dataset at this https URL."
>    },
>    {
>     "chunk_id": 1118,
>     "text": "35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors accepted the pipeline's text in all 196 sampled exact matches and 29 of 104 sampled mismatches, judging 42 errors substantive (51 by at least one).\nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.35459 [cs.CL] \n(or arXiv:2612.35459v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framewor"
>    },
>    {
>     "chunk_id": 1080,
>     "text": "GPT-4.1 Sets the Standard in Automated Experiment Design Using Novel Python Libraries"
>    }
>   ],
>   "jid": "AA23"
>  },
>  {
>   "query": "在首次跑完老师四臂当天做判定时，若单跳对照未达到 0.95 且理由里出现“没执行”类问题，应先把原因归为什么并采取什么动作？同一轮若要排查创空间页 iframe 被拒，网关默认的嵌入限制是什么，Docker bundle 又放宽允许哪些域名来源？",
>   "gold_answer": "单跳不成立意味着装置或量具出了问题，应先停止判老师，修复执行与回喂；本轮全部读动作作废。iframe 被拒是网关默认 CSP 的 `frame-ancestors 'none'` 禁止嵌入；Docker bundle 放宽为允许 self、modelscope.cn 及其子域、modelscope.ai 及其子域。",
>   "contexts": [
>    {
>     "chunk_id": 1493,
>     "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
>    },
>    {
>     "chunk_id": 1565,
>     "text": "What Do Named Embedding Scores Measure? A Framework for Validating Their Interpretation in Psychological Measurement"
>    },
>    {
>     "chunk_id": 395,
>     "text": "An Extra RMSNorm is All You Need for Fine Tuning to 1.58 Bits"
>    },
>    {
>     "chunk_id": 803,
>     "text": "longer at the median. That makes a lookup table a practical option for traffic where it meets the application's relevance target. We show how to test that choice on an existing index, using judged queries to determine where a cheaper encoder is good enough and timing the full request to see what it saves."
>    },
>    {
>     "chunk_id": 799,
>     "text": "oint, IntuRec efficiently explores the preference space along more accurate reasoning trajectories. Extensive experiments on multiple real-world datasets demonstrate that IntuRec consistently outperforms state-of-the-art baselines. We release our code at this https URL."
>    },
>    {
>     "chunk_id": 1043,
>     "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
>    },
>    {
>     "chunk_id": 1104,
>     "text": "M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\\times and 1.14\\times throughput, respectively. Code: this https URL & Model: this https URL"
>    },
>    {
>     "chunk_id": 1188,
>     "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
>    },
>    {
>     "chunk_id": 1463,
>     "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
>    },
>    {
>     "chunk_id": 836,
>     "text": "in a training dataset, validating the final approach in a holdout set. This procedure offers a practical, systematic, and theory-driven method for optimizing LLM prompts in settings where alignment with expert judgment is critical."
>    }
>   ],
>   "jid": "AA24"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"AA17","verdict":"not","cited_chunk_ids":[],"reason":"上下文均为无关论文摘要，未涉及路径、目录状态或交易日处理。"},
  {"jid":"AA18","verdict":"not","cited_chunk_ids":[],"reason":"无行业槽评估、去重、泛化分组或污染审计相关信息。"},
  {"jid":"AA19","verdict":"not","cited_chunk_ids":[],"reason":"未涉及金标工具链空返回处理或五个学习器名称。"},
  {"jid":"AA20","verdict":"not","cited_chunk_ids":[],"reason":"未涉及编排器模块、检索池复测或故障升级。"},
  {"jid":"AA21","verdict":"not","cited_chunk_ids":[],"reason":"未涉及中证1000成分表、概念表或mom120相关性。"},
  {"jid":"AA22","verdict":"not","cited_chunk_ids":[],"reason":"未涉及交易日志真名、SUE秩相关或并列阈值。"},
  {"jid":"AA23","verdict":"not","cited_chunk_ids":[],"reason":"未涉及日期重放步数、Python路径或numpy/pandas版本。"},
  {"jid":"AA24","verdict":"not","cited_chunk_ids":[],"reason":"未涉及单跳对照处置、CSP嵌入限制或Docker域名。"}
]
```
