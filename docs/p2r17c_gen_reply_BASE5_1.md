# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ01",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "ref": [
>    "HalluClean: A Unified Framework to Combat Hallucinations in LLMs\nLarge language models (LLMs) have achieved impressive performance across a wide range of natural language processing tasks, yet they often produce hallucinated content that undermines factual reliability. To address this challenge, we introduce HalluClean, a lightweight and task-agnostic framework for detecting and correcting hallucinations in LLM-generated text. HalluClean adopts a reasoning-enhanced paradigm, explicitly decomposing the process into planning, execution, and revision stages to i",
>    "DSVD: Dynamic Self-Verify Decoding for Faithful Generation in Large Language Models\nThe reliability of large language models remains a critical challenge, particularly due to their susceptibility to hallucinations and factual inaccuracies during text generation. Existing solutions either underutilize models' self-correction with preemptive strategies or use costly post-hoc verification. To further explore the potential of real-time self-verification and correction, we present Dynamic Self-Verify Decoding (DSVD), a novel decoding framework that enhances generation reliability th",
>    "HaluNet: Learning Hallucination Risk from Internal Signals in LLM Question Answering\nLarge language models (LLMs) achieve strong question answering (QA) performance but can produce fluent answers unsupported by available evidence. Existing hallucination detectors often rely on external verification, repeated sampling, or test-time judge calls, which can be costly for real-time QA. We propose \\textbf{HaluNet}, a lightweight hallucination risk estimator that uses internal signals from one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-sta",
>    "Poly-FEVER: A Multilingual Fact Verification Benchmark for Hallucination Detection in Large Language Models\nHallucinations in generative AI, particularly in Large Language Models (LLMs), pose a significant challenge to the reliability of multilingual applications. Existing benchmarks for hallucination detection focus primarily on English and a few widely spoken languages, lacking the breadth to assess inconsistencies in model performance across diverse linguistic contexts. To address this gap, we introduce Poly-FEVER, a large-scale multilingual fact verification benchmark specifically designed for eva",
>    "Counting Hallucinations in Diffusion Models\ny quantifying such hallucinations hinders progress in addressing this challenge and obscures potential pathways for designing next-generation generative models under factual constraints. In this work, we bridge this gap by focusing on a specific form of hallucination, which we term counting hallucination, referring to the generation of an incorrect number of instances or structured objects, such as a hand image with six fingers, despite such patterns being absent from the training data. To this"
>   ]
>  },
>  {
>   "pid": "HQ02",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "ref": [
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nSeed-Prover: Deep and Broad Reasoning for Automated Theorem Proving",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nEconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving",
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nresents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning.",
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\ngh reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof reasoning model. Seed-Prover can iteratively refine its proof based on Lean feedback, proved lemmas, and self-summarization. To solve IMO-level contest problems, we design three test-time inference strategies that enable both deep and broad reasoning. Seed-Prover proves 78.1\\% of formalized past IMO problems, saturates MiniF2F, and achieves over 50\\% on PutnamBench, outperforming the previous stat",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nlate only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically compare the efficiency of different test-time scaling strategies for ATP models and demonstrate the inefficiency of the current state-of-the-art (SOTA) open-source approaches. We then investigate approaches to significantly reduce token usage and sample passes while maintaining the original performance. Specifically,"
>   ]
>  },
>  {
>   "pid": "HQ03",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "ref": [
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nHierarchical geometric deep learning enables scalable analysis of molecular dynamics",
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nMolecular dynamics simulations can generate atomically detailed trajectories of complex systems, but analyzing these dynamics can be challenging when systems lack well-established quantitative descriptors (features). Graph neural networks (GNNs) in which messages are passed between nodes that represent atoms that are spatial neighbors promise to obviate manual feature engineering, but the use of GNNs with biomolecular systems of more than a few hundred residues has been limited in the context of",
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nNNs with biomolecular systems of more than a few hundred residues has been limited in the context of analyzing dynamics by both difficulties in capturing the details of long-range interactions with message passing and the memory and runtime requirements associated with large graphs. Here, we show how local information can be aggregated to reduce memory and runtime requirements without sacrificing atomic detail. We demonstrate that this approach opens the door to analyzing simulations of protein-",
>    "GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\ntionally expensive. In this work we critically assess these limits and propose a path forward. We introduce GeoGraph, a simulation-informed surrogate trained to predict ensemble-averaged statistics of residue-residue contact-map topology directly from sequence. By featurizing coarse-grained molecular dynamics simulations into residue- and sequence-level graph descriptors, we create a robust and information-rich learning target. Our evaluation demonstrates that this approach yields representation",
>    "GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\nWhile deep learning has revolutionized the prediction of rigid protein structures, modelling the conformational ensembles of Intrinsically Disordered Proteins (IDPs) remains a key frontier. Current AI paradigms present a trade-off: Protein Language Models (PLMs) capture evolutionary statistics but lack explicit physical grounding, while generative models trained to model full ensembles are computationally expensive. In this work we critically assess these limits and propose a path forward. We in"
>   ]
>  },
>  {
>   "pid": "HQ04",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "ref": [
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preserving access to the same knowledge in permitted contexts. We propose Visual-Keyed Counterfactual Rebinding (VKCR), a parameter-efficient framework for cross-modal association editing. VKCR first localizes the edit to a compact association-conditioned parameter subspace. It then reduces support for the designated target at",
>    "Digital Metabolism: Decoupling Logic from Facts via Regenerative Unlearning -- Towards a Pure Neural Logic Core\nism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a pure neural logic core. To validate this hypothesis, we introduce the Regenerative Logic-Core Protocol (RLCP), a dual-stream training framework that renders specific factual dependencies linearly undecodable via deep-layer gradient reversal. Applying RLCP to Qwen2.5-0.5B, we observe a distinct phase transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%)",
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nct association-conditioned parameter subspace. It then reduces support for the designated target at task outputs and counterfactually rebinds the affected reasoning behavior by discouraging target-bearing or unsupported continuations while favoring valid non-sensitive alternatives. We further introduce CLEAR-R and MLLMU-R to evaluate target leakage, hallucinated reassociation, reasoning preservation, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditione",
>    "C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models\nwithout catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each rank-one subspace contributes to the weight update. This matrix is decomposed into a stability component (R_base), which preserves knowledge from prior tasks, and a plasticity component (R_delta), which drives adaptation to the current task, providing direct control over the stability-plasticity trade-off. We analyze",
>    "Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nck-box models, the decoder is trained on a proxy model and transferred to target models. We provide a theoretical analysis of cross-model generalization and demonstrate that our method achieves effective unlearning while preserving general model performance. Experimental results demonstrate that R2F offers a scalable and lightweight alternative for unlearning in pretrained LLMs without requiring full retraining or access to internal parameters."
>   ]
>  },
>  {
>   "pid": "HQ06",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "ref": [
>    "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nasks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one language from a model trained on a bilingual synthetic dataset, and removing biology knowledge from a model trained on English Wikipedia. In both cases SGTM provides better retain/forget trade-off in the presence of labeling errors compared to both data filtering and a previously proposed instantiation of Gradient Routing. Un",
>    "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nrors compared to both data filtering and a previously proposed instantiation of Gradient Routing. Unlike shallow unlearning approaches that can be quickly undone through fine-tuning, SGTM exhibits strong robustness to adversarial fine-tuning, requiring seven times more fine-tuning steps to reach baseline performance on the forget set compared to a finetuning-based unlearning method (RMU). Our results suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, pa",
>    "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nsociated with mislabeled harmful content, prior work proposed Gradient Routing (Cloud et al., 2024) -- a technique that localizes target knowledge into a dedicated subset of model parameters so they can later be removed. We explore an improved variant of Gradient Routing, which we call Selective GradienT Masking (SGTM), with particular focus on evaluating its robustness to label noise. SGTM zero-masks selected gradients such that target domain examples only update their dedicated parameters. We",
>    "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nBeyond Data Filtering: Knowledge Localization for Capability Removal in LLMs",
>    "Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nlts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>   ]
>  },
>  {
>   "pid": "HQ07",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "ref": [
>    "Sparse-View 3D Gaussian Splatting in the Wild\nSparse-View 3D Gaussian Splatting in the Wild",
>    "Sparse-View 3D Gaussian Splatting in the Wild\narse unconstrained image collections, but also shows high-quality 3D rendering results. To do this, we introduce reference-guided view refinement with a diffusion model using a transient mask and a reference image to enhance the 3D representation and mitigate artifacts in rendered views. Furthermore, we address sparse regions in the Gaussian field via pseudo-view generation along with a sparsity-aware Gaussian replication strategy to amplify Gaussians in the sparse regions. Extensive experiments",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nined details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to guide Gaussian densification, leading to improved surface reconstruction. Extensive experiments on multiple benchmark datasets demonstrate that AttentionGS significantly outperforms state-of-the-art methods, particularly in scenarios where point cloud initialization is unreliable. Our approach paves the way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\ne way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nAttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention"
>   ]
>  }
> ]

