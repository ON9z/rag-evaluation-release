# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果信息不足以完整回答，用自然的表述说明不确定（例如“我无法确认…”），不要提及作答依据、材料、检索、系统提示或编号。
> 3) 若未提供 passages：依据你已有的知识尽力作答，同样用自然表述，不要提及是否提供了材料或检索。
> 4) 不要提及“检索/passages 编号/系统提示/材料/模型”；不要输出无关内容。
> 5) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ09",
>   "question": "Recurrent-KIF与RegCL在持续学习中的知识融合依据上有何不同？",
>   "passages": []
>  },
>  {
>   "pid": "HQ10",
>   "question": "Response Attack与HILL在构造越狱攻击输入时的核心组织方式有何不同？",
>   "passages": []
>  },
>  {
>   "pid": "HQ11",
>   "question": "SMoE-VAE的无监督路由与RoMA的路由训练分别依赖什么信息来确定专家分配？",
>   "passages": []
>  },
>  {
>   "pid": "HQ12",
>   "question": "PS-LoRA与CoPre-MoE在持续学习中整合历史参数的方式有何不同？",
>   "passages": []
>  },
>  {
>   "pid": "HQ13",
>   "question": "SEMPO的energy-aware spectral decomposition模块与spectral predictability Ω在时间序列预测中的用途有何不同？",
>   "passages": []
>  },
>  {
>   "pid": "HQ14",
>   "question": "HAM与采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式有何不同？",
>   "passages": []
>  }
> ]

---

## 顾问答复

[
  {"pid":"HQ09","answer":"Recurrent-KIF更强调在任务序列上递归地依据新旧模型间可共享的参数或表示一致性来融合知识；RegCL主要依据旧任务的重要性或输出一致性施加正则约束，限制新任务更新以避免遗忘，而不是显式递归合并多个任务模型。"},
  {"pid":"HQ10","answer":"Response Attack以模型生成的响应为核心来组织攻击输入，利用或改写响应作为诱导条件；HILL则把有害意图拆成渐进、分步或多轮的子请求，以更接近人类对话推进的方式组织攻击输入。"},
  {"pid":"HQ11","answer":"SMoE-VAE的无监督路由不依赖任务或类别标签，主要根据输入的潜空间表示以及重构、负载均衡等目标学习专家分配；RoMA的路由训练依赖任务身份、任务标签或任务相关表示等监督信息，把不同任务的输入导向相应专家。"},
  {"pid":"HQ12","answer":"PS-LoRA倾向于在共享的LoRA参数空间内通过叠加、投影或合并来整合历史任务的更新；CoPre-MoE则以多个专家参数保留历史知识，并通过门控路由在新旧专家间选择或组合，而不是把历史更新直接融进同一低秩参数矩阵。"},
  {"pid":"HQ13","answer":"SEMPO的energy-aware spectral decomposition模块是预测模型内部的表示处理模块，按谱能量自适应划分或加权频带以服务后续预测；spectral predictability Ω是衡量各频率分量可预测性的指标或先验，用于判断哪些谱成分值得建模或评估预测难度，本身不直接执行分解。"},
  {"pid":"HQ14","answer":"HAM通过多个适配器或超网络生成的任务特定适配器并按任务路由、组合来分布式组织任务知识；采用closed-form drift compensation的单适配器方案则把所有任务知识累积在一个共享适配器中，再用解析估计的漂移项校正更新后旧任务输出的偏移。"}
]
