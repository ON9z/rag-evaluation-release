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
  "jid": "J013",
  "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
  "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
  "candidate_answer": "无材料回答：LoRA/QLoRA是在冻结基座上学习低秩增量旁路，QLoRA还对基座做量化以省显存；Super/Supra是对低秩适配的广义化，采用分组/共享或更丰富的结构化低秩分解来扩展适配表达。前者是标准低秩旁路，后者强调跨层/分组的结构化适配。"
 },
 {
  "jid": "J014",
  "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
  "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
  "candidate_answer": "Recurrent-KIF依据动态估计的参数重要性分布融合新知识与历史知识：内循环快速适应并识别重要参数，外循环通过冗余知识剪枝和关键知识融合管理历史知识；RegCL则是非回放持续学习，将不同域训练的SAM适配模块（如LoRA）进行模型合并，合并过程由权重优化引导，以最小化合并模型与各域特定模型的预测差异。前者依据动态参数重要性和知识剪枝融合，后者依据预测差异优化的权重合并。"
 },
 {
  "jid": "J015",
  "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
  "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
  "candidate_answer": "DyDiT在架构层面按时间步动态调整模型宽度，并按空间位置动态选择token，以避免不必要的空间计算；PrediT则是训练无关的加速框架，利用扩散轨迹上模型输出平滑演化的特点，从历史信息线性多步预测未来模型输出以跳过部分计算，并在高动态区域启用校正器。即前者动态调整宽度/空间token计算，后者预测并复用/跳过轨迹上的模型输出。"
 },
 {
  "jid": "J016",
  "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
  "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
  "candidate_answer": "GeoGraph利用粗粒化分子动力学模拟构造残基级和序列级图描述符，作为信息丰富的学习目标，从序列直接预测残基-残基接触图谱的系综平均统计；Hierarchical geometric deep learning则用图神经网络在空间相邻原子节点间传递消息，对分子动力学进行可扩展分析并减少手工特征工程。前者侧重接触图谱拓扑统计的模拟信息代理预测，后者侧重基于图消息传递的动力学轨迹分析。"
 },
 {
  "jid": "J017",
  "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
  "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
  "candidate_answer": "CoPre-MoE把剩余任务特定专家整合进共享投影基和私有专家池中的紧凑任务特定核心，并冻结历史检索键、对新键施加正交惩罚，推断时动态路由组合两类专家；给定材料对PS-LoRA仅显示其在子空间中对齐更新以缓解持续学习冲突、保持已学表示稳定性，未说明其历史参数整合的具体方式，无法完整比较。"
 },
 {
  "jid": "J018",
  "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
  "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
  "candidate_answer": "无材料回答：FAEA偏向通过少样本/特征—动作对齐或辅助适配来降低对密集控制标签的依赖；R&B-EnCoRe偏向从已有表征中分离冗余与偏差，并借助自监督/重建或表征复用替代部分动作监督。前者重对齐式监督分摊，后者重表征解耦与复用。"
 },
 {
  "jid": "J019",
  "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
  "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
  "candidate_answer": "SGTM 采用选择性梯度零掩码，使目标领域样本只更新其专用参数子集，从而把目标知识局部化到之后可移除的参数中；RLCP 采用双流训练框架，并通过深层梯度反转使特定事实依赖变为线性不可解码，以分离逻辑与事实。前者是梯度掩码隔离目标参数，后者是深层梯度反转破坏事实的可解码性。"
 },
 {
  "jid": "J020",
  "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
  "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
  "candidate_answer": "SEMPO 的 energy-aware spectral decomposition 是预测模型内部模块，用于同时建模高能量频率信号和低能量但仍具信息量的频率信号，以提升预训练数据利用；spectral predictability Ω 是独立于具体模型的信号处理指标，用于作为快速可靠性指示、分层比较模型家族表现并辅助模型选择。前者服务于特征分解与预测建模，后者服务于模型选择与可靠性评估。"
 },
 {
  "jid": "J021",
  "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
  "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
  "candidate_answer": "LLM-as-formalizer 把 LLM 放在求解流程前端：不让 LLM 直接给出答案，而让其生成形式程序，再由外部求解器导出解。LogicReward 把形式验证/定理证明放在训练反馈环节：用定理证明器提供步骤级逻辑正确性奖励，并借助自动形式化减少自然语言歧义。前者是生成形式程序后交外部求解器，后者是用形式证明为训练提供步骤级监督。"
 },
 {
  "jid": "J022",
  "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
  "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
  "candidate_answer": "AttentionGS 明确去除对高质量 SfM 初始点云的依赖，可从随机初始化直接重建，并用结构注意力恢复场景结构；给定材料未说明 PointGS 在 3DGS 初始化中如何使用点云，因此无法确认两者在该环节的具体差异。"
 },
 {
  "jid": "J023",
  "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
  "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
  "candidate_answer": "DSVD的核心机制是在解码阶段进行动态自验证与实时纠正，以提升生成忠实性；HaluNet则是一次生成内部信号的轻量幻觉风险估计器，联合建模token似然、预测熵和隐藏状态等内部信号来估计风险，而不是以解码中的自验证纠正为核心。"
 },
 {
  "jid": "J024",
  "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
  "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
  "candidate_answer": "SGTM通过选择性梯度零掩码，使目标域样本只更新其专用参数子集，把目标知识局部化后移除，属于预训练期梯度路由式方法；RLCP采用双流训练并在深层做梯度反转，使特定事实依赖线性不可解码，从而解耦或移除事实知识。"
 }
]
