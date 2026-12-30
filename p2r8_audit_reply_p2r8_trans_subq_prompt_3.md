
翻译审计任务：多条目质量评估



你是独立的跨语言翻译审计员。下面每条给出中文 text 与英文译文 text_en。请判断 fidelity_ok/entities_ok/no_added_answer/no_expansion；只输出 JSON 数组，每项恰好 7 键：{"id":"HP02-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：

[

 {

  "id": "HP18-S1",

  "text": "MMOA-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",

  "text_en": "How does the training mechanism adopted by MMOA-RAG differ when improving retrieval-augmented generation performance?"

 },

 {

  "id": "HP18-S2",

  "text": "Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",

  "text_en": "How does the training mechanism adopted by Finetune-RAG differ when improving retrieval-augmented generation performance?"

 },

 {

  "id": "HP19-S1",

  "text": "ZIP 在提示成分如何影响模型表现上有何异同？",

  "text_en": "What are the similarities and differences in ZIP regarding how prompt components affect model performance?"

 },

 {

  "id": "HP19-S2",

  "text": "心理学构念识别的五项提示策略评估在提示成分如何影响模型表现上有何异同？",

  "text_en": "What are the similarities and differences in the evaluation of five prompting strategies for psychological construct identification regarding how prompt components affect model performance?"

 },

 {

  "id": "HP20-S1",

  "text": "对 RAG 而言，查询级扰动实验在判断系统适用性时如何互补？",

  "text_en": "For RAG, how are query-level perturbation experiments complementary when judging system applicability?"

 },

 {

  "id": "HP20-S2",

  "text": "对 RAG 而言，不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？",

  "text_en": "For RAG, how is the analysis of retrieval contribution under different LLM capability conditions complementary when judging system applicability?"

 },

 {

  "id": "HP21-S1",

  "text": "长上下文和 RAG 在长临床记录摘要与预测上的表现共同揭示了哪些长回应忠实性改进方向？",

  "text_en": "What directions for improving long-response faithfulness are jointly revealed by the performance of long-context and RAG on long clinical record summarization and prediction?"

 },

 {

  "id": "HP21-S2",

  "text": "长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？",

  "text_en": "What directions for improving long-response faithfulness are jointly revealed by the hallucination position distribution in long-document summarization?"

 },

 {

  "id": "HP23-S1",

  "text": "GLoSS 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",

  "text_en": "How does the core mechanism of GLoSS differ when using user history to improve LLM recommendations?"

 },

 {

  "id": "HP23-S2",

  "text": "IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",

  "text_en": "How does the core mechanism of IntuRec differ when using user history to improve LLM recommendations?"

 },

 {

  "id": "HP25-S1",

  "text": "DualSpec在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",

  "text_en": "What are the key differences in how DualSpec compensates for the recommendation information loss caused by item representation compression?"

 },

 {

  "id": "HP25-S2",

  "text": "CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",

  "text_en": "What are the key differences in how CVGR^2 compensates for the recommendation information loss caused by item representation compression?"

 }

]



15:03


WorkBuddy
已完成 17s
[
{"id":"HP18-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"问法与术语准确对应，MMOA-RAG保留，无增补"},
{"id":"HP18-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"训练机制与比较语义一致，Finetune-RAG无误"},
{"id":"HP19-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"异同问法与提示成分译法准确，ZIP未改"},
{"id":"HP19-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"五项策略及构念识别均忠实，无额外信息"},
{"id":"HP20-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"查询级扰动与互补问法对应准确"},
{"id":"HP20-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"检索贡献与LLM能力条件译法忠实，无扩写"},
{"id":"HP21-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"长上下文、RAG及忠实性方向均准确对应"},
{"id":"HP21-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"幻觉位置分布与共同揭示语义一致"},
{"id":"HP23-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"核心机制与用户历史语义准确，GLoSS保留"},
{"id":"HP23-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"IntuRec实体无误，推荐场景译法忠实"},
{"id":"HP25-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"压缩致信息缺失与弥补关系准确，DualSpec保留"},
{"id":"HP25-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"CVGR^2写法保留，关键差异问法忠实"}
]








已消耗
0
Hy4.1 flash
15:03

把这几条的 issue 和 reason 整理成一份表

再抽查几条，看有没有译法偏差

把待审的这几条单独列出来给我看看

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






