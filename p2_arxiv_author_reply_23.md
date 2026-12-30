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
> ===== AR309 =====
> [文本1]
> The underlying structures of self-attention: symmetry, directionality, and emergent dynamics in Transformer training
> [文本2]
> , covering applications from finite state machines to financial computing. Our open-source evaluation framework automatically tests LLMs by generating Verilog code, verifying correctness, and measuring resource usage. The experiments, which primarily analyze Lookup Table (LUT) usage, reveal significant differences among LLMs, demonstrating ResBench's capability to identify models that generate more resource-optimized FPGA designs.
> 
> ===== AR310 =====
> [文本1]
> e. In this paper, we propose PART, a contrastively trained model fit to learn \textbf{authorship embeddings} instead of semantics. We train our model on ~1.5M texts belonging to 1162 literature authors, 17287 blog posters and 135 corporate email accounts; a heterogeneous set with identifiable writing styles. We evaluate the model on current challenges, achieving competitive performance. We also evaluate our model on test splits of the datasets achieving zero-shot 72.39\% accuracy when bounded to
> [文本2]
> , 0.9%, and 8.9% on Rec-Movie, Rec-Toy, MS MARCO, and ESCI, respectively. On RBench-Small, the reported task scores improve by 26.7% on Rec-Music and 6.1% on Routing-Balance; on the 6.8M-candidate Rec-Clothing task, the improvement over Tiger is 27.0%. Ablations support the complementary contributions of candidate aggregation and test-time ensembling. These results demonstrate a practical approach to million-scale LLM ranking, with test-time computation providing an additional means of improving
> 
> ===== AR311 =====
> [文本1]
> A Financial Brain Scan of the LLM
> [文本2]
> estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text.
> 
> ===== AR312 =====
> [文本1]
> stency throughout the generation process. The code and demo are available at: this https URL.
> [文本2]
> Learning Composable Chains-of-Thought
> 
> ===== AR313 =====
> [文本1]
> Most conventional Retrieval-Augmented Generation (RAG) pipelines rely on relevance-based retrieval, which often misaligns with utility -- that is, whether the retrieved passages actually improve the quality of the generated text specific to a downstream task such as question answering or query-based summarization. The limitations of existing utility-driven retrieval approaches for RAG are that, firstly, they are resource-intensive typically requiring query encoding, and that secondly, they do no
> [文本2]
> Recent studies have demonstrated that large language models (LLMs) exhibit significant biases in evaluation tasks, particularly in preferentially rating and favoring self-generated content. However, the extent to which this bias manifests in fact-oriented tasks, especially within retrieval-augmented generation (RAG) frameworks, where keyword extraction and factual accuracy take precedence over stylistic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical
> 
> ===== AR314 =====
> [文本1]
> Towards Stable and Personalised Profiles for Lexical Alignment in Spoken Human-Agent Dialogue
> [文本2]
> Large Language Models for Predictive Analysis: How Far Are They?
> 
> ===== AR315 =====
> [文本1]
> Sentence embedding methods have made remarkable progress, yet they still struggle to capture the implicit semantics within sentences. This can be attributed to the inherent limitations of conventional sentence embedding methods that assign only a single vector per sentence. To overcome this limitation, we propose DualCSE, a sentence embedding method that assigns two embeddings to each sentence: one representing the explicit semantics and the other representing the implicit semantics. These embed
> [文本2]
> Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction
> 
> ===== AR316 =====
> [文本1]
> ms generally participate in various ways and local subgraphs, making it hard to find whether an observed motif is really informative or only a consequence of node degree. Toaddress this key limitation, we proposed a Degree-Null Motif Surprisal Closure model for recommendation. This method evaluates motif closures against a degree-preserving null expectation and retains only those closures that are surprising beyond popularity effects. Furthermore, a sparse motif-enhanced graph view is formed fro
> [文本2]
> Large language models (LLMs) struggle with precise length control, particularly in zero-shot settings. We conduct a comprehensive study evaluating LLMs' length control capabilities across multiple measures and propose practical methods to improve controllability. Our experiments with LLaMA 3 reveal stark differences in length adherence across measures and highlight inherent biases of the model. To address these challenges, we introduce a set of methods: length approximation, target adjustment, s
> 
> ===== AR317 =====
> [文本1]
> Adaptive Deep Reasoning: Triggering Deep Thinking When Needed
> [文本2]
> ed CRS framework SAPIENT. SAPIENT consists of a conversational agent (S-agent) and a conversational planner (S-planner). S-planner builds a conversational search tree with MCTS based on the initial actions proposed by S-agent to find conversation plans. The best conversation plans from S-planner are used to guide the training of S-agent, creating a self-training loop where S-agent can iteratively improve its capability for conversational planning. Furthermore, we propose an efficient variant SAP
> 
> ===== AR318 =====
> [文本1]
> SignSGD with momentum behaves similarly to Adam as the batch size varies. We revisit existing explanations for the optimizer gap, including heavy-tailed class imbalance, directional sharpness, and heterogeneity. These lenses describe important aspects of SGD failure, but do not explain why increasing stochasticity can shrink the Adam-SGD gap without performance deterioration. Motivated by this, we study SignSGD as the simplest algorithm that exhibits the relevant batch-size dependence. Combinin
> [文本2]
> Generative recommenders decode items as semantic IDs (SIDs) from interaction history, yet users often express immediate preferences in natural language, including negations and mixed requests like "something lighthearted, no politics." Fine-tuning the recommender on such requests causes request misreading: in diagnostic probes, polarity accuracy on held-out negation idioms falls from 67.6% to 40.0%, and single-polarity controllers cannot express mixed constraints. We propose ReqSteer, which keep
> 
> ===== AR319 =====
> [文本1]
> Large language models (LLMs) are very costly and inefficient to update with new information. To address this limitation, retrieval-augmented generation (RAG) has been proposed as a solution that dynamically incorporates external knowledge during inference, improving factual consistency and reducing hallucinations. Despite its promise, RAG systems face practical challenges-most notably, a strong dependence on the quality of the input query for accurate retrieval. In this paper, we investigate the
> [文本2]
> Typed decision models predict probability distributions over a specified answer set given an input state and a question. This makes them a natural fit for reranking in information retrieval, where these probabilities can provide relevance scores and candidate preferences. However, suitable ranking formulations and their effectiveness remain underexplored. In this paper, we introduce JevRerank with three formulations: pointwise relevance scoring, pairwise document comparison, and listwise ranking
> 
> ===== AR320 =====
> [文本1]
> can reflect the representation of a language within the model. Then, we demonstrate that the encoder transfers the source language to the representational subspace of the target language instead of the language-agnostic state. Thus, the zero-shot translation deficiency arises because the representation of a translation is entangled with other languages and not transferred to the target language effectively. Based on our findings, we propose two methods: 1) low-rank language-specific embedding at
> [文本2]
> herently present in base models, but incentivizing these skills effectively for complex tasks via RL demands significant compute, and measuring their emergence requires a nuanced approach. These insights provide practical guidance for optimizing training strategies to enhance long CoT reasoning in LLMs. Our code is available at: this https URL.
> 
> ===== AR321 =====
> [文本1]
> Selective retrieval improves the accuracy and efficiency of retrieval-augmented generation (RAG) by reducing distractions from low-quality retrievals. However, existing approaches underutilize the inherent knowledge of large language models (LLMs), leading to suboptimal retrieval decisions and degraded generation performance. To bridge this gap, we propose Self-Routing RAG (SR-RAG), a novel framework that binds selective retrieval with knowledge verbalization. SR-RAG enables an LLM to dynamicall
> [文本2]
> Natural language interaction with agentic Artificial Intelligence (AI), driven by Large Language Models (LLMs), is expected to remain a dominant paradigm in the near future. While humans instinctively align their communication with mental states -- an ability known as Theory of Mind (ToM), current LLM powered systems exhibit significant limitations in this regard. This study examines the extent to which open source language models (LLaMA) can capture and preserve ToM related information and how
> 
> ===== AR322 =====
> [文本1]
> e significantly improves the ability of LLMs to reason over long-term conversations with implicit contextual dependencies.
> [文本2]
> Large vision-language models (LVLMs) have demonstrated remarkable achievements, yet the generation of non-factual responses remains prevalent in fact-seeking question answering (QA). Current multimodal fact-seeking benchmarks primarily focus on comparing model outputs to ground truth answers, providing limited insights into the performance of modality-specific modules. To bridge this gap, we introduce VisualSimpleQA, a multimodal fact-seeking benchmark with two key features. First, it enables st

