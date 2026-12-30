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
>   "jid": "J113",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "candidate_answer": "SEMPO的能量感知谱分解模块用于预训练数据建模，既建模高能量频率信号，也保留低能量但有信息的频率信号；spectral predictability Ω是信号处理指标，用于系统性区分不同模型家族的表现，作为快速可靠性指示来辅助时间序列预测模型选择。"
>  },
>  {
>   "jid": "J068",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "candidate_answer": "层级几何深度学习侧重分子动力学轨迹分析：通过局部信息聚合或层次化消息传递降低大图的内存与运行开销，同时保留原子细节；GeoGraph 侧重内在无序蛋白的构象集合，用粗粒度分子动力学模拟构建残基级和序列级图描述符，训练从序列预测残基-残基接触图拓扑集合平均统计的替代模型。前者强调可扩展的动力学原子细节分析，后者强调序列到无序蛋白构象统计的图描述学习。"
>  },
>  {
>   "jid": "J018",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "candidate_answer": "DSVD 侧重解码阶段的实时检测与纠错：采用并行自验证架构持续评估质量，并用动态回滚机制进行定向错误恢复。HaluNet 侧重从单次生成中的内部信号（token 似然、预测熵、隐藏状态）联合学习答案级幻觉风险分数，属于风险建模与排序，而不是解码时的回滚纠错。"
>  },
>  {
>   "jid": "J017",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "candidate_answer": "SGTM 对选定梯度做零掩码，使目标域样本只更新其专用参数，从而在预训练阶段把目标知识/能力局部化后移除，并强调对标签噪声和对抗微调的鲁棒性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，实现再生式遗忘。前者是梯度掩码隔离更新，后者是深层梯度反转解耦事实关联。"
>  },
>  {
>   "jid": "J027",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "candidate_answer": "PS-LoRA主要通过优化子空间中的更新对齐来处理历史参数冲突：针对新任务梯度与历史权重轨迹相对抗的问题，使更新在优化子空间内与历史方向对齐，从而稳定参数、减轻遗忘；CoPre-MoE则先为每个任务学习任务特定MoE，再评估跨任务专家的功能重叠，将重叠专家选择性整合到固定容量通用专家池，并把剩余任务特定专家分解为共享投影基和紧凑任务特定核心。"
>  },
>  {
>   "jid": "J004",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "candidate_answer": "Seed-Prover 的测试时策略偏重多阶段、迭代式证明搜索与修正（如引理分解、候选验证和回溯）以提升证明成功率上限；EconProver 更强调预算感知的经济型推理，按难度或进展自适应分配采样、搜索和验证并尽早停止，核心差异是“能力上限导向”与“计算效率导向”。"
>  },
>  {
>   "jid": "J086",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "candidate_answer": "AttentionGS 旨在消除对高质量初始点云的依赖，从随机初始化出发用结构注意力重建：早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并用不透明度加权梯度引导。Sparse-View 3D Gaussian Splatting in the Wild 则针对稀疏、无约束图像集合，使用带瞬态掩码和参考图像的扩散参考引导视图细化，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。"
>  },
>  {
>   "jid": "J108",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖真实标签（其对照的监督基线由ground-truth labels引导），但提供的信息没有说明其专家分配具体依赖哪种输入信号；RoMA在训练路由时依赖任务嵌入空间：让每个样本的路由权重接近其“成功邻居”的路由权重，即能导致正确答案的样本，并鼓励相似任务共享相似专家选择。"
>  },
>  {
>   "jid": "J082",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "candidate_answer": "Response Attack把经改写的原始恶意查询、由辅助LLM生成的轻度有害回答以及一句简短触发提示组织成对话上下文，借前序回答进行上下文启动；参考信息对HILL只说明其利用LLM的有用性、以简洁提示实施越狱，未给出其攻击输入的构造组织细节，无法确认其核心组织方式及差异。"
>  },
>  {
>   "jid": "J078",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "candidate_answer": "Recurrent-KIF偏向通过循环/递推式的知识整合，把历史知识表征与当前任务反复对齐、融合；RegCL主要依据正则化约束（如参数重要性、蒸馏或输出约束）限制新任务学习对旧知识的偏移，并不显式合并历史知识。"
>  },
>  {
>   "jid": "J066",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "candidate_answer": "HAM倾向于用多个任务相关或分层适配模块来保存和组合任务知识，历史知识分布在适配器及路由/合并结构中；采用closed-form drift compensation的单适配器方案只维护一个共享适配器，并用闭式漂移补偿校正持续学习中的参数/表示漂移，历史知识被压缩在共享参数与补偿项中。"
>  },
>  {
>   "jid": "J097",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "candidate_answer": "R2F 的核心是从 LoRA 重建全模型梯度方向，用梯度方向实现参数高效遗忘，不要求全模型微调或原始训练数据；VKCR 先定位到紧凑的关联条件参数子空间，再降低指定目标在任务输出中的支持，并通过反事实重绑定抑制目标承载或无支持续写、偏向有效非敏感替代。前者依据 LoRA 梯度重建，后者依据视觉—知识关联条件子空间定位与反事实行为编辑。"
>  }
> ]

