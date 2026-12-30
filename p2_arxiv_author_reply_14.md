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
> ===== AR183 =====
> [文本1]
> ing of feature interaction and sequence modeling within a single module, and a UI-nUniMixer-Seq architecture to share the user-side computation. UniMixer-V2 achieves substantial improvements in both scaling efficiency and performance, where a Dual-Axis Heterogeneous Mixer (DAHM) module is developed to achieve global element-wise feature mixing. Compared with nUniMixer-Seq, UI-nUniMixer-Seq achieves 4-5x higher queries per second (QPS) per machine during online inference serving. Extensive offlin
> [文本2]
> ion stage, the LLM-based recommender generates a top- candidate set based on users' histories as the source of intuition. In the injection stage, the candidate set is transformed into a preference-aligned intuition embedding using self- and cross-attention mechanisms, which initializes the reasoning start point and guides subsequent latent reasoning. By providing a semantically grounded starting point, IntuRec efficiently explores the preference space along more accurate reasoning trajectories.
> 
> ===== AR184 =====
> [文本1]
> creases the risk of misinterpreting the context. To this end, this paper proposes FaithfulRAG, a novel framework that resolves knowledge conflicts by explicitly modeling discrepancies between the model`s parametric knowledge and retrieved context. Specifically, FaithfulRAG identifies conflicting knowledge at the fact level and designs a self-thinking process, allowing LLMs to reason about and integrate conflicting facts before generating responses. Extensive experiments demonstrate that our meth
> [文本2]
> Large Language Models (LLM), which have developed in recent years, enable credit risk assessment through the analysis of financial texts such as analyst reports and corporate disclosures. This paper presents the first systematic review and taxonomy focusing on LLMbased approaches in credit risk estimation. We determined the basic model architectures by selecting 60 relevant papers published between 2020-2025 with the PRISMA research strategy. And we examined the data used for scenarios such as c
> 
> ===== AR185 =====
> [文本1]
> A Systematic Evaluation of Knowledge Graph Embeddings for Gene-Disease Association Prediction
> [文本2]
> pelining. Experiments on multiple datasets belonging to different domains using ten state-of-the-art pre-trained models demonstrate that QA-prompting outperforms baseline and other state-of-the-art methods, achieving up to 29% improvement in ROUGE scores. This provides an effective and scalable solution for summarization and highlights the importance of domain-specific question selection for optimal performance.
> 
> ===== AR186 =====
> [文本1]
> TransAlign: Machine Translation Encoders are Strong Word Aligners, Too
> [文本2]
> Generative Representational Instruction Tuning
> 
> ===== AR187 =====
> [文本1]
> veraging subtyping constraints over the refinement types associated with these terms to enable reasoning about similarity among candidate solutions as search proceeds, thereby avoiding exploration of semantically similar paths.
> We present an implementation of this idea in a tool called \name, and provide a comprehensive evaluation that demonstrates \name's ability to synthesize solutions to complex CBS queries that go well-beyond the capabilities of the existing state-of-the-art.
> [文本2]
> The advancement of vision language models (VLMs) has empowered embodied agents to accomplish simple multimodal planning tasks, but not long-horizon ones requiring long sequences of actions. In text-only simulations, long-horizon planning has seen significant improvement brought by repositioning the role of LLMs. Instead of directly generating action sequences, LLMs translate the planning domain and problem into a formal planning language like the Planning Domain Definition Language (PDDL), which
> 
> ===== AR188 =====
> [文本1]
> ian to Chechen and reverse direction, respectively. The release of the translation models is accompanied by the distribution of parallel words, phrases and sentences corpora and multilingual sentence encoder adapted to the Chechen language.
> [文本2]
> so in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices.
> 
> ===== AR189 =====
> [文本1]
> omponent. Although dense retrieval demonstrates state-of-the-art performance, its training poses challenges due to the scarcity of ground-truth evidence, largely attributed to the high costs of human annotation. In this paper, we propose W-RAG, a method that draws weak training signals from the downstream task (such as OpenQA) of an LLM, and fine-tunes the retriever to prioritize passages that most benefit the task. Specifically, we rerank the top-k passages retrieved via BM25 by assessing the p
> [文本2]
> Beyond Sociodemographic Prompting: Using Supervision to Align LLMs with Human Response Distributions
> 
> ===== AR190 =====
> [文本1]
> KEPLA: A Knowledge-Enhanced Deep Learning Framework for Accurate Protein-Ligand Binding Affinity Prediction
> [文本2]
> Multi-dataset and Transfer Learning Using Gene Expression Knowledge Graphs
> 
> ===== AR191 =====
> [文本1]
> refinements did not introduce significant trade-offs in model efficiency or inference speed. Comparisons with standard embedding refinement techniques highlighted that structured manifold constraints provided a direct mechanism for improving representation quality without requiring additional gradient-based optimization. Perplexity evaluations confirmed that the adjustments did not negatively impact sequence coherence, further validating the effectiveness of the proposed approach.
> [文本2]
> Instruction tuning is a pivotal technique for aligning large language models (LLMs) with human intentions, safety constraints, and domain-specific requirements. This survey provides a comprehensive overview of the full pipeline, encompassing (i) data collection methodologies, (ii) full-parameter and parameter-efficient fine-tuning strategies, and (iii) evaluation protocols. We categorized data construction into three major paradigms: expert annotation, distillation from larger models, and self-i
> 
> ===== AR192 =====
> [文本1]
> For models designed with explicit reasoning capabilities, CoT prompting often results in only marginal, if any, gains in answer accuracy. However, it significantly increases the time and tokens needed to generate a response.
> [文本2]
> Can Vision-Language Models Solve Visual Math Equations?
> 
> ===== AR193 =====
> [文本1]
> tions, the performance of a strong assistant (GPT-4o) drops from 74.6% to 57.4%, confirming that more realistic simulation environments lead to assistant struggles as they fail to cope with the nuances of users in multi-turn setups.
> [文本2]
> &B), a model-based reinforcement learning (MBRL) agent that leverages a learned internal model of the B&B dynamics to discover improved branching strategies. Computational experiments empirically validate our approach, with our MBRL branching agent outperforming previous state-of-the-art RL methods across four standard MILP benchmarks.
> 
> ===== AR194 =====
> [文本1]
> topics of 2022, 2023, and 2024. The 250,128 judgments across approximately 150 queries for the monolingual and cross-language tasks and 100 queries for multilingual retrieval provide strong statistical discriminatory power to distinguish retrieval approaches. A fusion baseline of strong neural retrieval systems is included with the collection so that developers of reranking algorithms are no longer reliant on BM25 as their first-stage retriever. NeuCLIRBench is publicly available.
> [文本2]
> ge this gap, we present CrossPL, the first benchmark designed to systematically evaluate LLMs' ability to generate CPL-interoperating code. CrossPL comprises 1,982 tasks centered around IPC, covering six widely-used programming languages and seven representative CPL techniques. We construct this benchmark by (i) analyzing 19,169 multi-language GitHub repositories using 156 hand-crafted finite state machines (FSMs), and (ii) developing an LLM-based pipeline that automatically extracts CPL code sn
> 
> ===== AR195 =====
> [文本1]
> data diverge temporally from training data, LongEval seeks to advance the understanding of temporal dynamics in IR systems. The 2025 edition aims to engage the IR and NLP communities in addressing the development of adaptive models that can maintain retrieval quality over time in the domains of web search and scientific retrieval.
> [文本2]
> Flock: A Knowledge Graph Foundation Model via Learning on Random Walks
> 
> ===== AR196 =====
> [文本1]
> Model Predictive Path Integral (MPPI) control, Reinforcement Learning (RL), and Diffusion Models have each demonstrated strong performance in trajectory optimization, decision-making, and motion planning. However, these approaches have traditionally been treated as distinct methodologies with separate optimization frameworks. In this work, we establish a unified perspective that connects MPPI, RL, and Diffusion Models through gradient-based optimization on the Gibbs measure. We first show that M
> [文本2]
> ual knowledge than its architecture. Contrary to assumptions, parameter-efficient fine-tuning offers no clear advantage over full fine-tuning in mitigating forgetting. Lastly, we show that cross-lingual alignment can mitigate forgetting while also facilitating positive transfer to unseen target languages.

---

## 顾问答复

[
{"pid":"AR183","usable":true,"query":"在线推理服务中，UI-nUniMixer-Seq 相比 nUniMixer-Seq 每台机器的每秒查询数提高多少；在 IntuRec 的注入阶段，候选集又通过哪两类注意力被转成偏好对齐的直觉嵌入？","answer":"提高 4–5 倍；通过自注意力与交叉注意力转换。","quote1":"UI-nUniMixer-Seq achieves 4-5x higher queries per second (QPS) per machine during online inference serving.","quote2":"the candidate set is transformed into a preference-aligned intuition embedding using self- and cross-attention mechanisms"},
{"pid":"AR184","usable":true,"query":"FaithfulRAG 在事实层面识别什么冲突，并设计了让模型在生成回答前推理和整合冲突事实的什么过程；而关于信用风险评估的综述用 PRISMA 从哪个年份区间、多少篇论文确定基本模型架构？","answer":"识别参数知识与检索上下文之间的冲突；自思考过程；2020—2025 年间 60 篇论文。","quote1":"identifies conflicting knowledge at the fact level and designs a self-thinking process","quote2":"selecting 60 relevant papers published between 2020-2025 with the PRISMA research strategy"},
{"pid":"AR185","usable":true,"query":"用于基因—疾病关联预测的知识图谱嵌入系统评估，与在多个领域数据集上测试 QA-prompting 的工作，分别聚焦什么应用；后者在 ROUGE 分数上最高提升多少，并强调哪类问题选择对最佳性能重要？","answer":"前者面向基因—疾病关联预测；后者最高提升 ROUGE 分数 29%，并强调领域特定问题选择。","quote1":"A Systematic Evaluation of Knowledge Graph Embeddings for Gene-Disease Association Prediction","quote2":"QA-prompting outperforms baseline and other state-of-the-art methods, achieving up to 29% improvement in ROUGE scores"},
{"pid":"AR186","usable":true,"query":"有一项工作把机器翻译编码器定位为强词对齐器，另一项工作使用生成式表征指令调优这一名称；请分别给出这两项工作的英文标题。","answer":"TransAlign: Machine Translation Encoders are Strong Word Aligners, Too；Generative Representational Instruction Tuning。","quote1":"TransAlign: Machine Translation Encoders are Strong Word Aligners, Too","quote2":"Generative Representational Instruction Tuning"},
{"pid":"AR187","usable":true,"query":"一种工具在搜索过程中借助与项关联的细化类型上的子类型约束来判断候选解相似性，从而避免探索语义相近路径；另一类具身智能工作则让大模型把规划域和问题改写成形式规划语言。请说明前者致力于合成哪类查询，后者为避免直接生成动作序列采用了哪种具体形式语言？","answer":"前者致力于合成 CBS 查询；后者采用 PDDL（规划域定义语言）。","quote1":"constraints over the refinement types associated with these terms to enable reasoning about similarity among candidate solutions","quote2":"LLMs translate the planning domain and problem into a formal planning language like the Planning Domain Definition Language"},
{"pid":"AR188","usable":true,"query":"面向车臣语的双向翻译模型发布时附带哪些语料与编码器资源；另一项关于 Transformer 训练稳定性的发现中，超过 0.125 的标准差与被用作方法改进证据的何种小差异形成对照？","answer":"附带并行词、短语和句子语料，以及适配车臣语的多语言句子编码器；标准差超过 0.125，而不到 0.02 的差异曾被当作改进证据。","quote1":"distribution of parallel words, phrases and sentences corpora and multilingual sentence encoder adapted to the Chechen language","quote2":"had a standard deviation of over 0.125. This is in a context where differences of less than 0.02"},
{"pid":"AR189","usable":true,"query":"W-RAG 从下游任务提取弱训练信号并微调检索器时，要让检索器优先选择哪类段落；另一项研究从标题看，是在超越社会人口学提示后，用监督把大语言模型对齐到什么对象？","answer":"对任务最有帮助的段落；人类响应分布。","quote1":"draws weak training signals from the downstream task (such as OpenQA) of an LLM, and fine-tunes the retriever to prioritize passages","quote2":"Beyond Sociodemographic Prompting: Using Supervision to Align LLMs with Human Response Distributions"},
{"pid":"AR190","usable":true,"query":"一个知识增强深度学习框架用于准确预测哪类结合亲和力；另一项方法则利用基因表达知识图谱开展哪两方面学习？","answer":"用于蛋白质—配体结合亲和力预测；开展多数据集学习与迁移学习。","quote1":"KEPLA: A Knowledge-Enhanced Deep Learning Framework for Accurate Protein-Ligand Binding Affinity Prediction","quote2":"Multi-dataset and Transfer Learning Using Gene Expression Knowledge Graphs"},
{"pid":"AR191","usable":true,"query":"采用结构化流形约束的嵌入细化是否给模型效率或推理速度带来显著权衡，且是否需要额外梯度优化；关于指令微调的综述又把完整流程概括为哪三个环节？","answer":"没有显著权衡，也无需额外梯度优化；三个环节是数据收集方法、全参数和参数高效微调策略、评估协议。","quote1":"refinements did not introduce significant trade-offs in model efficiency or inference speed.","quote2":"data collection methodologies, (ii) full-parameter and parameter-efficient fine-tuning strategies, and (iii) evaluation protocols"},
{"pid":"AR192","usable":true,"query":"对于具备显式推理能力的模型，CoT 提示在答案准确率上通常带来多大提升，又会增加什么；另一项研究标题则询问视觉语言模型能否解决哪类方程？","answer":"通常只有边际甚至没有准确率提升，却显著增加响应时间和 token；视觉数学方程。","quote1":"CoT prompting often results in only marginal, if any, gains in answer accuracy","quote2":"Can Vision-Language Models Solve Visual Math Equations?"},
{"pid":"AR193","usable":true,"query":"在更真实的多轮用户模拟环境中，GPT-4o 的表现从多少降到多少；一种利用分支定界动态学习内部模型的 MBRL 智能体用于发现什么，并在多少个 MILP 基准上超过先前强化学习方法？","answer":"从 74.6% 降到 57.4%；用于发现改进的分支策略，并在四个标准 MILP 基准上优于先前方法。","quote1":"performance of a strong assistant (GPT-4o) drops from 74.6% to 57.4%","quote2":"leverages a learned internal model of the B&B dynamics to discover improved branching strategies"},
{"pid":"AR194","usable":true,"query":"NeuCLIRBench 收集了多少条判断记录，并为何要随集合提供强神经检索系统的融合基线；CrossPL 覆盖多少种常用编程语言和多少种代表性 CPL 技术？","answer":"250,128 条判断；为让重排序算法开发者不再依赖 BM25 作为第一阶段检索器；覆盖 6 种编程语言和 7 种 CPL 技术。","quote1":"250,128 judgments across approximately 150 queries for the monolingual and cross-language tasks","quote2":"covering six widely-used programming languages and seven representative CPL techniques"},
{"pid":"AR195","usable":true,"query":"LongEval 的 2025 版希望开发哪类模型，并要它们在哪些领域随时间推移保持检索质量；名为 Flock 的知识图谱基础模型通过什么方式学习？","answer":"自适应模型；网络搜索和科学检索；通过随机游走学习。","quote1":"development of adaptive models that can maintain retrieval quality over time in the domains of web search and scientific retrieval","quote2":"Flock: A Knowledge Graph Foundation Model via Learning on Random Walks"},
{"pid":"AR196","usable":true,"query":"通过 Gibbs 测度上的梯度优化，哪三类方法被纳入统一视角；参数高效微调相较全参数微调在缓解遗忘上是否显出明确优势，另有什么方法能缓解遗忘并促进向未见目标语言的正迁移？","answer":"MPPI、强化学习和扩散模型；没有明确优势；跨语言对齐。","quote1":"establish a unified perspective that connects MPPI, RL, and Diffusion Models through gradient-based optimization on the Gibbs measure","quote2":"parameter-efficient fine-tuning offers no clear advantage over full fine-tuning in mitigating forgetting"}
]
