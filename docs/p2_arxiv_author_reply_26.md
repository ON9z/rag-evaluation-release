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
> ===== AR351 =====
> [文本1]
> ed separately through supervised fine-tuning, which can lead to misalignments between the objectives of individual components and the overarching aim of generating accurate answers. Although recent efforts have explored using reinforcement learning (RL) to optimize specific RAG components, these approaches often focus on simple pipelines with only two components or do not adequately address the complex interdependencies and collaborative interactions among the modules. To overcome these limitati
> [文本2]
> ynthetic long-context dialogues annotated for question-answering tasks that require diverse reasoning strategies. We analyse full-context prompting, semantic memory through retrieval-augmented generation and agentic memory, episodic memory through in-context learning, and procedural memory through prompt optimization. Our findings show that memory-augmented approaches reduce token usage by over 90% while maintaining competitive accuracy. Memory architecture complexity should scale with model cap
> 
> ===== AR352 =====
> [文本1]
> 44.41% and 50.01% to 57.5% on the AmaSQuAD development dataset. Moreover, the model demonstrates improvement on the human-curated AmQA dataset, increasing the F1 score from 67.80% to 68.80% and the exact match score from 52.50% to 52.66%.The AmaSQuAD dataset is publicly available Datasets
> [文本2]
> Toward Evaluative Thinking: Meta Policy Optimization with Evolving Reward Models
> 
> ===== AR353 =====
> [文本1]
> remain significant gaps in our knowledge for control settings like reinforcement learning where an agent must interact directly with a shifting environment. Karbasi et. al show that with access to a generative model of an environment with $S$ states and $A$ actions (the RL 'batch setting'), replicably learning a near-optimal policy costs only $\tilde{O}(S^2A^2)$ samples. On the other hand, the best upper bound without a generative model jumps to $\tilde{O}(S^7 A^7)$ [Eaton et al. (2024)] due to
> [文本2]
> and its coding benchmark performance, namely the Metaproductivity-Performance Mismatch. Inspired by Huxley's concept of clade, we propose a metric (\mathrm{CMP}) that aggregates the benchmark performances of the descendants of an agent as an indicator of its potential for self-improvement. We show that, in our self-improving coding agent development setting, access to the true \mathrm{CMP} is sufficient to simulate how the Gödel Machine would behave under certain assumptions. We introduce the H
> 
> ===== AR354 =====
> [文本1]
> Prompting a Weighting Mechanism into LLM-as-a-Judge in Two-Step: A Case Study
> [文本2]
> arXiv:2612.34377 [cs.CL] 
> (or arXiv:2612.34377v1 [cs.CL] for this version)  
>  https://doi.org/10.48550/arXiv.2612.34377
> Journal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 
> Related DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800
> 
> ===== AR355 =====
> [文本1]
> Lighting the Way for BRIGHT: Reproducible Baselines with Anserini, Pyserini, and RankLLM
> [文本2]
> This paper presents the third edition of the LongEval Lab, part of the CLEF 2025 conference, which continues to explore the challenges of temporal persistence in Information Retrieval (IR). The lab features two tasks designed to provide researchers with test data that reflect the evolving nature of user queries and document relevance over time. By evaluating how model performance degrades as test data diverge temporally from training data, LongEval seeks to advance the understanding of temporal
> 
> ===== AR356 =====
> [文本1]
> s gain at equal thinking length, with no retraining and no extra attention KV memory per token
> [文本2]
> Chain-of-thought (CoT) reasoning boosts large language models' (LLMs) performance on complex tasks but faces two key limitations: a lack of reliability when solely relying on LLM-generated reasoning chains and lower reasoning performance from natural language prompts compared with code prompts. To address these issues, we propose CoT-RAG, a novel reasoning framework with three key designs: (i) Knowledge Graph-driven CoT Generation, featuring knowledge graphs to modulate reasoning chain generatio
> 
> ===== AR357 =====
> [文本1]
> genuine purchase intent, but click-space losses truncate it to a negative. We propose \textsc{Ceos}, which extends supervision beyond the click space while keeping the serving score inside it. On a shared backbone, an auxiliary head trained on un-clicked exposures is coupled to the click path by a decomposition-consistency loss, so un-clicked orders become positive supervision for the first time; the head is dropped at inference, leaving serving unchanged. Offline, under an unchanged serving sc
> [文本2]
> ss 12 general datasets while using as low as half the total training tokens. We find that simply increasing sufficiently diverse text-only data enables transfer of instruction following ability and domain knowledge across modalities while being more efficient than the vision-language approach.
> 
> ===== AR358 =====
> [文本1]
> Metric Calculating Benchmark: Code-Verifiable Complicate Instruction Following Benchmark for Large Language Models
> [文本2]
> surprising beyond popularity effects. Furthermore, a sparse motif-enhanced graph view is formed from retained closures and inte grated with a LightGCN-style recommendation backbone. Furthermore, it is optimized with a ranking loss and graph contrastive regularization. The proposed method preserves useful higher-order motif signals while reducing noisy signals from popular items with the help of comparing each and every motif structure with a degree-preserving null model.
> 
> ===== AR359 =====
> [文本1]
> t the language and the instance level. For this purpose, we introduce cross-lingual alignment metrics such as the Discriminative Alignment Index (DALI) to quantify the alignment at an instance level for discriminative tasks. Through experiments on three natural language understanding tasks (Belebele, XStoryCloze, XCOPA), and machine translation, we find that while cross-lingual alignment metrics strongly correlate with task accuracy at the language level, the sample-level alignment often fails t
> [文本2]
> SLMEval: Entropy-Based Calibration for Human-Aligned Evaluation of Large Language Models
> 
> ===== AR360 =====
> [文本1]
> ACD), that enhances the reliability of LLMs by iteratively refining prompts. Our method follows three sequential steps - bias determination, bias analysis, and cognitive debiasing - to iteratively mitigate potential cognitive biases in prompts. We evaluate SACD on finance, healthcare, and legal decision-making tasks using both open-weight and closed-weight LLMs. Compared to advanced prompt engineering methods and existing cognitive debiasing techniques, SACD achieves the lowest average bias scor
> [文本2]
> esentation learning.
> 
> ===== AR361 =====
> [文本1]
> Large language models (LLMs) exhibit distinct and consistent personalities that greatly impact trust and engagement. While this means that personality frameworks would be highly valuable tools to characterize and control LLMs' behavior, current approaches remain either costly (post-training) or brittle (prompt engineering). Probing and steering via linear directions has recently emerged as a cheap and efficient alternative. In this paper, we investigate whether linear directions aligned with the
> [文本2]
> fectively. Based on our findings, we propose two methods: 1) low-rank language-specific embedding at the encoder, and 2) language-specific contrastive learning of the representation at the decoder. The experimental results on Europarl-15, TED-19, and OPUS-100 datasets show that our methods substantially enhance the performance of zero-shot translations without sacrifices in supervised directions by improving language transfer capacity, thereby providing practical evidence to support our conclusi
> 
> ===== AR362 =====
> [文本1]
> cement learning, covering scaling law, framework selection, hyperparameter sensitivity, model architectures, and dataset comparisons.
> [文本2]
> oices, and performance on another bank remains untested.
> 
> ===== AR363 =====
> [文本1]
> ic, improves joint satisfaction across all six MIND dual-condition groups, and transfers across five backbones and two domains without retraining.
> [文本2]
> ncoded in their unimodal modules. Altogether, our findings indicate an advantage of multimodal models in predicting human brain activations, which reveals that modelling language and vision integration has the potential to capture the multimodal nature of human concept representations.
> 
> ===== AR364 =====
> [文本1]
> and numeric perturbation. We observe that while certain modifications severely degrade performance (with accuracy drops up to -42.1%), others surprisingly improve model accuracy by up to 35.3%, suggesting sensitivity not only to semantics but also to surface-level prompt dynamics. These findings expose the fragility and unpredictability of current reasoning systems, underscoring the need for more principles approaches to reasoning alignments and prompting robustness. We release our perturbation
> [文本2]
> ion of samples get rewards labeled -- a fundamental question arises: which samples should be labeled to maximize policy performance? We formalize this problem of reward selection for reinforcement learning from limited feedback (RLLF), introducing a new problem formulation that facilitates the study of strategies for selecting impactful rewards. Two types of selection strategies are investigated: (i) heuristics that rely on reward-free information such as state visitation and partial value funct

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "在优化检索增强生成系统时，现有强化学习方案在组件协作方面有哪些不足？针对需要多种推理策略的合成长上下文问答，记忆增强方法在 token 使用量与准确率之间取得了怎样的权衡？",
    "answer": "现有强化学习方案往往只关注仅含两个组件的简单流水线，或者未能充分处理模块间复杂的相互依赖与协作关系。实验显示，记忆增强方法可将 token 使用量减少 90% 以上，同时保持有竞争力的准确率。",
    "quote1": "these approaches often focus on simple pipelines with only two components or do not adequately address the complex",
    "quote2": "reduce token usage by over 90% while maintaining competitive accuracy."
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "模型在 AmaSQuAD 开发集以及人工整理的 AmQA 数据集上各取得了怎样的性能提升？此外，有一项以演化奖励模型进行元策略优化、聚焦评估性思维的研究，其完整标题是什么？",
    "answer": "在 AmaSQuAD 开发集上，分数从 44.41% 和 50.01% 提升到 57.5%；在人工整理的 AmQA 上，F1 从 67.80% 提升到 68.80%，精确匹配从 52.50% 提升到 52.66%。相关研究的标题为 Toward Evaluative Thinking: Meta Policy Optimization with Evolving Reward Models。",
    "quote1": "increasing the F1 score from 67.80% to 68.80% and the exact match score from 52.50% to 52.66%.",
    "quote2": "Toward Evaluative Thinking: Meta Policy Optimization with Evolving Reward Models"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "在可访问环境生成模型的强化学习批量设定中，可复现地学习近最优策略需要多少样本？受赫胥黎 clade 概念启发提出的 CMP 指标，又是通过聚合什么来表征智能体的自我改进潜力？",
    "answer": "在可访问生成模型时，所需样本量为 $\\tilde{O}(S^2A^2)$。CMP 指标聚合一个智能体所有后代在基准测试中的表现，以此作为其自我改进潜力的指标。",
    "quote1": "replicably learning a near-optimal policy costs only $\\tilde{O}(S^2A^2)$ samples.",
    "quote2": "the benchmark performances of the descendants of an agent as an indicator of its potential for self-improvement."
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "一项案例研究讨论如何在两步流程中为作为裁判的大语言模型加入加权机制，这项研究的 arXiv 编号是什么，后来发表于哪个会议论文集、页码及年份是什么？",
    "answer": "其 arXiv 编号为 arXiv:2612.34377（v1 标注为 [cs.CL]）；发表于 2025 年 Empirical Methods in Natural Language Processing 会议论文集，页码为 35551–35557。",
    "quote1": "Prompting a Weighting Mechanism into LLM-as-a-Judge in Two-Step: A Case Study",
    "quote2": "Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "名为 BRIGHT 的可复现基线论文完整标题是什么？而 CLEF 2025 的第三届 LongEval Lab 继续探讨信息检索中的哪类挑战，并设置了几项任务？",
    "answer": "论文标题为 Lighting the Way for BRIGHT: Reproducible Baselines with Anserini, Pyserini, and RankLLM。LongEval Lab 继续探讨信息检索中的时间持久性挑战，并设置两项任务。",
    "quote1": "Lighting the Way for BRIGHT: Reproducible Baselines with Anserini, Pyserini, and RankLLM",
    "quote2": "which continues to explore the challenges of temporal persistence in Information Retrieval (IR). The lab features two tasks"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "某方法在相同思考长度下取得增益时，是否需要重新训练，是否会为每个 token 增加额外注意力 KV 内存？为应对仅依赖大模型生成推理链时可靠性不足，CoT-RAG 又提出了哪项知识图谱驱动的设计？",
    "answer": "该方法无需重新训练，也不会为每个 token 增加额外注意力 KV 内存。CoT-RAG 采用知识图谱驱动的链式思维生成设计，以知识图谱调节推理链的生成。",
    "quote1": "gain at equal thinking length, with no retraining and no extra attention KV memory per token",
    "quote2": "Knowledge Graph-driven CoT Generation, featuring knowledge graphs to modulate reasoning chain"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "Ceos 如何处理未点击订单，使其成为正向监督，同时又不改变线上服务分数？另一项研究发现，用足够多样的纯文本数据能跨模态迁移什么能力与知识，并且在效率上比视觉语言方案如何？",
    "answer": "Ceos 通过一个在未点击曝光上训练、并以分解一致性损失与点击路径耦合的辅助头，使未点击订单首次成为正向监督；该辅助头在推理时被移除，因此线上服务分数保持不变。纯文本数据可迁移指令遵循能力和领域知识，而且比视觉语言方案更高效，可使用低至总训练 token 数一半的数据。",
    "quote1": "un-clicked orders become positive supervision for the first time; the head is dropped at inference, leaving serving unchanged.",
    "quote2": "increasing sufficiently diverse text-only data enables transfer of instruction following ability"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "面向大语言模型、可代码验证复杂指令遵循的基准完整名称是什么？另一项推荐方法用保留的闭合结构形成哪种图视图、接入什么风格的主干，并通过与何种零模型比较来减少热门物品噪声？",
    "answer": "基准名称为 Metric Calculating Benchmark: Code-Verifiable Complicate Instruction Following Benchmark for Large Language Models。该方法形成稀疏的 motif 增强图视图，接入 LightGCN 风格推荐主干，并通过将每种 motif 结构与保度零模型比较来减少热门物品带来的噪声信号。",
    "quote1": "Metric Calculating Benchmark: Code-Verifiable Complicate Instruction Following Benchmark for Large Language Models",
    "quote2": "a sparse motif-enhanced graph view is formed from retained closures and inte grated with a LightGCN-style recommendation backbone."
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "DALI 等跨语言对齐指标是在语言层面还是样本层面与任务准确率强相关？请一并给出那项以基于熵的校准实现大语言模型人类对齐评估的研究标题。",
    "answer": "跨语言对齐指标在语言层面与任务准确率强相关。相关研究标题为 SLMEval: Entropy-Based Calibration for Human-Aligned Evaluation of Large Language Models。",
    "quote1": "while cross-lingual alignment metrics strongly correlate with task accuracy at the language level",
    "quote2": "SLMEval: Entropy-Based Calibration for Human-Aligned Evaluation of Large Language Models"
  },
  {
    "pid": "B010",
    "usable": false,
    "reason": "关于表示学习的片段只剩“esentation learning.”，去除空白后仅 19 个字符，无法满足引用需为 20–120 个字符的要求；其内容也不足以构成自然、自包含且同时依赖两段事实的问题。"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "针对大模型人格表征，为什么线性方向探测与引导被视为更便宜且高效的替代方案？另一项翻译研究为提升零样本翻译，在编码器和解码器分别提出了哪两种方法，并在哪些数据集上验证？",
    "answer": "因为现有方法要么依赖成本较高的后训练，要么依赖脆弱的提示工程，而线性方向探测与引导提供了便宜且高效的替代方案。翻译研究提出：编码器端采用低秩语言特定嵌入，解码器端采用语言特定表示对比学习；方法在 Europarl-15、TED-19 和 OPUS-100 上验证。",
    "quote1": "current approaches remain either costly (post-training) or brittle (prompt engineering).",
    "quote2": "low-rank language-specific embedding at the encoder, and 2) language-specific contrastive learning"
  },
  {
    "pid": "B012",
    "usable": false,
    "reason": "两段内容均为残缺句，尤其“另一个 bank”缺少所属评估和 bank 身份等先行信息，无法写成让不知情读者也能理解并核验的自包含复合问题。"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "某方法在六个 MIND 双条件组中的联合满意度上表现如何，并且能否在不重新训练的情况下跨五个骨干网络和两个领域迁移？多模态模型在预测人脑激活方面显示出什么优势，这被认为对捕捉人类概念表征的哪种特性有潜力？",
    "answer": "该方法改善所有六个 MIND 双条件组的联合满意度，并可在不重新训练的情况下迁移到五个骨干网络和两个领域。多模态模型在预测人脑激活方面具有优势，建模语言与视觉整合有潜力捕捉人类概念表征的多模态性质。",
    "quote1": "improves joint satisfaction across all six MIND dual-condition groups",
    "quote2": "an advantage of multimodal models in predicting human brain activations"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "在提示扰动实验中，模型准确率最高下降和最高提升分别达到多少，这说明它对什么敏感？在有限反馈强化学习的奖励选择问题中，一类启发式策略依赖什么信息，可举出哪些例子？",
    "answer": "准确率变化可达 -42.1% 和 +35.3%，即下降最高 -42.1%、提升最高 35.3%；这说明模型不仅对语义敏感，也对表层提示动态敏感。此类启发式策略依赖与奖励无关的信息，例如状态访问和部分价值函数信息。",
    "quote1": "severely degrade performance (with accuracy drops up to -42.1%), others surprisingly improve model accuracy by up to 35.3%",
    "quote2": "heuristics that rely on reward-free information such as state visitation and partial value funct"
  }
]
