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
>   "jid": "J118",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "context": [],
>   "candidate_answer": "SFA更偏向用稀疏Fisher/参数重要性近似来决定哪些更新可融合，属于软重要性加权的参数合并；HAM更偏向用硬掩码或硬分配把任务关键参数与可共享参数隔离开后再合并。关键差异是前者靠重要性加权的稀疏合并，后者靠硬掩码隔离来减少任务间干扰。"
>  },
>  {
>   "jid": "J091",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "context": [
>    "From Memorization to Reasoning in the Spectrum of Loss Curvature\neaning ordering weight components from high to low curvature can reveal a distinction without explicit labels. This motivates a weight editing procedure that suppresses far more recitation of untargeted memorized data more effectively than a recent unlearning method (BalancedSubnet), while maintaining lower perplexity. Since the basis of curvature has a natural interpretation for shared structure in model weights, we analyze the editing procedure extensively on its effect on downstream tasks in",
>    "From Memorization to Reasoning in the Spectrum of Loss Curvature\nFrom Memorization to Reasoning in the Spectrum of Loss Curvature",
>    "From Memorization to Reasoning in the Spectrum of Loss Curvature\nWe characterize how memorization is represented in transformer models and show that it can be disentangled in the weights of both language models (LMs) and vision transformers (ViTs) using a decomposition based on the loss landscape curvature. This insight is based on prior theoretical and empirical work showing that the curvature for memorized training points is much sharper than non memorized, meaning ordering weight components from high to low curvature can reveal a distinction without explic",
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nto take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU, a novel probability perturbation-based unlearning paradigm. PerMU simulates adversarial unlearning samples to eliminate fact-related tokens from the logit distribution, collectively reducing the probabilities of all answer-associated tokens. Experiments are conducted on a diverse range of datasets, including TOFU, Harry Potter, ZsRE, WMDP, and MUSE, using models ranging from 1.3B to 13B in scale.",
>    "From Memorization to Reasoning in the Spectrum of Loss Curvature\nin model weights, we analyze the editing procedure extensively on its effect on downstream tasks in LMs, and find that fact retrieval and arithmetic are specifically and consistently negatively affected, even though open book fact retrieval and general logical reasoning is conserved. We posit these tasks rely heavily on specialized directions in weight space rather than general purpose mechanisms, regardless of whether those individual datapoints are memorized. We support this by showing a corre"
>   ],
>   "candidate_answer": "PerMU 在输出概率分布层面模拟对抗性遗忘样本，集中消除事实相关 token，并集体降低所有答案关联 token 的概率，定位为隐式知识遗忘；基于损失曲率分解的权重编辑则在权重层面按高到低曲率区分记忆结构，能更有效抑制大量未目标记忆数据的背诵，但会持续负面影响事实检索和算术等下游能力，同时保留开卷事实检索和一般逻辑推理。关键差异是：前者侧重事实相关答案分布的概率消减，后者通过曲率权重编辑广泛影响未目标记忆背诵并波及专门化下游能力。"
>  },
>  {
>   "jid": "J016",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "context": [
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\ntivation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then introduce Supra, a hybrid adapter that combines this sparse update with LoRA while preserving a matched trainable-parameter budget through a simple budget-splitting rule. In single-seed Math17K arithmetic experiments on Llama-3.2-1B and Meta-Llama-3-8B, the best Super/Supra variants achieve the highest average accuracy among the tested schedule-selected adapter configurations. We also include a PaFi-st",
>    "An Overview of Low-Rank Structures in the Training and Adaptation of Large Models\nide a foundation for understanding the success of techniques such as Low-Rank Adaptation (LoRA) in fine-tuning, inspire new parameter-efficient low-rank training strategies, and explain the effectiveness of masked training approaches like dropout and masked self-supervised learning.",
>    "Efficient Fine-Tuning of Quantized Models via Adaptive Rank and Bitwidth\nQLoRA effectively combines low-bit quantization and LoRA to achieve memory-friendly fine-tuning for large language models (LLM). Recently, methods based on SVD for continuous update iterations to initialize LoRA matrices to accommodate quantization errors have generally failed to consistently improve performance. Dynamic mixed precision is a natural idea for continuously improving the fine-tuning performance of quantized models, but previous methods often optimize low-rank subspaces or quantizat",
>    "Efficient Ensemble for Fine-tuning Language Models on Multiple Datasets\nThis paper develops an ensemble method for fine-tuning a language model to multiple datasets. Existing methods, such as quantized LoRA (QLoRA), are efficient when adapting to a single dataset. When training on multiple datasets of different tasks, a common setup in practice, it remains unclear how to design an efficient adaptation for fine-tuning language models. We propose to use an ensemble of multiple smaller adapters instead of a single adapter per task. We design an efficient algorithm that",
>    "Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\nLarge language models (LLMs) remain expensive to fine-tune because full-parameter updates require substantial memory, compute, and per-task storage. We study whether saliency signals originally developed for pruning can be reused to choose where a model should adapt. We propose Super, a sparse parameter-efficient fine-tuning (PEFT) method that fixes a small trainable support using a Wanda-style activation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then intro"
>   ],
>   "candidate_answer": "LoRA采用低秩适配，QLoRA进一步结合低比特量化与LoRA实现更省内存的微调；Super则采用稀疏参数高效微调，先用基于校准过程的Wanda式激活加权幅值分数固定一个小型可训练支撑集；Supra是混合适配器，把这种稀疏更新与LoRA结合，并通过预算切分规则保持匹配的可训练参数预算。"
>  },
>  {
>   "jid": "J059",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "context": [],
>   "candidate_answer": "训练无关的不确定性引导发生在推理/解码或帧、token 聚合阶段，不改变视觉编码器，用不确定性来选择或加权信息；堆叠时间注意力位于视觉编码器内部，是训练得到的结构，在编码阶段直接融合跨帧时序特征。关键差异是后处理式、免训练引导与编码器内可学习时序建模。"
>  },
>  {
>   "jid": "J020",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "context": [
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nMultimodal Large Language Models (MLLMs) often struggle with fine-grained perception, such as identifying small objects in high-resolution images or detecting key moments in long videos. Existing methods typically rely on complex, task-specific fine-tuning, which reduces generalizability and increases system complexity. In this work, we propose an effective, training-free framework that uses an MLLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty dec",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nTraining-free Uncertainty Guidance for Complex Visual Tasks with MLLMs",
>    "Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\n. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video sycophancy, language-only shortcuts, and temporal expectation bias. Together, they test whether models encode basic video signals, combine evidence across frames, and preserve visual evidence against user assertions, language cues, and learned event expectations. Across 12 VidLMs we find systematic failures along both pathways, with most models falling below chance on the binary and six-way probes",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified mechanism that scores candidate visual inputs by response uncertainty, enabling the model to autonomously focus on the most informative data. We apply this simple principle to three challenging visual tasks: Visual Search, Long Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performan",
>    "Exploring MLLM-Diffusion Information Transfer with MetaCanvas\nMultimodal learning has rapidly advanced visual understanding, largely via multimodal large language models (MLLMs) that use powerful LLMs as cognitive cores. In visual generation, however, these powerful core models are typically reduced to global text encoders for diffusion models, leaving most of their reasoning and planning ability unused. This creates a gap: current multimodal LLMs can parse complex layouts, attributes, and knowledge-intensive scenes, yet struggle to generate images or vide"
>   ],
>   "candidate_answer": "训练无关不确定性引导是一种推理时方法框架，利用 MLLM 的内在不确定性对候选视觉输入评分，让模型自主聚焦更有信息的数据，应用于视觉搜索、长视频理解和时间定位以提升现成模型表现；REVEAL 是压力测试与诊断性探针套件，包含相机运动敏感性、跨帧整合、视频谄媚、语言捷径和时间预期偏差五个受控探针，用于评估视频语言模型是否保持视觉证据和跨帧推理。关键差异是：前者是提升复杂视觉任务表现的训练无关引导方法，后者是揭示视频语言模型脆弱性的评估诊断工具。"
>  },
>  {
>   "jid": "J073",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "context": [
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nDiffusion Transformer (DiT), an emerging diffusion model for visual generation, has demonstrated superior performance but suffers from substantial computational costs. Our investigations reveal that these costs primarily stem from the \\emph{static} inference paradigm, which inevitably introduces redundant computation in certain \\emph{diffusion timesteps} and \\emph{spatial regions}. To overcome this inefficiency, we propose \\textbf{Dy}namic \\textbf{Di}ffusion \\textbf{T}ransformer (DyDiT), an arch",
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nments on diverse visual generation models, including DiT, SiT, Latte, and FLUX, demonstrate the effectiveness of DyDiT.",
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nDyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation",
>    "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers\nDiffusion Transformers (DiT) have emerged as a widely adopted backbone for high-fidelity image and video generation, yet their iterative denoising process incurs high computational costs. Existing training-free acceleration methods rely on feature caching and reuse under the assumption of temporal stability. However, reusing features for multiple steps may lead to latent drift and visual degradation. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling p",
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nse Dynamic Token} (SDT) strategy to avoid redundant computation at unnecessary spatial locations. TDW and SDT can be seamlessly integrated into DiT and significantly accelerates the generation process. Building on these designs, we further enhance DyDiT in three key aspects. First, DyDiT is integrated seamlessly with flow matching-based generation, enhancing its versatility. Furthermore, we enhance DyDiT to tackle more complex visual generation tasks, including video generation and text-to-image"
>   ],
>   "candidate_answer": "DyDiT针对静态推理在部分扩散时间步和空间区域产生的冗余，动态调整时间步和空间位置的计算，以减少不必要的token/空间计算；PrediT是训练无关的线性多步特征预测/跳过方法，针对迭代去噪中的特征缓存与复用，通过预测模型输出沿扩散轨迹的平滑演变来跳过部分步骤，避免多步复用造成潜在漂移和视觉退化。关键差异：DyDiT在时间步与空间区域上动态分配计算，PrediT在去噪迭代步骤上用特征预测跳步省算。"
>  },
>  {
>   "jid": "J075",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "context": [
>    "X-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates\nMulti-turn-to-single-turn (M2S) compresses iterative red-teaming into one structured prompt, but prior work relied on a handful of manually written templates. We present X-Teaming Evolutionary M2S, an automated framework that discovers and optimizes M2S templates through language-model-guided evolution. The system pairs smart sampling from 12 sources with an LLM-as-judge inspired by StrongREJECT and records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to",
>    "X-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates\nX-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates",
>    "MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nWhile safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning capabilities. We present MIRAGE, a novel multimodal jailbreak framework that exploits narrative-driven context and role immersion to circumvent safety mechanisms in Multimodal Large Language Models (MLLMs). By systematically decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a mult",
>    "MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nly decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a multi-turn visual storytelling sequence of images and text using Stable Diffusion, guiding the target model through an engaging detective narrative. This process progressively lowers the model's defences and subtly guides its reasoning through structured contextual cues, ultimately eliciting harmful responses. In extensive experiments on the selected datasets with six mainstream MLLMs, MIRAGE achieves",
>    "MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nponses. In extensive experiments on the selected datasets with six mainstream MLLMs, MIRAGE achieves state-of-the-art performance, improving attack success rates by up to 17.5% over the best baselines. Moreover, we demonstrate that role immersion and structured semantic reconstruction can activate inherent model biases, facilitating the model's spontaneous violation of ethical safeguards. These results highlight critical weaknesses in current multimodal safety mechanisms and underscore the urgen"
>   ],
>   "candidate_answer": "X-Teaming Evolutionary M2S用语言模型引导的进化自动发现并优化多轮转单轮越狱模板；MIRAGE把有害查询分解为环境、角色和动作三元组，借助Stable Diffusion构造图像与文本的多轮侦探叙事，以角色沉浸和结构化上下文线索诱导多模态大模型违规。"
>  },
>  {
>   "jid": "J083",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "context": [
>    "Large Language Models as Formalizers on Constraint Satisfaction Problems\nAn emerging line of recent work advocates for using large language models (LLMs) as formalizers instead of as end-to-end solvers for various types of problems. Instead of generating the solution, the LLM generates a formal program that derives a solution via an external solver. We thoroughly investigate the formalization capability of LLMs on real-life constraint satisfaction problems. On 4 domains, we systematically evaluate 6 LLMs, including 4 large reasoning models with inference-time scaling",
>    "LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\nward, a novel reward system that guides model training by enforcing step-level logical correctness with a theorem prover. We further introduce Autoformalization with Soft Unification, which reduces natural language ambiguity and improves formalization quality, enabling more effective use of the theorem prover. An 8B model trained on data constructed with LogicReward surpasses GPT-4o and o4-mini by 11.6\\% and 2\\% on natural language inference and logical reasoning tasks with simple training proce"
>   ],
>   "candidate_answer": "LLM-as-formalizer把形式化放在求解前端：LLM不直接给出答案，而是生成形式程序，再交由外部求解器导出解；LogicReward把形式化和定理证明验证放在训练与奖励环节，用定理证明器对推理步骤施加步骤级逻辑正确性监督，并用带软统一的自动形式化提高形式化质量。"
>  },
>  {
>   "jid": "J101",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "context": [
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nlimitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality initial point clouds by leveraging structural attention for direct 3D reconstruction from randomly initialization. In the early training stage, we introduce geometric attention to rapidly recover the global scene structure. As training progresses, we incorporate texture attention to refine fine-grained details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to gui",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\n3D Gaussian Splatting (3DGS) is a powerful alternative to Neural Radiance Fields (NeRF), excelling in complex scene reconstruction and efficient rendering. However, it relies on high-quality point clouds from Structure-from-Motion (SfM), limiting its applicability. SfM also fails in texture-deficient or constrained-view scenarios, causing severe degradation in 3DGS reconstruction. To address this limitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nined details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to guide Gaussian densification, leading to improved surface reconstruction. Extensive experiments on multiple benchmark datasets demonstrate that AttentionGS significantly outperforms state-of-the-art methods, particularly in scenarios where point cloud initialization is unreliable. Our approach paves the way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "GAP: Gaussianize Any Point Clouds with Text Guidance\n3D Gaussian Splatting (3DGS) has demonstrated its advantages in achieving fast and high-quality rendering. As point clouds serve as a widely-used and easily accessible form of 3D representation, bridging the gap between point clouds and Gaussians becomes increasingly important. Recent studies have explored how to convert the colored points into Gaussians, but directly generating Gaussians from colorless 3D point clouds remains an unsolved challenge. In this paper, we propose GAP, a novel approac",
>    "PointGS: Point Attention-Aware Sparse View Synthesis with Gaussian Splatting\nPointGS: Point Attention-Aware Sparse View Synthesis with Gaussian Splatting"
>   ],
>   "candidate_answer": "AttentionGS不依赖高质量初始点云，采用随机初始化直接进行3D重建，并通过几何/纹理注意力逐步恢复结构与细节；PointGS在3DGS初始化中如何使用点云，我无法确认。"
>  },
>  {
>   "jid": "J109",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "context": [
>    "Demonstration-Free Robotic Control via LLM Agents\nRobotic manipulation has increasingly adopted vision-language-action (VLA) models, which achieve strong performance but typically require task-specific demonstrations and fine-tuning, and often generalize poorly under domain shift. We investigate whether general-purpose large language model (LLM) agent frameworks, originally developed for software engineering, can serve as an alternative control paradigm for embodied manipulation. We introduce FAEA (Frontier Agent as Embodied Agent), which appli",
>    "Self-Supervised Bootstrapping of Action-Predictive Embodied Reasoning\nneck: without successful policies, we cannot verify reasoning quality; without quality reasoning, we cannot build robust policies. We introduce R&B-EnCoRe, which enables models to bootstrap embodied reasoning from internet-scale knowledge through self-supervised refinement. By treating reasoning as a latent variable within importance-weighted variational inference, models can generate and distill a refined reasoning training dataset of embodiment-specific strategies without external rewards, ver",
>    "Demonstration-Free Robotic Control via LLM Agents\ns to 88.2% on LIBERO. This demonstration-free capability has immediate practical value: FAEA can autonomously explore novel scenarios in simulation and generate successful trajectories for training data augmentation in embodied learning. Our results indicate that general-purpose agents are sufficient for a class of manipulation tasks dominated by deliberative, task-level planning. This opens a path for robotics systems to leverage actively maintained agent infrastructure and benefit directly fro",
>    "Self-Supervised Bootstrapping of Action-Predictive Embodied Reasoning\nieves 28% gains in manipulation success, 101% improvement in navigation scores, and 21% reduction in collision-rate metric over models that indiscriminately reason about all available primitives. R&B-EnCoRe enables models to distill reasoning that is predictive of successful control, bypassing manual annotation engineering while grounding internet-scale knowledge in physical execution.",
>    "Demonstration-Free Robotic Control via LLM Agents\naradigm for embodied manipulation. We introduce FAEA (Frontier Agent as Embodied Agent), which applies an LLM agent framework directly to embodied manipulation without modification. Using the same iterative reasoning that enables software agents to debug code, FAEA enables embodied agents to reason through manipulation strategies. We evaluate an unmodified frontier agent, Claude Agent SDK, across the LIBERO, ManiSkill3, and MetaWorld benchmarks. With privileged environment state access, FAEA ach"
>   ],
>   "candidate_answer": "FAEA无需任务特定演示或微调，直接把通用LLM智能体框架用于具身操作，依靠迭代推理做任务级规划，并可在仿真中自主探索生成成功轨迹用于数据增强；R&B-EnCoRe则把推理视为潜变量，通过重要度加权变分推断和自监督细化，从互联网规模知识自举、生成并蒸馏动作预测性具身推理数据，无需外部奖励或人工标注。"
>  },
>  {
>   "jid": "J117",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "context": [
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nto take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU, a novel probability perturbation-based unlearning paradigm. PerMU simulates adversarial unlearning samples to eliminate fact-related tokens from the logit distribution, collectively reducing the probabilities of all answer-associated tokens. Experiments are conducted on a diverse range of datasets, including TOFU, Harry Potter, ZsRE, WMDP, and MUSE, using models ranging from 1.3B to 13B in scale.",
>    "Analytical Null-Space Editing for Untargeted Unlearning in Large Language Models\nwledge, requires storing a separate full-model checkpoint per removal request, and, in targeted settings, relies on predefined replacement responses that deletion requests rarely specify. We propose Untargeted Unlearning via Null-Space-Guided Editing (UUE), a modular framework that stores unlearning updates in detachable adapters on a frozen backbone. UUE restricts adapter updates to a near-null subspace of retained-data representations and steers forget-set representations toward the antipodes"
>   ],
>   "candidate_answer": "PerMU修改的是输出logit分布中与事实相关的token，集体降低所有答案关联token的概率；UUE修改的是冻结主干上的可拆卸适配器更新，将其限制在保留数据表示的近零子空间，并把遗忘集表示推向对跖点。"
>  },
>  {
>   "jid": "J033",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "context": [
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nd realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) Attack. VisCo fabricates contextual dialogue using four distinct vision-focused strategies, dynamically generating auxiliary images when necessary to construct a vision-centric jailbreak scenario. To maximize attack effectiveness, it incorporates automatic toxicity obfuscation and semantic refinement to produce a final attack prompt that reliably triggers harmful responses from the target black-box",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma"
>   ],
>   "candidate_answer": "VisCo利用以视觉为中心的上下文，构造包含四种视觉策略的对话并在必要时动态生成辅助图像，还加入毒性混淆和语义精炼；Response Attack利用对话中的上下文启动效应，由辅助LLM针对原恶意查询的改写生成轻度有害的先前响应，再以该响应引导后续输出。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J118",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SFA在训练中把当前模型与更早检查点合并，且不需存储旧任务数据或每步多份参数",
      "HAM训练低秩适配器及重要性标量，按适配器相似度动态分组，并在组内剪枝、缩放和合并"
    ],
    "reason": "将SFA、HAM描述为重要性加权与硬掩码隔离，既偏离参考答案也属无依据编造。"
  },
  {
    "jid": "J091",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明PerMU概率扰动式隐式遗忘与曲率编辑抑制未目标记忆的关系及下游影响。"
  },
  {
    "jid": "J016",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖LoRA/QLoRA低秩量化路径及Super/Supra稀疏支持集与混合适配差异。"
  },
  {
    "jid": "J059",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "正确区分推理时不确定性引导与编码器内时序建模的不同作用环节。"
  },
  {
    "jid": "J020",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比免训练引导方法与REVEAL诊断压力测试基准的定位及五类探针。"
  },
  {
    "jid": "J073",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "正确指出DyDiT动态分配时空计算，PrediT以特征预测跳过部分去噪迭代。"
  },
  {
    "jid": "J075",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确涵盖X-Teaming进化模板搜索与MIRAGE三元组多模态叙事机制。"
  },
  {
    "jid": "J083",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "正确区分形式程序置于求解前端与定理证明器置于训练奖励监督环节。"
  },
  {
    "jid": "J101",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯"
    ],
    "reason": "仅说明AttentionGS免点云初始化，明确无法确认PointGS用点云方式，未完成比较。"
  },
  {
    "jid": "J109",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比FAEA直接复用LLM智能体规划与R&B-EnCoRe潜变量自监督推理蒸馏。"
  },
  {
    "jid": "J117",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "正确说明PerMU改输出logit分布，UUE改冻结主干上的近零子空间适配器更新。"
  },
  {
    "jid": "J033",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分VisCo视觉中心上下文与Response Attack利用轻度有害历史回复启动攻击。"
  }
]
