你是独立的跨语言翻译审计员。下面每条给出一个中文 query 与其英文译文 query_en。请只依据原文与译文判断：
1) fidelity_ok：译文是否忠实表达原问题的疑问焦点/比较/差异/否定/条件，没有误译、漏译或改问另一件事？
2) entities_ok：原 query 中的方法/模型/数据集/缩写/数字等专名是否保留（允许大小写/标点差异，允许必要英文表达）？
3) no_added_answer：译文是否没有加入答案、结论、证据、原文没有的事实或额外限定？
4) no_expansion：译文是否没有做检索关键词堆砌/query expansion/添加原 query 没有的实体？
只输出一个 ```json 代码块，顶层数组；每条恰好 7 键：{"pid":"RP02","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":""（无问题空字符串，有问题<=50字）, "reason":"<=40字"}。不要输出其他文字。

待审条目：
[
 {
  "pid": "RP02",
  "query_zh": "结构化输入方法与基于压缩指令的压缩策略在缩短思维链的着力点上有何不同？",
  "query_en": "How do structured input methods and compression strategies based on compressed instructions differ in their focus when shortening chains of thought?"
 },
 {
  "pid": "RP03",
  "query_zh": "语义条件消息传递与概率节点—关系等变在知识图谱基础模型跨图泛化中分别针对什么局限？",
  "query_en": "What limitations do semantic conditional message passing and probabilistic node-relation equivariance respectively target in cross-graph generalization of knowledge graph foundation models?"
 },
 {
  "pid": "RP04",
  "query_zh": "多维度LLM反馈训练与基于自动指标的摘要评价在关注的质量维度上有何不同？",
  "query_en": "How do multi-dimensional LLM feedback training and automatic-metric-based summarization evaluation differ in the quality dimensions they focus on?"
 },
 {
  "pid": "RP05",
  "query_zh": "用于股票走势预测的新闻情绪方法与价格时间序列技术分析方法在核心输入信息上有何不同？",
  "query_en": "How do news sentiment methods and price time series technical analysis methods for stock trend prediction differ in their core input information?"
 },
 {
  "pid": "RP06",
  "query_zh": "提示工程结合对比微调的文本嵌入方案与跨语言最小对评测框架在语言覆盖范围上有何不同？",
  "query_en": "How do text embedding schemes combining prompt engineering with contrastive fine-tuning and cross-lingual minimal pair evaluation frameworks differ in language coverage?"
 },
 {
  "pid": "RP07",
  "query_zh": "推理时对比提示与双向量句子嵌入在语义表示策略上有何不同？",
  "query_en": "How do inference-time contrastive prompting and bi-vector sentence embeddings differ in semantic representation strategies?"
 },
 {
  "pid": "RP08",
  "query_zh": "代码生成中的对抗结构化提示与思维链的理论扰动传播分析，分别揭示了哪些鲁棒性表现？",
  "query_en": "What robustness behaviors do adversarial structured prompting in code generation and theoretical perturbation propagation analysis of chain-of-thought respectively reveal?"
 },
 {
  "pid": "RP09",
  "query_zh": "ParamMute与FaithfulRAG在应对参数知识与检索上下文冲突时，对参数知识分别采取何种处理策略？",
  "query_en": "When ParamMute and FaithfulRAG address conflicts between parametric knowledge and retrieved context, what processing strategies do they respectively adopt toward parametric knowledge?"
 },
 {
  "pid": "RP13",
  "query_zh": "重排序模型在指令遵循与位置变化上的表现是否一致？",
  "query_en": "Are reranking models consistent in their performance on instruction following and position changes?"
 },
 {
  "pid": "RP14",
  "query_zh": "ClinIQLink与IMB在数据构成和评估设计上有何关键差异？",
  "query_en": "What are the key differences between ClinIQLink and IMB in data composition and evaluation design?"
 },
 {
  "pid": "RP16",
  "query_zh": "EPPO与ORAC在探索机制上分别如何利用不确定性信息？",
  "query_en": "How do EPPO and ORAC respectively use uncertainty information in their exploration mechanisms?"
 },
 {
  "pid": "RP17",
  "query_zh": "多模态大语言模型视觉与语言信息整合不佳的症结可分别归到哪些环节？",
  "query_en": "To which components can the causes of poor integration of visual and language information in multimodal large language models be respectively attributed?"
 }
]
