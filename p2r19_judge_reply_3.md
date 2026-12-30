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
>   "jid": "K017",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "gold_answer": "Recurrent-KIF通过动态估计参数重要性分布来调整知识融合，并以冗余知识剪枝和关键知识合并反复融合新旧知识；RegCL则合并训练于不同领域的SAM适配模块，其合并过程由最小化合并模型与各领域模型预测差异的权重优化引导。",
>   "candidate_answer": "Recurrent-KIF依据动态估计的参数重要性分布识别重要参数，并在外循环中通过冗余知识剪枝等方式全局管理新旧知识融合；RegCL则把在不同领域训练得到的SAM适配模块（如LoRA）参数进行模型合并，合并由权重优化引导，以减小预测差异。"
>  },
>  {
>   "jid": "K016",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "gold_answer": "SEMPO的energy-aware spectral decomposition模块通过建模高能与低能但有信息的频率信号来提高预训练数据利用效率，以支持轻量预测模型；spectral predictability Ω则用于分层刻画模型族表现，作为快速选择大模型或更简单模型的初筛指标。",
>   "candidate_answer": "SEMPO的能量感知谱分解模块用于预训练数据建模，既建模高能量频率信号，也保留低能量但有信息的频率信号；spectral predictability Ω是信号处理指标，用于系统性区分不同模型家族的表现，作为快速可靠性指示来辅助时间序列预测模型选择。"
>  },
>  {
>   "jid": "K030",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "gold_answer": "SMoE-VAE的无监督路由不依赖真值标签，使专家识别常超越人工类别边界的子类别结构；RoMA通过流形正则让每个样本的路由权重接近任务嵌入空间中会给出正确回答的邻近样本，使相似任务共享专家选择。",
>   "candidate_answer": "SMoE-VAE的无监督路由不依赖预设类别标签，通过无监督训练与重建表现让专家识别人工类别边界之外的数据子结构；RoMA则利用任务嵌入空间中“成功邻居”（其路由导致正确答案的样本）的路由权重进行正则化，使每个样本的路由接近这些邻居，从而让相似任务共享跨层专家选择。"
>  },
>  {
>   "jid": "K013",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "gold_answer": "HAM为每个任务训练低秩适配器和重要性标量，并按适配器相似度动态分组，在固定组内剪枝、缩放和合并以促进相关任务迁移；采用closed-form drift compensation和特征蒸馏的单适配器方案认为大量遗忘来自分类器过时，修正后可凭单适配器超过多适配器方法，且隔离适配器只在任务明显不同时有帮助。",
>   "candidate_answer": "HAM维护固定数量的组并分层整合新适配器：每个任务训练低秩适配器和重要性标量，再按适配器相似性动态分组，在组内对适配器进行剪枝、缩放和合并，以促进相关任务迁移；采用closed-form drift compensation的单适配器方案不把知识隔离到多个适配器中，而是让一个适配器持续学习，并通过闭式漂移补偿和特征蒸馏纠正分类器过时、保持稳定。"
>  },
>  {
>   "jid": "K034",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "gold_answer": "PS-LoRA先在优化子空间中对更新做双重正则以惩罚冲突方向并约束幅度偏差，再用基于幅度的合并策略合并顺序适配器；CoPre-MoE评估跨任务功能重叠，将重叠专家选择性地整合进固定容量通用专家池，并把剩余任务专家分解为共享投影基与私有核心。",
>   "candidate_answer": "PS-LoRA在适配器层面通过对齐优化子空间中的更新、惩罚冲突方向和幅度偏差，并用基于幅度的合并策略把顺序适配器合并成稳定表示，无需再训练；CoPre-MoE在MoE专家层面先按功能重叠把跨任务重叠专家整合进固定容量通用专家池，再把剩余任务特定专家分解为共享投影基和紧凑任务核心放入私有专家池，并冻结历史检索键、用正交惩罚约束新键。"
>  },
>  {
>   "jid": "K048",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "gold_answer": "Response Attack利用辅助LLM针对改写后的恶意查询生成轻度有害回答，将其置入对话并结合简短触发提示来启动上下文引导；HILL则把恶意查询重构为学习风格问题，通过关键概念、探索性转换、细节询问及可选假设性等组件隐藏意图。",
>   "candidate_answer": "Response Attack主要利用上下文启动：用辅助LLM对原恶意查询的改写版本生成温和有害响应，将其组织成对话并接一个简短触发提示，借前一轮响应引导目标模型；HILL则把恶意意图隐藏为类似普通教育问题的学习风格查询，采用确定性的模型无关重框架，按关键概念、探索性转换、细节导向询问和可选假设性来组织输入。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "K017",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧依据均覆盖：动态重要性/剪枝融合与SAM合并的权重优化，差异正确；LoRA为例证不构成实质影响。"
  },
  {
    "jid": "K016",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "SEMPO模块提升预训练数据利用效率并支持轻量预测模型",
      "Ω用于在大模型与更简单模型之间快速初筛"
    ],
    "reason": "覆盖模块建模与Ω选型差异，但漏掉提升预训练数据利用效率、支持轻量模型及大/简模型初筛等关键用途。"
  },
  {
    "jid": "K030",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧均准确：SMoE-VAE无标签识别超类别结构，RoMA以成功邻居路由正则共享专家选择。"
  },
  {
    "jid": "K013",
    "score": 1,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [
      "单适配器修正后可超过多适配器方法",
      "隔离适配器仅在任务明显不同时有帮助"
    ],
    "reason": "已覆盖HAM分组合并与单适配器漂移补偿的组织差异，但漏掉单适配器可胜多适配器及隔离仅在不同任务有用。"
  },
  {
    "jid": "K034",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "核心对比正确，但额外声称冻结历史检索键、正交惩罚新键及无需再训练，gold均不支持。"
  },
  {
    "jid": "K048",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧核心组织方式均覆盖，响应引导与HILL多组件重框架对应准确，关键差异正确。"
  }
]
