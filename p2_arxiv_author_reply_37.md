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
> ===== AR505 =====
> [文本1]
> Retrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to their limited ability to exploit fine-grained inter-document relationships, current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content, which may cause error in the generation results. To address these limitations, we propose an Efficient Dynamic Clustering-based doc
> [文本2]
> Autonomous spacecraft control for mission phases such as launch, ascent, stage separation, and orbit insertion remains a critical challenge due to the need for adaptive policies that generalize across dynamically distinct regimes. While reinforcement learning (RL) has shown promise in individual astrodynamics tasks, existing approaches often require separate policies for distinct mission phases, limiting adaptability and increasing operational complexity. This work introduces a transformer-based
> 
> ===== AR506 =====
> [文本1]
> We present a novel visual instruction tuning strategy to improve the zero-shot task generalization of multimodal large language models by building a firm text-only knowledge base. Existing work lacks sufficient experimentation on the importance of each modality in the instruction tuning stage, often using a majority of vision-language data while keeping text-only data limited and fixing mixtures of modalities. By incorporating diverse text-only data in the visual instruction tuning stage, we var
> [文本2]
> Leveraging Large Language Models to Democratize Access to Costly Datasets for Academic Research
> 
> ===== AR507 =====
> [文本1]
> With the advent of large vision-language models (LVLMs) demonstrating increasingly human-like abilities, a pivotal question emerges: do different LVLMs interpret multimodal sarcasm differently, and can a single model grasp sarcasm from multiple perspectives like humans? To explore this, we introduce an analytical framework using systematically designed prompts on existing multimodal sarcasm datasets. Evaluating 12 state-of-the-art LVLMs over 2,409 samples, we examine interpretive variations with
> [文本2]
> edding models and ColBERT-style models suffer significant performance degradation (an average drop of 15.6%). In contrast, BM25 and reranker models demonstrate greater robustness to such positional variation. These findings provide practical insights into model sensitivity to the position of relevant information and offer guidance for building more position-robust retrieval systems. Code and data are publicly available at: this https URL.
> 
> ===== AR508 =====
> [文本1]
> Deep Reinforcement Learning-Based DRAM Equalizer Parameter Optimization Using Latent Representations
> [文本2]
> LNS consistently outperforms previous normalization and scaling techniques in enhancing LLM pre-training performance. Moreover, this improvement seamlessly carries over to supervised fine-tuning. All these gains can be attributed to the fact that LayerNorm Scaling enables deeper layers to contribute more effectively during training. Our code is available at \href{this https URL}{LayerNorm-Scaling}.
> 
> ===== AR509 =====
> [文本1]
> ly depend on context, producing reliable effects in forced-choice tasks but limited influence in open-ended generation or when additional context is present in the prompt.
> [文本2]
> Flipping the Dialogue: Training and Evaluating User Language Models
> 
> ===== AR510 =====
> [文本1]
> they still face challenges in handling certain attributes. Moreover, although instruction fine-tuning and increased model size lead to better performance, most models fall short of achieving comprehensive instruction compliance as assessed by our benchmark.
> [文本2]
> r token classification tasks, these strategies require label projection: mapping the labels from each token in the original sentence to its counterpart(s) in the translation. To this end, it is common to leverage multilingual word aligners (WAs) derived from encoder language models such as mBERT or LaBSE. Despite obvious associations between machine translation (MT) and WA, research on extracting alignments with MT models is largely limited to exploiting cross-attention in encoder-decoder archit
> 
> ===== AR511 =====
> [文本1]
> resentation of differences across columns using Gated Mixture-of-Experts, with column-specific sets of parameters. Empirically, Tabby results in data quality near or equal to that of real data. By pairing our novel LLM table training technique, Plain, with Tabby, we observe up to a 44% improvement in quality over previous methods. We also show that Tabby extends beyond tables to more general structured data, reaching parity with real data on a nested JSON dataset as well.
> [文本2]
> ine similarity metrics. It was shown that smaller and more compact profiles, created after 10 min of transcribed speech containing 5 items for adjectives, 5 items for conjunctions, and 10 items for adverbs, nouns, pronouns, and verbs each, offered the best balance in both performance and data efficiency. In conclusion, this study offers practical insights into constructing stable, personalised lexical profiles, taking into account minimal data requirements, serving as a foundational step toward
> 
> ===== AR512 =====
> [文本1]
> nced robustness under perturbation conditions, ensuring that linguistic structures remain stable across adversarial text modifications. The integration of hierarchical projections with transformer attention mechanisms enables improved contextual adaptation, ensuring that token representations are dynamically adjusted based on varying linguistic distributions. The refined hierarchical organization of embeddings provides greater interpretability in lexical modeling, facilitating enhanced generaliz
> [文本2]
> Graph-based recommender systems achieve reasonable performance by modeling user-item interactions as a bipartite graph and propagating collaborative signals via higher-order neigh borhoods. However, there is remain the key issue of sparse interaction sensitivity and pop ularity bias in existing graph collaborative filtering and graph contrastive learning methods. More specifically, high-degree items generally participate in various ways and local subgraphs, making it hard to find whether an obse
> 
> ===== AR513 =====
> [文本1]
> st of dense retrieval is highly related to the corpus size and thus significant redundant knowledge intensifies the dense retrieval's workload. On the other hand, the redundant knowledge in the external corpus is not helpful to LLMs and our exploratory analysis shows that it instead hurts the RAG performance on those questions which the LLM can answer by itself. To address these issues, we propose Zero-RAG to tackle these challenges. Specifically, we first propose the Mastery-Score metric to ide
> [文本2]
> Conversion rate (CVR) prediction is a core signal for ranking and billing in industrial recommenders. Current CVR models are supervised inside the click space, yet on multi-entry platforms a click is not a prerequisite for conversion: a user may skip the exposing entry and still buy the item via search, recommendation, or a detail page. We call such an order a \emph{cross-entry order}; it reflects genuine purchase intent, but click-space losses truncate it to a negative. We propose \textsc{Ceos}
> 
> ===== AR514 =====
> [文本1]
> (PPO) agent generates coarse-grained decisions by jointly observing wireless states and linguistic complexity, which are then refined via Denoising Diffusion Implicit Models (DDIM) to produce high-resolution, task- and channel-adaptive rank vectors. The two modules are optimized alternatively, with the DDIM trained under the Classifier-Free Guidance (CFG) paradigm to maintain alignment with PPO rewards. Experiments under varying signal-to-noise ratios demonstrate that AirLLM consistently enhanc
> [文本2]
> This paper presents FinCoT, a structured chain-of-thought (CoT) prompting approach that incorporates insights from domain-specific expert financial reasoning to guide the reasoning traces of large language models. We investigate that there are three main prompting styles in FinNLP: (1) standard prompting--zero-shot prompting; (2) unstructured CoT--CoT prompting without an explicit reasoning structure, such as the use of tags; and (3) structured CoT prompting--CoT prompting with explicit instruct
> 
> ===== AR515 =====
> [文本1]
> Recent advances in chain-of-thought (CoT) prompting have enabled large language models (LLMs) to perform multi-step reasoning. However, the explainability of such reasoning remains limited, with prior work primarily focusing on local token-level attribution, such that the high-level semantic roles of reasoning steps and their transitions remain underexplored. In this paper, we introduce a state-aware transition framework that abstracts CoT trajectories into structured latent dynamics. Specifical
> [文本2]
> ind. As Large Language Models (LLMs) increasingly generate, interpret, and modify text, rigorously assessing their narrative consistency and deeper language understanding becomes critical. However, existing benchmarks focus mainly on surface-level comprehension. In this work, we propose plot hole detection in stories as a proxy to evaluate language understanding and reasoning in LLMs. We introduce FlawedFictionsMaker, a novel algorithm to controllably and carefully synthesize plot holes in human
> 
> ===== AR516 =====
> [文本1]
> This paper investigates the logical reasoning capabilities of large language models (LLMs). For a precisely defined yet tractable formulation, we choose the conceptually simple but technically complex task of constructing proofs in Boolean logic. A trained LLM receives as input a set of assumptions and a goal, and produces as output a proof that formally derives the goal from the assumptions. Incorrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarc
> [文本2]
> Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity
> 
> ===== AR517 =====
> [文本1]
> ounts for the dual-level structure inherent in molecules. Molecules possess an intrinsic graph structure and simultaneously function as nodes within a broader molecular knowledge graph. GODE integrates individual molecular graph representations with multi-domain biochemical data from knowledge graphs. By pre-training two GNNs on different graph structures and employing contrastive learning, GODE effectively fuses molecular structures with their corresponding knowledge graph substructures. This f
> [文本2]
> The field of automated fact-checking increasingly depends on retrieving web-based evidence to determine the veracity of claims in real-world scenarios. A significant challenge in this process is not only retrieving relevant information, but also identifying evidence that can both support and refute complex claims. Traditional retrieval methods may return documents that directly address claims or lean toward supporting them, but often struggle with more complex claims requiring indirect reasoning
> 
> ===== AR518 =====
> [文本1]
> Effective conversational agents like large language models (LLMs) must personalize their interactions to adapt to user preferences, personalities, and attributes across diverse domains like education and healthcare. Current methods like Reinforcement Learning from Human Feedback (RLHF), often prioritize helpfulness and safety but fall short in fostering truly empathetic, adaptive, and personalized dialogues. Existing personalization approaches typically rely on extensive user history, limiting t
> [文本2]
> a retrieval-augmented dual-model collaboration paradigm with self-refinement, combining in-context learning, llm-based translation, systematic prompt engineering, and iterative self-refinement based on execution feedback, where a coder generates initial solutions and a reviewer enhances them for robustness. On the BLP-2025 Bangla Code Generation benchmark, BanglaForge achieves a competitive Pass@1 accuracy of 84.00%, demonstrating the effectiveness of retrieval, model collaboration, and self-re

