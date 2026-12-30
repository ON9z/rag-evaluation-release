你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请逐条判断：
1) fidelity_ok：译文忠实表达原问题/子查询的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/模型/数据集名/数字/符号保留（允许必要英文复数/大小写差异）？
3) negation_ok：否定/排除/条件限定未被改变？
4) numbers_ok：数字、数量、版本、符号未增删改？
5) operator_relation_ok：比较/差异/互补/结合/限定等关系方向保持？
6) semantic_inversion：译文是否与原文语义反转（true/false）？
7) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
8) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
9) critical_error：是否存在任一 critical error——实体/专名/缩写/数字/符号缺失或改变、否定/数量/操作词/比较关系错误、原文↔译文语义反转、加入答案或原文没有的事实/限定？有则 true 并在 issue 写 critical:<类型>；仅轻微措辞差异则 false。
只输出一个 JSON 数组，每项恰好 12 键：{"id":"HQ01-S1","fidelity_ok":true,"entities_ok":true,"negation_ok":true,"numbers_ok":true,"operator_relation_ok":true,"semantic_inversion":false,"no_added_answer":true,"no_expansion":true,"critical_error":false,"issue":"","reason":"<=40字"}。顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待审条目：
[
 {
  "id": "HQ09-S1",
  "text": "Recurrent-KIF 在持续学习中的知识融合依据是什么？",
  "text_en": "What is the basis for Recurrent-KIF's knowledge fusion in continual learning?"
 },
 {
  "id": "HQ09-S2",
  "text": "RegCL 在持续学习中的知识融合依据是什么？",
  "text_en": "What is the basis for RegCL's knowledge fusion in continual learning?"
 },
 {
  "id": "HQ10-S1",
  "text": "Response Attack 在构造越狱攻击输入时的核心组织方式是什么？",
  "text_en": "What is the core organizational approach of Response Attack when constructing jailbreak attack inputs?"
 },
 {
  "id": "HQ10-S2",
  "text": "HILL 在构造越狱攻击输入时的核心组织方式是什么？",
  "text_en": "What is the core organizational approach of HILL when constructing jailbreak attack inputs?"
 },
 {
  "id": "HQ11-S1",
  "text": "SMoE-VAE 的无监督路由依赖什么信息来确定专家分配？",
  "text_en": "What information does SMoE-VAE's unsupervised routing rely on to determine expert assignment?"
 },
 {
  "id": "HQ11-S2",
  "text": "RoMA 的路由训练依赖什么信息来确定专家分配？",
  "text_en": "What information does RoMA's routing training rely on to determine expert assignment?"
 },
 {
  "id": "HQ12-S1",
  "text": "PS-LoRA 在持续学习中整合历史参数的方式是什么？",
  "text_en": "What is the way PS-LoRA integrates historical parameters in continual learning?"
 },
 {
  "id": "HQ12-S2",
  "text": "CoPre-MoE 在持续学习中整合历史参数的方式是什么？",
  "text_en": "What is the way CoPre-MoE integrates historical parameters in continual learning?"
 },
 {
  "id": "HQ13-S1",
  "text": "SEMPO 的 energy-aware spectral decomposition 模块在时间序列预测中的用途是什么？",
  "text_en": "What is the purpose of SEMPO's energy-aware spectral decomposition module in time series forecasting?"
 },
 {
  "id": "HQ13-S2",
  "text": "spectral predictability Ω 在时间序列预测中的用途是什么？",
  "text_en": "What is the purpose of spectral predictability Ω in time series forecasting?"
 },
 {
  "id": "HQ14-S1",
  "text": "HAM 在持续学习中组织任务知识的方式是什么？",
  "text_en": "What is the way HAM organizes task knowledge in continual learning?"
 },
 {
  "id": "HQ14-S2",
  "text": "采用closed-form drift compensation的单适配器方案在持续学习中组织任务知识的方式是什么？",
  "text_en": "What is the way the single-adapter scheme using closed-form drift compensation organizes task knowledge in continual learning?"
 }
]
