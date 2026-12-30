你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请判断：
1) fidelity_ok：译文忠实表达原问题/子查询的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/数据集/数字等保留（允许必要英文复数/大小写差异）？
3) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
4) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
只输出 JSON 数组，每项恰好 7 键：{"id":"HP02","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：
[
 {
  "id": "HP18",
  "text": "MMOA-RAG 与 Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",
  "text_en": "How do MMOA-RAG and Finetune-RAG differ in the training mechanisms used to improve retrieval-augmented generation performance?"
 },
 {
  "id": "HP19",
  "text": "ZIP 与心理学构念识别的五项提示策略评估，在提示成分如何影响模型表现上有何异同？",
  "text_en": "What are the similarities and differences between ZIP and the evaluation of five prompting strategies for psychological construct recognition in how prompting components affect model performance?"
 },
 {
  "id": "HP20",
  "text": "对 RAG 而言，查询级扰动实验与不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？",
  "text_en": "For RAG, how do query-level perturbation experiments and the analysis of retrieval contribution under different LLM capability conditions complement each other in judging system applicability?"
 },
 {
  "id": "HP21",
  "text": "长上下文和 RAG 在长临床记录摘要与预测上的表现与长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？",
  "text_en": "What directions for improving long-response faithfulness are jointly revealed by the performance of long context and RAG on long clinical record summarization and prediction, and by the distribution of hallucination positions in long-document summarization?"
 },
 {
  "id": "HP23",
  "text": "GLoSS 与 IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",
  "text_en": "How do GLoSS and IntuRec differ in their core mechanisms for leveraging user history to improve LLM recommendation?"
 },
 {
  "id": "HP25",
  "text": "DualSpec与CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",
  "text_en": "What are the key differences between DualSpec and CVGR^2 in compensating for the missing recommendation information caused by item representation compression?"
 },
 {
  "id": "HP26",
  "text": "Argument-Based Comparative Question Answering Evaluation Benchmark与CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？",
  "text_en": "What are the similarities and differences between the Argument-Based Comparative Question Answering Evaluation Benchmark and CUS-QA in examining the consistency between LLM automatic evaluation and human judgment?"
 },
 {
  "id": "HP28",
  "text": "TaciTree与Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？",
  "text_en": "What are the key differences between TaciTree and Memory-T1 in the mechanisms for locating relevant history in multi-session long conversations?"
 },
 {
  "id": "HP31",
  "text": "DocBlocks与You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？",
  "text_en": "What are the key differences between DocBlocks and You Are What You Train in the training paths for improving context utilization in document translation?"
 },
 {
  "id": "HP32",
  "text": "KEEP与基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？",
  "text_en": "What are the key differences between KEEP and multi-dataset transfer learning methods based on gene expression knowledge graphs in the way they integrate patient data?"
 },
 {
  "id": "HP37",
  "text": "UniRec与UniMixer-V2分别采用什么模型结构组织方式来实现联合优化？",
  "text_en": "What model structure organization methods do UniRec and UniMixer-V2 respectively adopt to achieve joint optimization?"
 },
 {
  "id": "HP39",
  "text": "Demystifying Long Chain-of-Thought Reasoning in LLMs与CoT-Evo分别采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
  "text_en": "What processing pipelines do Demystifying Long Chain-of-Thought Reasoning in LLMs and CoT-Evo respectively use to obtain long-chain reasoning trajectories usable for training?"
 }
]
