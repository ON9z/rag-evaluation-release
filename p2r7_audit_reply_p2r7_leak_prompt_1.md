# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立的多文档问题分解泄漏审计员。下面每条给出原 query、两个子查询 s1/s2，以及 gold answer/quote1/quote2（gold 只用于审计，不得用于生成）。请判断子查询是否泄漏答案或抄袭 quote：
> 1) answer_leak：子查询是否直接给出/预设了 gold answer 的结论、比较方向或关键答案事实？
> 2) quote_leak：子查询是否逐字/翻译/改写/压缩复述 quote1/quote2 的答案性命题？
> 3) evidence<=80字；只输出 JSON 数组：{"pid":"HP02","answer_leak":false,"quote_leak":false,"evidence":""}。不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "HP02",
>   "query": "基因疾病关联预测中链接预测与节点对分类的比较，同知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较，在结论侧重点上有何不同？",
>   "s1": "基因疾病关联预测中链接预测与节点对分类的比较在结论侧重点上是什么？",
>   "s2": "知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较在结论侧重点上是什么？",
>   "gold_answer": "基因疾病关联预测框架比较发现，节点对分类能识别所有真阳性，但链接预测方法整体表现更优且更能利用知识图谱语义；GCAT在知识图谱链接预测中持续优于规则方法，并与现有神经嵌入模型相比具竞争力或更优。因此，前者的比较结论侧重任务形式化与语义利用的整体取舍，后者侧重注意力架构相对规则和神经嵌入模型的性能优势。",
>   "quote1": "link prediction methods outperform overall",
>   "quote2": "GCAT not only consistently outperforms rule-based methods"
>  },
>  {
>   "pid": "HP03",
>   "query": "长链推理中的奖励塑形与可验证奖励信号，同 Think When You Need 方法，在平衡推理准确性与链长时采用的奖励设计有何不同？",
>   "s1": "长链推理中的奖励塑形与可验证奖励信号在平衡推理准确性与链长时采用什么奖励设计？",
>   "s2": "Think When You Need 方法在平衡推理准确性与链长时采用什么奖励设计？",
>   "gold_answer": "长链推理研究强调奖励塑形对稳定 CoT 长度增长很关键，并把缩放可验证奖励信号视为强化学习的关键；Think When You Need 则通过长度和质量比较构造奖励，在保持答案正确性的同时鼓励更简洁的解释。两者的奖励设计差异在于：前者关注长链推理能否出现并稳定增长，后者关注按问题需要抑制过度思考、兼顾简洁与质量。",
>   "quote1": "reward shaping crucial for stabilizing CoT length growth",
>   "quote2": "constructs rewards through length and quality comparisons"
>  },
>  {
>   "pid": "HP04",
>   "query": "XIFBench 与 MCBench 在指令跟随评估的可验证方式上有何不同？",
>   "s1": "XIFBench 的指令跟随评估可验证方式是什么？",
>   "s2": "MCBench 的指令跟随评估可验证方式是什么？",
>   "gold_answer": "XIFBench 通过文化可访问性标注、约束级翻译验证以及以英文需求为语义锚点的需求式评估，支持跨语言一致评估；MCBench 提供客观、确定且代码可验证的评估，并用并行参考代码检查输出。差异在于前者侧重跨语言约束的语义锚定与翻译验证，后者侧重逐步执行结果的代码化客观核验。",
>   "quote1": "cultural accessibility annotation, constraint-level translation validation",
>   "quote2": "offers an objective, deterministic and codeverifiable evaluation"
>  },
>  {
>   "pid": "HP06",
>   "query": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 同 HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？",
>   "s1": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 采用什么多语言翻译能力提升策略？",
>   "s2": "HY-MT1.5 的训练框架采用什么多语言翻译能力提升策略？",
>   "gold_answer": "LMT 用 Strategic Downsampling 缓解对称多向微调导致的方向退化，并用 Parallel Multilingual Prompting 借助类型学相关辅助语言增强跨语言迁移；HY-MT1.5 的训练框架整合通用与面向机器翻译的预训练、监督微调、on-policy 蒸馏和强化学习。差异在于 LMT 侧重数据采样与提示层面的多语言迁移策略，HY-MT1.5 侧重多阶段训练流程的组合。",
>   "quote1": "leverages typologically related auxiliary languages to enhance cross-lingual transfer",
>   "quote2": "general and MT-oriented pre-training, supervised fine-tuning, on-policy distillation"
>  },
>  {
>   "pid": "HP07",
>   "query": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，对多语言视觉语言模型评估应关注的核心问题有何启示？",
>   "s1": "Multilingual Vision-Language Models, A Survey 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？",
>   "s2": "MSTS 的发现对多语言视觉语言模型评估应关注的核心问题有何启示？",
>   "gold_answer": "MSTS 发现非英语提示会提高不安全模型响应率，并显示多模态组合可揭示纯文本不显现的安全风险；多语言视觉语言模型综述则指出跨语言能力差异、翻译式评估占主导以及语言中立与文化意识之间的张力。两者结合说明，多语言视觉语言模型评估不能只看英语或纯文本，也不能仅依赖翻译式基准，而需纳入非英语文化情境和多模态安全测试。",
>   "quote1": "non-English prompts to increase the rate of unsafe model responses",
>   "quote2": "translation-based approaches prioritizing semantic consistency"
>  },
>  {
>   "pid": "HP08",
>   "query": "面向短答案评分的自适应RAG框架与Zero-RAG，在处理外部检索知识与模型内部知识关系上有何不同？",
>   "s1": "面向短答案评分的自适应RAG框架在处理外部检索知识与模型内部知识关系上采取什么方式？",
>   "s2": "Zero-RAG在处理外部检索知识与模型内部知识关系上采取什么方式？",
>   "gold_answer": "面向短答案评分的自适应RAG根据问题和学生答案动态检索并纳入领域知识，以弥补模型领域知识不足并提高评分准确性；Zero-RAG 则用 Mastery-Score 剪枝 RAG 语料中的冗余知识，并通过 Query Router 和 Noise-Tolerant Tuning 让已掌握问题主要依赖模型内部知识。前者侧重补充外部领域知识，后者侧重削减外部冗余并更好利用内部知识。",
>   "quote1": "dynamically retrieves and incorporates domain-specific knowledge",
>   "quote2": "Mastery-Score metric to identify redundant knowledge in the RAG corpus to prune it"
>  },
>  {
>   "pid": "HP09",
>   "query": "MULTITAT与m3TQA在构建多语言表格问答数据时使用的原始数据来源有何不同？",
>   "s1": "MULTITAT在构建多语言表格问答数据时使用什么原始数据来源？",
>   "s2": "m3TQA在构建多语言表格问答数据时使用什么原始数据来源？",
>   "gold_answer": "MULTITAT从3个主流TATQA数据集中采样数据；m3TQA则先整理50张中英文真实世界表格作为源数据。",
>   "quote1": "we sample data from 3 mainstream TATQA datasets and translate it into 10 diverse languages.",
>   "quote2": "We construct m3TQA by curating 50 real-world tables in Chinese and English"
>  },
>  {
>   "pid": "HP10",
>   "query": "GRIT和面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？",
>   "s1": "GRIT在获得句子嵌入时对预训练模型做了什么处理？",
>   "s2": "面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么处理？",
>   "gold_answer": "GRIT训练一个大语言模型，通过指令区分并同时处理生成与嵌入任务；面向BERT的表示塑造方法则针对预训练模型测试token聚合和表示后处理等技术来提取句子嵌入。",
>   "quote1": "a large language model is trained to handle both generative and embedding tasks",
>   "quote2": "We test various token aggregation and representation post-processing techniques."
>  },
>  {
>   "pid": "HP12",
>   "query": "Think When You Need与多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时分别依赖什么信号或结构？",
>   "s1": "Think When You Need在减少CoT冗余时依赖什么信号或结构？",
>   "s2": "多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时依赖什么信号或结构？",
>   "gold_answer": "Think When You Need通过长度与质量比较构造奖励来约束推理链，使模型在保持正确性的同时生成更简洁解释；多位乘法和动态规划任务上的分析则发现只保留存储中间结果的token即可获得相当性能，且中间结果以潜在形式保存也不影响表现。",
>   "quote1": "Our approach constructs rewards through length and quality comparisons",
>   "quote2": "tokens that store intermediate results would achieve comparable performance"
>  },
>  {
>   "pid": "HP13",
>   "query": "Imit-MNMT与关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时分别侧重哪些机制或条件？",
>   "s1": "Imit-MNMT在缓解灾难性遗忘时侧重哪些机制或条件？",
>   "s2": "关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时侧重哪些机制或条件？",
>   "gold_answer": "Imit-MNMT借助专家模型生成伪平行语料，并用语言特定加权和翻译行为模仿来扩展新语言且减轻遗忘；灾难性遗忘条件研究发现模型与数据规模的相对比例是主要决定因素，指令遵循能力比架构更关键，跨语言对齐也可缓解遗忘。",
>   "quote1": "we leverage an expert model to generate pseudo-parallel corpora",
>   "quote2": "the relative scale between model and data size is a primary determinant of forgetting"
>  },
>  {
>   "pid": "HP15",
>   "query": "零样本长度可控摘要方法与Progress Ratio Embeddings在实现长度控制时分别采用什么途径？",
>   "s1": "零样本长度可控摘要方法在实现长度控制时采用什么途径？",
>   "s2": "Progress Ratio Embeddings在实现长度控制时采用什么途径？",
>   "gold_answer": "零样本长度可控摘要策略通过长度近似、目标调整、样本过滤和自动修订等推理期方法改善长度遵循，无需微调模型或改动架构；PRE则把与三角不耐烦信号相连的连续进度比例嵌入集成进标准Transformer架构来实现稳定的长度控制。",
>   "quote1": "without the need for model fine-tuning or architectural changes",
>   "quote2": "PRE integrates seamlessly into standard Transformer architectures"
>  },
>  {
>   "pid": "HP17",
>   "query": "TREC Deep Learning 2019 的重标注结果与 NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何互补？",
>   "s1": "TREC Deep Learning 2019 的重标注结果在检索评测资源构建上有何作用？",
>   "s2": "NeuCLIRBench 的多语种集合设计在检索评测资源构建上有何作用？",
>   "gold_answer": "TREC Deep Learning 2019 的重标注显示，判断者分歧未改变系统排名，但新相关性判断会使部分模型明显退化，因此测试集需经受重复使用后的有效性检验；NeuCLIRBench 则以大规模判断、单语/跨语言/多语言场景和强神经检索融合基线来增强区分力并减少对 BM25 的依赖。二者分别从失效风险与覆盖和基线设计两方面互补。",
>   "quote1": "some models substantially degrade with our new relevance judgments",
>   "quote2": "provide strong statistical discriminatory power to distinguish retrieval approaches"
>  }
> ]

