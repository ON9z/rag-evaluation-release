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
>   "jid": "J087",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "candidate_answer": "SFA采用顺序微调加模型/参数平均，受模型合并和L2回归启发，强调低计算开销；HAM从名称和定位上是分层适配器合并。参考信息未给出HAM的具体合并步骤，因此只能确认二者分别为顺序微调平均与分层适配器合并，更细路径无法确认。"
>  },
>  {
>   "jid": "J052",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "candidate_answer": "LLM-as-formalizer把形式化放在求解前端：LLM不直接给出答案，而是生成形式化程序，再由外部求解器据此求解释解；LogicReward则把形式化和形式验证嵌入模型训练/推理监督流程，用定理证明器强制逐步逻辑正确性作为奖励信号，并通过带软统一的自动形式化减少自然语言歧义、提高形式化质量以支持定理证明器使用。"
>  },
>  {
>   "jid": "J058",
>   "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
>   "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
>   "candidate_answer": "FAEA把现成LLM agent框架直接用于具身操作，通过迭代推理形成操作策略，并在可访问特权环境状态时进行评估；R&B-EnCoRe把推理视为重要性加权变分推断中的隐变量，利用互联网规模知识进行自监督精炼，生成并蒸馏具身策略的推理训练数据，且无需外部奖励。"
>  },
>  {
>   "jid": "J090",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "candidate_answer": "LoRA 采用低秩适配，QLoRA 在此基础上结合低比特量化，面向内存友好的大模型微调；Super 是稀疏参数高效微调，通过校准阶段得到的激活加权幅度分数固定一个小型可训练支撑，Supra 则把这种稀疏更新与 LoRA 混合，并用预算拆分规则保持匹配的可训练参数预算。关键差异是：LoRA/QLoRA 以低秩适配和量化低秩适配为核心，Super/Supra 以激活重要性选出的稀疏支撑及其与 LoRA 的混合适配为核心。"
>  },
>  {
>   "jid": "J089",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "candidate_answer": "MIRAGE通过叙事驱动上下文和角色沉浸构造多模态越狱，并把有毒查询分解为环境、角色、行动三元组；X-Teaming Evolutionary M2S则通过语言模型引导的进化自动发现和优化多轮转单轮模板，结合多来源智能采样、LLM作为裁判和成功阈值维持选择压力。前者侧重叙事/角色沉浸的多模态构造，后者侧重M2S模板的自动化进化搜索。"
>  },
>  {
>   "jid": "J110",
>   "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
>   "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
>   "candidate_answer": "PerMU更偏向针对特定知识或样本做局部、定向的参数/表示修改；基于损失曲率分解的权重编辑则从参数重要性出发，在更广的模型权重层面移除遗忘集相关的知识或记忆，同时尽量保留通用能力。关键差异是定向局部编辑与更广范围的曲率指导权重编辑。"
>  },
>  {
>   "jid": "J063",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "candidate_answer": "VisCo利用视觉中心的多模态上下文信号：伪造包含四种视觉聚焦策略的上下文对话，必要时动态生成辅助图像，并以图像驱动的上下文注入构造越狱场景；Response Attack利用对话中的上下文启动信号，即用辅助LLM针对改写后的原始恶意查询生成一个轻度有害的上一轮回答，让该先前回答引导模型后续产生违规内容。"
>  },
>  {
>   "jid": "J003",
>   "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
>   "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
>   "candidate_answer": "PerMU通过概率扰动模拟对抗遗忘样本，从logit分布中消除事实相关token，并集体降低所有答案相关token的概率，目标是遗忘目标数据及隐式关联知识；UUE的具体修改目标对象在现有信息中没有说明，无法确认它与PerMU在目标对象上的具体差异。"
>  },
>  {
>   "jid": "J074",
>   "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
>   "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
>   "candidate_answer": "PointGS主要把点云作为3DGS初始化的几何先验，用点云位置/结构生成或约束初始高斯；AttentionGS则倾向于不依赖显式点云初始化，采用随机初始化和强制不透明度等策略让高斯自行生长。关键差异是点云驱动的初始化与初始化无关策略。"
>  },
>  {
>   "jid": "J084",
>   "question": "训练无关的不确定性引导与视觉编码器中的堆叠时间注意力在MLLM视频任务中的作用环节有何关键差异？",
>   "gold_answer": "训练无关的不确定性引导在推理阶段按响应不确定性给候选视觉输入评分，使现成MLLM自主聚焦更具信息量的视觉数据，无需任务特定微调；视觉编码器中的堆叠时间注意力则在视觉token送入LLM前建模动作进程与帧间关系。前者改变输入选择与引导方式，后者改变视觉编码器的时序表征，因此处于不同作用环节，可形成互补而非同层替代。",
>   "candidate_answer": "训练无关的不确定性引导在推理阶段工作：用MLLM的内在不确定性给候选视觉输入打分，引导模型关注最有信息量的数据，不修改架构也不训练；堆叠时间注意力则直接嵌入视觉编码器，在视觉token送入LLM前建模动作进程与帧间关系，属于架构内的时序表征增强。"
>  },
>  {
>   "jid": "J103",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "candidate_answer": "训练无关不确定性引导定位为模型外部的推理时引导/校准策略，不更新模型参数；REVEAL定位为需要训练或微调的多模态视觉方法，通常通过证据、对齐或验证机制提升任务可靠性。关键差异是前者是免训练插件，后者是训练型方法框架。"
>  },
>  {
>   "jid": "J111",
>   "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
>   "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
>   "candidate_answer": "DyDiT主要针对扩散推理中特定时间步和空间区域的冗余计算，通过动态扩散Transformer降低开销；PrediT是训练无关的加速，沿去噪轨迹用线性多步方法从历史输出预测未来模型输出/特征，并辅以高动态区域校正器，以减少逐步特征计算。"
>  }
> ]

