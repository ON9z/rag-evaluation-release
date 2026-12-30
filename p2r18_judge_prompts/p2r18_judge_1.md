你是独立的中文问答判分员（blind：不知道候选答案来自哪个系统或是否有检索信息）。下面每条给出一条 question、gold_answer（参考答案）与 candidate_answer（待判答案）。请只依据 question、gold_answer、candidate_answer 判分，不要脑补外部知识。
判分标准（三档）：
- score=2（correct）：candidate_answer 同时覆盖比较的两侧核心结论与关键差异/关系，与 gold_answer 等价，且没有实质性编造或与 gold 矛盾；
- score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，但没有实质性矛盾/编造；
- score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold 矛盾、编造 gold 没有的事实/数字/名称、无关、明确拒答或空白。
D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold 对照。
请给字段：
- both_sides (bool)：是否同时实质覆盖两侧；
- difference_correct (bool)：关键差异/比较关系是否正确；
- hallucinated_or_unsupported (bool)：是否含 gold 与 question 不支持的实质性事实/数字/名称；
- refusal_or_empty (bool)：是否明确拒答、称无法回答或空白；
- missing_key_points (list of strings，可为空)；
- reason (<=60字)。
只输出一个 JSON 数组，每项恰好 8 键：{"jid":"K001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待判条目：
[
 {
  "jid": "K025",
  "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
  "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
  "candidate_answer": "AttentionGS 旨在去除对高质量 SfM 初始点云的依赖，从随机初始化直接重建：早期用几何注意力恢复全局结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯增密；Sparse-View 3D Gaussian Splatting in the Wild 针对稀疏、无约束且含干扰物的真实场景，使用带瞬态掩码和参考图像的扩散模型进行参考引导视图精化，并通过伪视图生成和稀疏感知高斯复制补充稀疏区域。"
 },
 {
  "jid": "K048",
  "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
  "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
  "candidate_answer": "Response Attack主要利用上下文启动：用辅助LLM对原恶意查询的改写版本生成温和有害响应，将其组织成对话并接一个简短触发提示，借前一轮响应引导目标模型；HILL则把恶意意图隐藏为类似普通教育问题的学习风格查询，采用确定性的模型无关重框架，按关键概念、探索性转换、细节导向询问和可选假设性来组织输入。"
 },
 {
  "jid": "K004",
  "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
  "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
  "candidate_answer": "HAM维护固定数量的组并分层整合新适配器：每个任务训练低秩适配器和重要性标量，再按适配器相似性动态分组，在组内对适配器进行剪枝、缩放和合并，以促进相关任务迁移；采用closed-form drift compensation的单适配器方案不把知识隔离到多个适配器中，而是让一个适配器持续学习，并通过闭式漂移补偿和特征蒸馏纠正分类器过时、保持稳定。"
 },
 {
  "jid": "K033",
  "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
  "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
  "candidate_answer": "Recurrent-KIF依据动态估计的参数重要性分布识别重要参数，并在外循环中通过冗余知识剪枝等方式全局管理新旧知识融合；RegCL则把在不同领域训练得到的SAM适配模块（如LoRA）参数进行模型合并，合并由权重优化引导，以减小预测差异。"
 },
 {
  "jid": "K006",
  "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
  "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
  "candidate_answer": "Seed-Prover 侧重面向深度与广度推理设计三种测试时推理策略，并结合 Lean 反馈、已证明引理和自总结迭代精化整体证明；EconProver 侧重降低测试时扩展的计算开销，采用动态 CoT 切换以减少不必要 token 消耗，并用带可训练前缀的多样化并行扩展强化学习，在受限采样次数下提高通过率。"
 },
 {
  "jid": "K035",
  "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
  "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
  "candidate_answer": "GeoGraph 将粗粒度分子动力学模拟特征化为残基级和序列级图描述符，训练代理模型直接从序列预测残基-残基接触图拓扑的系综平均统计量。Hierarchical geometric deep learning 则通过聚合局部信息降低大图的内存与运行开销且不牺牲原子细节，以可扩展地分析蛋白质等生物分子动力学。"
 },
 {
  "jid": "K021",
  "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
  "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
  "candidate_answer": "DSVD 侧重解码阶段的实时检测与纠错：采用并行自验证架构持续评估质量，并用动态回滚机制进行定向错误恢复。HaluNet 侧重从单次生成中的内部信号（token 似然、预测熵、隐藏状态）联合学习答案级幻觉风险分数，属于风险建模与排序，而不是解码时的回滚纠错。"
 },
 {
  "jid": "K010",
  "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
  "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
  "candidate_answer": "SMoE-VAE的无监督路由不依赖预设类别标签，通过无监督训练与重建表现让专家识别人工类别边界之外的数据子结构；RoMA则利用任务嵌入空间中“成功邻居”（其路由导致正确答案的样本）的路由权重进行正则化，使每个样本的路由接近这些邻居，从而让相似任务共享跨层专家选择。"
 },
 {
  "jid": "K017",
  "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
  "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
  "candidate_answer": "PS-LoRA在适配器层面通过对齐优化子空间中的更新、惩罚冲突方向和幅度偏差，并用基于幅度的合并策略把顺序适配器合并成稳定表示，无需再训练；CoPre-MoE在MoE专家层面先按功能重叠把跨任务重叠专家整合进固定容量通用专家池，再把剩余任务特定专家分解为共享投影基和紧凑任务核心放入私有专家池，并冻结历史检索键、用正交惩罚约束新键。"
 },
 {
  "jid": "K028",
  "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
  "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
  "candidate_answer": "SGTM 对选定梯度做零掩码，使目标领域样本只更新其专用参数，从而把目标知识定位到专用参数子集后移除。RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，以解耦逻辑与事实并实现再生式遗忘。"
 },
 {
  "jid": "K044",
  "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
  "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
  "candidate_answer": "SEMPO的能量感知谱分解模块用于预训练数据建模，既建模高能量频率信号，也保留低能量但有信息的频率信号；spectral predictability Ω是信号处理指标，用于系统性区分不同模型家族的表现，作为快速可靠性指示来辅助时间序列预测模型选择。"
 },
 {
  "jid": "K038",
  "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
  "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
  "candidate_answer": "R2F 面向 LLM 遗忘，核心是从低秩 LoRA 适配器更新重建全模型梯度方向：用多个改写提示计算 LoRA 参数梯度并训练梯度解码器逼近全模型梯度，还可在代理模型上训练后迁移到目标模型；VKCR 面向多模态推理模型的跨模态关联遗忘，先将编辑定位到紧凑的关联条件参数子空间，再削弱指定目标的任务输出支持，并通过反事实重绑定抑制目标承载或不受支持的续写、鼓励有效的非敏感替代。"
 }
]
