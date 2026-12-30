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
>    "Soup to go: mitigating forgetting during continual learning with model averaging\nIn continual learning, where task data arrives in a sequence, fine-tuning on later tasks will often lead to performance degradation on earlier tasks. This is especially pronounced when these tasks come from diverse domains. In this setting, how can we mitigate catastrophic forgetting of earlier tasks and retain what the model has learned with minimal computational expenses? Inspired by other merging methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nContinual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can interfere with previously learned information, causing the model to forget earlier knowledge in favor of the new, a phenomenon known as catastrophic forgetting. Although large pre-trained models can partially mitigate forgetting by leveraging their existing knowledge and over-parameterization, they often struggle when",
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\ndel sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer.",
>    "Little By Little: Continual Learning via Self-Activated Sparse Mixture-of-Rank Adaptive Learning\nContinual learning (CL) with large pre-trained models is challenged by catastrophic forgetting and task interference. Existing LoRA-based Mixture-of-Experts (MoE) approaches mitigate forgetting by assigning and freezing task-specific adapters, but suffer from interference, redundancy, and ambiguous routing due to coarse adapter-level selection. However, this design introduces three key challenges: 1) Interference: Activating full LoRA experts per input leads to subspace interference and prevents",
>    "Continual Learning with Synthetic Boundary Experience Blending\nContinual learning (CL) seeks to mitigate catastrophic forgetting when models are trained with sequential tasks. A common approach, experience replay (ER), stores past exemplars but only sparsely approximates the data distribution, yielding fragile and oversimplified decision boundaries. We address this limitation by introducing synthetic boundary data (SBD), generated via differential privacy: inspired noise into latent features to create boundary-adjacent representations that implicitly regula"
>   ]
>  },
>  {
>   "pid": "P2R24C004",
>   "question": "LPPA 与 MAFALDA-SGD 在去中心化学习中通过噪声保护隐私的机制有何不同？",
>   "ref": [
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to cast both standard DL algorithms and common trust models into a unified formulation. This yields tighter privacy accounting for existing DP-DL algorithms and provides a principled way to develop new ones. To demonstrate the approach, we introduce MAFALDA-SGD, a gossip-based DL algorithm with user-level correlated noise that outperforms existing methods on synthetic and real-world graphs.",
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nDecentralized Learning (DL) enables users to collaboratively train models without sharing raw data by iteratively averaging local updates with neighbors in a network graph. This setting is increasingly popular for its scalability and its ability to keep data local under user control. Strong privacy guarantees in DL are typically achieved through Differential Privacy (DP), with results showing that DL can even amplify privacy by disseminating noise across peer-to-peer communications. Yet in pract",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nction. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to enhance gradient protection as much as possible but without loss of DFL model predictive accuracy. LPPA subtly injects the noise difference between the sent and received noise into transmitted gradients for gradient protection. The noise difference incorporates neighbors' randomness for each client, effectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ens",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nPrivacy concerns arise as sensitive data proliferate. Despite decentralized federated learning (DFL) aggregating gradients from neighbors to avoid direct data transmission, it still poses indirect data leaks from the transmitted gradients. Existing privacy-preserving methods for DFL add noise to gradients. They either diminish the model predictive accuracy or suffer from ineffective gradient protection. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\neffectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ensure that the noise impact can be globally eliminated. The global sum of all noise differences remains zero, ensuring that accurate gradient aggregation is unaffected and the model accuracy remains intact. We theoretically prove that the privacy-preserving capacity of LPPA is \\sqrt{2} times greater than that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregat"
>   ]
>  },
>  {
>   "pid": "P2R24C009",
>   "question": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
>   "ref": [
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nCurrent self-supervised learning methods for 3D medical imaging rely on simple pretext formulations and organ- or modality-specific datasets, limiting their generalizability and scalability. We present 3DINO, a cutting-edge SSL method adapted to 3D datasets, and use it to pretrain 3DINO-ViT: a general-purpose medical imaging model, on an exceptionally large, multimodal, and multi-organ dataset of ~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experim",
>    "Adapting Vision-Language Foundation Model for Next Generation Medical Ultrasound Image Analysis\nVision-Language Foundation Models (VLFMs) exhibit remarkable generalization, yet their direct application to medical ultrasound is severely hindered by a profound modality gap. The unique acoustic physics of ultrasound, characterized by speckle noise, shadowing, and heterogeneous textures, often degrades the performance of off-the-shelf VLFMs. To bridge this gap, we propose a novel Hybrid Tuning (HT) strategy for the parameter-efficient adaptation of CLIP-based models to ultrasound analysis. Ins",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\n~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experiments on numerous medical imaging segmentation and classification tasks. Our results demonstrate that 3DINO-ViT generalizes across modalities and organs, including out-of-distribution tasks and datasets, outperforming state-of-the-art methods on the majority of evaluation metrics and labeled dataset sizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nsizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation models or further finetuning for a wide range of medical imaging applications.",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nA generalizable 3D framework and model for self-supervised learning in medical imaging"
>   ]
>  },
>  {
>   "pid": "P2R24C010",
>   "question": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
>   "ref": [
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nn be executed at variable widths. This enables conditional computation not only over which experts are activated, but also over how much of each expert is utilized. Consequently, a single pretrained MoSE model can support a more continuous spectrum of accuracy-compute trade-offs at inference time. We present a simple and stable training recipe for slimmable experts under sparse routing, combining multi-width training with standard MoE objectives. During inference, we explore strategies for runti",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\nboration among experts. To address this, we introduce \\textbf{Elastic Mixture-of-Experts (EMoE)}, a novel training framework that enables MoE models to elastically vary the number of activated experts at inference. By simultaneously training experts to collaborate in diverse combinations and encouraging the router to make high-quality selections, EMoE ensures robust performance across inference budgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that E",
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nMoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\ndgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-time k, while also achieving higher peak performance.",
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nMixture-of-Experts (MoE) models scale large language models efficiently by sparsely activating experts, but once an expert is selected, it is executed fully. Hence, the trade-off between accuracy and computation in an MoE model typically exhibits large discontinuities. We propose Mixture of Slimmable Experts (MoSE), an MoE architecture in which each expert has a nested, slimmable structure that can be executed at variable widths. This enables conditional computation not only over which experts a"
>   ]
>  },
>  {
>   "pid": "P2R24C011",
>   "question": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
>   "ref": [
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\niption triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt forms further enables open-ended prompting, invalid-prompt rejection and flexible switching between single- and multi-target analysis. SyRe achieves accurate text-prompted segmentation across diverse clinical scenarios, with particularly strong performance on disease-related targets. Across 28 unseen external datasets, including 20 cancer types and multinational in-house cohorts, SyRe generalizes rob",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\npresent SyRe, a promptable segmentation foundation model based on Synergistic vision-language Reinforcement. SyRe strengthens bidirectional interaction between visual and linguistic representations to improve semantically grounded spatial understanding. To support large-scale training, we introduce the Color Region Description strategy and construct SyReData, comprising 20 million image-mask-description triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt for",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\nAccurate delineation of tumors and surrounding organs-at-risk is essential for radiotherapy, surgery and treatment response assessment, yet remains time-consuming and expertise-intensive. Existing artificial intelligence systems often require manual spatial prompts or task-specific retraining, while generic class labels provide limited semantic grounding for heterogeneous disease targets. Here we present SyRe, a promptable segmentation foundation model based on Synergistic vision-language Reinfo",
>    "Understanding the Transfer Limits of Vision Foundation Models\nncrete real-world clinical area, we assess two VFMs, a reconstruction-focused MAE-based model (ProFound) and a contrastive-learning-based model (ProViCNet), on five prostate multiparametric MR imaging tasks, examining how such task alignment influences transfer performance, i.e., from pretraining to fine-tuning. Our findings indicate that better alignment between pretraining and downstream tasks, measured by simple divergence metrics such as maximum-mean-discrepancy (MMD) between the same featur",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\nxternal datasets, including 20 cancer types and multinational in-house cohorts, SyRe generalizes robustly under real-world distribution shifts. SyRe-generated masks also preserve clinically relevant quantitative information in pathology and yield radiomics features that stratify survival and improve prognostic modeling across five retrospective CT and MRI tumor cohorts. Finally, clinician-in-the-loop refinement enables efficient case-level correction when greater precision is required. These res"
>   ]
>  }
> ]

