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
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nhigher effective transition dimension than LeWorldModel and improves planning over IDM alone, supporting state alignment as an effective complement to inverse dynamics for robotic planning.",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nToward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nrse dynamics discourages latent collapse and makes latent transitions informative of the actions that produced them, state alignment grounds consecutive representations in their associated physical configuration and motion. Across four benchmark tasks, our model attains the highest success rates on TwoRoom (100%), PushT (98%), and OGBench-Cube (87%), while performing comparably to LeWorldModel on Reacher. Our ablation further shows that adding state alignment consistently improves planning succe",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nAction-conditioned JEPA world models enable planning toward visually specified goals without reconstructing future pixels, yet latent prediction alone does not explicitly encourage the learned representations to retain information relevant to robotic control. We introduce an end-to-end JEPA world model that augments latent prediction with inverse dynamics (IDM) and state alignment (SA). While inverse dynamics discourages latent collapse and makes latent transitions informative of the actions tha",
>    "Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning\nReacher. Our ablation further shows that adding state alignment consistently improves planning success over IDM alone across all four tasks. Although LeWorldModel, our primary baseline, attains higher average straightening on OGBench-Cube, transition-subspace analysis shows that its transition energy is concentrated in a substantially lower-dimensional subspace. Our state-aligned model exhibits a higher effective transition dimension than LeWorldModel and improves planning over IDM alone, suppor"
>   ]
>  },
>  {
>   "pid": "P2R24C013",
>   "question": "在多任务模型融合中，task arithmetic 与 OTMF 基于任务向量进行操作的方式有何不同？",
>   "ref": [
>    "When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers\nTask arithmetic refers to editing the pre-trained model by adding a weighted sum of task vectors, each of which is the weight update from the pre-trained model to fine-tuned models for certain tasks. This approach recently gained attention as a computationally efficient inference method for model editing, e.g., multi-task learning, forgetting, and out-of-domain generalization capabilities. However, the theoretical understanding of why task vectors can execute various conceptual operations remain",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nOTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal transport theory to address the distribution shift that arises from naive parameter interpolation. Instead of directly aggregating features or weights, OTMF aligns the semantic geometry of task-specific models by discovering common masks applied to task vectors through optimal transport plans. These masks selectively extract transferable and task-agnostic components while preserving the unique struct",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nsks selectively extract transferable and task-agnostic components while preserving the unique structural identities of each task. To ensure scalability in real-world settings, OTMF further supports a continual fusion paradigm that incrementally integrates each new task vector without revisiting previous ones, maintaining a bounded memory footprint and enabling efficient fusion across a growing number of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and r",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nMerging models fine-tuned for different tasks into a single unified model has become an increasingly important direction for building versatile, efficient multi-task systems. Existing approaches predominantly rely on parameter interpolation in weight space, which we show introduces significant distribution shift in the feature space and undermines task-specific knowledge. In this paper, we propose OTMF (Optimal Transport-based Masked Fusion), a novel model merging framework rooted in optimal tra",
>    "Merging without Forgetting: Continual Fusion of Task-Specific Models via Optimal Transport\nber of tasks. We conduct comprehensive experiments on multiple vision and language benchmarks, and results show that OTMF achieves state-of-the-art performance in terms of both accuracy and efficiency. These findings highlight the practical and theoretical value of our approach to model merging."
>   ]
>  },
>  {
>   "pid": "P2R24C014",
>   "question": "SymphonySMoE 的专家社交图与专家特征空间正交正则化在 MoE 专家关系建模上的侧重点有何不同？",
>   "ref": [
>    "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\noE-based models such as the XMoE and the Generalist Language Model. We provide both theoretical analysis and empirical evidence demonstrating SymphonySMoE's advantages over baseline SMoE. Extensive experiments on language modeling and visual instruction tuning validate our method's effectiveness. We further highlight the scalability of SymphonySMoE to models with 4.2 and 7.4 billion parameters, showcasing its applicability in fine-tuning tasks for large-scale systems.",
>    "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\ned robustness under data contamination. In this work, we introduce SymphonySMoE, a novel family of SMoE that introduces a social graph to model interactions among experts. This graph-based structure enhances the token routing process, addressing the robustness challenges that are inherent in conventional SMoE designs. SymphonySMoE is lightweight, modular, and integrates seamlessly with existing SMoE-based models such as the XMoE and the Generalist Language Model. We provide both theoretical anal",
>    "Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding\nSpeculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model for verification. For dense models this cost is accurately linear in the number of draft tokens; we show it \\emph{breaks} for Mixture-of-Experts (MoE) targets, where verify cost is governed by the tree's \\emph{expert-activation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM",
>    "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\nowcasing its applicability in fine-tuning tasks for large-scale systems.",
>    "Modeling Expert Interactions in Sparse Mixture of Experts via Graph Structures\nModeling Expert Interactions in Sparse Mixture of Experts via Graph Structures"
>   ]
>  },
>  {
>   "pid": "P2R24C015",
>   "question": "未观测混杂下的离线策略学习与运行时混杂下的反事实保形预测在推断有效性保证上有何差异？",
>   "ref": [
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nEfficient and Sharp Off-Policy Learning under Unobserved Confounding",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nperforms simple plug-in approaches and existing baselines. Our method is highly relevant for decision-making where unobserved confounding can be problematic, such as in healthcare and public policy.",
>    "Debiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding\nDebiased Machine Learning for Conformal Prediction of Counterfactual Outcomes Under Runtime Confounding",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nWe develop a novel method for personalized off-policy learning in scenarios with unobserved confounding. Thereby, we address a key limitation of standard policy learning: standard policy learning assumes unconfoundedness, meaning that no unobserved factors influence both treatment assignment and outcomes. However, this assumption is often violated, because of which standard policy learning produces biased estimates and thus leads to policies that can be harmful. To address this limitation, we em",
>    "Efficient and Sharp Off-Policy Learning under Unobserved Confounding\nighted outcomes. (2) Our estimator is semi-parametrically efficient. (3) We prove that our estimator leads to the optimal confounding-robust policy. Finally, we extend our theory to the related task of policy improvement under unobserved confounding, i.e., when a baseline policy such as the standard of care is available. We show in experiments with synthetic and real-world data that our method outperforms simple plug-in approaches and existing baselines. Our method is highly relevant for decisio"
>   ]
>  },
>  {
>   "pid": "P2R24C016",
>   "question": "PriorPair 与 CoVE 对视频语言模型答案可靠性的检验，共同揭示了视觉证据与模型得分之间的什么关系？",
>   "ref": [
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nfailures along both pathways, with most models falling below chance on the binary and six-way probes that humans solve at 78--100% accuracy. Under assertive prompts, a model's output distribution becomes nearly invariant to whether it is shown a real video or random noise, making visual evidence effectively causally inert. We further carry out mechanistic probes to identify where these failures arise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verifie",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\n. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video sycophancy, language-only shortcuts, and temporal expectation bias. Together, they test whether models encode basic video signals, combine evidence across frames, and preserve visual evidence against user assertions, language cues, and learned event expectations. Across 12 VidLMs we find systematic failures along both pathways, with most models falling below chance on the binary and six-way probes",
>    "Seeing or Remembering? Counterfactual Video Edits Reveal the Effects of Data Contamination on Video-LLMs\nA video-language model can achieve higher accuracy on benchmark questions previously seen during fine-tuning while becoming less accurate when the visual evidence needed to answer them changes. We study this behavior through controlled benchmark exposure and counterfactual video editing. We introduce CoVE (Counterfactual Video Editing), a set of workflows for modifying answer-critical objects, appearance, and scene text while aiming to preserve unrelated content. We evaluate models before and af",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nise in the model pipeline and why visual evidence is lost. REVEAL provides a scalable, human-verified framework for moving beyond aggregate scores toward structured, reproducible evaluation of multimodal reliability.",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nVideo-Language Models (VidLMs) achieve strong benchmark scores, yet these scores often hide whether models use the video at all. We show that VidLM failures follow two pathways: some visual signals are never reliably encoded, while others are encoded but overridden by model priors. We introduce REVEAL, a diagnostic stress-test benchmark for quantifying when and why VidLMs under-use visual evidence. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R24C012",
    "answer": "可确认的是，JEPA 世界模型通过潜在预测配合逆向动力学（IDM）与状态对齐（SA）来提升具身规划可靠性：IDM 抑制潜在表示坍缩并使潜在转移包含动作信息，SA 将连续表示锚定到物理配置与运动，从而提高有效转移维度并改善规划成功率。我无法确认 VIRF 的具体核心机制，因此不能完整比较两者差异。"
  },
  {
    "pid": "P2R24C013",
    "answer": "task arithmetic 是在参数空间把若干任务向量按权重相加来编辑预训练模型；任务向量是预训练模型到各任务微调模型的权重更新。OTMF 不直接聚合特征或权重，而是通过最优传输计划发现作用于任务向量的共同掩码，以对齐任务模型的语义几何，选择性提取可迁移、任务无关成分并保留各任务的独特结构，还支持不重访旧任务的持续融合。"
  },
  {
    "pid": "P2R24C014",
    "answer": "可确认 SymphonySMoE 的专家社交图侧重以图结构建模专家间交互，并借此增强 token 路由过程及对数据污染等情形的稳健性。对于专家特征空间正交正则化，我无法确认其具体侧重，因而不能可靠比较两者在专家关系建模上的差异。"
  },
  {
    "pid": "P2R24C015",
    "answer": "在未观测混杂下的离线策略学习中，可确认的保证包括半参数有效性以及所得估计器导向最优的混杂稳健策略，并扩展到策略改进。对于运行时混杂下的反事实保形预测，我只能确认其涉及去偏机器学习的反事实结果保形预测，无法确认其具体的覆盖或推断有效性保证，因此不能完整比较二者的有效性保证。"
  },
  {
    "pid": "P2R24C016",
    "answer": "可确认 CoVE 的反事实视频编辑显示：模型可能在曾见过的基准题上得分更高，但当回答所需视觉证据被改变时准确率下降，说明得分可能由数据暴露或记忆而非视觉证据支撑。我无法确认 PriorPair 的具体结果，因此不能确认二者共同揭示的关系；就 CoVE 而言，视觉证据与得分并非稳定一致，得分高低不足以证明模型使用了视觉证据。"
  }
]
