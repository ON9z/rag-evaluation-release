# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R24C003","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R24C012",
>   "文本1": "Grounding Generative Planners in Verifiable Logic: A Hybrid Architecture for Trustworthy Embodied AI\n\nLarge Language Models (LLMs) show promise as planners for embodied AI, but their stochastic nature lacks formal reasoning, preventing strict safety guarantees for physical deployment. Current approaches often rely on unreliable LLMs for safety checks or simply reject unsafe plans without offering repairs. We introduce the Verifiable Iterative Refinement Framework (VIRF), a neuro-symbolic architecture that shifts the paradigm from passive safety gatekeeping to active collaboration. Our core contribution is a tutor-apprentice dialogue where a deterministic Logic Tutor, grounded in a formal safety ontology, provides causal and pedagogical feedback to an LLM planner. This enables intelligent plan repairs rather than mere avoidance. We also introduce a scalable knowledge acquisition pipeline that synthesizes safety knowledge bases from real-world documents, correcting blind spots in existing benchmarks. In challenging home safety tasks, VIRF achieves a perfect 0 percent Hazardous Action Rate (HAR) and a 77.3 percent Goal-Condition Rate (GCR), which is the highest among all baselines. It is highly efficient, requiring only 1.1 correction iterations on average. VIRF demonstrates a principled pathway toward building fundamentally trustworthy and verifiably safe embodied agents.",
>   "文本2": "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\n\nAction-conditioned JEPA world models enable planning toward visually specified goals without reconstructing future pixels, yet latent prediction alone does not explicitly encourage the learned representations to retain information relevant to robotic control. We introduce an end-to-end JEPA world model that augments latent prediction with inverse dynamics (IDM) and state alignment (SA). While inverse dynamics discourages latent collapse and makes latent transitions informative of the actions that produced them, state alignment grounds consecutive representations in their associated physical configuration and motion. Across four benchmark tasks, our model attains the highest success rates on TwoRoom (100%), PushT (98%), and OGBench-Cube (87%), while performing comparably to LeWorldModel on Reacher. Our ablation further shows that adding state alignment consistently improves planning success over IDM alone across all four tasks. Although LeWorldModel, our primary baseline, attains higher average straightening on OGBench-Cube, transition-subspace analysis shows that its transition energy is concentrated in a substantially lower-dimensional subspace. Our state-aligned model exhibits a higher effective transition dimension than LeWorldModel and improves planning over IDM alone, supporting state alignment as an effective complement to inverse dynamics for robotic planning.",
>   "query": "VIRF 与 JEPA 世界模型在具身规划中提升可靠性的核心机制有何差异？",
>   "answer": "VIRF 依托形式化安全本体，由确定性的逻辑导师向大语言模型规划器提供因果与教学反馈，使规划器能够修复不安全计划而非仅拒绝执行；JEPA 世界模型则在潜变量预测之外引入逆动力学与状态对齐，由状态对齐把连续表征锚定到对应的物理构型与运动，使表征保留与机器人控制相关的信息。前者以符号化安全约束引导规划修复，后者以物理状态约束塑造潜表征，二者从不同层面补足学习式规划缺少显式依据的问题。",
>   "quote1": "provides causal and pedagogical feedback to an LLM planner",
>   "quote2": "augments latent prediction with inverse dynamics (IDM) and state alignment (SA)"
>  },
>  {
>   "pid": "P2R24C013",
>   "文本1": "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers\n\nTask arithmetic refers to editing the pre-trained model by adding a weighted sum of task vectors, each of which is the weight update from the pre-trained model to fine-tuned models for certain tasks. This approach recently gained attention as a computationally efficient inference method for model editing, e.g., multi-task learning, forgetting, and out-of-domain generalization capabilities. However, the theoretical understanding of why task vectors can execute various conceptual operations remains limited, due to the highly non-convexity of training Transformer-based models. To the best of our knowledge, this paper provides the first theoretical characterization of the generalization guarantees of task vector methods on nonlinear Transformers. We consider a conceptual learning setting, where each task is a binary classification problem based on a discriminative pattern. We theoretically prove the effectiveness of task addition in simultaneously learning a set of irrelevant or aligned tasks, as well as the success of task negation in unlearning one task from irrelevant or contradictory tasks. Moreover, we prove the proper selection of linear coefficients for task arithmetic to achieve guaranteed generalization to out-of-domain tasks. All of our theoretical results hold for both dense-weight parameters and their low-rank approximations. Although established in a conceptual setting, our theoretical findings were validated on a practical machine unlearning task using the large language model Phi-1.5 (1.3B).",
>   "文本2": "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\n\nMerging models fine-tuned for different tasks into a single unified model has become an increasingly important direction for building versatile, efficient multi-task systems. Existing approaches predominantly rely on parameter interpolation in weight space, which we show introduces significant distribution shift in the feature space and undermines task-specific knowledge. In this paper, we propose OTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal transport theory to address the distribution shift that arises from naive parameter interpolation. Instead of directly aggregating features or weights, OTMF aligns the semantic geometry of task-specific models by discovering common masks applied to task vectors through optimal transport plans. These masks selectively extract transferable and task-agnostic components while preserving the unique structural identities of each task. To ensure scalability in real-world settings, OTMF further supports a continual fusion paradigm that incrementally integrates each new task vector without revisiting previous ones, maintaining a bounded memory footprint and enabling efficient fusion across a growing number of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and results show that OTMF achieves state-of-the-art performance in terms of both accuracy and efficiency. These findings highlight the practical and theoretical value of our approach to model merging.",
>   "query": "在多任务模型融合中，task arithmetic 与 OTMF 基于任务向量进行操作的方式有何不同？",
>   "answer": "task arithmetic在非线性Transformer上通过对任务向量加权求和实现多任务学习与遗忘，理论上证明任务取反可从无关或矛盾任务中卸载单一任务，恰当选择线性系数可保证域外泛化，且结论同时适用于稠密参数与低秩近似；OTMF指出权重空间插值会造成特征分布偏移并损害任务知识，转而通过最优传输规划为任务向量发现共同掩码，选择性提取可迁移且与任务无关的成分并保留各任务独特结构，还支持无需重访旧任务的持续融合。前者依靠线性组合及任务关系与系数条件，后者依靠最优传输掩码对齐。",
>   "quote1": "the success of task negation in unlearning one task from irrelevant or contradictory tasks",
>   "quote2": "discovering common masks applied to task vectors through optimal transport plans"
>  },
>  {
>   "pid": "P2R24C014",
>   "文本1": "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\n\nSparse Mixture of Experts (SMoE) has emerged as a promising solution to achieving unparalleled scalability in deep learning by decoupling model parameter count from computational cost. By activating only a small subset of parameters per sample, SMoE enables significant growth in model capacity while maintaining efficiency. However, SMoE struggles to adapt to distributional shifts, leading to reduced robustness under data contamination. In this work, we introduce SymphonySMoE, a novel family of SMoE that introduces a social graph to model interactions among experts. This graph-based structure enhances the token routing process, addressing the robustness challenges that are inherent in conventional SMoE designs. SymphonySMoE is lightweight, modular, and integrates seamlessly with existing SMoE-based models such as the XMoE and the Generalist Language Model. We provide both theoretical analysis and empirical evidence demonstrating SymphonySMoE's advantages over baseline SMoE. Extensive experiments on language modeling and visual instruction tuning validate our method's effectiveness. We further highlight the scalability of SymphonySMoE to models with 4.2 and 7.4 billion parameters, showcasing its applicability in fine-tuning tasks for large-scale systems.",
>   "文本2": "Variational Inference, Entropy, and Orthogonality: A Unified Theory of Mixture-of-Experts\n\nMixture-of-Experts models enable large language models to scale efficiently, as they only activate a subset of experts for each input. Their core mechanisms, Top-k routing and auxiliary load balancing, remain heuristic, however, lacking a cohesive theoretical underpinning to support them. To this end, we build the first unified theoretical framework that rigorously derives these practices as optimal sparse posterior approximation and prior regularization from a Bayesian perspective, while simultaneously framing them as mechanisms to minimize routing ambiguity and maximize channel capacity from an information-theoretic perspective. We also pinpoint the inherent combinatorial hardness of routing, defining it as the NP-hard sparse subset selection problem. We rigorously prove the existence of a \"Coherence Barrier\"; when expert representations exhibit high mutual coherence, greedy routing strategies theoretically fail to recover the optimal expert subset. Importantly, we formally verify that imposing geometric orthogonality in the expert feature space is sufficient to narrow the divide between the NP-hard global optimum and polynomial-time greedy approximation. Our comparative analyses confirm orthogonality regularization as the optimal engineering relaxation for large-scale models. Our work offers essential theoretical support and technical assurance for a deeper understanding and novel designs of MoE.",
>   "query": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
>   "answer": "SymphonySMoE在专家之间引入社交图建模交互，并以该图结构增强token路由过程，缓解常规稀疏专家混合模型在分布偏移与数据污染下的鲁棒性问题，可嵌入XMoE和Generalist Language Model；统一理论从贝叶斯与信息论视角指出，专家表征互相关过高会形成一致性壁垒，使贪心路由在理论上无法恢复最优专家子集，而在专家特征空间施加几何正交性足以缩小NP难全局最优与多项式贪心近似之间的差距，是大规模模型的工程松弛。前者以显式交互图提升路由鲁棒性，后者以特征几何约束保障路由近似质量。",
>   "quote1": "a social graph to model interactions among experts",
>   "quote2": "imposing geometric orthogonality in the expert feature space"
>  },
>  {
>   "pid": "P2R24C015",
>   "文本1": "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\n\nWe develop a novel method for personalized off-policy learning in scenarios with unobserved confounding. Thereby, we address a key limitation of standard policy learning: standard policy learning assumes unconfoundedness, meaning that no unobserved factors influence both treatment assignment and outcomes. However, this assumption is often violated, because of which standard policy learning produces biased estimates and thus leads to policies that can be harmful. To address this limitation, we employ causal sensitivity analysis and derive a semi-parametrically efficient estimator for a sharp bound on the value function under unobserved confounding. Our estimator has three advantages: (1) Unlike existing works, our estimator avoids unstable minimax optimization based on inverse propensity weighted outcomes. (2) Our estimator is semi-parametrically efficient. (3) We prove that our estimator leads to the optimal confounding-robust policy. Finally, we extend our theory to the related task of policy improvement under unobserved confounding, i.e., when a baseline policy such as the standard of care is available. We show in experiments with synthetic and real-world data that our method outperforms simple plug-in approaches and existing baselines. Our method is highly relevant for decision-making where unobserved confounding can be problematic, such as in healthcare and public policy.",
>   "文本2": "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding\n\nData-driven decision making frequently relies on predicting counterfactual outcomes. In practice, researchers commonly train counterfactual prediction models on a source dataset to inform decisions on a possibly separate target population. Conformal prediction has arisen as a popular method for producing assumption-lean prediction intervals for counterfactual outcomes that would arise under different treatment decisions in the target population of interest. However, existing methods require that every confounding factor of the treatment-outcome relationship used for training on the source data is additionally measured in the target population, risking miscoverage if important confounders are unmeasured in the target population. In this paper, we introduce a computationally efficient debiased machine learning framework that allows for valid prediction intervals when only a subset of confounders is measured in the target population, a common challenge referred to as runtime confounding. Grounded in semiparametric efficiency theory, we show the resulting prediction intervals achieve desired coverage rates with faster convergence compared to standard methods. Through numerous synthetic and semi-synthetic experiments, we demonstrate the utility of our proposed method.",
>   "query": "未观测混杂下的离线策略学习与运行时混杂下的反事实保形预测在推断有效性保证上有何差异？",
>   "answer": "离线策略学习采用因果敏感性分析，推导半参数有效的价值函数紧界估计量，避开基于逆倾向加权结果的不稳定极小极大优化，并给出最优抗混杂策略；反事实保形预测则在目标人群仅测得部分混杂因素时，利用去偏机器学习构建预测区间，达到所需覆盖率且收敛更快。二者的有效性保证分别落在策略价值紧界与策略最优性、以及反事实结果的区间覆盖上。",
>   "quote1": "derive a semi-parametrically efficient estimator for a sharp bound on the value function",
>   "quote2": "the resulting prediction intervals achieve desired coverage rates with faster convergence"
>  },
>  {
>   "pid": "P2R24C016",
>   "文本1": "From Priors to Perception: Grounding Video-LLMs in Physical Reality\n\nVideo Large Language Models (Video-LLMs) excel in general video understanding but often base physical judgments on event expectations rather than observations. We find that they not only rationalize physically impossible events, but also incorrectly report expected outcomes in physically plausible yet counter-intuitive scenarios, despite clear contradictory visual evidence. We provide the first unified account of these failures as Semantic Prior Dominance (SPD): semantic expectations override conflicting visual evidence. To diagnose and overcome these failures, we introduce PriorPair, a high-fidelity paired video benchmark covering both conflicts across eight physical categories. Its category-directed construction pairs prior-aligned events with semantically matched but prior-conflicting counterparts. We further propose Physics-Anchored Reasoner (PhyAR), a lightweight training framework. Its Visually Anchored Reasoning Chain grounds physical attribution and judgment in explicit visual observations, while Paired Data Binding strengthens learning of decisive event differences through matched-pair supervision. Standard LoRA fine-tuning with PhyAR substantially improves physical reasoning and reduces prior-driven judgment bias across different Video-LLM backbones without architectural modifications. These gains extend to an external physical benchmark while largely preserving general video understanding.",
>   "文本2": "Seeing or Remembering? Counterfactual Video Edits Reveal the Effects of Data Contamination on Video-LLMs\n\nA video-language model can achieve higher accuracy on benchmark questions previously seen during fine-tuning while becoming less accurate when the visual evidence needed to answer them changes. We study this behavior through controlled benchmark exposure and counterfactual video editing. We introduce CoVE (Counterfactual Video Editing), a set of workflows for modifying answer-critical objects, appearance, and scene text while aiming to preserve unrelated content. We evaluate models before and after fine-tuning on the original video-question-answer examples, using both the originals and edited counterparts. Across six configurations of Qwen3.5, Molmo2, and InternVL3.5, exposure improves performance on original examples but often reduces it on edited counterparts. After ten epochs of exposure, Qwen3.5-9B's accuracy increases by 29.1 percentage points on original scene-text examples but decreases by 15.5 percentage points on edited counterparts. For Qwen3.5-9B and Qwen3.5-27B, exposure to evaluation questions and answers without the corresponding videos itself reduces edited accuracy by 13.4 and 12.9 percentage points, respectively. These findings show that better benchmark scores do not necessarily mean better understanding of the video. The project page is available at this https URL.",
>   "query": "PriorPair 与 CoVE 对视频语言模型答案可靠性的检验，共同揭示了视觉证据与模型得分之间的什么关系？",
>   "answer": "PriorPair 把与先验一致的事件和语义匹配但违背先验的对应事件配对，借此检验模型在视觉证据与语义预期冲突时是否仍按预期作答；CoVE 则改动视频中影响答案的对象、外观和场景文字而保留其余内容，比较微调前后在原题与改动版本上的表现，发现接触原题会提高原题得分却降低改动版本得分。两者共同表明，视频语言模型的回答与基准得分可能由语义先验或题目记忆支撑，而非随视觉证据变化，因此高分并不等于真正理解了视频内容。",
>   "quote1": "pairs prior-aligned events with semantically matched but prior-conflicting counterparts",
>   "quote2": "modifying answer-critical objects, appearance, and scene text"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R24C012",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一比较问句，须结合两篇论文才能说明机制差异；未泄漏答案，具身规划可靠性机制可比，引文逐字且分别支撑双方核心机制。"
  },
  {
    "pid": "P2R24C013",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一比较问句，答案必须同时涉及 task arithmetic 与 OTMF；比较关系真实，引文逐字来自两文并支撑任务向量操作差异。"
  },
  {
    "pid": "P2R24C014",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一自然比较问句，须用两篇论文分别说明社交图与正交约束的侧重点；未泄漏答案，比较对象均涉及 MoE 专家关系与路由，引文逐字且支撑答案。"
  },
  {
    "pid": "P2R24C015",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一差异问句，需两篇分别说明策略价值紧界与反事实区间覆盖的有效性保证；比较关系成立，引文逐字来自对应文本并支撑答案。"
  },
  {
    "pid": "P2R24C016",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "查询为单一自然问句并明确要求两篇共同揭示关系；未直接泄漏结论，两项工作均检验视频语言模型是否依赖视觉证据而非先验或记忆，引文逐字且支撑相应方法。"
  }
]
