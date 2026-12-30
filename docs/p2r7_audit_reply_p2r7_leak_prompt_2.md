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
>   "pid": "HP18",
>   "query": "MMOA-RAG 与 Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",
>   "s1": "MMOA-RAG 在提升检索增强生成表现时采用的训练机制是什么？",
>   "s2": "Finetune-RAG 在提升检索增强生成表现时采用的训练机制是什么？",
>   "gold_answer": "MMOA-RAG 把查询重写、文档检索、文档过滤和答案生成等模块视作多智能体，以多智能体强化学习围绕最终答案的 F1 等统一奖励协调各模块；Finetune-RAG 则微调语言模型，并用模拟真实检索缺陷的 RAG 训练数据增强其抗幻觉能力。",
>   "quote1": "multi-agent reinforcement learning to harmonize all agents' goals toward a unified reward",
>   "quote2": "RAG training dataset constructed to mimic real-world imperfections"
>  },
>  {
>   "pid": "HP19",
>   "query": "ZIP 与心理学构念识别的五项提示策略评估，在提示成分如何影响模型表现上有何异同？",
>   "s1": "ZIP 中提示成分如何影响模型表现？",
>   "s2": "心理学构念识别的五项提示策略评估中提示成分如何影响模型表现？",
>   "gold_answer": "ZIP 在词级零样本指令提示中发现任务相关词的重要性层级，名词常占显著词多数，且词重要性与模型表现反向；心理学构念识别的提示策略实验则发现构念定义、任务框架和示例比 persona、思维链等更能影响分类效果。两者都表明提示的具体构成会影响 LLM，但前者聚焦单个词跨任务规律，后者聚焦分类提示要素和策略选择。",
>   "quote1": "consistently representing the majority of significant words",
>   "quote2": "the most influential features of a prompt are the construct definition, task framing"
>  },
>  {
>   "pid": "HP20",
>   "query": "对 RAG 而言，查询级扰动实验与不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？",
>   "s1": "对 RAG 而言，查询级扰动实验如何用于判断系统适用性？",
>   "s2": "对 RAG 而言，不同 LLM 能力条件下检索贡献的分析如何用于判断系统适用性？",
>   "gold_answer": "查询级扰动分析表明，常用检索器在轻微查询变化下也可能显著退化，需在通用和领域数据及端到端问答中检查各模块鲁棒性；关于检索作用的分析则指出，随着 LLM 规模与能力提升，传统 RAG 的相对优势会减弱，但在信息快速演化或领域特定而 LLM 单独不足时 RAG 仍能带来明显提升。因此判断适用性要同时权衡查询端可靠性与 LLM 自身能力缺口。",
>   "quote1": "retrievers can degrade significantly even under minor query variations",
>   "quote2": "relative advantages of traditional RAG frameworks have become less pronounced"
>  },
>  {
>   "pid": "HP21",
>   "query": "长上下文和 RAG 在长临床记录摘要与预测上的表现与长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？",
>   "s1": "长上下文和 RAG 在长临床记录摘要与预测上的表现揭示了哪些长回应忠实性改进方向？",
>   "s2": "长文档摘要中的幻觉位置分布揭示了哪些长回应忠实性改进方向？",
>   "gold_answer": "长上下文窗口能改善输入整合，却不稳定增强临床推理，RAG 只在部分情形改善幻觉且不能完全解决局限，模型在时间进展和罕见病预测上仍困难；长文档摘要则显示幻觉更集中于生成回应后段。改善长回应忠实性因此既要强化时间推理与检索使用，也要针对结尾段设计缓解和评估机制。",
>   "quote1": "do not consistently enhance clinical reasoning",
>   "quote2": "hallucinations tend to concentrate disproportionately in the latter parts"
>  },
>  {
>   "pid": "HP23",
>   "query": "GLoSS 与 IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",
>   "s1": "GLoSS 在利用用户历史改进 LLM 推荐时的核心机制是什么？",
>   "s2": "IntuRec 在利用用户历史改进 LLM 推荐时的核心机制是什么？",
>   "gold_answer": "GLoSS 先用基于 4-bit 量化并采用 LoRA 微调的 LLaMA-3 生成查询，再以语义搜索检索超出词面匹配的相关物品；IntuRec 先从用户历史生成候选集合作为推荐直觉，再经自注意力和交叉注意力转化为偏好对齐的直觉嵌入，用作潜在推理起点。",
>   "quote1": "GLoSS uses semantic search to retrieve relevant items beyond lexical matching",
>   "quote2": "the candidate set is transformed into a preference-aligned intuition embedding"
>  },
>  {
>   "pid": "HP25",
>   "query": "DualSpec与CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",
>   "s1": "DualSpec 如何弥补物品表示压缩造成的推荐信息缺失？",
>   "s2": "CVGR^2 如何弥补物品表示压缩造成的推荐信息缺失？",
>   "gold_answer": "DualSpec在压缩前学习有向物品关系，并用一个线性教师同时预测下一物品和重建原始语言嵌入，再把教师分数蒸馏给能依据上下文调整物品影响的神经学生。CVGR^2则保留多个独立构造的SID视图并加入稠密表示，以补回量化损失，同时用LBF先建立互补预测能力再引入更易利用的信号，避免联合训练偏向单一路径。因此关键差异是前者在压缩前建模关系并蒸馏，后者以多视图、稠密细化和分阶段融合来保留互补信息。",
>   "quote1": "We introduce DualSpec, which learns directed item relations before compression.",
>   "quote2": "dense representations to supplement information lost during quantization."
>  },
>  {
>   "pid": "HP26",
>   "query": "Argument-Based Comparative Question Answering Evaluation Benchmark与CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？",
>   "s1": "Argument-Based Comparative Question Answering Evaluation Benchmark 如何检验 LLM 自动评价与人工判断一致性？",
>   "s2": "CUS-QA 如何检验 LLM 自动评价与人工判断一致性？",
>   "gold_answer": "Argument-Based Comparative Question Answering Evaluation Benchmark围绕比较型问答答案建立15项评价标准，用人工标注与6个LLM标注并在多种设置下检验若干LLM和人工评价，报告两种评价具有一致性，还发现Llama-3 70B Instruct在摘要评价最好、GPT-4在回答比较问题最好。CUS-QA则用人工正确性判断检验自动指标，发现LLM-based评价指标与人工判断强相关，而传统字符串重叠指标因答案中命名实体多也表现意外地好。二者的共同点是都对照人工判断检验自动评价，差异在于前者聚焦比较型问答摘要及不同LLM的评价分工，后者覆盖文本和视觉开放问答并比较传统与LLM指标。",
>   "quote1": "demonstrate the constituency of both evaluations.",
>   "quote2": "LLM-based evaluation metrics show strong correlation with human judgment"
>  },
>  {
>   "pid": "HP28",
>   "query": "TaciTree与Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？",
>   "s1": "TaciTree 在多会话长对话中定位相关历史的机制是什么？",
>   "s2": "Memory-T1 在多会话长对话中定位相关历史的机制是什么？",
>   "gold_answer": "TaciTree把对话历史组织成多层级摘要树，不穷举全部数据，而是让模型逐层筛选相关细节来检索。Memory-T1先用时间和相关性过滤把长历史剪成候选集，再由强化学习代理选择精确证据会话，并以答案准确性、证据支撑和时间一致性多层奖励训练。两者都做由粗到细的历史筛选，差异在于TaciTree依赖层级摘要式检索，Memory-T1依赖过滤加RL证据选择并显式优化时间一致性。",
>   "quote1": "structures conversation history into multiple levels of summarization.",
>   "quote2": "first pruning the dialogue history into a candidate set using temporal and relevance filters"
>  },
>  {
>   "pid": "HP31",
>   "query": "DocBlocks与You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？",
>   "s1": "DocBlocks 在改善文档翻译上下文利用的训练路径是什么？",
>   "s2": "You Are What You Train 在改善文档翻译上下文利用的训练路径是什么？",
>   "gold_answer": "DocBlocks侧重整理高质量文档级数据并对LLM做定向微调，还把带或不带周边上下文的指令用于直接文档到文档和分块翻译等多种范式，以抓住跨句依赖并保持句级翻译表现。You Are What You Train则用不同比例的上下文相关样本构造训练数据，验证上下文样本稀疏是瓶颈，并提出两种利用现有数据的训练策略来改善上下文利用。两者都从训练数据或训练范式入手，差异是前者提供文档级语料与多范式指令微调，后者通过数据构成控制和训练策略提升上下文利用。",
>   "quote1": "targeted fine-tuning on high-quality document-level data",
>   "quote2": "with a controlled proportions of contextually relevant examples"
>  },
>  {
>   "pid": "HP32",
>   "query": "KEEP与基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？",
>   "s1": "KEEP 在融合患者数据的方式是什么？",
>   "s2": "基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式是什么？",
>   "gold_answer": "基于基因表达知识图谱的方法把多个基因表达数据集与领域知识通过知识图谱整合，再用知识图谱嵌入向量输入图神经网络和多层感知机，在三类设置下改善患者诊断。KEEP先从知识图谱生成嵌入，再用患者记录的带正则化训练自适应融入经验模式并保留本体关系，最终嵌入无需任务特定辅助训练或端到端训练，可服务多个下游应用。差异在于前者把跨数据集知识嵌入直接送入GNN或MLP完成患者诊断，后者在KG嵌入后用临床记录正则化适配并生成通用临床代码嵌入。",
>   "quote1": "integrating multiple gene expression datasets and domain-specific knowledge",
>   "quote2": "combining knowledge graph embeddings with adaptive learning from clinical data."
>  },
>  {
>   "pid": "HP37",
>   "query": "UniRec与UniMixer-V2分别采用什么模型结构组织方式来实现联合优化？",
>   "s1": "UniRec 采用什么模型结构组织方式来实现联合优化？",
>   "s2": "UniMixer-V2 采用什么模型结构组织方式来实现联合优化？",
>   "gold_answer": "UniRec让预排序与排序两个融合代理共享部分输入嵌入并在同一计算图中传递梯度，再以双轴偏好对齐和属性组相对正则协调两阶段；UniMixer-V2通过nUniMixer-Seq在单一模块内共同缩放特征交互与序列建模，并以UI-nUniMixer-Seq共享用户侧计算。",
>   "quote1": "the two fusion agents partially share input embeddings in a single computation graph",
>   "quote2": "co-scaling of feature interaction and sequence modeling within a single module"
>  },
>  {
>   "pid": "HP39",
>   "query": "Demystifying Long Chain-of-Thought Reasoning in LLMs与CoT-Evo分别采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
>   "s1": "Demystifying Long Chain-of-Thought Reasoning in LLMs 采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
>   "s2": "CoT-Evo 采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
>   "gold_answer": "Demystifying Long Chain-of-Thought Reasoning in LLMs强调可验证奖励信号与奖励塑造，并显示对含噪网页抽取答案施加过滤机制在OOD STEM等任务上有潜力；CoT-Evo从多个LLM thinkers构建推理轨迹池，加入自动检索的领域知识，并用新颖性驱动选择、反思重组和变异迭代精炼，以答案正确性、连贯性和知识利用度作适应度筛选。",
>   "quote1": "noisy, web-extracted solutions with filtering mechanisms shows strong potential",
>   "quote2": "novelty-driven selection, reflective recombination and mutation"
>  }
> ]

