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
>   "jid": "M011",
>   "question": "EB 与 Muon 变体在持续学习中缓解灾难性遗忘的机制有何不同？",
>   "gold_answer": "EB 由潜空间噪声注入合成边界附近数据，与回放样本联合训练并采用双模型聚合，使决策边界附近的表示更丰富，在 CIFAR-10、CIFAR-100 和 Tiny ImageNet 上超过强基线；Muon 变体则通过正交化更新采取分布在更多奇异方向上的更小更新步，保留更多域外性能却使训练域验证损失下降得少得多。两者分别在数据表示合成与优化器更新两个层面应对持续学习中的遗忘，作用路径与代价不同。",
>   "context": [
>    "Continual Learning Without Forgetting? An Empirical Study of Optimizer Choice\nmore out-of-domain performance, but they also reduce the training-domain validation loss far less; pooled across 36 specialists, stronger adaptation goes with greater forgetting (Spearman \\rho = -0.92). Muon takes smaller update steps that spread over more singular directions, yet neither property alone explains retention. In sequential Medical-to-Legal-to-Code training, the Muon variants keep more general performance but at rank 32 lose about 15 percentage points on Code execution, with one-fi",
>    "Continual Learning with Synthetic Boundary Experience Blending\nspired noise into latent features to create boundary-adjacent representations that implicitly regularize decision boundaries. Building on this idea, we propose Experience Blending (EB), a framework that jointly trains on exemplars and SBD through a dual-model aggregation strategy. EB has two components: (1) latent-space noise injection to synthesize boundary data, and (2) end-to-end training that jointly leverages exemplars and SBD. Unlike standard experience replay, SBD enriches the feature spa"
>   ],
>   "candidate_answer": "EB通过在潜在空间注入噪声合成边界邻接样本，并将样本与合成边界数据联合训练、采用双模型聚合，从而隐式正则化决策边界；Muon变体则表现为更新步更小并分散到更多奇异方向，但这两点单独都不能解释保持效果，且更强适应与更大遗忘相关；顺序训练中Muon变体保留更多通用性能，但rank 32时Code执行下降约15个百分点。"
>  },
>  {
>   "jid": "M043",
>   "question": "3DINO-ViT与Hybrid Tuning在面向多模态医学影像泛化时的设计路径有何不同？",
>   "gold_answer": "3DINO-ViT把自监督学习方法适配到三维数据，在涵盖十多个器官约十万例扫描的多模态三维医学影像上预训练，从而支持跨模态、跨器官乃至分布外任务；Hybrid Tuning则冻结预训练视觉主干，嵌入带频率滤波与噪声估计模块的轻量适配器以抑制超声伪影与噪声，在六个多中心数据集的分割和分类上优于现有适配器与医学视觉语言模型。两者分别以大规模三维自监督预训练与冻结主干下的轻量适配来应对影像差异。",
>   "context": [
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nCurrent self-supervised learning methods for 3D medical imaging rely on simple pretext formulations and organ- or modality-specific datasets, limiting their generalizability and scalability. We present 3DINO, a cutting-edge SSL method adapted to 3D datasets, and use it to pretrain 3DINO-ViT: a general-purpose medical imaging model, on an exceptionally large, multimodal, and multi-organ dataset of ~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experim",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\n~100,000 3D medical imaging scans from over 10 organs. We validate 3DINO-ViT using extensive experiments on numerous medical imaging segmentation and classification tasks. Our results demonstrate that 3DINO-ViT generalizes across modalities and organs, including out-of-distribution tasks and datasets, outperforming state-of-the-art methods on the majority of evaluation metrics and labeled dataset sizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nsizes. Our 3DINO framework and 3DINO-ViT will be made available to enable research on 3D foundation models or further finetuning for a wide range of medical imaging applications.",
>    "Comprehensive language-image pre-training for 3D medical image understanding\narcity due to privacy concerns, high computational costs resulting from the volumetric nature of the images, and a domain shift between the long reports used for training and the short prompts used during inference for, e.g., zero-shot classification. As a consequence, natural-image VLE recipes do not directly transfer to 3D medical imaging.\nIn this paper, we overcome these challenges by injecting additional supervision via a report generation objective and combining vision-language with vision-",
>    "A generalizable 3D framework and model for self-supervised learning in medical imaging\nA generalizable 3D framework and model for self-supervised learning in medical imaging"
>   ],
>   "candidate_answer": "3DINO-ViT 走的是适配 3D 的自监督预训练路径：在约10万次、覆盖10多个器官的多模态多器官 3D 医学影像扫描上预训练，并在分割和分类任务上验证跨模态、跨器官及分布外泛化。Hybrid Tuning 的具体设计路径我无法确认，因此无法完整比较；可确认的是有一种做法通过报告生成目标增加监督，并结合视觉-语言与视觉相关方法来应对 3D 医学影像的稀缺、计算成本和域偏移，但无法确认这就是 Hybrid Tuning 的机制。"
>  },
>  {
>   "jid": "M025",
>   "question": "EMoE与MoSE在推理阶段实现精度—算力可调扩展的机制上有何差异？",
>   "gold_answer": "EMoE针对推理时增加激活专家数反而导致性能迅速退化的问题，通过同时训练专家在多种组合下协作并提升路由器选择质量，使单一模型可弹性调整激活专家数并将有效扩展范围提升至训练时k的2至3倍；MoSE则为每个专家引入可窄化的嵌套结构以支持可变宽度执行，结合多宽度训练与运行时宽度判定，在固定预算下提供更连续的精度—算力权衡并以更少FLOPs改进Pareto前沿。二者分别调节激活专家的数量与单个专家的执行宽度。",
>   "context": [
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nn be executed at variable widths. This enables conditional computation not only over which experts are activated, but also over how much of each expert is utilized. Consequently, a single pretrained MoSE model can support a more continuous spectrum of accuracy-compute trade-offs at inference time. We present a simple and stable training recipe for slimmable experts under sparse routing, combining multi-width training with standard MoE objectives. During inference, we explore strategies for runti",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\nboration among experts. To address this, we introduce \\textbf{Elastic Mixture-of-Experts (EMoE)}, a novel training framework that enables MoE models to elastically vary the number of activated experts at inference. By simultaneously training experts to collaborate in diverse combinations and encouraging the router to make high-quality selections, EMoE ensures robust performance across inference budgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that E",
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nMoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models",
>    "Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts\ndgets. Extensive experiments across four MoE architectures (7B--21B) and nine benchmarks show that EMoE significantly expands the effective scaling range to 2-3\\times the training-time k, while also achieving higher peak performance.",
>    "MoSE: Mixture of Slimmable Experts for Efficient and Adaptive Language Models\nMixture-of-Experts (MoE) models scale large language models efficiently by sparsely activating experts, but once an expert is selected, it is executed fully. Hence, the trade-off between accuracy and computation in an MoE model typically exhibits large discontinuities. We propose Mixture of Slimmable Experts (MoSE), an MoE architecture in which each expert has a nested, slimmable structure that can be executed at variable widths. This enables conditional computation not only over which experts a"
>   ],
>   "candidate_answer": "EMoE 通过弹性改变推理时激活的专家数量来实现精度—算力调节，并训练专家在不同组合下协作、让路由器做高质量选择，从而把有效扩展范围扩大到训练时k的2—3倍；MoSE 则让每个专家具有嵌套、可瘦身结构，推理时按可变宽度执行专家，不仅选择激活哪些专家，还决定每个专家使用多少，因此能提供更连续的精度—算力权衡谱。"
>  },
>  {
>   "jid": "M021",
>   "question": "SyRe 与 ProFound、ProViCNet 在应对临床影像基础模型跨任务迁移问题时的做法有何不同？",
>   "gold_answer": "SyRe 通过协同视觉语言强化增强视觉与语言表征的双向交互，并配合多样化提示形式支持开放提示、无效提示拒绝与单多目标切换，在涵盖9种模态和229项分割任务的SyReData上训练后，于28个未见外部数据集上稳健泛化；ProFound与ProViCNet分别代表重建式和对比学习式预训练，在五项前列腺多参数MRI任务上的评估显示，预训练目标与下游任务越对齐，性能提升越大且收敛越快，这种对齐可用微调前后同一特征的MMD衡量。两者应对临床影像基础模型跨任务迁移的路径不同，前者侧重语义提示与多任务训练设计，后者侧重预训练目标与下游需求的匹配。",
>   "context": [
>    "Understanding the Transfer Limits of Vision Foundation Models\nncrete real-world clinical area, we assess two VFMs, a reconstruction-focused MAE-based model (ProFound) and a contrastive-learning-based model (ProViCNet), on five prostate multiparametric MR imaging tasks, examining how such task alignment influences transfer performance, i.e., from pretraining to fine-tuning. Our findings indicate that better alignment between pretraining and downstream tasks, measured by simple divergence metrics such as maximum-mean-discrepancy (MMD) between the same featur",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\noop refinement enables efficient case-level correction when greater precision is required. These results establish SyRe as a generalizable foundation for scalable quantitative oncology and clinician-guided segmentation refinement.",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\nAccurate delineation of tumors and surrounding organs-at-risk is essential for radiotherapy, surgery and treatment response assessment, yet remains time-consuming and expertise-intensive. Existing artificial intelligence systems often require manual spatial prompts or task-specific retraining, while generic class labels provide limited semantic grounding for heterogeneous disease targets. Here we present SyRe, a promptable segmentation foundation model based on Synergistic vision-language Reinfo",
>    "Toward Clinically Ready Foundation Models in Medical Image Analysis: Adaptation Mechanisms and Deployment Trade-offs\nFoundation models (FMs) have demonstrated strong transferability across medical imaging tasks, yet their clinical utility depends critically on how pretrained representations are adapted to domain-specific data, supervision regimes, and deployment constraints. Prior surveys primarily emphasize architectural advances and application coverage, while the mechanisms of adaptation and their implications for robustness, calibration, and regulatory feasibility remain insufficiently structured. This rev",
>    "Synergistic Vision-Language Reinforcement Enables Scalable On-Demand Analysis across Diverse Clinical Tasks\niption triplets across 9 modalities and 229 segmentation tasks. Training with diversified prompt forms further enables open-ended prompting, invalid-prompt rejection and flexible switching between single- and multi-target analysis. SyRe achieves accurate text-prompted segmentation across diverse clinical scenarios, with particularly strong performance on disease-related targets. Across 28 unseen external datasets, including 20 cancer types and multinational in-house cohorts, SyRe generalizes rob"
>   ],
>   "candidate_answer": "ProFound（基于重建的 MAE）和 ProViCNet（基于对比学习）被用于考察预训练到下游任务的迁移限制，关注预训练与下游任务的对齐程度（如 MMD）对五个前列腺 mpMRI 任务迁移性能的影响；SyRe 则是可提示分割基础模型，基于协同视觉—语言强化学习，在9种模态、229个分割任务及多样化提示形式上训练，通过文本提示、开放提示与单/多目标切换实现跨临床场景的按需分析，并泛化到28个未见外部数据集。"
>  },
>  {
>   "jid": "M041",
>   "question": "LPPA 与 MAFALDA-SGD 在去中心化学习中通过噪声保护隐私的机制有何不同？",
>   "gold_answer": "LPPA 在发送与接收的噪声之间注入噪声差，并通过噪声流守恒使所有噪声差的全局总和保持为零，从而在不影响梯度聚合精度的前提下增强隐私保护；矩阵分解推广得到的隐私核算框架则利用时间噪声相关性为现有差分隐私去中心化学习算法给出更紧的隐私核算，并据此提出采用用户级相关噪声的 MAFALDA-SGD，在合成与真实图上优于既有方法。两者分别以噪声差的全局抵消与噪声相关性的核算两条路径处理去中心化学习中的隐私与噪声问题。",
>   "context": [],
>   "candidate_answer": "LPPA 的隐私保护主要来自本地阶段对模型更新或梯度做裁剪与加噪，再在节点间交换受扰动信息，保护每个参与节点的局部更新；MAFALDA-SGD 把加噪嵌入去中心化 SGD 的迭代与聚合过程，利用多轮局部噪声和平均/耦合来保护优化轨迹与聚合模型。前者是本地更新级扰动，后者是优化—聚合过程级扰动，隐私与效用的权衡来源不同。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "M011",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖EB潜空间合成边界数据、联合训练与双模型聚合，以及Muon分散到更多奇异方向的小步更新，机制差异清楚。"
  },
  {
    "jid": "M043",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "Hybrid Tuning冻结预训练视觉主干",
      "嵌入带频率滤波与噪声估计的轻量适配器以抑制超声伪影和噪声",
      "在六个多中心数据集的分割与分类上优于现有适配器与医学视觉语言模型",
      "两者分别代表大规模三维自监督预训练与冻结主干下轻量适配的路径"
    ],
    "reason": "仅完整说明3DINO-ViT，并明确表示无法确认Hybrid Tuning机制，未形成有效比较。"
  },
  {
    "jid": "M025",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖EMoE调节激活专家数及训练协作与路由，和MoSE嵌套可瘦身、按可变宽度执行，核心差异正确。"
  },
  {
    "jid": "M021",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧均覆盖：SyRe协同视觉语言与多样提示多任务，ProFound与ProViCNet分别对应重建和对比预训练及任务对齐。"
  },
  {
    "jid": "M041",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "LPPA在发送与接收噪声之间注入噪声差并令全局噪声差总和为零",
      "LPPA不影响梯度聚合精度",
      "MAFALDA-SGD基于矩阵分解推广的隐私核算框架及时间或用户级相关噪声",
      "MAFALDA-SGD在合成与真实图上优于既有方法",
      "噪声差全局抵消与噪声相关性核算的路径差异"
    ],
    "reason": "两侧机制均与参考答案相悖：把LPPA写成常规本地裁剪加噪，把MAFALDA写成局部多轮加噪耦合，均无依据。"
  }
]
