你是比较型检索问题的分解器。下面每个条目给出一个中文比较型 query。请为每个 query 先识别其关系类型与共同比较/互补轴，再分解为恰好 2 个中文子查询 s1、s2。
严格规则：
1) 先识别原 query 的 relation_type（枚举：comparison / complement / synthesis / other）与共同比较轴或互补轴 axis（<=30字）；
2) s1 对应原 query 中**先提及**的一侧对象/方面，s2 对应**后提及**的一侧；保持原 query 首次提及顺序；
3) s1 和 s2 都必须保留原 query 的**共同比较/互补/结合关系与共同轴**（例如“在 X 维度上有何不同/如何互补/结合后共同揭示什么”），两子查询必须能在同一关系维度上组合回答原问题；**不得把相互关联的比较/互补/综合问题改写成互不相关的独立问题**；
4) 每个子查询必须是单一、自然、自包含的中文问句：恰好一个问号且位于句末，不得含句号/分号/换行；不得使用“第一种/第二种/这两种/这两类/前者/后者”等依赖上下文指代；无法点名时保留原 query 已有描述性对象，不得编造/猜测新名称；
5) 保留原 query 的实体专名、方法/模型/数据集名、数字与限定关系；不得点名原 query 中没有出现的方法/数据集/模型/名称；不得引入外部知识、事实、结论、数字、理由或证据；不得回答原问题；不得添加检索关键词、同义词、query expansion 或额外限定；
6) 只做分解，不输出解释。只输出一个 ```json 代码块，顶层数组；每个输入 pid 恰一个对象，顺序与输入一致；对象恰好 5 键：{"pid":"HP02","relation_type":"comparison","axis":"...","s1":"...","s2":"..."}。不要输出其他文字。

下面是要分解的 query：
[
 {
  "pid": "HP02",
  "query": "基因疾病关联预测中链接预测与节点对分类的比较，同知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较，在结论侧重点上有何不同？"
 },
 {
  "pid": "HP03",
  "query": "长链推理中的奖励塑形与可验证奖励信号，同 Think When You Need 方法，在平衡推理准确性与链长时采用的奖励设计有何不同？"
 },
 {
  "pid": "HP04",
  "query": "XIFBench 与 MCBench 在指令跟随评估的可验证方式上有何不同？"
 },
 {
  "pid": "HP06",
  "query": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 同 HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？"
 },
 {
  "pid": "HP07",
  "query": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，对多语言视觉语言模型评估应关注的核心问题有何启示？"
 },
 {
  "pid": "HP08",
  "query": "面向短答案评分的自适应RAG框架与Zero-RAG，在处理外部检索知识与模型内部知识关系上有何不同？"
 },
 {
  "pid": "HP09",
  "query": "MULTITAT与m3TQA在构建多语言表格问答数据时使用的原始数据来源有何不同？"
 },
 {
  "pid": "HP10",
  "query": "GRIT和面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？"
 },
 {
  "pid": "HP12",
  "query": "Think When You Need与多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时分别依赖什么信号或结构？"
 },
 {
  "pid": "HP13",
  "query": "Imit-MNMT与关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时分别侧重哪些机制或条件？"
 },
 {
  "pid": "HP15",
  "query": "零样本长度可控摘要方法与Progress Ratio Embeddings在实现长度控制时分别采用什么途径？"
 },
 {
  "pid": "HP17",
  "query": "TREC Deep Learning 2019 的重标注结果与 NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何互补？"
 }
]
