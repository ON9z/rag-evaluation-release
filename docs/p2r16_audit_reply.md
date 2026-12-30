
翻译审计任务：对比模型机制差异



你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请逐条判断：

1) fidelity_ok：译文忠实表达原问题的疑问焦点、比较/差异/否定/条件？

2) entities_ok：原 text 中的专名/缩写/方法/模型/数据集名/数字/符号保留（允许必要英文复数/大小写差异）？

3) negation_ok：否定/排除/条件限定未被改变？

4) numbers_ok：数字、数量、版本、符号未增删改？

5) operator_relation_ok：比较/差异/互补/结合/限定等关系方向保持？

6) semantic_inversion：译文是否与原文语义反转（true/false）？

7) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？

8) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？

9) critical_error：是否存在任一 critical error——实体/专名/缩写/数字/符号缺失或改变、否定/数量/操作词/比较关系错误、原文↔译文语义反转、加入答案或原文没有的事实/限定？有则 true 并在 issue 写 critical:<类型>；仅轻微措辞差异则 false。

只输出一个 JSON 数组，每项恰好 12 键：{"id":"HQ32","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"<=40字"}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待审条目：

[

 {

  "id": "HQ32",

  "text": "AME-TS与稀疏MoE奖励模型在专家路由的训练引导方式上有何不同？",

  "text_en": "How do AME-TS and sparse MoE reward models differ in the training guidance method for expert routing?"

 },

 {

  "id": "HQ33",

  "text": "SSEU-Bench提出的Chain-of-Thought与TCD在提升LALMs音频理解的作用环节上有何不同？",

  "text_en": "How do the Chain-of-Thought proposed by SSEU-Bench and TCD differ in the stage at which they improve LALMs' audio understanding?"

 },

 {

  "id": "HQ34",

  "text": "SFPF与HILL在生成越狱输入时所利用的信息有何不同？",

  "text_en": "How do SFPF and HILL differ in the information they utilize when generating jailbreak inputs?"

 },

 {

  "id": "HQ35",

  "text": "ApolloPFN与TabPFN-TS在把时间序列预测适配为PFN方面有何不同？",

  "text_en": "How do ApolloPFN and TabPFN-TS differ in adapting time series forecasting to PFN?"

 },

 {

  "id": "HQ36",

  "text": "MedVista3D与COLIPRI在处理放射学报告文本差异方面采用何种不同机制？",

  "text_en": "What different mechanisms do MedVista3D and COLIPRI adopt in handling textual differences in radiology reports?"

 },

 {

  "id": "HQ38",

  "text": "GTM与MIRA在应对时间分辨率差异方面采用了何种不同机制？",

  "text_en": "What different mechanisms do GTM and MIRA adopt in addressing temporal resolution differences?"

 },

 {

  "id": "HQ39",

  "text": "J2攻击者与LogiBreak在突破LLM安全限制的策略上有何不同？",

  "text_en": "How do the J2 attacker and LogiBreak differ in strategies for bypassing LLM safety restrictions?"

 },

 {

  "id": "HQ40",

  "text": "Bastion与PASTree在控制树状候选验证成本方面采用了何种不同机制？",

  "text_en": "What different mechanisms do Bastion and PASTree adopt in controlling the cost of tree-structured candidate verification?"

 }

]



02:29


WorkBuddy
已完成 17s
[
{"id":"HQ32","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"专名与差异比较焦点均准确保留"},
{"id":"HQ33","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"作用环节与所属关系翻译忠实"},
{"id":"HQ34","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"信息差异与越狱输入语境一致"},
{"id":"HQ35","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"适配方向时间序列预测到PFN未变"},
{"id":"HQ36","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"机制差异与放射学报告对象保留"},
{"id":"HQ38","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"时间分辨率差异与应对关系准确"},
{"id":"HQ39","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"J2攻击者及安全限制突破策略忠实"},
{"id":"HQ40","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"树状候选验证成本控制关系未改"}
]








已消耗
0
Hy4.1 flash
02:29

把这几条的 issue 和 reason 整理成一份文档

再抽查几条，看有没有语义反转

按这个标准把全文再扫一遍

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





Hy4.1 flash


内容由 AI 生成，请核实重要信息






