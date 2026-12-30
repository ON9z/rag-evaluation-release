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
>    "DSVD: Dynamic Self-Verify Decoding for Faithful Generation in Large Language Models\nThe reliability of large language models remains a critical challenge, particularly due to their susceptibility to hallucinations and factual inaccuracies during text generation. Existing solutions either underutilize models' self-correction with preemptive strategies or use costly post-hoc verification. To further explore the potential of real-time self-verification and correction, we present Dynamic Self-Verify Decoding (DSVD), a novel decoding framework that enhances generation reliability th",
>    "HaluNet: Learning Hallucination Risk from Internal Signals in LLM Question Answering\nLarge language models (LLMs) achieve strong question answering (QA) performance but can produce fluent answers unsupported by available evidence. Existing hallucination detectors often rely on external verification, repeated sampling, or test-time judge calls, which can be costly for real-time QA. We propose \\textbf{HaluNet}, a lightweight hallucination risk estimator that uses internal signals from one model generation. HaluNet jointly models token likelihood, predictive entropy, and hidden-sta",
>    "HalluClean: A Unified Framework to Combat Hallucinations in LLMs\nLarge language models (LLMs) have achieved impressive performance across a wide range of natural language processing tasks, yet they often produce hallucinated content that undermines factual reliability. To address this challenge, we introduce HalluClean, a lightweight and task-agnostic framework for detecting and correcting hallucinations in LLM-generated text. HalluClean adopts a reasoning-enhanced paradigm, explicitly decomposing the process into planning, execution, and revision stages to i",
>    "Distortion Instead of Hallucination: The Effect of Reasoning Under Strict Constraints\nWith the widespread adoption of large language models (LLMs), hallucinations, which are non-factual fabrications in model outputs, have become serious concerns. Reasoning capabilities have received attention as a self-verification process to improve output reliability. However, the effect of reasoning within a closed system where LLMs cannot rely on external tools or knowledge has yet to be clarified. We therefore conduct experiments under strict constraints (recommending peer-reviewed journal a",
>    "Digital Metabolism: Decoupling Logic from Facts via Regenerative Unlearning -- Towards a Pure Neural Logic Core\nLarge language models (LLMs) currently suffer from parameter entanglement, where general reasoning capabilities (logic) and specific factual knowledge (facts) exist in a superposition state within shared weights. This coupling leads to the \"memory wall,\" where computational capacity is squandered on simulating retrieval, often resulting in hallucinations. In this paper, we propose \"digital metabolism,\" a thermodynamic hypothesis suggesting that targeted forgetting is necessary for distilling a p"
>   ]
>  },
>  {
>   "pid": "HQ02",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "ref": [
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\ngh reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof reasoning model. Seed-Prover can iteratively refine its proof based on Lean feedback, proved lemmas, and self-summarization. To solve IMO-level contest problems, we design three test-time inference strategies that enable both deep and broad reasoning. Seed-Prover proves 78.1\\% of formalized past IMO problems, saturates MiniF2F, and achieves over 50\\% on PutnamBench, outperforming the previous stat",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nLarge Language Models (LLMs) have recently advanced the field of Automated Theorem Proving (ATP), attaining substantial performance gains through widely adopted test-time scaling strategies, notably reflective Chain-of-Thought (CoT) reasoning and increased sampling passes. However, they both introduce significant computational overhead for inference. Moreover, existing cost analyses typically regulate only the number of sampling passes, while neglecting the substantial disparities in sampling co",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nEconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving",
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nSeed-Prover: Deep and Broad Reasoning for Automated Theorem Proving",
>    "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving\nLLMs have demonstrated strong mathematical reasoning abilities by leveraging reinforcement learning with long chain-of-thought, yet they continue to struggle with theorem proving due to the lack of clear supervision signals when solely using natural language. Dedicated domain-specific languages like Lean provide clear supervision via formal verification of proofs, enabling effective training through reinforcement learning. In this work, we propose \\textbf{Seed-Prover}, a lemma-style whole-proof"
>   ]
>  },
>  {
>   "pid": "HQ03",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "ref": [
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nHierarchical geometric deep learning enables scalable analysis of molecular dynamics",
>    "GeoGraph: Geometric and Graph-based Ensemble Descriptors for Intrinsically Disordered Proteins\ntionally expensive. In this work we critically assess these limits and propose a path forward. We introduce GeoGraph, a simulation-informed surrogate trained to predict ensemble-averaged statistics of residue-residue contact-map topology directly from sequence. By featurizing coarse-grained molecular dynamics simulations into residue- and sequence-level graph descriptors, we create a robust and information-rich learning target. Our evaluation demonstrates that this approach yields representation",
>    "Hierarchical geometric deep learning enables scalable analysis of molecular dynamics\nMolecular dynamics simulations can generate atomically detailed trajectories of complex systems, but analyzing these dynamics can be challenging when systems lack well-established quantitative descriptors (features). Graph neural networks (GNNs) in which messages are passed between nodes that represent atoms that are spatial neighbors promise to obviate manual feature engineering, but the use of GNNs with biomolecular systems of more than a few hundred residues has been limited in the context of",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nrgetting by leveraging their existing knowledge and over-parameterization, they often struggle when confronted with novel data distributions. Parameter-Efficient Fine-Tuning (PEFT) methods, such as LoRA, enable efficient adaptation to new knowledge. However, they still face challenges in scaling to dynamic learning scenarios and long sequences of tasks, as maintaining one adapter per task introduces complexity and increases the potential for interference. In this paper, we introduce Hierarchical",
>    "From Memorization to Reasoning in the Spectrum of Loss Curvature\ncratic, narrowly-used structures involved in solving tasks like math and fact retrieval."
>   ]
>  },
>  {
>   "pid": "HQ04",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "ref": [
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nning, where the forget target is a designated visual-to-knowledge association: the model should suppress target-bearing behavior under the designated visual context while preserving access to the same knowledge in permitted contexts. We propose Visual-Keyed Counterfactual Rebinding (VKCR), a parameter-efficient framework for cross-modal association editing. VKCR first localizes the edit to a compact association-conditioned parameter subspace. It then reduces support for the designated target at",
>    "Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nUnlearning in large foundation models (e.g., LLMs) is essential for enabling dynamic knowledge updates, enforcing data deletion rights, and correcting model behavior. However, existing unlearning methods often require full-model fine-tuning or access to the original training data, which limits their scalability and practicality. In this work, we introduce Recover-to-Forget (R2F), a novel framework for efficient unlearning in LLMs based on reconstructing full-model gradient directions from low-ra",
>    "Recover-to-Forget: Gradient Reconstruction from LoRA for Efficient LLM Unlearning\nck-box models, the decoder is trained on a proxy model and transferred to target models. We provide a theoretical analysis of cross-model generalization and demonstrate that our method achieves effective unlearning while preserving general model performance. Experimental results demonstrate that R2F offers a scalable and lightweight alternative for unlearning in pretrained LLMs without requiring full retraining or access to internal parameters.",
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\non, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditioned target leakage and hallucinated reassociation, including across heterogeneous task formulations, while preserving non-sensitive visual reasoning and permitted text-only knowledge.",
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nct association-conditioned parameter subspace. It then reduces support for the designated target at task outputs and counterfactually rebinds the affected reasoning behavior by discouraging target-bearing or unsupported continuations while favoring valid non-sensitive alternatives. We further introduce CLEAR-R and MLLMU-R to evaluate target leakage, hallucinated reassociation, reasoning preservation, and modality-specific utility. Experiments show that VKCR substantially reduces image-conditione"
>   ]
>  },
>  {
>   "pid": "HQ07",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "ref": [
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\n3D Gaussian Splatting (3DGS) is a powerful alternative to Neural Radiance Fields (NeRF), excelling in complex scene reconstruction and efficient rendering. However, it relies on high-quality point clouds from Structure-from-Motion (SfM), limiting its applicability. SfM also fails in texture-deficient or constrained-view scenarios, causing severe degradation in 3DGS reconstruction. To address this limitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality",
>    "Sparse-View 3D Gaussian Splatting in the Wild\nSparse-View 3D Gaussian Splatting in the Wild",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nlimitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality initial point clouds by leveraging structural attention for direct 3D reconstruction from randomly initialization. In the early training stage, we introduce geometric attention to rapidly recover the global scene structure. As training progresses, we incorporate texture attention to refine fine-grained details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to gui",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nined details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to guide Gaussian densification, leading to improved surface reconstruction. Extensive experiments on multiple benchmark datasets demonstrate that AttentionGS significantly outperforms state-of-the-art methods, particularly in scenarios where point cloud initialization is unreliable. Our approach paves the way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "PointGS: Point Attention-Aware Sparse View Synthesis with Gaussian Splatting\n3D Gaussian splatting (3DGS) is an innovative rendering technique that surpasses the neural radiance field (NeRF) in both rendering speed and visual quality by leveraging an explicit 3D scene representation. Existing 3DGS approaches require a large number of calibrated views to generate a consistent and complete scene representation. When input views are limited, 3DGS tends to overfit the training views, leading to noticeable degradation in rendering quality. To address this limitation, we propo"
>   ]
>  },
>  {
>   "pid": "HQ09",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "ref": [
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nIn this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identification and Fusion, which enables dynamic estimation of parameter importance distributions to enhance knowledge transfer. Inspired by human continual learning, Recurrent-KIF employs an inner loop that rapidly adapts to new tasks while identifying important parameters, coupled with an outer loop that globally manages the fusion of new and historical knowledge through redundant knowledge pruning and key k",
>    "RegCL: Continual Adaptation of Segment Anything Model via Model Merging\nthis issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed for efficient multi-domain knowledge integration through model merging. Specifically, RegCL incorporates the model merging algorithm into the continual learning paradigm by merging the parameters of SAM's adaptation modules (e.g., LoRA modules) trained on different domains. The merging process is guided by weight optimization, which minimizes prediction discrepancies between the merged model and",
>    "RegCL: Continual Adaptation of Segment Anything Model via Model Merging\nuided by weight optimization, which minimizes prediction discrepancies between the merged model and each of the domain-specific models. RegCL effectively consolidates multi-domain knowledge while maintaining parameter efficiency, i.e., the model size remains constant regardless of the number of tasks, and no historical data storage is required. Experimental results demonstrate that RegCL achieves favorable continual learning performance across multiple downstream datasets, validating its effecti",
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\nContinual learning (CL) is crucial for deploying large language models (LLMs) in dynamic real-world environments without costly retraining. While recent model ensemble and model merging methods guided by parameter importance have gained popularity, they often struggle to balance knowledge transfer and forgetting, mainly due to the reliance on static importance estimates during sequential training. In this paper, we present Recurrent-KIF, a novel CL framework for Recurrent Knowledge Identificatio",
>    "RegCL: Continual Adaptation of Segment Anything Model via Model Merging\nTo address the performance limitations of the Segment Anything Model (SAM) in specific domains, existing works primarily adopt adapter-based one-step adaptation paradigms. However, some of these methods are specific developed for specific domains. If used on other domains may lead to performance degradation. This issue of catastrophic forgetting severely limits the model's scalability. To address this issue, this paper proposes RegCL, a novel non-replay continual learning (CL) framework designed"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ01",
    "answer": "DSVD 依赖解码阶段的动态自验证与纠正：作为实时自验证和纠正的解码框架，在生成过程中提升可靠性；HaluNet 则依赖单次生成产生的内部信号（如 token 似然、预测熵、隐藏状态）联合估计幻觉风险，是轻量风险估计器，其做法使用内部信号，区别于外部验证、重复采样或测试时裁判调用。关键差异是 DSVD 强调实时自验证与纠正机制，HaluNet 强调从内部信号估计幻觉风险。"
  },
  {
    "pid": "HQ02",
    "answer": "Seed-Prover 面向深度与广度推理设计三种测试时推理策略，并可用 Lean 反馈、已证引理和自我总结迭代精炼整段证明；EconProver 的核心侧重点是更经济地做测试时扩展，指出反思式 Chain-of-Thought 和增加采样次数会带来显著推理开销，并强调成本分析不能只调节采样次数而忽略采样成本差异。我无法确认 EconProver 的具体推理策略细节。"
  },
  {
    "pid": "HQ03",
    "answer": "GeoGraph 以粗粒化分子动力学模拟为信息源，把模拟特征化为残基级和序列级图描述符，训练代理模型直接从序列预测残基接触图拓扑的系综平均统计，侧重内在无序蛋白的构象统计；分层几何深度学习侧重用图神经网络在空间邻接的原子节点间传递消息，避免手工特征并面向分子动力学轨迹的可扩展分析。前者侧重模拟信息驱动的序列到接触图统计预测，后者侧重原子级空间图消息传递与可扩展分子动力学分析。"
  },
  {
    "pid": "HQ04",
    "answer": "R2F 的核心是从 LoRA 重建全模型梯度方向，用梯度方向实现参数高效遗忘，不要求全模型微调或原始训练数据；VKCR 先定位到紧凑的关联条件参数子空间，再降低指定目标在任务输出中的支持，并通过反事实重绑定抑制目标承载或无支持续写、偏向有效非敏感替代。前者依据 LoRA 梯度重建，后者依据视觉—知识关联条件子空间定位与反事实行为编辑。"
  },
  {
    "pid": "HQ07",
    "answer": "AttentionGS 通过消除对高质量初始点云和 SfM 的依赖实现从随机初始化直接重建：早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并用不透明度加权梯度引导高斯致密化；我无法确认 Sparse-View 3D Gaussian Splatting in the Wild 的具体核心机制。可确认的差异是 AttentionGS 明确采用结构注意力实现初始化自由和随机初始化重建。"
  },
  {
    "pid": "HQ09",
    "answer": "Recurrent-KIF 依据动态估计的参数重要性分布进行知识融合：内循环快速适应新任务并识别重要参数，外循环通过冗余知识剪枝和关键知识融合管理新旧知识；RegCL 则依据权重优化进行模型合并，将 SAM 的不同域适配模块（如 LoRA）参数合并，并最小化合并模型与各域特定模型之间的预测差异。前者以动态参数重要性识别与融合为依据，后者以合并权重的预测差异优化为依据，且无需历史数据、模型大小随任务数保持恒定。"
  }
]
