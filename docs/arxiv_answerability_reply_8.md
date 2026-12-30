# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立审稿人。给定一个旧问题、旧参考答案 gold_answer，以及从一份公开 arxiv 摘要 corpus 检索到的 top-10 上下文 chunks。请判断：**仅凭 contexts** 能否支持旧参考答案的结论？只依据给定文本，不使用外部知识或记忆。
> 定义：full=contexts 支持旧 gold_answer 全部关键 answer units/结论（实体、数值、条件，语义等价可以）；partial=支持部分 key unit 或泛结论，但缺关键条件/数值/实体，无法复现旧答；not=无支持、矛盾、或仅术语/主题重合。必须引用支持判断的 chunk_id；若 full/partial 但找不到明确支持 chunk，改 not。
> 只输出一个 ```json 代码块，数组对象：{"jid":"AA01","verdict":"full|partial|not","cited_chunk_ids":[整数],"reason":"<=50字"}。不要输出其他内容。
> 
> [
>  {
>   "query": "为什么“某族 8/8 更高”和“六轴为负”都不足以直接说明模型整体能力变强或蒸馏伤了能力？请分别说明各自的判定口径、机制解释和还缺的对照。",
>   "gold_answer": "前一组只在题面与多数口径下成立；最严的“映射·全对”口径是 6/8 更高、1/8 相等、1/8 更低。机制上，学生学的是该族的 gold 标签，不是教师能力；教师在该族本来只有 35.4%（strict）/66.7%（lenient），学生赢的是“这一族被明确教过”，不是整体更强。且 hard_ruler_v1 是 224 条的定向尺，不是 v6 卷；两尺族构成不同，v6 是 12 族×12，而本尺 magnet_collq 占 21.4%，因此这些数不得跨到 §6.2。后一组中，理由臂的 days 损失（−25 题）与已裁决的格式效应是同一件事，纯答案臂没有这个错配；所以目前只能记成“理由臂六轴为负”，不能推广成“蒸馏伤了一般能力”。判据是纯答案臂 arms_L0 在 mc4_exam_v3 上的分轴表：若只在 S1 为正、其余约 0，就是格式；若也六轴负，才是能力损失。该跑未跑，约需 12 分钟 GPU，且不在预注册三格内，须单独记。",
>   "contexts": [
>    {
>     "chunk_id": 1573,
>     "text": "ined with temperature scaling. Results show improved performance in distance-based metrics, with the calibrated soft-label model proving best overall and notably more accurate on the most ambiguous pairs. This demonstrates that modeling disagreement benefits both calibration and ranking accuracy,\nComments: | 7 pages. Published at EMNLP 2025 \nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48"
>    },
>    {
>     "chunk_id": 398,
>     "text": "orate knowledge-distillation pipelines on standard language-modeling benchmarks without adding model complexity. These results indicate that careful normalization alone can close much of the accuracy gap between ternary and full-precision LLMs, making ultra-low-bit inference practical."
>    },
>    {
>     "chunk_id": 101,
>     "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
>    },
>    {
>     "chunk_id": 902,
>     "text": "that the expressive power of KGFMs directly depends on the motifs that are used to learn the relation representations. We then observe that the most typical motifs used in the existing literature are binary, as the representations are learned based on how pairs of relations interact, which limits the model's expressiveness. As part of our study, we design more expressive KGFMs using richer motifs, which necessitate learning relation representations based on, e.g., how triples of relations intera"
>    },
>    {
>     "chunk_id": 830,
>     "text": "int types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on model behavior than system/user roles, suggesting that pretraining-derived social structures function as latent behavioral priors with potentially greater impact than post-training guardrails."
>    },
>    {
>     "chunk_id": 387,
>     "text": "rface reaches 28.92\\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.\nOverall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a"
>    },
>    {
>     "chunk_id": 454,
>     "text": "ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively."
>    },
>    {
>     "chunk_id": 525,
>     "text": "models by a substantial margin. We release LMT in four sizes (0.6B/1.7B/4B/8B) to catalyze future research and provide strong baselines for inclusive, scalable, and high-quality MMT \\footnote{\\href{this https URL}{this https URL}}."
>    },
>    {
>     "chunk_id": 14,
>     "text": "Investigating the Robustness of Retrieval-Augmented Generation at the Query Level"
>    },
>    {
>     "chunk_id": 941,
>     "text": "tance and their structural positions, the influence of semantic node types, and how graph metrics correspond to the influence of components within the explanations process."
>    }
>   ],
>   "jid": "AA57"
>  },
>  {
>   "query": "为避免用覆盖子集冒充全市场因子、并把脏数据当信号，因子闸门对覆盖率、缺失机制和数据契约各有什么要求？又与当前评测预注册文档的版本和所含条款如何对应，该文档存在什么候选不一致？",
>   "gold_answer": "覆盖率哨兵要求覆盖不低于20%；缺失机制须随机，覆盖子集不能在市值、行业或ST上有系统偏倚；数据契约要求时点宇宙、价格健全、因子有限，任一违反即视为数据bug。配套的docs/mc4-eval-preregistration-20261216.md为v1.5、时间02:20，包含样本量、阈值和judge条款，但有候选不一致。",
>   "contexts": [
>    {
>     "chunk_id": 1038,
>     "text": "ical profiles, taking into account minimal data requirements, serving as a foundational step toward lexical alignment strategies in conversational agents."
>    },
>    {
>     "chunk_id": 183,
>     "text": "roach enhances both retrieval and OpenQA performance compared to baseline models, achieving results comparable to models fine-tuned with human-labeled data."
>    },
>    {
>     "chunk_id": 1171,
>     "text": "licies with significantly fewer reward labels than full supervision, establishing reward selection as a powerful paradigm for scaling reinforcement learning in feedback-limited settings."
>    },
>    {
>     "chunk_id": 317,
>     "text": "nical <Procedure, Relation, Value> triplet. This grammar enables the systematic generation of a diverse dataset through a multi-stage, human-in-the-loop pipeline and facilitates objective verification via a transparent, programmatic engine. We release our dataset and open-source evaluation tools to facilitate further research into the controllability and reliability of LLMs."
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 179,
>     "text": "W-RAG: Weakly Supervised Dense Retrieval in RAG for Open-domain Question Answering"
>    },
>    {
>     "chunk_id": 476,
>     "text": "Improving MLLM's Document Image Machine Translation via Synchronously Self-reviewing Its OCR Proficiency"
>    },
>    {
>     "chunk_id": 205,
>     "text": "Question answering over mixed sources, like text and tables, has been advanced by verbalizing all contents and encoding it with a language model. A prominent case of such heterogeneous data is personal information: user devices log vast amounts of data every day, such as calendar entries, workout statistics, shopping records, streaming history, and more. Information needs range from simple look-ups to queries of analytical nature. The challenge is to provide humans with convenient access with sm"
>    },
>    {
>     "chunk_id": 1404,
>     "text": ". This stands in stark contrast to the hundreds of hours needed for manual collection or the thousands of dollars required for commercial database subscriptions. To foster a more inclusive research community by empowering researchers with limited resources to explore new avenues of inquiry, we share our methodology and the resulting datasets."
>    },
>    {
>     "chunk_id": 207,
>     "text": "tion of the operator tree yields a traceable answer. We further release the PerQA benchmark, with persona-based data and questions, covering a diverse spectrum of realistic user needs."
>    }
>   ],
>   "jid": "AA58"
>  },
>  {
>   "query": "新旧审计字段经适配器做往返校验时，必须确认哪些核心内容不丢失；按换手 1.0 计算，策略的每日净结果及年化是多少？",
>   "gold_answer": "往返校验须确认 dims 键、weights、evidence 数值和日期等核心数不丢失；按换手 1.0 计算，每日净结果为 −0.0054%，年化约 −1.4%。",
>   "contexts": [
>    {
>     "chunk_id": 73,
>     "text": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning"
>    },
>    {
>     "chunk_id": 1481,
>     "text": "LongEval at CLEF 2025: Longitudinal Evaluation of IR Systems on Web and Scientific Data"
>    },
>    {
>     "chunk_id": 74,
>     "text": "Current RAG retrievers are designed primarily for human readers, emphasizing complete, readable, and coherent paragraphs. However, LLMs benefit more from precise, compact, and well-structured input, which enhances reasoning quality and efficiency. Existing methods often rely on reranking or summarization to identify key sentences, but may suffer from semantic breaks and unfaithfulness. Thus, efficiently extracting and organizing answer-relevant clues from large-scale documents while reducing LLM"
>    },
>    {
>     "chunk_id": 876,
>     "text": "Concept-Level Explainability for Auditing & Steering LLM Responses"
>    },
>    {
>     "chunk_id": 77,
>     "text": "e truncated text containing the minimum sufficient clues for answering the question as fine-tuning targets, thereby enabling efficient RAG reasoning. Experiments on three QA datasets show that CompSelect improves QA performance by approximately 11\\% and reduces Total Latency and Online Latency by approximately 17\\% and 67\\% compared to various baseline methods on both LLaMA3 and Qwen3. Further analysis confirms its robustness to unreliable retrieval and generalization across different scenarios,"
>    },
>    {
>     "chunk_id": 1378,
>     "text": "Interpretable LLMs for Credit Risk: A Systematic Review and Taxonomy"
>    },
>    {
>     "chunk_id": 1043,
>     "text": "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents"
>    },
>    {
>     "chunk_id": 1471,
>     "text": "on. Using three different IR tasks we have used such randomness to examine a range of traditional statistical learning models and transformer-based learning models. While the statistical models are stable, the transformer models show huge variation as seeds are changed. In 9 of 11 cases the F1-scores (in the range 0.0--1.0) had a standard deviation of over 0.075; while 7 of 11 precision values (also in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differe"
>    },
>    {
>     "chunk_id": 826,
>     "text": "mplementation details and experimental results will be provided in future versions."
>    },
>    {
>     "chunk_id": 970,
>     "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
>    }
>   ],
>   "jid": "AA59"
>  },
>  {
>   "query": "在清单治理与判决统计的安排里，统计判决使用哪些检验/门槛、采用什么登记方式；而在按 C0 到 C3 逐级追加约束的契约阶梯中，某构念在 C3 达到哪一比例就会被判为 CONTRACT_FIXES_IT，从而不能再作靶子？",
>   "gold_answer": "统计判决采用 McNemar、净≥2σ、三值，并做预注册；某构念在 C3 达到 0.95 及以上时判为 CONTRACT_FIXES_IT，不再作靶子。",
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
>     "chunk_id": 1147,
>     "text": "h Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking both measures distinguishes gains in error detection at a fixed threshold from changes in discrimination."
>    },
>    {
>     "chunk_id": 64,
>     "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
>    },
>    {
>     "chunk_id": 291,
>     "text": "PE estimates each model's unique position-bias distribution. It then redistributes the answer slot according to the inverse-bias distribution, thereby equalizing the lucky-rate, the probability of selecting the correct answer by chance. Furthermore, it prevents semantically similar distractors from being placed adjacent to the answer, thereby blocking near-miss guesses based on superficial proximity cues. Across multiple benchmark experiments, SCOPE consistently outperformed existing debiasing m"
>    },
>    {
>     "chunk_id": 689,
>     "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
>    },
>    {
>     "chunk_id": 78,
>     "text": "lysis confirms its robustness to unreliable retrieval and generalization across different scenarios, offering a scalable and cost-efficient solution for web-scale RAG applications."
>    },
>    {
>     "chunk_id": 970,
>     "text": "ment of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks."
>    },
>    {
>     "chunk_id": 830,
>     "text": "int types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on model behavior than system/user roles, suggesting that pretraining-derived social structures function as latent behavioral priors with potentially greater impact than post-training guardrails."
>    },
>    {
>     "chunk_id": 1574,
>     "text": "arXiv:2612.34377 [cs.CL] \n(or arXiv:2612.34377v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.34377\nJournal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 \nRelated DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800"
>    }
>   ],
>   "jid": "AA60"
>  },
>  {
>   "query": "复盘里尚未突破的两处自我局限是什么：一阶矩试过几个形成期，哪类外部数据尚未接入；为了让新旧输出契约并行并避免切换 prompt/schema 后与旧冻结盲测、v9、base、PGRS 混淆，需要配合哪些机制？",
>   "gold_answer": "一阶矩只试了 4 个形成期，仓单、席位、宏观等外部数据尚未接入；需要适配器和双评分回归来支持新旧契约并行并避免混淆。",
>   "contexts": [
>    {
>     "chunk_id": 850,
>     "text": "Empirical Prompt Engineering for Construct Identification with Large Language Models"
>    },
>    {
>     "chunk_id": 1300,
>     "text": "ation and Language (cs.CL) \nCite as: | arXiv:2411.03888 [cs.CL] \n(or arXiv:2411.03888v2 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2411.03888\narXiv-issued DOI via DataCite"
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 609,
>     "text": "CriSPO: Multi-Aspect Critique-Suggestion-guided Automatic Prompt Optimization for Text Generation"
>    },
>    {
>     "chunk_id": 64,
>     "text": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation"
>    },
>    {
>     "chunk_id": 1434,
>     "text": "Dense retrieval systems have proven to be effective across various benchmarks, but require substantial memory to store large search indices. Recent advances in embedding compression show that index sizes can be greatly reduced with minimal loss in ranking quality. However, existing studies often overlook the role of corpus complexity -- a critical factor, as recent work shows that both corpus size and document length strongly affect dense retrieval performance. In this paper, we introduce CoRECT"
>    },
>    {
>     "chunk_id": 689,
>     "text": "ical applicability and scalability. Our code and data are available at https: //github.com/hustlfy123/CoT-RAG."
>    },
>    {
>     "chunk_id": 837,
>     "text": "S2LPP: Small-to-Large Prompt Prediction across LLMs"
>    },
>    {
>     "chunk_id": 1426,
>     "text": "ress this, we propose a more robust retrieval evaluation protocol designed to reduce score variation. It consists of: (1) High-Precision Scoring (HPS), which upcasts the final scoring step to higher precision to resolve tied candidates with minimal computational cost; and (2) Tie-aware Retrieval Metrics (TRM), which report expected scores, range, and bias to quantify order uncertainty of tied candidates. Our experiments test multiple models with three scoring functions on two retrieval datasets"
>    },
>    {
>     "chunk_id": 1082,
>     "text": "conversational data analysis with the \\textit{ParShift} library, and synthetic data generation and clustering using \\textit{pyclugen} and \\textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small"
>    }
>   ],
>   "jid": "AA61"
>  },
>  {
>   "query": "域枚举的金融域必查项里，交易日历之外还要覆盖哪些与复权、停牌和退市有关的内容；核对预注册中公告日未分盘前盘后的风险时，为何说所引用的 P10 诊断悬空，最接近的替代检查是什么，勘误时能否改预注册文字？",
>   "gold_answer": "金融域必查项包括交易日历、前/后/不复权及复权因子校验、停牌/复牌、ST/退市/幸存者偏差等。预注册只有一处提到 §10 的 P10 诊断，但 §10 输出契约字段清单没有任何 P10 字段，只列出 `benchmark_used` 等至 `pit_audit_pass` 的字段，所以该缓解措施在契约里没有对应字段、引用悬空；最接近的是盘前/盘中/盘后分类检查。预注册不能改字，只能勘误留底，并要求 hash 不变及勘误块说明 §10 无 P10、§1.4 悬空且预注册未改。",
>   "contexts": [
>    {
>     "chunk_id": 586,
>     "text": "Evaluating LLMs and Pre-trained Models for Text Summarization Across Diverse Datasets"
>    },
>    {
>     "chunk_id": 1414,
>     "text": "Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment"
>    },
>    {
>     "chunk_id": 589,
>     "text": "hs and limitations of these models in processing various text types."
>    },
>    {
>     "chunk_id": 886,
>     "text": "ight-fold compared to structured CoT prompting. Our findings show that domain-aligned structured prompts not only improve performance and reduce inference costs but also yield more interpretable and expert-aligned reasoning traces."
>    },
>    {
>     "chunk_id": 1391,
>     "text": "HARLF: Hierarchical Reinforcement Learning and Lightweight LLM-Driven Sentiment Integration for Financial Portfolio Optimization"
>    },
>    {
>     "chunk_id": 128,
>     "text": "A Survey of Long-Document Retrieval in the PLM and LLM Era"
>    },
>    {
>     "chunk_id": 146,
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and dataset are available at this https URL."
>    },
>    {
>     "chunk_id": 1397,
>     "text": "ependencies. The sequence model improves test macro-F1 over the averaging baseline and chunk-level attribution further shows that evidential mass concentrates on a small number of chunks, that type embeddings are used more reliably for correctly predicted sentences. For real-world quantum language processing applications in finance, future key challenges include circuit designs that avoid chunking and the design of inter-chunk fusion layers."
>    },
>    {
>     "chunk_id": 1569,
>     "text": "was ordinary among those sets. Searching the bank by name placed 5.02 target items among the first ten, against 1.31 for reassigned names and 3.29 for word counts, and at least one of an item's three highest of 42 declared names matched its recorded subjects for .816 of items, against .568 for word counts, whereas a raw embedding classified items by content better. The item bank informed model choices, and performance on another bank remains untested."
>    },
>    {
>     "chunk_id": 1406,
>     "text": "While Large Language Models have been used to produce interpretable stock forecasts, they mainly focus on analyzing textual reports but not historical price data, also known as Technical Analysis. This task is challenging as it switches between domains: the stock price inputs and outputs lie in the time-series domain, while the reasoning step should be in natural language. In this work, we introduce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning to pr"
>    }
>   ],
>   "jid": "AA62"
>  },
>  {
>   "query": "一次自动核验中，给损坏训练器做的自检应当出现哪种结果、实际又是什么结果；论文附录的行数订正里，32 与 27 多出的五条分别是什么、有没有因此删表行，整篇未被引用的读数变了吗？",
>   "gold_answer": "自检要求必须 RED，实际也为 RED，同时退出码为 0、自测 PASS。多出的五条是 C54、C68、C69、C107、C108，均已在正文拿到标签；没有删除任何表行。量具读数未变，仍为 45/1/6/0，未被引用仍为 27，属于改论文而非改表。",
>   "contexts": [
>    {
>     "chunk_id": 102,
>     "text": "ictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Taken together, these findings reveal a systematic trade-off introduced by contrastive learning for retrievers: gains in semantic retrieval are paid for with losses in parametric factual knowledge......"
>    },
>    {
>     "chunk_id": 1556,
>     "text": "form similarity-guided contrastive learning, effectively addressing the false negative separation issue. Experimental results demonstrate that the proposed \\textbf{AECL} outperforms state-of-the-art methods. If the paper is accepted, we will open-source the code."
>    },
>    {
>     "chunk_id": 362,
>     "text": "This paper investigates the logical reasoning capabilities of large language models (LLMs). For a precisely defined yet tractable formulation, we choose the conceptually simple but technically complex task of constructing proofs in Boolean logic. A trained LLM receives as input a set of assumptions and a goal, and produces as output a proof that formally derives the goal from the assumptions. Incorrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarc"
>    },
>    {
>     "chunk_id": 1118,
>     "text": "35 changed the right ones in the wrong way, and 244 differed in text. Two legally trained authors accepted the pipeline's text in all 196 sampled exact matches and 29 of 104 sampled mismatches, judging 42 errors substantive (51 by at least one).\nSubjects: | Computation and Language (cs.CL) \nCite as: | arXiv:2612.35459 [cs.CL] \n(or arXiv:2612.35459v1 [cs.CL] for this version)  \n https://doi.org/10.48550/arXiv.2612.35459\narXiv-issued DOI via DataCite (pending registration)\narXivLabs is a framewor"
>    },
>    {
>     "chunk_id": 113,
>     "text": "Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement"
>    },
>    {
>     "chunk_id": 363,
>     "text": "rrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarcity of real-world proofs. We propose an efficient, randomized procedure for synthesizing valid proofs and introduce Template Transformation, a data augmentation technique that enhances the model's ability to handle complex logical expressions. The central evaluation question is whether an LLM has indeed learned to reason. We propose tests to measure the reasoning ability of a black-box LLM. By the"
>    },
>    {
>     "chunk_id": 395,
>     "text": "An Extra RMSNorm is All You Need for Fine Tuning to 1.58 Bits"
>    },
>    {
>     "chunk_id": 101,
>     "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
>    },
>    {
>     "chunk_id": 193,
>     "text": "tasets. We perform our tests using several LLMs and manual annotation under different settings and demonstrate the constituency of both evaluations. Our results demonstrate that the Llama-3 70B Instruct model demonstrates the best results for summary evaluation, while GPT-4 is the best for answering comparative questions. All used data, code, and evaluation results are publicly available\\footnote{\\url{this https URL}}."
>    },
>    {
>     "chunk_id": 293,
>     "text": "Diagnosing Failures in Large Language Models' Answers: Integrating Error Attribution into Evaluation Framework"
>    }
>   ],
>   "jid": "AA63"
>  },
>  {
>   "query": "在说明与旧结论的关系时，哪个例外只在流动品种上成立？同时，在老师条件准确率 0.95 的情况下，为什么六个 session 中至少五个命中且 p 值低于 0.05 的符号检验在结构上难以达到？",
>   "gold_answer": "唯一例外是 E10 在流动品种上通过。该符号检验在 n=6 时只有六个 session 全部命中才能通过，因为 2/64=0.031；而在条件准确率 0.95 的现实下，任何一个饱和 session 都会带来一个负分，所以该判据结构上不可达。",
>   "contexts": [
>    {
>     "chunk_id": 101,
>     "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe this weakness, we employed GPT-4.1 to paraphrase each correct completion, creating a rewritten test set that preserved factual truth while masking lexical cues, and observed that over two-thirds of previously correct predictions flipped to wrong, reducing overall accuracy to roughly one-third of its original level. Take"
>    },
>    {
>     "chunk_id": 881,
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "chunk_id": 1559,
>     "text": "this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced, which measures the average cosine similarity of an instance to any other instance within a representative data set. We show this measure can be accurately estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we fin"
>    },
>    {
>     "chunk_id": 1472,
>     "text": "so in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices."
>    },
>    {
>     "chunk_id": 845,
>     "text": "ly depend on context, producing reliable effects in forced-choice tasks but limited influence in open-ended generation or when additional context is present in the prompt."
>    },
>    {
>     "chunk_id": 321,
>     "text": "thin a self-sustaining architecture that autonomously generates, evaluates, and refines ethical scenarios without external supervision. Our empirical results on GPT-4-Turbo and DeepSeek suggest that MoCoP effectively captures longitudinal ethical behavior, revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001) and a near-zero association with response latency (correlation rEL approximately equal to 0). These findings dem"
>    },
>    {
>     "chunk_id": 1454,
>     "text": "relevance judgments, and some have already reached the effectiveness of humans as rankers, providing evidence that test collections can expire."
>    },
>    {
>     "chunk_id": 1044,
>     "text": "Temporal reasoning over long, multi-session dialogues is a critical capability for conversational agents. However, existing works and our pilot study have shown that as dialogue histories grow in length and accumulate noise, current long-context models struggle to accurately identify temporally pertinent information, significantly impairing reasoning performance. To address this, we introduce Memory-T1, a framework that learns a time-aware memory selection policy using reinforcement learning (RL"
>    },
>    {
>     "chunk_id": 100,
>     "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's top-1 accuracy falls from 33 % to 26 %, revealing acute sensitivity to distractor volume. Statistical tests further show that, for every embedding model, cosine-similarity scores between queries and correct completions are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven large"
>    },
>    {
>     "chunk_id": 995,
>     "text": "Toward Multi-Session Personalized Conversation: A Large-Scale Dataset and Hierarchical Tree Framework for Implicit Reasoning"
>    }
>   ],
>   "jid": "AA64"
>  }
> ]

---

## 顾问答复

```json
[
  {"jid":"AA57","verdict":"not","cited_chunk_ids":[],"reason":"上下文均为无关检索摘要，未涉及8/8、六轴及蒸馏能力讨论"},
  {"jid":"AA58","verdict":"not","cited_chunk_ids":[],"reason":"上下文无覆盖率、缺失机制、数据契约或预注册版本条款"},
  {"jid":"AA59","verdict":"not","cited_chunk_ids":[],"reason":"上下文无审计字段往返校验、换手1.0或每日净结果年化"},
  {"jid":"AA60","verdict":"not","cited_chunk_ids":[],"reason":"上下文无判决检验门槛、登记方式或C0至C3契约阶梯"},
  {"jid":"AA61","verdict":"not","cited_chunk_ids":[],"reason":"上下文无一阶矩形成期、外部数据或适配器双评分回归"},
  {"jid":"AA62","verdict":"not","cited_chunk_ids":[],"reason":"上下文无金融域必查项、P10悬空或预注册勘误机制"},
  {"jid":"AA63","verdict":"not","cited_chunk_ids":[],"reason":"上下文无损坏训练器自检、C54等五条订正或量具读数"},
  {"jid":"AA64","verdict":"not","cited_chunk_ids":[],"reason":"上下文无E10例外、条件准确率0.95或六session符号检验"}
]
```
