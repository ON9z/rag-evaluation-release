# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "当新旧两期覆盖矩阵不能直接相减、其差异只代表测量仪器变化时，如果 14 个构念中有 8 个的教师单票期望已经恰好等于 1，为什么整把尺的胜出上限只有约 0.43，而且学生接近满分时最可能打平？",
>   "gold_answer": "两期矩阵之差是仪器差而非系统差，不能当成系统进步。那 8 个构念上学生最好也只能达到 1.0，因此 Δ′≤0 恒成立；整把尺的正向只能来自剩余 6 个，并被 8 个零值稀释，所以理论上界为 6/14≈0.43，学生接近满分时最可能得到平局。",
>   "contexts": [
>    {
>     "chunk_id": 753,
>     "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
>    },
>    {
>     "chunk_id": 412,
>     "text": "momentum, and gradient clipping affect rankings. The resulting picture is not a monolithic Adam-SGD separation: at a fixed token budget, SGD is inefficient compared to Adam when common batch size values are used; however, while Adam's performance is only marginally affected when reducing the batch size, well-tuned SGD quickly catches up in this regime, drastically shrinking the gap. Interestingly, SignSGD with momentum behaves similarly to Adam as the batch size varies. We revisit existing expla"
>    },
>    {
>     "chunk_id": 1094,
>     "text": "Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity"
>    },
>    {
>     "chunk_id": 1472,
>     "text": "so in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices."
>    },
>    {
>     "chunk_id": 387,
>     "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
>    },
>    {
>     "chunk_id": 739,
>     "text": "tem and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components"
>    },
>    {
>     "chunk_id": 100,
>     "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
>    },
>    {
>     "chunk_id": 187,
>     "text": "How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?"
>    },
>    {
>     "chunk_id": 245,
>     "text": "provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning."
>    },
>    {
>     "chunk_id": 382,
>     "text": "methods show that LS-attention reduces the validation perplexity to nearly 2/5 of that achieved by one method and reaches a similar perplexity as the other method using only 1/20 of the GPU hours. Additionally, our experiments demonstrate that LS-attention reduces inference latency by up to 36% compared to a state-of-the-art implementation of equivalent MHSA."
>    }
>   ],
>   "jid": "AA09"
>  },
>  {
>   "query": "在逐层logit lens诊断中，判断答案位于中层的阈值是什么？用manifest校验现有schema pilot时，为何出现系统提示不一致的报错，元数据写成了哪套旧提示？",
>   "gold_answer": "答案在L<20时若比随机token高≥0.5 nat，则判为中层计算；报manifest_system_mismatch是因manifest的system_prompt仍写RAW_SYSTEM旧代码提示，与raw语料里的系统提示不一致。",
>   "contexts": [
>    {
>     "chunk_id": 293,
>     "text": "Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework"
>    },
>    {
>     "chunk_id": 70,
>     "text": "listic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored and model-generated passages, emulating the \\textit{pointwise reranking phase}. The second phase involves conducting pairwise reading comprehension tests to simulate the \\textit{generation phase}. Contrary to previous findings indicating a self-preference in rating tasks, our results reveal no significant self-preferenc"
>    },
>    {
>     "chunk_id": 670,
>     "text": "ong CoT generation while maintaining accuracy through two key strategies: first, integrating reinforcement learning with a long-short adaptive group-wise reward strategy to assess prompt complexity and provide corresponding rewards; second, implementing a logit-based reasoning mode switching loss to optimize the model's initial token choice, thereby guiding the selection of the reasoning type. Evaluations on mathematical datasets demonstrate that our model can dynamically switch between long-cha"
>    },
>    {
>     "chunk_id": 372,
>     "text": "hrough extensive experiments on synthetic and language modeling tasks. Our results consistently show that attention-logit growth increases with sequence length, is mitigated by increasing the attention dimension, and is substantially reduced by explicitly modeling dense local dependencies. Furthermore, we show that this growth is driven by the density of local dependencies rather than by locality alone. More broadly, our findings suggest that explicitly modeling dense local dependencies constitu"
>    },
>    {
>     "chunk_id": 200,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    },
>    {
>     "chunk_id": 371,
>     "text": "ibutor to attention-logit explosion. We demonstrate that dense local dependency patterns yield an effectively high-rank attention structure, which the low-rank parameterization of self-attention can only approximate with increasingly large logits as the sequence length grows. This logit inflation ultimately leads to training instability under low-precision arithmetic. We support this explanation through extensive experiments on synthetic and language modeling tasks. Our results consistently show"
>    },
>    {
>     "chunk_id": 296,
>     "text": "d model on AttriData, which is the first general-purpose judge model capable of simultaneously generating score, misattribution, and feedback. Extensive experiments and analyses are conducted to confirm the effectiveness and robustness of our proposed method."
>    },
>    {
>     "chunk_id": 253,
>     "text": "verall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead."
>    },
>    {
>     "chunk_id": 369,
>     "text": "Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training"
>    },
>    {
>     "chunk_id": 1147,
>     "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
>    }
>   ],
>   "jid": "AA10"
>  },
>  {
>   "query": "部署推理时，工具调用结果必须显式带上什么信息，才能避免模型面对长列表时数不清；语义映射实验要判定超越，内部 held-out 与外部 v4 各需达到什么 strict 门槛，外部还要满足哪项统计条件？",
>   "gold_answer": "工具调用结果必须带显式 count/value；内部 held-out 的 strict 须≥70%，外部 v4 须≥114/240（超过老师 47.5%）且 McNemar 净翻正≥2σ。",
>   "contexts": [
>    {
>     "chunk_id": 1003,
>     "text": "ems by allowing them to filter out irrelevant context and retain critical discourse information for more accurate response retrieval."
>    },
>    {
>     "chunk_id": 1506,
>     "text": "at fine-tuning only those last layers is sufficient to reach similar embedding quality."
>    },
>    {
>     "chunk_id": 769,
>     "text": "Generative recommenders decode items as semantic IDs (SIDs) from interaction history, yet users often express immediate preferences in natural language, including negations and mixed requests like \"something lighthearted, no politics.\" Fine-tuning the recommender on such requests causes request misreading: in diagnostic probes, polarity accuracy on held-out negation idioms falls from 67.6% to 40.0%, and single-polarity controllers cannot express mixed constraints. We propose ReqSteer, which keep"
>    },
>    {
>     "chunk_id": 836,
>     "text": "in a training dataset, validating the final approach in a holdout set. This procedure offers a practical, systematic, and theory-driven method for optimizing LLM prompts in settings where alignment with expert judgment is critical."
>    },
>    {
>     "chunk_id": 1505,
>     "text": "hat on out-of-domain data, the quality of resulting embeddings is substantially below the supervised state-of-the-art models, but for in-domain data, self-supervised fine-tuning can produce high-quality text embeddings after very short fine-tuning. Finally, we show that representation quality increases towards the last transformer layers, which undergo the largest change during fine-tuning; and that fine-tuning only those last layers is sufficient to reach similar embedding quality."
>    },
>    {
>     "chunk_id": 1082,
>     "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
>    },
>    {
>     "chunk_id": 155,
>     "text": "entional listwise reranking uses the full text of candidate documents in the context window, limiting the number of candidates that can be considered. As a result, many relevant documents are excluded before reranking, which constrains overall retrieval performance. To address these challenges, we explore compact document representations based on semantic features such as categories, sections, and keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval"
>    },
>    {
>     "chunk_id": 1582,
>     "text": "stop at peak style performance. We experiment on held-out authors from a massive 14-body training set, as well as the STEB benchmark. Our results demonstrate leading authorship-task AUC on held-out authors (.943 against .877 for STAR) and content-conflict AUC (.863 against .742), 52.45 Operational STEB while maintaining competitive Definitional at 48.76."
>    },
>    {
>     "chunk_id": 1128,
>     "text": "e updates can be inspected, replayed, and locally patched with zero LLM calls inside the frozen predictor itself. Across ten AgentGym and BALROG interfaces, PatchWorld-BeliefExec achieves the highest code-based observation fidelity among evaluated methods at 0.795 held-out macro Token F1, outperforms model-free and single-program baselines in shared-instance live lookahead, and matches a multi-expert programmatic ensemble online. Comparing symbolic programs against surface lookup and selection-g"
>    },
>    {
>     "chunk_id": 1002,
>     "text": "is framework learns discourse tokens to capture relationships between utterances and their surrounding context, enabling a better understanding of long-term dependencies. Experiments on the Ubuntu Dialogue Corpus demonstrate significant enhancement in response selection, based on the improved automatic evaluation metric scores. The results highlight the potential of DCCA in improving dialogue systems by allowing them to filter out irrelevant context and retain critical discourse information for"
>    }
>   ],
>   "jid": "AA11"
>  },
>  {
>   "query": "策略扫描中选股比例被固定成多少，只测过哪两端而还有哪些分位或权重方案没扫；数据审核里老师批量照抄哪两个自报字段、出现多少条自报不实，使 i问财 fast 不能用作哪类训练数据？",
>   "gold_answer": "选股比例固定为 0.10，只测过 top/bottom 10%，遗漏了 top 5%、top 20%、市值权和逆波动率权。老师仍照抄 weights_sum:100、dates_after_cutoff:0，共出现 10 条 self_report_false；严格口径下 i问财 fast 不能作为 D1 SFT 训练数据。",
>   "contexts": [
>    {
>     "chunk_id": 454,
>     "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
>    },
>    {
>     "chunk_id": 389,
>     "text": "Predictable Scale: Part I -- Optimal Hyperparameter Scaling Law in Large Language Model Pretraining"
>    },
>    {
>     "chunk_id": 1393,
>     "text": "decisions based on market data and sentiment analysis. Evaluated on data from 2018 to 2024, after training on 2000-2017, the framework achieves a 26% annualized return and a Sharpe ratio of 1.2, outperforming equal-weighted and S&P 500 benchmarks. Key contributions include scalable cross-modal integration, a hierarchical RL structure for enhanced stability, and open-source reproducibility."
>    },
>    {
>     "chunk_id": 453,
>     "text": "raining datasets with a controlled proportions of contextually relevant examples. We demonstrate a strong association between training data sparsity and model performance confirming sparsity as a key bottleneck. Importantly, we reveal that improvements in one contextual phenomenon do no generalize to others. While we observe some cross-lingual transfer, it is not significantly higher between languages within the same sub-family. Finally, we propose and empirically evaluate two training strategie"
>    },
>    {
>     "chunk_id": 1104,
>     "text": "M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\\times and 1.14\\times throughput, respectively. Code: this https URL & Model: this https URL"
>    },
>    {
>     "chunk_id": 1391,
>     "text": "HARLF: Hierarchical Reinforcement Learning and Lightweight LLM-Driven Sentiment Integration for Financial Portfolio Optimization"
>    },
>    {
>     "chunk_id": 1492,
>     "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
>    },
>    {
>     "chunk_id": 183,
>     "text": "roach enhances both retrieval and OpenQA performance compared to baseline models, achieving results comparable to models fine-tuned with human-labeled data."
>    },
>    {
>     "chunk_id": 1169,
>     "text": "ion of samples get rewards labeled -- a fundamental question arises: which samples should be labeled to maximize policy performance? We formalize this problem of reward selection for reinforcement learning from limited feedback (RLLF), introducing a new problem formulation that facilitates the study of strategies for selecting impactful rewards. Two types of selection strategies are investigated: (i) heuristics that rely on reward-free information such as state visitation and partial value funct"
>    },
>    {
>     "chunk_id": 1173,
>     "text": "From a first-principles perspective, it may seem odd that the strongest results in foundation model fine-tuning (FT) are achieved via a relatively complex, two-stage training procedure. Specifically, one first trains a reward model (RM) on some dataset (e.g., human preferences) before using it to provide online feedback as part of a downstream reinforcement learning (RL) procedure, rather than directly optimizing the policy parameters on said dataset via offline maximum likelihood estimation. In"
>    }
>   ],
>   "jid": "AA12"
>  },
>  {
>   "query": "关于构念准入与师生比预算，哪些规则保持不变，双方必须满足哪些同预算条件？部署面改为复合面记账后，下一轮应以多少面作分母，旧的五数快照如何处理？",
>   "gold_answer": "准入规则 c ≥ 3 与判分口径保持不变，已落盘读数不需重打分；面级须达到 ≥6/8 构念准入才算一把尺，T1/T2 不计入分子。老师和学生必须同预算，包括 max_tokens、max_turns、temperature=0、同工具集，且老师的 n_required 与学生同式。部署面改为复合面后，下一轮以 T15=15 面为分母，2026-11-01 读数缺口为 10，并单列部署面；旧数字 12·3·0·10·11 原样保留为 2026-11-01 快照，不删不重算。",
>   "contexts": [
>    {
>     "chunk_id": 73,
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "chunk_id": 187,
>     "text": "How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?"
>    },
>    {
>     "chunk_id": 75,
>     "text": "iently extracting and organizing answer-relevant clues from large-scale documents while reducing LLM reasoning costs remains a challenge for RAG. Inspired by Occam's razor, we frame LLM-centric retrieval as a MinMax optimization: maximizing the extraction of potential clues and reranking them for well-organization, while minimizing reasoning costs by truncating to the smallest sufficient clues set. In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, cons"
>    },
>    {
>     "chunk_id": 902,
>     "text": "that the expressive power of KGFMs directly depends on the motifs that are used to learn the relation representations. We then observe that the most typical motifs used in the existing literature are binary, as the representations are learned based on how pairs of relations interact, which limits the model's expressiveness. As part of our study, we design more expressive KGFMs using richer motifs, which necessitate learning relation representations based on, e.g., how triples of relations intera"
>    },
>    {
>     "chunk_id": 845,
>     "text": "ly depend on context, producing reliable effects in forced-choice tasks but limited influence in open-ended generation or when additional context is present in the prompt."
>    },
>    {
>     "chunk_id": 881,
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "chunk_id": 822,
>     "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
>    },
>    {
>     "chunk_id": 841,
>     "text": "Linear Personality Probing and Steering in LLMs: A Big Five Study"
>    },
>    {
>     "chunk_id": 1049,
>     "text": "Towards Multi-Granularity Memory Association and Selection for Long-Term Conversational Agents"
>    },
>    {
>     "chunk_id": 411,
>     "text": "Adam is often observed to significantly outperform Stochastic Gradient Descent~(SGD) on Transformer-based language models, a phenomenon that has puzzled optimization researchers for years and for which several explanations have been proposed. In this work, we revisit this ``optimizer gap'' by training over 1000 Transformer language models and studying how batch size, training budget, model scale, momentum, and gradient clipping affect rankings. The resulting picture is not a monolithic Adam-SGD"
>    }
>   ],
>   "jid": "AA13"
>  },
>  {
>   "query": "工具调用题出现3条失败、DeepSeek选股首轮只有22%命中、评分器又出现0重叠时，怎样区分题面或金标错误、推理预算耗尽和格式归一化问题，各自怎么处理？",
>   "gold_answer": "3条失败全是题面缺陷、零真错：v1的TSLA和0700.HK只写“某只股票”且题面未限定A股，调用query_market_data可由题面推出，修法是在全部tool_call题面写覆盖范围，不能只写进不调用的题面；v2中get_latest_policies(limit=10)与工具描述一致，两个工具都成立，应让tools接受两者并只钉limit=10。DeepSeek首轮22%不是老师弱，而是reasoning吃光300 token导致content为空，修预算后98%。评分器0重叠来自裸码与带后缀金标不匹配，归一化后31/50；新评分器须先用已知坏样本自证。",
>   "contexts": [
>    {
>     "chunk_id": 245,
>     "text": "provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning."
>    },
>    {
>     "chunk_id": 257,
>     "text": "anslation pipeline powered by DeepSeek and GPT-4o, achieving high translation fidelity with a median BLEU score of 60.19 as validated through back-translation. The benchmark includes 2,916 professionally annotated question-answering pairs across four tasks designed to evaluate nuanced table reasoning capabilities. Experiments on state-of-the-art LLMs reveal critical insights into cross-lingual generalization, demonstrating that synthetically generated, unannotated QA data can significantly boost"
>    },
>    {
>     "chunk_id": 193,
>     "text": "tasets. We perform our tests using several LLMs and manual annotation under different settings and demonstrate the constituency of both evaluations. Our results demonstrate that the Llama-3 70B Instruct model demonstrates the best results for summary evaluation, while GPT-4 is the best for answering comparative questions. All used data, code, and evaluation results are publicly available\\footnote{\\url{this https URL}}."
>    },
>    {
>     "chunk_id": 406,
>     "text": "In this paper, we introduce the Curse of Depth, a concept that highlights, explains, and addresses the recent observation in modern Large Language Models (LLMs) where nearly half of the layers are less effective than expected. We first confirm the wide existence of this phenomenon across the most popular families of LLMs such as Llama, Mistral, DeepSeek, and Qwen. Our analysis, theoretically and empirically, identifies that the underlying reason for the ineffectiveness of deep layers in LLMs is"
>    },
>    {
>     "chunk_id": 787,
>     "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
>    },
>    {
>     "chunk_id": 244,
>     "text": "aling: 1) Versus QA, LLMs are much less accurate in RQA for numerical answers, but slightly more accurate in RQA for textual answers; 2) LLMs often answer their own invalid questions from RQA accurately in QA, so RQA errors are not from knowledge gaps alone; 3) RQA errors correlate with question difficulty and inversely correlate with answer frequencies in the Dolma corpus; and 4) LLMs struggle to provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we"
>    },
>    {
>     "chunk_id": 613,
>     "text": "ummarization and 5 QA datasets. Extensive experiments show 3-4% ROUGE score improvement on summarization and substantial improvement of various metrics on QA. Code available at this https URL"
>    },
>    {
>     "chunk_id": 1414,
>     "text": "Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment"
>    },
>    {
>     "chunk_id": 321,
>     "text": "thin a self-sustaining architecture that autonomously generates, evaluates, and refines ethical scenarios without external supervision. Our empirical results on GPT-4-Turbo and DeepSeek suggest that MoCoP effectively captures longitudinal ethical behavior, revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001) and a near-zero association with response latency (correlation rEL approximately equal to 0). These findings dem"
>    },
>    {
>     "chunk_id": 243,
>     "text": "Question answering (QA), giving correct answers to questions, is a popular task, but we test reverse question answering (RQA): for an input answer, give a question with that answer. Past work tests QA and RQA separately, but we test them jointly, comparing their difficulty, aiding benchmark design, and checking reasoning consistency. We run 16 LLMs on QA and RQA with trivia questions/answers, revealing: 1) Versus QA, LLMs are much less accurate in RQA for numerical answers, but slightly more acc"
>    }
>   ],
>   "jid": "AA14"
>  },
>  {
>   "query": "一个候选因子要满足“可归因”，需要满足什么增量与中性化后的条件？配套的功效/样本量脚本在本轮自测通过后，MDE 为 0.15 与 0.10 的评估对分别是多少，其中 0.15 含 20% 余量时又是多少？",
>   "gold_answer": "可归因要求它不能是别的因子的马甲，即组合增量要大于 0，且中性化后仍存活。功效/样本量脚本自测给出 MDE 0.15 时评估对为 84.8，含 20% 余量为 107；MDE 0.10 时为 193.8。",
>   "contexts": [
>    {
>     "chunk_id": 198,
>     "text": "ers accordingly. Experiments demonstrate that models considering conditions before answering improve answer accuracy by 11.75%, with an additional 7.15% gain when conditions are explicitly provided. These results highlight that apparent hallucinations may stem from inherent query ambiguity rather than model failure, and demonstrate the effectiveness of condition reasoning in QA, providing researchers with tools for rigorous evaluation."
>    },
>    {
>     "chunk_id": 970,
>     "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
>    },
>    {
>     "chunk_id": 230,
>     "text": "ce on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Furthermore, Ours outperforms other baselines by an average of 3.3, demonstrating its effectiveness."
>    },
>    {
>     "chunk_id": 382,
>     "text": "methods show that LS-attention reduces the validation perplexity to nearly 2/5 of that achieved by one method and reaches a similar perplexity as the other method using only 1/20 of the GPU hours. Additionally, our experiments demonstrate that LS-attention reduces inference latency by up to 36% compared to a state-of-the-art implementation of equivalent MHSA."
>    },
>    {
>     "chunk_id": 57,
>     "text": "ch mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their response accuracy and reduces the inference latency. Compared to the strongest selective retrieval baseline, SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%."
>    },
>    {
>     "chunk_id": 684,
>     "text": "d demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reasoning accuracy. On MATH500, R1-Compress achieves an accuracy of 92.4%, with only a 0.6% drop compared to the Long-CoT baseline, while reducing token usage by about 20%. Source code will be available at this https URL"
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 1560,
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
>    },
>    {
>     "chunk_id": 753,
>     "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
>    },
>    {
>     "chunk_id": 1393,
>     "text": "decisions based on market data and sentiment analysis. Evaluated on data from 2018 to 2024, after training on 2000-2017, the framework achieves a 26% annualized return and a Sharpe ratio of 1.2, outperforming equal-weighted and S&P 500 benchmarks. Key contributions include scalable cross-modal integration, a hierarchical RL structure for enhanced stability, and open-source reproducibility."
>    }
>   ],
>   "jid": "AA15"
>  },
>  {
>   "query": "在一个同时涉及模型接入和训练数据冻结的上线检查里，删掉模型 key 对应变量并重启后，接口与手动草稿工坊各是什么状态？另外 Freeze v1.3 应由哪个文件取代 v1.2，并包含哪些记录项？",
>   "gold_answer": "删除该变量并重启后，接口返回 503，手动草稿工坊不受影响。Freeze v1.3 由 `_v2_freeze_1_3.json` 取代 v1.2，包含 split_v2、D1、step_records、cot_raw、ds_clean/raw、eval prereg、pit map、contamination，以及 compliance hashes 和 stats snapshot。",
>   "contexts": [
>    {
>     "chunk_id": 445,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 441,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 493,
>     "text": "LangMark: A Multilingual Dataset for Automatic Post-Editing"
>    },
>    {
>     "chunk_id": 537,
>     "text": "ters their vector embeddings, generates a summary for each cluster that represents a key idea in the document, and constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas."
>    },
>    {
>     "chunk_id": 1048,
>     "text": "nsive dialogue histories. The code and datasets are publicly available at this https URL"
>    },
>    {
>     "chunk_id": 96,
>     "text": "f document expansion on both training and evaluation. Overall, our findings highlight both the promise and limitations of LLM-driven document expansion, positioning Tool-DE, along with the proposed Tool-Embed and Tool-Rank, as a foundation for future research in tool retrieval."
>    },
>    {
>     "chunk_id": 1060,
>     "text": "Towards No-Code Programming of Cobots: Experiments with Code Synthesis by Large Code Models for Conversational Programming"
>    },
>    {
>     "chunk_id": 1043,
>     "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
>    },
>    {
>     "chunk_id": 1132,
>     "text": "framework for data curation designed as a downstream stage of from-scratch synthesis pipelines. BridgeSQL introduces two core mechanisms: (1) Code-Driven Database Population, which transforms empty schemas into realistic, large-scale databases via LLM-generated code, and (2) Execution-Grounded Peer Review, which uses multi-model agreement over execution results to screen candidates and construct training targets. The resulting curated datasets naturally support both Supervised Fine-Tuning and Re"
>    }
>   ],
>   "jid": "AA16"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "AA01",
    "verdict": "not",
    "cited_chunk_ids": [739],
    "reason": "仅见师生排序泛词，未提覆盖矩阵、8/14上限或平局机制"
  },
  {
    "jid": "AA10",
    "verdict": "not",
    "cited_chunk_ids": [293, 369],
    "reason": "仅有答案诊断/attention-logit标题，未提中层阈值、manifest或RAW_SYSTEM"
  },
  {
    "jid": "AA11",
    "verdict": "not",
    "cited_chunk_ids": [769],
    "reason": "held-out仅泛提，未见count/value或70%/114/240/McNemar门槛"
  },
  {
    "jid": "AA12",
    "verdict": "not",
    "cited_chunk_ids": [1393],
    "reason": "仅泛金融选股，未提比例0.10、自报字段、10条不实或D1 SFT"
  },
  {
    "jid": "AA13",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无chunk提及构念准入、同预算条件、复合面分母或旧五数快照"
  },
  {
    "jid": "AA14",
    "verdict": "not",
    "cited_chunk_ids": [257, 406],
    "reason": "仅出现DeepSeek名称，未涉三条失败、22%/300token或0重叠归一化"
  },
  {
    "jid": "AA15",
    "verdict": "not",
    "cited_chunk_ids": [1393],
    "reason": "未提可归因增量/中性化，也无MDE 0.15/0.10与样本量数值"
  },
  {
    "jid": "AA16",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "未提删key重启503、草稿工坊或Freeze v1.3记录项"
  }
]
```
