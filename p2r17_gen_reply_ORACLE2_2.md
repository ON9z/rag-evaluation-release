# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果 passages 信息不足以完整回答，明确说明“给定材料不足以确认…”，可给出基于材料的有限结论。若 passages 为空（未提供材料）：依据你已有的知识尽力作答，并明确这是无材料回答。
> 3) 不要提及“检索/passages 编号/系统提示/模型”；不要输出无关内容。
> 4) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ15",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "passages": [
>    "[1] PointGS: Point Attention-Aware Sparse View Synthesis with Gaussian Splatting\nviews, leading to noticeable degradation in rendering quality. To address this limitation, we propose a Point-wise Feature-Aware Gaussian Splatting framework that enables real-time, high-quality rendering from sparse training views. Specifically, we first employ the latest stereo foundation model to estimate accurate camera poses and reconstruct a dense point cloud for Gaussian initialization. We then encode the colour attributes of each 3D Gaussian by sampling and aggregating multiscale 2D app",
>    "[2] AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nlimitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality initial point clouds by leveraging structural attention for direct 3D reconstruction from randomly initialization. In the early training stage, we introduce geometric attention to rapidly recover the global scene structure. As training progresses, we incorporate texture attention to refine fine-grained details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to gui"
>   ]
>  },
>  {
>   "pid": "HQ16",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "passages": [
>    "[1] Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nto take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU, a novel probability perturbation-based unlearning paradigm. PerMU simulates adversarial unlearning samples to eliminate fact-related tokens from the logit distribution, collectively reducing the probabilities of all answer-associated tokens. Experiments are conducted on a diverse range of datasets, including TOFU, Harry Potter, ZsRE, WMDP, and MUSE, using models ranging from 1.3B to 13B in scale.",
>    "[2] Analytical Null-Space Editing for Untargeted Unlearning in Large Language Models\nwledge, requires storing a separate full-model checkpoint per removal request, and, in targeted settings, relies on predefined replacement responses that deletion requests rarely specify. We propose Untargeted Unlearning via Null-Space-Guided Editing (UUE), a modular framework that stores unlearning updates in detachable adapters on a frozen backbone. UUE restricts adapter updates to a near-null subspace of retained-data representations and steers forget-set representations toward the antipodes"
>   ]
>  },
>  {
>   "pid": "HQ17",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "passages": [
>    "[1] Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified mechanism that scores candidate visual inputs by response uncertainty, enabling the model to autonomously focus on the most informative data. We apply this simple principle to three challenging visual tasks: Visual Search, Long Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performan",
>    "[2] Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nis work, we propose a Video-LLM architecture that introduces stacked temporal attention modules directly within the vision encoder. This design incorporates a temporal attention in vision encoder, enabling the model to better capture the progression of actions and the relationships between frames before passing visual tokens to the LLM. Our results show that this approach significantly improves temporal reasoning and outperforms existing models in video question answering tasks, specifically in"
>   ]
>  },
>  {
>   "pid": "HQ18",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "passages": [
>    "[1] DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\ns inefficiency, we propose \\textbf{Dy}namic \\textbf{Di}ffusion \\textbf{T}ransformer (DyDiT), an architecture that \\emph{dynamically} adjusts its computation along both \\emph{timestep} and \\emph{spatial} dimensions. Specifically, we introduce a \\emph{Timestep-wise Dynamic Width} (TDW) approach that adapts model width conditioned on the generation timesteps. In addition, we design a \\emph{Spatial-wise Dynamic Token} (SDT) strategy to avoid redundant computation at unnecessary spatial locations. TD",
>    "[2] Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers\non. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling principled predictions rather than naive reuse. Based on this insight, we propose \\textbf{PrediT}, a training-free acceleration framework that formulates feature prediction as a linear multistep problem. We employ classical linear multistep methods to forecast future model outputs from historical information, combined with a corrector that activates in high-dynamics regions to prevent error accumul"
>   ]
>  },
>  {
>   "pid": "HQ19",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "passages": [
>    "[1] Demonstration-Free Robotic Control via LLM Agents\naradigm for embodied manipulation. We introduce FAEA (Frontier Agent as Embodied Agent), which applies an LLM agent framework directly to embodied manipulation without modification. Using the same iterative reasoning that enables software agents to debug code, FAEA enables embodied agents to reason through manipulation strategies. We evaluate an unmodified frontier agent, Claude Agent SDK, across the LIBERO, ManiSkill3, and MetaWorld benchmarks. With privileged environment state access, FAEA ach",
>    "[2] Self-Supervised Bootstrapping of Action-Predictive Embodied Reasoning\nneck: without successful policies, we cannot verify reasoning quality; without quality reasoning, we cannot build robust policies. We introduce R&B-EnCoRe, which enables models to bootstrap embodied reasoning from internet-scale knowledge through self-supervised refinement. By treating reasoning as a latent variable within importance-weighted variational inference, models can generate and distill a refined reasoning training dataset of embodiment-specific strategies without external rewards, ver"
>   ]
>  },
>  {
>   "pid": "HQ20",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "passages": [
>    "[1] Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nIn this paper, we investigate knowledge forgetting in large language models with a focus on its generalisation--ensuring that models forget not only specific training samples but also related implicit knowledge. To this end, we begin by identifying a broader unlearning scope that includes both target data and logically associated samples, including rephrased, subject-replaced, one-hop reasoned, and relation-reversed data. To rigorously evaluate generalisation, we introduce UGBench, the first com",
>    "[2] From Memorization to Reasoning in the Spectrum of Loss Curvature\neaning ordering weight components from high to low curvature can reveal a distinction without explicit labels. This motivates a weight editing procedure that suppresses far more recitation of untargeted memorized data more effectively than a recent unlearning method (BalancedSubnet), while maintaining lower perplexity. Since the basis of curvature has a natural interpretation for shared structure in model weights, we analyze the editing procedure extensively on its effect on downstream tasks in"
>   ]
>  },
>  {
>   "pid": "HQ21",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "passages": [
>    "[1] Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nd realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) Attack. VisCo fabricates contextual dialogue using four distinct vision-focused strategies, dynamically generating auxiliary images when necessary to construct a vision-centric jailbreak scenario. To maximize attack effectiveness, it incorporates automatic toxicity obfuscation and semantic refinement to produce a final attack prompt that reliably triggers harmful responses from the target black-box",
>    "[2] Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma"
>   ]
>  },
>  {
>   "pid": "HQ22",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "passages": [
>    "[1] Soup to go: mitigating forgetting during continual learning with model averaging\nng methods, and L2-regression, we propose Sequential Fine-tuning with Averaging (SFA), a method that merges currently training models with earlier checkpoints during the course of training. SOTA approaches typically maintain a data buffer of past tasks or impose a penalty at each gradient step. In contrast, our method achieves comparable results without the need to store past data, or multiple copies of parameters for each gradient step. Furthermore, our method outperforms common merging techniq",
>    "[2] HAM: Hierarchical Adapter Merging for Scalable Continual Learning\nthat hierarchically consolidate new adapters. For each task, HAM trains a low-rank adapter along with an importance scalar, then dynamically groups tasks based on adapter similarity. Within each group, adapters are pruned, scaled and merge, facilitating transfer learning between related tasks. Extensive experiments on three vision benchmarks show that HAM significantly outperforms state-of-the-art methods, particularly as the number of tasks increases."
>   ]
>  },
>  {
>   "pid": "HQ24",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "passages": [
>    "[1] Fine-tuning of Large Language Models for Domain-Specific Cybersecurity Knowledge\nically, we investigate Supervised Fine-Tuning (SFT), Low-Rank Adaptation (LoRA), and Quantized Low-Rank Adaptation (QLoRA) using a cybersecurity Q\\&A dataset. Our results demonstrate that these fine-tuning approaches significantly outperform the foundational model in cybersecurity Q\\&A tasks. Moreover, LoRA and QLoRA achieve comparable performance to SFT with substantially lower computational costs, offering an efficient pathway for adapting LLMs to specialized domains. Our work highlights the p",
>    "[2] Super-Tuning: From Activation-Aware Pruning to Sparse Fine-Tuning\nLarge language models (LLMs) remain expensive to fine-tune because full-parameter updates require substantial memory, compute, and per-task storage. We study whether saliency signals originally developed for pruning can be reused to choose where a model should adapt. We propose Super, a sparse parameter-efficient fine-tuning (PEFT) method that fixes a small trainable support using a Wanda-style activation-weighted magnitude score [Sun et al., 2023] computed from a calibration pass. We then intro"
>   ]
>  },
>  {
>   "pid": "HQ25",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "passages": [
>    "[1] MIRAGE: Multimodal Immersive Reasoning and Guided Exploration for Red-Team Jailbreak Attacks\nWhile safety mechanisms have significantly progressed in filtering harmful text inputs, MLLMs remain vulnerable to multimodal jailbreaks that exploit their cross-modal reasoning capabilities. We present MIRAGE, a novel multimodal jailbreak framework that exploits narrative-driven context and role immersion to circumvent safety mechanisms in Multimodal Large Language Models (MLLMs). By systematically decomposing the toxic query into environment, role, and action triplets, MIRAGE constructs a mult",
>    "[2] X-Teaming Evolutionary M2S: Automated Discovery of Multi-turn to Single-turn Jailbreak Templates\nMulti-turn-to-single-turn (M2S) compresses iterative red-teaming into one structured prompt, but prior work relied on a handful of manually written templates. We present X-Teaming Evolutionary M2S, an automated framework that discovers and optimizes M2S templates through language-model-guided evolution. The system pairs smart sampling from 12 sources with an LLM-as-judge inspired by StrongREJECT and records fully auditable logs.\nMaintaining selection pressure by setting the success threshold to"
>   ]
>  },
>  {
>   "pid": "HQ26",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "passages": [
>    "[1] Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified mechanism that scores candidate visual inputs by response uncertainty, enabling the model to autonomously focus on the most informative data. We apply this simple principle to three challenging visual tasks: Visual Search, Long Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performan",
>    "[2] Stress Tests REVEAL Fragile Temporal and Visual Grounding in Video-Language Models\nVideo-Language Models (VidLMs) achieve strong benchmark scores, yet these scores often hide whether models use the video at all. We show that VidLM failures follow two pathways: some visual signals are never reliably encoded, while others are encoded but overridden by model priors. We introduce REVEAL, a diagnostic stress-test benchmark for quantifying when and why VidLMs under-use visual evidence. REVEAL contains five controlled probes: camera-motion sensitivity, cross-frame integration, video"
>   ]
>  },
>  {
>   "pid": "HQ27",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "passages": [
>    "[1] Large Language Models as Formalizers on Constraint Satisfaction Problems\nAn emerging line of recent work advocates for using large language models (LLMs) as formalizers instead of as end-to-end solvers for various types of problems. Instead of generating the solution, the LLM generates a formal program that derives a solution via an external solver. We thoroughly investigate the formalization capability of LLMs on real-life constraint satisfaction problems. On 4 domains, we systematically evaluate 6 LLMs, including 4 large reasoning models with inference-time scaling",
>    "[2] LogicReward: Incentivizing LLM Reasoning via Step-Wise Logical Supervision\nward, a novel reward system that guides model training by enforcing step-level logical correctness with a theorem prover. We further introduce Autoformalization with Soft Unification, which reduces natural language ambiguity and improves formalization quality, enabling more effective use of the theorem prover. An 8B model trained on data constructed with LogicReward surpasses GPT-4o and o4-mini by 11.6\\% and 2\\% on natural language inference and logical reasoning tasks with simple training proce"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ15",
    "answer": "PointGS先用立体基础模型估计相机位姿并重建稠密点云，再用该点云初始化3D Gaussian；AttentionGS则消除对高质量初始点云的依赖，从随机初始化直接进行3D重建，并借助结构注意力恢复场景结构。关键差异是：前者依赖稠密点云初始化，后者采用随机初始化和结构注意力。"
  },
  {
    "pid": "HQ16",
    "answer": "PerMU修改的是输出端逻辑值分布，通过模拟对抗性遗忘样本消除事实相关token，并共同降低所有答案相关token的概率；UUE则冻结主干、将遗忘更新存入可拆卸适配器，并把适配器更新限制在保留数据表示的近零空间内，同时将遗忘集表示推向对跖方向。即前者作用于logit/token概率，后者作用于适配器更新和表示空间。"
  },
  {
    "pid": "HQ17",
    "answer": "训练无关不确定性引导作用于候选视觉输入的选择/引导环节：按响应不确定性给候选视觉输入打分，使现成MLLM聚焦最有信息量的数据，无需训练；视觉编码器中的堆叠时间注意力则嵌入视觉编码结构内部，在视觉token送入LLM前捕捉动作进展和帧间关系，属于编码阶段的时序建模改造。关键差异是前者为推理时的输入引导，后者为编码器架构内的时序注意力。"
  },
  {
    "pid": "HQ18",
    "answer": "DyDiT在架构层面按时间步动态调整模型宽度，并按空间位置动态选择token，以避免不必要的空间计算；PrediT则是训练无关的加速框架，利用扩散轨迹上模型输出平滑演化的特点，从历史信息线性多步预测未来模型输出以跳过部分计算，并在高动态区域启用校正器。即前者动态调整宽度/空间token计算，后者预测并复用/跳过轨迹上的模型输出。"
  },
  {
    "pid": "HQ19",
    "answer": "FAEA把LLM智能体框架不经修改地直接用于具身操作，依靠类似代码调试的迭代推理，并在可访问特权环境状态的条件下形成操作策略，实现无示范控制；R&B-EnCoRe则把推理视为重要性加权变分推断中的潜变量，通过自监督精炼从互联网规模知识中自举具身推理策略，并在无外部奖励下生成和蒸馏具身策略数据集。即前者是直接使用LLM智能体推理控制，后者是自监督推理策略自举与数据集蒸馏。"
  },
  {
    "pid": "HQ20",
    "answer": "PerMU明确把遗忘范围扩展到目标数据及逻辑关联样本，包括改写、替换主体、一跳推理和关系反转等数据，以泛化遗忘隐式知识；基于损失曲率分解的权重编辑则按曲率排序编辑权重分量，主要压制对未目标化记忆数据的复述，同时维持较低困惑度并考察下游任务影响。关键差异是前者显式覆盖目标及逻辑关联知识，后者由曲率选定的权重编辑来抑制记忆复述。"
  },
  {
    "pid": "HQ21",
    "answer": "VisCo利用视觉中心的多模态上下文：用四种面向视觉的策略构造对话，必要时动态生成辅助图像，并加入毒性混淆和语义精炼；Response Attack利用对话中的上下文启动效应，以辅助LLM针对改写后的恶意查询生成轻度有害的“先前响应”，再由该先前响应诱导后续违规输出。即前者依赖视觉场景/辅助图像，后者依赖对话中先前响应形成的启动上下文。"
  },
  {
    "pid": "HQ22",
    "answer": "SFA在顺序微调过程中把当前训练模型与早先检查点进行模型平均合并，无需存储过去任务数据或为每个梯度步保存多份参数；HAM则为每个任务训练低秩适配器和重要性标量，按适配器相似度动态分组，并在组内对适配器进行剪枝、缩放和合并，实现分层适配器合并与相关任务间迁移。关键差异是前者合并当前模型与旧检查点权重，后者分层合并任务适配器。"
  },
  {
    "pid": "HQ24",
    "answer": "LoRA/QLoRA采用低秩适配；QLoRA还结合量化，且材料指出二者能在显著更低计算成本下达到与监督微调相近的表现。Super采用稀疏PEFT，根据校准阶段计算的Wanda式激活加权幅值分数固定一小部分可训练支撑参数。给定材料不足以确认Supra的具体适配策略；仅能确认Super与LoRA/QLoRA分别走稀疏支撑选择和低秩适配（及量化）路径。"
  },
  {
    "pid": "HQ25",
    "answer": "MIRAGE以叙事驱动和角色沉浸构造多模态越狱，将有害查询分解为环境、角色和行动三元组，形成沉浸式多模态场景；X-Teaming Evolutionary M2S则通过语言模型引导的进化自动发现并优化多轮转单轮的越狱模板，结合多来源智能采样和受StrongREJECT启发的LLM评判，并以成功阈值维持选择压力。关键差异是前者组合叙事/角色/视觉情境，后者自动进化M2S结构化模板。"
  },
  {
    "pid": "HQ26",
    "answer": "训练无关不确定性引导是一种提升MLLM任务表现的方法：以响应不确定性对候选视觉输入评分，使模型主动聚焦最有信息量的数据，并用于视觉搜索、长视频理解和时序定位；REVEAL则是一个诊断性压力测试基准，用受控探针量化视频语言模型何时以及为何未充分利用视觉证据。关键差异是前者为无需训练的性能引导方法，后者为诊断评估基准。"
  },
  {
    "pid": "HQ27",
    "answer": "LLM-as-formalizer让LLM不直接给出解，而是生成形式化程序，再由外部求解器据此导出解，形式化位于求解前的前端；LogicReward则把定理证明器用于训练中的逐步骤逻辑正确性约束，以奖励方式引导模型，并用带软统一的自动形式化降低自然语言歧义、提高形式化质量以更有效调用定理证明器。关键差异是前者以形式化程序连接外部求解器，后者把形式化/定理证明作为训练期步骤级奖励监督。"
  }
]
