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
> ===== AR477 =====
> [文本1]
> blishes KeyB2+ as a practical and effective solution for scalable long-document reranking with LLMs.
> [文本2]
> LLM-based Interactive Drama is a novel AI-based dialogue scenario, where the user (i.e. the player) plays the role of a character in the story, has conversations with characters played by LLM agents, and experiences an unfolding story. This paper begins with understanding interactive drama from two aspects: Immersion, the player's feeling of being present in the story, and Agency, the player's ability to influence the story world. Both are crucial to creating an enjoyable interactive experience,
> 
> ===== AR478 =====
> [文本1]
> ly evaluate state-of-the-art retrieval models in a zero-shot setup on FactIR and offer insights for developing practical retrieval systems for fact-checking. Code and data are available at this https URL.
> [文本2]
> Tabby: A Language Model Architecture for Tabular and Structured Data Synthesis
> 
> ===== AR479 =====
> [文本1]
> imiting adaptability and increasing operational complexity. This work introduces a transformer-based RL framework that unifies multi-phase trajectory optimization through a single policy architecture, leveraging the transformer's inherent capacity to model extended temporal contexts. Building on proximal policy optimization (PPO), our framework replaces conventional recurrent networks with a transformer encoder-decoder structure, enabling the agent to maintain coherent memory across mission phas
> [文本2]
> Decoupled Proxy Alignment: Mitigating Language Prior Conflict for Multimodal Alignment in MLLM
> 
> ===== AR480 =====
> [文本1]
> with human judgments. Experimental results show that ParSeR consistently outperforms strong baselines, achieving the best results across multiple LLMs. Notably, compared to standard retrieval with GPT-4o, ParSeR achieves +37.91 higher F1 and +30.81 higher LF-Eval. Further analyses reveal that ParSeR efficiently delivers consistent performance across reasoning depths, with ablations confirming the effectiveness of ParSeR.
> [文本2]
> Subgraph matching is vital in knowledge graph (KG) question answering, molecule design, scene graph, code and circuit search, etc. Neural methods have shown promising results for subgraph matching. Our study of recent systems suggests refactoring them into a unified design space for graph matching networks. Existing methods occupy only a few isolated patches in this space, which remains largely uncharted. We undertake the first comprehensive exploration of this space, featuring such axes as atte
> 
> ===== AR481 =====
> [文本1]
> ributes to the training. To resolve this training pitfall, we propose LayerNorm Scaling (LNS), which scales the variance of output of the layer normalization inversely by the square root of its depth. This simple modification mitigates the output variance explosion of deeper Transformer layers, improving their contribution. Across a wide range of model sizes (130M to 7B), our experiments show that LNS consistently outperforms previous normalization and scaling techniques in enhancing LLM pre-tra
> [文本2]
> erving the retrieved set.
> 
> ===== AR482 =====
> [文本1]
> This study explores the integration of a representative large language model, ChatGPT, into lending decision-making with a focus on credit default prediction. Specifically, we use ChatGPT to analyse and interpret loan assessments written by loan officers and generate refined versions of these texts. Our comparative analysis reveals significant differences between generative artificial intelligence (AI)-refined and human-written texts in terms of text length, semantic similarity, and linguistic r
> [文本2]
> in app usage duration. UniRec has been fully deployed on the Kuaishou platform.
> 
> ===== AR483 =====
> [文本1]
> neration results. To address these limitations, we propose an Efficient Dynamic Clustering-based document Compression framework (EDC2-RAG) that utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content. We validate our approach, built upon GPT-3.5-Turbo and GPT-4o-mini, on widely used knowledge-QA and Hallucination-Detection datasets. Experimental results show that our method achieves consistent performance improvements across various
> [文本2]
> Pre-trained transformer models shine in many natural language processing tasks and therefore are expected to bear the representation of the input sentence or text meaning. These sentence-level embeddings are also important in retrieval-augmented generation. But do commonly used plain averaging or prompt templates sufficiently capture and represent the underlying meaning? After providing a comprehensive review of existing sentence embedding extraction and refinement methods, we thoroughly test di
> 
> ===== AR484 =====
> [文本1]
> age models to predict appropriate time intervals and generate time-conditioned responses. Additionally, we construct a large-scale training dataset by leveraging unlabeled event knowledge from a temporal commonsense knowledge graph and employing a large language model (LLM) to synthesize 55K event-driven dialogues. We then train Timer, a dialogue agent designed to proactively predict time intervals and generate timely responses that align with those intervals. Experimental results show that Time
> [文本2]
> al instruction-following abilities of LLMs, comprising 558 instructions with 0-5 additional constraints across five categories (Content, Style, Situation, Format, and Numerical) in six languages spanning different resource levels. To support reliable and consistent cross-lingual evaluation, we implement three methodological innovations: cultural accessibility annotation, constraint-level translation validation, and requirement-based evaluation using English requirements as semantic anchors acros
> 
> ===== AR485 =====
> [文本1]
> To measure advances in retrieval, test collections with relevance judgments that can faithfully distinguish systems are required. This paper presents NeuCLIRBench, an evaluation collection for cross-language and multilingual retrieval. The collection consists of documents written natively in Chinese, Persian, and Russian, as well as those same documents machine translated into English. The collection supports several retrieval scenarios including: monolingual retrieval in English, Chinese, Persi
> [文本2]
> this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced, which measures the average cosine similarity of an instance to any other instance within a representative data set. We show this measure can be accurately estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we fin
> 
> ===== AR486 =====
> [文本1]
> does not predict accuracy. (4) We further uncover that LLMs differently impose dominant word order in free-word-order languages like Hindi.
> [文本2]
> The meaning conveyed by a sentence often depends on the context in which it appears. Despite the progress of sentence embedding methods, it remains unclear how to best modify a sentence embedding conditioned on its context. To address this problem, we propose Condition-Aware Sentence Embeddings (CASE), an efficient and accurate method to create an embedding for a sentence under a given condition. First, CASE creates an embedding for the condition using a Large Language Model (LLM), where the sen
> 
> ===== AR487 =====
> [文本1]
> THINK-Bench: Evaluating Thinking Efficiency and Chain-of-Thought Quality of Large Reasoning Models
> [文本2]
> to exploit the rich interactions within each model's representation space. To address this, we introduce Guided Query Refinement (GQR), a novel test-time optimization method that refines a primary retriever's query embedding using guidance from a complementary retriever's scores. Through extensive experiments on visual document retrieval benchmarks, we demonstrate that GQR allows vision-centric models to match the performance of models with significantly larger representations, while being up t
> 
> ===== AR488 =====
> [文本1]
> tion to assess how well LLMs enforce instruction hierarchies. Our experiments across six state-of-the-art LLMs reveal that models struggle with consistent instruction prioritization, even for simple formatting conflicts. We find that the widely-adopted system/user prompt separation fails to establish a reliable instruction hierarchy, and models exhibit strong inherent biases toward certain constraint types regardless of their priority designation. Interestingly, we also find that societal hierar
> [文本2]
> s 4-5x higher queries per second (QPS) per machine during online inference serving. Extensive offline and online experiments across diverse tasks and application scenarios demonstrate the superior scalability of UniMixer-V2. In the advertising delivery scenario on Kuaishou, nUniMixer achieves cumulative active days +4.775% without requiring additional GPUs for inference, and in the push notification scenario, nUniMixer-Seq achieves daily active users (DAU) +0.063% with inference resource consump
> 
> ===== AR489 =====
> [文本1]
> estion level: each task has an intrinsic 'token complexity' - a minimal number of tokens required for successful problem-solving. We show how token complexity enables us to compute information-theoretic limits on the accuracy-compression tradeoff, and find that prompt-based compression strategies operate far from these theoretical limits. This suggests there may be significant room for improvement and our framework provides a benchmark to help researchers evaluate progress in reasoning efficienc
> [文本2]
> mer-based language model designed to classify AI-related content at the sentence level within financial texts. The model was fine-tuned on a manually curated and balanced dataset of 1,586 sentences drawn from 669 annual reports of U.S. banks (2015 to 2023). FinAI-BERT achieved near-perfect classification performance (accuracy of 99.37 percent, F1 score of 0.993), outperforming traditional baselines such as Logistic Regression, Naive Bayes, Random Forest, and XGBoost. Interpretability was ensured
> 
> ===== AR490 =====
> [文本1]
> the averaging baseline and chunk-level attribution further shows that evidential mass concentrates on a small number of chunks, that type embeddings are used more reliably for correctly predicted sentences. For real-world quantum language processing applications in finance, future key challenges include circuit designs that avoid chunking and the design of inter-chunk fusion layers.
> [文本2]
> eval models, but these primarily focus on intrinsic content relevance, which neglects the importance of customized preferences for broader document-level attributes. This study evaluates the instruction-following capabilities of various retrieval models beyond content relevance, including LLM-based dense retrieval and reranking models. We develop InfoSearch, a novel retrieval evaluation benchmark spanning six document-level attributes: Audience, Keyword, Format, Language, Length, and Source, and

