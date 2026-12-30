你是 faithfulness 翻译器。请把下面 JSON 数组中每个条目的中文 text 逐条忠实翻译成英文，用于固定的跨语言检索诊断。
规则：
1) 忠实翻译原意、比较/差异/条件/否定关系；不回答、不解释、不引入外部知识或原文没有的事实/关键词。
2) 原 text 中出现的专名、缩写、方法/模型/数据集名、数字、符号按原写法保留（包括大小写）；不要新增原 text 没有的实体、数字、缩写、全称或检索关键词。
3) 不把隐含信息显式化，不做 query expansion，不改写问题焦点，不分成多个子查询。
4) 每个条目 text_en 必须为英文、单行、不含中文字符；只输出一个 JSON 数组，每项恰好 2 键 {"sid":"HP02-S1","text_en":"..."}，顺序与输入一致、无缺失/重复/额外项；不要输出其他文字。

待翻译条目：
[
 {
  "sid": "HP02-S1",
  "text": "基因疾病关联预测中链接预测与节点对分类的比较在结论侧重点上是什么？"
 },
 {
  "sid": "HP02-S2",
  "text": "知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较在结论侧重点上是什么？"
 },
 {
  "sid": "HP03-S1",
  "text": "长链推理中的奖励塑形与可验证奖励信号在平衡推理准确性与链长时采用什么奖励设计？"
 },
 {
  "sid": "HP03-S2",
  "text": "Think When You Need 方法在平衡推理准确性与链长时采用什么奖励设计？"
 },
 {
  "sid": "HP04-S1",
  "text": "XIFBench 的指令跟随评估可验证方式是什么？"
 },
 {
  "sid": "HP04-S2",
  "text": "MCBench 的指令跟随评估可验证方式是什么？"
 },
 {
  "sid": "HP06-S1",
  "text": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 采用什么多语言翻译能力提升策略？"
 },
 {
  "sid": "HP06-S2",
  "text": "HY-MT1.5 的训练框架采用什么多语言翻译能力提升策略？"
 },
 {
  "sid": "HP07-S1",
  "text": "Multilingual Vision-Language Models, A Survey 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？"
 },
 {
  "sid": "HP07-S2",
  "text": "MSTS 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？"
 },
 {
  "sid": "HP08-S1",
  "text": "面向短答案评分的自适应RAG框架在处理外部检索知识与模型内部知识关系上采取什么方式？"
 },
 {
  "sid": "HP08-S2",
  "text": "Zero-RAG在处理外部检索知识与模型内部知识关系上采取什么方式？"
 },
 {
  "sid": "HP09-S1",
  "text": "MULTITAT在构建多语言表格问答数据时使用什么原始数据来源？"
 },
 {
  "sid": "HP09-S2",
  "text": "m3TQA在构建多语言表格问答数据时使用什么原始数据来源？"
 },
 {
  "sid": "HP10-S1",
  "text": "GRIT在获得句子嵌入时对预训练模型做了什么处理？"
 },
 {
  "sid": "HP10-S2",
  "text": "面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么处理？"
 },
 {
  "sid": "HP12-S1",
  "text": "Think When You Need在减少CoT冗余时依赖什么信号或结构？"
 },
 {
  "sid": "HP12-S2",
  "text": "多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时依赖什么信号或结构？"
 },
 {
  "sid": "HP13-S1",
  "text": "Imit-MNMT在缓解灾难性遗忘时侧重哪些机制或条件？"
 },
 {
  "sid": "HP13-S2",
  "text": "关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时侧重哪些机制或条件？"
 },
 {
  "sid": "HP15-S1",
  "text": "零样本长度可控摘要方法在实现长度控制时采用什么途径？"
 },
 {
  "sid": "HP15-S2",
  "text": "Progress Ratio Embeddings在实现长度控制时采用什么途径？"
 },
 {
  "sid": "HP17-S1",
  "text": "TREC Deep Learning 2019 的重标注结果在检索评测资源构建上有何作用？"
 },
 {
  "sid": "HP17-S2",
  "text": "NeuCLIRBench 的多语种集合设计在检索评测资源构建上有何作用？"
 },
 {
  "sid": "HP18-S1",
  "text": "MMOA-RAG 在提升检索增强生成表现时采用的训练机制是什么？"
 },
 {
  "sid": "HP18-S2",
  "text": "Finetune-RAG 在提升检索增强生成表现时采用的训练机制是什么？"
 },
 {
  "sid": "HP19-S1",
  "text": "ZIP 中提示成分如何影响模型表现？"
 },
 {
  "sid": "HP19-S2",
  "text": "心理学构念识别的五项提示策略评估中提示成分如何影响模型表现？"
 },
 {
  "sid": "HP20-S1",
  "text": "对 RAG 而言，查询级扰动实验如何用于判断系统适用性？"
 },
 {
  "sid": "HP20-S2",
  "text": "对 RAG 而言，不同 LLM 能力条件下检索贡献的分析如何用于判断系统适用性？"
 },
 {
  "sid": "HP21-S1",
  "text": "长上下文和 RAG 在长临床记录摘要与预测上的表现揭示了哪些长回应忠实性改进方向？"
 },
 {
  "sid": "HP21-S2",
  "text": "长文档摘要中的幻觉位置分布揭示了哪些长回应忠实性改进方向？"
 },
 {
  "sid": "HP23-S1",
  "text": "GLoSS 在利用用户历史改进 LLM 推荐时的核心机制是什么？"
 },
 {
  "sid": "HP23-S2",
  "text": "IntuRec 在利用用户历史改进 LLM 推荐时的核心机制是什么？"
 },
 {
  "sid": "HP25-S1",
  "text": "DualSpec 如何弥补物品表示压缩造成的推荐信息缺失？"
 },
 {
  "sid": "HP25-S2",
  "text": "CVGR^2 如何弥补物品表示压缩造成的推荐信息缺失？"
 },
 {
  "sid": "HP26-S1",
  "text": "Argument-Based Comparative Question Answering Evaluation Benchmark 如何检验 LLM 自动评价与人工判断一致性？"
 },
 {
  "sid": "HP26-S2",
  "text": "CUS-QA 如何检验 LLM 自动评价与人工判断一致性？"
 },
 {
  "sid": "HP28-S1",
  "text": "TaciTree 在多会话长对话中定位相关历史的机制是什么？"
 },
 {
  "sid": "HP28-S2",
  "text": "Memory-T1 在多会话长对话中定位相关历史的机制是什么？"
 },
 {
  "sid": "HP31-S1",
  "text": "DocBlocks 在改善文档翻译上下文利用的训练路径是什么？"
 },
 {
  "sid": "HP31-S2",
  "text": "You Are What You Train 在改善文档翻译上下文利用的训练路径是什么？"
 },
 {
  "sid": "HP32-S1",
  "text": "KEEP 在融合患者数据的方式是什么？"
 },
 {
  "sid": "HP32-S2",
  "text": "基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式是什么？"
 },
 {
  "sid": "HP37-S1",
  "text": "UniRec 采用什么模型结构组织方式来实现联合优化？"
 },
 {
  "sid": "HP37-S2",
  "text": "UniMixer-V2 采用什么模型结构组织方式来实现联合优化？"
 },
 {
  "sid": "HP39-S1",
  "text": "Demystifying Long Chain-of-Thought Reasoning in LLMs 采用什么处理流程来获得可用于训练的长链思维推理轨迹？"
 },
 {
  "sid": "HP39-S2",
  "text": "CoT-Evo 采用什么处理流程来获得可用于训练的长链思维推理轨迹？"
 }
]
