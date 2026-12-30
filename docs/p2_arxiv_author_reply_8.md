# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。
> 
> 规则：
> 1) 只依据给出的文本，不引入外部知识。
> 2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
> 3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
> 4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
> 5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
> 6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
> 7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
> {"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}
> 
> 
> 下面是本批源文本：
> 
> ===== AR099 =====
> [文本1]
> ls on the atomic tasks with Composable CoT data and combine them with multitask learning or model merging for better zero-shot performance on the target compositional task. Such a combined model can be further bootstrapped on a small amount of compositional data using rejection sampling fine-tuning (RFT). Results on string operations and natural language skill compositions show that training LLMs on Composable CoT outperforms multitask learning and continued fine-tuning baselines within a given
> [文本2]
> The fundamental property of Cranfield-style evaluations, that system rankings are stable even when assessors disagree on individual relevance decisions, was validated on traditional test collections. However, the paradigm shift towards neural retrieval models affected the characteristics of modern test collections, e.g., documents are short, judged with four grades of relevance, and information needs have no descriptions or narratives. Under these changes, it is unclear whether assessor disagree
> 
> ===== AR100 =====
> [文本1]
> Text Generation: A Systematic Literature Review of Tasks, Evaluation, and Challenges
> [文本2]
> se LangMark, a new human-annotated multilingual APE dataset for English translation to seven languages: Brazilian Portuguese, French, German, Italian, Japanese, Russian, and Spanish. The dataset has 206,983 triplets, with each triplet consisting of a source segment, its NMT output, and a human post-edited translation. Annotated by expert human linguists, our dataset offers both linguistic diversity and scale. Leveraging this dataset, we empirically show that Large Language Models (LLMs) with few
> 
> ===== AR101 =====
> [文本1]
> d problem into a formal planning language like the Planning Domain Definition Language (PDDL), which can call a formal solver to derive the plan in a verifiable manner. In multimodal environments, research on VLM-as-formalizer remains scarce, usually involving gross simplifications such as predefined object vocabulary or overly similar few-shot examples. In this work, we present a suite of five VLM-as-formalizer pipelines that tackle one-shot, open-vocabulary, and multimodal PDDL formalization.
> [文本2]
> , advancing transparency and governance in financial AI applications.
> 
> ===== AR102 =====
> [文本1]
> Parrot: A Training Pipeline Enhances Both Program CoT and Natural Language CoT for Reasoning
> [文本2]
> the head is dropped at inference, leaving serving unchanged. Offline, under an unchanged serving score on business~A (HoME), CEOS lifts pCVR AUC from 0.7812
> to 0.7874 and cuts its calibration deviation from 2.43\% to 1.48\%; a one-week online A/B test lifts revenue by 2.3--4.1\% and attributed GMV by 3.8--6.6\% across three businesses.
> 
> ===== AR103 =====
> [文本1]
> Existing research indicates that the output of Chain-of-Thought (CoT) is significantly affected by input perturbations. Although many methods aim to mitigate such impact by optimizing prompts, a theoretical explanation of how these perturbations influence CoT outputs remains an open area of research. This gap limits our in-depth understanding of how input perturbations propagate during the reasoning process and hinders further improvements in prompt optimization methods. Therefore, in this paper
> [文本2]
> ry-T1, a framework that learns a time-aware memory selection policy using reinforcement learning (RL). It employs a coarse-to-fine strategy, first pruning the dialogue history into a candidate set using temporal and relevance filters, followed by an RL agent that selects the precise evidence sessions. The RL training is guided by a multi-level reward function optimizing (i) answer accuracy, (ii) evidence grounding, and (iii) temporal consistency. In particular, the temporal consistency reward pr
> 
> ===== AR104 =====
> [文本1]
> LLMs are Biased Evaluators But Not Biased for Retrieval Augmented Generation
> [文本2]
> Multilingual Contextualization of Large Language Models for Document-Level Machine Translation
> 
> ===== AR105 =====
> [文本1]
> From a first-principles perspective, it may seem odd that the strongest results in foundation model fine-tuning (FT) are achieved via a relatively complex, two-stage training procedure. Specifically, one first trains a reward model (RM) on some dataset (e.g., human preferences) before using it to provide online feedback as part of a downstream reinforcement learning (RL) procedure, rather than directly optimizing the policy parameters on said dataset via offline maximum likelihood estimation. In
> [文本2]
> ined with temperature scaling. Results show improved performance in distance-based metrics, with the calibrated soft-label model proving best overall and notably more accurate on the most ambiguous pairs. This demonstrates that modeling disagreement benefits both calibration and ranking accuracy,
> Comments: | 7 pages. Published at EMNLP 2025 
> Subjects: | Computation and Language (cs.CL) 
> Cite as: | arXiv:2612.34377 [cs.CL] 
> (or arXiv:2612.34377v1 [cs.CL] for this version)  
>  https://doi.org/10.48
> 
> ===== AR106 =====
> [文本1]
> ters their vector embeddings, generates a summary for each cluster that represents a key idea in the document, and constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas.
> [文本2]
> n biomedical predictive modeling. Method: We simulated synthetic but realistic data of patients with intracranial aneurysm and experimented on the task of predicting their clinical outcome. We compared the performance of various classification approaches on tabular data versus a graph-based representation of the same data. Next, we investigated how the adopted schema for representing first individual data and second temporal data impacts predictive performances. Results: Our study illustrates th
> 
> ===== AR107 =====
> [文本1]
> f modalities. By incorporating diverse text-only data in the visual instruction tuning stage, we vary vision-language data in various controlled experiments to investigate the importance of modality in visual instruction tuning. Our comprehensive evaluation shows that the text-heavy instruction tuning approach is able to perform on-par with traditional vision-heavy mixtures on both modalities across 12 general datasets while using as low as half the total training tokens. We find that simply inc
> [文本2]
> Developing effective text summarizers remains a challenge due to issues like hallucinations, key information omissions, and verbosity in LLM-generated summaries. This work explores using LLM-generated feedback to improve summary quality by aligning the summaries with human preferences for faithfulness, completeness, and conciseness. We introduce FeedSum, a large-scale dataset containing multi-dimensional LLM feedback on summaries of varying quality across diverse domains. Our experiments show ho
> 
> ===== AR108 =====
> [文本1]
> SAPIENT: Mastering Multi-turn Conversational Recommendation with Strategic Planning and Monte Carlo Tree Search
> [文本2]
> MSA at ImageCLEF 2025 Multimodal Reasoning: Multilingual Multimodal Reasoning With Ensemble Vision Language Models
> 
> ===== AR109 =====
> [文本1]
> tomatically evaluated their answers using OCSAI tool for three criteria: Originality, Elaboration, and Flexibility. The results show that LLMs not only outperformed humans in all the assessed criteria, but did better in six out of the eight test tasks. We then computed the uniqueness of the individual answers, which showed some minor differences between humans and LLMs. Finally, we performed a short manual analysis of the dataset, which revealed that humans are more inclined towards E(extending)
> [文本2]
> level of random ranking when dealing with negation. We replicate NevIR's original experiments and evaluate newly developed state-of-the-art IR models. Our findings show that a recently emerging category-listwise Large Language Model (LLM) re-rankers-outperforms other models but still underperforms human performance. Additionally, we leverage ExcluIR, a benchmark dataset designed for exclusionary queries with extensive negation, to assess the generalisability of negation understanding. Our findin
> 
> ===== AR110 =====
> [文本1]
> %, and single-polarity controllers cannot express mixed constraints. We propose ReqSteer, which keeps the recommender frozen and delegates parsing to a Compositional Request Reader scoring attributes and constraint count via textual entailment. Because SIDs form a finite catalog trie, Cumulative Descendant Look-Ahead aggregates over real descendant items so compliant candidates survive early beam pruning, while Co-Visitation History Support addresses user-agnostic tie-breaking. Under cross-annot
> [文本2]
> Contextual Subspace Manifold Projection for Structural Refinement of Large Language Model Representations
> 
> ===== AR111 =====
> [文本1]
> g document sentiment to fund performance, transforming qualitative information traditionally requiring expert interpretation into systematic investment signals. In sentiment analysis, contrary to expectations, the general-purpose DistilBERT outperforms the finance-specific FinBERT in generating sentiment scores, demonstrating superior adaptability to diverse linguistic patterns found in hedge fund documents that extend beyond specialized financial news text. Furthermore, sentiment scores derived
> [文本2]
> essively release all loss measurements and model checkpoints through our designated repository this https URL
> 
> ===== AR112 =====
> [文本1]
> FinAI-BERT: A Transformer-Based Model for Sentence-Level Detection of AI Disclosures in Financial Reports
> [文本2]
> ool-Embed, a dense retriever, and Tool-Rank, an LLM-based reranker. Extensive experiments on ToolRet and Tool-DE demonstrate that document expansion substantially improves retrieval performance, with Tool-Embed and Tool-Rank achieving new state-of-the-art results on both benchmarks. We further analyze the contribution of individual fields to retrieval effectiveness, as well as the broader impact of document expansion on both training and evaluation. Overall, our findings highlight both the promi

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": false,
    "reason": "一段讨论组合式思维链训练与多任务学习、模型合并的效果，另一段讨论传统与现代检索测试集在评审分歧下的排名稳定性；二者缺少可自然整合且必须同时使用双方事实的问题维度。"
  },
  {
    "pid": "B002",
    "usable": false,
    "reason": "一段仅给出文本生成系统文献综述的标题，另一段介绍多语言自动后编辑数据集；能提出的问题只能分别询问综述标题和数据集信息，二者不存在必要的共同依据。"
  },
  {
    "pid": "B003",
    "usable": false,
    "reason": "一段讲多模态视觉语言模型到PDDL的形式化流程，另一段只有关于金融人工智能透明度与治理的残句，无法形成同时依赖两段具体事实的自然问题。"
  },
  {
    "pid": "B004",
    "usable": false,
    "reason": "一段介绍兼顾程序化与自然语言思维链的训练管线，另一段报告推荐系统中推理时移除模块后的离线、线上指标；除都涉及模型改进外，没有共同的评价维度。"
  },
  {
    "pid": "B005",
    "usable": false,
    "reason": "一段讨论输入扰动如何影响思维链输出及其传播，另一段介绍基于强化学习的对话历史记忆选择策略；两段任务与机制均不同，只能拆成两个独立问题。"
  },
  {
    "pid": "B006",
    "usable": false,
    "reason": "一段给出大语言模型作为评估者与用于检索增强生成时的偏差结论，另一段只是文档级机器翻译多语言语境化研究的标题；缺少可核验的共同比较点。"
  },
  {
    "pid": "B007",
    "usable": false,
    "reason": "一段讨论先训练奖励模型再进行强化学习的两阶段微调，另一段报告软标签校准对距离指标及歧义样本的作用；二者虽均涉及模型改进，但不存在自然且必要的共同问题。"
  },
  {
    "pid": "B008",
    "usable": false,
    "reason": "一段用马尔可夫链图安排摘要中的语义顺序，另一段比较颅内动脉瘤临床结局预测中的表格与图表示；仅有“图”这一表面共同词，实际用途和结论无法自然合并。"
  },
  {
    "pid": "B009",
    "usable": false,
    "reason": "一段讨论视觉指令调优中文本与视觉数据配比及训练词元数，另一段介绍用于摘要质量改进的多维大语言模型反馈数据集；目标任务不同，只能分别作答。"
  },
  {
    "pid": "B010",
    "usable": false,
    "reason": "两段分别只是多轮对话推荐系统和多模态推理系统的研究标题，既无共同评价指标，也无足以联系两者结论的具体事实。"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "在创造力评估和含否定语义的检索重排这两类任务中，大语言模型相对于人类分别表现如何？",
    "answer": "在创造力评估中，大语言模型在所有评估标准上均胜过人类，并在八项测试任务中的六项表现更好；而在含否定语义的检索重排中，类别列表式大语言模型重排器虽优于其他模型，却仍不及人类。",
    "quote1": "Originality, Elaboration, and Flexibility. The results show that LLMs not only outperformed humans in all the assessed criteria",
    "quote2": "category-listwise Large Language Model (LLM) re-rankers-outperforms other models but still underperforms human performance."
  },
  {
    "pid": "B012",
    "usable": false,
    "reason": "一段介绍冻结推荐器并解析复合请求的ReqSteer方法，另一段只是大语言模型表示结构细化研究的标题；没有可共同回答的具体事实关系。"
  },
  {
    "pid": "B013",
    "usable": false,
    "reason": "一段比较通用DistilBERT与金融专属FinBERT在基金文档情感评分中的适应性，另一段只有关于发布损失测量和模型检查点的残句；无法形成自然关联问题。"
  },
  {
    "pid": "B014",
    "usable": false,
    "reason": "一段是关于金融报告句子级AI披露检测模型的标题，另一段报告工具检索中的稠密检索器、重排器及文档扩展效果；二者应用与评价对象不同，只能机械并列询问。"
  }
]