---

## 顾问答复

[
  {"pid":"HQ01","answer":"DSVD 的核心是在解码阶段进行实时自验证与纠正，属于动态自验证解码框架；HaluNet 则是轻量级幻觉风险估计器，利用单次生成中的内部信号（如 token 似然、预测熵、隐藏状态）估计问答幻觉风险，不依赖外部验证、重复采样或测试时裁判调用。前者侧重生成过程中的在线纠正，后者侧重从单次生成内部信号估计风险。"},
  {"pid":"HQ02","answer":"Seed-Prover 设计了三种测试时推理策略以支持深度和广度推理，并结合 Lean 反馈、已证明引理和自总结迭代精炼证明；EconProver 更关注测试时扩展的经济性，系统比较不同策略效率，目标是在保持原性能的同时减少 token 用量和采样次数。EconProver 的具体策略设计细节我无法确认。"},
  {"pid":"HQ03","answer":"层级几何深度学习侧重分子动力学轨迹分析：通过局部信息聚合或层次化消息传递降低大图的内存与运行开销，同时保留原子细节；GeoGraph 侧重内在无序蛋白的构象集合，用粗粒度分子动力学模拟构建残基级和序列级图描述符，训练从序列预测残基-残基接触图拓扑集合平均统计的替代模型。前者强调可扩展的动力学原子细节分析，后者强调序列到无序蛋白构象统计的图描述学习。"},
  {"pid":"HQ04","answer":"VKCR 先定位到紧凑的关联条件参数子空间，再减少指定目标在任务输出中的支持，并通过反事实重绑定抑制目标或不支持续写、偏好有效非敏感替代，从而编辑视觉到知识关联并保留允许上下文中的知识；R2F 通过从 LoRA 重建梯度，在代理模型上训练解码器并迁移到目标模型，实现轻量 LLM 遗忘，无需全重训练或访问内部参数。前者是跨模态关联编辑，后者是面向黑盒或代理迁移的梯度重建式遗忘。"},
  {"pid":"HQ06","answer":"SGTM 通过零掩码选定梯度，使目标领域示例只更新其专用参数，从而把目标知识定位到专用参数子集以便移除，并强调对标签噪声和对抗微调的鲁棒性；我无法确认 RLCP 通过梯度操作实现知识移除的具体机制，因此无法完整比较二者差异。"},
  {"pid":"HQ07","answer":"AttentionGS 面向初始化不可靠场景，采用结构注意力并利用不透明度加权梯度引导高斯致密化，朝无需点云初始化的方向降低依赖；Sparse-View 3D Gaussian Splatting in the Wild 面向稀疏无约束图像，使用带瞬态掩码和参考图的扩散模型参考引导视图细化，并通过伪视图生成与稀疏感知高斯复制增强稀疏区域。前者主要替代对初始化的依赖，后者主要缓解稀疏视图和野外图像条件带来的渲染伪影与高斯稀疏问题。"}
]
