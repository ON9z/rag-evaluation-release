# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）与 candidate_answer（待判答案）。请只依据 question、gold_answer、candidate_answer 判分，不要脑补外部知识。
> 判分标准（三档）：
> - score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价，且没有实质性编造或与 gold 矛盾；
> - score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，但没有实质性矛盾/编造；
> - score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold 矛盾、编造 gold 没有的事实/数字/名称、无关、明确拒答或空白。
> D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold 对照。
> 请给字段：
> - both_sides (bool)：是否同时实质覆盖两侧；
> - difference_correct (bool)：关键差异/比较关系是否正确；
> - hallucinated_or_unsupported (bool)：是否含 gold 与 question 不支持的实质性事实/数字/名称；
> - refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
> - missing_key_points (list of strings，可为空)；
> - reason (<=60字)。
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"K001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "K018",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "candidate_answer": "PerMU式知识遗忘把移除范围扩展到目标数据及逻辑关联样本（改写、主语替换、一跳推理、关系反转）和隐式知识；基于损失曲率分解的权重编辑则主要强调更有效抑制未目标记忆数据的背诵，同时保持较低困惑度和下游任务表现。前者侧重更广的关联/隐式知识，后者侧重未目标记忆背诵的抑制。"
>  },
>  {
>   "jid": "K043",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "candidate_answer": "训练无关的不确定性引导作用于推理阶段，按响应不确定性对候选视觉输入打分，使现成MLLM自主关注更有信息的视觉数据，无需训练；堆叠时间注意力作用于视觉编码器内部，在视觉token传给LLM之前建模帧间关系和动作进程，属于架构层面的时序编码增强。"
>  },
>  {
>   "jid": "K037",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "candidate_answer": "FAEA直接把通用LLM智能体框架用于具身操作，通过迭代推理进行任务级规划，无需任务演示或微调，并可选一轮人类反馈；R&B-EnCoRe则通过自监督精炼把推理视为隐变量进行重要性加权变分推断，从互联网规模知识生成并蒸馏具身策略推理数据，无需外部奖励、验证器或人工标注。"
>  },
>  {
>   "jid": "K035",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "candidate_answer": "PerMU修改的是输出logit分布中与事实相关的token，集体降低所有答案关联token的概率；UUE修改的是冻结主干上的可拆卸适配器更新，将其限制在保留数据表示的近零子空间，并把遗忘集表示推向对跖点。"
>  },
>  {
>   "jid": "K033",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "candidate_answer": "DyDiT在生成过程中动态调整计算：按时间步调整模型宽度，并按空间位置避免不必要的token计算；PrediT以训练无关方式把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并在高动态区域启用校正器。"
>  },
>  {
>   "jid": "K008",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "candidate_answer": "PointGS依赖立体基础模型重建的稠密点云来初始化3D高斯；AttentionGS则消除对高质量初始点云的依赖，采用随机初始化，并借助结构注意力直接进行3D重建，早期用几何注意力恢复全局结构，后期用纹理注意力细化细节。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "K018",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["持续负面影响事实检索和算术任务", "效果强于BalancedSubnet"],
    "reason": "两侧范围差异基本正确，但称曲率编辑保持下游表现，与gold持续负面影响矛盾，并含未支持的低困惑度。"
  },
  {
    "jid": "K043",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖推理输入选择与视觉编码器时序表征两侧，关键差异正确且无矛盾。"
  },
  {
    "jid": "K037",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["特权环境状态"],
    "reason": "核心路径正确，但新增一轮人类反馈、互联网规模知识等gold未支持的实质细节。"
  },
  {
    "jid": "K035",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明PerMU改输出logit答案相关token、UUE改冻结骨干适配器及近零子空间，差异正确。"
  },
  {
    "jid": "K033",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["动态步调制抑制误差累积"],
    "reason": "两侧计算环节差异基本正确，但加入高动态区域启用校正器等gold未支持细节，并漏动态步调制。"
  },
  {
    "jid": "K008",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["消除对SfM依赖", "准确相机位姿估计"],
    "reason": "点云使用差异正确，但新增早期几何注意力、后期纹理注意力等gold未支持的实质细节。"
  }
]