---

## 顾问答复

[
  {
    "pid": "AR477",
    "usable": false,
    "reason": "所给信息分别涉及长文档重排序和交互式戏剧体验，主题无自然交集，难以形成同时依赖两者具体事实的非机械问题。"
  },
  {
    "pid": "AR478",
    "usable": false,
    "reason": "所给信息一处是事实核查检索的零样本评估，另一处是表格与结构化数据合成架构，信息之间无可核验关联。"
  },
  {
    "pid": "AR479",
    "usable": false,
    "reason": "所给信息一处讨论多阶段轨迹的Transformer强化学习框架，另一处是MLLM多模态对齐，缺少共同的可核验任务或指标。"
  },
  {
    "pid": "AR480",
    "usable": false,
    "reason": "所给信息一处报告检索推理的F1和LF-Eval提升，另一处讨论知识图谱等场景的子图匹配设计空间，无法自然合并。"
  },
  {
    "pid": "AR481",
    "usable": false,
    "reason": "所给信息一处给出层归一化缩放对预训练的影响，另一处只剩关于保留检索集的短语，事实不足以构成共同问题。"
  },
  {
    "pid": "AR482",
    "usable": false,
    "reason": "所给信息一处是ChatGPT辅助贷款违约预测，另一处是短视频推荐在平台上的部署信息，主题无交集。"
  },
  {
    "pid": "AR483",
    "usable": true,
    "query": "在检索增强生成中，常用平均法或提示模板提取的句子级嵌入是否足以表征原意仍有疑问；针对文档级输入，EDC2-RAG如何利用文档间关系进行压缩，并在哪些模型和哪类数据集上验证？",
    "answer": "常用平均或提示模板能否充分捕获并表征潜在含义仍不明确；EDC2-RAG利用潜在文档间关系，同时移除不相关信息和冗余内容，并在GPT-3.5-Turbo和GPT-4o-mini上、知识问答与幻觉检测数据集中验证，取得一致性能提升。",
    "quote1": "utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content.",
    "quote2": "But do commonly used plain averaging or prompt templates sufficiently capture and represent the underlying meaning?"
  },
  {
    "pid": "AR484",
    "usable": false,
    "reason": "所给信息一处是时间条件对话的数据合成与代理训练，另一处是跨语言指令遵循评测，缺少可直接关联的具体事实。"
  },
  {
    "pid": "AR485",
    "usable": true,
    "query": "跨语言检索评测集合收录了哪些原生语言，并提供何种英语版本；对比训练中，频繁概念为何更容易形成假阴性，新的conformity指标又如何用余弦相似度估计？",
    "answer": "NeuCLIRBench收录原生中文、波斯语和俄语文档，以及这些文档的机器翻译英语版本，支持多种检索场景；对比训练中，频繁概念产生更多假阴性并带来更大不确定性，conformity衡量实例到代表数据集中其他实例的平均余弦相似度，并可由与模态均值向量的余弦相似度准确估计。",
    "quote1": "documents written natively in Chinese, Persian, and Russian, as well as those same documents machine translated into English.",
    "quote2": "Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced"
  },
  {
    "pid": "AR486",
    "usable": true,
    "query": "有研究发现大型语言模型会以不同方式在印地语等自由词序语言中强加主导词序；而条件感知句子嵌入方法如何借助大型语言模型表示给定条件，并生成条件化句子嵌入？",
    "answer": "研究发现LLM在Hindi等自由词序语言中会以不同方式强加主导词序；CASE则用LLM为给定条件创建嵌入，进而为句子生成条件化嵌入，并被描述为高效准确的方法。",
    "quote1": "We further uncover that LLMs differently impose dominant word order in free-word-order languages like Hindi.",
    "quote2": "Condition-Aware Sentence Embeddings (CASE), an efficient and accurate method to create an embedding for a sentence under a given condition"
  },
  {
    "pid": "AR487",
    "usable": false,
    "reason": "所给信息一处只给出推理模型思维效率评测标题，另一处是视觉文档检索的查询精炼，无法形成自然综合问题。"
  },
  {
    "pid": "AR488",
    "usable": false,
    "reason": "所给信息一处讨论LLM指令层级遵循，另一处是在线推理服务的吞吐与业务指标，缺少共同可核验关系。"
  },
  {
    "pid": "AR489",
    "usable": false,
    "reason": "所给信息一处讨论token复杂度与提示压缩的信息论界限，另一处是金融文本的AI内容分类模型，主题无自然交集。"
  },
  {
    "pid": "AR490",
    "usable": false,
    "reason": "所给信息一处涉及金融量子语言处理的证据归因与挑战，另一处是检索模型的文档属性评测基准，关联过弱且问题会机械并列。"
  }
]
