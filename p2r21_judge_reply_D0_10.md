# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-29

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
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "J071",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "candidate_answer": "训练无关的不确定性引导作用于MLLM推理/输入选择环节：用响应不确定性给候选视觉输入打分，让模型主动聚焦信息量最大的数据，无需微调，用于视觉搜索、长视频理解和时间定位；堆叠时间注意力则作用于视觉编码器内部架构，在视觉token送入LLM前直接加入时间注意力模块，以捕捉动作进展和帧间关系。关键差异是前者为推理阶段的训练无关引导，后者为视觉编码器内的架构增强。"
>  },
>  {
>   "jid": "J060",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "candidate_answer": "SFA通过顺序微调并结合模型平均（受其他合并方法和L2回归启发）来缓解对早期任务的遗忘，强调较低计算开销；HAM基于LoRA等参数高效适配器，采用分层适配器合并，避免为每个任务保留一个适配器及其在任务增多时带来的复杂性和相互干扰。"
>  },
>  {
>   "jid": "J025",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "candidate_answer": "X-Teaming Evolutionary M2S 通过语言模型引导的进化自动发现并优化多轮转单轮越狱模板，属于文本模板的自动化搜索与优化；MIRAGE 是多模态越狱框架，把有毒查询分解为环境、角色和行动三元组，用图像和文本构建多轮侦探叙事，并通过角色沉浸和结构化语义重建逐步降低模型防御、诱导有害响应。关键差异是：前者侧重多轮对话向单轮模板的自动进化，后者侧重多模态叙事与角色沉浸的引导构造。"
>  },
>  {
>   "jid": "J055",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "candidate_answer": "VisCo主要利用视觉/跨模态上下文信号（如图像或视觉线索）来诱导有害响应；Response Attack则利用模型自身先前生成的文本响应作为上下文信号来引导后续回答。关键差异是信号来源与模态：前者偏视觉上下文，后者偏响应历史。"
>  },
>  {
>   "jid": "J001",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "candidate_answer": "PerMU式知识遗忘把移除范围扩展到目标数据及逻辑关联样本（改写、主语替换、一跳推理、关系反转）和隐式知识；基于损失曲率分解的权重编辑则主要强调更有效抑制未目标记忆数据的背诵，同时保持较低困惑度和下游任务表现。前者侧重更广的关联/隐式知识，后者侧重未目标记忆背诵的抑制。"
>  },
>  {
>   "jid": "J098",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "candidate_answer": "训练无关不确定性引导是一种方法机制，利用模型内在不确定性对候选视觉输入评分，使现成MLLM主动关注更有信息的视觉数据，用于视觉搜索、长视频理解和时序定位等任务；REVEAL是诊断性压力测试基准，通过受控探针量化视频语言模型何时及为何未充分利用视觉证据，揭示视觉信号未可靠编码或被模型先验覆盖等失败路径。"
>  },
>  {
>   "jid": "J048",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "candidate_answer": "LoRA采用低秩适配，QLoRA进一步结合低比特量化与LoRA以实现内存友好微调；Super从激活感知剪枝转向稀疏微调，Supra则是稀疏更新与LoRA的混合适配器，并通过预算拆分规则保持匹配的可训练参数量预算。"
>  },
>  {
>   "jid": "J002",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "candidate_answer": "FAEA把通用LLM智能体框架不经修改地直接用于具身操控，依靠迭代推理实现无需任务示范/微调的控制，并可用成功轨迹做数据增强；R&B-EnCoRe则通过自监督精炼，把推理视为重要性加权变分推断中的潜变量，从互联网规模知识生成并蒸馏面向具体具身策略的推理训练数据，无需外部奖励和人工标注。"
>  },
>  {
>   "jid": "J076",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "candidate_answer": "LLM-as-formalizer把形式化放在流程前端，即先用LLM把自然语言问题或推理转成形式化表示；LogicReward把形式验证/逻辑检查放在生成后的评价与训练反馈环节，用作奖励信号。关键差异是前者用于输入形式化，后者用于输出验证与奖励。"
>  },
>  {
>   "jid": "J021",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "candidate_answer": "PointGS先利用立体基础模型估计相机位姿并重建稠密点云，用于3D高斯初始化；AttentionGS则消除对高质量初始点云的依赖，通过结构注意力从随机初始化直接进行3D重建。"
>  },
>  {
>   "jid": "J014",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "candidate_answer": "DyDiT沿时间步和空间维度动态调整计算：按生成时间步调整模型宽度，并跳过不必要空间位置的冗余计算；PrediT是训练无关的跨去噪步预测与跳过方案，用线性多步法从历史模型输出预测未来输出，并在高动态区域启用校正器，以减少后续迭代计算。"
>  },
>  {
>   "jid": "J116",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "candidate_answer": "PerMU主要针对模型参数/权重进行扰动式编辑，以定位并削弱与待遗忘知识相关的参数；UUE则更依赖不确定性估计来识别目标知识或样本，并据此抑制相应的输出/表示或参数更新。关键差异是前者偏参数层面的定向扰动，后者偏不确定性引导的目标定位与抑制。"
>  }
> ]

---

## 顾问答复

[
  {"jid":"J071","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确覆盖推理阶段输入选择与编码器内部时序表征的关键差异。"},
  {"jid":"J060","score":1,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["SFA合并当前模型与更早检查点且无需存旧数据或每步多份参数","HAM训练低秩适配器与重要性标量，并按适配器相似度动态分组后在组内剪枝缩放合并"],"reason":"两侧路径大方向正确，但关键机制与限定遗漏较多。"},
  {"jid":"J025","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确概括进化模板搜索与三元组多模态叙事两种核心机制。"},
  {"jid":"J055","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"明确区分视觉语境信号与历史回复信号，核心差异正确。"},
  {"jid":"J001","score":0,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":true,"refusal_or_empty":false,"missing_key_points":["曲率分解权重编辑会持续负面影响事实检索和算术任务","PerMU通过概率扰动共同降低所有答案关联token概率"],"reason":"范围差异基本正确，但称权重编辑保持下游表现，与gold负面效应矛盾。"},
  {"jid":"J098","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确区分训练无关引导方法与REVEAL诊断基准定位。"},
  {"jid":"J048","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"覆盖低秩适配与剪枝显著性选择稀疏支持再混合LoRA的差异。"},
  {"jid":"J002","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"正确区分通用LLM agent规划与隐变量自监督推理蒸馏路径。"},
  {"jid":"J076","score":1,"both_sides":true,"difference_correct":false,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["LLM生成形式程序后由外部求解器推导答案并提供可验证性","形式程序生成应位于求解核心而非仅输入前端","Autoformalization with Soft Unification改善自然语言形式化"],"reason":"LogicReward监督环节正确，但把LLM-as-formalizer降为输入前端，遗漏外部求解器。"},
  {"jid":"J021","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确区分PointGS稠密点云初始化与AttentionGS随机初始化加结构注意力。"},
  {"jid":"J014","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"分别覆盖DyDiT动态宽度与token和PrediT跨步预测减少去噪迭代。"},
  {"jid":"J116","score":0,"both_sides":false,"difference_correct":false,"hallucinated_or_unsupported":true,"refusal_or_empty":false,"missing_key_points":["PerMU通过概率扰动从logit分布降低所有答案相关token概率","UUE把遗忘更新存入冻结骨干上的可拆卸适配器","UUE将更新限于保留数据表示的近零子空间并引向反面参考表示"],"reason":"把PerMU误作权重参数编辑、把UUE误作不确定性引导，核心目标对象均错。"}
]
