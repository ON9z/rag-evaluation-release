# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。
> 
> 规则：
> 1) 只依据给出的文本，不引入外部知识。
> 2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
> 3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
> 4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
> 5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
> 6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
> 7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
> {"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}
> 
> 
> 下面是本批源文本：
> 
> ===== AR015 =====
> [文本1]
> ring methods and existing cognitive debiasing techniques, SACD achieves the lowest average bias scores in both single-bias and multi-bias settings.
> [文本2]
> Financial sentiment analysis using FinBERT with application in predicting stock movement
> 
> ===== AR016 =====
> [文本1]
> . Key findings: (1) Positional bias is model-driven, with language-specific variations -- Qwen2.5-7B favors late positions, challenging assumptions of early-token bias; (2) Explicit positional guidance (e.g., correct context is at position X) reduces accuracy across languages, undermining prompt-engineering practices; (3) Aligning context with positional bias increases entropy, yet minimal entropy does not predict accuracy. (4) We further uncover that LLMs differently impose dominant word order
> [文本2]
> How Well do LLMs Compress Their Own Chain-of-Thought? A Token Complexity Approach
> 
> ===== AR017 =====
> [文本1]
> While research on dialogue response generation has primarily focused on generating coherent responses conditioning on textual context, the critical question of when to respond grounded on the temporal context remains underexplored. To bridge this gap, we propose a novel task called timely dialogue response generation and introduce the TimelyChat benchmark, which evaluates the capabilities of language models to predict appropriate time intervals and generate time-conditioned responses. Additional
> [文本2]
> lysis Tasks: The questions involve 10 different tasks, including information extraction, trend analysis, sentiment analysis and event detection, etc. We further propose a novel TMMHybridRAG method, which first leverages LLMs to convert data from other modalities (e.g., tabular, visual and time-series data) into textual format and then incorporates temporal information in each node when constructing graphs and dense indexes. Its effectiveness has been validated in extensive experiments, but notab
> 
> ===== AR018 =====
> [文本1]
> d generalization capabilities compared to traditional multi-turn RLHF, all while maintaining conversation quality. Our method offers a promising solution for creating more personalized, adaptive, and engaging conversational agents.
> [文本2]
> remaining token count leads to instability. To provide robust length control, we introduce Progress Ratio Embeddings (PRE), as continuous embeddings tied to a trigonometric impatience signal. PRE integrates seamlessly into standard Transformer architectures, providing stable length fidelity without degrading text accuracy under standard evaluation metrics. We further show that PRE generalizes well to unseen target lengths. Experiments on two widely used news-summarization benchmarks validate th
> 
> ===== AR019 =====
> [文本1]
> roach enhances both retrieval and OpenQA performance compared to baseline models, achieving results comparable to models fine-tuned with human-labeled data.
> [文本2]
> into and between the studied low-resource languages, with syntactic coverage positively correlating with translation quality; (2) Models with stronger reasoning abilities make more effective use of retrieved knowledge, generally produce better translations, and enable Pivoted Fragment-Shot to significantly improve translation quality between the Ladin variants; and (3) prompt engineering offers limited, if any, improvements when translating from a low-resource to a high-resource language, where
> 
> ===== AR020 =====
> [文本1]
> Large Language Models (LLMs) can achieve inflated scores on multiple-choice tasks by exploiting inherent biases in option positions or labels, rather than demonstrating genuine understanding. This study introduces SCOPE, an evaluation framework designed to measure and mitigate such selection bias in a dataset-independent manner. By repeatedly invoking a null prompt that lacks semantic content, SCOPE estimates each model's unique position-bias distribution. It then redistributes the answer slot a
> [文本2]
> reserve context integrity through in-place token replacements and supports flexible explanation goals, e.g., gender bias. ConceptX enables both auditing, by uncovering sources of bias, and steering, by modifying prompts to shift the sentiment or reduce the harmfulness of LLM responses, without requiring retraining. Across three LLMs, ConceptX outperforms token-level methods like TokenSHAP in both faithfulness and human alignment. Steering tasks boost sentiment shift by 0.252 versus 0.131 for ran
> 
> ===== AR021 =====
> [文本1]
> rated pre-training of billion-scale models, reducing communication costs by orders of magnitude and embedding memory by 4-5x.
> [文本2]
> ems by allowing them to filter out irrelevant context and retain critical discourse information for more accurate response retrieval.
> 
> ===== AR022 =====
> [文本1]
> HERGC: Heterogeneous Experts Representation and Generative Completion for Multimodal Knowledge Graphs
> [文本2]
> Improving MLLM's Document Image Machine Translation via Synchronously Self-reviewing Its OCR Proficiency
> 
> ===== AR023 =====
> [文本1]
> Five Inventory and by addressing the possibility of training data contamination, we examine the dimensional variability and dominance of LLMs across five core personality dimensions: Openness, Conscientiousness, Extraversion, Agreeableness, and Neuroticism. Our findings reveal that LLMs exhibit unique dominant traits, varying characteristics, and distinct personality profiles even within the same family of models.
> [文本2]
> Smart contract-based automation of financial derivatives offers substantial efficiency gains, but its real-world adoption is constrained by the complexity of translating financial specifications into gas-efficient executable code. In particular, generating code that is both functionally correct and economically viable from high-level specifications, such as the Common Domain Model (CDM), remains a significant challenge. This paper introduces a Reinforcement Learning (RL) framework to generate fu
> 
> ===== AR024 =====
> [文本1]
> Deploying Large Language Models (LLMs) for question answering (QA) over lengthy contexts is a significant challenge. In industrial settings, this process is often hindered by high computational costs and latency, especially when multiple questions must be answered based on the same context. In this work, we explore the capabilities of LLMs to answer multiple questions based on the same conversational context. We conduct extensive experiments and benchmark a range of both proprietary and public m
> [文本2]
> itional distribution of hallucination within generated text, particularly in long outputs. In this work, we investigate where hallucinations occur in LLM-based long response generation, using long document summarization as a key case study. Focusing on the challenging setting of long context-aware long response generation, we find a consistent and concerning phenomenon: hallucinations tend to concentrate disproportionately in the latter parts of the generated long response. To understand this bi
> 
> ===== AR025 =====
> [文本1]
> From Generative to Episodic: Sample-Efficient Replicable Reinforcement Learning
> [文本2]
> to long-term and short-term dimensions. Employing fixed-effects models and a staggered difference-in-differences (DID) design, we find that digital transformation significantly promotes corporate financial asset allocation, with a more pronounced effect on short-term than long-term allocations. Mechanism analyses reveal that digitalization operates through dual channels: broadening investment avenues and enhancing information processing capabilities. Specifically, it enables firms to allocate lo
> 
> ===== AR026 =====
> [文本1]
> ables and texts frequently appear in non-English languages. To address the limitations, we propose the first multilingual TATQA dataset (MULTITAT). Specifically, we sample data from 3 mainstream TATQA datasets and translate it into 10 diverse languages. To align the model TATQA capabilities in English with other languages, we develop a baseline, Ours. Experimental results reveal that the performance on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the nec
> [文本2]
> -source large language models: BART, FLAN-T5, LLaMA-3-8B, and Gemma-7B, across five diverse datasets CNN/DM, Gigaword, News Summary, XSum, and BBC News. The evaluation employs widely recognized automatic metrics, including ROUGE-1, ROUGE-2, ROUGE-L, BERTScore, and METEOR, to assess the models' capabilities in generating coherent and informative summaries. The results reveal the comparative strengths and limitations of these models in processing various text types.
> 
> ===== AR027 =====
> [文本1]
> els such as GPT-4o achieve merely 60%+ correctness in multimodal fact-seeking QA on VisualSimpleQA and 30%+ on VisualSimpleQA-hard. Furthermore, the decoupled evaluation across these models highlights substantial opportunities for improvement in both visual and linguistic modules. The dataset is available at this https URL.
> [文本2]
> LLM-Based Compact Reranking with Document Features for Scientific Retrieval
> 
> ===== AR028 =====
> [文本1]
> an Recall@10 by 23.06% over the strongest baseline.
> [文本2]
> aluate our model on test splits of the datasets achieving zero-shot 72.39\% accuracy when bounded to 250 authors, a 54\% and 56\% higher than RoBERTa embeddings. We qualitatively assess the representations with different data visualizations on the available datasets, observing features such as gender, age, or occupation of the author.

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "在偏见缓解与金融文本分析这两类模型中，SACD 在单偏见和多偏见设置下的平均偏见分数表现如何，而采用 FinBERT 的金融情感分析可预测哪类市场变化？",
    "answer": "SACD 在单偏见和多偏见设置下都取得最低的平均偏见分数；采用 FinBERT 的金融情感分析可用来预测股价走势。",
    "quote1": "SACD achieves the lowest average bias scores in both single-bias and multi-bias settings.",
    "quote2": "Financial sentiment analysis using FinBERT with application in predicting stock movement"
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "在评估大语言模型的位置偏差及其自我压缩推理链的能力时，Qwen2.5-7B 更偏好靠前还是靠后的位置，显式位置引导对跨语言准确率有何影响，而这类思维链压缩研究采用什么分析路径？",
    "answer": "Qwen2.5-7B 偏好靠后的位置；显式位置引导会降低各语言上的准确率。关于压缩自身思维链的研究采用 token complexity 分析路径。",
    "quote1": "Positional bias is model-driven, with language-specific variations -- Qwen2.5-7B favors late positions",
    "quote2": "How Well do LLMs Compress Their Own Chain-of-Thought? A Token Complexity Approach"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "在时间感知建模用于对话与多模态检索增强的两种场景中，TimelyChat 要求模型预测什么并生成怎样的回复，而 TMMHybridRAG 在把其他模态转成文本后，如何将时间信息纳入图与稠密索引的节点？",
    "answer": "TimelyChat 评估语言模型预测合适时间区间的能力，并要求生成以时间为条件的回复；TMMHybridRAG 在把表格、视觉和时序等其他模态转为文本后，在构建图和稠密索引时把时间信息加入每个节点。",
    "quote1": "predict appropriate time intervals and generate time-conditioned responses",
    "quote2": "incorporates temporal information in each node when constructing graphs and dense indexes"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "在改进会话代理与新闻摘要长度控制的模型中，相比传统多轮 RLHF，所提会话方法的泛化能力和对话质量如何，而 PRE 绑定到何种连续信号并如何在标准评测下保持长度保真而不损伤文本准确率？",
    "answer": "该会话方法被认为相较传统多轮 RLHF 具有更强泛化能力，同时保持对话质量；PRE 是绑定到三角不耐烦信号的连续嵌入，可无缝接入标准 Transformer，在不降低标准指标下文本准确率的同时稳定控制长度。",
    "quote1": "generalization capabilities compared to traditional multi-turn RLHF, all while maintaining conversation quality.",
    "quote2": "providing stable length fidelity without degrading text accuracy under standard evaluation metrics"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "在将检索用于开放问答与低资源语言翻译的场景中，所提检索增强方法相对基线在检索和 OpenQA 上表现如何，而推理能力更强的模型会怎样利用检索知识并影响翻译结果？",
    "answer": "所提方法相对基线提升了检索和开放问答表现，并达到与用人工标注数据微调模型相当的结果；推理能力更强的模型会更有效地利用检索知识，通常产生更好的翻译。",
    "quote1": "enhances both retrieval and OpenQA performance compared to baseline models",
    "quote2": "Models with stronger reasoning abilities make more effective use of retrieved knowledge, generally produce better translations"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "在减轻选择题选项偏置与进行概念级模型干预时，SCOPE 通过什么提示操作估计每个模型的位置偏置分布，而 ConceptX 依靠何种无需重训的处理同时实现偏置溯源和回答引导？",
    "answer": "SCOPE 反复调用不含语义内容的空提示来估计每个模型特有的位置偏置分布，并据此重分配答案槽；ConceptX 通过原位替换 token 和修改提示，在无需重训练的情况下支持偏置溯源与引导，可改变情感或降低回答的危害性。",
    "quote1": "By repeatedly invoking a null prompt that lacks semantic content, SCOPE estimates each model's unique position-bias distribution.",
    "quote2": "ConceptX enables both auditing, by uncovering sources of bias, and steering, by modifying prompts"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "在提升十亿级模型预训练与响应检索效率的技术中，一种方法把通信成本和嵌入内存分别降低到什么程度，而允许系统过滤无关上下文并保留关键话语信息的机制会带来什么效果？",
    "answer": "前者把通信成本降低数个数量级，并把嵌入内存减少 4-5 倍；后者可过滤无关上下文、保留关键话语信息，从而获得更准确的响应检索。",
    "quote1": "reducing communication costs by orders of magnitude and embedding memory by 4-5x.",
    "quote2": "allowing them to filter out irrelevant context and retain critical discourse information for more accurate response retrieval."
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "在梳理多模态知识图谱补全和文档图像机器翻译时，HERGC 包含哪些表示与补全思路，而改进 MLLM 文档图像翻译的方法强调同步自检哪项能力？",
    "answer": "HERGC 指异质专家表示与生成式补全，面向多模态知识图谱；另一方法通过同步自检其 OCR 能力来改进 MLLM 的文档图像机器翻译。",
    "quote1": "HERGC: Heterogeneous Experts Representation and Generative Completion for Multimodal Knowledge Graphs",
    "quote2": "Improving MLLM's Document Image Machine Translation via Synchronously Self-reviewing Its OCR Proficiency"
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "大语言模型即使在同一个模型家族内也会呈现怎样的主导特质和人格画像，而面向智能合约自动化的强化学习框架又要求从 CDM 这类高层规范生成具备哪些性质的代码？",
    "answer": "大语言模型会表现出独特的主导特质、各异的特征和不同的人格画像，即使同属一个模型家族也是如此；相关强化学习框架要求从 CDM 等高层规范生成既功能正确又经济可行的代码。",
    "quote1": "LLMs exhibit unique dominant traits, varying characteristics, and distinct personality profiles even within the same family of models.",
    "quote2": "generating code that is both functionally correct and economically viable from high-level specifications"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "用大语言模型基于同一长上下文回答多个问题时，工业部署通常受哪些计算成本和延迟制约，而长文档摘要等长篇生成任务里的幻觉主要集中在回答的什么位置？",
    "answer": "工业部署会受到高计算成本与延迟的制约，尤其是必须基于同一上下文回答多个问题时；长篇摘要等长响应生成中的幻觉则不成比例地集中在生成内容的后部。",
    "quote1": "hindered by high computational costs and latency, especially when multiple questions must be answered based on the same context",
    "quote2": "hallucinations tend to concentrate disproportionately in the latter parts of the generated long response"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "可复现强化学习研究标题中的从生成式到情景式转向和样本效率主张是什么，而企业数字化转型对短期和长期金融资产配置的影响有何差异？",
    "answer": "该强化学习研究强调从生成式到情景式的转向，并聚焦样本高效且可复现的强化学习；数字化转型显著促进企业金融资产配置，且对短期配置的影响比对长期配置更明显。",
    "quote1": "From Generative to Episodic: Sample-Efficient Replicable Reinforcement Learning",
    "quote2": "with a more pronounced effect on short-term than long-term allocations"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "MULTITAT 上非英语数据相对英语的平均性能降幅是多少，而多模型新闻摘要评测采用了哪五项自动指标？",
    "answer": "非英语数据相对英语的平均性能降幅为 19.4%；新闻摘要评测使用 ROUGE-1、ROUGE-2、ROUGE-L、BERTScore 和 METEOR 五项自动指标。",
    "quote1": "the performance on non-English data in MULTITAT drops by an average of 19.4% compared to English",
    "quote2": "ROUGE-1, ROUGE-2, ROUGE-L, BERTScore, and METEOR, to assess the models' capabilities"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "GPT-4o 在 VisualSimpleQA 及其困难子集上的正确率大致是多少，而面向科学文献检索的紧凑重排方案结合了哪类模型与文档特征？",
    "answer": "GPT-4o 在 VisualSimpleQA 上仅达到 60%+ 正确率，在困难子集上仅 30%+；该紧凑重排方案基于大语言模型，并结合文档特征用于科学检索。",
    "quote1": "60%+ correctness in multimodal fact-seeking QA on VisualSimpleQA and 30%+ on VisualSimpleQA-hard.",
    "quote2": "LLM-Based Compact Reranking with Document Features for Scientific Retrieval"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "某检索方法相对最强基线把 Recall@10 提高了多少，而限定作者数为 250 时，所提作者表示达到多高的零样本准确率并比 RoBERTa 嵌入高多少？",
    "answer": "该检索方法相对最强基线将 Recall@10 提高 23.06%；限定 250 位作者时，所提表示的零样本准确率为 72.39%，摘录称比 RoBERTa 嵌入高出 54% 和 56%。",
    "quote1": "an Recall@10 by 23.06% over the strongest baseline.",
    "quote2": "zero-shot 72.39\\% accuracy when bounded to 250 authors, a 54\\% and 56\\% higher than RoBERTa embeddings."
  }
]
