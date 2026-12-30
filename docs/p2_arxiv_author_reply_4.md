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
> ===== AR043 =====
> [文本1]
> are publicly available at: this https URL.
> [文本2]
> ResBench: A Resource-Aware Benchmark for LLM-Generated FPGA Designs
> 
> ===== AR044 =====
> [文本1]
> KoBLEX: Open Legal Question Answering with Multi-hop Reasoning
> [文本2]
> parameters could be rather inefficient. To address this limitation, we develop AirLLM, a hierarchical diffusion policy framework for communication-aware LoRA adaptation. Specifically, AirLLM models the rank configuration as a structured action vector that spans all LoRA-inserted projections. To solve the underlying high-dimensional sequential decision-making problem, a Proximal Policy Optimization (PPO) agent generates coarse-grained decisions by jointly observing wireless states and linguistic
> 
> ===== AR045 =====
> [文本1]
> s by integrating dynamic information retrieval with structured knowledge representations. This survey (1) examines retrieval mechanisms including sparse, dense, and hybrid approaches for accessing external knowledge; (2) explore text structuring techniques such as taxonomy construction, hierarchical classification, and information extraction that transform unstructured text into organized representations; and (3) investigate how these structured representations integrate with LLMs through prompt
> [文本2]
> We apply quantum distributional compositional circuit (QDisCoCirc) to 3-class sentiment analysis of financial text. In our classical simulations, we keep the Hilbert-space dimension manageable by decomposing each sentence into short contiguous chunks. Each chunk is mapped to a shallow quantum circuit, and the resulting Bloch vectors are used as a sequence of quantum tokens. Simple averaging of chunk vectors ignores word order and syntactic roles. We therefore add a small Transformer encoder over
> 
> ===== AR046 =====
> [文本1]
> which open source language models (LLaMA) can capture and preserve ToM related information and how effectively it contributes to consistent ToM reasoning in generated responses. We further investigate whether explicit manipulation of ToM related components, such as beliefs, desires, and intentions, can enhance response alignment. Experiments on two LLaMA 3 variants demonstrate that incorporating ToM informed alignment improves response quality, achieving win rates of 67 and 63 percent for the 3
> [文本2]
> Unifying Model Predictive Path Integral Control, Reinforcement Learning, and Diffusion Models for Optimal Control and Planning
> 
> ===== AR047 =====
> [文本1]
> leased embedding checkpoints with their original base LLMs and evaluate both sets on a factuality benchmark. Across every model evaluated, the embedding variants achieve markedly lower accuracy than their bases, with absolute drops ranging from 12 to 43 percentage points (median 28 pts) and typical retriever accuracies collapsing into the 25-35 % band versus the 60-70 % attained by the generative models. This degradation intensifies under a more demanding condition: when the candidate pool per q
> [文本2]
> However, these methods are heavily dependent on intricate graph structures and dataset annotations, and they often overlook the distinct speaking styles of participants. To address these challenges, we propose CMR, a Contrastive learning-based Multi-party dialogue Response generation model. CMR uses self-supervised contrastive learning to better distinguish "who says what." Additionally, by comparing speakers within the same conversation, the model captures differences in speaking styles and th
> 
> ===== AR048 =====
> [文本1]
> Machine translation (MT) systems that support low-resource languages often struggle on specialized domains. While researchers have proposed various techniques for domain adaptation, these approaches typically require model fine-tuning, making them impractical for non-technical users and small organizations. To address this gap, we propose Tulun, a versatile solution for terminology-aware translation, combining neural MT with large language model (LLM)-based post-editing guided by existing glossa
> [文本2]
> mpirically, identifies that the underlying reason for the ineffectiveness of deep layers in LLMs is the widespread usage of Pre-Layer Normalization (Pre-LN). While Pre-LN stabilizes the training of Transformer LLMs, its output variance exponentially grows with the model depth, which undesirably causes the derivative of the deep Transformer blocks to be an identity matrix, and therefore barely contributes to the training. To resolve this training pitfall, we propose LayerNorm Scaling (LNS), which
> 
> ===== AR049 =====
> [文本1]
> d model on AttriData, which is the first general-purpose judge model capable of simultaneously generating score, misattribution, and feedback. Extensive experiments and analyses are conducted to confirm the effectiveness and robustness of our proposed method.
> [文本2]
> ean toward supporting them, but often struggle with more complex claims requiring indirect reasoning. While some existing benchmarks and methods target retrieval for fact-checking, a comprehensive real-world open-domain benchmark has been lacking. In this paper, we present a real-world retrieval benchmark FactIR, derived from Factiverse production logs, enhanced with human annotations. We rigorously evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for
> 
> ===== AR050 =====
> [文本1]
> Reverse Question Answering: Can an LLM Write a Question so Hard (or Bad) that it Can't Answer?
> [文本2]
> Consensus or Conflict? Fine-Grained Evaluation of Conflicting Answers in Question-Answering
> 
> ===== AR051 =====
> [文本1]
> Control Illusion: The Failure of Instruction Hierarchies in Large Language Models
> [文本2]
> nflict, a mismatch between the inherent language priors of large language models (LLMs) and the language priors in training datasets. This conflict leads to suboptimal vision-language alignment, as MLLMs are prone to adapting to the language style of training samples. To address this issue, we propose a novel training method called Decoupled Proxy Alignment (DPA). DPA introduces two key innovations: (1) the use of a proxy LLM during pretraining to decouple the vision-language alignment process f
> 
> ===== AR052 =====
> [文本1]
> ong CoT generation while maintaining accuracy through two key strategies: first, integrating reinforcement learning with a long-short adaptive group-wise reward strategy to assess prompt complexity and provide corresponding rewards; second, implementing a logit-based reasoning mode switching loss to optimize the model's initial token choice, thereby guiding the selection of the reasoning type. Evaluations on mathematical datasets demonstrate that our model can dynamically switch between long-cha
> [文本2]
> was ordinary among those sets. Searching the bank by name placed 5.02 target items among the first ten, against 1.31 for reassigned names and 3.29 for word counts, and at least one of an item's three highest of 42 declared names matched its recorded subjects for .816 of items, against .568 for word counts, whereas a raw embedding classified items by content better. The item bank informed model choices, and performance on another bank remains untested.
> 
> ===== AR053 =====
> [文本1]
> nce with optimal prompts among candidates. More importantly, our experiment shows the efficacy of our strategy across fourteen LLMs and its applicability to a broad range of NLP tasks, highlighting its robustness
> [文本2]
> TyDi QA-WANA: A Benchmark for Information-Seeking Question Answering in Languages of West Asia and North Africa
> 
> ===== AR054 =====
> [文本1]
> representations. We introduce Cosmos, a novel approach to text generation that operates entirely in a compressed, smooth latent space tailored specifically for diffusion. This space is learned using an autoencoder trained simultaneously for token-level reconstruction and alignment with frozen activations from a pretrained language encoder, providing robust semantic grounding and enabling effective perturbation-based augmentations. Empirically, we demonstrate that text representations can be com
> [文本2]
> ounds. In this work, we introduce RephQA, a benchmark for evaluating the readability of LLMs in public health question answering (QA). It contains 533 expert-reviewed QA pairs from 27 sources across 13 topics, and includes a proxy multiple-choice task to assess informativeness, along with two readability metrics: Flesch-Kincaid grade level and professional score. Evaluation of 25 LLMs reveals that most fail to meet readability standards, highlighting a gap between reasoning and effective communi
> 
> ===== AR055 =====
> [文本1]
> n to break symmetries during inference. Building on this principle, we present Flock, a KGFM that iteratively samples random walks, encodes them into sequences via a recording protocol, embeds them with a sequence model, and aggregates representations of nodes and relations via learned pooling. Crucially, Flock respects probabilistic node-relation equivariance and is a universal approximator for isomorphism-invariant link-level functions over KGs. Empirically, Flock perfectly solves our new diag
> [文本2]
> entary components. A candidate aggregation encoder summarizes offline candidate embeddings using K-means clustering and conditions the LLM on compact global candidate information; ranking then uses inner-product scores with cached candidate embeddings. A graph-based test-time scaling mechanism allocates additional inference computation to partition-conditioned query embeddings and ensembles their ranking scores. This separates the ability to score large candidate pools from the use of additional
> 
> ===== AR056 =====
> [文本1]
> ction termed Smooth Calibration Loss (SCLoss), which aims to fulfill a necessary condition for achieving the ideal calibration state. Extensive offline experiments confirm the effectiveness of our method in achieving superior calibration performance. Moreover, deployment in Kuaishou's large-scale online video ranking system demonstrates that the method's calibration improvements translate into enhanced business metrics. The source code is available at this https URL.
> [文本2]
> arge language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies (trust internal/external knowledge, or refuse). Experiments show BRIDGE outperforms baselines by 5-15% in accuracy while maintaining balanced performance across all scenarios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG ap

