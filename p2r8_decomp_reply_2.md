
你是比较型检索问题的分解器。下面每个条目给出一个中文比较型 query。请为每个 query 先识别...



你是比较型检索问题的分解器。下面每个条目给出一个中文比较型 query。请为每个 query 先识别其关系类型与共同比较/互补轴，再分解为恰好 2 个中文子查询 s1、s2。

严格规则：

1) 先识别原 query 的 relation_type（枚举：comparison / complement / synthesis / other）与共同比较轴或互补轴 axis（<=30字）；

2) s1 对应原 query 中**先提及**的一侧对象/方面，s2 对应**后提及**的一侧；保持原 query 首次提及顺序；

3) s1 和 s2 都必须保留原 query 的**共同比较/互补/结合关系与共同轴**（例如“在 X 维度上有何不同/如何互补/结合后共同揭示什么”），两子查询必须能在同一关系维度上组合回答原问题；**不得把相互关联的比较/互补/综合问题改写成互不相关的独立问题**；

4) 每个子查询必须是单一、自然、自包含的中文问句：恰好一个问号且位于句末，不得含句号/分号/换行；不得使用“第一种/第二种/这两种/这两类/前者/后者”等依赖上下文指代；无法点名时保留原 query 已有描述性对象，不得编造/猜测新名称；

5) 保留原 query 的实体专名、方法/模型/数据集名、数字与限定关系；不得点名原 query 中没有出现的方法/数据集/模型/名称；不得引入外部知识、事实、结论、数字、理由或证据；不得回答原问题；不得添加检索关键词、同义词、query expansion 或额外限定；

6) 只做分解，不输出解释。只输出一个 ```json 代码块，顶层数组；每个输入 pid 恰一个对象，顺序与输入一致；对象恰好 5 键：{"pid":"HP02","relation_type":"comparison","axis":"...","s1":"...","s2":"..."}。不要输出其他文字。

下面是要分解的 query：

[

 {

  "pid": "HP18",

  "query": "MMOA-RAG 与 Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？"

 },

 {

  "pid": "HP19",

  "query": "ZIP 与心理学构念识别的五项提示策略评估，在提示成分如何影响模型表现上有何异同？"

 },

 {

  "pid": "HP20",

  "query": "对 RAG 而言，查询级扰动实验与不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？"

 },

 {

  "pid": "HP21",

  "query": "长上下文和 RAG 在长临床记录摘要与预测上的表现与长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？"

 },

 {

  "pid": "HP23",

  "query": "GLoSS 与 IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？"

 },

 {

  "pid": "HP25",

  "query": "DualSpec与CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？"

 },

 {

  "pid": "HP26",

  "query": "Argument-Based Comparative Question Answering Evaluation Benchmark与CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？"

 },

 {

  "pid": "HP28",

  "query": "TaciTree与Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？"

 },

 {

  "pid": "HP31",

  "query": "DocBlocks与You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？"

 },

 {

  "pid": "HP32",

  "query": "KEEP与基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？"

 },

 {

  "pid": "HP37",

  "query": "UniRec与UniMixer-V2分别采用什么模型结构组织方式来实现联合优化？"

 },

 {

  "pid": "HP39",

  "query": "Demystifying Long Chain-of-Thought Reasoning in LLMs与CoT-Evo分别采用什么处理流程来获得可用于训练的长链思维推理轨迹？"

 }

]



14:58


WorkBuddy
已完成 32s
json

[
  {
    "pid": "HP18",
    "relation_type": "comparison",
    "axis": "提升检索增强生成表现的训练机制",
    "s1": "MMOA-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",
    "s2": "Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？"
  },
  {
    "pid": "HP19",
    "relation_type": "comparison",
    "axis": "提示成分如何影响模型表现",
    "s1": "ZIP 在提示成分如何影响模型表现上有何异同？",
    "s2": "心理学构念识别的五项提示策略评估在提示成分如何影响模型表现上有何异同？"
  },
  {
    "pid": "HP20",
    "relation_type": "complement",
    "axis": "判断系统适用性",
    "s1": "对 RAG 而言，查询级扰动实验在判断系统适用性时如何互补？",
    "s2": "对 RAG 而言，不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？"
  },
  {
    "pid": "HP21",
    "relation_type": "synthesis",
    "axis": "长回应忠实性改进方向",
    "s1": "长上下文和 RAG 在长临床记录摘要与预测上的表现共同揭示了哪些长回应忠实性改进方向？",
    "s2": "长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？"
  },
  {
    "pid": "HP23",
    "relation_type": "comparison",
    "axis": "利用用户历史改进LLM推荐的核心机制",
    "s1": "GLoSS 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",
    "s2": "IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？"
  },
  {
    "pid": "HP25",
    "relation_type": "comparison",
    "axis": "弥补物品表示压缩造成的推荐信息缺失",
    "s1": "DualSpec在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",
    "s2": "CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？"
  },
  {
    "pid": "HP26",
    "relation_type": "comparison",
    "axis": "检验LLM自动评价与人工判断一致性",
    "s1": "Argument-Based Comparative Question Answering Evaluation Benchmark在检验LLM自动评价与人工判断一致性方面有何异同？",
    "s2": "CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？"
  },
  {
    "pid": "HP28",
    "relation_type": "comparison",
    "axis": "多会话长对话中定位相关历史的机制",
    "s1": "TaciTree在多会话长对话中定位相关历史的机制有何关键差异？",
    "s2": "Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？"
  },
  {
    "pid": "HP31",
    "relation_type": "comparison",
    "axis": "改善文档翻译上下文利用的训练路径",
    "s1": "DocBlocks在改善文档翻译上下文利用的训练路径上有何关键差异？",
    "s2": "You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？"
  },
  {
    "pid": "HP32",
    "relation_type": "comparison",
    "axis": "融合患者数据的方式",
    "s1": "KEEP在融合患者数据的方式上有何关键差异？",
    "s2": "基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？"
  },
  {
    "pid": "HP37",
    "relation_type": "comparison",
    "axis": "实现联合优化的模型结构组织方式",
    "s1": "UniRec采用什么模型结构组织方式来实现联合优化？",
    "s2": "UniMixer-V2采用什么模型结构组织方式来实现联合优化？"
  },
  {
    "pid": "HP39",
    "relation_type": "comparison",
    "axis": "获得可用于训练的长链思维推理轨迹的处理流程",
    "s1": "Demystifying Long Chain-of-Thought Reasoning in LLMs采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
    "s2": "CoT-Evo采用什么处理流程来获得可用于训练的长链思维推理轨迹？"
  }
]







已消耗
0
Hy4.1 flash
14:58

把上面这 10 条整理成一张表导出 Excel

再给几条合成类型的 query，按同样规则分解

s1 和 s2 的表述再精简一点，控制在 10 字以内

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