---

## 顾问答复

[
  {
    "pid": "AR309",
    "usable": true,
    "query": "一项关于Transformer训练的研究要从对称性、方向性和涌现动态理解自注意力结构，另一项开源框架则让大语言模型生成Verilog并自动验证与计量资源，且主要考察查找表用量。若把两者都作为评估切入点，各自的核心关注是什么？",
    "answer": "前者关注Transformer训练中自注意力的底层结构，包括对称性、方向性和涌现动态；后者是开源评测框架，通过自动生成Verilog、验证正确性和测量资源用量来测试LLM，主要分析查找表（LUT）使用量，从而识别能生成更节省FPGA设计资源的模型。",
    "quote1": "symmetry, directionality, and emergent dynamics in Transformer training",
    "quote2": "automatically tests LLMs by generating Verilog code, verifying correctness, and measuring resource usage."
  },
  {
    "pid": "AR310",
    "usable": true,
    "query": "一个对比训练模型专门学习作者身份嵌入，并在受限期零样本设置下报告72.39%的准确率；另一个面向百万级候选的大语言模型排序方案则在Rec-Clothing任务上相对Tiger提升27.0%。这两个数值分别对应怎样的方法目标和比较结果？",
    "answer": "作者身份嵌入模型PART不以语义而以写作风格为目标，在异质作者、博主和企业邮箱文本上训练，并在所报告的受限零样本设置下得到72.39%准确率。百万级候选排序方案在680万候选的Rec-Clothing任务上比Tiger高27.0%，消融表明候选聚合与测试时集成具有互补贡献，说明测试时计算可进一步改善LLM排序。",
    "quote1": "achieving zero-shot 72.39\\% accuracy when bounded to",
    "quote2": "on the 6.8M-candidate Rec-Clothing task, the improvement over Tiger is 27.0%."
  },
  {
    "pid": "AR311",
    "usable": true,
    "query": "一项以“金融脑扫描”审视大语言模型的研究，与一项分析CLIP模态间隔的研究，各自关注什么；后者的间隔如何估计，又被认为优化了哪种匹配？",
    "answer": "该大语言模型研究从金融脑扫描视角展开；CLIP分析通过计算与模态均值向量的余弦相似度来估计模态间隔，并发现这一间隔优化了图像与文本的一致性分布匹配。",
    "quote1": "A Financial Brain Scan of the LLM",
    "quote2": "estimated by simply computing the cosine similarity to the modality mean vector."
  },
  {
    "pid": "AR312",
    "usable": true,
    "query": "一项工作强调生成全过程的一致性并提供代码与演示，另一项主题是学习可组合思维链。若要同时把握生成质量与推理结构，这两个研究方向各自聚焦什么？",
    "answer": "前者关注在生成过程中保持一致性，并公开代码和演示；后者聚焦学习可组合的思维链。",
    "quote1": "throughout the generation process. The code and demo are available at: this https URL.",
    "quote2": "Learning Composable Chains-of-Thought"
  },
  {
    "pid": "AR313",
    "usable": true,
    "query": "检索增强生成若从相关性检索转向更重视对下游回答的实际效用，会遇到哪些已被指出的限制；同时，在事实型RAG评价中，为什么大语言模型偏好自身生成内容的偏差尤其值得查清？",
    "answer": "效用驱动的检索被指出的限制之一是资源密集、通常需要查询编码，此外还提出第二项限制但现有内容未完整展开。LLM在评价中会优先评分并偏好自身生成的内容；而在关键词提取和事实准确优先于风格的事实型RAG中，这种偏差的显现程度仍不清楚，因此需要专门模拟相关情形来研究。",
    "quote1": "Most conventional Retrieval-Augmented Generation (RAG) pipelines rely on relevance-based retrieval",
    "quote2": "particularly in preferentially rating and favoring self-generated content."
  },
  {
    "pid": "AR314",
    "usable": true,
    "query": "口语人机对话中的词汇对齐若要采用稳定且个性化的画像，会朝什么研究目标推进；与此相对，评估大语言模型用于预测分析时，研究追问的能力边界是什么？",
    "answer": "前一个方向追求口语人机对话中稳定且个性化的词汇对齐画像；后一个方向追问大语言模型用于预测分析时究竟能达到何种程度。",
    "quote1": "Towards Stable and Personalised Profiles for Lexical Alignment in Spoken Human-Agent Dialogue",
    "quote2": "Large Language Models for Predictive Analysis: How Far Are They?"
  },
  {
    "pid": "AR315",
    "usable": true,
    "query": "面对单句只用一个向量难以表达隐含语义的问题，双嵌入句向量方法准备如何分工显式与隐含语义；而转化率预测若不只看点击路径，又提出哪类监督信号？",
    "answer": "DualCSE为每个句子分配两个嵌入，一个表示显式语义，另一个表示隐含语义。转化率预测方向则提出超越点击路径的跨入口顺序监督。",
    "quote1": "we propose DualCSE, a sentence embedding method that assigns two embeddings to each sentence",
    "quote2": "Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction"
  },
  {
    "pid": "AR316",
    "usable": true,
    "query": "推荐中如何把真正出人意料的模体闭合与节点度数或流行度造成的后果区分开；而在大语言模型长度控制研究中，面对不同度量上的遵循差异和LLaMA 3的固有偏差，已提出哪些办法来提升可控性？",
    "answer": "Degree-Null Motif Surprisal Closure用保持度数的零假设期望评估模体闭合，只保留超出流行度效应的意外闭合，再形成稀疏模体增强图视图。长度控制方面，研究以多种度量评估LLaMA 3及模型偏差，提出长度近似和目标调整等方法，后续方法列表未完整显示。",
    "quote1": "evaluates motif closures against a degree-preserving null expectation and retains only those closures that are surprising",
    "quote2": "Our experiments with LLaMA 3 reveal stark differences in length adherence across measures and highlight inherent biases of the model."
  },
  {
    "pid": "AR317",
    "usable": true,
    "query": "在强调需要时才触发深度思考的适应性推理思路下，SAPIENT里的规划器怎样借助MCTS和对话代理提出的初始动作找到对话计划，并反过来促进代理自我改进？",
    "answer": "适应性深度推理关注按需触发深层思考；SAPIENT中的S-planner依据S-agent提出的初始动作，用MCTS构建对话搜索树以寻找计划，再以最佳计划指导S-agent训练，形成自训练循环，使S-agent迭代提升对话规划能力。",
    "quote1": "Adaptive Deep Reasoning: Triggering Deep Thinking When Needed",
    "quote2": "S-planner builds a conversational search tree with MCTS based on the initial actions proposed by S-agent to find conversation plans."
  },
  {
    "pid": "AR318",
    "usable": true,
    "query": "优化器研究把带动量的SignSGD视为随批量大小变化而更接近Adam的最简分析对象，它试图解释哪种差距，以及为何随机性增加能缩小该差距而不损害性能；生成式推荐器微调后对否定习语的极性准确率又降了多少，ReqSteer要纠正什么问题？",
    "answer": "SignSGD（带动量）被作为呈现相关批量依赖的最简算法，用来研究Adam与SGD之间的优化器差距；重尾类不平衡、方向锐度和异质性等解释未能说明为何提高随机性可在不降低性能时缩小该差距。生成式推荐器微调后，留出否定习语的极性准确率从67.6%降至40.0%，且单极性控制器无法表达混合约束，ReqSteer旨在解决这种请求误读。",
    "quote1": "SignSGD with momentum behaves similarly to Adam as the batch size varies.",
    "quote2": "polarity accuracy on held-out negation idioms falls from 67.6% to 40.0%"
  },
  {
    "pid": "AR319",
    "usable": true,
    "query": "RAG虽能在推理时动态引入外部知识，但为何实际检索仍容易受输入查询质量牵制；若用带类型的决策模型为信息检索结果重排，JevRerank提出了哪三种候选比较或排序建模方式？",
    "answer": "RAG能在推理时引入外部知识并改善事实一致性、减少幻觉，但其检索准确性仍强烈依赖输入查询质量。JevRerank利用带类型决策模型给出的答案集概率提供相关性和候选偏好，提出逐点相关性打分、成对文档比较和列表级排序三种形式。",
    "quote1": "a strong dependence on the quality of the input query for accurate retrieval",
    "quote2": "JevRerank with three formulations: pointwise relevance scoring, pairwise document comparison, and listwise ranking"
  },
  {
    "pid": "AR320",
    "usable": true,
    "query": "零样本翻译缺陷被归因于翻译表征与其他语言纠缠、未能有效进入目标语言表征子空间，针对此提出了哪类语言特定嵌入；而对于通过强化学习激励复杂任务技能以增强长链思维推理，为什么现有做法在算力和效果测量上都面临要求？",
    "answer": "研究发现编码器把源语言转移到目标语言的表征子空间而非语言无关状态，零样本翻译缺陷源于翻译表征与其他语言纠缠且未有效转移到目标语言，因此提出低秩语言特定嵌入等方法。长链思维方面，相关技能可能内在于基座模型，但用RL激励复杂任务技能需要大量算力，且能力涌现需要细致测量，以指导训练策略优化。",
    "quote1": "encoder transfers the source language to the representational subspace of the target language",
    "quote2": "incentivizing these skills effectively for complex tasks via RL demands significant compute"
  },
  {
    "pid": "AR321",
    "usable": true,
    "query": "选择性检索虽可减少低质量检索干扰，却可能没有充分利用LLM自身知识；SR-RAG如何把检索决策与知识表达结合起来，同时，在自然语言智能体交互中研究LLaMA对心智理论相关信息的保留又针对什么不足？",
    "answer": "SR-RAG把选择性检索与知识口头化绑定，使LLM能动态结合自身知识与检索决策。自然语言智能体交互中，人类会依据心智状态调整沟通，而当前LLM驱动系统在心智理论方面存在明显局限，因此研究考察开源LLaMA能否捕捉并保留ToM相关信息。",
    "quote1": "we propose Self-Routing RAG (SR-RAG), a novel framework that binds selective retrieval with knowledge verbalization",
    "quote2": "This study examines the extent to which open source language models (LLaMA) can capture and preserve ToM related information"
  },
  {
    "pid": "AR322",
    "usable": true,
    "query": "一项工作报告其方法能提升LLM处理带隐含上下文依赖的长期对话推理；另一项工作因LVLM在事实寻求问答中仍常生成非事实回答而推出VisualSimpleQA。后者认为现有评测的缺口是什么，两者分别改善或诊断哪类能力？",
    "answer": "前者提升了LLM在有隐含上下文依赖的长期对话中的推理能力。VisualSimpleQA面向多模态事实寻求问答；现有基准主要将模型输出与标准答案比较，难以揭示模态特定模块的表现，因此该基准用于诊断LVLM的非事实回答并弥补这一缺口。",
    "quote1": "significantly improves the ability of LLMs to reason over long-term conversations with implicit contextual dependencies",
    "quote2": "the generation of non-factual responses remains prevalent in fact-seeking question answering (QA)"
  }
]
