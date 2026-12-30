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
>   "pid": "P2R24C003",
>   "question": "EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制有何不同？",
>   "ref": [
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\ndel sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer.",
>    "Soup to go: mitigating forgetting during continual learning with model averaging\nIn continual learning, where task data arrives in a sequence, fine-tuning on later tasks will often lead to performance degradation on earlier tasks. This is especially pronounced when these tasks come from diverse domains. In this setting, how can we mitigate catastrophic forgetting of earlier tasks and retain what the model has learned with minimal computational expenses? Inspired by other merging methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that",
>    "Little By Little: Continual Learning via Self-Activated Sparse Mixture-of-Rank Adaptive Learning\nContinual learning (CL) with large pre-trained models is challenged by catastrophic forgetting and task interference. Existing LoRA-based Mixture-of-Experts (MoE) approaches mitigate forgetting by assigning and freezing task-specific adapters, but suffer from interference, redundancy, and ambiguous routing due to coarse adapter-level selection. However, this design introduces three key challenges: 1) Interference: Activating full LoRA experts per input leads to subspace interference and prevents",
>    "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice\nmore out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (Spearman \\rho = -0.92). Muon takes smaller update steps that spread over more singular directions, yet neither property alone explains retention. In sequential Medical-to-Legal-to-Code training, the Muon variants keep more general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fi",
>    "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice\nMuon, an optimizer that orthogonalizes its updates, has shown promising retention in continual learning. We ask whether this reflects better preservation of existing capabilities or simply weaker adaptation. On Llama-3.2-3B-Instruct, we train LoRA adapters with AdamW, Whole Muon and Per-Head Muon on medical, legal and code data at four ranks, using a shared learning rate. Both Muon variants retain more out-of-domain performance, but they also reduce the training-domain validation loss far less;"
>   ]
>  },
>  {
>   "pid": "P2R24C004",
>   "question": "LPPA 与 MAFALDA-SGD 在去中心化学习中通过噪声保护隐私的机制有何不同？",
>   "ref": [
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to cast both standard DL algorithms and common trust models into a unified formulation. This yields tighter privacy accounting for existing DP-DL algorithms and provides a principled way to develop new ones. To demonstrate the approach, we introduce MAFALDA-SGD, a gossip-based DL algorithm with user-level correlated noise that outperforms existing methods on synthetic and real-world graphs.",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\neffectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ensure that the noise impact can be globally eliminated. The global sum of all noise differences remains zero, ensuring that accurate gradient aggregation is unaffected and the model accuracy remains intact. We theoretically prove that the privacy-preserving capacity of LPPA is \\sqrt{2} times greater than that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregat",
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nDL can even amplify privacy by disseminating noise across peer-to-peer communications. Yet in practice, the observed privacy-utility trade-off often appears worse than in centralized training, which may be due to limitations in current DP accounting methods for DL. In this paper, we show that recent advances in centralized DP accounting based on Matrix Factorization (MF) for analyzing temporal noise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to ca",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nhan that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregation without noise injection. Experimental results verify the theoretical findings and show that LPPA achieves a 14% mean improvement in accuracy over noise addition. We also demonstrate the effectiveness of LPPA in protecting raw data and guaranteeing lossless model accuracy.",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nction. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to enhance gradient protection as much as possible but without loss of DFL model predictive accuracy. LPPA subtly injects the noise difference between the sent and received noise into transmitted gradients for gradient protection. The noise difference incorporates neighbors' randomness for each client, effectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ens"
>   ]
>  },
>  {
>   "pid": "P2R24C009",
>   "question": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
>   "ref": [
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nCurrent self-supervised learning methods for 3D medical imaging rely on simple pretext formulations and organ- or modality-specific datasets, limiting their generalizability and scalability. We present 3DINO, a cutting-edge SSL method adapted to 3D datasets, and use it to pretrain 3DINO-ViT: a general-purpose medical imaging model, on an exceptionally large, multimodal, and multi-organ dataset of ~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experim",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\n~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experiments on numerous medical imaging segmentation and classification tasks. Our results demonstrate that 3DINO-ViT generalizes across modalities and organs, including out-of-distribution tasks and datasets, outperforming state-of-the-art methods on the majority of evaluation metrics and labeled dataset sizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nsizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation models or further finetuning for a wide range of medical imaging applications.",
>    "Comprehensive language-image pre-training for 3D medical image understanding\narcity due to privacy concerns, high computational costs resulting from the volumetric nature of the images, and a domain shift between the long reports used for training and the short prompts used during inference for, e.g., zero-shot classification. As a consequence, natural-image VLE recipes do not directly transfer to 3D medical imaging.\nIn this paper, we overcome these challenges by injecting additional supervision via a report generation objective and combining vision-language with vision-",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nA generalizable 3D framework and model for self-supervised learning in medical imaging"
>   ]
>  },
>  {
>   "pid": "P2R24C010",
>   "question": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
>   "ref": [
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\nboration among experts. To address this, we introduce \\textbf{Elastic Mixture-of-Experts (EMoE)}, a novel training framework that enables MoE models to elastically vary the number of activated experts at inference. By simultaneously training experts to collaborate in diverse combinations and encouraging the router to make high-quality selections, EMoE ensures robust performance across inference budgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that E",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\nvated experts offers a natural path to serving diverse budgets with a single model. Yet, we find that activating more experts k' (> k) at inference does not yield the expected gains. Instead, performance degrades rapidly after only a slight increase, a phenomenon we term the \\textit{inference-time scaling wall}. Further investigation reveals that this degradation stems from a lack of learned collaboration among experts. To address this, we introduce \\textbf{Elastic Mixture-of-Experts (EMoE)}, a",
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nnsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs.",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nlate only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically compare the efficiency of different test-time scaling strategies for ATP models and demonstrate the inefficiency of the current state-of-the-art (SOTA) open-source approaches. We then investigate approaches to significantly reduce token usage and sample passes while maintaining the original performance. Specifically,",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\ndgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-time k, while also achieving higher peak performance."
>   ]
>  },
>  {
>   "pid": "P2R24C011",
>   "question": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
>   "ref": [
>    "Understanding the Transfer Limits of Vision Foundation Models\nncrete real-world clinical area, we assess two VFMs, a reconstruction-focused MAE-based model (ProFound) and a contrastive-learning-based model (ProViCNet), on five prostate multiparametric MR imaging tasks, examining how such task alignment influences transfer performance, i.e., from pretraining to fine-tuning. Our findings indicate that better alignment between pretraining and downstream tasks, measured by simple divergence metrics such as maximum-mean-discrepancy (MMD) between the same featur",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\noop refinement enables efficient case-level correction when greater precision is required. These results establish SyRe as a generalizable foundation for scalable quantitative oncology and clinician-guided segmentation refinement.",
>    "Toward Clinically Ready Foundation Models in Medical Image Analysis: Adaptation Mechanisms and Deployment Trade-offs\nFoundation models (FMs) have demonstrated strong transferability across medical imaging tasks, yet their clinical utility depends critically on how pretrained representations are adapted to domain-specific data, supervision regimes, and deployment constraints. Prior surveys primarily emphasize architectural advances and application coverage, while the mechanisms of adaptation and their implications for robustness, calibration, and regulatory feasibility remain insufficiently structured. This rev",
>    "Foundation Models in Medical Image Analysis: A Systematic Review and Meta-Analysis\nd representations that can be adapted to various downstream clinical applications with minimal fine-tuning. However, despite the rapid proliferation of FM research in medical imaging, the field remains fragmented, lacking a unified synthesis that systematically maps the evolution of architectures, training paradigms, and clinical applications across modalities. To address this gap, this review article provides a comprehensive and structured analysis of FMs in medical image analysis. We systemati",
>    "Understanding the Transfer Limits of Vision Foundation Models\nds of downstream vision-and-imaging tasks. Pretraining strategies like masked image reconstruction or contrastive learning shape representations for tasks such as recovery of generic visual patterns or global semantic structures, which may not align with the task-specific requirements of downstream applications including segmentation, classification, or image synthesis. To investigate this in a concrete real-world clinical area, we assess two VFMs, a reconstruction-focused MAE-based model (ProFo"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R24C003",
    "answer": "我无法确认 EB 在持续学习中缓解灾难性遗忘的具体机制，因此无法完整比较其与 Muon 变体的差异。就可确认的信息看，Muon 变体通过正交化更新，更新步较小且分布在更多奇异方向，但这两点单独都不能解释保留效果；Muon 变体保留更多域外性能，却对训练域验证损失的降低更少，表现为适应较弱，且更强适应与更大遗忘相关；在 Medical-to-Legal-to-Code 顺序训练中保留更多通用性能，但 rank 32 时 Code 执行约下降15个百分点。"
  },
  {
    "pid": "P2R24C004",
    "answer": "LPPA 通过向发送与接收的梯度注入噪声差，并利用噪声流守恒使所有噪声差的全局和为零，从而在保护梯度的同时不破坏准确梯度聚合、保持模型精度无损；其隐私保护容量约为噪声添加的√2倍，准确率相对噪声添加平均提高14%。MAFALDA-SGD 则是基于 gossip 的去中心化 SGD，使用用户级相关噪声，并借助矩阵分解统一分析时间噪声相关性以进行更紧的隐私核算。差异在于 LPPA 以噪声差和全局消除噪声影响实现无损聚合，MAFALDA-SGD 以用户级相关噪声及其时间相关性提升隐私核算与性能。"
  },
  {
    "pid": "P2R24C009",
    "answer": "3DINO-ViT 走的是适配 3D 的自监督预训练路径：在约10万次、覆盖10多个器官的多模态多器官 3D 医学影像扫描上预训练，并在分割和分类任务上验证跨模态、跨器官及分布外泛化。Hybrid Tuning 的具体设计路径我无法确认，因此无法完整比较；可确认的是有一种做法通过报告生成目标增加监督，并结合视觉-语言与视觉相关方法来应对 3D 医学影像的稀缺、计算成本和域偏移，但无法确认这就是 Hybrid Tuning 的机制。"
  },
  {
    "pid": "P2R24C010",
    "answer": "EMoE 的机制是训练专家在不同组合中协作并让路由器作高质量选择，使 MoE 在推理时可弹性改变激活专家数量，从而跨越原有推理时扩展墙，把有效扩展范围扩大到训练时 k 的 2–3 倍并提高峰值性能。MoSE 以 slimmable experts 的形式持续移动精度—成本 Pareto 前沿，用显著更少 FLOPs 达到可比性能；但其在推理阶段如何实现可调扩展的具体机制我无法确认，因此不能完整比较两者的机制差异。"
  },
  {
    "pid": "P2R24C011",
    "answer": "SyRe 强调视觉-语言协同强化与闭环细化，支持跨多样临床任务的可扩展按需分析，并能在需要更高精度时进行案例级校正，包括临床医生引导的分割细化。ProFound 和 ProViCNet 则是两种不同预训练路径的视觉基础模型：ProFound 侧重基于 MAE 的重建，ProViCNet 侧重对比学习；它们被用于在五个前列腺多参数 MRI 任务上考察从预训练到微调的迁移，发现预训练与下游任务的对齐程度（如 MMD 等散度指标）会影响迁移表现。差异在于 SyRe 以协同视觉-语言强化和闭环细化构建可按需分析的基础，而 ProFound/ProViCNet 的路径是分别用重建或对比预训练，并评估任务对齐对跨任务迁移的影响。"
  }
]
