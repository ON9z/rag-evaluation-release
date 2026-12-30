
你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请判断： ...



你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请判断：

1) fidelity_ok：译文忠实表达原问题/子查询的疑问焦点、比较/差异/否定/条件？

2) entities_ok：原 text 中的专名/缩写/方法/数据集/数字等保留（允许必要英文复数/大小写差异）？

3) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？

4) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？

只输出 JSON 数组，每项恰好 7 键：{"id":"HP02","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：

[

 {

  "id": "HP18-S1",

  "text": "MMOA-RAG 在提升检索增强生成表现时采用的训练机制是什么？",

  "text_en": "What training mechanism does MMOA-RAG adopt when improving retrieval-augmented generation performance?"

 },

 {

  "id": "HP18-S2",

  "text": "Finetune-RAG 在提升检索增强生成表现时采用的训练机制是什么？",

  "text_en": "What training mechanism does Finetune-RAG adopt when improving retrieval-augmented generation performance?"

 },

 {

  "id": "HP19-S1",

  "text": "ZIP 中提示成分如何影响模型表现？",

  "text_en": "How do prompt components in ZIP affect model performance?"

 },

 {

  "id": "HP19-S2",

  "text": "心理学构念识别的五项提示策略评估中提示成分如何影响模型表现？",

  "text_en": "In the evaluation of five prompting strategies for psychological construct recognition, how do prompt components affect model performance?"

 },

 {

  "id": "HP20-S1",

  "text": "对 RAG 而言，查询级扰动实验如何用于判断系统适用性？",

  "text_en": "For RAG, how are query-level perturbation experiments used to determine system applicability?"

 },

 {

  "id": "HP20-S2",

  "text": "对 RAG 而言，不同 LLM 能力条件下检索贡献的分析如何用于判断系统适用性？",

  "text_en": "For RAG, how is the analysis of retrieval contribution under different LLM capability conditions used to determine system applicability?"

 },

 {

  "id": "HP21-S1",

  "text": "长上下文和 RAG 在长临床记录摘要与预测上的表现揭示了哪些长回应忠实性改进方向？",

  "text_en": "What directions for improving long-response faithfulness do the performance of long-context and RAG on long clinical record summarization and prediction reveal?"

 },

 {

  "id": "HP21-S2",

  "text": "长文档摘要中的幻觉位置分布揭示了哪些长回应忠实性改进方向？",

  "text_en": "What directions for improving long-response faithfulness does the hallucination position distribution in long-document summarization reveal?"

 },

 {

  "id": "HP23-S1",

  "text": "GLoSS 在利用用户历史改进 LLM 推荐时的核心机制是什么？",

  "text_en": "What is the core mechanism of GLoSS when using user history to improve LLM recommendation?"

 },

 {

  "id": "HP23-S2",

  "text": "IntuRec 在利用用户历史改进 LLM 推荐时的核心机制是什么？",

  "text_en": "What is the core mechanism of IntuRec when using user history to improve LLM recommendation?"

 },

 {

  "id": "HP25-S1",

  "text": "DualSpec 如何弥补物品表示压缩造成的推荐信息缺失？",

  "text_en": "How does DualSpec compensate for the missing recommendation information caused by item representation compression?"

 },

 {

  "id": "HP25-S2",

  "text": "CVGR^2 如何弥补物品表示压缩造成的推荐信息缺失？",

  "text_en": "How does CVGR^2 compensate for the missing recommendation information caused by item representation compression?"

 }

]



14:37


WorkBuddy
已完成 13s
[
{"id":"HP18-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"训练机制疑问焦点一致，MMOA-RAG保留，无增补"},
{"id":"HP18-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"训练机制疑问焦点一致，Finetune-RAG保留，无增补"},
{"id":"HP19-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"提示成分影响表现的问法忠实，ZIP保留"},
{"id":"HP19-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"五项策略与心理学构念识别均准确对应，无增补"},
{"id":"HP20-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"查询级扰动与系统适用性判断忠实对应"},
{"id":"HP20-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"LLM能力条件与检索贡献分析条件关系保留"},
{"id":"HP21-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"长上下文、RAG、临床记录摘要与预测均对应"},
{"id":"HP21-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"幻觉位置分布与长回应忠实性方向忠实对应"},
{"id":"HP23-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"核心机制焦点一致，GLoSS与LLM推荐保留"},
{"id":"HP23-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"核心机制焦点一致，IntuRec与LLM推荐保留"},
{"id":"HP25-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"弥补信息缺失的因果结构忠实，DualSpec保留"},
{"id":"HP25-S2","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"因果结构忠实，CVGR^2上标形式保留无增补"}
]








已消耗
0
Hy4.1 flash
14:37

把这几条的 id 和 reason 整理成 Excel

再抽查几条，看有没有漏译或前后对不上

把这几条整理成一份翻译审计报告

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






