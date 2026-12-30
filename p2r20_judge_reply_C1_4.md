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
>   "jid": "K029",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "candidate_answer": "PS-LoRA通过在优化子空间内对齐更新，并用双重正则惩罚冲突方向、约束幅度偏差，再以基于幅度的合并策略把顺序适配器整合，无需重训练；CoPre-MoE先为每个任务学习专用MoE，再按功能重叠把重叠专家选择性合并进固定容量通用专家池，并把剩余任务专用专家分解为共享投影基和紧凑任务专用核心。"
>  },
>  {
>   "jid": "K042",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "candidate_answer": "Response Attack先由辅助LLM针对原恶意查询的改写版本生成较温和的有害回答，并以该前文回答作为对话上下文启动线索来组织后续输入；HILL则把意图隐藏在学习式查询中，用确定、模型无关的重构框架按关键概念、探索性转换、细节询问及可选的假设性组件来组织攻击输入。"
>  },
>  {
>   "jid": "K011",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖真实标签，而是与由真实标签引导的监督基线相对照，靠无监督训练确定专家分配并发现子类别结构；RoMA依赖任务嵌入空间中的信息，通过流形正则让每个样本的路由权重接近其成功邻居的路由权重，使相似任务的样本在各层共享相似专家选择，且只微调路由器。"
>  },
>  {
>   "jid": "K038",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "candidate_answer": "SEMPO的energy-aware spectral decomposition模块是模型内部的频率分解模块，用于同时建模高能量频率信号和低能量但信息量高的频率信号，提高预训练数据利用率并支持轻量泛化；spectral predictability Ω是外部的信号处理指标，用于按数据集快速评估模型家族表现、辅助模型选择，判断数据更适合大型时间序列基础模型还是更简单便宜的模型。"
>  },
>  {
>   "jid": "K014",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "candidate_answer": "Recurrent-KIF依据动态估计的参数重要性分布，通过内外循环、多轮融合、冗余知识剪枝和关键知识合并来整合新旧知识；RegCL则把不同领域训练的SAM适配模块参数进行模型合并，融合依据是权重优化，即最小化合并模型与各领域特定模型之间的预测差异。"
>  },
>  {
>   "jid": "K002",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "candidate_answer": "HAM为每个任务训练低秩适配器和重要性标量，再按适配器相似度动态分组，组内剪枝、缩放并合并，以层次化方式组织任务知识并促进相关任务迁移；采用闭式漂移补偿的单适配器方案不按任务分组维护多个适配器，而是让一个适配器持续学习，并用闭式漂移补偿纠正分类器过时、结合特征蒸馏保留知识。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "K029",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧均覆盖：PS-LoRA的子空间双重正则与幅度合并，CoPre-MoE的重叠专家合并及分解，核心差异正确。"
  },
  {
    "jid": "K042",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "Response Attack需结合简短触发提示"
    ],
    "reason": "两侧核心组织均对，但未明确Response Attack需结合简短触发提示，属重要细节遗漏。"
  },
  {
    "jid": "K011",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧信息依据均覆盖：无标签路由发现子类，RoMA依任务嵌入邻近成功样本共享路由。"
  },
  {
    "jid": "K038",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "分别说明SEMPO频率分解提高数据利用、Ω快速刻画模型族并辅助模型选择，差异准确。"
  },
  {
    "jid": "K014",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧融合依据均准确：动态参数重要性分布及剪枝合并；权重优化最小化预测差异。"
  },
  {
    "jid": "K002",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "单适配器修正后可超过多适配器方法",
      "隔离适配器仅在任务明显不同时有帮助"
    ],
    "reason": "组织方式对比正确，但遗漏单适配器修正后可超过多适配器、隔离仅在任务明显不同时有用。"
  }
]
