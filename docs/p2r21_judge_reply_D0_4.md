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
>   "jid": "J120",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "candidate_answer": "Seed-Prover 设计三种测试时推理策略以兼顾深度与广度推理，并基于 Lean 反馈、已证明引理和自总结迭代精化引理式整体证明。EconProver 侧重更经济的测试时扩展，用动态 CoT 切换减少不必要 token 消耗，并用带可训练前缀的多样化并行缩放强化学习在受限采样次数下提高通过率。"
>  },
>  {
>   "jid": "J054",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "candidate_answer": "DSVD 的核心是在解码过程中并行自验证并持续评估生成质量，发现问题后通过动态回滚进行定向纠错；HaluNet 则用单次生成中的内部信号（token 似然、预测熵、隐藏状态等）联合估计幻觉风险，定位为轻量风险检测，而非像 DSVD 那样在解码中回滚修正。"
>  },
>  {
>   "jid": "J079",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖真实类别标签，而是由重构目标驱动，发现超越人工类别边界的子类别结构；RoMA通过微调路由器，将嵌入模型提供的任务理解与MoE LLM的解答生成统一起来，但参考未明确说明其路由分配具体依赖哪些信息。"
>  },
>  {
>   "jid": "J036",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "candidate_answer": "PS-LoRA着眼于优化子空间中的方向冲突，通过让更新与历史权重轨迹对齐来整合历史参数，避免新任务梯度与历史轨迹对立；CoPre-MoE则在任务级MoE基础上，把跨任务功能重叠的专家选择性合并到固定容量的通用专家池，并把剩余任务专用专家分解为共享投影基和紧凑任务核心，从而在减少参数增长的同时保留历史能力。"
>  },
>  {
>   "jid": "J115",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "candidate_answer": "GeoGraph 更侧重用显式几何图表示分子构象，把原子/边及距离、角度等几何关系编码进图网络，服务构象表示与性质预测；层次几何深度学习更侧重多尺度图粗粒化/池化，捕捉分子结构层级与长时动力学信息。前者偏构象几何建模，后者偏多尺度与动力学层次建模。"
>  },
>  {
>   "jid": "J119",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "candidate_answer": "HAM为每个任务训练低秩适配器和重要性标量，再按适配器相似度动态分组，组内剪枝、缩放并合并，以层次化方式组织任务知识并促进相关任务迁移；采用闭式漂移补偿的单适配器方案不按任务分组维护多个适配器，而是让一个适配器持续学习，并用闭式漂移补偿纠正分类器过时、结合特征蒸馏保留知识。"
>  },
>  {
>   "jid": "J104",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "candidate_answer": "VKCR 先定位到紧凑的关联条件参数子空间，再减少指定目标在任务输出中的支持，并通过反事实重绑定抑制目标或不支持续写、偏好有效非敏感替代，从而编辑视觉到知识关联并保留允许上下文中的知识；R2F 通过从 LoRA 重建梯度，在代理模型上训练解码器并迁移到目标模型，实现轻量 LLM 遗忘，无需全重训练或访问内部参数。前者是跨模态关联编辑，后者是面向黑盒或代理迁移的梯度重建式遗忘。"
>  },
>  {
>   "jid": "J026",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "candidate_answer": "SEMPO的energy-aware spectral decomposition是模型内部模块，用于同时建模高能量频率信号和低能量但有信息的频率信号，以提高预训练数据利用率并改善预测；spectral predictability Ω是信号处理指标，用于系统性地分层不同模型家族的表现，作为快速模型选择的可靠性指示，而不是SEMPO内部的预测分解模块。"
>  },
>  {
>   "jid": "J069",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "candidate_answer": "AttentionGS 不依赖 SfM 高质量初始点云，而是从随机初始化出发用结构注意力直接重建：早期用几何注意力恢复全局场景结构，随后用纹理注意力细化细节，并用不透明度加权梯度引导高斯致密化；对于“Sparse-View 3D Gaussian Splatting in the Wild”，现有信息只有标题，无法确认其采用何种核心机制，也无法完整比较二者差异。"
>  },
>  {
>   "jid": "J067",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "candidate_answer": "Recurrent-KIF依据动态估计的参数重要性分布识别重要参数，并在外循环中通过冗余知识剪枝等方式全局管理新旧知识融合；RegCL则把在不同领域训练得到的SAM适配模块（如LoRA）参数进行模型合并，合并由权重优化引导，以减小预测差异。"
>  },
>  {
>   "jid": "J095",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "candidate_answer": "Response Attack以模型回复为中心组织攻击输入，先诱导或生成目标回复，再把该回复回填/封装成攻击提示；HILL则采用层级化组织，把恶意目标拆成多层或多阶段的子提示，逐层递进构造越狱输入。"
>  },
>  {
>   "jid": "J112",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "candidate_answer": "两者都通过梯度操作移除知识，但方式不同：RLCP采用双流训练框架，在深层进行梯度反转，使特定事实依赖变得线性不可解码；SGTM通过选择性零掩码选中梯度，使目标领域样本只更新其专用参数，从而把目标知识定位到专用参数子集。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J120",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧机制与核心差异均覆盖，等价于参考答案。"
  },
  {
    "jid": "J054",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确说明DSVD解码期自验证回滚与HaluNet轻量风险估计之别。"
  },
  {
    "jid": "J079",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "RoMA通过流形正则让样本路由权重接近能正确回答的邻近任务样本，使相似任务共享专家选择"
    ],
    "reason": "覆盖SMoE-VAE，但未说明RoMA路由所依赖的信息。"
  },
  {
    "jid": "J036",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "PS-LoRA以双重正则惩罚冲突方向并约束幅度偏差",
      "PS-LoRA基于幅度的顺序适配器合并策略"
    ],
    "reason": "CoPre-MoE较完整，PS-LoRA遗漏双重正则和幅度合并。"
  },
  {
    "jid": "J115",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "GeoGraph将粗粒化MD特征化为残基/序列层级图，并从序列预测接触图拓扑统计量",
      "层次几何学习聚合局部原子信息以降低内存和运行时间且保留原子细节"
    ],
    "reason": "核心机制与gold不符，加入未支持的几何编码和多尺度池化描述。"
  },
  {
    "jid": "J119",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比HAM分组多适配器与单适配器闭式漂移补偿。"
  },
  {
    "jid": "J104",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "R2F用多个改写提示计算LoRA梯度，并训练解码器近似全模型梯度方向"
    ],
    "reason": "核心机制基本覆盖，但加入视觉跨模态、黑盒及无需访问内部参数等未支持事实。"
  },
  {
    "jid": "J026",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确区分SEMPO内部频率分解与Ω的模型族分层初筛用途。"
  },
  {
    "jid": "J069",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "后者针对稀疏无约束含干扰图像，以扩散模型、瞬态掩膜和参考图像细化视图，并用伪视图及稀疏感知高斯复制增强"
    ],
    "reason": "仅答AttentionGS，未覆盖后者机制和完整比较。"
  },
  {
    "jid": "J067",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比动态重要性融合与预测差异优化引导的SAM适配器合并。"
  },
  {
    "jid": "J095",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "Response Attack以轻度有害回答置入对话并联用简短触发提示",
      "HILL将恶意查询重构为学习风格问题，以关键概念、探索转换、细节询问等隐藏意图"
    ],
    "reason": "HILL被误述为层级递进子提示，与gold核心组织方式不符。"
  },
  {
    "jid": "J112",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "准确对比SGTM选择性零掩码与RLCP深层梯度反转。"
  }
]
