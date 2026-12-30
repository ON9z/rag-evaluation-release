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
>   "jid": "J118",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "candidate_answer": "SFA更偏向用稀疏Fisher/参数重要性近似来决定哪些更新可融合，属于软重要性加权的参数合并；HAM更偏向用硬掩码或硬分配把任务关键参数与可共享参数隔离开后再合并。关键差异是前者靠重要性加权的稀疏合并，后者靠硬掩码隔离来减少任务间干扰。"
>  },
>  {
>   "jid": "J091",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "candidate_answer": "PerMU 在输出概率分布层面模拟对抗性遗忘样本，集中消除事实相关 token，并集体降低所有答案关联 token 的概率，定位为隐式知识遗忘；基于损失曲率分解的权重编辑则在权重层面按高到低曲率区分记忆结构，能更有效抑制大量未目标记忆数据的背诵，但会持续负面影响事实检索和算术等下游能力，同时保留开卷事实检索和一般逻辑推理。关键差异是：前者侧重事实相关答案分布的概率消减，后者通过曲率权重编辑广泛影响未目标记忆背诵并波及专门化下游能力。"
>  },
>  {
>   "jid": "J016",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "candidate_answer": "LoRA采用低秩适配，QLoRA进一步结合低比特量化与LoRA实现更省内存的微调；Super则采用稀疏参数高效微调，先用基于校准过程的Wanda式激活加权幅值分数固定一个小型可训练支撑集；Supra是混合适配器，把这种稀疏更新与LoRA结合，并通过预算切分规则保持匹配的可训练参数预算。"
>  },
>  {
>   "jid": "J059",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "candidate_answer": "训练无关的不确定性引导发生在推理/解码或帧、token 聚合阶段，不改变视觉编码器，用不确定性来选择或加权信息；堆叠时间注意力位于视觉编码器内部，是训练得到的结构，在编码阶段直接融合跨帧时序特征。关键差异是后处理式、免训练引导与编码器内可学习时序建模。"
>  },
>  {
>   "jid": "J020",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "candidate_answer": "训练无关不确定性引导是一种推理时方法框架，利用 MLLM 的内在不确定性对候选视觉输入评分，让模型自主聚焦更有信息的数据，应用于视觉搜索、长视频理解和时间定位以提升现成模型表现；REVEAL 是压力测试与诊断性探针套件，包含相机运动敏感性、跨帧整合、视频谄媚、语言捷径和时间预期偏差五个受控探针，用于评估视频语言模型是否保持视觉证据和跨帧推理。关键差异是：前者是提升复杂视觉任务表现的训练无关引导方法，后者是揭示视频语言模型脆弱性的评估诊断工具。"
>  },
>  {
>   "jid": "J073",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "candidate_answer": "DyDiT针对静态推理在部分扩散时间步和空间区域产生的冗余，动态调整时间步和空间位置的计算，以减少不必要的token/空间计算；PrediT是训练无关的线性多步特征预测/跳过方法，针对迭代去噪中的特征缓存与复用，通过预测模型输出沿扩散轨迹的平滑演变来跳过部分步骤，避免多步复用造成潜在漂移和视觉退化。关键差异：DyDiT在时间步与空间区域上动态分配计算，PrediT在去噪迭代步骤上用特征预测跳步省算。"
>  },
>  {
>   "jid": "J075",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "candidate_answer": "X-Teaming Evolutionary M2S用语言模型引导的进化自动发现并优化多轮转单轮越狱模板；MIRAGE把有害查询分解为环境、角色和动作三元组，借助Stable Diffusion构造图像与文本的多轮侦探叙事，以角色沉浸和结构化上下文线索诱导多模态大模型违规。"
>  },
>  {
>   "jid": "J083",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "candidate_answer": "LLM-as-formalizer把形式化放在求解前端：LLM不直接给出答案，而是生成形式程序，再交由外部求解器导出解；LogicReward把形式化和定理证明验证放在训练与奖励环节，用定理证明器对推理步骤施加步骤级逻辑正确性监督，并用带软统一的自动形式化提高形式化质量。"
>  },
>  {
>   "jid": "J101",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "candidate_answer": "AttentionGS不依赖高质量初始点云，采用随机初始化直接进行3D重建，并通过几何/纹理注意力逐步恢复结构与细节；PointGS在3DGS初始化中如何使用点云，我无法确认。"
>  },
>  {
>   "jid": "J109",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "candidate_answer": "FAEA无需任务特定演示或微调，直接把通用LLM智能体框架用于具身操作，依靠迭代推理做任务级规划，并可在仿真中自主探索生成成功轨迹用于数据增强；R&B-EnCoRe则把推理视为潜变量，通过重要度加权变分推断和自监督细化，从互联网规模知识自举、生成并蒸馏动作预测性具身推理数据，无需外部奖励或人工标注。"
>  },
>  {
>   "jid": "J117",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "candidate_answer": "PerMU修改的是输出logit分布中与事实相关的token，集体降低所有答案关联token的概率；UUE修改的是冻结主干上的可拆卸适配器更新，将其限制在保留数据表示的近零子空间，并把遗忘集表示推向对跖点。"
>  },
>  {
>   "jid": "J033",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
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
      "SFA合并当前模型与更早检查点，且不存旧任务数据或多份参数",
      "HAM训练低秩适配器与重要性标量，按适配器相似度动态分组并剪枝、缩放、合并"
    ],
    "reason": "两者机制均被错述为重要性加权或硬掩码合并，与gold核心路径不符"
  },
  {
    "jid": "J091",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PerMU覆盖改写、替换主体、单跳推理、关系反转等关联样本",
      "曲率编辑相较BalancedSubnet的效果及未目标记忆范围"
    ],
    "reason": "两侧主要方向正确，但漏PerMU更广关联样本范围等重要限定"
  },
  {
    "jid": "J016",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分低秩适配与按剪枝显著性选择稀疏支持、并可与LoRA混合的路径"
  },
  {
    "jid": "J059",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确指出推理时输入选择引导与视觉编码器内时序建模属于不同环节"
  },
  {
    "jid": "J020",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分免训练不确定性引导方法与REVEAL诊断基准的定位差异"
  },
  {
    "jid": "J073",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分DyDiT按时间步和空间动态分配计算与PrediT预测跳步加速"
  },
  {
    "jid": "J075",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "正确概括MIRAGE三元组叙事构陷与X-Teaming进化搜索优化模板两种机制"
  },
  {
    "jid": "J083",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分形式化位于求解前端与定理证明位于训练奖励环节的定位"
  },
  {
    "jid": "J101",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": true,
    "missing_key_points": [
      "PointGS用立体基础模型估计准确相机位姿并重建稠密点云初始化高斯"
    ],
    "reason": "对PointGS明确拒答，未形成两侧比较，且注意力类型表述不符"
  },
  {
    "jid": "J109",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "FAEA依赖特权环境状态完成具身操作",
      "R&B-EnCoRe不需要外部验证器"
    ],
    "reason": "两侧规划与隐变量自监督路径正确，但漏特权状态和无需验证器等关键限定"
  },
  {
    "jid": "J117",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对应PerMU改logit答案token与UUE改冻结骨干可拆卸适配器及近零子空间"
  },
  {
    "jid": "J033",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分VisCo视觉中心上下文与辅助图像和Response Attack历史回复信号"
  }
]
