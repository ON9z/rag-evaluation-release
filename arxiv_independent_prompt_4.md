你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "一次面数复核把对旧版的改动定成几处而不是两处；按既有预注册标准，high 层还需满足哪些检查、经济下限冻结为多少并登记到哪里，而一份仍是裸 markdown 的冻结条款为何没有强制力？",
  "gold_answer": "对旧版是 6 处订正，不是 2 处。既有预注册标准要求 tier，high 层还需 construct_data_check、oos_lock 和 power，经济下限冻结为 0.6%/年，并登记到 docs/v3-preregistry.jsonl 哈希链登记簿。当前文档仍是裸 markdown、无哈希、无 tier，所以该冻结条款不在自动通路上，没有任何东西强制它。",
  "contexts": [
   {
    "chunk_id": 1447,
    "text": "at fine-tuning only those last layers is sufficient to reach similar embedding quality."
   },
   {
    "chunk_id": 753,
    "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
   },
   {
    "chunk_id": 1434,
    "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
   },
   {
    "chunk_id": 1150,
    "text": "e gap between high-level financial agreements and efficient on-chain execution."
   },
   {
    "chunk_id": 1483,
    "text": "Internal representations within deep neural architectures encode high-dimensional abstractions of linguistic structures, yet they often exhibit inefficiencies in feature distribution, limiting expressiveness and adaptability. Contextual Subspace Manifold Projection introduces a structured refinement technique that selectively reconfigures token embeddings through controlled subspace constraints, ensuring more stable and geometrically well-defined feature distributions. Empirical evaluations demo"
   },
   {
    "chunk_id": 231,
    "text": "s during generation. In contrast, they exhibit a partial ability to revise outputs when explicitly prompted. Our findings underscore the urgent need for more robust methods to guarantee contextual security."
   },
   {
    "chunk_id": 567,
    "text": "Autoregressive language models dominate modern text generation, yet their sequential nature introduces fundamental limitations: decoding is slow, and maintaining global coherence remains challenging. Diffusion models offer a promising alternative by enabling parallel generation and flexible control; however, their application to text generation is hindered by the high dimensionality of token-level representations. We introduce Cosmos, a novel approach to text generation that operates entirely in"
   },
   {
    "chunk_id": 1446,
    "text": "hat on out-of-domain data, the quality of resulting embeddings is substantially below the supervised state-of-the-art models, but for in-domain data, self-supervised fine-tuning can produce high-quality text embeddings after very short fine-tuning. Finally, we show that representation quality increases towards the last transformer layers, which undergo the largest change during fine-tuning; and that fine-tuning only those last layers is sufficient to reach similar embedding quality."
   },
   {
    "chunk_id": 604,
    "text": "high-fidelity scientific reasoning data from diverse and fallible LLMs."
   },
   {
    "chunk_id": 20,
    "text": "systems, comprehensive evaluation becomes crucial. To this end, we propose FRAMES (Factuality, Retrieval, And reasoning MEasurement Set), a high-quality evaluation dataset designed to test LLMs' ability to provide factual responses, assess retrieval capabilities, and evaluate the reasoning required to generate final answers. While previous work has provided datasets and benchmarks to evaluate these abilities in isolation, FRAMES offers a unified framework that provides a clearer picture of LLM"
   }
  ],
  "jid": "IA25"
 },
 {
  "query": "当指标显示 203 个样本中某两版本为 28:11、p=0.009475 且标为 VERSION_ONE_SIDED，另又新增了 C115/C116 两条 measured 且 verified=true 并改了 C102 的 verified 状态时，这些变更是否动过 section_status 判据；在硬件/拓扑与部署两项里，哪些仍各有未完成部分或“做了没接”？",
  "gold_answer": "没有改判据，section_status_20261031.py 一个字未动；新增 C115/C116 两行且 C102 从 inferred 改为 measured、verified 从 false 改为 true，claim_text 一字未动。硬件/拓扑的拓扑半没做，精度半有同运行读数；部署是“做了没接”，目前站在量化结果上，自 2026-11-01 起有判据件但不在自动通路上。",
  "contexts": [
   {
    "chunk_id": 741,
    "text": ", 91.91-93.80% of targets are blocked across three H&M windows with fixed catalogs and pre-return popularity counts. We then study 19,444 held-out September shoppers using completed-window statistics. Of 1,040 reachable targets missed with equal weights on all three signals, 203 enter the top ten under at least one of four alternatives. A single setting chosen on earlier windows yields fewer hits than equal fusion. Updating item representations raises Hit@10 by 0.737 percentage points for kNN-po"
   },
   {
    "chunk_id": 1228,
    "text": "odels to match the performance of models with significantly larger representations, while being up to 14x faster and requiring 54x less memory. Our findings show that GQR effectively pushes the Pareto frontier for performance and efficiency in multimodal retrieval. We release our code at this https URL"
   },
   {
    "chunk_id": 1501,
    "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
   },
   {
    "chunk_id": 932,
    "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 1104,
    "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
   },
   {
    "chunk_id": 368,
    "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
   },
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 366,
    "text": "t under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whether this regime matches tuned monolithic pretraining.\nIn a common-protocol 9-layer study on a frozen Unicode substrate, the constructive frozen-Unicode model uses 105.0M active trainable parameters, compared with 180.5M for the interface-matched monolithic frozen baseline and 247.6M for the fully trainable monolithic baseline. We then consider an extreme fixed interface: each token is represented on"
   },
   {
    "chunk_id": 1051,
    "text": "Provenance-Verified Training Signals for Executable Table Reasoning"
   }
  ],
  "jid": "IA26"
 },
 {
  "query": "当新旧两期覆盖矩阵不能直接相减、其差异只代表测量仪器变化时，如果 14 个构念中有 8 个的教师单票期望已经恰好等于 1，为什么整把尺的胜出上限只有约 0.43，而且学生接近满分时最可能打平？",
  "gold_answer": "两期矩阵之差是仪器差而非系统差，不能当成系统进步。那 8 个构念上学生最好也只能达到 1.0，因此 Δ′≤0 恒成立；整把尺的正向只能来自剩余 6 个，并被 8 个零值稀释，所以理论上界为 6/14≈0.43，学生接近满分时最可能得到平局。",
  "contexts": [
   {
    "chunk_id": 719,
    "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
   },
   {
    "chunk_id": 387,
    "text": "momentum, and gradient clipping affect rankings. The resulting picture is not a monolithic Adam-SGD separation: at a fixed token budget, SGD is inefficient compared to Adam when common batch size values are used; however, while Adam's performance is only marginally affected when reducing the batch size, well-tuned SGD quickly catches up in this regime, drastically shrinking the gap. Interestingly, SignSGD with momentum behaves similarly to Adam as the batch size varies. We revisit existing expla"
   },
   {
    "chunk_id": 1056,
    "text": "Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity"
   },
   {
    "chunk_id": 1418,
    "text": "so in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices."
   },
   {
    "chunk_id": 368,
    "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
   },
   {
    "chunk_id": 705,
    "text": "tem and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components"
   },
   {
    "chunk_id": 96,
    "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
   },
   {
    "chunk_id": 177,
    "text": "How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?"
   },
   {
    "chunk_id": 235,
    "text": "provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning."
   },
   {
    "chunk_id": 1517,
    "text": "Independently digitized literary texts can differ in numbering and segmentation, making verse identifiers unreliable keys for parallel corpus construction. We present a Marathi--English resource with 8,824 human-resolved verse-to-passage links, occurrence-specific target identifiers, and explicit coverage labels. We evaluate how numbering, query representation, and alignment procedure affect correspondence recovery. With shared Qwen embeddings, global dynamic programming (DP) and restricted Veca"
   }
  ],
  "jid": "IA27"
 },
 {
  "query": "按记录规则，缺产物或需要重训的项应归入哪种状态、能否当作保留或撤回，没有 claim_id 的新结论与全局断言又如何处理；另外，tc32 从主判分子剔除后得到的 16/203，在前提被回滚、第六轮答复后是否仍然成立？",
  "gold_answer": "缺产物或需重训只能算“未核”，既不得当保留也不得当撤回；无 claim_id 的新结论不入账，全局断言禁止。16/203 在前提被回滚后由第六轮裁决为仍然站住；目标集仍可为 17 并含 tc32，而主判分子剔除了 tc32。",
  "contexts": [
   {
    "chunk_id": 109,
    "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
   },
   {
    "chunk_id": 124,
    "text": "A Survey of Long-Document Retrieval in the PLM and LLM Era"
   },
   {
    "chunk_id": 60,
    "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
   },
   {
    "chunk_id": 796,
    "text": "int types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on model behavior than system/user roles, suggesting that pretraining-derived social structures function as latent behavioral priors with potentially greater impact than post-training guardrails."
   },
   {
    "chunk_id": 753,
    "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
   },
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 1515,
    "text": "arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.34377\nJournal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 \nRelated DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800"
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 788,
    "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
   },
   {
    "chunk_id": 26,
    "text": "ization. Experiments show that ClueAnchor significantly outperforms prior RAG baselines in the completeness and robustness of reasoning. Further analysis confirms its strong resilience to noisy or partially relevant retrieved content, as well as its capability to identify supporting evidence even in the absence of explicit clue supervision during inference. All codes are available at this https URL."
   }
  ],
  "jid": "IA28"
 },
 {
  "query": "检验段尚不足 60 日时运行预注册验收脚本会发生什么，是否给出统计量；另外面对仓库中 D2 的两套编号，该表按哪一套解释、只把哪个面标为 `PENDING-D2`，若按另一套又涉及哪个面且它当前为何不是由 D2 造成？",
  "gold_answer": "检验段不足 60 日时，脚本返回 `rc=3`，打印“未判定”，并说明本次运行不产生任何数、检验段保持干净，然后退出，连一个统计量都不给。仓库中的 D2 按训练臂 `D0/D1/D2/D3…` 这套理解，只把 `蒸馏` 标为 `PENDING-D2`；若按马拉松已知坏行那套，则 `评测/课程` 也要标，但它目前是缺数据的 `RUNTIME-BLOCKED`，不是 D2 引起。",
  "contexts": [
   {
    "chunk_id": 393,
    "text": "DEPT: Decoupled Embeddings for Pre-training Language Models"
   },
   {
    "chunk_id": 1080,
    "text": "35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors accepted the pipeline's text in all 196 sampled exact matches and 29 of 104 sampled mismatches, judging 42 errors substantive (51 by at least one).\nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.35459 [cs.CL] \n(or arXiv:2612.35459v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framewor"
   },
   {
    "chunk_id": 1081,
    "text": ".48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website."
   },
   {
    "chunk_id": 1224,
    "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 788,
    "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
   },
   {
    "chunk_id": 942,
    "text": "s and generate timely responses that align with those intervals. Experimental results show that Timer outperforms prompting-based LLMs and other fine-tuned baselines in both turn-level and dialogue-level evaluations. We publicly release our data, model, and code."
   },
   {
    "chunk_id": 109,
    "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
   },
   {
    "chunk_id": 1433,
    "text": "aluate our model on test splits of the datasets achieving zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author."
   }
  ],
  "jid": "IA29"
 },
 {
  "query": "当Q3d被标为无法计算时，为什么最终闭行判断不受计划中两处相反口径影响？研究对流程贡献与Alpha贡献分别下了什么结论？",
  "gold_answer": "因为另有硬门把Q3d=not_computable单列为不许闭行条件，所以两处口径冲突不影响最终不可闭；研究结论是流程贡献成立、Alpha贡献不成立。",
  "contexts": [
   {
    "chunk_id": 69,
    "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
   },
   {
    "chunk_id": 1511,
    "text": "oices, and performance on another bank remains untested."
   },
   {
    "chunk_id": 286,
    "text": "d model on AttriData, which is the first general-purpose judge model capable of simultaneously generating score, misattribution, and feedback. Extensive experiments and analyses are conducted to confirm the effectiveness and robustness of our proposed method."
   },
   {
    "chunk_id": 788,
    "text": "Don't Command, Cultivate: An Exploratory Study of System-2 Alignment"
   },
   {
    "chunk_id": 1500,
    "text": "this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced, which measures the average cosine similarity of an instance to any other instance within a representative data set. We show this measure can be accurately estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we fin"
   },
   {
    "chunk_id": 1044,
    "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
   },
   {
    "chunk_id": 1041,
    "text": "ing these findings together, we aim to clarify what these systems share as a generative paradigm. We close with a brief outlook on how this paradigm might support interactive worlds that evolve during use and physical workflows that adapt to new observations."
   },
   {
    "chunk_id": 596,
    "text": "Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information"
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 1506,
    "text": "What Do Named Embedding Scores Measure? A Framework for Validating Their Interpretation in Psychological Measurement"
   }
  ],
  "jid": "IA30"
 },
 {
  "query": "在首次跑完老师四臂当天做判定时，若单跳对照未达到 0.95 且理由里出现“没执行”类问题，应先把原因归为什么并采取什么动作？同一轮若要排查创空间页 iframe 被拒，网关默认的嵌入限制是什么，Docker bundle 又放宽允许哪些域名来源？",
  "gold_answer": "单跳不成立意味着装置或量具出了问题，应先停止判老师，修复执行与回喂；本轮全部读动作作废。iframe 被拒是网关默认 CSP 的 `frame-ancestors 'none'` 禁止嵌入；Docker bundle 放宽为允许 self、modelscope.cn 及其子域、modelscope.ai 及其子域。",
  "contexts": [
   {
    "chunk_id": 1434,
    "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
   },
   {
    "chunk_id": 1506,
    "text": "What Do Named Embedding Scores Measure? A Framework for Validating Their Interpretation in Psychological Measurement"
   },
   {
    "chunk_id": 376,
    "text": "An Extra RMSNorm is All You Need for Fine Tuning to 1.58 Bits"
   },
   {
    "chunk_id": 769,
    "text": "longer at the median. That makes a lookup table a practical option for traffic where it meets the application's relevance target. We show how to test that choice on an existing index, using judged queries to determine where a cheaper encoder is good enough and timing the full request to see what it saves."
   },
   {
    "chunk_id": 765,
    "text": "oint, IntuRec efficiently explores the preference space along more accurate reasoning trajectories. Extensive experiments on multiple real-world datasets demonstrate that IntuRec consistently outperforms state-of-the-art baselines. We release our code at this https URL."
   },
   {
    "chunk_id": 1005,
    "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
   },
   {
    "chunk_id": 1066,
    "text": "M v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\\times and 1.14\\times throughput, respectively. Code: this https URL & Model: this https URL"
   },
   {
    "chunk_id": 1145,
    "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
   },
   {
    "chunk_id": 1409,
    "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
   },
   {
    "chunk_id": 802,
    "text": "in a training dataset, validating the final approach in a holdout set. This procedure offers a practical, systematic, and theory-driven method for optimizing LLM prompts in settings where alignment with expert judgment is critical."
   }
  ],
  "jid": "IA31"
 },
 {
  "query": "在ModelScope上线检查中，页面状态和健康端点该看到什么，平台占用Authorization及注入Bearer时网关要怎样避免站内请求401？研究上又为什么禁止把单样本尺子的离谱结果当结论、以及挑选方向与预注册相反的p值立项？",
  "gold_answer": "上线检查要求/healthz为200、根路径需邀请码登录、/api/v1/health带X-FinAgent-Key返回200；页面应出现as_of、paper_pending、live=0、WEAK_PASS，且无8888/8899/8900链接。平台占用Authorization，Docker创空间不要用Bearer；平台还会注入自己的Bearer，网关只把fak_开头的Bearer当应用key，其余忽略并回落cookie，否则站内对话或设置会401 unauthorized_malformed。研究上，单样本尺子的“好得离谱”结果本窗口已抓出5次，不能当结论；方向与预注册相反者即使p≈0.0002~0.0015也被多次拒绝，不得拿来挑p值立项。",
  "contexts": [
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 96,
    "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
   },
   {
    "chunk_id": 1520,
    "text": "The Style-Authorship Trade-off: Stopping Contrastive Content-Robust Authorship learning before style degrades"
   },
   {
    "chunk_id": 97,
    "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
   },
   {
    "chunk_id": 1128,
    "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
   },
   {
    "chunk_id": 1521,
    "text": "While contrastive authorship learning teaches effective style representations, there is a misalignment between style and authorship. Prior work frequently points out that models wrongly correlate authorship with topic preference but few look at a degrading style direction. Authorship embeddings have plenty applications in fields such as education, forensics and humanities; thus computational understanding of their numerical representation holds strong significance to the academic community. We p"
   },
   {
    "chunk_id": 311,
    "text": "thin a self-sustaining architecture that autonomously generates, evaluates, and refines ethical scenarios without external supervision. Our empirical results on GPT-4-Turbo and DeepSeek suggest that MoCoP effectively captures longitudinal ethical behavior, revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001) and a near-zero association with response latency (correlation rEL approximately equal to 0). These findings dem"
   },
   {
    "chunk_id": 230,
    "text": "and reveal a significant vulnerability: many models violate user-defined policies and leak sensitive information. This failure is particularly severe against indirect attacks, highlighting a critical gap in current LLM safety alignment for sensitive applications. Our analysis reveals that while models can often identify the correct answer to a query, they struggle to incorporate policy constraints during generation. In contrast, they exhibit a partial ability to revise outputs when explicitly p"
   },
   {
    "chunk_id": 753,
    "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
   },
   {
    "chunk_id": 1187,
    "text": "On-policy reinforcement learning algorithms use the most recently learned policy to interact with the environment and update it using the latest gathered trajectories, making them well-suited for adapting to non-stationary environments where dynamics change over time. However, previous studies show that they struggle to maintain plasticity$\\unicode{x2013}$the ability of neural networks to adjust their synaptic connections$\\unicode{x2013}$with overfitting identified as the primary cause. To addre"
   }
  ],
  "jid": "IA32"
 }
]
