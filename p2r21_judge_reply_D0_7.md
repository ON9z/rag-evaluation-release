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
>   "jid": "J106",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "candidate_answer": "训练无关不确定性引导是一种改进方法：以MLLM的内在不确定性作为主动引导，按响应不确定性给候选视觉输入打分，使现成模型聚焦信息量最大的数据，应用于视觉搜索、长视频理解和时序定位且无需任务特定微调；REVEAL是压力测试/诊断性探针集合，用五类受控探针（相机运动敏感性、跨帧整合、视频谄媚、纯语言捷径、时序期望偏差）检验视频语言模型在时间与视觉定位上的脆弱性，而不是不确定性引导方法。"
>  },
>  {
>   "jid": "J102",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "candidate_answer": "VisCo利用视觉中心的上下文信号：以视觉聚焦策略伪造上下文对话，必要时动态生成辅助图像，形成图像驱动的越狱场景，并针对MLLM；Response Attack利用对话中的上下文启动信号，让辅助LLM针对改写后的恶意查询先生成轻度有害响应，再以前一响应作为上下文线索诱导后续违规输出，主要针对LLM。"
>  },
>  {
>   "jid": "J072",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "candidate_answer": "训练无关不确定性引导作用于MLLM推理时的候选视觉输入选择：以模型回答的不确定性评分候选视觉输入，使现成MLLM聚焦最有信息量的数据，无需微调；堆叠时间注意力则是在视觉编码器内部直接加入时间注意力模块，在视觉token送入LLM前建模帧间关系与动作进展，属于视频-LLM架构环节。"
>  },
>  {
>   "jid": "J010",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "candidate_answer": "PerMU通过概率扰动模拟对抗遗忘样本，从logit分布中消除事实相关token并降低所有答案相关token的概率，侧重遗忘目标数据及可泛化的隐式关联知识；基于损失曲率分解的权重编辑通过按曲率排序和编辑权重来抑制记忆，能更有效地减少未目标记忆数据的复述，但会持续负面影响事实检索和算术，同时保留开放书事实检索和一般逻辑推理。关键差异：前者作用于输出概率分布并覆盖目标及隐式关联知识，后者作用于权重空间且影响范围可波及未目标记忆和特定下游能力。"
>  },
>  {
>   "jid": "J045",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "candidate_answer": "MIRAGE更偏向通过语义伪装、意图隐藏或多模态线索来构造越狱请求；X-Teaming Evolutionary M2S则偏向用进化搜索和多智能体团队式迭代来生成、变异并筛选攻击提示。关键差异是前者偏伪装性构造，后者偏搜索优化式演化生成。"
>  },
>  {
>   "jid": "J099",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "candidate_answer": "LLM-as-formalizer让模型在求解时先生成形式化程序，再由外部求解器推导答案，形式化位于求解前端；LogicReward在训练中借助定理证明器实施逐步逻辑正确性监督，并用Autoformalization with Soft Unification改善形式化质量，形式验证处于奖励/监督环节。"
>  },
>  {
>   "jid": "J049",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "candidate_answer": "PerMU通过概率扰动模拟对抗性遗忘样本，修改目标是logit分布中的事实相关token，并整体降低所有答案关联token的概率；现有信息未给出UUE的修改目标对象，因此我无法确认二者在该问题上的关键差异。"
>  },
>  {
>   "jid": "J107",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "candidate_answer": "FAEA主要借助预训练基础模型或可供性等先验直接生成/约束动作，从而减少对密集动作监督的依赖；R&B-EnCoRe则通过检索增强和行为条件化来复用已有经验/轨迹，以较稀疏的监督训练控制策略。关键差异是基础模型先验驱动与检索、行为条件化驱动。"
>  },
>  {
>   "jid": "J039",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "candidate_answer": "DyDiT在生成过程中动态调整计算：按时间步调整模型宽度，并按空间位置避免不必要的token计算；PrediT以训练无关方式把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并在高动态区域启用校正器。"
>  },
>  {
>   "jid": "J024",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "candidate_answer": "LoRA/QLoRA采用低秩适配（QLoRA为量化低秩适配），参考显示其能以显著更低计算成本取得与SFT相当的性能；Super采用稀疏PEFT，先通过校准得到Wanda式激活加权幅度分数，再固定一个小型可训练支持集来选择适配位置。我无法确认Supra的具体适配策略，因为所给信息未描述Supra。"
>  },
>  {
>   "jid": "J092",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "candidate_answer": "可确认 SFA 的实现路径是顺序微调并进行平均，受其他合并方法和 L2 回归启发；HAM 的实现路径是层级适配器合并，面向可扩展的持续学习。关于 HAM 的具体合并算法以及两者在参数合并操作层面的更细致差异，信息不足以完整确认。"
>  },
>  {
>   "jid": "J013",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "candidate_answer": "AttentionGS明确不依赖高质量初始点云，采用随机初始化，并在训练早期用几何注意力恢复全局场景结构、后期用纹理注意力细化细节；关于PointGS，目前信息只说明其面向稀疏视图合成、现有3DGS需要大量校准视图，未说明其在3DGS初始化中如何使用点云，因此无法确认二者在点云使用方式上的具体差异。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J106",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["12个VidLM", "揭示视觉信号未被可靠编码或被先验覆盖的失效"],
    "reason": "两侧定位大致正确，但擅列五类探针名称和应用场景，且漏掉失效机制"
  },
  {
    "jid": "J102",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["四种视觉中心策略及毒性混淆/语义精炼细节"],
    "reason": "上下文信号比较正确，但擅加主要针对MLLM/LLM等未经gold支持的结论"
  },
  {
    "jid": "J072",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确覆盖两者作用环节及差异，无实质矛盾"
  },
  {
    "jid": "J010",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["BalancedSubnet强于比较及具体关联样本类型"],
    "reason": "核心比较对，但擅称保留开放书事实检索和一般逻辑推理，并漏细节"
  },
  {
    "jid": "J045",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["MIRAGE三元组分解与Stable Diffusion侦探叙事", "X从12来源优化多轮转单轮模板及LLM评审"],
    "reason": "机制描述空泛且擅称多智能体团队式，遗漏三元组叙事与模板进化细节"
  },
  {
    "jid": "J099",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "完整准确地说明形式化所处求解与训练监督环节"
  },
  {
    "jid": "J049",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": ["UUE在冻结骨干适配器中存储更新", "限制于保留表示的近零子空间并引向反面参考表示"],
    "reason": "仅答出PerMU，UUE修改目标缺失且明确无法比较"
  },
  {
    "jid": "J107",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["FAEA复用LLM agent迭代推理与特权状态且不需示范/微调", "R&B-EnCoRe将推理作为隐变量并自监督蒸馏"],
    "reason": "两者路径均被错述为可供性先验与检索/行为条件化，与gold不符"
  },
  {
    "jid": "J039",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": ["PrediT动态步调制及抑制误差累积"],
    "reason": "主要环节差异对，但擅称高动态区域校正并漏动态步调制与误差抑制"
  },
  {
    "jid": "J024",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": ["Supra将稀疏更新与LoRA结合并在匹配预算下使用"],
    "reason": "覆盖LoRA与Super，遗漏Supra混合策略并明言无法确认"
  },
  {
    "jid": "J092",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": true,
    "missing_key_points": ["SFA训练中合并当前模型与早期检查点且不需旧数据/多份参数", "HAM训练低秩适配器与重要性标量并按相似度分组剪枝缩放合并"],
    "reason": "表述笼统并擅提L2回归启发，遗漏两者关键合并机制"
  },
  {
    "jid": "J013",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": true,
    "missing_key_points": ["PointGS用立体基础模型估计位姿并重建稠密点云初始化高斯"],
    "reason": "仅覆盖AttentionGS且擅加早期/后期纹理注意力，PointGS缺失"
  }
]
