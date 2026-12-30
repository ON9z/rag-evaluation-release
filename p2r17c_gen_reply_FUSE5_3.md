# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给出的参考信息回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 只依据参考信息中可核对的内容作答，不要编造参考信息没有的事实/数字/名称；如果信息不足以完整回答，用自然表述说明不确定（例如“我无法确认…”）；不要提及作答依据、说明或编号。
> 3) 不要输出无关内容；只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ15",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "ref": [
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nlimitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality initial point clouds by leveraging structural attention for direct 3D reconstruction from randomly initialization. In the early training stage, we introduce geometric attention to rapidly recover the global scene structure. As training progresses, we incorporate texture attention to refine fine-grained details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to gui",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\n3D Gaussian Splatting (3DGS) is a powerful alternative to Neural Radiance Fields (NeRF), excelling in complex scene reconstruction and efficient rendering. However, it relies on high-quality point clouds from Structure-from-Motion (SfM), limiting its applicability. SfM also fails in texture-deficient or constrained-view scenarios, causing severe degradation in 3DGS reconstruction. To address this limitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nined details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to guide Gaussian densification, leading to improved surface reconstruction. Extensive experiments on multiple benchmark datasets demonstrate that AttentionGS significantly outperforms state-of-the-art methods, particularly in scenarios where point cloud initialization is unreliable. Our approach paves the way for more robust and flexible 3D Gaussian Splatting in real-world applications.",
>    "GAP: Gaussianize Any Point Clouds with Text Guidance\n3D Gaussian Splatting (3DGS) has demonstrated its advantages in achieving fast and high-quality rendering. As point clouds serve as a widely-used and easily accessible form of 3D representation, bridging the gap between point clouds and Gaussians becomes increasingly important. Recent studies have explored how to convert the colored points into Gaussians, but directly generating Gaussians from colorless 3D point clouds remains an unsolved challenge. In this paper, we propose GAP, a novel approac",
>    "PointGS: Point Attention-Aware Sparse View Synthesis with Gaussian Splatting\nPointGS: Point Attention-Aware Sparse View Synthesis with Gaussian Splatting"
>   ]
>  },
>  {
>   "pid": "HQ16",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "ref": [
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nincluding TOFU, Harry Potter, ZsRE, WMDP, and MUSE, using models ranging from 1.3B to 13B in scale. The results demonstrate that PerMU delivers up to a 50.40% improvement in unlearning vanilla target data while maintaining a 40.73% boost in forgetting implicit knowledge. Our code can be found in this https URL.",
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nto take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU, a novel probability perturbation-based unlearning paradigm. PerMU simulates adversarial unlearning samples to eliminate fact-related tokens from the logit distribution, collectively reducing the probabilities of all answer-associated tokens. Experiments are conducted on a diverse range of datasets, including TOFU, Harry Potter, ZsRE, WMDP, and MUSE, using models ranging from 1.3B to 13B in scale.",
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nd relation-reversed data. To rigorously evaluate generalisation, we introduce UGBench, the first comprehensive benchmark specifically designed to assess the unlearning of in-scope implicit knowledge covering 13 state-of-the-art methods across three datasets. UGBench reveals that unlearned models can still recall paraphrased answers and retain target facts in intermediate layers. This motivates us to take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU,",
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nIn this paper, we investigate knowledge forgetting in large language models with a focus on its generalisation--ensuring that models forget not only specific training samples but also related implicit knowledge. To this end, we begin by identifying a broader unlearning scope that includes both target data and logically associated samples, including rephrased, subject-replaced, one-hop reasoned, and relation-reversed data. To rigorously evaluate generalisation, we introduce UGBench, the first com",
>    "Reasoning-Aware Cross-Modal Association Unlearning in Multimodal Large Reasoning Models\nmultimodal unlearning methods mainly target samples, concepts, or knowledge content, without separating the knowledge from the cross-modal association through which it is accessed. In reasoning models, target information may disappear from the final answer while remaining in intermediate reasoning, or be replaced by incorrect substitute knowledge. We therefore study cross-modal association unlearning, where the forget target is a designated visual-to-knowledge association: the model should supp"
>   ]
>  },
>  {
>   "pid": "HQ17",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "ref": [
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nMultimodal Large Language Models (MLLMs) often struggle with fine-grained perception, such as identifying small objects in high-resolution images or detecting key moments in long videos. Existing methods typically rely on complex, task-specific fine-tuning, which reduces generalizability and increases system complexity. In this work, we propose an effective, training-free framework that uses an MLLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty dec",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified mechanism that scores candidate visual inputs by response uncertainty, enabling the model to autonomously focus on the most informative data. We apply this simple principle to three challenging visual tasks: Visual Search, Long Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performan",
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nTraining-free Uncertainty Guidance for Complex Visual Tasks with MLLMs",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nis work, we propose a Video-LLM architecture that introduces stacked temporal attention modules directly within the vision encoder. This design incorporates a temporal attention in vision encoder, enabling the model to better capture the progression of actions and the relationships between frames before passing visual tokens to the LLM. Our results show that this approach significantly improves temporal reasoning and outperforms existing models in video question answering tasks, specifically in",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nEnhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders"
>   ]
>  },
>  {
>   "pid": "HQ18",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "ref": [
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nDiffusion Transformer (DiT), an emerging diffusion model for visual generation, has demonstrated superior performance but suffers from substantial computational costs. Our investigations reveal that these costs primarily stem from the \\emph{static} inference paradigm, which inevitably introduces redundant computation in certain \\emph{diffusion timesteps} and \\emph{spatial regions}. To overcome this inefficiency, we propose \\textbf{Dy}namic \\textbf{Di}ffusion \\textbf{T}ransformer (DyDiT), an arch",
>    "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers\nDiffusion Transformers (DiT) have emerged as a widely adopted backbone for high-fidelity image and video generation, yet their iterative denoising process incurs high computational costs. Existing training-free acceleration methods rely on feature caching and reuse under the assumption of temporal stability. However, reusing features for multiple steps may lead to latent drift and visual degradation. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling p",
>    "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers\non. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling principled predictions rather than naive reuse. Based on this insight, we propose \\textbf{PrediT}, a training-free acceleration framework that formulates feature prediction as a linear multistep problem. We employ classical linear multistep methods to forecast future model outputs from historical information, combined with a corrector that activates in high-dynamics regions to prevent error accumul",
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nments on diverse visual generation models, including DiT, SiT, Latte, and FLUX, demonstrate the effectiveness of DyDiT.",
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\nDyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation"
>   ]
>  },
>  {
>   "pid": "HQ19",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "ref": [
>    "Demonstration-Free Robotic Control via LLM Agents\nRobotic manipulation has increasingly adopted vision-language-action (VLA) models, which achieve strong performance but typically require task-specific demonstrations and fine-tuning, and often generalize poorly under domain shift. We investigate whether general-purpose large language model (LLM) agent frameworks, originally developed for software engineering, can serve as an alternative control paradigm for embodied manipulation. We introduce FAEA (Frontier Agent as Embodied Agent), which appli",
>    "Demonstration-Free Robotic Control via LLM Agents\naradigm for embodied manipulation. We introduce FAEA (Frontier Agent as Embodied Agent), which applies an LLM agent framework directly to embodied manipulation without modification. Using the same iterative reasoning that enables software agents to debug code, FAEA enables embodied agents to reason through manipulation strategies. We evaluate an unmodified frontier agent, Claude Agent SDK, across the LIBERO, ManiSkill3, and MetaWorld benchmarks. With privileged environment state access, FAEA ach",
>    "Self-Supervised Bootstrapping of Action-Predictive Embodied Reasoning\nieves 28% gains in manipulation success, 101% improvement in navigation scores, and 21% reduction in collision-rate metric over models that indiscriminately reason about all available primitives. R&B-EnCoRe enables models to distill reasoning that is predictive of successful control, bypassing manual annotation engineering while grounding internet-scale knowledge in physical execution.",
>    "Self-Supervised Bootstrapping of Action-Predictive Embodied Reasoning\nneck: without successful policies, we cannot verify reasoning quality; without quality reasoning, we cannot build robust policies. We introduce R&B-EnCoRe, which enables models to bootstrap embodied reasoning from internet-scale knowledge through self-supervised refinement. By treating reasoning as a latent variable within importance-weighted variational inference, models can generate and distill a refined reasoning training dataset of embodiment-specific strategies without external rewards, ver",
>    "Demonstration-Free Robotic Control via LLM Agents\ns to 88.2% on LIBERO. This demonstration-free capability has immediate practical value: FAEA can autonomously explore novel scenarios in simulation and generate successful trajectories for training data augmentation in embodied learning. Our results indicate that general-purpose agents are sufficient for a class of manipulation tasks dominated by deliberative, task-level planning. This opens a path for robotics systems to leverage actively maintained agent infrastructure and benefit directly fro"
>   ]
>  },
>  {
>   "pid": "HQ21",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "ref": [
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nd realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) Attack. VisCo fabricates contextual dialogue using four distinct vision-focused strategies, dynamically generating auxiliary images when necessary to construct a vision-centric jailbreak scenario. To maximize attack effectiveness, it incorporates automatic toxicity obfuscation and semantic refinement to produce a final attack prompt that reliably triggers harmful responses from the target black-box",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nWith the emergence of strong vision language capabilities, multimodal large language models (MLLMs) have demonstrated tremendous potential for real-world applications. However, the security vulnerabilities exhibited by the visual modality pose significant challenges to deploying such models in open-world environments. Recent studies have successfully induced harmful responses from target MLLMs by encoding harmful textual semantics directly into visual inputs. However, in these approaches, the vi",
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nto produce a final attack prompt that reliably triggers harmful responses from the target black-box MLLMs. Specifically, VisCo achieves a toxicity score of 4.78 and an Attack Success Rate (ASR) of 85% on MM-SafetyBench against GPT-4o, significantly outperforming the baseline, which achieves a toxicity score of 2.48 and an ASR of 22.2%. Code: this https URL.",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nResponse Attack: Exploiting Contextual Priming to Jailbreak Large Language Models"
>   ]
>  }
> ]

