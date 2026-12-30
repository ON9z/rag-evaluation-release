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
>   "jid": "M045",
>   "question": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
>   "gold_answer": "SyRe 通过协同视觉语言强化增强视觉与语言表征的双向交互，并配合多样化提示形式支持开放提示、无效提示拒绝与单多目标切换，在涵盖9种模态和229项分割任务的SyReData上训练后，于28个未见外部数据集上稳健泛化；ProFound与ProViCNet分别代表重建式和对比学习式预训练，在五项前列腺多参数MRI任务上的评估显示，预训练目标与下游任务越对齐，性能提升越大且收敛越快，这种对齐可用微调前后同一特征的MMD衡量。两者应对临床影像基础模型跨任务迁移的路径不同，前者侧重语义提示与多任务训练设计，后者侧重预训练目标与下游需求的匹配。",
>   "context": [
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\niption triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt forms further enables open-ended prompting, invalid-prompt rejection and flexible switching between single- and multi-target analysis. SyRe achieves accurate text-prompted segmentation across diverse clinical scenarios, with particularly strong performance on disease-related targets. Across 28 unseen external datasets, including 20 cancer types and multinational in-house cohorts, SyRe generalizes rob",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\npresent SyRe, a promptable segmentation foundation model based on Synergistic vision-language Reinforcement. SyRe strengthens bidirectional interaction between visual and linguistic representations to improve semantically grounded spatial understanding. To support large-scale training, we introduce the Color Region Description strategy and construct SyReData, comprising 20 million image-mask-description triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt for",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\nAccurate delineation of tumors and surrounding organs-at-risk is essential for radiotherapy, surgery and treatment response assessment, yet remains time-consuming and expertise-intensive. Existing artificial intelligence systems often require manual spatial prompts or task-specific retraining, while generic class labels provide limited semantic grounding for heterogeneous disease targets. Here we present SyRe, a promptable segmentation foundation model based on Synergistic vision-language Reinfo",
>    "Understanding the Transfer Limits of Vision Foundation Models\nncrete real-world clinical area, we assess two VFMs, a reconstruction-focused MAE-based model (ProFound) and a contrastive-learning-based model (ProViCNet), on five prostate multiparametric MR imaging tasks, examining how such task alignment influences transfer performance, i.e., from pretraining to fine-tuning. Our findings indicate that better alignment between pretraining and downstream tasks, measured by simple divergence metrics such as maximum-mean-discrepancy (MMD) between the same featur",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\nxternal datasets, including 20 cancer types and multinational in-house cohorts, SyRe generalizes robustly under real-world distribution shifts. SyRe-generated masks also preserve clinically relevant quantitative information in pathology and yield radiomics features that stratify survival and improve prognostic modeling across five retrospective CT and MRI tumor cohorts. Finally, clinician-in-the-loop refinement enables efficient case-level correction when greater precision is required. These res"
>   ],
>   "candidate_answer": "SyRe 通过协同视觉—语言强化和多样化提示训练提示式分割基础模型，构建跨9种模态、229个分割任务的大规模图像—掩码—描述数据，支持开放提示、无效提示拒绝及单/多目标切换，以增强跨任务和跨数据集泛化；ProFound 与 ProViCNet 则是在前列腺多参数MRI的五项任务上评估视觉基础模型的迁移限制，比较重建型MAE模型与对比学习模型，并考察预训练与下游任务对齐程度（如MMD）对迁移性能的影响。"
>  },
>  {
>   "jid": "M019",
>   "question": "LPPA 与 MAFALDA-SGD 在去中心化学习中通过噪声保护隐私的机制有何不同？",
>   "gold_answer": "LPPA 在发送与接收的噪声之间注入噪声差，并通过噪声流守恒使所有噪声差的全局总和保持为零，从而在不影响梯度聚合精度的前提下增强隐私保护；矩阵分解推广得到的隐私核算框架则利用时间噪声相关性为现有差分隐私去中心化学习算法给出更紧的隐私核算，并据此提出采用用户级相关噪声的 MAFALDA-SGD，在合成与真实图上优于既有方法。两者分别以噪声差的全局抵消与噪声相关性的核算两条路径处理去中心化学习中的隐私与噪声问题。",
>   "context": [
>    "Unified Privacy Guarantees for Decentralized Learning via Matrix Factorization\nise correlations can also be leveraged in DL. By generalizing existing MF results, we show how to cast both standard DL algorithms and common trust models into a unified formulation. This yields tighter privacy accounting for existing DP-DL algorithms and provides a principled way to develop new ones. To demonstrate the approach, we introduce MAFALDA-SGD, a gossip-based DL algorithm with user-level correlated noise that outperforms existing methods on synthetic and real-world graphs.",
>    "Lossless Privacy-Preserving Aggregation for Decentralized Federated Learning\neffectively safeguarding against data leaks. LPPA employs the noise flow conservation theory to ensure that the noise impact can be globally eliminated. The global sum of all noise differences remains zero, ensuring that accurate gradient aggregation is unaffected and the model accuracy remains intact. We theoretically prove that the privacy-preserving capacity of LPPA is \\sqrt{2} times greater than that of noise addition, while maintaining comparable model accuracy to the standard DFL aggregat"
>   ],
>   "candidate_answer": "LPPA利用噪声流守恒，使所有噪声差值的全局和为零、噪声影响可全局消除，从而不影响准确梯度聚合，其隐私保护能力约为加噪的√2倍且精度接近标准DFL聚合。MAFALDA-SGD是gossip式去中心化学习，使用用户级相关噪声，并通过矩阵分解的统一表述获得更紧的隐私核算，重点在相关噪声与统一隐私记账，而非全局抵消噪声影响。"
>  },
>  {
>   "jid": "M042",
>   "question": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
>   "gold_answer": "3DINO-ViT把自监督学习方法适配到三维数据，在涵盖十多个器官约十万例扫描的多模态三维医学影像上预训练，从而支持跨模态、跨器官乃至分布外任务；Hybrid Tuning则冻结预训练视觉主干，嵌入带频率滤波与噪声估计模块的轻量适配器以抑制超声伪影与噪声，在六个多中心数据集的分割和分类上优于现有适配器与医学视觉语言模型。两者分别以大规模三维自监督预训练与冻结主干下的轻量适配来应对影像差异。",
>   "context": [],
>   "candidate_answer": "3DINO-ViT 走自监督预训练路线：以 DINO 式自蒸馏在三维医学影像上学习可迁移的 3D ViT 表征，再迁移到多模态或多任务；Hybrid Tuning 走基础模型适配路线：保留大部分预训练参数，联合轻量适配模块、提示或任务头做混合微调，在跨模态泛化时保留通用先验并注入任务特定能力。前者重在先学通用表征，后者重在低代价改写已有表征。"
>  },
>  {
>   "jid": "M035",
>   "question": "EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制有何不同？",
>   "gold_answer": "EB 由潜空间噪声注入合成边界附近数据，与回放样本联合训练并采用双模型聚合，使决策边界附近的表示更丰富，在 CIFAR-10、CIFAR-100 和 Tiny ImageNet 上超过强基线；Muon 变体则通过正交化更新采取分布在更多奇异方向上的更小更新步，保留更多域外性能却使训练域验证损失下降得少得多。两者分别在数据表示合成与优化器更新两个层面应对持续学习中的遗忘，作用路径与代价不同。",
>   "context": [
>    "Recurrent Knowledge Identification and Fusion for Language Model Continual Learning\ndel sizes (from 770M to 13B) demonstrate that Recurrent-KIF effectively mitigates catastrophic forgetting and enhances knowledge transfer.",
>    "Soup to go: mitigating forgetting during continual learning with model averaging\nIn continual learning, where task data arrives in a sequence, fine-tuning on later tasks will often lead to performance degradation on earlier tasks. This is especially pronounced when these tasks come from diverse domains. In this setting, how can we mitigate catastrophic forgetting of earlier tasks and retain what the model has learned with minimal computational expenses? Inspired by other merging methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that",
>    "Continual Learning with Synthetic Boundary Experience Blending\nContinual learning (CL) seeks to mitigate catastrophic forgetting when models are trained with sequential tasks. A common approach, experience replay (ER), stores past exemplars but only sparsely approximates the data distribution, yielding fragile and oversimplified decision boundaries. We address this limitation by introducing synthetic boundary data (SBD), generated via differential privacy: inspired noise into latent features to create boundary-adjacent representations that implicitly regula",
>    "Little By Little: Continual Learning via Self-Activated Sparse Mixture-of-Rank Adaptive Learning\nContinual learning (CL) with large pre-trained models is challenged by catastrophic forgetting and task interference. Existing LoRA-based Mixture-of-Experts (MoE) approaches mitigate forgetting by assigning and freezing task-specific adapters, but suffer from interference, redundancy, and ambiguous routing due to coarse adapter-level selection. However, this design introduces three key challenges: 1) Interference: Activating full LoRA experts per input leads to subspace interference and prevents",
>    "HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nContinual learning is an essential capability of human cognition, yet it poses significant challenges for current deep learning models. The primary issue is that new knowledge can interfere with previously learned information, causing the model to forget earlier knowledge in favor of the new, a phenomenon known as catastrophic forgetting. Although large pre-trained models can partially mitigate forgetting by leveraging their existing knowledge and over-parameterization, they often struggle when"
>   ],
>   "candidate_answer": "我无法确认 EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制有何不同，也无法确认二者各自的机制。"
>  },
>  {
>   "jid": "M036",
>   "question": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
>   "gold_answer": "EMoE针对推理时增加激活专家数反而导致性能迅速退化的问题，通过同时训练专家在多种组合下协作并提升路由器选择质量，使单一模型可弹性调整激活专家数并将有效扩展范围提升至训练时k的2至3倍；MoSE则为每个专家引入可窄化的嵌套结构以支持可变宽度执行，结合多宽度训练与运行时宽度判定，在固定预算下提供更连续的精度—算力权衡并以更少FLOPs改进Pareto前沿。二者分别调节激活专家的数量与单个专家的执行宽度。",
>   "context": [
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\nboration among experts. To address this, we introduce \\textbf{Elastic Mixture-of-Experts (EMoE)}, a novel training framework that enables MoE models to elastically vary the number of activated experts at inference. By simultaneously training experts to collaborate in diverse combinations and encouraging the router to make high-quality selections, EMoE ensures robust performance across inference budgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that E",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\nvated experts offers a natural path to serving diverse budgets with a single model. Yet, we find that activating more experts k' (> k) at inference does not yield the expected gains. Instead, performance degrades rapidly after only a slight increase, a phenomenon we term the \\textit{inference-time scaling wall}. Further investigation reveals that this degradation stems from a lack of learned collaboration among experts. To address this, we introduce \\textbf{Elastic Mixture-of-Experts (EMoE)}, a",
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nnsistently shifts the Pareto frontier for accuracy vs. cost, achieving comparable performance with significantly fewer FLOPs.",
>    "EconProver: Towards More Economical Test-Time Scaling for Automated Theorem Proving\nlate only the number of sampling passes, while neglecting the substantial disparities in sampling costs introduced by different scaling strategies. In this paper, we systematically compare the efficiency of different test-time scaling strategies for ATP models and demonstrate the inefficiency of the current state-of-the-art (SOTA) open-source approaches. We then investigate approaches to significantly reduce token usage and sample passes while maintaining the original performance. Specifically,",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\ndgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-time k, while also achieving higher peak performance."
>   ],
>   "candidate_answer": "EMoE 的机制是训练专家在不同组合中协作并让路由器作高质量选择，使 MoE 在推理时可弹性改变激活专家数量，从而跨越原有推理时扩展墙，把有效扩展范围扩大到训练时 k 的 2–3 倍并提高峰值性能。MoSE 以 slimmable experts 的形式持续移动精度—成本 Pareto 前沿，用显著更少 FLOPs 达到可比性能；但其在推理阶段如何实现可调扩展的具体机制我无法确认，因此不能完整比较两者的机制差异。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "M045",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整覆盖SyRe与两类预训练模型的路径差异，核心结论一致。"
  },
  {
    "jid": "M019",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明LPPA噪声差全局抵消与MAFALDA-SGD相关噪声核算之别。"
  },
  {
    "jid": "M042",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "Hybrid Tuning冻结预训练视觉主干，并嵌入带频率滤波与噪声估计模块的轻量适配器以抑制超声伪影与噪声",
      "Hybrid Tuning在六个多中心数据集的分割和分类上优于现有适配器与医学视觉语言模型",
      "3DINO-ViT在约十万例、十多个器官的多模态三维医学影像上预训练并支持分布外泛化"
    ],
    "reason": "两条路径大方向正确，但遗漏Hybrid Tuning冻结主干及专用适配器等关键机制。"
  },
  {
    "jid": "M035",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "EB由潜空间噪声注入合成边界附近数据，与回放样本联合训练并采用双模型聚合",
      "Muon变体通过正交化更新使更新分布在更多奇异方向且步长更小，从而保留域外性能",
      "二者分别从数据表示合成与优化器更新层面缓解遗忘"
    ],
    "reason": "明确表示无法确认二者机制，未作实质回答。"
  },
  {
    "jid": "M036",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "MoSE为每个专家引入可窄化的嵌套结构以支持可变宽度执行",
      "MoSE结合多宽度训练与运行时宽度判定，在固定预算下提供更连续的精度—算力权衡",
      "二者差异是EMoE调节激活专家数量，MoSE调节单个专家的执行宽度"
    ],
    "reason": "EMoE机制完整，但未说明MoSE的可变宽度机制，无法体现关键差异。"
  }
]
