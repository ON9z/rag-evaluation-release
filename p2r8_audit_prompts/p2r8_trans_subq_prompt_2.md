你是独立的跨语言翻译审计员。下面每条给出中文 text 与英文译文 text_en。请判断 fidelity_ok/entities_ok/no_added_answer/no_expansion；只输出 JSON 数组，每项恰好 7 键：{"id":"HP02-S1","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：
[
 {
  "id": "HP09-S1",
  "text": "MULTITAT 在构建多语言表格问答数据时使用的原始数据来源有何不同？",
  "text_en": "How does MULTITAT differ in the original data sources used when constructing multilingual table question answering data?"
 },
 {
  "id": "HP09-S2",
  "text": "m3TQA 在构建多语言表格问答数据时使用的原始数据来源有何不同？",
  "text_en": "How does m3TQA differ in the original data sources used when constructing multilingual table question answering data?"
 },
 {
  "id": "HP10-S1",
  "text": "GRIT 在获得句子嵌入时对预训练模型做了什么不同处理？",
  "text_en": "What different processing does GRIT apply to the pretrained model when obtaining sentence embeddings?"
 },
 {
  "id": "HP10-S2",
  "text": "面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？",
  "text_en": "What different processing does the representation shaping method for BERT apply to the pretrained model when obtaining sentence embeddings?"
 },
 {
  "id": "HP12-S1",
  "text": "Think When You Need 在减少CoT冗余时依赖什么信号或结构？",
  "text_en": "What signal or structure does Think When You Need rely on when reducing CoT redundancy?"
 },
 {
  "id": "HP12-S2",
  "text": "多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时依赖什么信号或结构？",
  "text_en": "What signal or structure does the analysis of the role of CoT tokens on multi-digit multiplication and dynamic programming tasks rely on when reducing CoT redundancy?"
 },
 {
  "id": "HP13-S1",
  "text": "Imit-MNMT 在缓解灾难性遗忘时侧重哪些机制或条件？",
  "text_en": "Which mechanisms or conditions does Imit-MNMT focus on when mitigating catastrophic forgetting?"
 },
 {
  "id": "HP13-S2",
  "text": "关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时侧重哪些机制或条件？",
  "text_en": "Which mechanisms or conditions does the empirical study on catastrophic forgetting conditions in multilingual translation focus on when mitigating catastrophic forgetting?"
 },
 {
  "id": "HP15-S1",
  "text": "零样本长度可控摘要方法在实现长度控制时采用什么途径？",
  "text_en": "What approach does the zero-shot length-controllable summarization method use to achieve length control?"
 },
 {
  "id": "HP15-S2",
  "text": "Progress Ratio Embeddings 在实现长度控制时采用什么途径？",
  "text_en": "What approach do Progress Ratio Embeddings use to achieve length control?"
 },
 {
  "id": "HP17-S1",
  "text": "TREC Deep Learning 2019 的重标注结果在检索评测资源构建上如何与 NeuCLIRBench 的多语种集合设计互补？",
  "text_en": "How do the re-annotation results of TREC Deep Learning 2019 complement the multilingual collection design of NeuCLIRBench in retrieval evaluation resource construction?"
 },
 {
  "id": "HP17-S2",
  "text": "NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何与 TREC Deep Learning 2019 的重标注结果互补？",
  "text_en": "How does the multilingual collection design of NeuCLIRBench complement the re-annotation results of TREC Deep Learning 2019 in retrieval evaluation resource construction?"
 }
]