---

## 顾问答复

[
  {"pid":"HQ15","answer":"AttentionGS不依赖高质量初始点云，采用随机初始化直接进行3D重建，并通过几何/纹理注意力逐步恢复结构与细节；PointGS在3DGS初始化中如何使用点云，我无法确认。"},
  {"pid":"HQ16","answer":"PerMU针对逻辑分布中的事实相关token及所有答案关联token，通过模拟对抗性遗忘样本来消除或降低它们的概率；UUE所修改的具体目标对象，我无法确认。"},
  {"pid":"HQ17","answer":"训练无关不确定性引导作用于MLLM推理时的候选视觉输入选择：以模型回答的不确定性评分候选视觉输入，使现成MLLM聚焦最有信息量的数据，无需微调；堆叠时间注意力则是在视觉编码器内部直接加入时间注意力模块，在视觉token送入LLM前建模帧间关系与动作进展，属于视频-LLM架构环节。"},
  {"pid":"HQ18","answer":"DyDiT主要针对扩散推理中特定时间步和空间区域的冗余计算，通过动态扩散Transformer降低开销；PrediT是训练无关的加速，沿去噪轨迹用线性多步方法从历史输出预测未来模型输出/特征，并辅以高动态区域校正器，以减少逐步特征计算。"},
  {"pid":"HQ19","answer":"FAEA把通用LLM智能体框架不经修改地直接用于具身操控，依靠迭代推理实现无需任务示范/微调的控制，并可用成功轨迹做数据增强；R&B-EnCoRe则通过自监督精炼，把推理视为重要性加权变分推断中的潜变量，从互联网规模知识生成并蒸馏面向具体具身策略的推理训练数据，无需外部奖励和人工标注。"},
  {"pid":"HQ21","answer":"VisCo利用视觉中心的情境信号：构造视觉化对话，按四种视觉策略在需要时生成辅助图像，并进行毒性混淆与语义精炼；Response Attack利用对话上下文启动信号，以前一轮由辅助LLM针对改写恶意查询生成的中度有害响应来影响后续行为。"}
]