---

## 顾问答复

[
  {
    "pid": "AR505",
    "usable": true,
    "query": "在大模型推理中的检索增强生成和航天器执行发射、上升、级间分离与入轨等阶段的自主控制这两类任务中，现有方法各自受什么局限影响生成效果或多阶段适应性，所提出的改进又分别指向什么技术路线？",
    "answer": "检索增强生成方面，现有实现难以有效利用细粒度的跨文档关系，因而不能很好处理检索噪声和冗余内容，可能导致生成错误，所提方案指向高效的动态聚类文档路线；航天器控制方面，现有强化学习方案常需为不同任务阶段分别配置策略，削弱适应性并增加操作复杂度，所提工作采用基于 Transformer 的方法。",
    "quote1": "current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content",
    "quote2": "existing approaches often require separate policies for distinct mission phases"
  },
  {
    "pid": "AR506",
    "usable": true,
    "query": "从改善多模态大模型的零样本泛化到降低学术研究获取昂贵数据集的门槛，现有视觉指令微调在模态数据配比上有什么实验不足、作者改用何种数据策略，而大语言模型又被寄望实现什么目标？",
    "answer": "现有工作对各模态在指令微调阶段的重要性实验不足，通常使用大部分视觉—语言数据、只保留有限纯文本数据并固定模态混合比例；作者在视觉指令微调阶段纳入多样的纯文本数据，以强化纯文本知识基础。另一场景的目标是利用大语言模型让学术研究中的昂贵数据集更易获取，推动访问民主化。",
    "quote1": "By incorporating diverse text-only data in the visual instruction tuning stage",
    "quote2": "Leveraging Large Language Models to Democratize Access to Costly Datasets for Academic Research"
  },
  {
    "pid": "AR507",
    "usable": true,
    "query": "在考察模型对内容解释差异和位置扰动稳健性的评估中，多模态讽刺理解研究比较了多少个先进 LVLM、多少条样本，而检索位置变化又让哪类模型平均下降 15.6%，哪些模型相对更稳？",
    "answer": "多模态讽刺理解研究评估了 12 个最先进 LVLM、覆盖 2,409 个样本，以考察解释差异；位置变化下，嵌入模型和 ColBERT 风格模型平均下降 15.6%，而 BM25 与 reranker 模型相对更稳健。",
    "quote1": "Evaluating 12 state-of-the-art LVLMs over 2,409 samples",
    "quote2": "edding models and ColBERT-style models suffer significant performance degradation (an average drop of 15.6%)."
  },
  {
    "pid": "AR508",
    "usable": true,
    "query": "在训练优化相关任务中，一项面向 DRAM 均衡器的方法依靠什么表示来做参数优化，另一项用于大语言模型预训练的技术为何能优于既有归一化与缩放方法并把收益延续到监督微调？",
    "answer": "DRAM 均衡器参数优化采用深度强化学习并借助潜在表示；大语言模型方面，LNS（LayerNorm Scaling）优于既有归一化和缩放技术，其收益能延续到监督微调，原因在于它使更深层在训练中更有效地发挥作用。",
    "quote1": "Deep Reinforcement Learning-Based DRAM Equalizer Parameter Optimization Using Latent Representations",
    "quote2": "LayerNorm Scaling enables deeper layers to contribute more effectively during training."
  },
  {
    "pid": "AR509",
    "usable": true,
    "query": "一种依赖上下文的效果在强制选择任务、开放式生成以及提示里加入额外上下文时分别会怎样表现？所谓“反转对话”的训练与评估工作又面向哪类语言模型？",
    "answer": "该效果在强制选择任务中能产生可靠作用，但在开放式生成或提示包含额外上下文时影响有限；“反转对话”工作训练和评估的是用户语言模型。",
    "quote1": "reliable effects in forced-choice tasks but limited influence in open-ended generation",
    "quote2": "Flipping the Dialogue: Training and Evaluating User Language Models"
  },
  {
    "pid": "AR510",
    "usable": true,
    "query": "在按基准检查模型是否全面遵循指令时，即使采用指令微调并扩大模型规模，多数模型仍有什么不足？在翻译的 token 分类任务需要做标签投影时，通常会借助哪些由编码器语言模型衍生的多语言词对齐器，而用机器翻译模型提取对齐的研究又主要局限于什么机制？",
    "answer": "模型在处理某些属性时仍有挑战；即便指令微调和模型规模扩大带来提升，多数模型仍未达到该基准所评估的全面指令遵循。标签投影通常借助 mBERT、LaBSE 等编码器语言模型衍生的多语言词对齐器，而用机器翻译模型提取对齐的已有研究主要局限于利用编码器—解码器架构中的交叉注意力。",
    "quote1": "most models fall short of achieving comprehensive instruction compliance as assessed by our benchmark.",
    "quote2": "To this end, it is common to leverage multilingual word aligners (WAs) derived from encoder language models such as mBERT or LaBSE."
  },
  {
    "pid": "AR511",
    "usable": true,
    "query": "在追求用更少数据或更紧凑表示获得可用质量时，表格数据生成方法 Tabby 与 Plain 搭配后相对此前方法最多提升多少质量、在嵌套 JSON 上达到什么水平；个性化词汇画像又要在多长转写语音及怎样的词项配置下才能兼顾性能与数据效率？",
    "answer": "Tabby 与 Plain 搭配后相对此前方法最多提升 44% 的质量，并在嵌套 JSON 数据集上达到与真实数据相当的水平；个性化词汇画像在 10 分钟转写语音后形成更小、更紧凑的画像，配置为形容词 5 项、连词 5 项，以及副词、名词、代词和动词各 10 项时，能取得性能与数据效率的最佳平衡。",
    "quote1": "By pairing our novel LLM table training technique, Plain, with Tabby, we observe up to a 44% improvement in quality over previous methods.",
    "quote2": "created after 10 min of transcribed speech containing 5 items for adjectives, 5 items for conjunctions"
  },
  {
    "pid": "AR512",
    "usable": true,
    "query": "在文本表示需要更强抗扰动与可解释性、图推荐需要处理稀疏交互和流行度偏差这两类表示学习问题中，分层投影结合 Transformer 注意力如何改善上下文适应，而现有图协同过滤中的高连接度物品为何会让某一待判断事项更难识别？",
    "answer": "分层投影与 Transformer 注意力结合可改善上下文适应，使词元表示随不同语言分布动态调整，并增强词汇建模的可解释性及对抗文本修改时的结构稳定性。图推荐方面，稀疏交互敏感和流行度偏差仍是关键问题，而高连接度物品通常以多种方式参与各类局部子图，导致判断某一观察事项更加困难。",
    "quote1": "The integration of hierarchical projections with transformer attention mechanisms enables improved contextual adaptation",
    "quote2": "sparse interaction sensitivity and popularity bias in existing graph collaborative filtering"
  },
  {
    "pid": "AR513",
    "usable": true,
    "query": "面对会误导系统的数据内容，检索增强生成里外部语料中的冗余知识会对模型本可自行回答的问题产生什么影响，Zero-RAG 首先提出什么指标；多入口推荐中，用户未点击展示入口却经搜索、推荐或详情页完成购买会产生哪类订单，按点击空间损失又会被怎样处理？",
    "answer": "冗余外部知识不仅无益，反而会降低大模型本可自行回答问题的 RAG 表现；Zero-RAG 首先提出 Mastery-Score 指标。多入口推荐中这类订单称为 cross-entry order，反映真实购买意图，但点击空间损失会把它截断为负例；所提方法为 Ceos。",
    "quote1": "it instead hurts the RAG performance on those questions which the LLM can answer by itself.",
    "quote2": "a user may skip the exposing entry and still buy the item via search, recommendation, or a detail page."
  },
  {
    "pid": "AR514",
    "usable": true,
    "query": "为了让模型在无线通信和金融推理场景中作出更细粒度或更有结构的输出，AirLLM 如何把 PPO 的粗粒度决策细化，并在训练 DDIM 时用什么范式维持与奖励的对齐；FinCoT 又采用哪种提示思路，并把金融自然语言处理的提示分成哪三类？",
    "answer": "PPO 联合观察无线状态与语言复杂度生成粗粒度决策，再由 DDIM 细化为高分辨率、任务与信道自适应的 rank 向量；DDIM 在 Classifier-Free Guidance（CFG）范式下训练以对齐 PPO 奖励。FinCoT 是融合金融领域专家推理洞见的结构化思维链提示，并把 FinNLP 提示分为标准零样本提示、无显式推理结构的非结构化 CoT，以及带显式 instruct 的结构化 CoT。",
    "quote1": "with the DDIM trained under the Classifier-Free Guidance (CFG) paradigm to maintain alignment with PPO rewards.",
    "quote2": "a structured chain-of-thought (CoT) prompting approach that incorporates insights from domain-specific expert financial reasoning"
  },
  {
    "pid": "AR515",
    "usable": true,
    "query": "在评估大语言模型的高层推理而非局部或表层线索时，思维链可解释性研究认为此前忽略了哪些高层语义内容、于是提出什么框架；故事理解评估又为何提出以情节漏洞检测作为代理，并引入什么算法来合成这些漏洞？",
    "answer": "思维链可解释性此前偏重局部词元级归因，推理步骤的高层语义角色及其转换未获充分研究，因此提出状态感知转换框架，把 CoT 轨迹抽象为结构化潜在动态。现有故事理解基准多关注表层理解，故提出以故事中的情节漏洞检测作为评估语言理解与推理的代理，并引入 FlawedFictionsMaker 算法可控地合成情节漏洞。",
    "quote1": "the high-level semantic roles of reasoning steps and their transitions remain underexplored.",
    "quote2": "we propose plot hole detection in stories as a proxy to evaluate language understanding and reasoning in LLMs."
  },
  {
    "pid": "AR516",
    "usable": true,
    "query": "对于让模型在给定假设与目标后构造布尔逻辑证明、并由自动检查器发现错误的任务，以及“足够接近即可”的组件式合成，两者各自的核心设定或取向是什么？",
    "answer": "布尔逻辑证明任务中，训练后的 LLM 接收一组假设和一个目标，输出能从假设形式化推出目标的证明，错误证明由自动证明检查器捕获；组件式合成则强调“足够接近即可”，按逻辑相似性进行组件式合成。",
    "quote1": "produces as output a proof that formally derives the goal from the assumptions.",
    "quote2": "Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity"
  },
  {
    "pid": "AR517",
    "usable": true,
    "query": "在融合分子本体图与其在知识图谱中节点身份的双层信息时，GODE 怎样把分子结构与知识图谱子结构结合；而自动事实核查检索除了找相关信息，为什么还必须识别同时能支持和反驳复杂主张的证据，传统检索又会在哪类复杂主张上吃力？",
    "answer": "GODE 将单个分子图表示与知识图谱中的多领域生化数据结合，利用在不同图结构上预训练的两个 GNN 和对比学习，把分子结构与其对应的知识图谱子结构融合。自动事实核查检索不仅需相关信息，还需能同时支持与反驳复杂主张的证据；传统检索更可能返回直接回应或偏支持的材料，对需要间接推理的复杂主张往往力不从心。",
    "quote1": "GODE effectively fuses molecular structures with their corresponding knowledge graph substructures.",
    "quote2": "identifying evidence that can both support and refute complex claims."
  },
  {
    "pid": "AR518",
    "usable": true,
    "query": "为了改善大语言模型在个性化对话和代码生成中的表现，RLHF 虽常优先考虑哪些目标却难以支持何种对话、已有个性化方法还受什么限制；BanglaForge 又通过怎样的双模型协作和自我改进在孟加拉语代码生成基准上达到多少 Pass@1？",
    "answer": "RLHF 常优先考虑有用性与安全性，但不足以促成真正有同理心、适应性强且个性化的对话；已有个性化方法通常依赖大量用户历史。BanglaForge 采用检索增强的双模型协作并自我改进，结合上下文学习、基于大语言模型的翻译、系统提示工程和基于执行反馈的迭代完善，由 coder 生成初始方案、reviewer 增强稳健性；在 BLP-2025 Bangla Code Generation 基准上 Pass@1 为 84.00%。",
    "quote1": "Current methods like Reinforcement Learning from Human Feedback (RLHF), often prioritize helpfulness and safety",
    "quote2": "On the BLP-2025 Bangla Code Generation benchmark, BanglaForge achieves a competitive Pass@1 accuracy of 84.00%"
  }
]