---

## 顾问答复

[
  {"pid":"HP18","answer_leak":false,"quote_leak":false,"evidence":"两个子查询仅询问各自训练机制，未给出结论或复述引文命题。"},
  {"pid":"HP19","answer_leak":false,"quote_leak":false,"evidence":"两个子查询均开放式询问提示成分影响，未透露具体答案或引文内容。"},
  {"pid":"HP20","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问两类分析如何用于适用性判断，未预设退化或优势结论。"},
  {"pid":"HP21","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问揭示哪些改进方向，未给出具体方向，也未复述引文。"},
  {"pid":"HP23","answer_leak":false,"quote_leak":false,"evidence":"两个子查询仅询问核心机制，未透露语义搜索或直觉嵌入等答案。"},
  {"pid":"HP25","answer_leak":false,"quote_leak":false,"evidence":"两个子查询只问如何弥补信息缺失，未给出压缩前建模或多视图等机制。"},
  {"pid":"HP26","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问如何检验一致性，未声称评价一致或强相关。"},
  {"pid":"HP28","answer_leak":false,"quote_leak":false,"evidence":"两个子查询仅询问定位机制，未透露摘要树、剪枝或强化学习等答案。"},
  {"pid":"HP31","answer_leak":false,"quote_leak":false,"evidence":"子查询只问训练路径，未给出定向微调、上下文比例等答案事实。"},
  {"pid":"HP32","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问融合患者数据的方式，未复述知识图谱嵌入或自适应学习。"},
  {"pid":"HP37","answer_leak":false,"quote_leak":false,"evidence":"子查询仅询问模型结构组织方式，未给出共享嵌入或单模块共同缩放等答案。"},
  {"pid":"HP39","answer_leak":false,"quote_leak":false,"evidence":"子查询只问获得长链推理轨迹的流程，未给出奖励塑造或变异筛选等答案。"}
]
