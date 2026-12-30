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
>   "jid": "J080",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "candidate_answer": "Recurrent-KIF依据动态估计且随内/外循环训练不断演化的参数重要性分布来融合新旧知识，并通过冗余知识剪枝和关键知识合并进行多轮迭代融合；参考信息未提及RegCL，无法确认其知识融合依据及二者的完整差异。"
>  },
>  {
>   "jid": "J041",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "candidate_answer": "SGTM 对选定梯度做零掩码，使目标领域样本只更新其专用参数，从而把目标知识定位到专用参数子集后移除。RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，以解耦逻辑与事实并实现再生式遗忘。"
>  },
>  {
>   "jid": "J046",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "candidate_answer": "GeoGraph 以粗粒化分子动力学模拟为信息源，把模拟特征化为残基级和序列级图描述符，训练代理模型直接从序列预测残基接触图拓扑的系综平均统计，侧重内在无序蛋白的构象统计；分层几何深度学习侧重用图神经网络在空间邻接的原子节点间传递消息，避免手工特征并面向分子动力学轨迹的可扩展分析。前者侧重模拟信息驱动的序列到接触图统计预测，后者侧重原子级空间图消息传递与可扩展分子动力学分析。"
>  },
>  {
>   "jid": "J064",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "candidate_answer": "R2F 通过从 LoRA 重建全模型梯度方向来实现参数高效遗忘，并可用代理模型训练解码器再迁移到目标模型，面向无需全量重训或访问内部参数的 LLM 遗忘；VKCR 则先定位到紧凑的、关联条件化的参数子空间，再降低指定目标在任务输出中的支持，并通过反事实重绑定抑制目标性或无支持续写、偏向有效非敏感替代，侧重多模态推理模型中的视觉—知识关联编辑。"
>  },
>  {
>   "jid": "J022",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "candidate_answer": "Seed-Prover 设计了三种测试时推理策略以支持深度和广度推理，并结合 Lean 反馈、已证明引理和自总结迭代精炼证明；EconProver 更关注测试时扩展的经济性，系统比较不同策略效率，目标是在保持原性能的同时减少 token 用量和采样次数。EconProver 的具体策略设计细节我无法确认。"
>  },
>  {
>   "jid": "J077",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "candidate_answer": "DSVD 更偏解码期的动态自验证/对比校正，用模型自身验证信号干预生成以降低幻觉；HaluNet 更偏训练一个检测网络，从隐藏表示或不确定性判别幻觉，主要用于检测而非直接解码修正。核心差异是“生成时干预”与“表示/输出判别”。"
>  },
>  {
>   "jid": "J042",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "candidate_answer": "Response Attack以对话上下文启动为核心组织攻击：先用辅助LLM针对改写后的恶意查询生成轻度有害回答，利用上一轮回答影响后续行为；HILL则把恶意意图改写为学习式、类似普通教育问题的查询，采用确定且模型无关的框架，由关键概念、探索性转换、细节导向询问及可选假设性组成。"
>  },
>  {
>   "jid": "J031",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "candidate_answer": "AttentionGS 更侧重用注意力机制引导高斯优化、致密化或可靠性加权，降低对理想视角与干净初始化的依赖；Sparse-View 3D Gaussian Splatting in the Wild 更侧重在稀疏视角和野外条件下结合鲁棒外观建模、不确定性/掩码及几何先验来抑制干扰。核心差异是注意力引导的高斯优化与面向稀疏野外场景的外观—几何鲁棒化。"
>  },
>  {
>   "jid": "J008",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "candidate_answer": "PS-LoRA通过在优化子空间内对齐更新，并用双重正则惩罚冲突方向、约束幅度偏差，再以基于幅度的合并策略把顺序适配器整合，无需重训练；CoPre-MoE先为每个任务学习专用MoE，再按功能重叠把重叠专家选择性合并进固定容量通用专家池，并把剩余任务专用专家分解为共享投影基和紧凑任务专用核心。"
>  },
>  {
>   "jid": "J029",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖真实标签，而是通过无监督训练/重建目标让专家自行识别数据内在的子类别结构；RoMA的路由训练依赖任务嵌入空间中的信息，通过正则化使每个样本的路由权重接近其“成功邻居”（路由权重能导致正确答案的邻居）的路由权重，从而让相似任务样本跨层共享相似的专家选择，且只轻量微调路由器。"
>  },
>  {
>   "jid": "J057",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "candidate_answer": "SEMPO中的energy-aware spectral decomposition是模型内的表示处理模块，按频带能量把时序拆成可分别建模的分量；spectral predictability Ω是描述序列谱结构可预测程度的度量/信号，用于评估、筛选或指导预测，并不直接承担分量分解。"
>  },
>  {
>   "jid": "J085",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "candidate_answer": "HAM为每个任务训练低秩适配器并配重要性标量，按适配器相似度动态分组，在组内剪枝、缩放并合并适配器，以层级化方式整合任务知识并促进相关任务迁移；参考信息未提及采用closed-form drift compensation的单适配器方案，无法确认其组织任务知识的方式及二者差异。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "J080",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "RegCL合并不同领域训练的SAM适配模块，并由最小化合并模型与各领域模型预测差异的权重优化引导"
    ],
    "reason": "仅答Recurrent-KIF；明确称无法确认RegCL，未完成比较"
  },
  {
    "jid": "J041",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖零掩码专用参数更新与双流深层梯度反转，核心差异正确"
  },
  {
    "jid": "J046",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "分别说明粗粒化序列代理预测与原子级图聚合的可扩展分析，差异正确"
  },
  {
    "jid": "J064",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "R2F梯度重建与代理迁移、VKCR条件子空间与反事实重绑定均覆盖"
  },
  {
    "jid": "J022",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "EconProver以动态Chain-of-Thought切换和带可训练前缀的多样并行扩展强化学习减少token与采样遍数"
    ],
    "reason": "Seed-Prover完整；EconProver仅笼统提降成本，明确无法确认具体设计"
  },
  {
    "jid": "J077",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "解码期自验证纠错与答案级风险检测、不作直接解码修正的差异正确"
  },
  {
    "jid": "J042",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "Response Attack对话上下文引导与HILL学习式问题重构均准确覆盖"
  },
  {
    "jid": "J031",
    "score": 1,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "AttentionGS早期几何注意力、后期纹理注意力及不透明度加权梯度致密化",
      "Sparse-View的扩散模型、瞬态掩膜、参考视图细化、伪视图生成与稀疏感知高斯复制"
    ],
    "reason": "两侧仅泛化，遗漏扩散视图细化、伪视图与高斯复制等核心机制"
  },
  {
    "jid": "J008",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "PS-LoRA双重正则与幅度合并、CoPre-MoE按功能重叠合并并分解共享基均准确"
  },
  {
    "jid": "J029",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "无监督子类别识别与任务嵌入空间成功邻居路由正则两侧均准确"
  },
  {
    "jid": "J057",
    "score": 1,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SEMPO模块建模高能及低能但有信息的频率信号以提高预训练数据利用效率",
      "Ω分层刻画模型族表现并作为选择大模型或简单模型的初筛指标"
    ],
    "reason": "仅泛化为频带分解与可预测性度量，遗漏高/低能信息利用及模型选择用途"
  },
  {
    "jid": "J085",
    "score": 1,
    "both_sides": false,
    "difference_correct": false,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": true,
    "missing_key_points": [
      "单适配器方案认为遗忘主要来自分类器过时，修正后可超过多适配器，隔离适配器仅在任务明显不同时有帮助"
    ],
    "reason": "仅答HAM；明确称无法确认单适配器方案，未完成比较"
  }
]
