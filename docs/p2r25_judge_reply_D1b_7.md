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
>   "jid": "M028",
>   "question": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
>   "gold_answer": "SymphonySMoE在专家之间引入社交图建模交互，并以该图结构增强token路由过程，缓解常规稀疏专家混合模型在分布偏移与数据污染下的鲁棒性问题，可嵌入XMoE和Generalist Language Model；统一理论从贝叶斯与信息论视角指出，专家表征互相关过高会形成一致性壁垒，使贪心路由在理论上无法恢复最优专家子集，而在专家特征空间施加几何正交性足以缩小NP难全局最优与多项式贪心近似之间的差距，是大规模模型的工程松弛。前者以显式交互图提升路由鲁棒性，后者以特征几何约束保障路由近似质量。",
>   "context": [
>    "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\ned robustness under data contamination. In this work, we introduce SymphonySMoE, a novel family of SMoE that introduces a social graph to model interactions among experts. This graph-based structure enhances the token routing process, addressing the robustness challenges that are inherent in conventional SMoE designs. SymphonySMoE is lightweight, modular, and integrates seamlessly with existing SMoE-based models such as the XMoE and the Generalist Language Model. We provide both theoretical anal",
>    "Variational Inference, Entropy, and Orthogonality: A Unified Theory of Mixture-of-Experts\na \"Coherence Barrier\"; when expert representations exhibit high mutual coherence, greedy routing strategies theoretically fail to recover the optimal expert subset. Importantly, we formally verify that imposing geometric orthogonality in the expert feature space is sufficient to narrow the divide between the NP-hard global optimum and polynomial-time greedy approximation. Our comparative analyses confirm orthogonality regularization as the optimal engineering relaxation for large-scale models.",
>    "XShare: Collaborative in-Batch Expert Sharing for Faster MoE Inference\nMixture-of-Experts (MoE) architectures are increasingly used to efficiently scale large language models. However, in production inference, request batching and speculative decoding significantly amplify expert activation, eroding these efficiency benefits. We address this issue by modeling batch-aware expert selection as a modular optimization problem and designing efficient greedy algorithms for different deployment settings. The proposed method, namely XShare, requires no retraining and dynami",
>    "Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling\nary preference data. Across controlled and real-world experiments, sparse MoE learns interpretable routing patterns and specialized experts. It also improves test-time personalization, and post-adaptation shifts in expert weights provide a qualitative lens for analyzing how the model adapts to personalized preferences.",
>    "Automatic Expert Discovery in LLM Upcycling via Sparse Interpolated Mixture-of-Experts\nWe present Sparse Interpolated Mixture-of-Experts (SIMoE) instruction-tuning, an end-to-end algorithm designed to fine-tune a dense pre-trained Large Language Model (LLM) into a MoE-style model that possesses capabilities in multiple specialized domains. During instruction-tuning, SIMoE automatically identifies multiple specialized experts under a specified sparsity constraint, with each expert representing a structurally sparse subset of the seed LLM's parameters that correspond to domain-speci"
>   ],
>   "candidate_answer": "专家社交图侧重以图结构显式建模专家之间的交互关系，并用它增强 token 路由的鲁棒性；专家特征空间正交正则化侧重降低专家表示间的相互相干性，缓解高相干造成的“Coherence Barrier”，使贪心路由更接近全局最优。前者强调专家关系拓扑与路由，后者强调表示几何与优化可恢复性。"
>  },
>  {
>   "jid": "M013",
>   "question": "在多任务模型融合中，task arithmetic 与 OTMF 基于任务向量进行操作的方式有何不同？",
>   "gold_answer": "task arithmetic在非线性Transformer上通过对任务向量加权求和实现多任务学习与遗忘，理论上证明任务取反可从无关或矛盾任务中卸载单一任务，恰当选择线性系数可保证域外泛化，且结论同时适用于稠密参数与低秩近似；OTMF指出权重空间插值会造成特征分布偏移并损害任务知识，转而通过最优传输规划为任务向量发现共同掩码，选择性提取可迁移且与任务无关的成分并保留各任务独特结构，还支持无需重访旧任务的持续融合。前者依靠线性组合及任务关系与系数条件，后者依靠最优传输掩码对齐。",
>   "context": [
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nber of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and results show that OTMF achieves state-of-the-art performance in terms of both accuracy and efficiency. These findings highlight the practical and theoretical value of our approach to model merging.",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nMerging models fine-tuned for different tasks into a single unified model has become an increasingly important direction for building versatile, efficient multi-task systems. Existing approaches predominantly rely on parameter interpolation in weight space, which we show introduces significant distribution shift in the feature space and undermines task-specific knowledge. In this paper, we propose OTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal tra",
>    "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers\nTask arithmetic refers to editing the pre-trained model by adding a weighted sum of task vectors, each of which is the weight update from the pre-trained model to fine-tuned models for certain tasks. This approach recently gained attention as a computationally efficient inference method for model editing, e.g., multi-task learning, forgetting, and out-of-domain generalization capabilities. However, the theoretical understanding of why task vectors can execute various conceptual operations remain",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nOTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal transport theory to address the distribution shift that arises from naive parameter interpolation. Instead of directly aggregating features or weights, OTMF aligns the semantic geometry of task-specific models by discovering common masks applied to task vectors through optimal transport plans. These masks selectively extract transferable and task-agnostic components while preserving the unique struct",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nsks selectively extract transferable and task-agnostic components while preserving the unique structural identities of each task. To ensure scalability in real-world settings, OTMF further supports a continual fusion paradigm that incrementally integrates each new task vector without revisiting previous ones, maintaining a bounded memory footprint and enabling efficient fusion across a growing number of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and r"
>   ],
>   "candidate_answer": "Task arithmetic 直接把各任务相对于预训练模型的权重更新组成任务向量，并按权重相加来编辑或合并模型；OTMF 不直接聚合权重或特征，而是利用最优传输计划发现作用于任务向量的共同掩码，选择性地提取可迁移、任务无关成分，同时保留各任务特有的结构身份，并支持不重访旧任务的持续融合。差异在于前者是任务向量的加权求和，后者是经最优传输掩码筛选后的持续融合。"
>  },
>  {
>   "jid": "M031",
>   "question": "VIRF 与 JEPA 世界模型在具身规划中提升可靠性的核心机制有何差异？",
>   "gold_answer": "VIRF 依托形式化安全本体，由确定性的逻辑导师向大语言模型规划器提供因果与教学反馈，使规划器能够修复不安全计划而非仅拒绝执行；JEPA 世界模型则在潜变量预测之外引入逆动力学与状态对齐，由状态对齐把连续表征锚定到对应的物理构型与运动，使表征保留与机器人控制相关的信息。前者以符号化安全约束引导规划修复，后者以物理状态约束塑造潜表征，二者从不同层面补足学习式规划缺少显式依据的问题。",
>   "context": [
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nhigher effective transition dimension than LeWorldModel and improves planning over IDM alone, supporting state alignment as an effective complement to inverse dynamics for robotic planning.",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nToward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nrse dynamics discourages latent collapse and makes latent transitions informative of the actions that produced them, state alignment grounds consecutive representations in their associated physical configuration and motion. Across four benchmark tasks, our model attains the highest success rates on TwoRoom (100%), PushT (98%), and OGBench-Cube (87%), while performing comparably to LeWorldModel on Reacher. Our ablation further shows that adding state alignment consistently improves planning succe",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nAction-conditioned JEPA world models enable planning toward visually specified goals without reconstructing future pixels, yet latent prediction alone does not explicitly encourage the learned representations to retain information relevant to robotic control. We introduce an end-to-end JEPA world model that augments latent prediction with inverse dynamics (IDM) and state alignment (SA). While inverse dynamics discourages latent collapse and makes latent transitions informative of the actions tha",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nReacher. Our ablation further shows that adding state alignment consistently improves planning success over IDM alone across all four tasks. Although LeWorldModel, our primary baseline, attains higher average straightening on OGBench-Cube, transition-subspace analysis shows that its transition energy is concentrated in a substantially lower-dimensional subspace. Our state-aligned model exhibits a higher effective transition dimension than LeWorldModel and improves planning over IDM alone, suppor"
>   ],
>   "candidate_answer": "可确认的是，JEPA 世界模型通过潜在预测配合逆向动力学（IDM）与状态对齐（SA）来提升具身规划可靠性：IDM 抑制潜在表示坍缩并使潜在转移包含动作信息，SA 将连续表示锚定到物理配置与运动，从而提高有效转移维度并改善规划成功率。我无法确认 VIRF 的具体核心机制，因此不能完整比较两者差异。"
>  },
>  {
>   "jid": "M024",
>   "question": "未观测混杂下的离线策略学习与运行时混杂下的反事实保形预测在推断有效性保证上有何差异？",
>   "gold_answer": "离线策略学习采用因果敏感性分析，推导半参数有效的价值函数紧界估计量，避开基于逆倾向加权结果的不稳定极小极大优化，并给出最优抗混杂策略；反事实保形预测则在目标人群仅测得部分混杂因素时，利用去偏机器学习构建预测区间，达到所需覆盖率且收敛更快。二者的有效性保证分别落在策略价值紧界与策略最优性、以及反事实结果的区间覆盖上。",
>   "context": [
>    "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding\ned machine learning framework that allows for valid prediction intervals when only a subset of confounders is measured in the target population, a common challenge referred to as runtime confounding. Grounded in semiparametric efficiency theory, we show the resulting prediction intervals achieve desired coverage rates with faster convergence compared to standard methods. Through numerous synthetic and semi-synthetic experiments, we demonstrate the utility of our proposed method.",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\ns biased estimates and thus leads to policies that can be harmful. To address this limitation, we employ causal sensitivity analysis and derive a semi-parametrically efficient estimator for a sharp bound on the value function under unobserved confounding. Our estimator has three advantages: (1) Unlike existing works, our estimator avoids unstable minimax optimization based on inverse propensity weighted outcomes. (2) Our estimator is semi-parametrically efficient. (3) We prove that our estimator"
>   ],
>   "candidate_answer": "未观测混杂下的离线策略学习通过因果敏感性分析给出价值函数的尖锐界，并提供半参数有效估计，重点是对混杂偏倚下的策略价值作界估计；运行时混杂下的反事实保形预测则侧重在仅测量部分混杂因素时构造具有目标覆盖率的有效预测区间，并具有更快收敛。"
>  },
>  {
>   "jid": "M020",
>   "question": "PriorPair 与 CoVE 对视频语言模型答案可靠性的检验，共同揭示了视觉证据与模型得分之间的什么关系？",
>   "gold_answer": "PriorPair 把与先验一致的事件和语义匹配但违背先验的对应事件配对，借此检验模型在视觉证据与语义预期冲突时是否仍按预期作答；CoVE 则改动视频中影响答案的对象、外观和场景文字而保留其余内容，比较微调前后在原题与改动版本上的表现，发现接触原题会提高原题得分却降低改动版本得分。两者共同表明，视频语言模型的回答与基准得分可能由语义先验或题目记忆支撑，而非随视觉证据变化，因此高分并不等于真正理解了视频内容。",
>   "context": [],
>   "candidate_answer": "两者共同表明模型得分与视觉证据并不等价：即使视觉证据不足、被替换或与答案矛盾，视频语言模型仍可能给出高分或高置信，得分容易受语言先验和表面线索影响，出现模型得分与视觉支持脱钩的幻觉风险。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "M028",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧核心及差异均覆盖：社交图显式交互增强路由鲁棒性，正交性降低相干并保障贪心近似。"
  },
  {
    "jid": "M013",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整覆盖任务向量加权求和与最优传输掩码筛选的差异，方向正确且无矛盾。"
  },
  {
    "jid": "M031",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "VIRF 依托符号化安全本体和确定性逻辑导师提供因果与教学反馈，使规划器修复而非仅拒绝不安全计划",
      "两者核心机制差异：前者以符号化安全约束引导规划修复，后者以物理状态约束塑造潜表征"
    ],
    "reason": "仅覆盖JEPA一侧，无法确认VIRF，遗漏符号化安全导师与规划修复机制及两侧差异。"
  },
  {
    "jid": "M024",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖离线策略价值紧界与半参数有效估计、反事实预测区间覆盖的核心差异。"
  },
  {
    "jid": "M020",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖得分与视觉证据不等价、受先验和表面线索影响的核心关系，方向正确。"
  }
]
