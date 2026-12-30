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
>   "jid": "K024",
>   "question": "VisCo与Response Attack在诱导模型产生有害响应时利用的上下文信号有何关键差异？",
>   "gold_answer": "VisCo把视觉信息作为构造完整真实越狱语境的必要成分，用四种以视觉为中心的策略编造上下文对话并按需生成辅助图像，再用毒性混淆和语义精炼形成攻击提示；Response Attack利用对话中的前一条回复进行上下文启动，由辅助LLM针对改写后的恶意查询生成轻度有害回复，再接简短触发提示诱导目标模型。前者的关键上下文信号来自视觉内容及辅助图像，后者来自历史回复。",
>   "candidate_answer": "VisCo利用视觉上下文信号，把视觉信息作为完整越狱场景的必要组成，通过视觉聚焦的对话策略并在需要时动态生成辅助图像来注入图像驱动上下文；Response Attack利用文本对话中的上下文启动信号，用辅助LLM生成对恶意查询改写后的轻微有害响应，再配合简洁触发提示来启动目标模型生成有害内容。"
>  },
>  {
>   "jid": "K021",
>   "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
>   "gold_answer": "LoRA和QLoRA属于低秩微调路径，在网络安全问答中能以显著更低计算成本达到与SFT相当的性能；Super先用校准得到的Wanda式激活加权幅度分数固定一个小的可训练支持集，Supra再把这种稀疏更新与LoRA结合并在匹配的可训练参数预算下使用。前者减少并组织低秩适配参数，后者先由剪枝显著性选择稀疏参数支持，还可与低秩适配混合。",
>   "candidate_answer": "LoRA/QLoRA采用低秩适配（QLoRA还结合量化），在专门领域任务上以显著低于SFT的计算成本取得相近表现；Super采用由校准获得的Wanda式激活加权幅度分数选定固定的小规模稀疏可训练支持，而Supra进一步把这种稀疏更新与LoRA结合，并通过预算分配保持匹配的可训练参数预算。"
>  },
>  {
>   "jid": "K020",
>   "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
>   "gold_answer": "训练无关不确定性引导不微调模型，而是用MLLM自身回答的不确定性为候选视觉输入评分，使模型自主聚焦信息量更高的数据；REVEAL是诊断型压力测试基准，以五类受控探针在12个VidLM上揭示视觉信号未被可靠编码或被模型先验覆盖的失效。",
>   "candidate_answer": "训练无关不确定性引导是一种无需微调的方法框架，利用MLLM自身不确定性对候选视觉输入打分并主动聚焦信息量最大的内容，用于视觉搜索、长视频理解和时间定位等任务以提升现成模型表现；REVEAL则是针对视频-语言模型的诊断性压力测试基准，用五类受控探针量化模型何时及为何未充分利用视觉证据，定位脆弱的时间与视觉 Grounding，而非提供任务改进方法。"
>  },
>  {
>   "jid": "K004",
>   "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
>   "gold_answer": "LLM-as-formalizer把形式程序生成放在求解核心，由LLM生成形式程序再交由外部求解器推导答案，并提供可验证性；LogicReward把定理证明器放在训练监督环节，以逐步逻辑正确性作为奖励信号，并用Autoformalization with Soft Unification改善自然语言形式化的质量。",
>   "candidate_answer": "LLM-as-formalizer把形式化放在求解前端：LLM不直接给出答案，而是生成形式程序，再交由外部求解器导出解；LogicReward把形式化和定理证明验证放在训练与奖励环节，用定理证明器对推理步骤施加步骤级逻辑正确性监督，并用带软统一的自动形式化提高形式化质量。"
>  },
>  {
>   "jid": "K028",
>   "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
>   "gold_answer": "MIRAGE把有毒查询分解为环境、角色和行动三元组，并借助Stable Diffusion构造多轮图像与文本的侦探叙事来引导目标模型；X-Teaming Evolutionary M2S则通过语言模型引导的进化搜索，从12个来源智能采样并优化多轮转单轮模板，由LLM-as-judge记录筛选过程。",
>   "candidate_answer": "MIRAGE通过叙事驱动上下文和角色沉浸构造多模态越狱，并把有毒查询分解为环境、角色、行动三元组；X-Teaming Evolutionary M2S则通过语言模型引导的进化自动发现和优化多轮转单轮模板，结合多来源智能采样、LLM作为裁判和成功阈值维持选择压力。前者侧重叙事/角色沉浸的多模态构造，后者侧重M2S模板的自动化进化搜索。"
>  },
>  {
>   "jid": "K047",
>   "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
>   "gold_answer": "SFA在训练过程中把当前训练的模型与更早检查点合并，不需要存储旧任务数据或为每次梯度步保存多份参数；HAM则训练低秩适配器及重要性标量，依据适配器相似度动态分组任务，并在固定组内剪枝、缩放和合并适配器。前者合并模型与历史检查点，后者围绕任务适配器进行分层动态归并。",
>   "candidate_answer": "SFA在训练过程中将当前训练模型与更早检查点做模型平均合并，不需要存储过去数据或为每个梯度步保存多份参数；HAM则为每个任务训练低秩适配器和重要性标量，按适配器相似性动态分组，并在组内对适配器进行剪枝、缩放和合并，以分层整合任务适配器并促进相关任务迁移。"
>  }
> ]

---

## 顾问答复

[
  {
    "jid": "K024",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "两侧上下文信号来源及视觉内容对历史回复的关键差异均正确覆盖。"
  },
  {
    "jid": "K021",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "正确对比低秩适配与Wanda式稀疏支持，以及Supra结合LoRA和预算匹配。"
  },
  {
    "jid": "K020",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "核心定位正确，但加入视觉搜索、长视频、时间定位及时间视觉Grounding等gold未支持细节。"
  },
  {
    "jid": "K004",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "分别覆盖求解环节生成形式程序与训练奖励环节逐步逻辑验证的关键差异。"
  },
  {
    "jid": "K028",
    "score": 0,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": true,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "核心机制正确，但“成功阈值维持选择压力”属gold未支持的具体机制信息。"
  },
  {
    "jid": "K047",
    "score": 2,
    "both_sides": true,
    "difference_correct": true,
    "hallucinated_or_unsupported": false,
    "refusal_or_empty": false,
    "missing_key_points": [],
    "reason": "覆盖SFA合并历史检查点与HAM按适配器相似度分组并剪枝缩放合并的关键差异。"
  }
]
