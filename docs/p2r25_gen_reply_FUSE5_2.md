# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的内容回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据给出的内容中可核对的信息作答，不要编造没有的事实/数字/名称；如果内容不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号，也不要评论给出了什么或缺少什么。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"P2R24C003","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "P2R24C012",
>   "question": "VIRF 与 JEPA 世界模型在具身规划中提升可靠性的核心机制有何差异？",
>   "ref": [
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nToward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning",
>    "Grounding Generative Planners in Verifiable Logic: A Hybrid Architecture for Trustworthy Embodied AI\nat synthesizes safety knowledge bases from real-world documents, correcting blind spots in existing benchmarks. In challenging home safety tasks, VIRF achieves a perfect 0 percent Hazardous Action Rate (HAR) and a 77.3 percent Goal-Condition Rate (GCR), which is the highest among all baselines. It is highly efficient, requiring only 1.1 correction iterations on average. VIRF demonstrates a principled pathway toward building fundamentally trustworthy and verifiably safe embodied agents.",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nhigher effective transition dimension than LeWorldModel and improves planning over IDM alone, supporting state alignment as an effective complement to inverse dynamics for robotic planning.",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nAction-conditioned JEPA world models enable planning toward visually specified goals without reconstructing future pixels, yet latent prediction alone does not explicitly encourage the learned representations to retain information relevant to robotic control. We introduce an end-to-end JEPA world model that augments latent prediction with inverse dynamics (IDM) and state alignment (SA). While inverse dynamics discourages latent collapse and makes latent transitions informative of the actions tha",
>    "Grounding Generative Planners in Verifiable Logic: A Hybrid Architecture for Trustworthy Embodied AI\nLarge Language Models (LLMs) show promise as planners for embodied AI, but their stochastic nature lacks formal reasoning, preventing strict safety guarantees for physical deployment. Current approaches often rely on unreliable LLMs for safety checks or simply reject unsafe plans without offering repairs. We introduce the Verifiable Iterative Refinement Framework (VIRF), a neuro-symbolic architecture that shifts the paradigm from passive safety gatekeeping to active collaboration. Our core contr"
>   ]
>  },
>  {
>   "pid": "P2R24C013",
>   "question": "在多任务模型融合中，task arithmetic 与 OTMF 基于任务向量进行操作的方式有何不同？",
>   "ref": [
>    "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers\nTask arithmetic refers to editing the pre-trained model by adding a weighted sum of task vectors, each of which is the weight update from the pre-trained model to fine-tuned models for certain tasks. This approach recently gained attention as a computationally efficient inference method for model editing, e.g., multi-task learning, forgetting, and out-of-domain generalization capabilities. However, the theoretical understanding of why task vectors can execute various conceptual operations remain",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nOTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal transport theory to address the distribution shift that arises from naive parameter interpolation. Instead of directly aggregating features or weights, OTMF aligns the semantic geometry of task-specific models by discovering common masks applied to task vectors through optimal transport plans. These masks selectively extract transferable and task-agnostic components while preserving the unique struct",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nber of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and results show that OTMF achieves state-of-the-art performance in terms of both accuracy and efficiency. These findings highlight the practical and theoretical value of our approach to model merging.",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nMerging models fine-tuned for different tasks into a single unified model has become an increasingly important direction for building versatile, efficient multi-task systems. Existing approaches predominantly rely on parameter interpolation in weight space, which we show introduces significant distribution shift in the feature space and undermines task-specific knowledge. In this paper, we propose OTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal tra",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nsks selectively extract transferable and task-agnostic components while preserving the unique structural identities of each task. To ensure scalability in real-world settings, OTMF further supports a continual fusion paradigm that incrementally integrates each new task vector without revisiting previous ones, maintaining a bounded memory footprint and enabling efficient fusion across a growing number of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and r"
>   ]
>  },
>  {
>   "pid": "P2R24C014",
>   "question": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
>   "ref": [
>    "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\ned robustness under data contamination. In this work, we introduce SymphonySMoE, a novel family of SMoE that introduces a social graph to model interactions among experts. This graph-based structure enhances the token routing process, addressing the robustness challenges that are inherent in conventional SMoE designs. SymphonySMoE is lightweight, modular, and integrates seamlessly with existing SMoE-based models such as the XMoE and the Generalist Language Model. We provide both theoretical anal",
>    "Variational Inference, Entropy, and Orthogonality: A Unified Theory of Mixture-of-Experts\na \"Coherence Barrier\"; when expert representations exhibit high mutual coherence, greedy routing strategies theoretically fail to recover the optimal expert subset. Importantly, we formally verify that imposing geometric orthogonality in the expert feature space is sufficient to narrow the divide between the NP-hard global optimum and polynomial-time greedy approximation. Our comparative analyses confirm orthogonality regularization as the optimal engineering relaxation for large-scale models.",
>    "XShare: Collaborative in-Batch Expert Sharing for Faster MoE Inference\nMixture-of-Experts (MoE) architectures are increasingly used to efficiently scale large language models. However, in production inference, request batching and speculative decoding significantly amplify expert activation, eroding these efficiency benefits. We address this issue by modeling batch-aware expert selection as a modular optimization problem and designing efficient greedy algorithms for different deployment settings. The proposed method, namely XShare, requires no retraining and dynami",
>    "Sparse Mixture-of-Experts Reward Models Learn Interpretable and Specialized Experts for Personalized Preference Modeling\nary preference data. Across controlled and real-world experiments, sparse MoE learns interpretable routing patterns and specialized experts. It also improves test-time personalization, and post-adaptation shifts in expert weights provide a qualitative lens for analyzing how the model adapts to personalized preferences.",
>    "Automatic Expert Discovery in LLM Upcycling via Sparse Interpolated Mixture-of-Experts\nWe present Sparse Interpolated Mixture-of-Experts (SIMoE) instruction-tuning, an end-to-end algorithm designed to fine-tune a dense pre-trained Large Language Model (LLM) into a MoE-style model that possesses capabilities in multiple specialized domains. During instruction-tuning, SIMoE automatically identifies multiple specialized experts under a specified sparsity constraint, with each expert representing a structurally sparse subset of the seed LLM's parameters that correspond to domain-speci"
>   ]
>  },
>  {
>   "pid": "P2R24C015",
>   "question": "未观测混杂下的离线策略学习与运行时混杂下的反事实保形预测在推断有效性保证上有何差异？",
>   "ref": [
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nEfficient and Sharp Off-Policy Learning under Unobserved Confounding",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nighted outcomes. (2) Our estimator is semi-parametrically efficient. (3) We prove that our estimator leads to the optimal confounding-robust policy. Finally, we extend our theory to the related task of policy improvement under unobserved confounding, i.e., when a baseline policy such as the standard of care is available. We show in experiments with synthetic and real-world data that our method outperforms simple plug-in approaches and existing baselines. Our method is highly relevant for decisio",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nWe develop a novel method for personalized off-policy learning in scenarios with unobserved confounding. Thereby, we address a key limitation of standard policy learning: standard policy learning assumes unconfoundedness, meaning that no unobserved factors influence both treatment assignment and outcomes. However, this assumption is often violated, because of which standard policy learning produces biased estimates and thus leads to policies that can be harmful. To address this limitation, we em",
>    "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding\ned machine learning framework that allows for valid prediction intervals when only a subset of confounders is measured in the target population, a common challenge referred to as runtime confounding. Grounded in semiparametric efficiency theory, we show the resulting prediction intervals achieve desired coverage rates with faster convergence compared to standard methods. Through numerous synthetic and semi-synthetic experiments, we demonstrate the utility of our proposed method.",
>    "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding\nDebiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding"
>   ]
>  },
>  {
>   "pid": "P2R24C016",
>   "question": "PriorPair 与 CoVE 对视频语言模型答案可靠性的检验，共同揭示了视觉证据与模型得分之间的什么关系？",
>   "ref": [
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nfailures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's output distribution becomes nearly invariant to whether it is shown a real video or random noise, making visual evidence effectively causally inert. We further carry out mechanistic probes to identify where these failures arise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verifie",
>    "From Priors to Perception: Grounding Video-LLMs in Physical Reality\nified account of these failures as Semantic Prior Dominance (SPD): semantic expectations override conflicting visual evidence. To diagnose and overcome these failures, we introduce PriorPair, a high-fidelity paired video benchmark covering both conflicts across eight physical categories. Its category-directed construction pairs prior-aligned events with semantically matched but prior-conflicting counterparts. We further propose Physics-Anchored Reasoner (PhyAR), a lightweight training framework.",
>    "Seeing or Remembering? Counterfactual Video Edits Reveal the Effects of Data Contamination on Video-LLMs\nA video-language model can achieve higher accuracy on benchmark questions previously seen during fine-tuning while becoming less accurate when the visual evidence needed to answer them changes. We study this behavior through controlled benchmark exposure and counterfactual video editing. We introduce CoVE (Counterfactual Video Editing), a set of workflows for modifying answer-critical objects, appearance, and scene text while aiming to preserve unrelated content. We evaluate models before and af",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\n. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video sycophancy, language-only shortcuts, and temporal expectation bias. Together, they test whether models encode basic video signals, combine evidence across frames, and preserve visual evidence against user assertions, language cues, and learned event expectations. Across 12 VidLMs we find systematic failures along both pathways, with most models falling below chance on the binary and six-way probes",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nVideo-Language Models (VidLMs) achieve strong benchmark scores, yet these scores often hide whether models use the video at all. We show that VidLM failures follow two pathways: some visual signals are never reliably encoded, while others are encoded but overridden by model priors. We introduce REVEAL, a diagnostic stress-test benchmark for quantifying when and why VidLMs under-use visual evidence. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R24C012",
    "answer": "VIRF 侧重用可验证逻辑与安全知识库对生成式规划器进行主动安全校验和迭代修正，把被动拒绝改为可修复的神经—符号协作，以降低危险动作并提升目标达成；JEPA 世界模型则通过动作条件潜空间预测，并加入逆动力学和状态对齐，使潜变量保留机器人控制相关信息、增强动作与状态转移的可辨识性，从而提升规划可靠性。"
  },
  {
    "pid": "P2R24C013",
    "answer": "task arithmetic 直接把各任务向量按权重相加来编辑预训练权重，属于权重空间中的加权和操作；OTMF 不直接聚合权重，而是借助最优传输发现作用于任务向量的共同掩码，选择性提取可迁移、任务无关成分并保留各任务的独特结构，从而减少直接参数插值带来的分布偏移，并支持持续融合。"
  },
  {
    "pid": "P2R24C014",
    "answer": "专家社交图侧重以图结构显式建模专家之间的交互关系，并用它增强 token 路由的鲁棒性；专家特征空间正交正则化侧重降低专家表示间的相互相干性，缓解高相干造成的“Coherence Barrier”，使贪心路由更接近全局最优。前者强调专家关系拓扑与路由，后者强调表示几何与优化可恢复性。"
  },
  {
    "pid": "P2R24C015",
    "answer": "未观测混杂下的离线策略学习主要给出半参数有效估计，并证明所得策略具有混杂鲁棒性和最优性，目标是学习/改进策略；运行时混杂下的反事实保形预测则在目标人群中只有部分混杂因素可测时，用去偏机器学习构造反事实预测区间，保证达到期望覆盖率并具有更快收敛。前者保证策略估计与决策，后者保证反事实区间覆盖。"
  },
  {
    "pid": "P2R24C016",
    "answer": "二者共同揭示：模型得分或高准确率并不等于真正利用了视觉证据。PriorPair 显示语义先验会压过冲突的视觉证据；CoVE 显示模型在见过的基准问题上得分更高，但关键视觉证据被改动后准确率反而下降，说明得分可能来自记忆或数据暴露而非当前视觉感知。"
  }
]