---

## 顾问答复

[
 {"jid":"J087","score":1,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["HAM低秩适配器和重要性标量","按适配器相似度动态分组","组内剪枝、缩放与合并","SFA合并更早检查点且无需旧数据或逐步多份参数"],"reason":"仅概括SFA平均与HAM分层合并，遗漏HAM动态归并核心；无实质矛盾。"},
 {"jid":"J052","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确说明前者在求解前端生成形式程序交外部求解器，后者用于训练监督并提供逐步逻辑奖励。"},
 {"jid":"J058","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"覆盖FAEA直接复用LLM agent及R&B以隐变量变分推断自监督蒸馏推理数据的路径差异。"},
 {"jid":"J090","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确区分低秩适配与激活显著性稀疏支持，并说明Supra与LoRA混合及预算匹配。"},
 {"jid":"J089","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确区分MIRAGE三元组叙事多模态构造与X-Teaming的进化式M2S模板搜索。"},
 {"jid":"J110","score":0,"both_sides":true,"difference_correct":false,"hallucinated_or_unsupported":true,"refusal_or_empty":false,"missing_key_points":["PerMU覆盖改写、主体替换、单跳推理和关系反转等关联知识","曲率权重编辑主要抑制未目标化已记忆复述并损害检索和算术任务"],"reason":"将二者遗忘范围颠倒：PerMU被写成局部定向，曲率编辑反被写成更广且保留通用能力。"},
 {"jid":"J063","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确指出VisCo的视觉中心上下文与辅助图像，以及Response Attack的前一轮回复启动信号。"},
 {"jid":"J003","score":1,"both_sides":false,"difference_correct":false,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["UUE把遗忘更新存入冻结主干上的可拆卸适配器","将更新限制在保留数据表示的近零子空间并引向反面参考表示"],"reason":"只说明PerMU目标，UUE目标对象完全未覆盖，故差异无法成立。"},
 {"jid":"J074","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确区分PointGS用点云初始化高斯与AttentionGS不依赖显式点云、采用随机初始化。"},
 {"jid":"J084","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确区分推理阶段的输入选择引导与视觉编码器内的时序注意力表征增强。"},
 {"jid":"J103","score":0,"both_sides":true,"difference_correct":false,"hallucinated_or_unsupported":true,"refusal_or_empty":false,"missing_key_points":["REVEAL是诊断型压力测试基准","五类受控探针与12个VidLM失效揭示"],"reason":"将REVEAL误写成需训练或微调的提升方法，与其诊断基准定位矛盾。"},
 {"jid":"J111","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"准确区分DyDiT按时间步和空间区域动态分配计算与PrediT训练无关的多步预测加速。"}
]
