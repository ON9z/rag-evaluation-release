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
>   "jid": "M034",
>   "question": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
>   "gold_answer": "3DINO-ViT把自监督学习方法适配到三维数据，在涵盖十多个器官约十万例扫描的多模态三维医学影像上预训练，从而支持跨模态、跨器官乃至分布外任务；Hybrid Tuning则冻结预训练视觉主干，嵌入带频率滤波与噪声估计模块的轻量适配器以抑制超声伪影与噪声，在六个多中心数据集的分割和分类上优于现有适配器与医学视觉语言模型。两者分别以大规模三维自监督预训练与冻结主干下的轻量适配来应对影像差异。",
>   "context": [
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nCurrent self-supervised learning methods for 3D medical imaging rely on simple pretext formulations and organ- or modality-specific datasets, limiting their generalizability and scalability. We present 3DINO, a cutting-edge SSL method adapted to 3D datasets, and use it to pretrain 3DINO-ViT: a general-purpose medical imaging model, on an exceptionally large, multimodal, and multi-organ dataset of ~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experim",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\n~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experiments on numerous medical imaging segmentation and classification tasks. Our results demonstrate that 3DINO-ViT generalizes across modalities and organs, including out-of-distribution tasks and datasets, outperforming state-of-the-art methods on the majority of evaluation metrics and labeled dataset sizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nsizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation models or further finetuning for a wide range of medical imaging applications.",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nA generalizable 3D framework and model for self-supervised learning in medical imaging",
>    "Adapting Vision-Language Foundation Model for Next Generation Medical Ultrasound Image Analysis\nVision-Language Foundation Models (VLFMs) exhibit remarkable generalization, yet their direct application to medical ultrasound is severely hindered by a profound modality gap. The unique acoustic physics of ultrasound, characterized by speckle noise, shadowing, and heterogeneous textures, often degrades the performance of off-the-shelf VLFMs. To bridge this gap, we propose a novel Hybrid Tuning (HT) strategy for the parameter-efficient adaptation of CLIP-based models to ultrasound analysis. Ins"
>   ],
>   "candidate_answer": "3DINO-ViT 走大规模三维自监督预训练路径：在约10万例、覆盖10余器官的多模态多器官三维医学影像上预训练通用模型，并验证跨模态、跨器官及分布外泛化；Hybrid Tuning 走参数高效适配路径：面向 CLIP 类视觉-语言基础模型在医学超声中的应用，用混合调优弥合超声斑点噪声、遮挡和异质纹理造成的模态鸿沟。"
>  },
>  {
>   "jid": "M008",
>   "question": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
>   "gold_answer": "EMoE针对推理时增加激活专家数反而导致性能迅速退化的问题，通过同时训练专家在多种组合下协作并提升路由器选择质量，使单一模型可弹性调整激活专家数并将有效扩展范围提升至训练时k的2至3倍；MoSE则为每个专家引入可窄化的嵌套结构以支持可变宽度执行，结合多宽度训练与运行时宽度判定，在固定预算下提供更连续的精度—算力权衡并以更少FLOPs改进Pareto前沿。二者分别调节激活专家的数量与单个专家的执行宽度。",
>   "context": [
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nMixture-of-Experts (MoE) models scale large language models efficiently by sparsely activating experts, but once an expert is selected, it is executed fully. Hence, the trade-off between accuracy and computation in an MoE model typically exhibits large discontinuities. We propose Mixture of Slimmable Experts (MoSE), an MoE architecture in which each expert has a nested, slimmable structure that can be executed at variable widths. This enables conditional computation not only over which experts a",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\ndgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-time k, while also achieving higher peak performance."
>   ],
>   "candidate_answer": "MoSE把每个专家设计为嵌套可伸缩结构，可在不同宽度执行，从而同时调节选择哪些专家及每个专家执行多宽，使精度—算力折中更连续。EMoE的具体机制我无法确认；可确认的是它据报道能把有效扩展范围扩大到训练时k的2–3倍，并获得更高峰值性能。"
>  },
>  {
>   "jid": "M049",
>   "question": "EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制有何不同？",
>   "gold_answer": "EB 由潜空间噪声注入合成边界附近数据，与回放样本联合训练并采用双模型聚合，使决策边界附近的表示更丰富，在 CIFAR-10、CIFAR-100 和 Tiny ImageNet 上超过强基线；Muon 变体则通过正交化更新采取分布在更多奇异方向上的更小更新步，保留更多域外性能却使训练域验证损失下降得少得多。两者分别在数据表示合成与优化器更新两个层面应对持续学习中的遗忘，作用路径与代价不同。",
>   "context": [
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\ndel sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer.",
>    "Soup to go: mitigating forgetting during continual learning with model averaging\nIn continual learning, where task data arrives in a sequence, fine-tuning on later tasks will often lead to performance degradation on earlier tasks. This is especially pronounced when these tasks come from diverse domains. In this setting, how can we mitigate catastrophic forgetting of earlier tasks and retain what the model has learned with minimal computational expenses? Inspired by other merging methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that",
>    "Little By Little: Continual Learning via Self-Activated Sparse Mixture-of-Rank Adaptive Learning\nContinual learning (CL) with large pre-trained models is challenged by catastrophic forgetting and task interference. Existing LoRA-based Mixture-of-Experts (MoE) approaches mitigate forgetting by assigning and freezing task-specific adapters, but suffer from interference, redundancy, and ambiguous routing due to coarse adapter-level selection. However, this design introduces three key challenges: 1) Interference: Activating full LoRA experts per input leads to subspace interference and prevents",
>    "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice\nmore out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (Spearman \\rho = -0.92). Muon takes smaller update steps that spread over more singular directions, yet neither property alone explains retention. In sequential Medical-to-Legal-to-Code training, the Muon variants keep more general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fi",
>    "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice\nMuon, an optimizer that orthogonalizes its updates, has shown promising retention in continual learning. We ask whether this reflects better preservation of existing capabilities or simply weaker adaptation. On Llama-3.2-3B-Instruct, we train LoRA adapters with AdamW, Whole Muon and Per-Head Muon on medical, legal and code data at four ranks, using a shared learning rate. Both Muon variants retain more out-of-domain performance, but they also reduce the training-domain validation loss far less;"
>   ],
>   "candidate_answer": "我无法确认 EB 在持续学习中缓解灾难性遗忘的具体机制，因此无法完整比较其与 Muon 变体的差异。就可确认的信息看，Muon 变体通过正交化更新，更新步较小且分布在更多奇异方向，但这两点单独都不能解释保留效果；Muon 变体保留更多域外性能，却对训练域验证损失的降低更少，表现为适应较弱，且更强适应与更大遗忘相关；在 Medical-to-Legal-to-Code 顺序训练中保留更多通用性能，但 rank 32 时 Code 执行约下降15个百分点。"
>  },
>  {
>   "jid": "M038",
>   "question": "LPPA 与 MAFALDA-SGD 在去中心化学习中通过噪声保护隐私的机制有何不同？",
>   "gold_answer": "LPPA 在发送与接收的噪声之间注入噪声差，并通过噪声流守恒使所有噪声差的全局总和保持为零，从而在不影响梯度聚合精度的前提下增强隐私保护；矩阵分解推广得到的隐私核算框架则利用时间噪声相关性为现有差分隐私去中心化学习算法给出更紧的隐私核算，并据此提出采用用户级相关噪声的 MAFALDA-SGD，在合成与真实图上优于既有方法。两者分别以噪声差的全局抵消与噪声相关性的核算两条路径处理去中心化学习中的隐私与噪声问题。",
>   "context": [
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to cast both standard DL algorithms and common trust models into a unified formulation. This yields tighter privacy accounting for existing DP-DL algorithms and provides a principled way to develop new ones. To demonstrate the approach, we introduce MAFALDA-SGD, a gossip-based DL algorithm with user-level correlated noise that outperforms existing methods on synthetic and real-world graphs.",
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nDecentralized Learning (DL) enables users to collaboratively train models without sharing raw data by iteratively averaging local updates with neighbors in a network graph. This setting is increasingly popular for its scalability and its ability to keep data local under user control. Strong privacy guarantees in DL are typically achieved through Differential Privacy (DP), with results showing that DL can even amplify privacy by disseminating noise across peer-to-peer communications. Yet in pract",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nction. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to enhance gradient protection as much as possible but without loss of DFL model predictive accuracy. LPPA subtly injects the noise difference between the sent and received noise into transmitted gradients for gradient protection. The noise difference incorporates neighbors' randomness for each client, effectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ens",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nPrivacy concerns arise as sensitive data proliferate. Despite decentralized federated learning (DFL) aggregating gradients from neighbors to avoid direct data transmission, it still poses indirect data leaks from the transmitted gradients. Existing privacy-preserving methods for DFL add noise to gradients. They either diminish the model predictive accuracy or suffer from ineffective gradient protection. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\neffectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ensure that the noise impact can be globally eliminated. The global sum of all noise differences remains zero, ensuring that accurate gradient aggregation is unaffected and the model accuracy remains intact. We theoretically prove that the privacy-preserving capacity of LPPA is \\sqrt{2} times greater than that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregat"
>   ],
>   "candidate_answer": "LPPA 通过在发送与接收梯度间注入“噪声差”并利用邻居随机性来保护梯度，同时依靠噪声流守恒使全局噪声影响相互抵消，从而不影响准确梯度聚合，且隐私保护能力约为噪声添加的√2倍；MAFALDA-SGD 则是基于 gossip 的去中心化学习算法，采用用户级相关噪声，并通过矩阵分解统一框架获得更紧的隐私会计。"
>  },
>  {
>   "jid": "M016",
>   "question": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
>   "gold_answer": "SyRe 通过协同视觉语言强化增强视觉与语言表征的双向交互，并配合多样化提示形式支持开放提示、无效提示拒绝与单多目标切换，在涵盖9种模态和229项分割任务的SyReData上训练后，于28个未见外部数据集上稳健泛化；ProFound与ProViCNet分别代表重建式和对比学习式预训练，在五项前列腺多参数MRI任务上的评估显示，预训练目标与下游任务越对齐，性能提升越大且收敛越快，这种对齐可用微调前后同一特征的MMD衡量。两者应对临床影像基础模型跨任务迁移的路径不同，前者侧重语义提示与多任务训练设计，后者侧重预训练目标与下游需求的匹配。",
>   "context": [],
>   "candidate_answer": "SyRe 更偏向在跨任务迁移中补充或重构监督信号与任务间对齐（如用合成或重标方式弥合不同临床任务的数据与标签差异），让基础模型适配新任务；ProFound 和 ProViCNet 更侧重基于临床影像基础模型的预训练表示，通过提示、轻量适配或任务头完成跨任务迁移。简言之，SyRe 补的是任务监督与数据层，ProFound、ProViCNet 补的是模型适配层。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "M034",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧路径与关键差异均覆盖；3D自监督预训练对参数高效适配，与参考答案等价。"
  },
  {
    "jid": "M008",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "EMoE同时训练专家在多种组合下协作并提升路由器选择质量",
      "EMoE使单一模型弹性调整激活专家数",
      "二者分别调节激活专家数量与单个专家执行宽度",
      "MoSE多宽度训练、运行时宽度判定及以更少FLOPs改进Pareto前沿"
    ],
    "reason": "仅完整说明MoSE，EMoE只给扩展结果且自述无法确认机制，未形成机制比较。"
  },
  {
    "jid": "M049",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "EB在潜空间注入噪声以合成决策边界附近数据",
      "EB与回放样本联合训练并采用双模型聚合",
      "EB在CIFAR-10、CIFAR-100和Tiny ImageNet上超过强基线",
      "关键差异：EB在数据表示合成层面、Muon变体在优化器更新层面应对遗忘"
    ],
    "reason": "仅说明Muon变体，缺失EB的噪声注入、回放与双模型聚合机制，无法完整比较。"
  },
  {
    "jid": "M038",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整覆盖LPPA噪声差全局抵消与MAFALDA-SGD相关噪声及更紧核算，差异正确。"
  },
  {
    "jid": "M016",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SyRe通过协同视觉语言强化增强视觉与语言表征双向交互",
      "SyRe配合多样化提示支持开放提示、无效提示拒绝与单多目标切换",
      "SyReData涵盖9种模态和229项分割任务并在28个未见外部数据集泛化",
      "ProFound与ProViCNet分别代表重建式和对比学习式预训练",
      "五项前列腺多参数MRI任务显示预训练目标与下游任务对齐越强，提升越大且收敛越快",
      "该对齐可用微调前后同一特征的MMD衡量"
    ],
    "reason": "将SyRe写成合成或重标监督，并称ProFound等用提示、轻量适配，均无依据且偏离参考结论。"
  }
]
