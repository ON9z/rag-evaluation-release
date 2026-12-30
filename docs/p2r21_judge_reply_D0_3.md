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
>   "jid": "J047",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "candidate_answer": "R2F 更偏向在参数高效适配结构中做定向重参数化或选择性更新来实现遗忘，尽量少改主干参数；VKCR 更偏向知识校准/约束式更新，通过校准或正则约束抵消遗忘目标并保护保留知识。核心差异是参数空间的选择性更新与知识层面的校准约束。"
>  },
>  {
>   "jid": "J070",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "candidate_answer": "SEMPO的energy-aware spectral decomposition是模型内部模块，用于同时建模高能量和低能量但有信息的频率信号，提高预训练数据利用率和预测能力；spectral predictability Ω是信号处理指标，用作时间序列预测模型选择的快速可靠性指标，可对模型族性能进行分层。"
>  },
>  {
>   "jid": "J096",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "candidate_answer": "AttentionGS 通过消除对高质量初始点云和 SfM 的依赖实现从随机初始化直接重建：早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并用不透明度加权梯度引导高斯致密化；我无法确认 Sparse-View 3D Gaussian Splatting in the Wild 的具体核心机制。可确认的差异是 AttentionGS 明确采用结构注意力实现初始化自由和随机初始化重建。"
>  },
>  {
>   "jid": "J044",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "candidate_answer": "DSVD 依赖解码阶段的动态自验证与纠正：作为实时自验证和纠正的解码框架，在生成过程中提升可靠性；HaluNet 则依赖单次生成产生的内部信号（如 token 似然、预测熵、隐藏状态）联合估计幻觉风险，是轻量风险估计器，其做法使用内部信号，区别于外部验证、重复采样或测试时裁判调用。关键差异是 DSVD 强调实时自验证与纠正机制，HaluNet 强调从内部信号估计幻觉风险。"
>  },
>  {
>   "jid": "J062",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "candidate_answer": "Seed-Prover 面向自动定理证明设计三种测试时推理策略，以兼顾深度与广度推理，并可在 Lean 反馈、已证引理和自总结基础上迭代精炼证明；EconProver 更侧重降低测试时扩展成本，指出反射式 CoT 与增加采样次数都带来显著推理开销，且已有成本分析只调节采样次数、忽略采样成本差异。就现有信息无法确认 EconProver 具体采用的推理策略，因此不能完整比较二者策略细节。"
>  },
>  {
>   "jid": "J007",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖标签，主要依据输入经编码后的路由分布以及重构/稀疏与负载均衡信号自组织专家分配；RoMA的路由训练依赖任务相关监督信号（如任务/样本特征和任务损失）学习将输入分配给或组合相应适配专家。"
>  },
>  {
>   "jid": "J035",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "candidate_answer": "Response Attack先由辅助LLM针对原恶意查询的改写版本生成较温和的有害回答，并以该前文回答作为对话上下文启动线索来组织后续输入；HILL则把意图隐藏在学习式查询中，用确定、模型无关的重构框架按关键概念、探索性转换、细节询问及可选的假设性组件来组织攻击输入。"
>  },
>  {
>   "jid": "J051",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "candidate_answer": "SGTM 通过零掩码选定梯度，使目标领域示例只更新其专用参数，从而把目标知识定位到专用参数子集以便移除，并强调对标签噪声和对抗微调的鲁棒性；我无法确认 RLCP 通过梯度操作实现知识移除的具体机制，因此无法完整比较二者差异。"
>  },
>  {
>   "jid": "J100",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "candidate_answer": "HAM采用多个低秩适配器并按适配器相似性动态分组任务，维护固定组集合进行分层整合，在组内对适配器剪枝、缩放和合并，从而在相关任务间迁移知识；采用closed-form drift compensation的单适配器方案不把任务知识隔离到多个适配器中，而是让一个适配器持续学习，并用闭式漂移补偿纠正分类器过时、用特征蒸馏保持表示质量，从而以一次前向完成类增量学习。"
>  },
>  {
>   "jid": "J114",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "candidate_answer": "GeoGraph 将粗粒度分子动力学模拟特征化为残基级和序列级图描述符，训练代理模型直接从序列预测残基-残基接触图拓扑的系综平均统计量。Hierarchical geometric deep learning 则通过聚合局部信息降低大图的内存与运行开销且不牺牲原子细节，以可扩展地分析蛋白质等生物分子动力学。"
>  },
>  {
>   "jid": "J088",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "candidate_answer": "CoPre-MoE将剩余任务特定专家整合为共享投影基和私有专家池中的紧凑任务特定核心，并用可学习检索键配对专家：历史键在持续更新中冻结、新键受正交惩罚，推理时依输入动态组合两类专家池；参考信息对PS-LoRA只说明其在子空间中对齐更新以解决冲突、保持已学表示稳定性并适应新领域，未说明其整合历史参数的具体方式，无法确认二者在该方面的完整差异。"
>  },
>  {
>   "jid": "J043",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "candidate_answer": "Recurrent-KIF主要依据动态估计并不断演化的参数重要性分布，结合中间训练信息，通过内循环识别重要参数、外循环对冗余知识剪枝并合并关键知识，且多轮迭代调整融合策略；RegCL主要依据权重优化来合并不同领域训练出的适配模块参数，使合并模型与各领域特定模型的预测差异最小化，并无需历史数据。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J047",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "R2F：多改写提示计算LoRA梯度、训练梯度解码器近似全模型梯度并迁移",
      "VKCR：定位关联条件参数子空间并以反事实重绑定抑制目标行为",
      "正确差异：梯度解码迁移与子空间定位/反事实重绑定"
    ],
    "reason": "两侧均泛化失焦，VKCR校准/正则等描述无依据，关键机制全漏。"
  },
  {
    "jid": "J070",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧用途及关键区别均与参考一致，无实质出入。"
  },
  {
    "jid": "J096",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "Sparse-View方案：扩散模型结合瞬态掩膜和参考图细化视图",
      "伪视图生成与稀疏感知高斯复制",
      "两方法核心机制差异"
    ],
    "reason": "仅答出AttentionGS，明确称无法确认另一侧。"
  },
  {
    "jid": "J044",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧核心机制及实时纠正与轻量风险估计差异均准确覆盖。"
  },
  {
    "jid": "J062",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": true,
    "missing_key_points": [
      "EconProver动态CoT切换与可训练前缀的多样并行扩展强化学习",
      "降低token与采样遍数的核心策略及成本差异"
    ],
    "reason": "Seed正确，但Econ策略未答且加入无依据的成本分析说法。"
  },
  {
    "jid": "J007",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SMoE-VAE专家识别可超越人工类别边界的子类别结构",
      "RoMA流形正则使路由接近任务嵌入空间中的正确邻近样本",
      "相似任务共享专家选择"
    ],
    "reason": "RoMA流形邻域机制缺失，并加入重构/负载均衡、任务损失等无依据描述。"
  },
  {
    "jid": "J035",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "Response Attack与HILL的构造方式及差异均匹配参考。"
  },
  {
    "jid": "J051",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "RLCP双流训练与深层梯度反转使事实依赖线性不可解码",
      "移除目标关联同时引起推理行为变化"
    ],
    "reason": "SGTM准确，但明确无法确认RLCP机制，未完成比较。"
  },
  {
    "jid": "J100",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "HAM为每任务引入重要性标量",
      "单适配器可超过多适配器方法及隔离适配器仅在任务明显不同时有帮助"
    ],
    "reason": "主要组织方式正确，但遗漏单适配器优势与隔离适用条件等重要限定。"
  },
  {
    "jid": "J114",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "GeoGraph与层次几何模型的侧重点均准确对应参考。"
  },
  {
    "jid": "J088",
    "score": 0,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": true,
    "missing_key_points": [
      "PS-LoRA子空间双重正则与基于幅度的顺序适配器合并",
      "CoPre-MoE跨任务重叠评估及固定容量通用专家池"
    ],
    "reason": "PS融合方式未答，CoPre加入检索键/冻结/正交等参考不支持细节。"
  },
  {
    "jid": "J043",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "动态重要性剪枝合并与RegCL权重优化合并的差异均准确。"
  }
]
