你是独立的跨语言翻译审计员。下面每条给出一个中文 text 与其英文译文 text_en。请判断：
1) fidelity_ok：译文忠实表达原问题/子查询的疑问焦点、比较/差异/否定/条件？
2) entities_ok：原 text 中的专名/缩写/方法/数据集/数字等保留（允许必要英文复数/大小写差异）？
3) no_added_answer：没有加入答案/结论/证据/原文没有的事实或限定？
4) no_expansion：没有做检索关键词堆砌/query expansion/添加原文没有的实体？
只输出 JSON 数组，每项恰好 7 键：{"id":"HP02","fidelity_ok":true,"entities_ok":true,"no_added_answer":true,"no_expansion":true,"issue":"","reason":"<=40字"}。不要输出其他文字。

待审条目：
[
 {
  "id": "HP09-S1",
  "text": "MULTITAT在构建多语言表格问答数据时使用什么原始数据来源？",
  "text_en": "What original data sources does MULTITAT use when constructing multilingual table question answering data?"
 },
 {
  "id": "HP09-S2",
  "text": "m3TQA在构建多语言表格问答数据时使用什么原始数据来源？",
  "text_en": "What original data sources does m3TQA use when constructing multilingual table question answering data?"
 },
 {
  "id": "HP10-S1",
  "text": "GRIT在获得句子嵌入时对预训练模型做了什么处理？",
  "text_en": "What processing does GRIT perform on the pretrained model when obtaining sentence embeddings?"
 },
 {
  "id": "HP10-S2",
  "text": "面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么处理？",
  "text_en": "What processing does the representation shaping method for BERT perform on the pretrained model when obtaining sentence embeddings?"
 },
 {
  "id": "HP12-S1",
  "text": "Think When You Need在减少CoT冗余时依赖什么信号或结构？",
  "text_en": "What signal or structure does Think When You Need rely on when reducing CoT redundancy?"
 },
 {
  "id": "HP12-S2",
  "text": "多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时依赖什么信号或结构？",
  "text_en": "What signal or structure does the analysis of the role of CoT tokens on multi-digit multiplication and dynamic programming tasks rely on when reducing CoT redundancy?"
 },
 {
  "id": "HP13-S1",
  "text": "Imit-MNMT在缓解灾难性遗忘时侧重哪些机制或条件？",
  "text_en": "What mechanisms or conditions does Imit-MNMT focus on when mitigating catastrophic forgetting?"
 },
 {
  "id": "HP13-S2",
  "text": "关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时侧重哪些机制或条件？",
  "text_en": "What mechanisms or conditions does the empirical study on the conditions of catastrophic forgetting in multilingual translation focus on when mitigating catastrophic forgetting?"
 },
 {
  "id": "HP15-S1",
  "text": "零样本长度可控摘要方法在实现长度控制时采用什么途径？",
  "text_en": "What approach does the zero-shot length-controllable summarization method adopt when achieving length control?"
 },
 {
  "id": "HP15-S2",
  "text": "Progress Ratio Embeddings在实现长度控制时采用什么途径？",
  "text_en": "What approach does Progress Ratio Embeddings adopt when achieving length control?"
 },
 {
  "id": "HP17-S1",
  "text": "TREC Deep Learning 2019 的重标注结果在检索评测资源构建上有何作用？",
  "text_en": "What role do the relabeling results of TREC Deep Learning 2019 play in the construction of retrieval evaluation resources?"
 },
 {
  "id": "HP17-S2",
  "text": "NeuCLIRBench 的多语种集合设计在检索评测资源构建上有何作用？",
  "text_en": "What role does the multilingual collection design of NeuCLIRBench play in the construction of retrieval evaluation resources?"
 }
]
