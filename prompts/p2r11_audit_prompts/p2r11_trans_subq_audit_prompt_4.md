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
  "id": "HQ21-S1",
  "text": "VisCo在诱导模型产生有害响应时利用的上下文信号是什么？",
  "text_en": "What contextual signal does VisCo utilize when inducing the model to produce harmful responses?"
 },
 {
  "id": "HQ21-S2",
  "text": "Response Attack在诱导模型产生有害响应时利用的上下文信号是什么？",
  "text_en": "What contextual signal does Response Attack utilize when inducing the model to produce harmful responses?"
 },
 {
  "id": "HQ22-S1",
  "text": "SFA在持续学习中通过合并参数缓解遗忘的实现路径是什么？",
  "text_en": "What is the implementation path of SFA in alleviating forgetting by merging parameters in continual learning?"
 },
 {
  "id": "HQ22-S2",
  "text": "HAM在持续学习中通过合并参数缓解遗忘的实现路径是什么？",
  "text_en": "What is the implementation path of HAM in alleviating forgetting by merging parameters in continual learning?"
 },
 {
  "id": "HQ24-S1",
  "text": "LoRA/QLoRA在参数高效微调中的适配策略是什么？",
  "text_en": "What is the adaptation strategy of LoRA/QLoRA in parameter-efficient fine-tuning?"
 },
 {
  "id": "HQ24-S2",
  "text": "Super/Supra在参数高效微调中的适配策略是什么？",
  "text_en": "What is the adaptation strategy of Super/Supra in parameter-efficient fine-tuning?"
 },
 {
  "id": "HQ25-S1",
  "text": "MIRAGE在越狱攻击构造上的核心机制是什么？",
  "text_en": "What is the core mechanism of MIRAGE in constructing jailbreak attacks?"
 },
 {
  "id": "HQ25-S2",
  "text": "X-Teaming Evolutionary M2S在越狱攻击构造上的核心机制是什么？",
  "text_en": "What is the core mechanism of X-Teaming Evolutionary M2S in constructing jailbreak attacks?"
 },
 {
  "id": "HQ26-S1",
  "text": "训练无关不确定性引导在多模态视觉任务中的方法定位是什么？",
  "text_en": "What is the methodological positioning of training-free uncertainty guidance in multimodal vision tasks?"
 },
 {
  "id": "HQ26-S2",
  "text": "REVEAL在多模态视觉任务中的方法定位是什么？",
  "text_en": "What is the methodological positioning of REVEAL in multimodal vision tasks?"
 },
 {
  "id": "HQ27-S1",
  "text": "LLM-as-formalizer将形式化或形式验证置于流程的什么环节？",
  "text_en": "At what stage in the process does LLM-as-formalizer place formalization or formal verification?"
 },
 {
  "id": "HQ27-S2",
  "text": "LogicReward将形式化或形式验证置于流程的什么环节？",
  "text_en": "At what stage in the process does LogicReward place formalization or formal verification?"
 }
]
