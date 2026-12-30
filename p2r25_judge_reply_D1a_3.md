# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）、given context（生成时可见的参考上下文）与 candidate_answer（待判答案）。请依据 question、gold_answer、given context 与 candidate_answer 判分，不要脑补外部知识。
> 判分标准（三档）：
> - score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价；允许含有 given context 支持且不与 gold_answer 矛盾的额外细节；没有实质性编造或矛盾。
> - score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，或含少量 given context 与 gold_answer 均不支持的附加说法但核心方向未错；没有实质性矛盾。
> - score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold_answer 或 given context 矛盾、编造 given context 与 gold_answer 均不支持的事实/数字/名称、无关、明确拒答或空白。
> 判定细则：
> - hallucinated_or_unsupported：仅当包含 given context 与 gold_answer 均不支持的实质性事实/数字/名称，或与二者之一矛盾；given context 支持的细节即使 gold_answer 未提及也不计为幻觉；同义改写或合理概括不算。
> - 若 candidate 的细节被 given context 支持但不见于或不同于 gold_answer，不记为 hallucination；score 以核心结论是否与 gold_answer 等价为主，并在 reason 注明该冲突。
> - missing_key_points：只列 gold_answer 中缺失的关键点，不列 gold_answer 之外的细节。
> - D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold_answer/context 对照。
> 若 given context 为空，表示生成时未提供参考上下文；仅按 gold_answer 判断，不假定外部知识。
> 请给字段：
> - both_sides (bool)：是否同时实质覆盖两侧；
> - difference_correct (bool)：关键差异/比较关系是否正确；
> - hallucinated_or_unsupported (bool)：按上述细则判定；
> - refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
> - missing_key_points (list of strings，可为空)；
> - reason (<=60字)。
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "M027",
>   "question": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
>   "gold_answer": "3DINO-ViT把自监督学习方法适配到三维数据，在涵盖十多个器官约十万例扫描的多模态三维医学影像上预训练，从而支持跨模态、跨器官乃至分布外任务；Hybrid Tuning则冻结预训练视觉主干，嵌入带频率滤波与噪声估计模块的轻量适配器以抑制超声伪影与噪声，在六个多中心数据集的分割和分类上优于现有适配器与医学视觉语言模型。两者分别以大规模三维自监督预训练与冻结主干下的轻量适配来应对影像差异。",
>   "context": [
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nCurrent self-supervised learning methods for 3D medical imaging rely on simple pretext formulations and organ- or modality-specific datasets, limiting their generalizability and scalability. We present 3DINO, a cutting-edge SSL method adapted to 3D datasets, and use it to pretrain 3DINO-ViT: a general-purpose medical imaging model, on an exceptionally large, multimodal, and multi-organ dataset of ~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experim",
>    "Adapting Vision-Language Foundation Model for Next Generation Medical Ultrasound Image Analysis\nHT) strategy for the parameter-efficient adaptation of CLIP-based models to ultrasound analysis. Instead of updating the pre-trained weights, HT freezes the visual backbone and integrates a specialized lightweight adapter. This adapter features a Frequency Filtering module to suppress domain-specific periodic artifacts and a Noise Estimation module to dynamically calibrate feature representations. Extensive evaluations across six multi-center datasets demonstrate that our HT-enhanced models sign"
>   ],
>   "candidate_answer": "3DINO-ViT走通用自监督预训练路线：将3DINO适配到3D数据，在约10万份、来自10多个器官且多模态的3D扫描上预训练通用模型。HT走参数高效适配路线：冻结CLIP视觉骨干、不更新预训练权重，加入轻量适配器，并用频率滤波模块抑制周期性域伪影、噪声估计模块动态校准特征，主要面向超声分析并在六个多中心数据集评估。"
>  },
>  {
>   "jid": "M018",
>   "question": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
>   "gold_answer": "SyRe 通过协同视觉语言强化增强视觉与语言表征的双向交互，并配合多样化提示形式支持开放提示、无效提示拒绝与单多目标切换，在涵盖9种模态和229项分割任务的SyReData上训练后，于28个未见外部数据集上稳健泛化；ProFound与ProViCNet分别代表重建式和对比学习式预训练，在五项前列腺多参数MRI任务上的评估显示，预训练目标与下游任务越对齐，性能提升越大且收敛越快，这种对齐可用微调前后同一特征的MMD衡量。两者应对临床影像基础模型跨任务迁移的路径不同，前者侧重语义提示与多任务训练设计，后者侧重预训练目标与下游需求的匹配。",
>   "context": [
>    "Understanding the Transfer Limits of Vision Foundation Models\nncrete real-world clinical area, we assess two VFMs, a reconstruction-focused MAE-based model (ProFound) and a contrastive-learning-based model (ProViCNet), on five prostate multiparametric MR imaging tasks, examining how such task alignment influences transfer performance, i.e., from pretraining to fine-tuning. Our findings indicate that better alignment between pretraining and downstream tasks, measured by simple divergence metrics such as maximum-mean-discrepancy (MMD) between the same featur",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\noop refinement enables efficient case-level correction when greater precision is required. These results establish SyRe as a generalizable foundation for scalable quantitative oncology and clinician-guided segmentation refinement.",
>    "Toward Clinically Ready Foundation Models in Medical Image Analysis: Adaptation Mechanisms and Deployment Trade-offs\nFoundation models (FMs) have demonstrated strong transferability across medical imaging tasks, yet their clinical utility depends critically on how pretrained representations are adapted to domain-specific data, supervision regimes, and deployment constraints. Prior surveys primarily emphasize architectural advances and application coverage, while the mechanisms of adaptation and their implications for robustness, calibration, and regulatory feasibility remain insufficiently structured. This rev",
>    "Foundation Models in Medical Image Analysis: A Systematic Review and Meta-Analysis\nd representations that can be adapted to various downstream clinical applications with minimal fine-tuning. However, despite the rapid proliferation of FM research in medical imaging, the field remains fragmented, lacking a unified synthesis that systematically maps the evolution of architectures, training paradigms, and clinical applications across modalities. To address this gap, this review article provides a comprehensive and structured analysis of FMs in medical image analysis. We systemati",
>    "Understanding the Transfer Limits of Vision Foundation Models\nds of downstream vision-and-imaging tasks. Pretraining strategies like masked image reconstruction or contrastive learning shape representations for tasks such as recovery of generic visual patterns or global semantic structures, which may not align with the task-specific requirements of downstream applications including segmentation, classification, or image synthesis. To investigate this in a concrete real-world clinical area, we assess two VFMs, a reconstruction-focused MAE-based model (ProFo"
>   ],
>   "candidate_answer": "SyRe 强调视觉-语言协同强化与闭环细化，支持跨多样临床任务的可扩展按需分析，并能在需要更高精度时进行案例级校正，包括临床医生引导的分割细化。ProFound 和 ProViCNet 则是两种不同预训练路径的视觉基础模型：ProFound 侧重基于 MAE 的重建，ProViCNet 侧重对比学习；它们被用于在五个前列腺多参数 MRI 任务上考察从预训练到微调的迁移，发现预训练与下游任务的对齐程度（如 MMD 等散度指标）会影响迁移表现。差异在于 SyRe 以协同视觉-语言强化和闭环细化构建可按需分析的基础，而 ProFound/ProViCNet 的路径是分别用重建或对比预训练，并评估任务对齐对跨任务迁移的影响。"
>  },
>  {
>   "jid": "M037",
>   "question": "LPPA 与 MAFALDA-SGD 在去中心化学习中通过噪声保护隐私的机制有何不同？",
>   "gold_answer": "LPPA 在发送与接收的噪声之间注入噪声差，并通过噪声流守恒使所有噪声差的全局总和保持为零，从而在不影响梯度聚合精度的前提下增强隐私保护；矩阵分解推广得到的隐私核算框架则利用时间噪声相关性为现有差分隐私去中心化学习算法给出更紧的隐私核算，并据此提出采用用户级相关噪声的 MAFALDA-SGD，在合成与真实图上优于既有方法。两者分别以噪声差的全局抵消与噪声相关性的核算两条路径处理去中心化学习中的隐私与噪声问题。",
>   "context": [
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to cast both standard DL algorithms and common trust models into a unified formulation. This yields tighter privacy accounting for existing DP-DL algorithms and provides a principled way to develop new ones. To demonstrate the approach, we introduce MAFALDA-SGD, a gossip-based DL algorithm with user-level correlated noise that outperforms existing methods on synthetic and real-world graphs.",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nhan that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregation without noise injection. Experimental results verify the theoretical findings and show that LPPA achieves a 14% mean improvement in accuracy over noise addition. We also demonstrate the effectiveness of LPPA in protecting raw data and guaranteeing lossless model accuracy.",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nPrivacy concerns arise as sensitive data proliferate. Despite decentralized federated learning (DFL) aggregating gradients from neighbors to avoid direct data transmission, it still poses indirect data leaks from the transmitted gradients. Existing privacy-preserving methods for DFL add noise to gradients. They either diminish the model predictive accuracy or suffer from ineffective gradient protection. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\neffectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ensure that the noise impact can be globally eliminated. The global sum of all noise differences remains zero, ensuring that accurate gradient aggregation is unaffected and the model accuracy remains intact. We theoretically prove that the privacy-preserving capacity of LPPA is \\sqrt{2} times greater than that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregat",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nction. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to enhance gradient protection as much as possible but without loss of DFL model predictive accuracy. LPPA subtly injects the noise difference between the sent and received noise into transmitted gradients for gradient protection. The noise difference incorporates neighbors' randomness for each client, effectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ens"
>   ],
>   "candidate_answer": "LPPA 将发送与接收噪声之差注入传输梯度，并利用邻居随机性保护数据，同时通过噪声流守恒使全局噪声差之和为零，从而抵消噪声影响、保持准确聚合与模型精度；MAFALDA-SGD 是 gossip 式去中心化学习算法，采用用户级相关噪声，并借矩阵分解统一隐私保证、实现更紧的隐私核算。"
>  },
>  {
>   "jid": "M001",
>   "question": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
>   "gold_answer": "EMoE针对推理时增加激活专家数反而导致性能迅速退化的问题，通过同时训练专家在多种组合下协作并提升路由器选择质量，使单一模型可弹性调整激活专家数并将有效扩展范围提升至训练时k的2至3倍；MoSE则为每个专家引入可窄化的嵌套结构以支持可变宽度执行，结合多宽度训练与运行时宽度判定，在固定预算下提供更连续的精度—算力权衡并以更少FLOPs改进Pareto前沿。二者分别调节激活专家的数量与单个专家的执行宽度。",
>   "context": [],
>   "candidate_answer": "EMoE 通过弹性门控和可变专家配置在推理时按预算增减激活专家或专家子集，实现连续或分档的精度—算力调节；MoSE 主要依靠稀疏专家路由（如 top-k 或按需激活）减少每个 token 实际计算的专家数，通过稀疏度或激活专家数调节算力。前者强调弹性结构与预算自适应的专家分配，后者强调稀疏路由的按需激活；二者都以少激活换低算力、多激活换高精度。"
>  },
>  {
>   "jid": "M010",
>   "question": "EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制有何不同？",
>   "gold_answer": "EB 由潜空间噪声注入合成边界附近数据，与回放样本联合训练并采用双模型聚合，使决策边界附近的表示更丰富，在 CIFAR-10、CIFAR-100 和 Tiny ImageNet 上超过强基线；Muon 变体则通过正交化更新采取分布在更多奇异方向上的更小更新步，保留更多域外性能却使训练域验证损失下降得少得多。两者分别在数据表示合成与优化器更新两个层面应对持续学习中的遗忘，作用路径与代价不同。",
>   "context": [
>    "Soup to go: mitigating forgetting during continual learning with model averaging\nIn continual learning, where task data arrives in a sequence, fine-tuning on later tasks will often lead to performance degradation on earlier tasks. This is especially pronounced when these tasks come from diverse domains. In this setting, how can we mitigate catastrophic forgetting of earlier tasks and retain what the model has learned with minimal computational expenses? Inspired by other merging methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nContinual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can interfere with previously learned information, causing the model to forget earlier knowledge in favor of the new, a phenomenon known as catastrophic forgetting. Although large pre-trained models can partially mitigate forgetting by leveraging their existing knowledge and over-parameterization, they often struggle when",
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\ndel sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer.",
>    "Little By Little: Continual Learning via Self-Activated Sparse Mixture-of-Rank Adaptive Learning\nContinual learning (CL) with large pre-trained models is challenged by catastrophic forgetting and task interference. Existing LoRA-based Mixture-of-Experts (MoE) approaches mitigate forgetting by assigning and freezing task-specific adapters, but suffer from interference, redundancy, and ambiguous routing due to coarse adapter-level selection. However, this design introduces three key challenges: 1) Interference: Activating full LoRA experts per input leads to subspace interference and prevents",
>    "Continual Learning with Synthetic Boundary Experience Blending\nContinual learning (CL) seeks to mitigate catastrophic forgetting when models are trained with sequential tasks. A common approach, experience replay (ER), stores past exemplars but only sparsely approximates the data distribution, yielding fragile and oversimplified decision boundaries. We address this limitation by introducing synthetic boundary data (SBD), generated via differential privacy: inspired noise into latent features to create boundary-adjacent representations that implicitly regula"
>   ],
>   "candidate_answer": "我无法确认 EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制差异；无法核实二者的具体定义与做法。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "M027",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比3DINO-ViT大规模三维自监督预训练与HT冻结主干加滤波/噪声适配器，关键差异正确。"
  },
  {
    "jid": "M018",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SyRe的多样化提示形式及开放提示、无效提示拒绝、单多目标切换支持，以及9种模态、229项分割任务和28个外部数据集泛化结果",
      "ProFound与ProViCNet中预训练与下游任务越对齐则性能提升越大且收敛越快"
    ],
    "reason": "两侧均有覆盖，但遗漏SyRe提示形式/多任务训练及外部泛化，且未说明对齐提升的方向和收敛优势。"
  },
  {
    "jid": "M037",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整说明LPPA噪声差与噪声流守恒及MAFALDA-SGD用户级相关噪声和矩阵分解更紧核算，差异清楚。"
  },
  {
    "jid": "M001",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "EMoE通过多专家组合协作训练并提升路由器选择质量，将有效扩展范围提至训练时k的2至3倍",
      "MoSE为每个专家引入可窄化的嵌套结构，支持可变宽度执行、多宽度训练与运行时宽度判定，并以更少FLOPs改进Pareto前沿",
      "二者关键差异是分别调节激活专家数量与单个专家的执行宽度"
    ],
    "reason": "将MoSE误述为稀疏路由和激活专家数调节，实际应为专家嵌套可变宽度；EMoE机制也缺失，比较核心错误。"
  },
  {
    "jid": "M010",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "EB通过潜空间噪声合成边界附近数据，与回放样本联合训练并采用双模型聚合",
      "Muon变体通过正交化更新使更新步分布在更多奇异方向，保留域外性能但训练域验证损失下降更少"
    ],
    "reason": "明确表示无法确认和核实两者的机制差异，属于拒答。"
  }
]
