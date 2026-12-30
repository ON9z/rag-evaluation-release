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
  "jid": "J049",
  "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
  "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
  "candidate_answer": "无材料回答：PerMU更偏向局部移除特定待遗忘知识或记忆对应的参数/表示，尽量保留其余能力；基于损失曲率分解的权重编辑则按曲率识别的记忆相关方向在更全局的参数空间中压低权重分量。关键差异是“特定知识/样本局部编辑”与“曲率方向上的全局权重编辑”。"
 },
 {
  "jid": "J050",
  "question": "PerMU与UUE在大语言模型知识遗忘中修改的目标对象有何不同？",
  "gold_answer": "PerMU采用概率扰动式遗忘，模拟对抗性遗忘样本以从logit分布中消除与事实相关的token，并共同降低所有答案相关token的概率；UUE把遗忘更新存入冻结骨干上的可拆卸适配器，并将更新限制在保留数据表示的近零子空间，同时把遗忘集表示引向反面参考表示。",
  "candidate_answer": "无材料回答：PerMU主要针对与待遗忘知识/样本相关的内部参数或表示做定向修改；UUE更偏向在嵌入/输出表示层面施加遗忘更新。关键差异是前者偏参数/表示局部编辑，后者偏表示—输出层面的定向调整。"
 },
 {
  "jid": "J051",
  "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
  "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
  "candidate_answer": "LLM-as-formalizer让LLM不直接给出解，而是生成形式化程序，再由外部求解器据此导出解，形式化位于求解前的前端；LogicReward则把定理证明器用于训练中的逐步骤逻辑正确性约束，以奖励方式引导模型，并用带软统一的自动形式化降低自然语言歧义、提高形式化质量以更有效调用定理证明器。关键差异是前者以形式化程序连接外部求解器，后者把形式化/定理证明作为训练期步骤级奖励监督。"
 },
 {
  "jid": "J052",
  "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
  "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
  "candidate_answer": "HAM 为每个任务训练低秩适配器和重要性标量，按适配器相似性动态分组任务，并在组内剪枝、缩放和合并适配器，通过层级合并实现相关任务间的迁移。采用闭式漂移补偿的单适配器方案则认为持续学习中的大量遗忘源自分类器过时而非表示质量下降，因此不再维护多适配器层次，而是在单一持续学习适配器上用闭式漂移补偿和特征蒸馏修正分类器过时。"
 },
 {
  "jid": "J053",
  "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
  "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
  "candidate_answer": "无材料回答：LLM-as-formalizer把形式化放在流程前端，先把自然语言问题转成形式规范，再交由求解/验证；LogicReward把形式验证放在训练或评估的奖励环节，用逻辑验证结果作为反馈信号。前者是前置形式化，后者是后端验证奖励。"
 },
 {
  "jid": "J054",
  "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
  "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
  "candidate_answer": "AttentionGS针对点云初始化不可靠，采用结构注意力实现初始化无关的3D高斯泼溅，并用不透明度加权梯度指导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild针对稀疏无约束图像，采用扩散模型的参考引导视图细化（结合瞬态掩码和参考图）以及伪视图生成和稀疏感知高斯复制来补足稀疏区域、减轻伪影。"
 },
 {
  "jid": "J055",
  "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
  "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
  "candidate_answer": "SGTM 是梯度路由的改进变体，通过零掩码选定梯度，使目标领域样本只更新其专用参数，从而隔离后移除目标知识，并关注对标签噪声的鲁棒性。RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖变为线性不可解码，从而在目标事实关联上实现近零保留；其梯度操作方式是反转深层梯度，而不是 SGTM 式的选择性梯度掩码和专用参数隔离。"
 },
 {
  "jid": "J056",
  "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
  "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
  "candidate_answer": "MIRAGE 面向多模态大模型，核心是叙事驱动与角色沉浸：把有毒查询分解为环境、角色、动作三元组，并用 Stable Diffusion 构造多轮图像—文本侦探叙事，逐步引导模型。X-Teaming Evolutionary M2S 核心是自动化进化搜索：用语言模型引导进化，发现并优化把多轮红队过程压缩为单个结构化提示的 M2S 越狱模板。前者是视觉叙事/角色沉浸式多模态构造，后者是模板的进化式自动发现与优化。"
 },
 {
  "jid": "J057",
  "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
  "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
  "candidate_answer": "Response Attack 利用上下文启动效应，用辅助 LLM 对原始恶意查询的改写版本生成一个轻度有害回复，再借助该先前回复影响后续回答，从而诱导策略违规内容。HILL 则把恶意意图隐藏在类似学习问题的查询中，采用确定性的、模型无关的再框架化方法，由关键概念、探索性转换、细节导向询问以及可选假设性组件组织输入。"
 },
 {
  "jid": "J058",
  "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
  "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
  "candidate_answer": "FAEA把LLM智能体框架不经修改地直接用于具身操作，依靠类似代码调试的迭代推理，并在可访问特权环境状态的条件下形成操作策略，实现无示范控制；R&B-EnCoRe则把推理视为重要性加权变分推断中的潜变量，通过自监督精炼从互联网规模知识中自举具身推理策略，并在无外部奖励下生成和蒸馏具身策略数据集。即前者是直接使用LLM智能体推理控制，后者是自监督推理策略自举与数据集蒸馏。"
 },
 {
  "jid": "J059",
  "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
  "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
  "candidate_answer": "VisCo 利用视觉中心的多模态上下文，构造含辅助图像的视觉化对话情境，并配合毒性混淆和语义精炼诱导黑盒 MLLM；Response Attack 则利用对话中的“上一响应”作为上下文启动信号，用辅助 LLM 对改写后的恶意查询生成轻度有害回答并放入对话，以引导后续输出。"
 },
 {
  "jid": "J060",
  "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
  "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
  "candidate_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基级和序列级图描述符，训练由序列直接预测残基接触图拓扑的集合平均统计，侧重为 intrinsically disordered proteins 建立模拟信息驱动的替代预测目标。层级几何深度学习则通过聚合局部信息降低大图的显存和运行开销，同时不牺牲原子细节，侧重对蛋白质分子动力学模拟进行可扩展分析并处理长程相互作用的消息传递困难。"
 }
]