---

## 顾问答复

[
  {"jid":"J113","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"两侧用途与关键差异覆盖，基本等价，无实质编造。"},
  {"jid":"J068","score":0,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":true,"refusal_or_empty":false,"missing_key_points":[],"reason":"其余描述准确，但“内在无序蛋白”为gold不支持的具体事实，属编造。"},
  {"jid":"J018","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"两种机制及风险估计与解码纠错的差异均准确覆盖。"},
  {"jid":"J017","score":1,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["SGTM改善保留与遗忘权衡","RLCP移除事实后产生推理行为变化"],"reason":"核心机制正确，但遗漏保留/遗忘权衡和推理行为变化，且表述不够精确。"},
  {"jid":"J027","score":1,"both_sides":true,"difference_correct":false,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["PS-LoRA双重正则及幅度偏差约束","基于幅度的顺序适配器合并"],"reason":"PS-LoRA遗漏双重正则幅度约束与幅度合并，仅概括为方向对齐；CoPre正确。"},
  {"jid":"J004","score":1,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["Seed-Prover三种测试时策略及Lean反馈、已证引理和自总结迭代","EconProver动态CoT切换与带可训练前缀的多样并行扩展强化学习"],"reason":"比较方向对，但缺少Seed三种策略和Econ动态CoT/可训练前缀等关键机制。"},
  {"jid":"J086","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"两侧核心机制及差异均准确覆盖，与参考等价。"},
  {"jid":"J108","score":1,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["SMoE-VAE专家识别超越人工类别边界的子类别结构"],"reason":"覆盖无标签与任务嵌入邻居路由，但遗漏超越人工类别边界的子类别识别。"},
  {"jid":"J082","score":1,"both_sides":false,"difference_correct":false,"hallucinated_or_unsupported":false,"refusal_or_empty":true,"missing_key_points":["HILL将恶意查询重构为学习风格问题及关键概念、探索转换、细节询问、假设性组件"],"reason":"Response Attack正确；对HILL称无法确认，未覆盖其学习风格问题构造。"},
  {"jid":"J078","score":0,"both_sides":true,"difference_correct":false,"hallucinated_or_unsupported":true,"refusal_or_empty":false,"missing_key_points":["Recurrent-KIF动态参数重要性分布调整融合与冗余剪枝、关键合并","RegCL合并不同领域SAM适配器并由预测差异最小化权重优化引导"],"reason":"RegCL被说成正则约束且不合并历史知识，与SAM适配器合并及预测差异优化相反。"},
  {"jid":"J066","score":1,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":["HAM每任务低秩适配器、重要性标量、按相似度动态分组及组内剪枝缩放合并","单适配器方案关于分类器过时及隔离适配器仅在任务明显不同时有帮助"],"reason":"多适配器对单适配器的大方向正确，但缺少HAM分组剪枝合并及单适配器分类器漂移限定。"},
  {"jid":"J097","score":0,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":true,"refusal_or_empty":false,"missing_key_points":["R2F多改写提示与梯度解码器及代理到目标模型迁移"],"reason":"核心大致有覆盖，但加入视觉关联等无依据事实，并遗漏梯度解码器与迁移细节。"}
]
