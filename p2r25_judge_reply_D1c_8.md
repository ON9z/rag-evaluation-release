# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
> 判分标准（三档）：
> - score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价；允许含有 given context 支持且不与 gold_answer 矛盾的额外细节；没有实质性编造或矛盾。
> - score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，或含少量 given context 与 gold_answer 均不支持的附加说法但核心方向未错；没有实质性矛盾。
> - score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold_answer 或 given context 矛盾、编造 given context 与 gold_answer 均不支持的事实/数字/名称、无关、明确拒答或空白。
> 判定细则：
> - hallucinated_or_unsupported：仅当包含 given context 与 gold_answer 均不支持的实质性事实/数字/名称，或与二者之一矛盾；given context 支持的细节即使 gold_answer 未提及也不计为幻觉；同义改写或合理概括不算。
> - 若 candidate 的细节被 given context 支持但不见于或不同于 gold_answer，不记为 hallucination；score 以核心结论是否与 gold_answer 等价为主，并在 reason 注明该冲突。
> - missing_key_points：只列 gold_answer 中缺失的关键点，不列 gold_answer 之外的细节。
> - D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold_answer/context 对照。
> 若 given context 为空，表示生成时未提供参考上下文；仅按 gold_answer 判断，不假定外部知识。
> 请给字段：
> - both_sides (bool)：是否同时实质覆盖两侧；
> - difference_correct (bool)：关键差异/比较关系是否正确；
> - hallucinated_or_unsupported (bool)：按上述细则判定；
> - refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
> - missing_key_points (list of strings，可为空)；
> - reason (<=60字)。
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "M044",
>   "question": "VIRF 与 JEPA 世界模型在具身规划中提升可靠性的核心机制有何差异？",
>   "gold_answer": "VIRF 依托形式化安全本体，由确定性的逻辑导师向大语言模型规划器提供因果与教学反馈，使规划器能够修复不安全计划而非仅拒绝执行；JEPA 世界模型则在潜变量预测之外引入逆动力学与状态对齐，由状态对齐把连续表征锚定到对应的物理构型与运动，使表征保留与机器人控制相关的信息。前者以符号化安全约束引导规划修复，后者以物理状态约束塑造潜表征，二者从不同层面补足学习式规划缺少显式依据的问题。",
>   "context": [
>    "Variational Inference, Entropy, and Orthogonality: A Unified Theory of Mixture-of-Experts\nMixture-of-Experts models enable large language models to scale efficiently, as they only activate a subset of experts for each input. Their core mechanisms, Top-k routing and auxiliary load balancing, remain heuristic, however, lacking a cohesive theoretical underpinning to support them. To this end, we build the first unified theoretical framework that rigorously derives these practices as optimal sparse posterior approximation and prior regularization from a Bayesian perspective, while simult",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nAction-conditioned JEPA world models enable planning toward visually specified goals without reconstructing future pixels, yet latent prediction alone does not explicitly encourage the learned representations to retain information relevant to robotic control. We introduce an end-to-end JEPA world model that augments latent prediction with inverse dynamics (IDM) and state alignment (SA). While inverse dynamics discourages latent collapse and makes latent transitions informative of the actions tha",
>    "Grounding Generative Planners in Verifiable Logic: A Hybrid Architecture for Trustworthy Embodied AI\nLarge Language Models (LLMs) show promise as planners for embodied AI, but their stochastic nature lacks formal reasoning, preventing strict safety guarantees for physical deployment. Current approaches often rely on unreliable LLMs for safety checks or simply reject unsafe plans without offering repairs. We introduce the Verifiable Iterative Refinement Framework (VIRF), a neuro-symbolic architecture that shifts the paradigm from passive safety gatekeeping to active collaboration. Our core contr",
>    "Grounding Generative Planners in Verifiable Logic: A Hybrid Architecture for Trustworthy Embodied AI\nat synthesizes safety knowledge bases from real-world documents, correcting blind spots in existing benchmarks. In challenging home safety tasks, VIRF achieves a perfect 0 percent Hazardous Action Rate (HAR) and a 77.3 percent Goal-Condition Rate (GCR), which is the highest among all baselines. It is highly efficient, requiring only 1.1 correction iterations on average. VIRF demonstrates a principled pathway toward building fundamentally trustworthy and verifiably safe embodied agents.",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nToward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning"
>   ],
>   "candidate_answer": "VIRF 的可靠性主要来自神经符号协作：用可验证逻辑和从真实文档合成的安全知识库检查并迭代修正规划，从被动拦截转向主动修复，从而降低危险动作率；JEPA 世界模型则通过端到端增强潜变量预测，加入逆动力学习和状态对齐，使潜表示保留控制相关信息、避免潜空间塌缩并让动作转移更具信息量。核心差异是 VIRF 在规划安全约束与可验证修复层提升可靠性，JEPA 在表示与世界模型潜动态层强化物理/控制相关性。"
>  },
>  {
>   "jid": "M039",
>   "question": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
>   "gold_answer": "SymphonySMoE在专家之间引入社交图建模交互，并以该图结构增强token路由过程，缓解常规稀疏专家混合模型在分布偏移与数据污染下的鲁棒性问题，可嵌入XMoE和Generalist Language Model；统一理论从贝叶斯与信息论视角指出，专家表征互相关过高会形成一致性壁垒，使贪心路由在理论上无法恢复最优专家子集，而在专家特征空间施加几何正交性足以缩小NP难全局最优与多项式贪心近似之间的差距，是大规模模型的工程松弛。前者以显式交互图提升路由鲁棒性，后者以特征几何约束保障路由近似质量。",
>   "context": [
>    "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\ned robustness under data contamination. In this work, we introduce SymphonySMoE, a novel family of SMoE that introduces a social graph to model interactions among experts. This graph-based structure enhances the token routing process, addressing the robustness challenges that are inherent in conventional SMoE designs. SymphonySMoE is lightweight, modular, and integrates seamlessly with existing SMoE-based models such as the XMoE and the Generalist Language Model. We provide both theoretical anal",
>    "Variational Inference, Entropy, and Orthogonality: A Unified Theory of Mixture-of-Experts\na \"Coherence Barrier\"; when expert representations exhibit high mutual coherence, greedy routing strategies theoretically fail to recover the optimal expert subset. Importantly, we formally verify that imposing geometric orthogonality in the expert feature space is sufficient to narrow the divide between the NP-hard global optimum and polynomial-time greedy approximation. Our comparative analyses confirm orthogonality regularization as the optimal engineering relaxation for large-scale models."
>   ],
>   "candidate_answer": "专家社交图侧重以图结构建模专家之间的交互关系，并借此改进 token 路由的稳健性；专家特征空间正交正则化则侧重降低专家表示间的相互相干性，缓解“相干性壁垒”，使贪心路由更接近全局最优解。"
>  },
>  {
>   "jid": "M003",
>   "question": "在多任务模型融合中，task arithmetic 与 OTMF 基于任务向量进行操作的方式有何不同？",
>   "gold_answer": "task arithmetic在非线性Transformer上通过对任务向量加权求和实现多任务学习与遗忘，理论上证明任务取反可从无关或矛盾任务中卸载单一任务，恰当选择线性系数可保证域外泛化，且结论同时适用于稠密参数与低秩近似；OTMF指出权重空间插值会造成特征分布偏移并损害任务知识，转而通过最优传输规划为任务向量发现共同掩码，选择性提取可迁移且与任务无关的成分并保留各任务独特结构，还支持无需重访旧任务的持续融合。前者依靠线性组合及任务关系与系数条件，后者依靠最优传输掩码对齐。",
>   "context": [
>    "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers\nTask arithmetic refers to editing the pre-trained model by adding a weighted sum of task vectors, each of which is the weight update from the pre-trained model to fine-tuned models for certain tasks. This approach recently gained attention as a computationally efficient inference method for model editing, e.g., multi-task learning, forgetting, and out-of-domain generalization capabilities. However, the theoretical understanding of why task vectors can execute various conceptual operations remain",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nOTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal transport theory to address the distribution shift that arises from naive parameter interpolation. Instead of directly aggregating features or weights, OTMF aligns the semantic geometry of task-specific models by discovering common masks applied to task vectors through optimal transport plans. These masks selectively extract transferable and task-agnostic components while preserving the unique struct",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nber of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and results show that OTMF achieves state-of-the-art performance in terms of both accuracy and efficiency. These findings highlight the practical and theoretical value of our approach to model merging.",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nMerging models fine-tuned for different tasks into a single unified model has become an increasingly important direction for building versatile, efficient multi-task systems. Existing approaches predominantly rely on parameter interpolation in weight space, which we show introduces significant distribution shift in the feature space and undermines task-specific knowledge. In this paper, we propose OTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal tra",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nsks selectively extract transferable and task-agnostic components while preserving the unique structural identities of each task. To ensure scalability in real-world settings, OTMF further supports a continual fusion paradigm that incrementally integrates each new task vector without revisiting previous ones, maintaining a bounded memory footprint and enabling efficient fusion across a growing number of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and r"
>   ],
>   "candidate_answer": "task arithmetic 直接把各任务向量按权重相加来编辑预训练权重，属于权重空间中的加权和操作；OTMF 不直接聚合权重，而是借助最优传输发现作用于任务向量的共同掩码，选择性提取可迁移、任务无关成分并保留各任务的独特结构，从而减少直接参数插值带来的分布偏移，并支持持续融合。"
>  },
>  {
>   "jid": "M026",
>   "question": "未观测混杂下的离线策略学习与运行时混杂下的反事实保形预测在推断有效性保证上有何差异？",
>   "gold_answer": "离线策略学习采用因果敏感性分析，推导半参数有效的价值函数紧界估计量，避开基于逆倾向加权结果的不稳定极小极大优化，并给出最优抗混杂策略；反事实保形预测则在目标人群仅测得部分混杂因素时，利用去偏机器学习构建预测区间，达到所需覆盖率且收敛更快。二者的有效性保证分别落在策略价值紧界与策略最优性、以及反事实结果的区间覆盖上。",
>   "context": [],
>   "candidate_answer": "未观测混杂下的离线策略学习要估计策略值或策略，混杂会破坏可识别性，通常只能在强假设下给出一致性/无偏性，或退化为部分识别边界，难有分布无关保证；运行时混杂下的反事实保形预测不保证策略值可识别，而是对反事实结果构造预测区间，在可交换、校准等条件下提供有限样本覆盖保证，保证的是区间覆盖有效性而非因果无偏估计。"
>  },
>  {
>   "jid": "M002",
>   "question": "PriorPair 与 CoVE 对视频语言模型答案可靠性的检验，共同揭示了视觉证据与模型得分之间的什么关系？",
>   "gold_answer": "PriorPair 把与先验一致的事件和语义匹配但违背先验的对应事件配对，借此检验模型在视觉证据与语义预期冲突时是否仍按预期作答；CoVE 则改动视频中影响答案的对象、外观和场景文字而保留其余内容，比较微调前后在原题与改动版本上的表现，发现接触原题会提高原题得分却降低改动版本得分。两者共同表明，视频语言模型的回答与基准得分可能由语义先验或题目记忆支撑，而非随视觉证据变化，因此高分并不等于真正理解了视频内容。",
>   "context": [
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nfailures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's output distribution becomes nearly invariant to whether it is shown a real video or random noise, making visual evidence effectively causally inert. We further carry out mechanistic probes to identify where these failures arise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verifie",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\n. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video sycophancy, language-only shortcuts, and temporal expectation bias. Together, they test whether models encode basic video signals, combine evidence across frames, and preserve visual evidence against user assertions, language cues, and learned event expectations. Across 12 VidLMs we find systematic failures along both pathways, with most models falling below chance on the binary and six-way probes",
>    "Seeing or Remembering? Counterfactual Video Edits Reveal the Effects of Data Contamination on Video-LLMs\nA video-language model can achieve higher accuracy on benchmark questions previously seen during fine-tuning while becoming less accurate when the visual evidence needed to answer them changes. We study this behavior through controlled benchmark exposure and counterfactual video editing. We introduce CoVE (Counterfactual Video Editing), a set of workflows for modifying answer-critical objects, appearance, and scene text while aiming to preserve unrelated content. We evaluate models before and af",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible evaluation of multimodal reliability.",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nVideo-Language Models (VidLMs) achieve strong benchmark scores, yet these scores often hide whether models use the video at all. We show that VidLM failures follow two pathways: some visual signals are never reliably encoded, while others are encoded but overridden by model priors. We introduce REVEAL, a diagnostic stress-test benchmark for quantifying when and why VidLMs under-use visual evidence. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video"
>   ],
>   "candidate_answer": "可确认 CoVE 的反事实视频编辑显示：模型可能在曾见过的基准题上得分更高，但当回答所需视觉证据被改变时准确率下降，说明得分可能由数据暴露或记忆而非视觉证据支撑。我无法确认 PriorPair 的具体结果，因此不能确认二者共同揭示的关系；就 CoVE 而言，视觉证据与得分并非稳定一致，得分高低不足以证明模型使用了视觉证据。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "M044",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧核心机制及安全修复层与潜表征层差异均有覆盖，细节有上下文支持。"
  },
  {
    "jid": "M039",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分社交图改路由鲁棒性与正交约束缓解相干性、保障贪婪近似。"
  },
  {
    "jid": "M003",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确概括task arithmetic加权求和与OTMF最优传输掩码融合及关键差异。"
  },
  {
    "jid": "M026",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "离线策略学习采用因果敏感性分析",
      "推导半参数有效的价值函数紧界估计量",
      "避免基于逆倾向加权结果的不稳定极小极大优化",
      "给出最优抗混杂策略",
      "反事实保形预测利用去偏机器学习构建区间",
      "达到所需覆盖率且收敛更快"
    ],
    "reason": "比较层次大致正确，但遗漏具体方法、最优策略与收敛优势，并加入未支持的有限样本等条件。"
  },
  {
    "jid": "M002",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "PriorPair通过先验一致与违背先验事件配对检验冲突时是否仍按预期作答",
      "二者共同表明语义先验或题目记忆可支撑得分而非视觉证据",
      "高分不等于真正理解视频内容"
    ],
    "reason": "仅覆盖CoVE一侧并明确称无法确认PriorPair及二者共同关系，缺另一侧核心结论。"
  }
]
