你是中文问答助手。请根据下面每个条目的 question 与给定 passages 回答问题。要求：
1) 用中文给出简明、直接的比较性答案，覆盖问题中比较的两侧与关键差异/关系；不要泛泛而谈。
2) 若提供了 passages：只依据 passages 中可核对的信息作答，不要编造 passages 没有的事实/数字/名称；如果信息不足以完整回答，用自然的表述说明不确定（例如“我无法确认…”），不要提及作答依据、材料、检索、系统提示或编号。
3) 若未提供 passages：依据你已有的知识尽力作答，同样用自然表述，不要提及是否提供了材料或检索。
4) 不要提及“检索/passages 编号/系统提示/材料/模型”；不要输出无关内容。
5) 只输出一个 JSON 数组，每项恰好 2 键 {"pid":"HQ01","answer":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待回答条目：
[
 {
  "pid": "HQ20",
  "question": "PerMU与基于损失曲率分解的权重编辑在移除模型知识或记忆的范围上有何关键差异？",
  "passages": []
 },
 {
  "pid": "HQ22",
  "question": "SFA与HAM在持续学习中通过合并参数缓解遗忘的实现路径有何关键差异？",
  "passages": []
 },
 {
  "pid": "HQ24",
  "question": "LoRA/QLoRA与Super/Supra在参数高效微调中的适配策略有何关键差异？",
  "passages": []
 },
 {
  "pid": "HQ25",
  "question": "MIRAGE与X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制有何不同？",
  "passages": []
 },
 {
  "pid": "HQ26",
  "question": "训练无关不确定性引导与REVEAL在多模态视觉任务中的方法定位有何不同？",
  "passages": []
 },
 {
  "pid": "HQ27",
  "question": "LLM-as-formalizer与LogicReward分别将形式化或形式验证置于流程的什么环节？",
  "passages": []
 }
]
