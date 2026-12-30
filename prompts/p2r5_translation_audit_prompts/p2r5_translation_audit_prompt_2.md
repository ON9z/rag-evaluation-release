你是独立的跨语言翻译审计员。下面每条给出一个中文 query 与其英文译文 query_en。请只依据原文与译文判断：
1) fidelity_ok：译文是否忠实表达原问题的疑问焦点/比较/差异/否定/条件，没有误译、漏译或改问另一件事？
2) entities_ok：原 query 中的方法/模型/数据集/缩写/数字等专名是否保留（允许大小写/标点差异，允许必要英文表达）？
3) no_added_answer：译文是否没有加入答案、结论、证据、原文没有的事实或额外限定？
4) no_expansion：译文是否没有做检索关键词堆砌/query expansion/添加原 query 没有的实体？
只输出一个 ```json 代码块，顶层数组；每条恰好 7 键：{"pid":"RP02","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":""（无问题空字符串，有问题<=50字）, "reason":"<=40字"}。不要输出其他文字。

待审条目：
[
 {
  "pid": "RP18",
  "query_zh": "动态聚类文档压缩与线索锚定推理分别依靠什么机制处理含噪或冗余的检索内容？",
  "query_en": "What mechanisms do dynamic clustering document compression and clue-anchored reasoning respectively rely on to handle noisy or redundant retrieved content?"
 },
 {
  "pid": "RP19",
  "query_zh": "长链思维的分块压缩与推理效率基准在评价目标上存在怎样的互补关系？",
  "query_en": "What complementary relationship exists between chunked compression of long chain-of-thought and reasoning efficiency benchmarks in terms of evaluation objectives?"
 },
 {
  "pid": "RP20",
  "query_zh": "LLM 评判者在测试时扩展流程与真实开放任务中分别暴露出的可靠性局限是什么？",
  "query_en": "What reliability limitations do LLM judges respectively expose in test-time scaling procedures and in real open-ended tasks?"
 },
 {
  "pid": "RP25",
  "query_zh": "两种强化学习方法在不确定性下实现保守性所采用的可计算机制有何不同？",
  "query_en": "How do the computable mechanisms adopted by two reinforcement learning methods to achieve conservatism under uncertainty differ?"
 },
 {
  "pid": "RP26",
  "query_zh": "余弦相似度所刻画的嵌入空间几何关系，在图像文本表示与句子表示中分别能可靠揭示什么？",
  "query_en": "What can the geometric relationships in embedding space characterized by cosine similarity reliably reveal in image-text representations and sentence representations, respectively?"
 },
 {
  "pid": "RP27",
  "query_zh": "两种安全强化学习方法在不确定性下降低风险时所依赖的核心机制有何不同？",
  "query_en": "How do the core mechanisms relied on by two safe reinforcement learning methods to reduce risk under uncertainty differ?"
 },
 {
  "pid": "RP28",
  "query_zh": "两类基于大语言模型的文档重排方法在组织候选文档内容供模型评分时有何不同？",
  "query_en": "How do two types of LLM-based document reranking methods differ in organizing candidate document content for model scoring?"
 },
 {
  "pid": "RP29",
  "query_zh": "两种低资源机器翻译方法在平行数据受限时分别依靠什么途径弥补数据不足？",
  "query_en": "What pathways do two low-resource machine translation methods respectively rely on to compensate for insufficient data when parallel data are limited?"
 },
 {
  "pid": "RP31",
  "query_zh": "两类面向低资源语言的机器翻译方案在构建翻译能力时分别依赖哪些资源和技术路径？",
  "query_en": "Which resources and technical pathways do two types of machine translation schemes for low-resource languages respectively rely on when building translation capability?"
 },
 {
  "pid": "RP32",
  "query_zh": "两项信息检索评估研究分别指出了哪些会削弱性能结论可比性的变异来源？",
  "query_en": "What sources of variation that weaken the comparability of performance conclusions do the two information retrieval evaluation studies respectively point out?"
 },
 {
  "pid": "RP34",
  "query_zh": "RPO与CompSelect在提升RAG对检索知识的利用上采取了怎样不同的技术路径？",
  "query_en": "What different technical pathways do RPO and CompSelect take to improve RAG's use of retrieved knowledge?"
 },
 {
  "pid": "RP35",
  "query_zh": "RealFactBench与考察事实性基准时效性的研究在提升事实性评测可信度上分别补充了什么能力？",
  "query_en": "What capabilities do RealFactBench and research examining the timeliness of factuality benchmarks respectively add to improving the credibility of factuality evaluation?"
 }
]
