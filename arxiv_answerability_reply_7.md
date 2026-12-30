# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "候选信号即使满足条件被提名回主书，为什么也不能直接上线，而要怎样重新验证？另外，哪个自测脚本 4/4 通过却只检验标签、不检验产生 p 值的统计量？",
>   "gold_answer": "提拔比十道闸门更严，全部满足后才提名回主书，而且必须再跑一遍十道闸门；晋升等于重新回测，不是直接上线。该脚本是 `version_face_reading.py`，其 4/4 自测只咬标签不咬数，因为每个用例直接把 p 当字面量喂给 judge，产生 p 的统计量从未被坏样本碰到。",
>   "contexts": [
>    {
>     "chunk_id": 145,
>     "text": "pecifically, we introduce two novel techniques, \\emph{logic alignment} and \\emph{connective constraint}, to rerank candidate documents, thereby enhancing retrieval relevance.\nFurthermore, we construct a new dataset \\textbf{NegConstraint} including negative-constraint queries to evaluate our NS-IR's performance on such complex IR scenarios.\nOur extensive experiments demonstrate that NS-IR not only achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, bu"
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 1574,
>     "text": "arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.34377\nJournal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 \nRelated DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800"
>    },
>    {
>     "chunk_id": 321,
>     "text": "thin a self-sustaining architecture that autonomously generates, evaluates, and refines ethical scenarios without external supervision. Our empirical results on GPT-4-Turbo and DeepSeek suggest that MoCoP effectively captures longitudinal ethical behavior, revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001) and a near-zero association with response latency (correlation rEL approximately equal to 0). These findings dem"
>    },
>    {
>     "chunk_id": 1082,
>     "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
>    },
>    {
>     "chunk_id": 1267,
>     "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
>    },
>    {
>     "chunk_id": 1463,
>     "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
>    },
>    {
>     "chunk_id": 1130,
>     "text": "BridgeSQL: Bridging the Synthesis-Execution Gap in Text-to-SQL with Execution-Grounded Data Curation"
>    },
>    {
>     "chunk_id": 53,
>     "text": "that previous methods necessitate the additional procedure to assess the retrieval quality. Notably, RPO is the only RAG-dedicated alignment approach that quantifies the awareness of retrieval relevance in training, overcoming mathematical obstacles. Experiments on four datasets demonstrate that RPO outperforms RAG by 4-10% in accuracy without any extra component, exhibiting its robust generalization."
>    },
>    {
>     "chunk_id": 787,
>     "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
>    }
>   ],
>   "jid": "AA49"
>  },
>  {
>   "query": "在一次核对语料条目与脚本引用是否真实存在或被执行时，为什么单看某次检索得到的“0 条”或命中数，容易把读取错误、旧副本和工具函数导入误当成结论？请结合具体的字段读取错法和引用检索控制方式说明。",
>   "gold_answer": "字段名读错会造成静默空：对两批臂的 y_hard 结构，一处是直接 answer、一处是 answer 包装，却统一用 y.get('answer') or y.get('tool_answer') 去取，结果都得到 None，于是误报 0 条；题面字段实际叫 input，却用 prompt 去取，也会得到空串并误报题面 0 条。引用检索还要看短名控制组：version_face_reading.py 的短名命中来自 _bak 旧副本的 usage 行；four_arm_verdict.py 另有 9 处只是 import 工具函数，并不是执行判决。",
>   "contexts": [
>    {
>     "chunk_id": 490,
>     "text": "can reflect the representation of a language within the model. Then, we demonstrate that the encoder transfers the source language to the representational subspace of the target language instead of the language-agnostic state. Thus, the zero-shot translation deficiency arises because the representation of a translation is entangled with other languages and not transferred to the target language effectively. Based on our findings, we propose two methods: 1) low-rank language-specific embedding at"
>    },
>    {
>     "chunk_id": 1514,
>     "text": "First, CASE creates an embedding for the condition using a Large Language Model (LLM), where the sentence influences the attention scores computed for the tokens in the condition during pooling. Next, a supervised nonlinear projection is learned to reduce the dimensionality of the LLM-based text embeddings. We show that CASE significantly outperforms previously proposed Conditional Semantic Textual Similarity (C-STS) methods on an existing standard benchmark dataset. We find that subtracting the"
>    },
>    {
>     "chunk_id": 827,
>     "text": "Control Illusion: The Failure of Instruction Hierarchies in Large Language Models"
>    },
>    {
>     "chunk_id": 1558,
>     "text": "Contrastive Language-Image Pre-Training (CLIP) is highly instrumental in machine learning applications within a large variety of domains. We investigate the geometry of this embedding, which is still not well understood. We examine the raw unnormalized embedding and show that text and image reside on linearly separable ellipsoid shells, not centered at the origin. We explain the benefits of having this structure, allowing to better embed instances according to their uncertainty during contrastiv"
>    },
>    {
>     "chunk_id": 89,
>     "text": "Retrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to their limited ability to exploit fine-grained inter-document relationships, current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content, which may cause error in the generation results. To address these limitations, we propose an Efficient Dynamic Clustering-based doc"
>    },
>    {
>     "chunk_id": 293,
>     "text": "Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework"
>    },
>    {
>     "chunk_id": 492,
>     "text": "y improving language transfer capacity, thereby providing practical evidence to support our conclusions. Codes are available at this https URL."
>    },
>    {
>     "chunk_id": 488,
>     "text": "Languages Transferred Within the Encoder: On Representation Transfer in Zero-Shot Multilingual Translation"
>    },
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    }
>   ],
>   "jid": "AA50"
>  },
>  {
>   "query": "需要重新生成 v4 试卷并确认本机 FinAgent 计划任务数量：生成入口是什么？任务计数为何不能用常规命令行筛选，必须改用哪种 shell 和查询方式？",
>   "gold_answer": "生成入口是虚拟环境中的 Python 执行 `evals/_gen_exam_v4.py`，使用 `-X utf8`，生成过程包含语料与探针复用守卫。任务计数必须用 PowerShell 的 `Get-ScheduledTask` 按 TaskName 匹配 FinAgent 后取 Count，因为本机 `schtasks | grep` 实测会错误返回 0。",
>   "contexts": [
>    {
>     "chunk_id": 1267,
>     "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
>    },
>    {
>     "chunk_id": 754,
>     "text": "JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval"
>    },
>    {
>     "chunk_id": 822,
>     "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
>    },
>    {
>     "chunk_id": 1452,
>     "text": "eds have no descriptions or narratives. Under these changes, it is unclear whether assessor disagreement remains negligible for system comparisons. We investigate this aspect under the additional condition that the few modern test collections are heavily re-used. Given more possible query interpretations due to less formalized information needs, an ``expiration date'' for test collections might be needed if top-effectiveness requires overfitting to a single interpretation of relevance. We run a"
>    },
>    {
>     "chunk_id": 1484,
>     "text": "QDER: Query-Specific Document and Entity Representations for Multi-Vector Document Re-Ranking"
>    },
>    {
>     "chunk_id": 1077,
>     "text": "Coding agents are extending code generation beyond software development into media production, interactive world building, and physical control. Across these settings, generated code specifies how a result is produced by defining which operations domain tools perform, in what order, and under what conditions. We argue that these developments can be understood within a common production paradigm, Coding2Anything, in which code serves as an interface for generation and control. We review represent"
>    },
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 1076,
>     "text": "Coding2Anything: Code as an Interface for Generation"
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 1270,
>     "text": "to exploit the rich interactions within each model's representation space. To address this, we introduce Guided Query Refinement (GQR), a novel test-time optimization method that refines a primary retriever's query embedding using guidance from a complementary retriever's scores. Through extensive experiments on visual document retrieval benchmarks, we demonstrate that GQR allows vision-centric models to match the performance of models with significantly larger representations, while being up t"
>    }
>   ],
>   "jid": "AA51"
>  },
>  {
>   "query": "按建仓日索引的前向 h 日超额收益在给消费方使用时应平移多少，为什么不能像已经确定的已实现损益那样只平移一期；同时成本对等评测为何用教师三票均值作参考量，而不采用多数票？",
>   "gold_answer": "前向 h 日超额收益在 t 时尚未实现，要到 t+h 才确定，因此应使用 shift(h)，使所用窗口在 t 收盘时刚好走完；已实现损益当期已知，才用 shift(1)。成本评测用均值是为了给教师参考量降噪，而不是给被评对象加票；若改用多数票，测的就变成降噪能力，且会让单次调用的学生因方差吃亏。",
>   "contexts": [
>    {
>     "chunk_id": 1167,
>     "text": "Which Rewards Matter? Reward Selection for Reinforcement Learning under Limited Feedback"
>    },
>    {
>     "chunk_id": 1147,
>     "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
>    },
>    {
>     "chunk_id": 1534,
>     "text": "h at no performance loss. Among other benefits, the unification via GRIT speeds up Retrieval-Augmented Generation (RAG) by > 60% for long documents, by no longer requiring separate retrieval and generation models. Models, code, etc. are freely available at this https URL."
>    },
>    {
>     "chunk_id": 881,
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "chunk_id": 286,
>     "text": "Recent thinking models trained with reinforcement learning and backward-checking CoT often suffer from overthinking: they produce excessively long outputs even on simple problems, wasting computation. Existing evaluations, based on token efficiency, give an incomplete view as they neglect problem difficulty and intermediate computation costs. We formalize reasoning efficiency as a relative measure between thinking and instruct models, treating instruct models as the minimal-effort baseline. A sy"
>    },
>    {
>     "chunk_id": 1213,
>     "text": "t upper bound without a generative model jumps to $\\tilde{O}(S^7 A^7)$ [Eaton et al. (2024)] due to the substantial difficulty of environment exploration. This gap raises a key question in the broader theory of replicability: Is replicable exploration inherently more expensive than batch learning? Is sample-efficient replicable RL even possible?\nIn this work, we (nearly) resolve this problem (for low-horizon tabular MDPs): exploration is not a significant barrier to replicable learning! Our main"
>    },
>    {
>     "chunk_id": 753,
>     "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
>    },
>    {
>     "chunk_id": 1170,
>     "text": "(i) heuristics that rely on reward-free information such as state visitation and partial value functions, and (ii) strategies pre-trained using auxiliary evaluative feedback. We find that critical subsets of rewards are those that (1) guide the agent along optimal trajectories, and (2) support recovery toward near-optimal behavior after deviations. Effective selection methods yield near-optimal policies with significantly fewer reward labels than full supervision, establishing reward selection a"
>    },
>    {
>     "chunk_id": 1150,
>     "text": "h runs use exactly 1,024 thinking tokens, looping beats matched single-pass models by 4.8 percentage points on 9B and 4.7 on 27B. With a 65K generation budget, our 27B model scores 88.3% across math,... and code, up from 86.0% for the pretrained model, with 50% fewer thinking tokens on average. On 9B, keeping separate recurrent states but sharing one attention cache preserves 91% of the second-pass gain at equal thinking length, with no retraining and no extra attention KV memory per token"
>    },
>    {
>     "chunk_id": 1171,
>     "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
>    }
>   ],
>   "jid": "AA52"
>  },
>  {
>   "query": "核验清单里哪两条脚本因评测入口缺少参数而未真正运行、退出码是多少，要真正核实需补做什么；另外，COMEX 的哪一级历史数据拿不到，因而使哪项现象无法检验？",
>   "gold_answer": "C152 和 C153 未真正运行，原因是 evals/run.py 缺参数、退出码为 2；要真核必须带参数跑一次评测，但本轮不做。COMEX 拿不到分钟级历史，只有日线，因此“夜盘内漂移”测不了。",
>   "contexts": [
>    {
>     "chunk_id": 1460,
>     "text": "FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking"
>    },
>    {
>     "chunk_id": 445,
>     "text": "tured data, reaching parity with real data on a nested JSON dataset as well."
>    },
>    {
>     "chunk_id": 1463,
>     "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
>    },
>    {
>     "chunk_id": 353,
>     "text": "RealFactBench: A Benchmark for Evaluating Large Language Models in Real-World Fact-Checking"
>    },
>    {
>     "chunk_id": 309,
>     "text": "ble portion of samples in the widely used factuality benchmarks are outdated, leading to unreliable assessments of LLM factuality. We hope our work can provide a testbed to assess the reliability of a benchmark for LLM factuality evaluation and inspire more research on the benchmark aging issue. Codes are available in this https URL."
>    },
>    {
>     "chunk_id": 1267,
>     "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
>    },
>    {
>     "chunk_id": 1493,
>     "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 92,
>     "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
>    },
>    {
>     "chunk_id": 200,
>     "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
>    }
>   ],
>   "jid": "AA53"
>  },
>  {
>   "query": "评测/课程面虽有four_arm_verdict却被称为有路没人走，这条唯一调用路径是什么？而确认电池里pe_premium与dupont等失分为何触发闸门FAIL，瓶颈真在算子算术吗，对强推理代理的结论又是什么？",
>   "gold_answer": "评测/课程面被标为有路但没人走，唯一调用者是_chain_four_arms.sh:175。确认电池中dupont仅5/30、pe_premium为18/30、peg为28/30，对应b=0、c=47、Δ=−0.313、McNemar p≈0，闸门FAIL，vol学生错2/30也超限；失分集中在选错行或选不全，不是算子算术错。当前7B瓶颈是指认实体/选行；对强推理代理并无超越，所谓计算面超越只能作为相对i问财产品的描述性结论。",
>   "contexts": [
>    {
>     "chunk_id": 102,
>     "text": "ictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Taken together, these findings reveal a systematic trade-off introduced by contrastive learning for retrievers: gains in semantic retrieval are paid for with losses in parametric factual knowledge......"
>    },
>    {
>     "chunk_id": 245,
>     "text": "provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning."
>    },
>    {
>     "chunk_id": 101,
>     "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
>    },
>    {
>     "chunk_id": 1560,
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
>    },
>    {
>     "chunk_id": 1493,
>     "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
>    },
>    {
>     "chunk_id": 1176,
>     "text": "only has to search over a reduced subset of the full space of policies, requiring less data than offline FT."
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 291,
>     "text": "PE estimates each model's unique position-bias distribution. It then redistributes the answer slot according to the inverse-bias distribution, thereby equalizing the lucky-rate, the probability of selecting the correct answer by chance. Furthermore, it prevents semantically similar distractors from being placed adjacent to the answer, thereby blocking near-miss guesses based on superficial proximity cues. Across multiple benchmark experiments, SCOPE consistently outperformed existing debiasing m"
>    },
>    {
>     "chunk_id": 811,
>     "text": "led perturbations including synonym replacement, co-hyponym substitution, and strategic removal. Our analysis across four flagship models, seven widely-adopted prompts, and multiple task domains reveals four key findings: (1) Task-specific word hierarchies exist where mathematical problems prioritize \"step-by-step\" while reasoning tasks favor \"think\"; (2) Proprietary models show superior alignment with human intuitions compared to open-source alternatives; (3) Nouns dominate importance rankings,"
>    },
>    {
>     "chunk_id": 899,
>     "text": "somorphism-invariant link-level functions over KGs. Empirically, Flock perfectly solves our new diagnostic dataset Petals where current KGFMs fail, and achieves state-of-the-art performances on entity- and relation prediction tasks on 54 KGs from diverse domains."
>    }
>   ],
>   "jid": "AA54"
>  },
>  {
>   "query": "对 61 个因子做普查时，月度决策日数量与范围、分组权重、中性化口径和 t 窗口是什么？二阶段本应让 h=1 复现月度结果却出现偏差时，偏差比事前容忍大多少、触发什么动作；若没有这条自证，p=0.0060 可能被误读成什么？",
>   "gold_answer": "普查采用 34 个月度决策日（2024-01 至 2026-11）、Top 10% 等权、行业加规模代理中性化、T=61。h=1 的 rankIC 为 +0.0830，而应有 +0.0521，差异 0.031，远大于事前容忍 0.001，规则触发中止。若没有自证，p=0.0060 会被误认为从未见过的低 p，并可能据此判断慢频或逐月有效甚至调整策略；实际它是换样本后的错结果，且 0.0060 本就高于门槛 0.002。",
>   "contexts": [
>    {
>     "chunk_id": 787,
>     "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
>    },
>    {
>     "chunk_id": 786,
>     "text": "nd exceeded the fraction of visits retained in every case. Median fractions relative to exhaustive search were 15.85% for visits, 34.36% for the bound and 81.90% and 92.20% for observed peaks under random placement and balanced clustering, respectively. Both peaks strictly exceeded the bound in all 45 cases where every query skipped at least one block. At equal total visits, clustering retained more reference identifiers in every case and left a higher peak in 61. Workload concentration does not"
>    },
>    {
>     "chunk_id": 73,
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "chunk_id": 1147,
>     "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
>    },
>    {
>     "chunk_id": 822,
>     "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
>    },
>    {
>     "chunk_id": 253,
>     "text": "verall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead."
>    },
>    {
>     "chunk_id": 1472,
>     "text": "so in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices."
>    },
>    {
>     "chunk_id": 414,
>     "text": "e study SignSGD as the simplest algorithm that exhibits the relevant batch-size dependence. Combining intuition from stochastic differential equations with nonconvex bounds, we isolate a simple mechanism directly affecting convergence rates: signed methods have a batch-dependent mean update, whereas unclipped SGD's drift is unchanged by batch size."
>    },
>    {
>     "chunk_id": 813,
>     "text": "ility through 20 validation prompts with predetermined key words, where ZIP achieves 90% accuracy versus LIME's 60%. Our findings advance prompt science, the study of how language shapes model behavior, providing both practical insights for prompt engineering and theoretical understanding of word-level effects in LLMs."
>    },
>    {
>     "chunk_id": 100,
>     "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
>    }
>   ],
>   "jid": "AA55"
>  },
>  {
>   "query": "默认服务端 LLM 配置里模型名和接口基址分别是什么？R1–R4 可复算金融计算实验比较了哪两种模型设置，且金标由什么产生、明确不把什么当作金标？",
>   "gold_answer": "默认模型名是 deepseek-flash，接口基址是 https://api.deepseek.com/v1。R1–R4 实验比较的是 Qwen2.5-7B-Instruct 4-bit（base）与 trace pilot adapter（30 条/1 epoch）；金标由代码复算，老师答案不被当作金标。",
>   "contexts": [
>    {
>     "chunk_id": 1388,
>     "text": "A Financial Brain Scan of the LLM"
>    },
>    {
>     "chunk_id": 681,
>     "text": "R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search"
>    },
>    {
>     "chunk_id": 737,
>     "text": "DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation"
>    },
>    {
>     "chunk_id": 1068,
>     "text": ", covering applications from finite state machines to financial computing. Our open-source evaluation framework automatically tests LLMs by generating Verilog code, verifying correctness, and measuring resource usage. The experiments, which primarily analyze Lookup Table (LUT) usage, reveal significant differences among LLMs, demonstrating ResBench's capability to identify models that generate more resource-optimized FPGA designs."
>    },
>    {
>     "chunk_id": 79,
>     "text": "Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation"
>    },
>    {
>     "chunk_id": 153,
>     "text": "LLM-Based Compact Reranking with Document Features for Scientific Retrieval"
>    },
>    {
>     "chunk_id": 1065,
>     "text": "ResBench: A Resource-Aware Benchmark for LLM-Generated FPGA Designs"
>    },
>    {
>     "chunk_id": 630,
>     "text": "Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information"
>    },
>    {
>     "chunk_id": 126,
>     "text": "rs: BM25, bi-encoder, and cross-encoder, and adapts decoder-only LLMs to compute fine-grained relevance scores on the selected content. Experiments demonstrate that abstract-augmented block selection consistently improves retrieval effectiveness over strong baselines while substantially lowering inference cost, achieving new SOTA result on TREC DL 2019 document track (0.738 for NDCG@10). This establishes KeyB2+ as a practical and effective solution for scalable long-document reranking with LLMs."
>    },
>    {
>     "chunk_id": 547,
>     "text": "uated through automatic metrics, LLM-based assessments, and human evaluations."
>    }
>   ],
>   "jid": "AA56"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "AA49",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文均为不相关检索摘要，未涉及闸门、重测或该脚本自测。"
  },
  {
    "jid": "AA50",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文未涉及语料字段读取错误、旧副本或脚本引用检索。"
  },
  {
    "jid": "AA51",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无 v4 试卷生成入口、FinAgent 任务或 PowerShell 计数内容。"
  },
  {
    "jid": "AA52",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "上下文未涉及前向收益平移、已实现损益或教师投票成本评测。"
  },
  {
    "jid": "AA53",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无 C152/C153 运行退出码、补齐参数或 COMEX 数据粒度内容。"
  },
  {
    "jid": "AA54",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "未涉及 four_arm_verdict 调用路径、确认电池或算子瓶颈结论。"
  },
  {
    "jid": "AA55",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "仅泛含数字 61，未涉及因子普查决策日、分组中性化或 h=1 偏差。"
  },
  {
    "jid": "AA56",
    "verdict": "not",
    "cited_chunk_ids": [],
    "reason": "无 deepseek-flash 配置、接口基址、Qwen 适配器或代码复算金标信息。"
  }
]
```