---

## 顾问答复

[
  {
    "pid": "AR043",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "reason": "第一段只是没有主语的残句，仅说明某对象可在给定地址公开获取，无法识别该对象或形成不依赖外部语境的自包含问题。"
  },
  {
    "pid": "AR044",
    "usable": true,
    "query": "开放法律问答系统 KoBLEX 强调哪一种推理能力，而面向通信感知 LoRA 适配的 AirLLM 提出了什么类型的框架？",
    "answer": "KoBLEX 面向开放式法律问答，强调多跳推理；AirLLM 是面向通信感知 LoRA 适配的分层扩散策略框架。",
    "quote1": "KoBLEX: Open Legal Question Answering with Multi-hop Reasoning",
    "quote2": "AirLLM, a hierarchical diffusion policy framework for communication-aware LoRA adaptation."
  },
  {
    "pid": "AR045",
    "usable": true,
    "query": "在整合动态信息检索与结构化知识的综述中，考察了哪些访问外部知识的检索机制；而在将句子分块并映射成浅层量子电路后，为什么还要在块向量之上加入一个小型 Transformer 编码器？",
    "answer": "综述考察稀疏、稠密和混合三类检索机制；QDisCoCirc 中简单平均分块向量会忽略词序和句法角色，因此还要加入小型 Transformer 编码器。",
    "quote1": "examines retrieval mechanisms including sparse, dense, and hybrid approaches for accessing external knowledge",
    "quote2": "Simple averaging of chunk vectors ignores word order and syntactic roles. We therefore add a small Transformer encoder over"
  },
  {
    "pid": "AR046",
    "usable": true,
    "query": "在提升 LLaMA 3 回答质量的对齐实验中，融入 ToM（思维理论）相关信息取得了怎样的胜率；另有一项工作把模型预测路径积分控制、强化学习和扩散模型统一起来用于最优控制与规划，其标题是什么？",
    "answer": "在两种 LLaMA 3 变体上取得的胜率分别为 67% 和 63%；另一项工作的标题是《Unifying Model Predictive Path Integral Control, Reinforcement Learning, and Diffusion Models for Optimal Control and Planning》。",
    "quote1": "incorporating ToM informed alignment improves response quality, achieving win rates of 67 and 63 percent",
    "quote2": "Unifying Model Predictive Path Integral Control, Reinforcement Learning, and Diffusion Models for Optimal Control and Planning"
  },
  {
    "pid": "AR047",
    "usable": true,
    "query": "在事实性基准评测中，嵌入检查点相对原始基座模型的准确率绝对下降范围和典型中位数是多少；在多说话人对话响应生成中，CMR 又用什么学习方式来更好地区分“谁说了什么”？",
    "answer": "准确率绝对下降范围为 12 至 43 个百分点，中位数为 28 个百分点；CMR 使用自监督对比学习来区分“谁说了什么”。",
    "quote1": "absolute drops ranging from 12 to 43 percentage points (median 28 pts)",
    "quote2": "CMR uses self-supervised contrastive learning to better distinguish \"who says what.\""
  },
  {
    "pid": "AR048",
    "usable": true,
    "query": "Tulun 如何在不依赖模型微调的情况下把神经机器翻译与大语言模型结合；而深层 LLM 训练效果受限时，Pre-LN 的输出方差随模型深度呈现什么变化？",
    "answer": "Tulun 将神经机器翻译与由现有术语表引导的 LLM 后编辑结合，无需模型微调；Pre-LN 的输出方差会随模型深度指数增长。",
    "quote1": "Tulun, a versatile solution for terminology-aware translation, combining neural MT with large language model (LLM)",
    "quote2": "its output variance exponentially grows with the model depth"
  },
  {
    "pid": "AR049",
    "usable": true,
    "query": "在 AttriData 上提出的通用评判模型能够同时输出哪三项结果，而 FactIR 这一真实世界检索基准来自哪里、又经过了怎样的增强？",
    "answer": "该评判模型可同时生成分数、错误归因和反馈；FactIR 来自 Factiverse 的生产日志，并由人工标注加以增强。",
    "quote1": "the first general-purpose judge model capable of simultaneously generating score, misattribution, and feedback",
    "quote2": "FactIR, derived from Factiverse production logs, enhanced with human annotations."
  },
  {
    "pid": "AR050",
    "usable": true,
    "query": "大语言模型能否写出连自己都难以回答的题目，以及问答中的冲突答案应如何做细粒度评估，这两项研究的标题分别是什么？",
    "answer": "两项研究的标题分别是《Reverse Question Answering: Can an LLM Write a Question so Hard (or Bad) that it Can't Answer?》和《Consensus or Conflict? Fine-Grained Evaluation of Conflicting Answers in Question-Answering》。",
    "quote1": "Reverse Question Answering: Can an LLM Write a Question so Hard (or Bad) that it Can't Answer?",
    "quote2": "Consensus or Conflict? Fine-Grained Evaluation of Conflicting Answers in Question-Answering"
  },
  {
    "pid": "AR051",
    "usable": true,
    "query": "哪项研究探讨指令层级在大语言模型中为何失效，而 DPA 在预训练时借助什么来解耦视觉—语言对齐过程？",
    "answer": "该研究的标题是《Control Illusion: The Failure of Instruction Hierarchies in Large Language Models》；DPA 在预训练阶段使用代理 LLM 来解耦视觉—语言对齐过程。",
    "quote1": "Control Illusion: The Failure of Instruction Hierarchies in Large Language Models",
    "quote2": "DPA introduces two key innovations: (1) the use of a proxy LLM during pretraining to decouple the vision-language alignment process"
  },
  {
    "pid": "AR052",
    "usable": true,
    "query": "为引导推理类型选择而优化首个 token 的选取时，采用了什么损失；而在按名称检索条目库时，前十个结果平均包含多少目标条目，与重分配名称和按词数检索相比又如何？",
    "answer": "采用基于 logit 的推理模式切换损失；按名称检索时前十个结果平均包含 5.02 个目标条目，高于重分配名称的 1.31 个和按词数检索的 3.29 个。",
    "quote1": "implementing a logit-based reasoning mode switching loss to optimize the model's initial token choice",
    "quote2": "Searching the bank by name placed 5.02 target items among the first ten, against 1.31 for reassigned names and 3.29 for word counts"
  },
  {
    "pid": "AR053",
    "usable": true,
    "query": "一项策略在十四个大语言模型上被验证具有怎样的效果、适用于多大范围的 NLP 任务；而 TyDi QA-WANA 又是面向哪一地区语言的何种问答基准？",
    "answer": "实验表明该策略在十四个 LLM 上有效，并适用于广泛的 NLP 任务；TyDi QA-WANA 是面向西亚和北非语言的信息寻求型问答基准。",
    "quote1": "our experiment shows the efficacy of our strategy across fourteen LLMs and its applicability to a broad range of NLP tasks",
    "quote2": "TyDi QA-WANA: A Benchmark for Information-Seeking Question Answering in Languages of West Asia and North Africa"
  },
  {
    "pid": "AR054",
    "usable": true,
    "query": "Cosmos 用何种自编码器同时进行 token 级重建并与预训练语言编码器的冻结激活对齐；RephQA 又包含多少经专家审核的问答对，覆盖多少来源和主题？",
    "answer": "Cosmos 使用同时接受 token 级重建和冻结语言编码器激活对齐训练的自编码器；RephQA 包含 533 对经专家审核的问答，来自 27 个来源，覆盖 13 个主题。",
    "quote1": "trained simultaneously for token-level reconstruction and alignment with frozen activations from a pretrained language encoder",
    "quote2": "It contains 533 expert-reviewed QA pairs from 27 sources across 13 topics"
  },
  {
    "pid": "AR055",
    "usable": true,
    "query": "Flock 对节点—关系具有哪种概率性等变性质，而图式测试时扩展机制会把额外推理计算分配给哪一类查询嵌入并集成什么结果？",
    "answer": "Flock 满足概率性的节点—关系等变性；图式测试时扩展机制把额外推理计算分配给以分区为条件的查询嵌入，并集成它们的排序分数。",
    "quote1": "Flock respects probabilistic node-relation equivariance",
    "quote2": "allocates additional inference computation to partition-conditioned query embeddings and ensembles their ranking scores."
  },
  {
    "pid": "AR056",
    "usable": true,
    "query": "为达到理想校准状态而提出、旨在满足其必要条件的损失叫什么，而 BRIDGE 用哪种决策树评估知识并选择最优响应策略？",
    "answer": "该损失是 Smooth Calibration Loss（SCLoss）；BRIDGE 使用 Maximum Soft-bias Decision Tree 来评估知识并选择最优响应策略。",
    "quote1": "Smooth Calibration Loss (SCLoss), which aims to fulfill a necessary condition for achieving the ideal calibration state",
    "quote2": "Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies"
  }
]
