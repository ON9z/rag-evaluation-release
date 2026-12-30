你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从公开 arXiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
只输出一个 ```json 代码块，数组对象：{"jid":"IA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。

[
 {
  "query": "用 `--date` 重放改动前已部分跑过的历史日期时，步骤编号应如何查才不会错位，`preopen` 与 `decision` 的步数各变成多少；另外判断 WindowsApps 下的 `python.exe` 是否可用时，它的真身和版本是什么、该环境为何不是缺解释器而是缺什么库，Python311 环境里的 numpy 与 pandas 版本又是什么？",
  "gold_answer": "重放改动前已部分跑过的历史日期，编号会像既往 append-only 历史日期一样错位，因此应按 agent 名查状态，不能写死 `step_no`；此次 `preopen` 由 8 步变 9 步，`decision` 由 5 步变 6 步。WindowsApps 下的 `python.exe` 实际指向 Python 3.14.6，不是桩解释器；该环境有 numpy 2.5.0 但没有 pandas，所以先前称它为桩不准确。Python311 环境则是 numpy 2.4.6、pandas 3.0.5。",
  "contexts": [
   {
    "chunk_id": 163,
    "text": "Rankify: A Comprehensive Python Toolkit for Retrieval, Re-Ranking, and Retrieval-Augmented Generation"
   },
   {
    "chunk_id": 1145,
    "text": "in the presence of various forms of environment uncertainty. The results demonstrate that our method not only provides safer behavior but also maintains the performance. A Python implementation of our algorithm is available at \\href{this https URL}{this https URL}."
   },
   {
    "chunk_id": 1084,
    "text": "ecision making. We introduce PatchWorld, a gradient-free framework that turns offline trajectories into standalone Python world models through contrastive transition mining, parser-gated synthesis, and counterexample-guided replay repair across strictly disjoint splits. Rather than predicting the next observation with a black-box neural model, PatchWorld induces symbolic belief-state programs whose updates can be inspected, replayed, and locally patched with zero LLM calls inside the frozen pred"
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 1257,
    "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
   },
   {
    "chunk_id": 720,
    "text": "JevRerank: Typed Decision Models as Reranking Agents in Information Retrieval"
   },
   {
    "chunk_id": 769,
    "text": "longer at the median. That makes a lookup table a practical option for traffic where it meets the application's relevance target. We show how to test that choice on an existing index, using judged queries to determine where a cheaper encoder is good enough and timing the full request to see what it saves."
   },
   {
    "chunk_id": 974,
    "text": ". We release the open-source framework and dataset at this https URL."
   },
   {
    "chunk_id": 1080,
    "text": "35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors accepted the pipeline's text in all 196 sampled exact matches and 29 of 104 sampled mismatches, judging 42 errors substantive (51 by at least one).\nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.35459 [cs.CL] \n(or arXiv:2612.35459v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framewor"
   },
   {
    "chunk_id": 1042,
    "text": "GPT-4.1 Sets the Standard in Automated Experiment Design Using Novel Python Libraries"
   }
  ],
  "jid": "IA17"
 },
 {
  "query": "在逐层logit lens诊断中，判断答案位于中层的阈值是什么？用manifest校验现有schema pilot时，为何出现系统提示不一致的报错，元数据写成了哪套旧提示？",
  "gold_answer": "答案在L<20时若比随机token高≥0.5 nat，则判为中层计算；报manifest_system_mismatch是因manifest的system_prompt仍写RAW_SYSTEM旧代码提示，与raw语料里的系统提示不一致。",
  "contexts": [
   {
    "chunk_id": 283,
    "text": "Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework"
   },
   {
    "chunk_id": 66,
    "text": "listic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored and model-generated passages, emulating the \\textit{pointwise reranking phase}. The second phase involves conducting pairwise reading comprehension tests to simulate the \\textit{generation phase}. Contrary to previous findings indicating a self-preference in rating tasks, our results reveal no significant self-preferenc"
   },
   {
    "chunk_id": 636,
    "text": "ong CoT generation while maintaining accuracy through two key strategies: first, integrating reinforcement learning with a long-short adaptive group-wise reward strategy to assess prompt complexity and provide corresponding rewards; second, implementing a logit-based reasoning mode switching loss to optimize the model's initial token choice, thereby guiding the selection of the reasoning type. Evaluations on mathematical datasets demonstrate that our model can dynamically switch between long-cha"
   },
   {
    "chunk_id": 362,
    "text": "hrough extensive experiments on synthetic and language modeling tasks. Our results consistently show that attention-logit growth increases with sequence length, is mitigated by increasing the attention dimension, and is substantially reduced by explicitly modeling dense local dependencies. Furthermore, we show that this growth is driven by the density of local dependencies rather than by locality alone. More broadly, our findings suggest that explicitly modeling dense local dependencies constitu"
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 361,
    "text": "ibutor to attention-logit explosion. We demonstrate that dense local dependency patterns yield an effectively high-rank attention structure, which the low-rank parameterization of self-attention can only approximate with increasingly large logits as the sequence length grows. This logit inflation ultimately leads to training instability under low-precision arithmetic. We support this explanation through extensive experiments on synthetic and language modeling tasks. Our results consistently show"
   },
   {
    "chunk_id": 286,
    "text": "d model on AttriData, which is the first general-purpose judge model capable of simultaneously generating score, misattribution, and feedback. Extensive experiments and analyses are conducted to confirm the effectiveness and robustness of our proposed method."
   },
   {
    "chunk_id": 243,
    "text": "verall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead."
   },
   {
    "chunk_id": 359,
    "text": "Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training"
   },
   {
    "chunk_id": 1104,
    "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
   }
  ],
  "jid": "IA18"
 },
 {
  "query": "按建仓日索引的前向 h 日超额收益在给消费方使用时应平移多少，为什么不能像已经确定的已实现损益那样只平移一期；同时成本对等评测为何用教师三票均值作参考量，而不采用多数票？",
  "gold_answer": "前向 h 日超额收益在 t 时尚未实现，要到 t+h 才确定，因此应使用 shift(h)，使所用窗口在 t 收盘时刚好走完；已实现损益当期已知，才用 shift(1)。成本评测用均值是为了给教师参考量降噪，而不是给被评对象加票；若改用多数票，测的就变成降噪能力，且会让单次调用的学生因方差吃亏。",
  "contexts": [
   {
    "chunk_id": 1124,
    "text": "Which Rewards Matter? Reward Selection for Reinforcement Learning under Limited Feedback"
   },
   {
    "chunk_id": 1104,
    "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
   },
   {
    "chunk_id": 1475,
    "text": "h at no performance loss. Among other benefits, the unification via GRIT speeds up Retrieval-Augmented Generation (RAG) by > 60% for long documents, by no longer requiring separate retrieval and generation models. Models, code, etc. are freely available at this https URL."
   },
   {
    "chunk_id": 843,
    "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
   },
   {
    "chunk_id": 276,
    "text": "Recent thinking models trained with reinforcement learning and backward-checking CoT often suffer from overthinking: they produce excessively long outputs even on simple problems, wasting computation. Existing evaluations, based on token efficiency, give an incomplete view as they neglect problem difficulty and intermediate computation costs. We formalize reasoning efficiency as a relative measure between thinking and instruct models, treating instruct models as the minimal-effort baseline. A sy"
   },
   {
    "chunk_id": 1170,
    "text": "t upper bound without a generative model jumps to $\\tilde{O}(S^7 A^7)$ [Eaton et al. (2024)] due to the substantial difficulty of environment exploration. This gap raises a key question in the broader theory of replicability: Is replicable exploration inherently more expensive than batch learning? Is sample-efficient replicable RL even possible?\nIn this work, we (nearly) resolve this problem (for low-horizon tabular MDPs): exploration is not a significant barrier to replicable learning! Our main"
   },
   {
    "chunk_id": 719,
    "text": "comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates."
   },
   {
    "chunk_id": 1127,
    "text": "(i) heuristics that rely on reward-free information such as state visitation and partial value functions, and (ii) strategies pre-trained using auxiliary evaluative feedback. We find that critical subsets of rewards are those that (1) guide the agent along optimal trajectories, and (2) support recovery toward near-optimal behavior after deviations. Effective selection methods yield near-optimal policies with significantly fewer reward labels than full supervision, establishing reward selection a"
   },
   {
    "chunk_id": 1107,
    "text": "h runs use exactly 1,024 thinking tokens, looping beats matched single-pass models by 4.8 percentage points on 9B and 4.7 on 27B. With a 65K generation budget, our 27B model scores 88.3% across math,... and code, up from 86.0% for the pretrained model, with 50% fewer thinking tokens on average. On 9B, keeping separate recurrent states but sharing one attention cache preserves 91% of the second-pass gain at equal thinking length, with no retraining and no extra attention KV memory per token"
   },
   {
    "chunk_id": 113,
    "text": "er strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions."
   }
  ],
  "jid": "IA19"
 },
 {
  "query": "为什么“某族 8/8 更高”和“六轴为负”都不足以直接说明模型整体能力变强或蒸馏伤了能力？请分别说明各自的判定口径、机制解释和还缺的对照。",
  "gold_answer": "前一组只在题面与多数口径下成立；最严的“映射·全对”口径是 6/8 更高、1/8 相等、1/8 更低。机制上，学生学的是该族的 gold 标签，不是教师能力；教师在该族本来只有 35.4%（strict）/66.7%（lenient），学生赢的是“这一族被明确教过”，不是整体更强。且 hard_ruler_v1 是 224 条的定向尺，不是 v6 卷；两尺族构成不同，v6 是 12 族×12，而本尺 magnet_collq 占 21.4%，因此这些数不得跨到 §6.2。后一组中，理由臂的 days 损失（−25 题）与已裁决的格式效应是同一件事，纯答案臂没有这个错配；所以目前只能记成“理由臂六轴为负”，不能推广成“蒸馏伤了一般能力”。判据是纯答案臂 arms_L0 在 mc4_exam_v3 上的分轴表：若只在 S1 为正、其余约 0，就是格式；若也六轴负，才是能力损失。该跑未跑，约需 12 分钟 GPU，且不在预注册三格内，须单独记。",
  "contexts": [
   {
    "chunk_id": 1514,
    "text": "ined with temperature scaling. Results show improved performance in distance-based metrics, with the calibrated soft-label model proving best overall and notably more accurate on the most ambiguous pairs. This demonstrates that modeling disagreement benefits both calibration and ranking accuracy,\nComments: | 7 pages. Published at EMNLP 2025 \nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48"
   },
   {
    "chunk_id": 379,
    "text": "orate knowledge-distillation pipelines on standard language-modeling benchmarks without adding model complexity. These results indicate that careful normalization alone can close much of the accuracy gap between ternary and full-precision LLMs, making ultra-low-bit inference practical."
   },
   {
    "chunk_id": 97,
    "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
   },
   {
    "chunk_id": 864,
    "text": "that the expressive power of KGFMs directly depends on the motifs that are used to learn the relation representations. We then observe that the most typical motifs used in the existing literature are binary, as the representations are learned based on how pairs of relations interact, which limits the model's expressiveness. As part of our study, we design more expressive KGFMs using richer motifs, which necessitate learning relation representations based on, e.g., how triples of relations intera"
   },
   {
    "chunk_id": 796,
    "text": "int types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on model behavior than system/user roles, suggesting that pretraining-derived social structures function as latent behavioral priors with potentially greater impact than post-training guardrails."
   },
   {
    "chunk_id": 368,
    "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
   },
   {
    "chunk_id": 425,
    "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
   },
   {
    "chunk_id": 496,
    "text": "models by a substantial margin. We release LMT in four sizes (0.6B/1.7B/4B/8B) to catalyze future research and provide strong baselines for inclusive, scalable, and high-quality MMT \\footnote{\\href{this https URL}{this https URL}}."
   },
   {
    "chunk_id": 14,
    "text": "Investigating the Robustness of Retrieval-Augmented Generation at the Query Level"
   },
   {
    "chunk_id": 903,
    "text": "tance and their structural positions, the influence of semantic node types, and how graph metrics correspond to the influence of components within the explanations process."
   }
  ],
  "jid": "IA20"
 },
 {
  "query": "在评估行业槽相关能力时，为什么必须区分“不同题面数”和“训练行数”，并且哪些组的结果才能支持泛化？无行业槽组和污染审计语料又提示了什么？",
  "gold_answer": "因为 3 条指不同题面数，即 0045、0046、0047；训练行数却是 4，因为 norm_tax_0459 与 0045 逐字重复。所以预注册的“3 条”没过期，过期的只有“14→35”。泛化证据方面，A 组的名字逐字在训练里，不能当泛化证据；只有 B 组（名字从未出现在行业训练行）支持泛化；D 组是无行业槽，学生落后。实体数还要看 JSON 的 _entities，避免把同一实体的 N 种措辞当独立样本。v3 污染审计所用语料 magnet_corpus_v3_contract_20261026 含 102 个 (industry,sw) 槽对、280 条行业训练行。",
  "contexts": [
   {
    "chunk_id": 843,
    "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
   },
   {
    "chunk_id": 512,
    "text": "pelining. Experiments on multiple datasets belonging to different domains using ten state-of-the-art pre-trained models demonstrate that QA-prompting outperforms baseline and other state-of-the-art methods, achieving up to 29% improvement in ROUGE scores. This provides an effective and scalable solution for summarization and highlights the importance of domain-specific question selection for optimal performance."
   },
   {
    "chunk_id": 248,
    "text": "eralization, demonstrating that synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages. M3T-Bench establishes a new standard for multilingual table understanding, providing both a challenging evaluation platform and a scalable methodology for future research."
   },
   {
    "chunk_id": 838,
    "text": "Concept-Level Explainability for Auditing & Steering LLM Responses"
   },
   {
    "chunk_id": 1506,
    "text": "What Do Named Embedding Scores Measure? A Framework for Validating Their Interpretation in Psychological Measurement"
   },
   {
    "chunk_id": 404,
    "text": "Modern large language models excel in knowledge-intensive tasks, yet how transformers acquire (store) knowledge during pre-training and extract (retrieve) it during post-fine-tuning inference remains theoretically opaque. While prior theoretical work has begun to investigate these questions through the analysis of training dynamics, such studies are limited to single-layer, attention-only architectures. However, most existing studies suggest that MLPs are the most contributing components for sto"
   },
   {
    "chunk_id": 425,
    "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
   },
   {
    "chunk_id": 1501,
    "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text."
   },
   {
    "chunk_id": 1202,
    "text": "contrastive learning, while cultural awareness depends on diverse data. Two-thirds of evaluation benchmarks use translation-based approaches prioritizing semantic consistency, though recent work incorporates culturally grounded content. We find discrepancies in cross-lingual capabilities and gaps between training objectives and evaluation goals."
   },
   {
    "chunk_id": 424,
    "text": "raining datasets with a controlled proportions of contextually relevant examples. We demonstrate a strong association between training data sparsity and model performance confirming sparsity as a key bottleneck. Importantly, we reveal that improvements in one contextual phenomenon do no generalize to others. While we observe some cross-lingual transfer, it is not significantly higher between languages within the same sub-family. Finally, we propose and empirically evaluate two training strategie"
   }
  ],
  "jid": "IA21"
 },
 {
  "query": "新旧审计字段经适配器做往返校验时，必须确认哪些核心内容不丢失；按换手 1.0 计算，策略的每日净结果及年化是多少？",
  "gold_answer": "往返校验须确认 dims 键、weights、evidence 数值和日期等核心数不丢失；按换手 1.0 计算，每日净结果为 −0.0054%，年化约 −1.4%。",
  "contexts": [
   {
    "chunk_id": 69,
    "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
   },
   {
    "chunk_id": 1422,
    "text": "LongEval at CLEF 2025: Longitudinal Evaluation of IR Systems on Web and Scientific Data"
   },
   {
    "chunk_id": 70,
    "text": "Current RAG retrievers are designed primarily for human readers, emphasizing complete, readable, and coherent paragraphs. However, LLMs benefit more from precise, compact, and well-structured input, which enhances reasoning quality and efficiency. Existing methods often rely on reranking or summarization to identify key sentences, but may suffer from semantic breaks and unfaithfulness. Thus, efficiently extracting and organizing answer-relevant clues from large-scale documents while reducing LLM"
   },
   {
    "chunk_id": 838,
    "text": "Concept-Level Explainability for Auditing & Steering LLM Responses"
   },
   {
    "chunk_id": 73,
    "text": "e truncated text containing the minimum sufficient clues for answering the question as fine-tuning targets, thereby enabling efficient RAG reasoning. Experiments on three QA datasets show that CompSelect improves QA performance by approximately 11\\% and reduces Total Latency and Online Latency by approximately 17\\% and 67\\% compared to various baseline methods on both LLaMA3 and Qwen3. Further analysis confirms its robustness to unreliable retrieval and generalization across different scenarios,"
   },
   {
    "chunk_id": 1329,
    "text": "Interpretable LLMs for Credit Risk: A Systematic Review and Taxonomy"
   },
   {
    "chunk_id": 1005,
    "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
   },
   {
    "chunk_id": 908,
    "text": "study also moderates the relative impact of various time encoding on GCN performance."
   },
   {
    "chunk_id": 1417,
    "text": "on. Using three different IR tasks we have used such randomness to examine a range of traditional statistical learning models and transformer-based learning models. While the statistical models are stable, the transformer models show huge variation as seeds are changed. In 9 of 11 cases the F1-scores (in the range 0.0--1.0) had a standard deviation of over 0.075; while 7 of 11 precision values (also in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differe"
   },
   {
    "chunk_id": 792,
    "text": "mplementation details and experimental results will be provided in future versions."
   }
  ],
  "jid": "IA22"
 },
 {
  "query": "候选信号即使满足条件被提名回主书，为什么也不能直接上线，而要怎样重新验证？另外，哪个自测脚本 4/4 通过却只检验标签、不检验产生 p 值的统计量？",
  "gold_answer": "提拔比十道闸门更严，全部满足后才提名回主书，而且必须再跑一遍十道闸门；晋升等于重新回测，不是直接上线。该脚本是 `version_face_reading.py`，其 4/4 自测只咬标签不咬数，因为每个用例直接把 p 当字面量喂给 judge，产生 p 的统计量从未被坏样本碰到。",
  "contexts": [
   {
    "chunk_id": 141,
    "text": "pecifically, we introduce two novel techniques, \\emph{logic alignment} and \\emph{connective constraint}, to rerank candidate documents, thereby enhancing retrieval relevance.\nFurthermore, we construct a new dataset \\textbf{NegConstraint} including negative-constraint queries to evaluate our NS-IR's performance on such complex IR scenarios.\nOur extensive experiments demonstrate that NS-IR not only achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, bu"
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
    "chunk_id": 311,
    "text": "thin a self-sustaining architecture that autonomously generates, evaluates, and refines ethical scenarios without external supervision. Our empirical results on GPT-4-Turbo and DeepSeek suggest that MoCoP effectively captures longitudinal ethical behavior, revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001) and a near-zero association with response latency (correlation rEL approximately equal to 0). These findings dem"
   },
   {
    "chunk_id": 1044,
    "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
   },
   {
    "chunk_id": 1224,
    "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
   },
   {
    "chunk_id": 1409,
    "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
   },
   {
    "chunk_id": 1087,
    "text": "BridgeSQL: Bridging the Synthesis-Execution Gap in Text-to-SQL with Execution-Grounded Data Curation"
   },
   {
    "chunk_id": 49,
    "text": "that previous methods necessitate the additional procedure to assess the retrieval quality. Notably, RPO is the only RAG-dedicated alignment approach that quantifies the awareness of retrieval relevance in training, overcoming mathematical obstacles. Experiments on four datasets demonstrate that RPO outperforms RAG by 4-10% in accuracy without any extra component, exhibiting its robust generalization."
   },
   {
    "chunk_id": 753,
    "text": "re reference identifiers in every case and left a higher peak in 61. Workload concentration does not quantify disclosure. For a store observing exact scores and token inner products, we characterize the document geometry determined on the query span. For a separate recipient of noisy scores alone, we derive a necessary condition for independent Gaussian noise to limit distinguishability while preserving the retrieved set."
   }
  ],
  "jid": "IA23"
 },
 {
  "query": "核验清单里哪两条脚本因评测入口缺少参数而未真正运行、退出码是多少，要真正核实需补做什么；另外，COMEX 的哪一级历史数据拿不到，因而使哪项现象无法检验？",
  "gold_answer": "C152 和 C153 未真正运行，原因是 evals/run.py 缺参数、退出码为 2；要真核必须带参数跑一次评测，但本轮不做。COMEX 拿不到分钟级历史，只有日线，因此“夜盘内漂移”测不了。",
  "contexts": [
   {
    "chunk_id": 1406,
    "text": "FactIR: A Real-World Zero-shot Open-Domain Retrieval Benchmark for Fact-Checking"
   },
   {
    "chunk_id": 1409,
    "text": "ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL."
   },
   {
    "chunk_id": 343,
    "text": "RealFactBench: A Benchmark for Evaluating Large Language Models in Real-World Fact-Checking"
   },
   {
    "chunk_id": 299,
    "text": "ble portion of samples in the widely used factuality benchmarks are outdated, leading to unreliable assessments of LLM factuality. We hope our work can provide a testbed to assess the reliability of a benchmark for LLM factuality evaluation and inspire more research on the benchmark aging issue. Codes are available in this https URL."
   },
   {
    "chunk_id": 1224,
    "text": "Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization"
   },
   {
    "chunk_id": 1434,
    "text": "Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply"
   },
   {
    "chunk_id": 142,
    "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
   },
   {
    "chunk_id": 88,
    "text": "Tools are under-documented: Simple Document Expansion Boosts Tool Retrieval"
   },
   {
    "chunk_id": 190,
    "text": "CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset"
   },
   {
    "chunk_id": 1425,
    "text": "QDER: Query-Specific Document and Entity Representations for Multi-Vector Document Re-Ranking"
   }
  ],
  "jid": "IA24"
 }
]
