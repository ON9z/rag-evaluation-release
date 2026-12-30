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
>   "jid": "J038",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "candidate_answer": "PerMU针对逻辑分布中的事实相关token及所有答案关联token，通过模拟对抗性遗忘样本来消除或降低它们的概率；UUE所修改的具体目标对象，我无法确认。"
>  },
>  {
>   "jid": "J028",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "candidate_answer": "训练无关的不确定性引导在输入/推理引导环节按响应不确定性给候选视觉输入打分，使现成MLLM自主关注信息量最大的数据；视觉编码器中的堆叠时间注意力则是在视觉编码器内部加入时间注意力模块，在视觉token送入LLM前建模动作进程和帧间关系。"
>  },
>  {
>   "jid": "J012",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "candidate_answer": "PerMU通过概率扰动消除与事实相关的token并降低所有答案相关token的概率，覆盖显式目标数据遗忘与隐式知识遗忘；基于损失曲率分解的权重编辑按曲率排序编辑权重，侧重抑制未指定记忆数据的背诵并保持更低困惑度。参考信息未表明后者也覆盖隐式知识遗忘。"
>  },
>  {
>   "jid": "J040",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "candidate_answer": "DyDiT侧重在单个去噪步内部按时间步和空间 token 动态调整宽度/ token 数，跳过冗余的Transformer计算；PrediT侧重利用预测和复用跨去噪步的特征或计算，减少重复执行。关键差异是步内动态稀疏分配与跨步预测/复用。"
>  },
>  {
>   "jid": "J005",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "candidate_answer": "LoRA/QLoRA是在冻结基座（QLoRA还会量化基座）旁增加并训练低秩增量矩阵，把可训练容量限制在低秩旁路中；Super/Supra的具体实现我不完全确定，但它们不是这种标准低秩旁路，更强调对基座中特定模块或参数的选择性/结构化适配。关键差异在于是否采用冻结基座加低秩适配器。"
>  },
>  {
>   "jid": "J061",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "candidate_answer": "AttentionGS明确不依赖高质量初始点云，可从随机初始化直接重建，并借助几何注意力、纹理注意力和不透明度加权梯度完成优化；提供的信息只给出PointGS的标题/主题是点注意力感知的稀疏视图合成，未说明它在3DGS初始化中具体如何使用点云，因此我无法确认二者在该点上的完整差异。"
>  },
>  {
>   "jid": "J037",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "candidate_answer": "LLM-as-formalizer 把形式化放在求解流程前段：LLM 不直接给出答案，而是生成形式程序，再由外部求解器推导解决方案；LogicReward 把形式验证放在训练与奖励环节：用定理证明器执行步骤级逻辑正确性检查来指导模型训练，并借助带软统一的自动形式化减少自然语言歧义、提高形式化质量。关键差异是：前者是推理求解前的程序形式化，后者是训练过程中的步骤级形式验证与奖励监督。"
>  },
>  {
>   "jid": "J011",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "candidate_answer": "SFA在训练过程中将当前训练模型与更早检查点做模型平均合并，不需要存储过去数据或为每个梯度步保存多份参数；HAM则为每个任务训练低秩适配器和重要性标量，按适配器相似性动态分组，并在组内对适配器进行剪枝、缩放和合并，以分层整合任务适配器并促进相关任务迁移。"
>  },
>  {
>   "jid": "J056",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "candidate_answer": "MIRAGE是多模态沉浸式越狱框架，核心是利用叙事驱动上下文和角色沉浸，将有害查询分解为环境、角色、动作三元组并构造多模态场景；X-Teaming Evolutionary M2S则通过语言模型引导的进化自动发现和优化多轮转单轮（M2S）越狱模板，使用多来源智能采样、受StrongREJECT启发的LLM评判和成功阈值选择压力进行结构层面的搜索。"
>  },
>  {
>   "jid": "J032",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "candidate_answer": "FAEA直接把通用LLM智能体框架用于具身操作，通过迭代推理规划操作策略，不需要任务演示或微调，可选一轮人类反馈优化；R&B-EnCoRe通过自监督自举，蒸馏对成功控制有预测性的推理，绕过人工标注工程，并把互联网规模知识落到物理执行中。关键差异：FAEA靠复用现成LLM智能体框架的迭代推理实现无演示控制，R&B-EnCoRe靠自监督蒸馏动作预测性推理来降低监督需求。"
>  },
>  {
>   "jid": "J019",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "candidate_answer": "训练无关不确定性引导是一种无需微调的方法框架，把多模态大模型的内在不确定性作为处理复杂视觉任务的主动引导信号；REVEAL是诊断性压力测试基准，用五类受控探针评估视频语言模型何时及为何未充分利用视觉证据，不提供训练或引导方法。"
>  },
>  {
>   "jid": "J105",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "candidate_answer": "VisCo利用视觉中心的情境信号：构造视觉化对话，按四种视觉策略在需要时生成辅助图像，并进行毒性混淆与语义精炼；Response Attack利用对话上下文启动信号，以前一轮由辅助LLM针对改写恶意查询生成的中度有害响应来影响后续行为。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J038",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "UUE将遗忘更新存入冻结骨干上的可拆卸适配器",
      "UUE把更新限制在保留数据表示的近零子空间，并将遗忘集表示引向反面参考表示"
    ],
    "reason": "仅覆盖PerMU，未回答UUE修改目标，无法形成比较"
  },
  {
    "jid": "J028",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧作用环节及核心差异均准确"
  },
  {
    "jid": "J012",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PerMU覆盖改写、替换主体、单跳推理、关系反转等逻辑关联样本",
      "权重编辑会持续负面影响事实检索与算术任务，且效果强于BalancedSubnet"
    ],
    "reason": "主体比较接近，但加入gold未支持的更低困惑度结论"
  },
  {
    "jid": "J040",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "步内动态分配与跨步预测复用的关键差异正确"
  },
  {
    "jid": "J005",
    "score": 1,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "Super用校准的Wanda式激活加权幅度分数固定小可训练支持集",
      "Supra把稀疏更新与LoRA结合并在匹配参数预算下使用"
    ],
    "reason": "LoRA侧清楚；Super/Supra仅笼统称选择性适配，关键机制缺失"
  },
  {
    "jid": "J061",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云初始化高斯"
    ],
    "reason": "未说明PointGS点云用法，且加入gold未支持的注意力与梯度细节"
  },
  {
    "jid": "J037",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分求解前形式程序与训练阶段步骤级验证监督"
  },
  {
    "jid": "J011",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "历史检查点合并与任务适配器动态归并两侧均准确"
  },
  {
    "jid": "J056",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "MIRAGE借助Stable Diffusion构造多轮图像文本侦探叙事",
      "X-Teaming从12个来源智能采样并由LLM-as-judge记录筛选过程"
    ],
    "reason": "主机制正确，但加入gold未支持的StrongREJECT与成功阈值等说法"
  },
  {
    "jid": "J032",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "FAEA依靠特权环境状态完成具身操作",
      "R&B-EnCoRe将推理视为隐变量并进行重要性加权变分推断"
    ],
    "reason": "主差异正确，但加入一轮人类反馈与互联网规模知识等未支持事实"
  },
  {
    "jid": "J019",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分不确定性引导方法与诊断型压力测试基准"
  },
  {
    "jid": "J105",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比视觉化语境与历史回复作为关键上下文信号"
  }
]
