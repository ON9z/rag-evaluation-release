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
> 只输出一个 JSON 数组，每项恰好 8 键：{"jid":"K001","score":2,"both_sides":true,"difference_correct":true,"hallucinated_or_unsupported":false,"refusal_or_empty":false,"missing_key_points":[],"reason":"..."}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待判条目：
> [
>  {
>   "jid": "K025",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "candidate_answer": "SGTM 通过选择性梯度掩码，将选定梯度置零，使目标领域样本只更新其专用参数，从而把目标知识局部化以便后续移除，并强调对标签噪声和对抗微调的鲁棒性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖在表示上线性不可解码，以实现针对性事实遗忘并与逻辑能力解耦。"
>  },
>  {
>   "jid": "K005",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "candidate_answer": "GeoGraph 面向固有无序蛋白构象集合，把粗粒化分子动力学模拟特征化为残基级和序列级图描述符，训练从序列直接预测残基接触图拓扑的集合平均统计量；分层几何深度学习则面向分子动力学轨迹的可扩展分析，将原子级局部信息分层聚合，以降低大图的内存和运行开销，同时保留原子细节，支持数千残基复合物的分析。"
>  },
>  {
>   "jid": "K045",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "candidate_answer": "AttentionGS 旨在消除对高质量初始点云的依赖，从随机初始化出发用结构注意力重建：早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并用不透明度加权梯度引导。Sparse-View 3D Gaussian Splatting in the Wild 则针对稀疏、无约束图像集合，使用带瞬态掩码和参考图像的扩散参考引导视图细化，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。"
>  },
>  {
>   "jid": "K026",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "candidate_answer": "R2F 从低秩 LoRA 适配器更新中重建全模型梯度方向：用多个改写提示计算 LoRA 参数梯度，训练梯度解码器近似全模型梯度，并可从代理模型迁移到目标模型。VKCR 是跨模态关联编辑：将编辑定位到紧凑的关联条件参数子空间，在指定视觉情境下抑制目标关联，同时保留允许情境中的同一知识。"
>  },
>  {
>   "jid": "K027",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "candidate_answer": "DSVD 是在解码过程中进行实时自验证与纠错：通过并行自验证结构持续评估生成质量，并用动态回滚机制针对错误进行恢复；HaluNet 则是轻量级幻觉风险估计器，在单次生成中联合利用 token 似然、预测熵和隐藏状态信息，输出答案级风险分数，主要用于风险排序/检测，而不是像 DSVD 那样通过回滚直接纠正生成。"
>  },
>  {
>   "jid": "K036",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "candidate_answer": "Seed-Prover 设计三种测试时推理策略以兼顾深度与广度推理，并基于 Lean 反馈、已证明引理和自总结迭代精化引理式整体证明。EconProver 侧重更经济的测试时扩展，用动态 CoT 切换减少不必要 token 消耗，并用带可训练前缀的多样化并行缩放强化学习在受限采样次数下提高通过率。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "K025",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SGTM 在标签噪声下改善保留—遗忘权衡",
      "RLCP 应产生推理行为变化，而非与逻辑能力解耦"
    ],
    "reason": "核心梯度机制正确，但把RLCP后果改写为与逻辑能力解耦，缺推理行为变化"
  },
  {
    "jid": "K005",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "机制对比正确，但加入GeoGraph面向固有无序蛋白这一未支持限定"
  },
  {
    "jid": "K045",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧机制、关键差异及附带条件均与gold等价，无实质无据内容"
  },
  {
    "jid": "K026",
    "score": 0,
    "both_sides": true,
    "difference_correct": false,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [
      "VKCR 通过反事实重绑定抑制目标行为并偏向有效的非敏感替代",
      "候选所称‘保留允许情境中的同一知识’与gold的替代取向不符"
    ],
    "reason": "R2F正确；VKCR漏反事实重绑定与替代，并加入跨模态、视觉及保留同一知识"
  },
  {
    "jid": "K027",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧机制与对比关系完整准确，无实质矛盾或编造"
  },
  {
    "jid": "K036",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "EconProver 在保持可比性能的同时降低计算成本并减少采样遍数"
    ],
    "reason": "两侧策略已覆盖，但漏掉EconProver保持可比性能并降低计算成本这一关键限定"
  }
]
