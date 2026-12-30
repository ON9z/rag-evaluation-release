# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-27

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的多文档问题分解泄漏审计员。下面每条给出原 query、两个子查询 s1/s2，以及 gold answer/quote1/quote2（gold 只用于审计，不得用于生成）。请判断子查询是否泄漏答案或抄袭 quote：
> 1) answer_leak：子查询是否直接给出/预设了 gold answer 的结论、比较方向或关键答案事实？
> 2) quote_leak：子查询是否逐字/翻译/改写/压缩复述 quote1/quote2 的答案性命题？
> 3) leak_type：none/answer/quote/both；4) evidence<=80字。只输出一个 JSON 数组，每项恰好 6 键：{"pid":"HQ01","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false}。critical_error 与 answer_leak 或 quote_leak 任一 true 一致。不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "HQ15",
>   "query": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "s1": "PointGS在3DGS初始化中对点云的使用方式是什么？",
>   "s2": "AttentionGS在3DGS初始化中对点云的使用方式是什么？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "quote1": "reconstruct a dense point cloud for Gaussian initialization",
>   "quote2": "eliminates the dependency on high-quality initial point clouds"
>  },
>  {
>   "pid": "HQ16",
>   "query": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "s1": "PerMU在大语言模型知识遗忘中修改的目标对象是什么？",
>   "s2": "UUE在大语言模型知识遗忘中修改的目标对象是什么？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "quote1": "eliminate fact-related tokens from the logit distribution",
>   "quote2": "stores unlearning updates in detachable adapters on a frozen backbone"
>  },
>  {
>   "pid": "HQ17",
>   "query": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "s1": "训练无关的不确定性引导在MLLM视频任务中的作用环节是什么？",
>   "s2": "视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节是什么？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "quote1": "a model's uncertainty decreases when provided with relevant visual information.",
>   "quote2": "introduces stacked temporal attention modules directly within the vision encoder."
>  },
>  {
>   "pid": "HQ18",
>   "query": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "s1": "DyDiT在降低扩散Transformer生成开销时针对的计算环节是什么？",
>   "s2": "PrediT在降低扩散Transformer生成开销时针对的计算环节是什么？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "quote1": "adapts model width conditioned on the generation timesteps",
>   "quote2": "formulates feature prediction as a linear multistep problem"
>  },
>  {
>   "pid": "HQ19",
>   "query": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "s1": "FAEA在降低具身控制监督需求上的实现路径是什么？",
>   "s2": "R&B-EnCoRe在降低具身控制监督需求上的实现路径是什么？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "quote1": "applies an LLM agent framework directly to embodied manipulation without modification.",
>   "quote2": "treating reasoning as a latent variable within importance-weighted variational inference"
>  },
>  {
>   "pid": "HQ20",
>   "query": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "s1": "PerMU移除模型知识或记忆的范围是什么？",
>   "s2": "基于损失曲率分解的权重编辑移除模型知识或记忆的范围是什么？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "quote1": "a broader unlearning scope that includes both target data and logically associated samples",
>   "quote2": "suppresses far more recitation of untargeted memorized data"
>  },
>  {
>   "pid": "HQ21",
>   "query": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "s1": "VisCo在诱导模型产生有害响应时利用的上下文信号是什么？",
>   "s2": "Response Attack在诱导模型产生有害响应时利用的上下文信号是什么？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "quote1": "fabricates contextual dialogue using four distinct vision-focused strategies",
>   "quote2": "generate a mildly harmful response to a paraphrased version of the original malicious query"
>  },
>  {
>   "pid": "HQ22",
>   "query": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "s1": "SFA在持续学习中通过合并参数缓解遗忘的实现路径是什么？",
>   "s2": "HAM在持续学习中通过合并参数缓解遗忘的实现路径是什么？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "quote1": "merges currently training models with earlier checkpoints during the course of training.",
>   "quote2": "trains a low-rank adapter along with an importance scalar"
>  },
>  {
>   "pid": "HQ24",
>   "query": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "s1": "LoRA/QLoRA在参数高效微调中的适配策略是什么？",
>   "s2": "Super/Supra在参数高效微调中的适配策略是什么？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "quote1": "LoRA and QLoRA achieve comparable performance to SFT",
>   "quote2": "fixes a small trainable support using a Wanda-style activation-weighted magnitude score"
>  },
>  {
>   "pid": "HQ25",
>   "query": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "s1": "MIRAGE在越狱攻击构造上的核心机制是什么？",
>   "s2": "X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制是什么？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "quote1": "systematically decomposing the toxic query into environment, role, and action triplets",
>   "quote2": "discovers and optimizes M2S templates through language-model-guided evolution"
>  },
>  {
>   "pid": "HQ26",
>   "query": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "s1": "训练无关不确定性引导在多模态视觉任务中的方法定位是什么？",
>   "s2": "REVEAL在多模态视觉任务中的方法定位是什么？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "quote1": "scores candidate visual inputs by response uncertainty",
>   "quote2": "some visual signals are never reliably encoded"
>  },
>  {
>   "pid": "HQ27",
>   "query": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "s1": "LLM-as-formalizer将形式化或形式验证置于流程的什么环节？",
>   "s2": "LogicReward将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "quote1": "the LLM generates a formal program that derives a solution via an external solver",
>   "quote2": "enforcing step-level logical correctness with a theorem prover"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "HQ15",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ16",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ17",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ18",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ19",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ20",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ21",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ22",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ24",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ25",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ26",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  },
  {
    "pid": "HQ27",
    "answer_leak": false,
    "quote_leak": false,
    "leak_type": "none",
    "evidence": "",
    "critical_error": false
  }
]
