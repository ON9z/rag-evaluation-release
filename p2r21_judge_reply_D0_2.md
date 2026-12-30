# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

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
>   "jid": "J009",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "candidate_answer": "DSVD 的核心是在解码阶段进行实时自验证与纠正，属于动态自验证解码框架；HaluNet 则是轻量级幻觉风险估计器，利用单次生成中的内部信号（如 token 似然、预测熵、隐藏状态）估计问答幻觉风险，不依赖外部验证、重复采样或测试时裁判调用。前者侧重生成过程中的在线纠正，后者侧重从单次生成内部信号估计风险。"
>  },
>  {
>   "jid": "J094",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "candidate_answer": "SGTM 更偏向对梯度做显著性筛选/掩码，只更新或移除与目标知识相关的稀疏梯度以保护保留知识；RLCP 更偏向用对比或惩罚项重塑梯度方向，使遗忘样本的表示/输出远离原知识。核心差异是“梯度稀疏选择/屏蔽”与“对比惩罚式梯度调整”。"
>  },
>  {
>   "jid": "J093",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "candidate_answer": "Recurrent-KIF 依据动态估计的参数重要性分布进行知识融合：内循环快速适应新任务并识别重要参数，外循环通过冗余知识剪枝和关键知识融合管理新旧知识；RegCL 则依据权重优化进行模型合并，将 SAM 的不同域适配模块（如 LoRA）参数合并，并最小化合并模型与各域特定模型之间的预测差异。前者以动态参数重要性识别与融合为依据，后者以合并权重的预测差异优化为依据，且无需历史数据、模型大小随任务数保持恒定。"
>  },
>  {
>   "jid": "J006",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "candidate_answer": "R2F 从低秩 LoRA 适配器更新中重建全模型梯度方向：用多个改写提示计算 LoRA 参数梯度，训练梯度解码器近似全模型梯度，并可从代理模型迁移到目标模型。VKCR 是跨模态关联编辑：将编辑定位到紧凑的关联条件参数子空间，在指定视觉情境下抑制目标关联，同时保留允许情境中的同一知识。"
>  },
>  {
>   "jid": "J065",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "candidate_answer": "AttentionGS 面向初始化不可靠场景，采用结构注意力并利用不透明度加权梯度引导高斯致密化，朝无需点云初始化的方向降低依赖；Sparse-View 3D Gaussian Splatting in the Wild 面向稀疏无约束图像，使用带瞬态掩码和参考图的扩散模型参考引导视图细化，并通过伪视图生成与稀疏感知高斯复制增强稀疏区域。前者主要替代对初始化的依赖，后者主要缓解稀疏视图和野外图像条件带来的渲染伪影与高斯稀疏问题。"
>  },
>  {
>   "jid": "J023",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "candidate_answer": "分层几何深度学习侧重直接分析分子动力学轨迹：让代表空间近邻原子的节点间传递消息，以减少手工特征工程并提升大规模分析可扩展性；GeoGraph 则把粗粒化动力学模拟特征化为残基级和序列级图描述符，训练一个由序列直接预测残基-残基接触图拓扑的系综平均统计量的代理模型，重点面向固有无序蛋白的构象系综。前者强调对动力学轨迹的可扩展 GNN 分析，后者强调从序列预测模拟得到的系综统计。"
>  },
>  {
>   "jid": "J081",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "candidate_answer": "SEMPO的energy-aware spectral decomposition是模型内部模块，通过同时建模高能量和低能量但信息丰富的频率信号来提高预训练数据利用和预测能力；spectral predictability Ω是用于信号处理的简单预测性指标，用来系统分层不同模型族表现并支持快速模型选择，不是模型内的频率分解模块。"
>  },
>  {
>   "jid": "J050",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "candidate_answer": "Seed-Prover 面向深度与广度推理设计三种测试时推理策略，并可用 Lean 反馈、已证引理和自我总结迭代精炼整段证明；EconProver 的核心侧重点是更经济地做测试时扩展，指出反思式 Chain-of-Thought 和增加采样次数会带来显著推理开销，并强调成本分析不能只调节采样次数而忽略采样成本差异。我无法确认 EconProver 的具体推理策略细节。"
>  },
>  {
>   "jid": "J015",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "candidate_answer": "Response Attack通过上下文启动来组织输入：先用辅助LLM针对改写后的恶意查询生成轻度有害回复，将其作为对话中的前序响应，再附上简洁触发提示，引导目标模型生成有害内容；HILL则把恶意请求组织成学习风格的结构化提示，包含关键概念、探索性转换、细节导向询问以及可选的假设性设定，以利用LLM的帮助性。"
>  },
>  {
>   "jid": "J053",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "candidate_answer": "HAM采用多适配器的层次化组织：维护固定组，按适配器相似性动态分组任务，并在组内剪枝、缩放和合并适配器以促进相关任务迁移；采用closed-form drift compensation的单适配器方案则把所有任务持续学在同一个适配器中，不分组、不合并多个任务适配器，而靠闭式漂移补偿和特征蒸馏纠正分类器过时。后者在任务不够分明时仍较稳定，而隔离到独立适配器只在任务明显不同时有帮助。"
>  },
>  {
>   "jid": "J034",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "candidate_answer": "PS-LoRA倾向于把新学到的低秩增量投影、对齐或合并进历史参数/子空间，以累积知识并减少参数冲突；CoPre-MoE则通过扩展专家池、保留旧专家并用路由器复用历史专家来组织持续学习中的新旧参数。"
>  },
>  {
>   "jid": "J030",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖预设类别标签，通过无监督训练与重建表现让专家识别人工类别边界之外的数据子结构；RoMA则利用任务嵌入空间中“成功邻居”（其路由导致正确答案的样本）的路由权重进行正则化，使每个样本的路由接近这些邻居，从而让相似任务共享跨层专家选择。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J009",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧机制与在线纠错/风险估计差异均覆盖，等价于参考。"
  },
  {
    "jid": "J094",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SGTM零掩蔽选定梯度并只更新专用参数",
      "RLCP的双流训练与深层梯度反转",
      "RLCP使事实依赖线性不可解码及产生推理行为变化"
    ],
    "reason": "两侧均提及但RLCP被说成对比/惩罚项，机制不符且漏关键差异。"
  },
  {
    "jid": "J093",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "核心比较正确，但额外断言无需历史数据、模型规模恒定，参考未支持。"
  },
  {
    "jid": "J006",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "VKCR的反事实重绑定",
      "VKCR偏向有效的非敏感替代"
    ],
    "reason": "R2F正确；VKCR加入跨模态和视觉情境等未支持内容，漏反事实重绑定。"
  },
  {
    "jid": "J065",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "AttentionGS早期几何注意力恢复全局结构、后期纹理注意力细化细节"
    ],
    "reason": "两侧及主要差异覆盖，但略去AttentionGS几何/纹理两阶段注意力细节。"
  },
  {
    "jid": "J023",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "分层方法聚合局部原子信息且不牺牲原子细节",
      "降低内存和运行时间以分析数千残基体系"
    ],
    "reason": "基本侧重正确，但加入固有无序蛋白、减少手工特征等未支持事实。"
  },
  {
    "jid": "J081",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "清楚区分SEMPO频率建模模块用途与Ω作为模型分层/选择指标，等价。"
  },
  {
    "jid": "J050",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "EconProver的动态Chain-of-Thought切换机制",
      "带可训练前缀的多样并行扩展强化学习",
      "减少token与采样遍数并保持可比性能"
    ],
    "reason": "Seed-Prover覆盖充分；EconProver仅谈开销且自述无法确认，缺核心策略差异。"
  },
  {
    "jid": "J015",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "Response Attack与HILL的输入组织方式和组件均完整对应参考。"
  },
  {
    "jid": "J053",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "正确比较HAM的分组剪枝合并与单适配器闭式漂移补偿方案。"
  },
  {
    "jid": "J034",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PS-LoRA优化子空间双重正则",
      "PS-LoRA按幅度合并顺序适配器",
      "CoPre-MoE评估功能重叠并整合进固定容量通用专家池",
      "剩余任务专家分解为共享投影基与私有核心"
    ],
    "reason": "PS-LoRA描述笼统；CoPre-MoE称扩展专家池，与固定容量整合参考相矛盾。"
  },
  {
    "jid": "J030",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "无监督路由与成功邻居/任务嵌入正则两项依据均准确覆盖。"
  }
]
