
设定多文档问答出题角色



你是多文档问答出题人...
﻿

23:03


WorkBuddy
已完成 1m53s
json

[
  {
    "pid": "P2R24C016",
    "usable": true,
    "query": "PriorPair 与 CoVE 对视频语言模型答案可靠性的检验，共同揭示了视觉证据与模型得分之间的什么关系？",
    "answer": "PriorPair 把与先验一致的事件和语义匹配但违背先验的对应事件配对，借此检验模型在视觉证据与语义预期冲突时是否仍按预期作答；CoVE 则改动视频中影响答案的对象、外观和场景文字而保留其余内容，比较微调前后在原题与改动版本上的表现，发现接触原题会提高原题得分却降低改动版本得分。两者共同表明，视频语言模型的回答与基准得分可能由语义先验或题目记忆支撑，而非随视觉证据变化，因此高分并不等于真正理解了视频内容。",
    "quote1": "pairs prior-aligned events with semantically matched but prior-conflicting counterparts",
    "quote2": "modifying answer-critical objects, appearance, and scene text",
    "note": ""
  },
  {
    "pid": "P2R24C002",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别针对模态角色区分与不规则采样，仅有时间序列基础模型的宽泛主题重合，无共同评价维度或直接对照"
  },
  {
    "pid": "P2R24C012",
    "usable": true,
    "query": "VIRF 与 JEPA 世界模型在具身规划中提升可靠性的核心机制有何差异？",
    "answer": "VIRF 依托形式化安全本体，由确定性的逻辑导师向大语言模型规划器提供因果与教学反馈，使规划器能够修复不安全计划而非仅拒绝执行；JEPA 世界模型则在潜变量预测之外引入逆动力学与状态对齐，由状态对齐把连续表征锚定到对应的物理构型与运动，使表征保留与机器人控制相关的信息。前者以符号化安全约束引导规划修复，后者以物理状态约束塑造潜表征，二者从不同层面补足学习式规划缺少显式依据的问题。",
    "quote1": "provides causal and pedagogical feedback to an LLM planner",
    "quote2": "augments latent prediction with inverse dynamics (IDM) and state alignment (SA)",
    "note": ""
  },
  {
    "pid": "P2R24C005",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇实证在线肌电解码中联邦学习的性能张力，另一篇设计安全激励与差分隐私框架，仅宽泛主题重合，无共同维度"
  }
]







已消耗
0
Hy4.1 flash
23:05

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






