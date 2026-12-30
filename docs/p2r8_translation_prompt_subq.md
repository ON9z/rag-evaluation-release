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
  "text": "基因疾病关联预测中链接预测与节点对分类的比较在结论侧重点上有何不同？"
 },
 {
  "sid": "HP02-S2",
  "text": "知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较在结论侧重点上有何不同？"
 },
 {
  "sid": "HP03-S1",
  "text": "长链推理中的奖励塑形与可验证奖励信号在平衡推理准确性与链长时采用的奖励设计有何不同？"
 },
 {
  "sid": "HP03-S2",
  "text": "Think When You Need 方法在平衡推理准确性与链长时采用的奖励设计有何不同？"
 },
 {
  "sid": "HP04-S1",
  "text": "XIFBench 在指令跟随评估的可验证方式上有何不同？"
 },
 {
  "sid": "HP04-S2",
  "text": "MCBench 在指令跟随评估的可验证方式上有何不同？"
 },
 {
  "sid": "HP06-S1",
  "text": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 在多语言翻译能力提升策略上有何不同？"
 },
 {
  "sid": "HP06-S2",
  "text": "HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？"
 },
 {
  "sid": "HP07-S1",
  "text": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，Multilingual Vision-Language Models, A Survey 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？"
 },
 {
  "sid": "HP07-S2",
  "text": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，MSTS 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？"
 },
 {
  "sid": "HP08-S1",
  "text": "面向短答案评分的自适应RAG框架在处理外部检索知识与模型内部知识关系上有何不同？"
 },
 {
  "sid": "HP08-S2",
  "text": "Zero-RAG 在处理外部检索知识与模型内部知识关系上有何不同？"
 },
 {
  "sid": "HP09-S1",
  "text": "MULTITAT 在构建多语言表格问答数据时使用的原始数据来源有何不同？"
 },
 {
  "sid": "HP09-S2",
  "text": "m3TQA 在构建多语言表格问答数据时使用的原始数据来源有何不同？"
 },
 {
  "sid": "HP10-S1",
  "text": "GRIT 在获得句子嵌入时对预训练模型做了什么不同处理？"
 },
 {
  "sid": "HP10-S2",
  "text": "面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？"
 },
 {
  "sid": "HP12-S1",
  "text": "Think When You Need 在减少CoT冗余时依赖什么信号或结构？"
 },
 {
  "sid": "HP12-S2",
  "text": "多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时依赖什么信号或结构？"
 },
 {
  "sid": "HP13-S1",
  "text": "Imit-MNMT 在缓解灾难性遗忘时侧重哪些机制或条件？"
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
  "text": "Progress Ratio Embeddings 在实现长度控制时采用什么途径？"
 },
 {
  "sid": "HP17-S1",
  "text": "TREC Deep Learning 2019 的重标注结果在检索评测资源构建上如何与 NeuCLIRBench 的多语种集合设计互补？"
 },
 {
  "sid": "HP17-S2",
  "text": "NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何与 TREC Deep Learning 2019 的重标注结果互补？"
 },
 {
  "sid": "HP18-S1",
  "text": "MMOA-RAG 在提升检索增强生成表现时采用的训练机制有何不同？"
 },
 {
  "sid": "HP18-S2",
  "text": "Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？"
 },
 {
  "sid": "HP19-S1",
  "text": "ZIP 在提示成分如何影响模型表现上有何异同？"
 },
 {
  "sid": "HP19-S2",
  "text": "心理学构念识别的五项提示策略评估在提示成分如何影响模型表现上有何异同？"
 },
 {
  "sid": "HP20-S1",
  "text": "对 RAG 而言，查询级扰动实验在判断系统适用性时如何互补？"
 },
 {
  "sid": "HP20-S2",
  "text": "对 RAG 而言，不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？"
 },
 {
  "sid": "HP21-S1",
  "text": "长上下文和 RAG 在长临床记录摘要与预测上的表现共同揭示了哪些长回应忠实性改进方向？"
 },
 {
  "sid": "HP21-S2",
  "text": "长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？"
 },
 {
  "sid": "HP23-S1",
  "text": "GLoSS 在利用用户历史改进 LLM 推荐时的核心机制有何不同？"
 },
 {
  "sid": "HP23-S2",
  "text": "IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？"
 },
 {
  "sid": "HP25-S1",
  "text": "DualSpec在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？"
 },
 {
  "sid": "HP25-S2",
  "text": "CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？"
 },
 {
  "sid": "HP26-S1",
  "text": "Argument-Based Comparative Question Answering Evaluation Benchmark在检验LLM自动评价与人工判断一致性方面有何异同？"
 },
 {
  "sid": "HP26-S2",
  "text": "CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？"
 },
 {
  "sid": "HP28-S1",
  "text": "TaciTree在多会话长对话中定位相关历史的机制有何关键差异？"
 },
 {
  "sid": "HP28-S2",
  "text": "Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？"
 },
 {
  "sid": "HP31-S1",
  "text": "DocBlocks在改善文档翻译上下文利用的训练路径上有何关键差异？"
 },
 {
  "sid": "HP31-S2",
  "text": "You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？"
 },
 {
  "sid": "HP32-S1",
  "text": "KEEP在融合患者数据的方式上有何关键差异？"
 },
 {
  "sid": "HP32-S2",
  "text": "基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？"
 },
 {
  "sid": "HP37-S1",
  "text": "UniRec采用什么模型结构组织方式来实现联合优化？"
 },
 {
  "sid": "HP37-S2",
  "text": "UniMixer-V2采用什么模型结构组织方式来实现联合优化？"
 },
 {
  "sid": "HP39-S1",
  "text": "Demystifying Long Chain-of-Thought Reasoning in LLMs采用什么处理流程来获得可用于训练的长链思维推理轨迹？"
 },
 {
  "sid": "HP39-S2",
  "text": "CoT-Evo采用什么处理流程来获得可用于训练的长链思维推理轨迹？"
 }
]
