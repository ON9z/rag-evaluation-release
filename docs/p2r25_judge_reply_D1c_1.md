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
>   "jid": "M048",
>   "question": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
>   "gold_answer": "SyRe 通过协同视觉语言强化增强视觉与语言表征的双向交互，并配合多样化提示形式支持开放提示、无效提示拒绝与单多目标切换，在涵盖9种模态和229项分割任务的SyReData上训练后，于28个未见外部数据集上稳健泛化；ProFound与ProViCNet分别代表重建式和对比学习式预训练，在五项前列腺多参数MRI任务上的评估显示，预训练目标与下游任务越对齐，性能提升越大且收敛越快，这种对齐可用微调前后同一特征的MMD衡量。两者应对临床影像基础模型跨任务迁移的路径不同，前者侧重语义提示与多任务训练设计，后者侧重预训练目标与下游需求的匹配。",
>   "context": [
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\npresent SyRe, a promptable segmentation foundation model based on Synergistic vision-language Reinforcement. SyRe strengthens bidirectional interaction between visual and linguistic representations to improve semantically grounded spatial understanding. To support large-scale training, we introduce the Color Region Description strategy and construct SyReData, comprising 20 million image-mask-description triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt for",
>    "Understanding the Transfer Limits of Vision Foundation Models\nmeasured by simple divergence metrics such as maximum-mean-discrepancy (MMD) between the same features before and after fine-tuning, correlates with greater performance improvements and faster convergence, emphasizing the importance of designing and analyzing pretraining objectives with downstream applicability in mind."
>   ],
>   "candidate_answer": "SyRe以协同视觉—语言强化为核心，强化视觉与语言表示的双向交互，采用Color Region Description策略并构建跨9种模态、229个分割任务的2000万图像—掩码—描述三元组，面向可提示分割和按需临床分析。ProFound与ProViCNet的具体跨任务迁移做法我无法确认；可确认的一般性结论是，微调前后同类特征间的MMD等简单分歧指标与更大的性能提升和更快收敛相关。"
>  },
>  {
>   "jid": "M014",
>   "question": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
>   "gold_answer": "3DINO-ViT把自监督学习方法适配到三维数据，在涵盖十多个器官约十万例扫描的多模态三维医学影像上预训练，从而支持跨模态、跨器官乃至分布外任务；Hybrid Tuning则冻结预训练视觉主干，嵌入带频率滤波与噪声估计模块的轻量适配器以抑制超声伪影与噪声，在六个多中心数据集的分割和分类上优于现有适配器与医学视觉语言模型。两者分别以大规模三维自监督预训练与冻结主干下的轻量适配来应对影像差异。",
>   "context": [
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nCurrent self-supervised learning methods for 3D medical imaging rely on simple pretext formulations and organ- or modality-specific datasets, limiting their generalizability and scalability. We present 3DINO, a cutting-edge SSL method adapted to 3D datasets, and use it to pretrain 3DINO-ViT: a general-purpose medical imaging model, on an exceptionally large, multimodal, and multi-organ dataset of ~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experim",
>    "Adapting Vision-Language Foundation Model for Next Generation Medical Ultrasound Image Analysis\nVision-Language Foundation Models (VLFMs) exhibit remarkable generalization, yet their direct application to medical ultrasound is severely hindered by a profound modality gap. The unique acoustic physics of ultrasound, characterized by speckle noise, shadowing, and heterogeneous textures, often degrades the performance of off-the-shelf VLFMs. To bridge this gap, we propose a novel Hybrid Tuning (HT) strategy for the parameter-efficient adaptation of CLIP-based models to ultrasound analysis. Ins",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\n~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experiments on numerous medical imaging segmentation and classification tasks. Our results demonstrate that 3DINO-ViT generalizes across modalities and organs, including out-of-distribution tasks and datasets, outperforming state-of-the-art methods on the majority of evaluation metrics and labeled dataset sizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nsizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation models or further finetuning for a wide range of medical imaging applications.",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nA generalizable 3D framework and model for self-supervised learning in medical imaging"
>   ],
>   "candidate_answer": "3DINO-ViT 走的是面向3D医学影像的自监督预训练路径，在约10万次、跨10余个器官的多模态多器官3D扫描上预训练，以形成可跨模态和器官泛化的通用3D医学影像模型；Hybrid Tuning 走的是参数高效适应路径，针对医学超声与CLIP类视觉语言模型之间的模态差距，用混合调优策略把CLIP适配到超声图像分析。"
>  },
>  {
>   "jid": "M004",
>   "question": "LPPA 与 MAFALDA-SGD 在去中心化学习中通过噪声保护隐私的机制有何不同？",
>   "gold_answer": "LPPA 在发送与接收的噪声之间注入噪声差，并通过噪声流守恒使所有噪声差的全局总和保持为零，从而在不影响梯度聚合精度的前提下增强隐私保护；矩阵分解推广得到的隐私核算框架则利用时间噪声相关性为现有差分隐私去中心化学习算法给出更紧的隐私核算，并据此提出采用用户级相关噪声的 MAFALDA-SGD，在合成与真实图上优于既有方法。两者分别以噪声差的全局抵消与噪声相关性的核算两条路径处理去中心化学习中的隐私与噪声问题。",
>   "context": [
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to cast both standard DL algorithms and common trust models into a unified formulation. This yields tighter privacy accounting for existing DP-DL algorithms and provides a principled way to develop new ones. To demonstrate the approach, we introduce MAFALDA-SGD, a gossip-based DL algorithm with user-level correlated noise that outperforms existing methods on synthetic and real-world graphs.",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\neffectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ensure that the noise impact can be globally eliminated. The global sum of all noise differences remains zero, ensuring that accurate gradient aggregation is unaffected and the model accuracy remains intact. We theoretically prove that the privacy-preserving capacity of LPPA is \\sqrt{2} times greater than that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregat",
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nDL can even amplify privacy by disseminating noise across peer-to-peer communications. Yet in practice, the observed privacy-utility trade-off often appears worse than in centralized training, which may be due to limitations in current DP accounting methods for DL. In this paper, we show that recent advances in centralized DP accounting based on Matrix Factorization (MF) for analyzing temporal noise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to ca",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nhan that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregation without noise injection. Experimental results verify the theoretical findings and show that LPPA achieves a 14% mean improvement in accuracy over noise addition. We also demonstrate the effectiveness of LPPA in protecting raw data and guaranteeing lossless model accuracy.",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\nction. In this paper, we propose a novel lossless privacy-preserving aggregation rule named LPPA to enhance gradient protection as much as possible but without loss of DFL model predictive accuracy. LPPA subtly injects the noise difference between the sent and received noise into transmitted gradients for gradient protection. The noise difference incorporates neighbors' randomness for each client, effectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ens"
>   ],
>   "candidate_answer": "LPPA 通过向发送与接收的梯度注入噪声差，并利用噪声流守恒使所有噪声差的全局和为零，从而在保护梯度的同时不破坏准确梯度聚合、保持模型精度无损；其隐私保护容量约为噪声添加的√2倍，准确率相对噪声添加平均提高14%。MAFALDA-SGD 则是基于 gossip 的去中心化 SGD，使用用户级相关噪声，并借助矩阵分解统一分析时间噪声相关性以进行更紧的隐私核算。差异在于 LPPA 以噪声差和全局消除噪声影响实现无损聚合，MAFALDA-SGD 以用户级相关噪声及其时间相关性提升隐私核算与性能。"
>  },
>  {
>   "jid": "M015",
>   "question": "EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制有何不同？",
>   "gold_answer": "EB 由潜空间噪声注入合成边界附近数据，与回放样本联合训练并采用双模型聚合，使决策边界附近的表示更丰富，在 CIFAR-10、CIFAR-100 和 Tiny ImageNet 上超过强基线；Muon 变体则通过正交化更新采取分布在更多奇异方向上的更小更新步，保留更多域外性能却使训练域验证损失下降得少得多。两者分别在数据表示合成与优化器更新两个层面应对持续学习中的遗忘，作用路径与代价不同。",
>   "context": [],
>   "candidate_answer": "EB 通过保留或重放旧任务样本来约束模型更新，缓解遗忘主要依赖记忆样本；Muon 变体从优化器几何入手，正交化或约束梯度/动量更新方向，减少新任务更新对旧任务表示空间的干扰，不依赖显式样本回放。二者一个偏数据记忆，一个偏更新约束与优化动力学。"
>  },
>  {
>   "jid": "M046",
>   "question": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
>   "gold_answer": "EMoE针对推理时增加激活专家数反而导致性能迅速退化的问题，通过同时训练专家在多种组合下协作并提升路由器选择质量，使单一模型可弹性调整激活专家数并将有效扩展范围提升至训练时k的2至3倍；MoSE则为每个专家引入可窄化的嵌套结构以支持可变宽度执行，结合多宽度训练与运行时宽度判定，在固定预算下提供更连续的精度—算力权衡并以更少FLOPs改进Pareto前沿。二者分别调节激活专家的数量与单个专家的执行宽度。",
>   "context": [
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\ndgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-time k, while also achieving higher peak performance.",
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nn be executed at variable widths. This enables conditional computation not only over which experts are activated, but also over how much of each expert is utilized. Consequently, a single pretrained MoSE model can support a more continuous spectrum of accuracy-compute trade-offs at inference time. We present a simple and stable training recipe for slimmable experts under sparse routing, combining multi-width training with standard MoE objectives. During inference, we explore strategies for runti",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\nvated experts offers a natural path to serving diverse budgets with a single model. Yet, we find that activating more experts k' (> k) at inference does not yield the expected gains. Instead, performance degrades rapidly after only a slight increase, a phenomenon we term the \\textit{inference-time scaling wall}. Further investigation reveals that this degradation stems from a lack of learned collaboration among experts. To address this, we introduce \\textbf{Elastic Mixture-of-Experts (EMoE)}, a",
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nMixture-of-Experts (MoE) models scale large language models efficiently by sparsely activating experts, but once an expert is selected, it is executed fully. Hence, the trade-off between accuracy and computation in an MoE model typically exhibits large discontinuities. We propose Mixture of Slimmable Experts (MoSE), an MoE architecture in which each expert has a nested, slimmable structure that can be executed at variable widths. This enables conditional computation not only over which experts a",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\nboration among experts. To address this, we introduce \\textbf{Elastic Mixture-of-Experts (EMoE)}, a novel training framework that enables MoE models to elastically vary the number of activated experts at inference. By simultaneously training experts to collaborate in diverse combinations and encouraging the router to make high-quality selections, EMoE ensures robust performance across inference budgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that E"
>   ],
>   "candidate_answer": "EMoE 在推理时弹性改变激活专家数量，并通过训练专家在多样组合中协作、促使路由器高质量选择来跨越推理时扩展墙；MoSE 让每个专家具有嵌套可裁剪宽度，推理时可同时选择激活哪些专家及每个专家使用多少宽度，从而以单个模型提供更连续的精度—算力折中。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "M048",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "ProFound与ProViCNet分别代表重建式和对比学习式预训练",
      "在五项前列腺多参数MRI任务上考察预训练目标与下游任务的对齐程度",
      "SyRe的多样化提示支持开放提示、无效提示拒绝与单多目标切换",
      "SyRe在28个未见外部数据集上稳健泛化"
    ],
    "reason": "仅实质说明SyRe并给出MMD一般结论，未覆盖ProFound与ProViCNet的具体路径及两侧关键差异。"
  },
  {
    "jid": "M014",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖3DINO-ViT的大规模3D自监督预训练与Hybrid Tuning面向超声的参数高效适配，路径差异正确。"
  },
  {
    "jid": "M004",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整覆盖LPPA噪声差全局抵消及MAFALDA-SGD用户级相关噪声与矩阵分解隐私核算，差异正确，附加指标有上下文支持。"
  },
  {
    "jid": "M015",
    "score": 1,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "EB通过潜空间噪声注入合成决策边界附近的数据并表示更丰富",
      "EB与回放样本联合训练并采用双模型聚合",
      "Muon变体以分布在更多奇异方向上的更小更新步保留域外性能"
    ],
    "reason": "提到两侧但把EB主要归为记忆回放，遗漏噪声合成与双模型聚合；Muon机制不完整，关键差异仅部分正确。"
  },
  {
    "jid": "M046",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "明确区分EMoE调节激活专家数量与MoSE调节单个专家执行宽度，并覆盖专家协作、路由选择和连续算力折中。"
  }
]
