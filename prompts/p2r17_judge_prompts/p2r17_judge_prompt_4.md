你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索材料）。下面每条给出一条 question、gold_answer（参考答案）与 candidate_answer（待判答案）。请只依据 question、gold_answer、candidate_answer 判分，不要脑补外部知识。
判分标准（三档）：
- score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价，且没有实质性编造或与 gold 矛盾；
- score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，但没有实质性矛盾/编造；
- score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold 矛盾、编造 gold 没有的事实/数字/名称、无关、明确拒答或空白。
请给字段：
- both_sides (bool)：是否同时实质覆盖两侧；
- difference_correct (bool)：关键差异/比较关系是否正确；
- hallucinated_or_unsupported (bool)：是否含 gold 与 question 不支持的实质性事实/数字/名称；
- missing_key_points (list of strings，可为空)；
- reason (<=60字)。
只输出一个 JSON 数组，每项恰好 7 键：{"jid":"J001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待判条目：
[
 {
  "jid": "J037",
  "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
  "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
  "candidate_answer": "无材料回答：HAM更偏把任务知识组织成可分离的模块或由超网络生成的任务专用适配器，形成模块化记忆并按任务调用；采用closed-form drift compensation的单适配器方案把所有任务压入同一共享适配器，再用闭式漂移补偿修正共享参数偏移。"
 },
 {
  "jid": "J038",
  "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
  "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
  "candidate_answer": "PS-LoRA通过在对齐的优化子空间内对齐更新来处理与历史权重轨迹的冲突，旨在解决新任务梯度与历史权重轨迹方向相反造成的遗忘；CoPre-MoE先为每个新任务学习任务特定MoE，再按功能重叠把重叠专家选择性整合进固定容量通用专家池，并将剩余任务特定专家分解为共享投影基和紧凑任务特定核心。前者侧重子空间更新对齐以稳定历史参数，后者侧重共享-私有专家结构的合并与分解来整合历史参数。"
 },
 {
  "jid": "J039",
  "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
  "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
  "candidate_answer": "DyDiT 针对静态推理范式在特定扩散时间步和空间区域产生的冗余计算，采用动态扩散 Transformer 架构降低开销；PrediT 是训练无关的加速框架，在去噪轨迹中把特征预测视为线性多步问题，依据历史信息预测未来模型输出，并用高动态区域的校正器防止误差累积，从而跳过或减少重复计算。关键差异是 DyDiT 动态化时间步/空间区域计算，PrediT 通过跨步特征预测来跳过计算。"
 },
 {
  "jid": "J040",
  "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
  "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
  "candidate_answer": "FAEA 直接复用未修改的通用 LLM Agent 框架，通过迭代推理和任务级规划完成具身操作，无需任务示范或微调，可选加入一次人工反馈；R&B-EnCoRe 走自监督自举路径，蒸馏对成功控制有预测性的推理，绕过人工标注工程，并将互联网知识落地到物理执行中。"
 },
 {
  "jid": "J041",
  "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
  "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
  "candidate_answer": "HAM 为每个任务训练低秩适配器及重要性标量，按适配器相似度动态分组，并在固定组集合内对适配器进行剪枝、缩放和合并，以层级方式整合相关任务知识；单适配器方案不保留多任务适配器，而以一个持续学习的适配器配合闭式漂移补偿和特征蒸馏来纠正分类器过时问题。前者按任务相似性分组并合并多个适配器，后者依靠单适配器和分类器漂移校正组织任务知识。"
 },
 {
  "jid": "J042",
  "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
  "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
  "candidate_answer": "LLM-as-formalizer 将 LLM 放在求解前端，让模型先把问题形式化为程序，再由外部求解器推导答案，而非让 LLM 端到端求解；LogicReward 则将定理证明器置于训练过程中的逻辑监督/奖励环节，通过自动形式化和步骤级逻辑正确性验证来约束和激励模型推理。"
 },
 {
  "jid": "J043",
  "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
  "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
  "candidate_answer": "LoRA/QLoRA 采用低秩适配：LoRA 训练低秩矩阵，QLoRA 将低比特量化与 LoRA 结合以降低内存。Super/Supra 采用稀疏与低秩混合：Super 从激活感知剪枝转向稀疏微调，Supra 将稀疏更新与 LoRA 结合，并通过预算分配规则保持匹配的可训练参数预算。前者以低秩（及量化）适配为主，后者将激活感知剪枝得到的稀疏更新与 LoRA 混合。"
 },
 {
  "jid": "J044",
  "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
  "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
  "candidate_answer": "无材料回答：SGTM更偏向筛选、掩蔽或重加权与遗忘目标相关的敏感梯度来削弱知识；RLCP更偏向带约束的低秩/正则化梯度投影，使更新处于较少破坏保留知识的子空间。具体梯度算子差异不足以确认。"
 },
 {
  "jid": "J045",
  "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
  "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
  "candidate_answer": "PerMU 主要作用于答案相关 token 的 logit 概率，目标是泛化地遗忘目标数据及其改写、替换、推理和关系反转等隐式关联知识；基于损失曲率分解的权重编辑则通过高低曲率权重分量抑制未定向记忆数据的复述，范围更偏向记忆复述本身，且会持续负面影响事实检索和算术等依赖特定权重方向的任务，同时保留开放书本式检索与一般逻辑推理。"
 },
 {
  "jid": "J046",
  "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
  "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
  "candidate_answer": "LLM-as-formalizer 把形式化置于问题求解前端：由 LLM 生成形式程序，再由外部求解器求答案，而不是让 LLM 端到端直接给出解；LogicReward 把形式验证置于训练奖励环节：用定理证明器强制执行逐步逻辑正确性，并以软统一的自形式化来减少歧义、提高形式化质量，从而为中间推理步骤提供奖励。关键差异是前者在求解时以形式程序替代端到端作答，后者在训练时以逐步形式验证作为奖励信号。"
 },
 {
  "jid": "J047",
  "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
  "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
  "candidate_answer": "训练无关不确定性引导作用于 MLLM 的推理/输入选择环节：无需微调，用响应不确定性给候选视觉输入打分，使模型聚焦信息量最大的数据。堆叠时间注意力作用于视觉编码器内部：在视觉 token 送入 LLM 前加入时间注意力模块，增强帧间关系与动作进程建模。前者是训练无关的推理时引导，后者是编码器架构内的时序建模增强。"
 },
 {
  "jid": "J048",
  "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
  "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
  "candidate_answer": "无材料回答：SEMPO的energy-aware spectral decomposition是模型内表示/建模模块，按频谱能量把时间序列分解为不同成分供预测器使用；spectral predictability Ω是衡量序列频谱可预测性的指标/特性，用于判断或加权预测难度，而不是直接分解输入。"
 }
]
