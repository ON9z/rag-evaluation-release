
审计双语问题翻译质量



你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请判断：

1) fidelity_ok：译文忠实表达原问题/子查询的疑问焦点、比较/差异/否定/条件？

2) entities_ok：原 text 中的专名/缩写/方法/数据集/数字等保留（允许必要英文复数/大小写差异）？

3) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？

4) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？

只输出 JSON 数组，每项恰好 7 键：{"id":"HP02","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：

[

 {

  "id": "HP26-S1",

  "text": "Argument-Based Comparative Question Answering Evaluation Benchmark 如何检验 LLM 自动评价与人工判断一致性？",

  "text_en": "How does the Argument-Based Comparative Question Answering Evaluation Benchmark test the consistency between automatic LLM evaluation and human judgment?"

 },

 {

  "id": "HP26-S2",

  "text": "CUS-QA 如何检验 LLM 自动评价与人工判断一致性？",

  "text_en": "How does CUS-QA test the consistency between automatic LLM evaluation and human judgment?"

 },

 {

  "id": "HP28-S1",

  "text": "TaciTree 在多会话长对话中定位相关历史的机制是什么？",

  "text_en": "What is the mechanism by which TaciTree locates relevant history in multi-session long conversations?"

 },

 {

  "id": "HP28-S2",

  "text": "Memory-T1 在多会话长对话中定位相关历史的机制是什么？",

  "text_en": "What is the mechanism by which Memory-T1 locates relevant history in multi-session long conversations?"

 },

 {

  "id": "HP31-S1",

  "text": "DocBlocks 在改善文档翻译上下文利用的训练路径是什么？",

  "text_en": "What is the training path by which DocBlocks improves the use of context in document translation?"

 },

 {

  "id": "HP31-S2",

  "text": "You Are What You Train 在改善文档翻译上下文利用的训练路径是什么？",

  "text_en": "What is the training path by which You Are What You Train improves the use of context in document translation?"

 },

 {

  "id": "HP32-S1",

  "text": "KEEP 在融合患者数据的方式是什么？",

  "text_en": "What is the way KEEP fuses patient data?"

 },

 {

  "id": "HP32-S2",

  "text": "基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式是什么？",

  "text_en": "What is the way the multi-dataset transfer learning method based on gene expression knowledge graph fuses patient data?"

 },

 {

  "id": "HP37-S1",

  "text": "UniRec 采用什么模型结构组织方式来实现联合优化？",

  "text_en": "What model structure organization approach does UniRec adopt to achieve joint optimization?"

 },

 {

  "id": "HP37-S2",

  "text": "UniMixer-V2 采用什么模型结构组织方式来实现联合优化？",

  "text_en": "What model structure organization approach does UniMixer-V2 adopt to achieve joint optimization?"

 },

 {

  "id": "HP39-S1",

  "text": "Demystifying Long Chain-of-Thought Reasoning in LLMs 采用什么处理流程来获得可用于训练的长链思维推理轨迹？",

  "text_en": "What processing pipeline does Demystifying Long Chain-of-Thought Reasoning in LLMs adopt to obtain long chain-of-thought reasoning trajectories usable for training?"

 },

 {

  "id": "HP39-S2",

  "text": "CoT-Evo 采用什么处理流程来获得可用于训练的长链思维推理轨迹？",

  "text_en": "What processing pipeline does CoT-Evo adopt to obtain long chain-of-thought reasoning trajectories usable for training?"

 }

]



14:38


WorkBuddy
已完成 16s
[
{"id":"HP26-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"疑问焦点与专名、比较对象均准确保留"},
{"id":"HP26-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"CUS-QA及一致性检验焦点完整保留"},
{"id":"HP28-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"机制追问与多会话长对话限定一致"},
{"id":"HP28-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"Memory-T1与场景、机制焦点均忠实"},
{"id":"HP31-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"训练路径与上下文利用对象准确对应"},
{"id":"HP31-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"论文标题完整保留，问法无增补"},
{"id":"HP32-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"KEEP与融合患者数据焦点直接对应"},
{"id":"HP32-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"方法定语与患者数据融合焦点均保留"},
{"id":"HP37-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"UniRec、结构组织方式与联合优化均忠实"},
{"id":"HP37-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"UniMixer-V2及目标限定准确保留"},
{"id":"HP39-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"标题、处理流程与训练用途均无误"},
{"id":"HP39-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"CoT-Evo与长链思维轨迹焦点一致"}
]








已消耗
0
Hy4.1 flash
14:38

把这几条整理成一份翻译审计报告

再抽查几条，看有没有漏掉原文的限定

把这篇审计结果导出成 Excel

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






