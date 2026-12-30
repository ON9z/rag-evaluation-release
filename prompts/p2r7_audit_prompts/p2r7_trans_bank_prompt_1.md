你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请判断：
1) fidelity_ok：译文忠实表达原问题/子查询的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/数据集/数字等保留（允许必要英文复数/大小写差异）？
3) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
4) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
只输出 JSON 数组，每项恰好 7 键：{"id":"HP02","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：
[
 {
  "id": "HP02",
  "text": "基因疾病关联预测中链接预测与节点对分类的比较，同知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较，在结论侧重点上有何不同？",
  "text_en": "In gene-disease association prediction, how does the comparison between link prediction and node-pair classification differ in conclusion emphasis from the comparison in knowledge graph link prediction among GCAT, rule-based methods, and neural embedding models?"
 },
 {
  "id": "HP03",
  "text": "长链推理中的奖励塑形与可验证奖励信号，同 Think When You Need 方法，在平衡推理准确性与链长时采用的奖励设计有何不同？",
  "text_en": "How does reward shaping in long-chain reasoning and verifiable reward signals differ from the Think When You Need method in the reward design used to balance reasoning accuracy and chain length?"
 },
 {
  "id": "HP04",
  "text": "XIFBench 与 MCBench 在指令跟随评估的可验证方式上有何不同？",
  "text_en": "How do XIFBench and MCBench differ in the verifiable methods for instruction-following evaluation?"
 },
 {
  "id": "HP06",
  "text": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 同 HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？",
  "text_en": "How do LMT's Strategic Downsampling and Parallel Multilingual Prompting differ from the HY-MT1.5 training framework in strategies for improving multilingual translation capability?"
 },
 {
  "id": "HP07",
  "text": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，对多语言视觉语言模型评估应关注的核心问题有何启示？",
  "text_en": "Combining Multilingual Vision-Language Models, A Survey with the findings of MSTS, what implications are there for the core issues that multilingual vision-language model evaluation should focus on?"
 },
 {
  "id": "HP08",
  "text": "面向短答案评分的自适应RAG框架与Zero-RAG，在处理外部检索知识与模型内部知识关系上有何不同？",
  "text_en": "How does the adaptive RAG framework for short-answer scoring differ from Zero-RAG in handling the relationship between external retrieved knowledge and the model's internal knowledge?"
 },
 {
  "id": "HP09",
  "text": "MULTITAT与m3TQA在构建多语言表格问答数据时使用的原始数据来源有何不同？",
  "text_en": "How do MULTITAT and m3TQA differ in the original data sources used when constructing multilingual table question answering data?"
 },
 {
  "id": "HP10",
  "text": "GRIT和面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？",
  "text_en": "What different processing do GRIT and the representation shaping method for BERT apply to the pretrained model when obtaining sentence embeddings?"
 },
 {
  "id": "HP12",
  "text": "Think When You Need与多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时分别依赖什么信号或结构？",
  "text_en": "What signals or structures do Think When You Need and the analysis of CoT token roles on multi-digit multiplication and dynamic programming tasks respectively rely on to reduce CoT redundancy?"
 },
 {
  "id": "HP13",
  "text": "Imit-MNMT与关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时分别侧重哪些机制或条件？",
  "text_en": "What mechanisms or conditions do Imit-MNMT and empirical research on the conditions for catastrophic forgetting in multilingual translation respectively focus on when mitigating catastrophic forgetting?"
 },
 {
  "id": "HP15",
  "text": "零样本长度可控摘要方法与Progress Ratio Embeddings在实现长度控制时分别采用什么途径？",
  "text_en": "What approaches do zero-shot length-controllable summarization methods and Progress Ratio Embeddings respectively adopt to achieve length control?"
 },
 {
  "id": "HP17",
  "text": "TREC Deep Learning 2019 的重标注结果与 NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何互补？",
  "text_en": "How do the reannotation results of TREC Deep Learning 2019 and the multilingual collection design of NeuCLIRBench complement each other in constructing retrieval evaluation resources?"
 }
]
