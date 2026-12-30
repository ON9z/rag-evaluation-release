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
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nAction-conditioned JEPA world models enable planning toward visually specified goals without reconstructing future pixels, yet latent prediction alone does not explicitly encourage the learned representations to retain information relevant to robotic control. We introduce an end-to-end JEPA world model that augments latent prediction with inverse dynamics (IDM) and state alignment (SA). While inverse dynamics discourages latent collapse and makes latent transitions informative of the actions tha",
>    "Grounding Generative Planners in Verifiable Logic: A Hybrid Architecture for Trustworthy Embodied AI\nure that shifts the paradigm from passive safety gatekeeping to active collaboration. Our core contribution is a tutor-apprentice dialogue where a deterministic Logic Tutor, grounded in a formal safety ontology, provides causal and pedagogical feedback to an LLM planner. This enables intelligent plan repairs rather than mere avoidance. We also introduce a scalable knowledge acquisition pipeline that synthesizes safety knowledge bases from real-world documents, correcting blind spots in existing"
>   ]
>  },
>  {
>   "pid": "P2R24C013",
>   "question": "在多任务模型融合中，task arithmetic 与 OTMF 基于任务向量进行操作的方式有何不同？",
>   "ref": [
>    "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers\ne each task is a binary classification problem based on a discriminative pattern. We theoretically prove the effectiveness of task addition in simultaneously learning a set of irrelevant or aligned tasks, as well as the success of task negation in unlearning one task from irrelevant or contradictory tasks. Moreover, we prove the proper selection of linear coefficients for task arithmetic to achieve guaranteed generalization to out-of-domain tasks. All of our theoretical results hold for both den",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nOTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal transport theory to address the distribution shift that arises from naive parameter interpolation. Instead of directly aggregating features or weights, OTMF aligns the semantic geometry of task-specific models by discovering common masks applied to task vectors through optimal transport plans. These masks selectively extract transferable and task-agnostic components while preserving the unique struct"
>   ]
>  },
>  {
>   "pid": "P2R24C014",
>   "question": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
>   "ref": [
>    "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\ned robustness under data contamination. In this work, we introduce SymphonySMoE, a novel family of SMoE that introduces a social graph to model interactions among experts. This graph-based structure enhances the token routing process, addressing the robustness challenges that are inherent in conventional SMoE designs. SymphonySMoE is lightweight, modular, and integrates seamlessly with existing SMoE-based models such as the XMoE and the Generalist Language Model. We provide both theoretical anal",
>    "Variational Inference, Entropy, and Orthogonality: A Unified Theory of Mixture-of-Experts\na \"Coherence Barrier\"; when expert representations exhibit high mutual coherence, greedy routing strategies theoretically fail to recover the optimal expert subset. Importantly, we formally verify that imposing geometric orthogonality in the expert feature space is sufficient to narrow the divide between the NP-hard global optimum and polynomial-time greedy approximation. Our comparative analyses confirm orthogonality regularization as the optimal engineering relaxation for large-scale models."
>   ]
>  },
>  {
>   "pid": "P2R24C015",
>   "question": "未观测混杂下的离线策略学习与运行时混杂下的反事实保形预测在推断有效性保证上有何差异？",
>   "ref": [
>    "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding\ned machine learning framework that allows for valid prediction intervals when only a subset of confounders is measured in the target population, a common challenge referred to as runtime confounding. Grounded in semiparametric efficiency theory, we show the resulting prediction intervals achieve desired coverage rates with faster convergence compared to standard methods. Through numerous synthetic and semi-synthetic experiments, we demonstrate the utility of our proposed method.",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\ns biased estimates and thus leads to policies that can be harmful. To address this limitation, we employ causal sensitivity analysis and derive a semi-parametrically efficient estimator for a sharp bound on the value function under unobserved confounding. Our estimator has three advantages: (1) Unlike existing works, our estimator avoids unstable minimax optimization based on inverse propensity weighted outcomes. (2) Our estimator is semi-parametrically efficient. (3) We prove that our estimator"
>   ]
>  },
>  {
>   "pid": "P2R24C016",
>   "question": "PriorPair 与 CoVE 对视频语言模型答案可靠性的检验，共同揭示了视觉证据与模型得分之间的什么关系？",
>   "ref": [
>    "Seeing or Remembering? Counterfactual Video Edits Reveal the Effects of Data Contamination on Video-LLMs\nA video-language model can achieve higher accuracy on benchmark questions previously seen during fine-tuning while becoming less accurate when the visual evidence needed to answer them changes. We study this behavior through controlled benchmark exposure and counterfactual video editing. We introduce CoVE (Counterfactual Video Editing), a set of workflows for modifying answer-critical objects, appearance, and scene text while aiming to preserve unrelated content. We evaluate models before and af",
>    "From Priors to Perception: Grounding Video-LLMs in Physical Reality\nified account of these failures as Semantic Prior Dominance (SPD): semantic expectations override conflicting visual evidence. To diagnose and overcome these failures, we introduce PriorPair, a high-fidelity paired video benchmark covering both conflicts across eight physical categories. Its category-directed construction pairs prior-aligned events with semantically matched but prior-conflicting counterparts. We further propose Physics-Anchored Reasoner (PhyAR), a lightweight training framework."
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R24C012",
    "answer": "VIRF 侧重用确定性逻辑导师、形式化安全本体及因果与教学反馈来纠正 LLM 规划器，使其能够修复计划而非仅规避风险；JEPA 世界模型则侧向在动作条件潜在预测中加入逆动力学和状态对齐，防止潜在表示坍塌并保留对机器人控制有用的信息。"
  },
  {
    "pid": "P2R24C013",
    "answer": "task arithmetic 直接对任务向量做加法、取反及线性系数选择来合并或删除任务能力；OTMF 不直接聚合特征或权重，而是借助最优传输计划寻找应用于任务向量的共同掩码，选择性提取可迁移、任务无关的成分并保留各自特有结构。"
  },
  {
    "pid": "P2R24C014",
    "answer": "专家社交图侧重以图结构建模专家之间的交互关系，并借此改进 token 路由的稳健性；专家特征空间正交正则化则侧重降低专家表示间的相互相干性，缓解“相干性壁垒”，使贪心路由更接近全局最优解。"
  },
  {
    "pid": "P2R24C015",
    "answer": "未观测混杂下的离线策略学习通过因果敏感性分析给出价值函数的尖锐界，并提供半参数有效估计，重点是对混杂偏倚下的策略价值作界估计；运行时混杂下的反事实保形预测则侧重在仅测量部分混杂因素时构造具有目标覆盖率的有效预测区间，并具有更快收敛。"
  },
  {
    "pid": "P2R24C016",
    "answer": "两者共同表明，视频语言模型的高得分并不必然代表其利用了当前视觉证据：模型可能在熟悉题目或先验一致时得分高，但当关键视觉证据被修改或与语义先验冲突时得分下降，说明得分可能由数据记忆或语义先验主导，与视觉证据脱钩。"
  }
]
