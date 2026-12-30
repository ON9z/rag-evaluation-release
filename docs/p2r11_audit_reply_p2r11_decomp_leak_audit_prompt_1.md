# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-27

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的多文档问题分解泄漏审计员。下面每条给出原 query、两个子查询 s1/s2，以及 gold answer/quote1/quote2（gold 只用于审计，不得用于生成）。请判断子查询是否泄漏答案或抄袭 quote：
> 1) answer_leak：子查询是否直接给出/预设了 gold answer 的结论、比较方向或关键答案事实？
> 2) quote_leak：子查询是否逐字/翻译/改写/压缩复述 quote1/quote2 的答案性命题？
> 3) leak_type：none/answer/quote/both；4) evidence<=80字。只输出一个 JSON 数组，每项恰好 6 键：{"pid":"HQ01","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false}。critical_error 与 answer_leak 或 quote_leak 任一 true 一致。不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "HQ01",
>   "query": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "s1": "DSVD 在处理大语言模型生成幻觉时依赖的核心机制是什么？",
>   "s2": "HaluNet 在处理大语言模型生成幻觉时依赖的核心机制是什么？",
>   "gold_answer": "DSVD 通过并行自验证架构持续评估生成质量，并以动态回滚机制定向纠错；HaluNet 则联合建模单次生成中的 token 似然、预测熵和隐藏状态信息，输出答案级幻觉风险分数，属于轻量风险估计而非解码期纠错。",
>   "quote1": "parallel self-verification architecture for continuous quality assessment",
>   "quote2": "HaluNet jointly models token likelihood, predictive entropy, and hidden-state information"
>  },
>  {
>   "pid": "HQ02",
>   "query": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "s1": "Seed-Prover 在自动定理证明的测试时推理策略设计是什么？",
>   "s2": "EconProver 在自动定理证明的测试时推理策略设计是什么？",
>   "gold_answer": "Seed-Prover 设计三种测试时推理策略以同时支持深度和广度推理，并基于 Lean 反馈、已证引理和自总结迭代精化证明；EconProver 则以动态 Chain-of-Thought 切换机制和带可训练前缀的多样并行扩展强化学习减少 token 与采样遍数，在保持可比性能的同时降低计算成本。",
>   "quote1": "we design three test-time inference strategies that enable both deep and broad reasoning",
>   "quote2": "a dynamic Chain-of-Thought (CoT) switching mechanism"
>  },
>  {
>   "pid": "HQ03",
>   "query": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "s1": "GeoGraph 在利用图结构处理分子构象与动力学信息时侧重什么？",
>   "s2": "Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时侧重什么？",
>   "gold_answer": "GeoGraph 将粗粒化分子动力学模拟特征化为残基层级和序列层级图描述符，训练一个从序列直接预测残基接触图拓扑集合平均统计量的模拟启发替代模型；Hierarchical geometric deep learning 则聚合局部原子信息，在不牺牲原子细节的前提下降低内存和运行时间，以分析含数千残基体系的分子动力学轨迹。",
>   "quote1": "residue- and sequence-level graph descriptors",
>   "quote2": "local information can be aggregated to reduce memory and runtime requirements"
>  },
>  {
>   "pid": "HQ04",
>   "query": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "s1": "R2F 在实现参数高效遗忘时的核心机制是什么？",
>   "s2": "VKCR 在实现参数高效遗忘时的核心机制是什么？",
>   "gold_answer": "R2F 通过多个改写提示计算 LoRA 参数梯度，再训练梯度解码器近似对应的全模型梯度方向，并把在代理模型上训练的解码器迁移到目标模型；VKCR 先将编辑定位到紧凑的关联条件参数子空间，再通过反事实重绑定抑制目标行为、偏向有效的非敏感替代。",
>   "quote1": "reconstructing full-model gradient directions from low-rank LoRA adapter updates",
>   "quote2": "localizes the edit to a compact association-conditioned parameter subspace"
>  },
>  {
>   "pid": "HQ06",
>   "query": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "s1": "SGTM 是如何通过梯度操作实现知识移除的？",
>   "s2": "RLCP 是如何通过梯度操作实现知识移除的？",
>   "gold_answer": "SGTM 零掩蔽选定梯度，使目标领域样本只更新专用参数，从而在存在标签噪声时改善保留与遗忘的权衡并增强对对抗微调的稳健性；RLCP 采用双流训练框架，通过深层梯度反转使特定事实依赖线性不可解码，在移除目标事实关联的同时产生推理行为变化。",
>   "quote1": "SGTM zero-masks selected gradients",
>   "quote2": "specific factual dependencies linearly undecodable via deep-layer gradient reversal"
>  },
>  {
>   "pid": "HQ07",
>   "query": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "s1": "AttentionGS 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制是什么？",
>   "s2": "Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制是什么？",
>   "gold_answer": "AttentionGS 从随机初始化直接重建，早期用几何注意力恢复全局场景结构，后期用纹理注意力细化细节，并以不透明度加权梯度引导高斯致密化；Sparse-View 3D Gaussian Splatting in the Wild 针对含干扰物的稀疏无约束图像，用扩散模型结合瞬态掩膜和参考图像细化视图，并通过伪视图生成和稀疏感知高斯复制增强稀疏区域。",
>   "quote1": "geometric attention to rapidly recover the global scene structure",
>   "quote2": "reference-guided view refinement with a diffusion model"
>  },
>  {
>   "pid": "HQ09",
>   "query": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "s1": "Recurrent-KIF 在持续学习中的知识融合依据是什么？",
>   "s2": "RegCL 在持续学习中的知识融合依据是什么？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "quote1": "dynamic estimation of parameter importance distributions",
>   "quote2": "guided by weight optimization, which minimizes prediction discrepancies"
>  },
>  {
>   "pid": "HQ10",
>   "query": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "s1": "Response Attack 在构造越狱攻击输入时的核心组织方式是什么？",
>   "s2": "HILL 在构造越狱攻击输入时的核心组织方式是什么？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "quote1": "uses an auxiliary LLM to generate a mildly harmful response",
>   "quote2": "learning-style queries are constructed by a novel reframing paradigm: HILL"
>  },
>  {
>   "pid": "HQ11",
>   "query": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "s1": "SMoE-VAE 的无监督路由依赖什么信息来确定专家分配？",
>   "s2": "RoMA 的路由训练依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "quote1": "sub-categorical structures that often transcend human-defined class boundaries",
>   "quote2": "routing weights of each sample to be close to those of its successful neighbors"
>  },
>  {
>   "pid": "HQ12",
>   "query": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "s1": "PS-LoRA 在持续学习中整合历史参数的方式是什么？",
>   "s2": "CoPre-MoE 在持续学习中整合历史参数的方式是什么？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "quote1": "magnitude-based merging strategy to consolidate sequential adapters",
>   "quote2": "consolidate overlapping experts across tasks into a fixed-capacity generic expert pool"
>  },
>  {
>   "pid": "HQ13",
>   "query": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "s1": "SEMPO 的 energy-aware spectral decomposition 模块在时间序列预测中的用途是什么？",
>   "s2": "spectral predictability Ω 在时间序列预测中的用途是什么？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "quote1": "high-energy frequency signals but also the low-energy yet informative frequency signals",
>   "quote2": "systematically stratifies model family performance, enabling fast model selection"
>  },
>  {
>   "pid": "HQ14",
>   "query": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "s1": "HAM 在持续学习中组织任务知识的方式是什么？",
>   "s2": "采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式是什么？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "quote1": "dynamically groups tasks based on adapter similarity",
>   "quote2": "a single adapter outperforms multi-adapter methods on all three benchmarks"
>  }
> ]

---

## 顾问答复

[
  {"pid":"HQ01","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ02","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ03","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ04","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ06","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ07","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ09","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ10","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ11","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ12","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ13","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false},
  {"pid":"HQ14","answer_leak":false,"quote_leak":false,"leak_type":"none","evidence":"","critical_error":false}
]
