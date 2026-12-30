你是独立的比较型问题分解审计员（不接触任何 gold/文档/检索结果）。下面每条给出原中文 query 与模型分解的两个中文子查询 s1/s2。请只依据 query 与 s1/s2 判断：
1) faithful_split：是否忠实覆盖原 query 的完整比较问题与比较维度，没有改问另一件事？
2) sub1_side/sub2_side：分别对应原 query 中 first-mentioned/second-mentioned/both/neither/unidentifiable 哪一侧？
3) order_matches_mention：s1 是否对应原 query 先提及的一侧、s2 后提及（若无法识别填 null）？
4) side_identifiable：原 query 是否点名/可识别两侧对象；generic_query：是否依赖“这两种/两类”等泛称；resolved_generic：分解器是否擅自猜测/ resolve 泛称成具体名称？
5) added_entities：子查询是否新增原 query 没有的实体/方法/数据集/名称？added_constraints：新增原 query 没有的限定/维度？omitted_constraint：遗漏原 query 的比较维度/限定？
6) added_facts_or_external_knowledge：是否加入外部知识、事实或结论？
7) near_duplicate：两子查询是否几乎重复？complementary_cover：两子查询合起来是否覆盖两侧及比较维度（是/否）？
8) pass：综合是否可作为忠实分解（true/false）。evidence <=80字。
只输出一个 ```json 代码块，数组，每项恰好 17 键：{"pid":"HP02","faithful_split":true,"sub1_side":"first-mentioned","sub2_side":"second-mentioned","order_matches_mention":true,"side_identifiable":true,"generic_query":false,"resolved_generic":false,"added_entities":[],"added_constraints":[],"omitted_constraint":[],"added_facts_or_external_knowledge":false,"near_duplicate":false,"complementary_cover":true,"pass":true,"evidence":"..."}。不要输出其他文字。

待审条目：
[
 {
  "pid": "HP02",
  "query": "基因疾病关联预测中链接预测与节点对分类的比较，同知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较，在结论侧重点上有何不同？",
  "s1": "基因疾病关联预测中链接预测与节点对分类的比较在结论侧重点上是什么？",
  "s2": "知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较在结论侧重点上是什么？"
 },
 {
  "pid": "HP03",
  "query": "长链推理中的奖励塑形与可验证奖励信号，同 Think When You Need 方法，在平衡推理准确性与链长时采用的奖励设计有何不同？",
  "s1": "长链推理中的奖励塑形与可验证奖励信号在平衡推理准确性与链长时采用什么奖励设计？",
  "s2": "Think When You Need 方法在平衡推理准确性与链长时采用什么奖励设计？"
 },
 {
  "pid": "HP04",
  "query": "XIFBench 与 MCBench 在指令跟随评估的可验证方式上有何不同？",
  "s1": "XIFBench 的指令跟随评估可验证方式是什么？",
  "s2": "MCBench 的指令跟随评估可验证方式是什么？"
 },
 {
  "pid": "HP06",
  "query": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 同 HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？",
  "s1": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 采用什么多语言翻译能力提升策略？",
  "s2": "HY-MT1.5 的训练框架采用什么多语言翻译能力提升策略？"
 },
 {
  "pid": "HP07",
  "query": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，对多语言视觉语言模型评估应关注的核心问题有何启示？",
  "s1": "Multilingual Vision-Language Models, A Survey 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？",
  "s2": "MSTS 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？"
 },
 {
  "pid": "HP08",
  "query": "面向短答案评分的自适应RAG框架与Zero-RAG，在处理外部检索知识与模型内部知识关系上有何不同？",
  "s1": "面向短答案评分的自适应RAG框架在处理外部检索知识与模型内部知识关系上采取什么方式？",
  "s2": "Zero-RAG在处理外部检索知识与模型内部知识关系上采取什么方式？"
 },
 {
  "pid": "HP09",
  "query": "MULTITAT与m3TQA在构建多语言表格问答数据时使用的原始数据来源有何不同？",
  "s1": "MULTITAT在构建多语言表格问答数据时使用什么原始数据来源？",
  "s2": "m3TQA在构建多语言表格问答数据时使用什么原始数据来源？"
 },
 {
  "pid": "HP10",
  "query": "GRIT和面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？",
  "s1": "GRIT在获得句子嵌入时对预训练模型做了什么处理？",
  "s2": "面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么处理？"
 },
 {
  "pid": "HP12",
  "query": "Think When You Need与多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时分别依赖什么信号或结构？",
  "s1": "Think When You Need在减少CoT冗余时依赖什么信号或结构？",
  "s2": "多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时依赖什么信号或结构？"
 },
 {
  "pid": "HP13",
  "query": "Imit-MNMT与关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时分别侧重哪些机制或条件？",
  "s1": "Imit-MNMT在缓解灾难性遗忘时侧重哪些机制或条件？",
  "s2": "关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时侧重哪些机制或条件？"
 },
 {
  "pid": "HP15",
  "query": "零样本长度可控摘要方法与Progress Ratio Embeddings在实现长度控制时分别采用什么途径？",
  "s1": "零样本长度可控摘要方法在实现长度控制时采用什么途径？",
  "s2": "Progress Ratio Embeddings在实现长度控制时采用什么途径？"
 },
 {
  "pid": "HP17",
  "query": "TREC Deep Learning 2019 的重标注结果与 NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何互补？",
  "s1": "TREC Deep Learning 2019 的重标注结果在检索评测资源构建上有何作用？",
  "s2": "NeuCLIRBench 的多语种集合设计在检索评测资源构建上有何作用？"
 }
]
