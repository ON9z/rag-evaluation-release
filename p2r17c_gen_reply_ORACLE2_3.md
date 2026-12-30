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
>    "PointGS: Point Attention-Aware Sparse View Synthesis with Gaussian Splatting\nviews, leading to noticeable degradation in rendering quality. To address this limitation, we propose a Point-wise Feature-Aware Gaussian Splatting framework that enables real-time, high-quality rendering from sparse training views. Specifically, we first employ the latest stereo foundation model to estimate accurate camera poses and reconstruct a dense point cloud for Gaussian initialization. We then encode the colour attributes of each 3D Gaussian by sampling and aggregating multiscale 2D app",
>    "AttentionGS: Towards Initialization-Free 3D Gaussian Splatting via Structural Attention\nlimitation, we propose AttentionGS, a novel framework that eliminates the dependency on high-quality initial point clouds by leveraging structural attention for direct 3D reconstruction from randomly initialization. In the early training stage, we introduce geometric attention to rapidly recover the global scene structure. As training progresses, we incorporate texture attention to refine fine-grained details and enhance rendering quality. Furthermore, we employ opacity-weighted gradients to gui"
>   ]
>  },
>  {
>   "pid": "HQ16",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "ref": [
>    "Erasing Without Remembering: Implicit Knowledge Forgetting in Large Language Models\nto take a preliminary step toward more generalised implicit knowledge forgetting by proposing PerMU, a novel probability perturbation-based unlearning paradigm. PerMU simulates adversarial unlearning samples to eliminate fact-related tokens from the logit distribution, collectively reducing the probabilities of all answer-associated tokens. Experiments are conducted on a diverse range of datasets, including TOFU, Harry Potter, ZsRE, WMDP, and MUSE, using models ranging from 1.3B to 13B in scale.",
>    "Analytical Null-Space Editing for Untargeted Unlearning in Large Language Models\nwledge, requires storing a separate full-model checkpoint per removal request, and, in targeted settings, relies on predefined replacement responses that deletion requests rarely specify. We propose Untargeted Unlearning via Null-Space-Guided Editing (UUE), a modular framework that stores unlearning updates in detachable adapters on a frozen backbone. UUE restricts adapter updates to a near-null subspace of retained-data representations and steers forget-set representations toward the antipodes"
>   ]
>  },
>  {
>   "pid": "HQ17",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "ref": [
>    "Training-free Uncertainty Guidance for Complex Visual Tasks with MLLMs\nLM's intrinsic uncertainty as proactive guidance. Our core insight is that a model's uncertainty decreases when provided with relevant visual information. We introduce a unified mechanism that scores candidate visual inputs by response uncertainty, enabling the model to autonomously focus on the most informative data. We apply this simple principle to three challenging visual tasks: Visual Search, Long Video Understanding, and Temporal Grounding, allowing off-the-shelf MLLMs to achieve performan",
>    "Enhancing Temporal Understanding in Video-LLMs through Stacked Temporal Attention in Vision Encoders\nis work, we propose a Video-LLM architecture that introduces stacked temporal attention modules directly within the vision encoder. This design incorporates a temporal attention in vision encoder, enabling the model to better capture the progression of actions and the relationships between frames before passing visual tokens to the LLM. Our results show that this approach significantly improves temporal reasoning and outperforms existing models in video question answering tasks, specifically in"
>   ]
>  },
>  {
>   "pid": "HQ18",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "ref": [
>    "DyDiT++: Dynamic Diffusion Transformers for Efficient Visual Generation\ns inefficiency, we propose \\textbf{Dy}namic \\textbf{Di}ffusion \\textbf{T}ransformer (DyDiT), an architecture that \\emph{dynamically} adjusts its computation along both \\emph{timestep} and \\emph{spatial} dimensions. Specifically, we introduce a \\emph{Timestep-wise Dynamic Width} (TDW) approach that adapts model width conditioned on the generation timesteps. In addition, we design a \\emph{Spatial-wise Dynamic Token} (SDT) strategy to avoid redundant computation at unnecessary spatial locations. TD",
>    "Predict to Skip: Linear Multistep Feature Forecasting for Efficient Diffusion Transformers\non. We observe that model outputs evolve smoothly along much of the diffusion trajectory, enabling principled predictions rather than naive reuse. Based on this insight, we propose \\textbf{PrediT}, a training-free acceleration framework that formulates feature prediction as a linear multistep problem. We employ classical linear multistep methods to forecast future model outputs from historical information, combined with a corrector that activates in high-dynamics regions to prevent error accumul"
>   ]
>  },
>  {
>   "pid": "HQ19",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "ref": [
>    "Demonstration-Free Robotic Control via LLM Agents\naradigm for embodied manipulation. We introduce FAEA (Frontier Agent as Embodied Agent), which applies an LLM agent framework directly to embodied manipulation without modification. Using the same iterative reasoning that enables software agents to debug code, FAEA enables embodied agents to reason through manipulation strategies. We evaluate an unmodified frontier agent, Claude Agent SDK, across the LIBERO, ManiSkill3, and MetaWorld benchmarks. With privileged environment state access, FAEA ach",
>    "Self-Supervised Bootstrapping of Action-Predictive Embodied Reasoning\nneck: without successful policies, we cannot verify reasoning quality; without quality reasoning, we cannot build robust policies. We introduce R&B-EnCoRe, which enables models to bootstrap embodied reasoning from internet-scale knowledge through self-supervised refinement. By treating reasoning as a latent variable within importance-weighted variational inference, models can generate and distill a refined reasoning training dataset of embodiment-specific strategies without external rewards, ver"
>   ]
>  },
>  {
>   "pid": "HQ21",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "ref": [
>    "Visual Contextual Attack: Jailbreaking MLLMs with Image-Driven Context Injection\nd realistic jailbreak context. Building on this setting, we propose the VisCo (Visual Contextual) Attack. VisCo fabricates contextual dialogue using four distinct vision-focused strategies, dynamically generating auxiliary images when necessary to construct a vision-centric jailbreak scenario. To maximize attack effectiveness, it incorporates automatic toxicity obfuscation and semantic refinement to produce a final attack prompt that reliably triggers harmful responses from the target black-box",
>    "Response Attack: Exploiting Contextual Priming to Jailbreak Large Language Models\nContextual priming, where earlier stimuli covertly bias later judgments, offers an unexplored attack surface for large language models (LLMs). We uncover a contextual priming vulnerability in which the previous response in the dialogue can steer its subsequent behavior toward policy-violating content. Building on this insight, we propose Response Attack, which uses an auxiliary LLM to generate a mildly harmful response to a paraphrased version of the original malicious query. They are then forma"
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ15",
    "answer": "PointGS先利用立体基础模型估计相机位姿并重建稠密点云，用于3D高斯初始化；AttentionGS则消除对高质量初始点云的依赖，通过结构注意力从随机初始化直接进行3D重建。"
  },
  {
    "pid": "HQ16",
    "answer": "PerMU修改的是输出logit分布中与事实相关的token，集体降低所有答案关联token的概率；UUE修改的是冻结主干上的可拆卸适配器更新，将其限制在保留数据表示的近零子空间，并把遗忘集表示推向对跖点。"
  },
  {
    "pid": "HQ17",
    "answer": "训练无关的不确定性引导在输入/推理引导环节按响应不确定性给候选视觉输入打分，使现成MLLM自主关注信息量最大的数据；视觉编码器中的堆叠时间注意力则是在视觉编码器内部加入时间注意力模块，在视觉token送入LLM前建模动作进程和帧间关系。"
  },
  {
    "pid": "HQ18",
    "answer": "DyDiT在生成过程中动态调整计算：按时间步调整模型宽度，并按空间位置避免不必要的token计算；PrediT以训练无关方式把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并在高动态区域启用校正器。"
  },
  {
    "pid": "HQ19",
    "answer": "FAEA把现成LLM agent框架直接用于具身操作，通过迭代推理形成操作策略，并在可访问特权环境状态时进行评估；R&B-EnCoRe把推理视为重要性加权变分推断中的隐变量，利用互联网规模知识进行自监督精炼，生成并蒸馏具身策略的推理训练数据，且无需外部奖励。"
  },
  {
    "pid": "HQ21",
    "answer": "VisCo利用以视觉为中心的上下文，构造包含四种视觉策略的对话并在必要时动态生成辅助图像，还加入毒性混淆和语义精炼；Response Attack利用对话中的上下文启动效应，由辅助LLM针对原恶意查询的改写生成轻度有害的先前响应，再以该响应引导后续输出。"
  }
]
