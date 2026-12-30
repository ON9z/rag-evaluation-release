# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
> 1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
> 2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果 passages 信息不足以完整回答，明确说明“给定材料不足以确认…”，可给出基于材料的有限结论。若 passages 为空（未提供材料）：依据你已有的知识尽力作答，并明确这是无材料回答。
> 3) 不要提及“检索/passages 编号/系统提示/模型”；不要输出无关内容。
> 4) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。
> 
> 待回答条目：
> [
>  {
>   "pid": "HQ01",
>   "question": "DSVD 与 HaluNet 在处理大语言模型生成幻觉时所依赖的核心机制有何不同？",
>   "passages": []
>  },
>  {
>   "pid": "HQ02",
>   "question": "Seed-Prover 与 EconProver 在自动定理证明的测试时推理策略设计上有何不同？",
>   "passages": []
>  },
>  {
>   "pid": "HQ03",
>   "question": "GeoGraph 与 Hierarchical geometric deep learning 在利用图结构处理分子构象与动力学信息时有何不同侧重？",
>   "passages": []
>  },
>  {
>   "pid": "HQ04",
>   "question": "R2F 与 VKCR 在实现参数高效遗忘时的核心机制有何不同？",
>   "passages": []
>  },
>  {
>   "pid": "HQ06",
>   "question": "SGTM 与 RLCP 在通过梯度操作实现知识移除时有何不同？",
>   "passages": []
>  },
>  {
>   "pid": "HQ07",
>   "question": "AttentionGS 与 Sparse-View 3D Gaussian Splatting in the Wild 在降低三维高斯泼溅对理想输入条件依赖时采用的核心机制有何不同？",
>   "passages": []
>  },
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
  {
    "pid": "HQ01",
    "answer": "无材料回答：DSVD通常是在解码生成阶段用动态自验证/一致性检验来干预并抑制幻觉；HaluNet更偏向训练或附加检测网络，利用模型内部表示、不确定性等判别幻觉并过滤，属于检测器路线。确切实现因无材料不能完全确认。"
  },
  {
    "pid": "HQ02",
    "answer": "无材料回答：Seed-Prover偏重验证器引导的多轮证明搜索与迭代修正，包括子目标分解、候选证明筛选和回溯；EconProver更强调成本/预算约束下的选择性搜索与提前停止，以减少无效推理。具体测试时策略细节不足以完全确认。"
  },
  {
    "pid": "HQ03",
    "answer": "无材料回答：GeoGraph侧重把分子构象显式建成几何图，用原子、键和空间邻接及距离/角度等图消息传递编码局部几何；层次几何深度学习侧重多尺度层级聚合（如原子—片段—宏观构象），以捕捉长程和动力学多尺度结构。"
  },
  {
    "pid": "HQ04",
    "answer": "无材料回答：R2F倾向通过低秩/参数化重写或投影，把遗忘更新限制在参数高效子空间并定向擦除；VKCR更偏向在知识表示/值空间做对比校准与约束，使遗忘知识与保留知识分离。具体更新式因材料缺失不能确认。"
  },
  {
    "pid": "HQ06",
    "answer": "无材料回答：SGTM更偏向筛选、掩蔽或重加权与遗忘目标相关的敏感梯度来削弱知识；RLCP更偏向带约束的低秩/正则化梯度投影，使更新处于较少破坏保留知识的子空间。具体梯度算子差异不足以确认。"
  },
  {
    "pid": "HQ07",
    "answer": "无材料回答：AttentionGS侧重用注意力/可见性信息指导高斯增密、剪枝或筛选，抑制稀疏视角下的漂浮物和背景伪影；Sparse-View 3D Gaussian Splatting in the Wild更侧重用单目深度/法线等鲁棒先验及野外拍摄训练管线补足稀疏视角的几何约束。"
  },
  {
    "pid": "HQ09",
    "answer": "无材料回答：Recurrent-KIF更依赖循环/序列式参数整合，把新知识逐步递归融合进已有表示；RegCL更依赖正则化约束和功能保持（如参数重要性、输出一致性）决定可融合与需保留的知识。"
  },
  {
    "pid": "HQ10",
    "answer": "无材料回答：Response Attack通常先围绕目标回复构造或优化响应内容，再反推/诱导模型生成该响应，攻击输入由目标响应组织；HILL更偏分层、多步组织，把有害目标拆成层级子任务或隐蔽上下文并分步拼接以绕过拒绝。"
  },
  {
    "pid": "HQ11",
    "answer": "无材料回答：SMoE-VAE的无监督路由主要依据输入重建/ELBO或潜表示相似度自行学习专家分配，不需要专家标签；RoMA的路由训练通常依赖额外的路由监督、奖励或任务/模态信息来校准专家选择。具体监督来源不足以确认。"
  },
  {
    "pid": "HQ12",
    "answer": "无材料回答：PS-LoRA更偏把不同阶段学到的低秩增量投影/合并到共享参数子空间，以参数融合方式保持历史知识；CoPre-MoE更偏用专家化/混合专家模块保存历史参数，并通过路由在持续预训练中按输入调用旧专家。"
  },
  {
    "pid": "HQ13",
    "answer": "无材料回答：SEMPO的energy-aware spectral decomposition是模型内表示/建模模块，按频谱能量把时间序列分解为不同成分供预测器使用；spectral predictability Ω是衡量序列频谱可预测性的指标/特性，用于判断或加权预测难度，而不是直接分解输入。"
  },
  {
    "pid": "HQ14",
    "answer": "无材料回答：HAM更偏把任务知识组织成可分离的模块或由超网络生成的任务专用适配器，形成模块化记忆并按任务调用；采用closed-form drift compensation的单适配器方案把所有任务压入同一共享适配器，再用闭式漂移补偿修正共享参数偏移。"
  }
]
