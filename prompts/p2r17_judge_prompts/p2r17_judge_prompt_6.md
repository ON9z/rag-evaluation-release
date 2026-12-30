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
  "jid": "J061",
  "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
  "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
  "candidate_answer": "R2F基于LoRA梯度重建，在代理模型上训练解码器并迁移到目标模型，面向黑盒、无需内部参数和全量重训的参数高效遗忘；VKCR把编辑定位到紧凑的关联条件参数子空间，在指定视觉上下文降低目标支持，并对受影响推理行为做反事实重绑定，偏向有效非敏感替代。"
 },
 {
  "jid": "J062",
  "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
  "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
  "candidate_answer": "无材料回答：MIRAGE偏向通过伪装情境、角色/多步诱导等方式构造越狱攻击；X-Teaming Evolutionary M2S偏向用多智能体进化搜索，把多轮交互中有效的攻击策略迁移并压缩为单轮攻击提示。前者重情境化诱导构造，后者重进化搜索与多轮到单轮迁移。"
 },
 {
  "jid": "J063",
  "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
  "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
  "candidate_answer": "MIRAGE以叙事驱动和角色沉浸构造多模态越狱，将有害查询分解为环境、角色和行动三元组，形成沉浸式多模态场景；X-Teaming Evolutionary M2S则通过语言模型引导的进化自动发现并优化多轮转单轮的越狱模板，结合多来源智能采样和受StrongREJECT启发的LLM评判，并以成功阈值维持选择压力。关键差异是前者组合叙事/角色/视觉情境，后者自动进化M2S结构化模板。"
 },
 {
  "jid": "J064",
  "question": "DyDiT与PrediT在降低扩散Transformer生成开销时针对的计算环节有何关键差异？",
  "gold_answer": "DyDiT沿时间步和空间维度动态调整计算，分别用时间步动态宽度改变模型宽度、用空间动态token避免不必要空间位置上的冗余计算；PrediT是训练无关的加速框架，把特征预测表述为线性多步问题，从历史信息预测未来模型输出，并用校正器和动态步调制抑制误差累积。前者改造DiT自身的动态计算分配，后者预测后续输出以减少迭代去噪开销。",
  "candidate_answer": "DyDiT 针对静态推理在部分扩散时间步和空间区域产生的冗余，动态削减不必要的时间步/空间 token 计算；PrediT 则针对迭代去噪中的多步特征计算，利用扩散轨迹的平滑性进行多步特征预测与跳过，以缓解特征重复使用造成的漂移和退化。"
 },
 {
  "jid": "J065",
  "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
  "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
  "candidate_answer": "Seed-Prover 是引理式整证明推理模型，会依据 Lean 反馈、已证引理和自总结迭代改进证明，并设计三种测试时推理策略以支持深度与广度推理；EconProver 以更经济的测试时缩放为目标，指出现有反思式 CoT 和增加采样次数成本高，且只控制采样次数会忽略采样成本差异。给定材料未说明 EconProver 的具体测试时推理策略，故无法完整确认两者策略设计细节。"
 },
 {
  "jid": "J066",
  "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
  "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
  "candidate_answer": "DSVD 是解码阶段的实时自验证与纠错框架：通过并行自验证持续评估质量，并用动态回滚定向恢复错误；HaluNet 则是轻量幻觉风险估计器，利用单次生成中的 token 似然、预测熵和隐藏状态等内部信号评估风险。前者侧重解码时的验证—回滚纠错闭环，后者侧重基于单次生成内部信号的风险估计。"
 },
 {
  "jid": "J067",
  "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
  "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
  "candidate_answer": "AttentionGS 通过结构注意力消除对高质量初始点云的依赖，可从随机初始化直接重建：早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化。给定材料对 Sparse-View 3D Gaussian Splatting in the Wild 仅提供标题，未给出其方法内容，因此不足以确认其核心机制及二者具体差异。"
 },
 {
  "jid": "J068",
  "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
  "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
  "candidate_answer": "训练无关不确定性引导是一种提升 MLLM 复杂视觉任务表现的方法框架：无需微调，以模型内在不确定性对候选视觉输入打分并引导聚焦。REVEAL 则是一个诊断性压力测试基准，包含五类受控探针，用于量化视频语言模型何时以及为何未充分利用视觉证据。前者是推理时引导方法，后者是评估诊断工具。"
 },
 {
  "jid": "J069",
  "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
  "gold_answer": "PerMU针对更广的遗忘范围，覆盖目标数据及改写、替换主体、单跳推理、关系反转等逻辑关联样本，并通过概率扰动降低所有答案关联token的概率；基于损失曲率分解的权重编辑则主要抑制对未目标化已记忆数据的复述，效果强于BalancedSubnet，同时会持续负面影响事实检索和算术任务。前者聚焦目标及其隐式关联知识，后者聚焦未被定向指定的记忆内容。",
  "candidate_answer": "给定材料显示，PerMU 通过概率扰动定向消除事实相关和答案相关 token 的 logit 概率，并覆盖目标数据及逻辑关联的隐知识。基于损失曲率分解的权重编辑则按曲率排序进行权重编辑，材料称其能比 BalancedSubnet 更有效地抑制未定向记忆数据的复述，同时保持较低困惑度。前者针对目标及相关答案 token/隐知识，后者对未目标记忆数据的复述进行更广抑制。"
 },
 {
  "jid": "J070",
  "question": "PointGS与AttentionGS在3DGS初始化中对点云的使用方式有何不同？",
  "gold_answer": "PointGS先用立体基础模型估计准确相机位姿并重建稠密点云来初始化高斯；AttentionGS则消除对高质量初始点云或SfM的依赖，以结构注意力和随机初始化直接重建场景。",
  "candidate_answer": "给定材料仅明确 AttentionGS 消除对高质量初始点云的依赖，可从随机初始化直接重建，以避开 SfM 点云不可靠的问题；材料没有说明 PointGS 在 3DGS 初始化中具体如何使用点云，因此给定材料不足以确认二者的完整差异。"
 },
 {
  "jid": "J071",
  "question": "FAEA与R&B-EnCoRe在降低具身控制监督需求上的实现路径有何关键差异？",
  "gold_answer": "FAEA直接不加修改地复用LLM agent框架，以迭代推理和特权环境状态完成具身操作，不依赖任务示范或微调；R&B-EnCoRe把推理视为隐变量，在重要性加权变分推断下自监督生成并蒸馏具身策略的推理训练数据，不需要外部奖励、验证器或人工标注。前者走通用agent的任务级规划路径，后者走VLA中推理的隐变量自监督细化路径。",
  "candidate_answer": "FAEA 将通用 LLM 智能体框架直接用于具身操作，不修改框架，以迭代推理和自主探索产生成功轨迹，从而实现演示无关控制并可用于训练数据增强。R&B-EnCoRe 通过自监督自举，将推理论为隐变量进行重要性加权变分推断，生成并蒸馏面向具身策略的精炼推理训练数据，无需外部奖励或人工标注。前者依靠智能体直接探索/规划降低演示监督，后者依靠自监督推理数据生成与蒸馏降低标注和监督。"
 },
 {
  "jid": "J072",
  "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
  "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
  "candidate_answer": "给定材料对 SEMPO 的频率建模说明是：在预训练数据中不仅建模高能量频率信号，也保留低能量但具信息量的频率信号，并配合提示混合 Transformer 实现参数高效适配；它属于预测模型内部的特征/适配机制。谱可预测性 Ω 是一个简单的信号处理指标，用于系统性区分不同模型族的表现，从而快速选择时间序列预测模型；它是模型选择与可靠性指示工具，不是 SEMPO 式的预测建模组件。"
 }
]
