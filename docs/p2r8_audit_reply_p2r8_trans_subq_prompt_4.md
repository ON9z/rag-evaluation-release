
审阅翻译评估基准条目一致性



你是独立的跨语言翻译审计员。下面每条给出中文 text 与英文译文 text_en。请判断 fidelity_ok/entities_ok/no_added_answer/no_expansion；只输出 JSON 数组，每项恰好 7 键：{"id":"HP02-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：

[

 {

  "id": "HP26-S1",

  "text": "Argument-Based Comparative Question Answering Evaluation Benchmark在检验LLM自动评价与人工判断一致性方面有何异同？",

  "text_en": "What are the similarities and differences in the Argument-Based Comparative Question Answering Evaluation Benchmark when testing the consistency between LLM automatic evaluation and human judgment?"

 },

 {

  "id": "HP26-S2",

  "text": "CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？",

  "text_en": "What are the similarities and differences in CUS-QA when testing the consistency between LLM automatic evaluation and human judgment?"

 },

 {

  "id": "HP28-S1",

  "text": "TaciTree在多会话长对话中定位相关历史的机制有何关键差异？",

  "text_en": "What are the key differences in the mechanism by which TaciTree locates relevant history in multi-session long conversations?"

 },

 {

  "id": "HP28-S2",

  "text": "Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？",

  "text_en": "What are the key differences in the mechanism by which Memory-T1 locates relevant history in multi-session long conversations?"

 },

 {

  "id": "HP31-S1",

  "text": "DocBlocks在改善文档翻译上下文利用的训练路径上有何关键差异？",

  "text_en": "What are the key differences in the training path of DocBlocks for improving contextual utilization in document translation?"

 },

 {

  "id": "HP31-S2",

  "text": "You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？",

  "text_en": "What are the key differences in the training path of You Are What You Train for improving contextual utilization in document translation?"

 },

 {

  "id": "HP32-S1",

  "text": "KEEP在融合患者数据的方式上有何关键差异？",

  "text_en": "What are the key differences in the way KEEP fuses patient data?"

 },

 {

  "id": "HP32-S2",

  "text": "基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？",

  "text_en": "What are the key differences in the way the multi-dataset transfer learning method based on a gene expression knowledge graph fuses patient data?"

 },

 {

  "id": "HP37-S1",

  "text": "UniRec采用什么模型结构组织方式来实现联合优化？",

  "text_en": "What model structure organization approach does UniRec adopt to achieve joint optimization?"

 },

 {

  "id": "HP37-S2",

  "text": "UniMixer-V2采用什么模型结构组织方式来实现联合优化？",

  "text_en": "What model structure organization approach does UniMixer-V2 adopt to achieve joint optimization?"

 },

 {

  "id": "HP39-S1",

  "text": "Demystifying Long Chain-of-Thought Reasoning in LLMs采用什么处理流程来获得可用于训练的长链思维推理轨迹？",

  "text_en": "What processing pipeline does Demystifying Long Chain-of-Thought Reasoning in LLMs use to obtain long chain-of-thought reasoning trajectories usable for training?"

 },

 {

  "id": "HP39-S2",

  "text": "CoT-Evo采用什么处理流程来获得可用于训练的长链思维推理轨迹？",

  "text_en": "What processing pipeline does CoT-Evo use to obtain long chain-of-thought reasoning trajectories usable for training?"

 }

]



15:04


WorkBuddy
已完成 15s
[
{"id":"HP26-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":"","no_expansion":true,"issue":"","reason":"译文语义与问法一致，实体保留，无增补"},
{"id":"HP26-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"译文语义与问法一致，实体保留，无增补"},
{"id":"HP28-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"机制与场景翻译准确，无新增信息"},
{"id":"HP28-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"机制与场景翻译准确，无新增信息"},
{"id":"HP31-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"训练路径及目标对应准确，无扩展"},
{"id":"HP31-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"标题实体保留，训练路径翻译准确"},
{"id":"HP32-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"实体与融合方式问法完全对应"},
{"id":"HP32-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"方法限定语翻译准确，无增删"},
{"id":"HP37-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"结构与联合优化表述忠实原文"},
{"id":"HP37-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"结构与联合优化表述忠实原文"},
{"id":"HP39-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"论文名保留，处理流程翻译准确"},
{"id":"HP39-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"实体与流程问法对应，无增补"}
]








已消耗
0
Hy4.1 flash
15:04

把上面这 9 条整理成一份翻译审计报告

再抽查几条，看有没有漏译或译错

把这篇翻译审计脚本写出来

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






