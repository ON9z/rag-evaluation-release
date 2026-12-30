# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果 passages 信息不足以完整回答，明确说明“给定材料不足以确认…”，可给出基于材料的有限结论。若 passages 为空（未提供材料）：依据你已有的知识尽力作答，并明确这是无材料回答。
> 3) 不要提及“检索/passages 编号/系统提示/模型”；不要输出无关内容。
> 4) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ01",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "passages": [
>    "[1] HalluClean: A Unified Framework to Combat Hallucinations in LLMs\nLarge language models (LLMs) have achieved impressive performance across a wide range of natural language processing tasks, yet they often produce hallucinated content that undermines factual reliability. To address this challenge, we introduce HalluClean, a lightweight and task-agnostic framework for detecting and correcting hallucinations in LLM-generated text. HalluClean adopts a reasoning-enhanced paradigm, explicitly decomposing the process into planning, execution, and revision stages to i",
>    "[2] DSVD: Dynamic Self-Verify Decoding for Faithful Generation in Large Language Models\nThe reliability of large language models remains a critical challenge, particularly due to their susceptibility to hallucinations and factual inaccuracies during text generation. Existing solutions either underutilize models' self-correction with preemptive strategies or use costly post-hoc verification. To further explore the potential of real-time self-verification and correction, we present Dynamic Self-Verify Decoding (DSVD), a novel decoding framework that enhances generation reliability th",
>    "[3] HaluNet: Learning Hallucination Risk from Internal Signals in LLM Question Answering\nLarge language models (LLMs) achieve strong question answering (QA) performance but can produce fluent answers unsupported by available evidence. Existing hallucination detectors often rely on external verification, repeated sampling, or test-time judge calls, which can be costly for real-time QA. We propose \\textbf{HaluNet}, a lightweight hallucination risk estimator that uses internal signals from one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-sta",
>    "[4] Poly-FEVER: A Multilingual Fact Verification Benchmark for Hallucination Detection in Large Language Models\nHallucinations in generative AI, particularly in Large Language Models (LLMs), pose a significant challenge to the reliability of multilingual applications. Existing benchmarks for hallucination detection focus primarily on English and a few widely spoken languages, lacking the breadth to assess inconsistencies in model performance across diverse linguistic contexts. To address this gap, we introduce Poly-FEVER, a large-scale multilingual fact verification benchmark specifically designed for eva",
>    "[5] Counting Hallucinations in Diffusion Models\ny quantifying such hallucinations hinders progress in addressing this challenge and obscures potential pathways for designing next-generation generative models under factual constraints. In this work, we bridge this gap by focusing on a specific form of hallucination, which we term counting hallucination, referring to the generation of an incorrect number of instances or structured objects, such as a hand image with six fingers, despite such patterns being absent from the training data. To this"
>   ]
>  },
>  {
>   "pid": "HQ02",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "passages": [
>    "[1] Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nSeed-Prover: Deep and Broad Reasoning for Automated Theorem Proving",
>    "[2] EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nEconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving",
>    "[3] Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nresents a significant advancement in automated mathematical reasoning, demonstrating the effectiveness of formal verification with long chain-of-thought reasoning.",
>    "[4] Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\ngh reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof reasoning model. Seed-Prover can iteratively refine its proof based on Lean feedback, proved lemmas, and self-summarization. To solve IMO-level contest problems, we design three test-time inference strategies that enable both deep and broad reasoning. Seed-Prover proves 78.1\\% of formalized past IMO problems, saturates MiniF2F, and achieves over 50\\% on PutnamBench, outperforming the previous stat",
>    "[5] EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nlate only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically compare the efficiency of different test-time scaling strategies for ATP models and demonstrate the inefficiency of the current state-of-the-art (SOTA) open-source approaches. We then investigate approaches to significantly reduce token usage and sample passes while maintaining the original performance. Specifically,"
>   ]
>  },
>  {
>   "pid": "HQ03",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "passages": [
>    "[1] Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nHierarchical geometric deep learning enables scalable analysis of molecular dynamics",
>    "[2] Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nMolecular dynamics simulations can generate atomically detailed trajectories of complex systems, but analyzing these dynamics can be challenging when systems lack well-established quantitative descriptors (features). Graph neural networks (GNNs) in which messages are passed between nodes that represent atoms that are spatial neighbors promise to obviate manual feature engineering, but the use of GNNs with biomolecular systems of more than a few hundred residues has been limited in the context of",
>    "[3] Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nNNs with biomolecular systems of more than a few hundred residues has been limited in the context of analyzing dynamics by both difficulties in capturing the details of long-range interactions with message passing and the memory and runtime requirements associated with large graphs. Here, we show how local information can be aggregated to reduce memory and runtime requirements without sacrificing atomic detail. We demonstrate that this approach opens the door to analyzing simulations of protein-",
>    "[4] GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\ntionally expensive. In this work we critically assess these limits and propose a path forward. We introduce GeoGraph, a simulation-informed surrogate trained to predict ensemble-averaged statistics of residue-residue contact-map topology directly from sequence. By featurizing coarse-grained molecular dynamics simulations into residue- and sequence-level graph descriptors, we create a robust and information-rich learning target. Our evaluation demonstrates that this approach yields representation",
>    "[5] GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\nWhile deep learning has revolutionized the prediction of rigid protein structures, modelling the conformational ensembles of Intrinsically Disordered Proteins (IDPs) remains a key frontier. Current AI paradigms present a trade-off: Protein Language Models (PLMs) capture evolutionary statistics but lack explicit physical grounding, while generative models trained to model full ensembles are computationally expensive. In this work we critically assess these limits and propose a path forward. We in"
>   ]
>  },
>  {
>   "pid": "HQ04",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "passages": [
>    "[1] Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preserving access to the same knowledge in permitted contexts. We propose Visual-Keyed Counterfactual Rebinding (VKCR), a parameter-efficient framework for cross-modal association editing. VKCR first localizes the edit to a compact association-conditioned parameter subspace. It then reduces support for the designated target at",
>    "[2] Digital Metabolism: Decoupling Logic from Facts via Regenerative Unlearning -- Towards a Pure Neural Logic Core\nism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a pure neural logic core. To validate this hypothesis, we introduce the Regenerative Logic-Core Protocol (RLCP), a dual-stream training framework that renders specific factual dependencies linearly undecodable via deep-layer gradient reversal. Applying RLCP to Qwen2.5-0.5B, we observe a distinct phase transition: the model achieves near-zero retention of targeted factual associations (Accuracy < 7%)",
>    "[3] Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nct association-conditioned parameter subspace. It then reduces support for the designated target at task outputs and counterfactually rebinds the affected reasoning behavior by discouraging target-bearing or unsupported continuations while favoring valid non-sensitive alternatives. We further introduce CLEAR-R and MLLMU-R to evaluate target leakage, hallucinated reassociation, reasoning preservation, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditione",
>    "[4] C-LoRA: Continual Low-Rank Adaptation for Pre-trained Visual Models\nwithout catastrophic forgetting, without requiring any module selection or fusion at inference. The core of C-LoRA is a learnable routing matrix R that explicitly controls how each rank-one subspace contributes to the weight update. This matrix is decomposed into a stability component (R_base), which preserves knowledge from prior tasks, and a plasticity component (R_delta), which drives adaptation to the current task, providing direct control over the stability-plasticity trade-off. We analyze",
>    "[5] Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nck-box models, the decoder is trained on a proxy model and transferred to target models. We provide a theoretical analysis of cross-model generalization and demonstrate that our method achieves effective unlearning while preserving general model performance. Experimental results demonstrate that R2F offers a scalable and lightweight alternative for unlearning in pretrained LLMs without requiring full retraining or access to internal parameters."
>   ]
>  },
>  {
>   "pid": "HQ06",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "passages": [
>    "[1] Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nasks selected gradients such that target domain examples only update their dedicated parameters. We test SGTM's effectiveness in two applications: removing knowledge of one language from a model trained on a bilingual synthetic dataset, and removing biology knowledge from a model trained on English Wikipedia. In both cases SGTM provides better retain/forget trade-off in the presence of labeling errors compared to both data filtering and a previously proposed instantiation of Gradient Routing. Un",
>    "[2] Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nrors compared to both data filtering and a previously proposed instantiation of Gradient Routing. Unlike shallow unlearning approaches that can be quickly undone through fine-tuning, SGTM exhibits strong robustness to adversarial fine-tuning, requiring seven times more fine-tuning steps to reach baseline performance on the forget set compared to a finetuning-based unlearning method (RMU). Our results suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, pa",
>    "[3] Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nsociated with mislabeled harmful content, prior work proposed Gradient Routing (Cloud et al., 2024) -- a technique that localizes target knowledge into a dedicated subset of model parameters so they can later be removed. We explore an improved variant of Gradient Routing, which we call Selective GradienT Masking (SGTM), with particular focus on evaluating its robustness to label noise. SGTM zero-masks selected gradients such that target domain examples only update their dedicated parameters. We",
>    "[4] Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nBeyond Data Filtering: Knowledge Localization for Capability Removal in LLMs",
>    "[5] Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs\nlts suggest SGTM provides a promising pretraining-time complement to existing safety mitigations, particularly in settings where label noise is unavoidable."
>   ]
>  },
>  {
>   "pid": "HQ07",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "passages": [
>    "[1] Sparse-View 3D Gaussian Splatting in the Wild\nSparse-View 3D Gaussian Splatting in the Wild",
>    "[2] Sparse-View 3D Gaussian Splatting in the Wild\narse unconstrained image collections, but also shows high-quality 3D rendering results. To do this, we introduce reference-guided view refinement with a diffusion model using a transient mask and a reference image to enhance the 3D representation and mitigate artifacts in rendered views. Furthermore, we address sparse regions in the Gaussian field via pseudo-view generation along with a sparsity-aware Gaussian replication strategy to amplify Gaussians in the sparse regions. Extensive experiments",
>    "[3] AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nined details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to guide Gaussian densification, leading to improved surface reconstruction. Extensive experiments on multiple benchmark datasets demonstrate that AttentionGS significantly outperforms state-of-the-art methods, particularly in scenarios where point cloud initialization is unreliable. Our approach paves the way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "[4] AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\ne way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "[5] AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nAttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention"
>   ]
>  },
>  {
>   "pid": "HQ09",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "passages": [
>    "[1] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nIn this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributions to enhance knowledge transfer. Inspired by human continual learning, Recurrent-KIF employs an inner loop that rapidly adapts to new tasks while identifying important parameters, coupled with an outer loop that globally manages the fusion of new and historical knowledge through redundant knowledge pruning and key k",
>    "[2] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nlly manages the fusion of new and historical knowledge through redundant knowledge pruning and key knowledge merging. These inner-outer loops iteratively perform multiple rounds of fusion, allowing Recurrent-KIF to leverage intermediate training information and adaptively adjust fusion strategies based on evolving importance distributions. Extensive experiments on two CL benchmarks with various model sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forge",
>    "[3] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\ndel sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer.",
>    "[4] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nRecurrent Knowledge Identification and Fusion for Language Model Continual Learning",
>    "[5] Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nContinual learning (CL) is crucial for deploying large language models (LLMs) in dynamic real-world environments without costly retraining. While recent model ensemble and model merging methods guided by parameter importance have gained popularity, they often struggle to balance knowledge transfer and forgetting, mainly due to the reliance on static importance estimates during sequential training. In this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identificatio"
>   ]
>  },
>  {
>   "pid": "HQ10",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "passages": [
>    "[1] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nhis threat, we construct and release a context-aware safety fine-tuning dataset, which significantly reduces the attack success rate while preserving model capabilities. The code and data are available at this https URL.",
>    "[2] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "[3] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nResponse Attack: Exploiting Contextual Priming to Jailbreak Large Language Models",
>    "[4] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nildly harmful response to a paraphrased version of the original malicious query. They are then formatted into the dialogue and followed by a succinct trigger prompt, thereby priming the target model to generate harmful content. Across eight open-source and proprietary LLMs, RA consistently outperforms seven state-of-the-art jailbreak techniques, achieving higher attack success rates. To mitigate this threat, we construct and release a context-aware safety fine-tuning dataset, which significantly",
>    "[5] A Simple and Efficient Jailbreak Method Exploiting LLMs' Helpfulness\nss malicious categories while maintaining high efficiency with concise prompts. On the other hand, results of various defense methods show the robustness of HILL, with most defenses having mediocre effects or even increasing the attack success rates. In addition, the assessment of defenses on the constructed safe prompts reveals inherent limitations of LLMs' safety mechanisms and flaws in the defense methods. This work exposes significant vulnerabilities of safety measures against learning-style"
>   ]
>  },
>  {
>   "pid": "HQ11",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "passages": [
>    "[1] Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\nUnderstanding the internal organization of neural networks remains a fundamental challenge in deep learning interpretability. We address this challenge by exploring a novel Sparse Mixture of Experts Variational Autoencoder (SMoE-VAE) architecture. We test our model on the QuickDraw dataset, comparing unsupervised expert routing against a supervised baseline guided by ground-truth labels. Surprisingly, we find that unsupervised routing consistently achieves superior reconstruction performance. Th",
>    "[2] Eigenvectors of Experts are Training-free Non-collapsing Routers\nSparse Mixture of Experts (SMoE) architectures improve the training efficiency of Large Language Models (LLMs) by routing input tokens to a selected subset of specialized experts. Despite their remarkable success, both training and inference in SMoE models suffer from the expert collapse issue (Chi et al., 2022), which degrades model performance. Prior studies primarily focus on improving the router; however, such methods rely on training from scratch or fine-tuning, which requires high computat",
>    "[3] Exploring Expert Specialization through Unsupervised Training in Sparse Mixture of Experts\ngly, we find that unsupervised routing consistently achieves superior reconstruction performance. The experts learn to identify meaningful sub-categorical structures that often transcend human-defined class boundaries. Through t-SNE visualizations and reconstruction analysis, we investigate how MoE models uncover fundamental data structures that are more aligned with the model's objective than predefined labels. Furthermore, our study on the impact of dataset size provides insights into the trad",
>    "[4] Eigenvectors of Experts are Training-free Non-collapsing Routers\nexpert weight matrices encode rich semantic information, pointing to an effective alternative to conventional routing strategies. Building on this insight, we propose Singular Value Decomposition SMoE (SSMoE), a novel and training-free framework that leverages spectral properties of the expert weights to address the collapse issue and enhance model performance. Extensive experiments across diverse language and vision tasks, under both clean and corrupt data settings, demonstrate the strong gener",
>    "[5] Routing Manifold Alignment Improves Generalization of Mixture-of-Experts LLMs\nation. Moreover, RoMA demonstrates the advantage of unifying the task understanding (by embedding models) with solution generation (by MoE LLMs). In experiments, we finetune routers in OLMoE, DeepSeekMoE, and Qwen3-MoE using RoMA. Evaluations on diverse benchmarks and extensive comparisons with baselines show the substantial improvement brought by RoMA."
>   ]
>  },
>  {
>   "pid": "HQ12",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "passages": [
>    "[1] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nremaining task-specific experts into shared projection bases and compact task-specific cores within a private expert pool. To mitigate forgetting, we construct the router by pairing each expert with learnable retrieval keys, where historical keys remain frozen during continual updates while newly added keys are regularized with an orthogonality penalty. At inference, input-dependent routing dynamically combines both pools without test-time task labels. Extensive experiments demonstrate that CoPr",
>    "[2] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nMultimodal continual instruction tuning requires multimodal large language models to sequentially acquire new capabilities without catastrophic forgetting. Mixture-of-experts (MoE) architectures offer a promising way to mitigate task interference through expert specialization and combination. However, while existing MoE-based methods avoid overwriting shared parameters by allocating separate experts for each task, this progressive expansion incurs severe cross-task redundancy and linear paramete",
>    "[3] Resolving Conflicts in Lifelong Learning via Aligning Updates in Subspaces\nraining. Experiments on NLP and Vision benchmarks show that PS-LoRA outperforms state-of-the-art methods by preserving the stability of learned representations while efficiently adapting to new domains.",
>    "[4] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\nCoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning",
>    "[5] CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning\ncally combines both pools without test-time task labels. Extensive experiments demonstrate that CoPre-MoE achieves superior performance while substantially reducing parameter overhead."
>   ]
>  },
>  {
>   "pid": "HQ13",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "passages": [
>    "[1] SEMPO: Lightweight Foundation Models for Time Series Forecasting\nnstrained environments. In response to this growing tension between versatility and affordability, we propose SEMPO, a novel lightweight foundation model that requires pretraining on relatively small-scale data, yet exhibits strong general time series forecasting. Concretely, SEMPO comprises two key modules: 1) energy-aware SpEctral decomposition module, that substantially improves the utilization of pre-training data by modeling not only the high-energy frequency signals but also the low-energy",
>    "[2] SEMPO: Lightweight Foundation Models for Time Series Forecasting\nSEMPO: Lightweight Foundation Models for Time Series Forecasting",
>    "[3] Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection\nSpectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection",
>    "[4] SEMPO: Lightweight Foundation Models for Time Series Forecasting\nof pre-training data by modeling not only the high-energy frequency signals but also the low-energy yet informative frequency signals that are ignored in current methods; and 2) Mixture-of-PrOmpts enabled Transformer, that learns heterogeneous temporal patterns through small dataset-specific prompts and adaptively routes time series tokens to prompt-based experts for parameter-efficient model adaptation across different datasets and domains. Equipped with these modules, SEMPO significantly redu",
>    "[5] Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection\nPractitioners deploying time series forecasting models face a dilemma: exhaustively validating dozens of models is computationally prohibitive, yet choosing the wrong model risks poor performance. We show that spectral predictability~\\Omega\n-- a simple signal processing metric -- systematically stratifies model family performance, enabling fast model selection. We conduct controlled experiments in four different domains, then further expand our analysis to 51 models and 28 datasets from the GIFT"
>   ]
>  },
>  {
>   "pid": "HQ14",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "passages": [
>    "[1] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nrgetting by leveraging their existing knowledge and over-parameterization, they often struggle when confronted with novel data distributions. Parameter-Efficient Fine-Tuning (PEFT) methods, such as LoRA, enable efficient adaptation to new knowledge. However, they still face challenges in scaling to dynamic learning scenarios and long sequences of tasks, as maintaining one adapter per task introduces complexity and increases the potential for interference. In this paper, we introduce Hierarchical",
>    "[2] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nContinual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can interfere with previously learned information, causing the model to forget earlier knowledge in favor of the new, a phenomenon known as catastrophic forgetting. Although large pre-trained models can partially mitigate forgetting by leveraging their existing knowledge and over-parameterization, they often struggle when",
>    "[3] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nHAM: Hierarchical Adapter Merging for Scalable Continual Learning",
>    "[4] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nthat hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarity. Within each group, adapters are pruned, scaled and merge, facilitating transfer learning between related tasks. Extensive experiments on three vision benchmarks show that HAM significantly outperforms state-of-the-art methods, particularly as the number of tasks increases.",
>    "[5] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nt methods, particularly as the number of tasks increases."
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ01",
    "answer": "DSVD的核心是生成解码过程中的动态自验证与实时纠正；HaluNet的核心是用单次生成的内部信号（token似然、预测熵、隐藏状态等）联合估计幻觉风险，作为轻量检测器，而不依赖外部验证、重复采样或测试时裁判调用。"
  },
  {
    "pid": "HQ02",
    "answer": "Seed-Prover采用引理式全证明推理，基于Lean反馈、已证引理和自总结迭代精炼证明，并设计三种测试时推理策略以兼顾深度和广度推理；EconProver侧重系统比较自动定理证明的测试时缩放策略效率，减少token用量和采样轮次同时维持性能，但给定材料未给出其具体测试时推理策略构成，无法进一步确认策略设计细节。"
  },
  {
    "pid": "HQ03",
    "answer": "Hierarchical geometric deep learning侧重可扩展分析分子动力学轨迹：通过局部信息聚合缓解长程交互与大型图的内存和运行时间限制而不牺牲原子细节；GeoGraph侧重固有无序蛋白构象系综，将粗粒化分子动力学模拟特征化为残基级和序列级图描述符，并从序列预测残基接触图拓扑的系综平均统计量。"
  },
  {
    "pid": "HQ04",
    "answer": "R2F基于LoRA梯度重建，在代理模型上训练解码器并迁移到目标模型，面向黑盒、无需内部参数和全量重训的参数高效遗忘；VKCR把编辑定位到紧凑的关联条件参数子空间，在指定视觉上下文降低目标支持，并对受影响推理行为做反事实重绑定，偏向有效非敏感替代。"
  },
  {
    "pid": "HQ06",
    "answer": "SGTM通过选择性梯度零掩码，使目标域样本只更新其专用参数子集，把目标知识局部化后移除，属于预训练期梯度路由式方法；RLCP采用双流训练并在深层做梯度反转，使特定事实依赖线性不可解码，从而解耦或移除事实知识。"
  },
  {
    "pid": "HQ07",
    "answer": "AttentionGS针对点云初始化不可靠，采用结构注意力实现初始化无关的3D高斯泼溅，并用不透明度加权梯度指导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild针对稀疏无约束图像，采用扩散模型的参考引导视图细化（结合瞬态掩码和参考图）以及伪视图生成和稀疏感知高斯复制来补足稀疏区域、减轻伪影。"
  },
  {
    "pid": "HQ09",
    "answer": "Recurrent-KIF依据动态估计的参数重要性分布进行知识融合，通过内外循环、冗余知识剪枝与关键知识合并，并多轮迭代调整融合策略；给定材料未提供RegCL的相关信息，无法确认其知识融合依据，因而不能完整比较两者。"
  },
  {
    "pid": "HQ10",
    "answer": "Response Attack将辅助LLM针对原恶意查询的转述版生成的轻微有害回应，与简短触发提示一起组织成对话，利用前序回应进行上下文启动；给定材料对HILL只说明其是简单高效、利用LLM有用性的越狱方法并使用简洁提示，未给出其输入的具体组织方式，无法完整确认两者差异。"
  },
  {
    "pid": "HQ11",
    "answer": "SMoE-VAE的无监督路由不依赖真值标签，依据数据内在子类结构与重构目标分配专家，能学到超越人工类别边界的结构；RoMA通过将嵌入模型的任务理解与MoE LLM的解答生成对齐来训练或微调路由器。"
  },
  {
    "pid": "HQ12",
    "answer": "CoPre-MoE把剩余任务特定专家整合进共享投影基和私有专家池中的紧凑任务特定核心，并冻结历史检索键、对新键施加正交惩罚，推断时动态路由组合两类专家；给定材料对PS-LoRA仅显示其在子空间中对齐更新以缓解持续学习冲突、保持已学表示稳定性，未说明其历史参数整合的具体方式，无法完整比较。"
  },
  {
    "pid": "HQ13",
    "answer": "SEMPO的energy-aware spectral decomposition是模型内部模块，用于同时建模高能量和低能量但信息量大的频率信号，提高预训练数据利用；spectral predictability Ω是简单的信号处理指标，用于快速评估和分层模型表现并辅助模型选择，而非分解或增强预测信号。"
  },
  {
    "pid": "HQ14",
    "answer": "HAM为每个任务训练低秩适配器和重要性标量，按适配器相似度动态分组，在组内剪枝、缩放并合并适配器，以层级方式整合新适配器并促进相关任务迁移；给定材料未提供采用closed-form drift compensation的单适配器方案，无法确认其任务知识组织方式，故不能完整比较。"
  }
]