---

## 顾问答复

[
  {"pid":"HP02","answer_leak":false,"quote_leak":false,"evidence":"子查询仅追问两组比较的结论侧重点，未给出优劣方向或关键结论，也未复述引文命题。"},
  {"pid":"HP03","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问奖励设计，未预设奖励塑形或长度质量比较等答案事实，未复述引文。"},
  {"pid":"HP04","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问两基准的可验证方式，未给出文化标注、翻译验证或代码可验证等结论，未复述引文。"},
  {"pid":"HP06","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问多语言能力提升策略，未给出采样、提示或多阶段训练等答案事实，未复述引文。"},
  {"pid":"HP07","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问两项发现对评估核心问题的启示，未陈述非英语提示风险或翻译式评估等结论。"},
  {"pid":"HP08","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问处理内外部知识关系的方式，未预设动态检索、剪枝或内部知识依赖等答案事实。"},
  {"pid":"HP09","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问两数据集构建时的原始数据来源，未给出采样来源或真实表格数量等答案事实。"},
  {"pid":"HP10","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问对预训练模型的处理，未给出生成嵌入双任务或token聚合等结论，未复述引文。"},
  {"pid":"HP12","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问减少CoT冗余所依赖的信号或结构，未给出长度质量奖励或中间结果token等答案事实。"},
  {"pid":"HP13","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问缓解灾难性遗忘的机制或条件，未给出伪语料、规模比例或指令遵循等结论。"},
  {"pid":"HP15","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问两类方法的长度控制途径，未给出推理期修订或进度比例嵌入等答案事实。"},
  {"pid":"HP17","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问两项检索评测资源构建工作的作用，未给出重标注退化、区分力或覆盖设计等结论。"}
]
