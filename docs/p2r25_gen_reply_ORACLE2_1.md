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
>    "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice\nmore out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (Spearman \\rho = -0.92). Muon takes smaller update steps that spread over more singular directions, yet neither property alone explains retention. In sequential Medical-to-Legal-to-Code training, the Muon variants keep more general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fi",
>    "Continual Learning with Synthetic Boundary Experience Blending\nspired noise into latent features to create boundary-adjacent representations that implicitly regularize decision boundaries. Building on this idea, we propose Experience Blending (EB), a framework that jointly trains on exemplars and SBD through a dual-model aggregation strategy. EB has two components: (1) latent-space noise injection to synthesize boundary data, and (2) end-to-end training that jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature spa"
>   ]
>  },
>  {
>   "pid": "P2R24C004",
>   "question": "LPPA 与 MAFALDA-SGD 在去中心化学习中通过噪声保护隐私的机制有何不同？",
>   "ref": [
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to cast both standard DL algorithms and common trust models into a unified formulation. This yields tighter privacy accounting for existing DP-DL algorithms and provides a principled way to develop new ones. To demonstrate the approach, we introduce MAFALDA-SGD, a gossip-based DL algorithm with user-level correlated noise that outperforms existing methods on synthetic and real-world graphs.",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\neffectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ensure that the noise impact can be globally eliminated. The global sum of all noise differences remains zero, ensuring that accurate gradient aggregation is unaffected and the model accuracy remains intact. We theoretically prove that the privacy-preserving capacity of LPPA is \\sqrt{2} times greater than that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregat"
>   ]
>  },
>  {
>   "pid": "P2R24C009",
>   "question": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
>   "ref": [
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nCurrent self-supervised learning methods for 3D medical imaging rely on simple pretext formulations and organ- or modality-specific datasets, limiting their generalizability and scalability. We present 3DINO, a cutting-edge SSL method adapted to 3D datasets, and use it to pretrain 3DINO-ViT: a general-purpose medical imaging model, on an exceptionally large, multimodal, and multi-organ dataset of ~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experim",
>    "Adapting Vision-Language Foundation Model for Next Generation Medical Ultrasound Image Analysis\nHT) strategy for the parameter-efficient adaptation of CLIP-based models to ultrasound analysis. Instead of updating the pre-trained weights, HT freezes the visual backbone and integrates a specialized lightweight adapter. This adapter features a Frequency Filtering module to suppress domain-specific periodic artifacts and a Noise Estimation module to dynamically calibrate feature representations. Extensive evaluations across six multi-center datasets demonstrate that our HT-enhanced models sign"
>   ]
>  },
>  {
>   "pid": "P2R24C010",
>   "question": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
>   "ref": [
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nMixture-of-Experts (MoE) models scale large language models efficiently by sparsely activating experts, but once an expert is selected, it is executed fully. Hence, the trade-off between accuracy and computation in an MoE model typically exhibits large discontinuities. We propose Mixture of Slimmable Experts (MoSE), an MoE architecture in which each expert has a nested, slimmable structure that can be executed at variable widths. This enables conditional computation not only over which experts a",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\ndgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-time k, while also achieving higher peak performance."
>   ]
>  },
>  {
>   "pid": "P2R24C011",
>   "question": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
>   "ref": [
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\npresent SyRe, a promptable segmentation foundation model based on Synergistic vision-language Reinforcement. SyRe strengthens bidirectional interaction between visual and linguistic representations to improve semantically grounded spatial understanding. To support large-scale training, we introduce the Color Region Description strategy and construct SyReData, comprising 20 million image-mask-description triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt for",
>    "Understanding the Transfer Limits of Vision Foundation Models\nmeasured by simple divergence metrics such as maximum-mean-discrepancy (MMD) between the same features before and after fine-tuning, correlates with greater performance improvements and faster convergence, emphasizing the importance of designing and analyzing pretraining objectives with downstream applicability in mind."
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R24C003",
    "answer": "EB通过在潜在空间注入噪声合成边界邻接样本，并将样本与合成边界数据联合训练、采用双模型聚合，从而隐式正则化决策边界；Muon变体则表现为更新步更小并分散到更多奇异方向，但这两点单独都不能解释保持效果，且更强适应与更大遗忘相关；顺序训练中Muon变体保留更多通用性能，但rank 32时Code执行下降约15个百分点。"
  },
  {
    "pid": "P2R24C004",
    "answer": "LPPA利用噪声流守恒，使所有噪声差值的全局和为零、噪声影响可全局消除，从而不影响准确梯度聚合，其隐私保护能力约为加噪的√2倍且精度接近标准DFL聚合。MAFALDA-SGD是gossip式去中心化学习，使用用户级相关噪声，并通过矩阵分解的统一表述获得更紧的隐私核算，重点在相关噪声与统一隐私记账，而非全局抵消噪声影响。"
  },
  {
    "pid": "P2R24C009",
    "answer": "3DINO-ViT走通用自监督预训练路线：将3DINO适配到3D数据，在约10万份、来自10多个器官且多模态的3D扫描上预训练通用模型。HT走参数高效适配路线：冻结CLIP视觉骨干、不更新预训练权重，加入轻量适配器，并用频率滤波模块抑制周期性域伪影、噪声估计模块动态校准特征，主要面向超声分析并在六个多中心数据集评估。"
  },
  {
    "pid": "P2R24C010",
    "answer": "MoSE把每个专家设计为嵌套可伸缩结构，可在不同宽度执行，从而同时调节选择哪些专家及每个专家执行多宽，使精度—算力折中更连续。EMoE的具体机制我无法确认；可确认的是它据报道能把有效扩展范围扩大到训练时k的2–3倍，并获得更高峰值性能。"
  },
  {
    "pid": "P2R24C011",
    "answer": "SyRe以协同视觉—语言强化为核心，强化视觉与语言表示的双向交互，采用Color Region Description策略并构建跨9种模态、229个分割任务的2000万图像—掩码—描述三元组，面向可提示分割和按需临床分析。ProFound与ProViCNet的具体跨任务迁移做法我无法确认；可确认的一般性结论是，微调前后同类特征间的MMD等简单分歧指标与更大的性能提升和更快收敛相关。"
  }
]