---

## 顾问答复

[
  {"pid":"P2R24C003","answer":"我无法确认 EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制差异；无法核实二者的具体定义与做法。"},
  {"pid":"P2R24C004","answer":"LPPA 通过在发送与接收梯度间注入“噪声差”并利用邻居随机性来保护梯度，同时依靠噪声流守恒使全局噪声影响相互抵消，从而不影响准确梯度聚合，且隐私保护能力约为噪声添加的√2倍；MAFALDA-SGD 则是基于 gossip 的去中心化学习算法，采用用户级相关噪声，并通过矩阵分解统一框架获得更紧的隐私会计。"},
  {"pid":"P2R24C009","answer":"3DINO-ViT 走的是面向3D医学影像的自监督预训练路径，在约10万次、跨10余个器官的多模态多器官3D扫描上预训练，以形成可跨模态和器官泛化的通用3D医学影像模型；Hybrid Tuning 走的是参数高效适应路径，针对医学超声与CLIP类视觉语言模型之间的模态差距，用混合调优策略把CLIP适配到超声图像分析。"},
  {"pid":"P2R24C010","answer":"EMoE 通过弹性改变推理时激活的专家数量来实现精度—算力调节，并训练专家在不同组合下协作、让路由器做高质量选择，从而把有效扩展范围扩大到训练时k的2—3倍；MoSE 则让每个专家具有嵌套、可瘦身结构，推理时按可变宽度执行专家，不仅选择激活哪些专家，还决定每个专家使用多少，因此能提供更连续的精度—算力权衡谱。"},
  {"pid":"P2R24C011","answer":"SyRe 通过协同视觉—语言强化和多样化提示训练提示式分割基础模型，构建跨9种模态、229个分割任务的大规模图像—掩码—描述数据，支持开放提示、无效提示拒绝及单/多目标切换，以增强跨任务和跨数据集泛化；ProFound 与 ProViCNet 则是在前列腺多参数MRI的五项任务上评估视觉基础模型的迁移限制，比较重建型MAE模型与对比学习模型，并考察预训练与下游任务对齐程度（如MMD）对迁移性能的影响。"}
]
