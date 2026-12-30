你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "实验与复核模块同时管7臂、哈希校验和跨臂任务集对齐时，开卷面30题实际采用哪三臂，判分容差与strict怎么定，什么情况下算memorized？",
  "gold_answer": "实验与复核模块负责7臂、指标、重算summary、预注册及代码和config哈希校验、跨臂task_id集一致性以及JSON/CSV结果。开卷面30题的实际三臂是闭卷、开卷（DB行渲染）和错上下文（同形状换内容）；判分为0.5%容差并按题面“保留N位”要求strict；开卷答对且错上下文也答对时记为memorized。",
  "contexts": [
   {
    "chunk_id": 724,
    "text": "UniRec: Cross-stage Multi-Task Fusion with Preference Alignment for Cascaded Recommender Systems"
   },
   {
    "chunk_id": 1015,
    "text": "based filtering. Experiments on four long-term memory benchmarks demonstrate that MemGAS outperforms state-of-the-art methods on both question answer and retrieval tasks, achieving superior performance across different query types and top-K settings."
   },
   {
    "chunk_id": 1434,
    "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
   },
   {
    "chunk_id": 40,
    "text": "further improve the LLM's utilization of internal knowledge with pruned corpus. Experimental results show that Zero-RAG prunes the Wikipedia corpus by 30\\% and accelerates the retrieval stage by 22\\%, without compromising RAG's performance."
   },
   {
    "chunk_id": 368,
    "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
   },
   {
    "chunk_id": 225,
    "text": "with human judgments. Experimental results show that ParSeR consistently outperforms strong baselines, achieving the best results across multiple LLMs. Notably, compared to standard retrieval with GPT-4o, ParSeR achieves +37.91 higher F1 and +30.81 higher LF-Eval. Further analyses reveal that ParSeR efficiently delivers consistent performance across reasoning depths, with ablations confirming the effectiveness of ParSeR."
   },
   {
    "chunk_id": 1501,
    "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
   },
   {
    "chunk_id": 927,
    "text": "o accurately identify the correct answer from these candidates. Extensive experiments on three standard MMKG benchmarks demonstrate HERGC's effectiveness and robustness, achieving superior performance over existing methods."
   },
   {
    "chunk_id": 727,
    "text": "red representations. Second, a dual-axis preference alignment objective coordinates the two stages: horizontally, a compact aggregation term reorganizes dozens of pairwise objectives over heterogeneous prior signals into bidirectional preference evidence; vertically, a cross-stage consistency term transfers downstream pairwise preferences to the upstream fusion score. Third, we introduce attribute group-relative regularization, which computes relative advantages and normalizes policy updates wit"
   },
   {
    "chunk_id": 1228,
    "text": "odels to match the performance of models with significantly larger representations, while being up to 14x faster and requiring 54x less memory. Our findings show that GQR effectively pushes the Pareto frontier for performance and efficiency in multimodal retrieval. We release our code at this https URL"
   }
  ],
  "jid": "IA33"
 },
 {
  "query": "评测/课程面虽有four_arm_verdict却被称为有路没人走，这条唯一调用路径是什么？而确认电池里pe_premium与dupont等失分为何触发闸门FAIL，瓶颈真在算子算术吗，对强推理代理的结论又是什么？",
  "gold_answer": "评测/课程面被标为有路但没人走，唯一调用者是_chain_four_arms.sh:175。确认电池中dupont仅5/30、pe_premium为18/30、peg为28/30，对应b=0、c=47、Δ=−0.313、McNemar p≈0，闸门FAIL，vol学生错2/30也超限；失分集中在选错行或选不全，不是算子算术错。当前7B瓶颈是指认实体/选行；对强推理代理并无超越，所谓计算面超越只能作为相对i问财产品的描述性结论。",
  "contexts": [
   {
    "chunk_id": 98,
    "text": "ictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Taken together, these findings reveal a systematic trade-off introduced by contrastive learning for retrievers: gains in semantic retrieval are paid for with losses in parametric factual knowledge......"
   },
   {
    "chunk_id": 235,
    "text": "provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning."
   },
   {
    "chunk_id": 97,
    "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
   },
   {
    "chunk_id": 1501,
    "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
   },
   {
    "chunk_id": 1434,
    "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
   },
   {
    "chunk_id": 1133,
    "text": "only has to search over a reduced subset of the full space of policies, requiring less data than offline FT."
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 281,
    "text": "PE estimates each model's unique position-bias distribution. It then redistributes the answer slot according to the inverse-bias distribution, thereby equalizing the lucky-rate, the probability of selecting the correct answer by chance. Furthermore, it prevents semantically similar distractors from being placed adjacent to the answer, thereby blocking near-miss guesses based on superficial proximity cues. Across multiple benchmark experiments, SCOPE consistently outperformed existing debiasing m"
   },
   {
    "chunk_id": 777,
    "text": "led perturbations including synonym replacement, co-hyponym substitution, and strategic removal. Our analysis across four flagship models, seven widely-adopted prompts, and multiple task domains reveals four key findings: (1) Task-specific word hierarchies exist where mathematical problems prioritize \"step-by-step\" while reasoning tasks favor \"think\"; (2) Proprietary models show superior alignment with human intuitions compared to open-source alternatives; (3) Nouns dominate importance rankings,"
   },
   {
    "chunk_id": 861,
    "text": "somorphism-invariant link-level functions over KGs. Empirically, Flock perfectly solves our new diagnostic dataset Petals where current KGFMs fail, and achieves state-of-the-art performances on entity- and relation prediction tasks on 54 KGs from diverse domains."
   }
  ],
  "jid": "IA34"
 },
 {
  "query": "采用可证等价的批处理方案时，行序、分组方式以及 loss 归一必须满足什么条件，且 k 应按什么顺序尝试；交易端等待成交和追价又受怎样的默认时长与次数限制？",
  "gold_answer": "批处理方案要求行序与分组逐字不变，loss 按非 pad token 归一，从而与 batch=1 的 16 行均值数学等价；先试 k=2，只有 k=2 不 OOM 且显存有余时才考虑 k≥4。交易端默认等待 90 秒、最多重报价 1 次，即约 3 分钟。",
  "contexts": [
   {
    "chunk_id": 683,
    "text": "k (UMNN), which can learn arbitrary monotonic functions with great modeling power. This approach significantly relaxes the constraints on the calibrator, improving its flexibility and expressiveness while avoiding excessively distorting the original predictions by requiring monotonicity. Furthermore, to optimize this highly flexible network for calibration, we introduce a novel additional loss function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a necessary condition for achie"
   },
   {
    "chunk_id": 671,
    "text": "In recommendation systems, the traditional multi-stage paradigm, which includes retrieval and ranking, often suffers from information loss between stages and diminishes performance. Recent advances in generative models, inspired by natural language processing, suggest the potential for unifying these stages to mitigate such loss. This paper presents the Unified Generative Recommendation Framework (UniGRF), a novel approach that integrates retrieval and ranking into a single generative model. By"
   },
   {
    "chunk_id": 539,
    "text": "ken in the cross-entropy loss computation. The proposed methodology is agnostic to architecture and decoding algorithms and orthogonal to other inference-time techniques to control the generation length. We tested it with encoder-decoder and modern GPT-style LLMs, and show that this method can control generation length, often without affecting the quality of the summary."
   },
   {
    "chunk_id": 1382,
    "text": "n-learned compression achieves substantial index size reduction, even on up to 100M passages, with statistically insignificant performance loss. However, selecting the optimal compression method remains challenging, as performance varies across models. Such variability highlights the necessity of CoRECT to enable consistent comparison and informed selection of compression methods. All code, data, and results are available on GitHub and HuggingFace."
   },
   {
    "chunk_id": 699,
    "text": "entary components. A candidate aggregation encoder summarizes offline candidate embeddings using K-means clustering and conditions the LLM on compact global candidate information; ranking then uses inner-product scores with cached candidate embeddings. A graph-based test-time scaling mechanism allocates additional inference computation to partition-conditioned query embeddings and ensembles their ranking scores. This separates the ability to score large candidate pools from the use of additional"
   },
   {
    "chunk_id": 112,
    "text": "ion over the top-k blocks and produces a bounded residual correction to block scores. TIR introduces only a small number of parameters and operates on top-k blocks, keeping query-time overhead low. Experiments on long-document reranking benchmarks (TREC DL and MLDR-zh) show that block representations substantially improve over single-vector encoders, and TIR provides consistent additional gains over strong long-document reranking baselines while maintaining practical reranking latency. For examp"
   },
   {
    "chunk_id": 1396,
    "text": "Variations in Relevance Judgments and the Shelf Life of Test Collections"
   },
   {
    "chunk_id": 113,
    "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
   },
   {
    "chunk_id": 1117,
    "text": "ms, that allows better sample efficiency. Empirically, we show that our objective effectively optimizes max@k metric in off-policy scenarios, aligning the model with the Best-of-N inference strategy."
   },
   {
    "chunk_id": 375,
    "text": "essively release all loss measurements and model checkpoints through our designated repository this https URL"
   }
  ],
  "jid": "IA35"
 },
 {
  "query": "当净改善 net=b−c、且 b≤16 时，要使 net≥16 在操作上意味着干净契约面必须 16/16 全修好，同时说明此时 p 门为何恒真；这些口径的关闭是否代表可以立即启动训练，还受什么条件阻挡？",
  "gold_answer": "net≥16 等价于 c=0 且 b=16，即契约面必须 16/16 全修好；此时 p=P(Bin(16,.5)≥16)=1/65536≈1.526e-05<0.05，恒真，所以两门中 p 门冗余。关闭口径不等于启动训练，启动仍被单卡和四臂链挡着。",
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
    "chunk_id": 1506,
    "text": "What Do Named Embedding Scores Measure? A Framework for Validating Their Interpretation in Psychological Measurement"
   },
   {
    "chunk_id": 655,
    "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
   },
   {
    "chunk_id": 226,
    "text": "effectiveness of ParSeR."
   },
   {
    "chunk_id": 1515,
    "text": "arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.34377\nJournal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 \nRelated DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800"
   },
   {
    "chunk_id": 1114,
    "text": "The Best of N Worlds: Aligning Reinforcement Learning with Best-of-N Sampling via max@k Optimisation"
   },
   {
    "chunk_id": 109,
    "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
   },
   {
    "chunk_id": 1342,
    "text": "HARLF: Hierarchical Reinforcement Learning and Lightweight LLM-Driven Sentiment Integration for Financial Portfolio Optimization"
   },
   {
    "chunk_id": 1096,
    "text": "What Builds Effective In-Context Examples for Code Generation?"
   }
  ],
  "jid": "IA36"
 },
 {
  "query": "提供 20+ API 端点的 Web 服务里列出了哪些端点；配套的每月组合规则中，多空仓位和权重怎样设置，月度成本、换月成本和杠杆上限各是多少？",
  "gold_answer": "列出的端点包括 health、daemon、scheduler、trades、portfolio×2、briefing、dashboard、pipeline、search、memory_audit、miaoxiang 等。每月末按复合得分做多空各 20% 分位、等权、双向持仓；成本为 18bp/月，换月计 2bp 成本，杠杆上限 2.0，日频模拟时为 2.5。",
  "contexts": [
   {
    "chunk_id": 722,
    "text": "three formulations: pointwise relevance scoring, pairwise document comparison, and listwise ranking through windowed candidate selection. Experiments with Jev 1.13 (Jev) in the pointwise and listwise formulations show that it improves upon both BM25 and BGE-base-en-v1.5 retrieval baselines and achieves competitive ranking quality at substantially lower standardized reranking API cost than proprietary LLMs. In particular, pointwise Jev shows a clear advantage over the evaluated proprietary point"
   },
   {
    "chunk_id": 1300,
    "text": "ared three state-of-the-art methods: Latent Dirichlet Allocation (LDA), Top2Vec, and BERTopic. Our findings reveal that LDA with 20 topics produces the most interpretable results for human users and demonstrates higher robustness in topic assignments when the number of topics varies, while Top2Vec shows superior classification performance. Second, we establish a novel quantitative framework linking document sentiment to fund performance, transforming qualitative information traditionally requiri"
   },
   {
    "chunk_id": 718,
    "text": "mmerce datasets, OTTO (1.86M items) and MegaMarket (1.66M items), pool-and-resample improves test Recall@20 over tuned gBCE by 18% and 32%, respectively. When given the same matrix-multiplication cost per training step, it also outperforms top-k selection from the same pool. Compared with full softmax, it improves Recall@20 by 4--5% while using less than a quarter of its training time, with MRR@20 comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the class"
   },
   {
    "chunk_id": 630,
    "text": "mpute, but their development is not guaranteed, making reward shaping crucial for stabilizing CoT length growth; (3) Scaling verifiable reward signals is critical for RL. We find that leveraging noisy, web-extracted solutions with filtering mechanisms shows strong potential, particularly for out-of-distribution (OOD) tasks such as STEM reasoning; and (4) Core abilities like error correction are inherently present in base models, but incentivizing these skills effectively for complex tasks via RL"
   },
   {
    "chunk_id": 74,
    "text": "lysis confirms its robustness to unreliable retrieval and generalization across different scenarios, offering a scalable and cost-efficient solution for web-scale RAG applications."
   },
   {
    "chunk_id": 719,
    "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
   },
   {
    "chunk_id": 778,
    "text": "with human intuitions compared to open-source alternatives; (3) Nouns dominate importance rankings, consistently representing the majority of significant words; and (4) Word importance inversely correlates with model performance, indicating prompts have greatest impact where models struggle most. Beyond revealing these patterns, we establish the first ground-truth benchmark for prompt interpretability through 20 validation prompts with predetermined key words, where ZIP achieves 90% accuracy ve"
   },
   {
    "chunk_id": 1113,
    "text": "os, underscoring the need for more targeted research in this space. Our benchmark and code are available at: this https URL."
   },
   {
    "chunk_id": 1111,
    "text": "ge this gap, we present CrossPL, the first benchmark designed to systematically evaluate LLMs' ability to generate CPL-interoperating code. CrossPL comprises 1,982 tasks centered around IPC, covering six widely-used programming languages and seven representative CPL techniques. We construct this benchmark by (i) analyzing 19,169 multi-language GitHub repositories using 156 hand-crafted finite state machines (FSMs), and (ii) developing an LLM-based pipeline that automatically extracts CPL code sn"
   },
   {
    "chunk_id": 425,
    "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
   }
  ],
  "jid": "IA37"
 },
 {
  "query": "若各条臂都靠全量重训、没有持续学习，为避免每次加数据踩掉别的能力，回归清单原拟按哪些分域汇报，后来为何改为哪五把语料无关尺；而把算子名消歧和 read 单位归一规则套到 v8r 已存输出后，四面与留出集各是什么结果？",
  "gold_answer": "原拟同时报 A 轴、行业槽、exec_check 族、无槽题四个分域，任一分域退化超过噪声带则该臂不得宣布胜利；后因前三项分组依赖各自语料的槽位、不同版本成员不同，改为 type、id_family、pair、sub_axis、has_slot 五把语料无关尺。规则修复后离线套在 v8r 上为 A 30/30、B 40/40、C 200/200、D 50/50、OOD-test 200/200，A 修好 11 条且 0 条改坏。",
  "contexts": [
   {
    "chunk_id": 738,
    "text": "ic, improves joint satisfaction across all six MIND dual-condition groups, and transfers across five backbones and two domains without retraining."
   },
   {
    "chunk_id": 407,
    "text": "With a large fine-tuning dataset and specific data multiplicity conditions met, transformers can achieve low generalization error when tested on factual knowledge learned during pre-training but not reinforced during the fine-tuning, indicating successful knowledge extraction; 3) When the conditions are not satisfied, transformers exhibit high generalization loss, resulting in hallucinations. Our analysis includes both full fine-tuning and low-rank fine-tuning. Furthermore, our analysis offers"
   },
   {
    "chunk_id": 1133,
    "text": "only has to search over a reduced subset of the full space of policies, requiring less data than offline FT."
   },
   {
    "chunk_id": 1128,
    "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
   },
   {
    "chunk_id": 1124,
    "text": "Which Rewards Matter? Reward Selection for Reinforcement Learning under Limited Feedback"
   },
   {
    "chunk_id": 1172,
    "text": "bound in the episodic setting of $\\tilde{\\Omega}(S^2)$ showcasing the near-optimality of our algorithm with respect to the state space $S$."
   },
   {
    "chunk_id": 220,
    "text": "ce on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Furthermore, Ours outperforms other baselines by an average of 3.3, demonstrating its effectiveness."
   },
   {
    "chunk_id": 861,
    "text": "somorphism-invariant link-level functions over KGs. Empirically, Flock perfectly solves our new diagnostic dataset Petals where current KGFMs fail, and achieves state-of-the-art performances on entity- and relation prediction tasks on 54 KGs from diverse domains."
   },
   {
    "chunk_id": 472,
    "text": "CUTE: A Multilingual Dataset for Enhancing Cross-Lingual Knowledge Transfer in Low-Resource Languages"
   },
   {
    "chunk_id": 425,
    "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
   }
  ],
  "jid": "IA38"
 },
 {
  "query": "回测执行中，t+1开盘买入遇涨停或停牌最多顺延几个交易日？每日巡检里allocator的no_eligible算合法还是异常，risk_gate默认会阻断吗？",
  "gold_answer": "t+1开盘买入若遇涨停或停牌最多顺延3个交易日；每日巡检中allocator的no_eligible是合法状态，只有快照≥20且显式opt-in才可能分配；risk_gate默认处于shadow，只记录不阻断。",
  "contexts": [
   {
    "chunk_id": 1191,
    "text": "Optimistic Exploration for Risk-Averse Constrained Reinforcement Learning"
   },
   {
    "chunk_id": 64,
    "text": "LLMs are Biased Evaluators But Not Biased for Retrieval Augmented Generation"
   },
   {
    "chunk_id": 1463,
    "text": "Contrastive Prompting Enhances Sentence Embeddings in LLMs through Inference-Time Steering"
   },
   {
    "chunk_id": 730,
    "text": "Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction"
   },
   {
    "chunk_id": 732,
    "text": "genuine purchase intent, but click-space losses truncate it to a negative. We propose \\textsc{Ceos}, which extends supervision beyond the click space while keeping the serving score inside it. On a shared backbone, an auxiliary head trained on un-clicked exposures is coupled to the click path by a decomposition-consistency loss, so un-clicked orders become positive supervision for the first time; the head is dropped at inference, leaving serving unchanged. Offline, under an unchanged serving sc"
   },
   {
    "chunk_id": 731,
    "text": "Conversion rate (CVR) prediction is a core signal for ranking and billing in industrial recommenders. Current CVR models are supervised inside the click space, yet on multi-entry platforms a click is not a prerequisite for conversion: a user may skip the exposing entry and still buy the item via search, recommendation, or a detail page. We call such an order a \\emph{cross-entry order}; it reflects genuine purchase intent, but click-space losses truncate it to a negative. We propose \\textsc{Ceos}"
   },
   {
    "chunk_id": 1329,
    "text": "Interpretable LLMs for Credit Risk: A Systematic Review and Taxonomy"
   },
   {
    "chunk_id": 750,
    "text": "Query exposure and ranking fidelity in policy-controlled vector search"
   },
   {
    "chunk_id": 1360,
    "text": "Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment"
   },
   {
    "chunk_id": 519,
    "text": "Zero-Shot Strategies for Length-Controllable Summarization"
   }
  ],
  "jid": "IA39"
 },
 {
  "query": "主样本外只有 45 个月（不足 60 个月）这一限制，与检验段不足 60 日时三支命令全部返回 rc=3、零统计量如何分别处理？同时说明 mom250 的 IC t 和净 10 读数，以及 mom120 与另外两支的置换 p 差异。",
  "gold_answer": "主样本外 45 个月不足 60，改用 69 个月滚动前推替代但更差；检验段不足 60 日时 slowband、mom120、mom250 三支全部 rc=3、零统计量，保持检验段干净。mom250 的 IC t 为 +4.02、净 10 为 +8.12%，三段全正且无 2020–23 负段；mom120 是三者中唯一过置换闸的，p=0.0005，而 slow 与 mom250 的置换 p 分别为 0.0370、0.0255，说明 IC t 不等于置换 p。",
  "contexts": [
   {
    "chunk_id": 157,
    "text": "w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL"
   },
   {
    "chunk_id": 236,
    "text": "Evaluating Long-Term Memory for Long-Context Question Answering"
   },
   {
    "chunk_id": 112,
    "text": "ion over the top-k blocks and produces a bounded residual correction to block scores. TIR introduces only a small number of parameters and operates on top-k blocks, keeping query-time overhead low. Experiments on long-document reranking benchmarks (TREC DL and MLDR-zh) show that block representations substantially improve over single-vector encoders, and TIR provides consistent additional gains over strong long-document reranking baselines while maintaining practical reranking latency. For examp"
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 1009,
    "text": "n overall score of 67.0\\%, establishing a new state-of-the-art performance for open-source models and outperforming a 14B baseline by 10.2\\%. Ablation studies show temporal consistency and evidence grounding rewards jointly contribute to a 15.0\\% performance gain. Moreover, Memory-T1 maintains robustness up to 128k tokens, where baseline models collapse, proving effectiveness against noise in extensive dialogue histories. The code and datasets are publicly available at this https URL"
   },
   {
    "chunk_id": 113,
    "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
   },
   {
    "chunk_id": 706,
    "text": "available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components reduces long-tail NDCG@10 by 11.3% on Beauty and 5.4% on Toys. On both datasets, the remaining components alone outperform the leading 128 on rare targets. Across three Amazon categories, combining student and teacher scores improves NDCG@10 by 71.6% to 89.5% over the strongest baseline in each category. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher s"
   },
   {
    "chunk_id": 1423,
    "text": "The LongEval lab focuses on the evaluation of information retrieval systems over time. Two datasets are provided that capture evolving search scenarios with changing documents, queries, and relevance assessments. Systems are assessed from a temporal perspective-that is, evaluating retrieval effectiveness as the data they operate on changes. In its third edition, LongEval featured two retrieval tasks: one in the area of ad-hoc web retrieval, and another focusing on scientific article retrieval. W"
   },
   {
    "chunk_id": 752,
    "text": "nd exceeded the fraction of visits retained in every case. Median fractions relative to exhaustive search were 15.85% for visits, 34.36% for the bound and 81.90% and 92.20% for observed peaks under random placement and balanced clustering, respectively. Both peaks strictly exceeded the bound in all 45 cases where every query skipped at least one block. At equal total visits, clustering retained more reference identifiers in every case and left a higher peak in 61. Workload concentration does not"
   },
   {
    "chunk_id": 153,
    "text": "of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly improves reranking performance across different LLM backbones, increasing nDCG@10 from 32.0 to 39.7. Overall, these results highlight the value of information extraction for reranking in scientific retrieval."
   }
  ],
  "jid": "IA40"
 }
]
