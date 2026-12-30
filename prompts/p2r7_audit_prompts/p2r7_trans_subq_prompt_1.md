你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请判断：
1) fidelity_ok：译文忠实表达原问题/子查询的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/数据集/数字等保留（允许必要英文复数/大小写差异）？
3) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
4) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
只输出 JSON 数组，每项恰好 7 键：{"id":"HP02","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：
[
 {
  "id": "HP02-S1",
  "text": "基因疾病关联预测中链接预测与节点对分类的比较在结论侧重点上是什么？",
  "text_en": "In gene-disease association prediction, what is the focus of the conclusions in the comparison between link prediction and node pair classification?"
 },
 {
  "id": "HP02-S2",
  "text": "知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较在结论侧重点上是什么？",
  "text_en": "In knowledge graph link prediction, what is the focus of the conclusions in the comparison of GCAT with rule-based methods and neural embedding models?"
 },
 {
  "id": "HP03-S1",
  "text": "长链推理中的奖励塑形与可验证奖励信号在平衡推理准确性与链长时采用什么奖励设计？",
  "text_en": "In long-chain reasoning, what reward design do reward shaping and verifiable reward signals adopt when balancing reasoning accuracy and chain length?"
 },
 {
  "id": "HP03-S2",
  "text": "Think When You Need 方法在平衡推理准确性与链长时采用什么奖励设计？",
  "text_en": "What reward design does the Think When You Need method adopt when balancing reasoning accuracy and chain length?"
 },
 {
  "id": "HP04-S1",
  "text": "XIFBench 的指令跟随评估可验证方式是什么？",
  "text_en": "What is the verifiable method of XIFBench's instruction-following evaluation?"
 },
 {
  "id": "HP04-S2",
  "text": "MCBench 的指令跟随评估可验证方式是什么？",
  "text_en": "What is the verifiable method of MCBench's instruction-following evaluation?"
 },
 {
  "id": "HP06-S1",
  "text": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 采用什么多语言翻译能力提升策略？",
  "text_en": "What strategy for improving multilingual translation capability is adopted by LMT's Strategic Downsampling and Parallel Multilingual Prompting?"
 },
 {
  "id": "HP06-S2",
  "text": "HY-MT1.5 的训练框架采用什么多语言翻译能力提升策略？",
  "text_en": "What strategy for improving multilingual translation capability does the training framework of HY-MT1.5 adopt?"
 },
 {
  "id": "HP07-S1",
  "text": "Multilingual Vision-Language Models, A Survey 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？",
  "text_en": "What implications do the findings of Multilingual Vision-Language Models, A Survey have for the core issues that should be attended to in multilingual vision-language model evaluation?"
 },
 {
  "id": "HP07-S2",
  "text": "MSTS 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？",
  "text_en": "What implications do the findings of MSTS have for the core issues that should be attended to in multilingual vision-language model evaluation?"
 },
 {
  "id": "HP08-S1",
  "text": "面向短答案评分的自适应RAG框架在处理外部检索知识与模型内部知识关系上采取什么方式？",
  "text_en": "What approach does the adaptive RAG framework for short-answer scoring take in handling the relationship between external retrieved knowledge and the model's internal knowledge?"
 },
 {
  "id": "HP08-S2",
  "text": "Zero-RAG在处理外部检索知识与模型内部知识关系上采取什么方式？",
  "text_en": "What approach does Zero-RAG take in handling the relationship between external retrieved knowledge and the model's internal knowledge?"
 }
]
