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
> ===== AR435 =====
> [文本1]
> on, combining neural MT with large language model (LLM)-based post-editing guided by existing glossaries and translation memories. Our open-source web-based platform enables users to easily create, edit, and leverage terminology resources, fostering a collaborative human-machine translation process that respects and incorporates domain expertise while increasing MT accuracy. Evaluations show effectiveness in both real-world and benchmark scenarios: on medical and disaster relief translation task
> [文本2]
> ight) within the ICL-provided code examples that significantly contribute to the ICL's effectiveness remain unclear. This paper systematically investigates the impact of various code features on ICL with code examples through controlled ablation studies. Our findings reveal that the appropriate naming of variables and functions is crucial for effective code generation, with their elimination leading to performance decreases of up to 30 percentage points. We further demonstrate that LLMs prioriti
> 
> ===== AR436 =====
> [文本1]
> Learning In-context n-grams with Transformers: Sub-n-grams Are Near-stationary Points
> [文本2]
> You Are What You Train: Effects of Data Composition on Training Context-aware Machine Translation Models
> 
> ===== AR437 =====
> [文本1]
> Can Large Language Models Learn Formal Logic? A Data-Driven Training and Evaluation Framework
> [文本2]
> Teacher Demonstrations in a BabyLM's Zone of Proximal Development for Contingent Multi-Turn Interaction
> 
> ===== AR438 =====
> [文本1]
> The rapid advancement of Large Language Models (LLMs) is positioning language at the core of human-computer interaction (HCI). We argue that advancing HCI requires attention to the linguistic foundations of interaction, particularly implicature (meaning conveyed beyond explicit statements through shared context) which is essential for human-AI (HAI) alignment. This study examines LLMs' ability to infer user intent embedded in context-driven prompts and whether understanding implicature improves
> [文本2]
> izing widely adopted hybrid search (metadata & embedding) and state of the art late interaction re-ranker to retrieve best matching pages. Finally, MLLM are prompted as reader to generate answers from contextualized best matching pages. Through experiments, we observe that the proposed design is scalable (significant speed up) and stable (without degrading performance quality), hence can be used as production systems at enterprises.
> 
> ===== AR439 =====
> [文本1]
> Ranking models primarily focus on modeling the relative order of predictions while often neglecting the significance of the accuracy of their absolute values. However, accurate absolute values are essential for certain downstream tasks, necessitating the calibration of the original predictions. To address this, existing calibration approaches typically employ predefined transformation functions with order-preserving properties to adjust the original predictions. Unfortunately, these functions of
> [文本2]
> models by a substantial margin. We release LMT in four sizes (0.6B/1.7B/4B/8B) to catalyze future research and provide strong baselines for inclusive, scalable, and high-quality MMT \footnote{\href{this https URL}{this https URL}}.
> 
> ===== AR440 =====
> [文本1]
> results show that incorporating multiple translation paradigms improves document-level translation quality and inference speed compared to prompting and agent-based methods.
> [文本2]
> MET-Bench: Multimodal Entity Tracking for Evaluating the Limitations of Vision-Language and Reasoning Models
> 
> ===== AR441 =====
> [文本1]
> three significant advantages. 1) Multi-modal Corpus: It encompasses a hybrid of financial tables, news articles, daily stock prices, and visual technical charts as the corpus. 2) Temporal-aware Questions: Each question requires the retrieval and interpretation of its relevant data over a specific time period, including daily, weekly, monthly, quarterly, and annual periods. 3) Diverse Financial Analysis Tasks: The questions involve 10 different tasks, including information extraction, trend analy
> [文本2]
> (UniGRF), a novel approach that integrates retrieval and ranking into a single generative model. By treating both stages as sequence generation tasks, UniGRF enables sufficient information sharing without additional computational costs, while remaining model-agnostic. To enhance inter-stage collaboration, UniGRF introduces a ranking-driven enhancer module that leverages the precision of the ranking stage to refine retrieval processes, creating an enhancement loop. Besides, a gradient-guided adap
> 
> ===== AR442 =====
> [文本1]
> Explainable Chain-of-Thought Reasoning: An Empirical Analysis on State-Aware Reasoning Dynamics
> [文本2]
> In this paper, we study offline preference-based reinforcement learning (PbRL), where learning is based on pre-collected preference feedback over pairs of trajectories. While offline PbRL has demonstrated remarkable empirical success, existing theoretical approaches face challenges in ensuring conservatism under uncertainty, requiring computationally intractable confidence set constructions. We address this limitation by proposing Adversarial Preference-based Policy Optimization (APPO), a comput
> 
> ===== AR443 =====
> [文本1]
> ToM informed alignment improves response quality, achieving win rates of 67 and 63 percent for the 3B and 8B models, respectively. These findings highlight the potential of ToM driven strategies to improve alignment in LLM based conversational agents.
> [文本2]
> When Retrieval Succeeds and Fails: Rethinking Retrieval-Augmented Generation for LLMs
> 
> ===== AR444 =====
> [文本1]
> The rapid expansion of information from diverse sources has heightened the need for effective automatic text summarization, which condenses documents into shorter, coherent texts. Summarization methods generally fall into two categories: extractive, which selects key segments from the original text, and abstractive, which generates summaries by rephrasing the content coherently. Large language models have advanced the field of abstractive summarization, but they are resourceintensive and face si
> [文本2]
> ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation
> 
> ===== AR445 =====
> [文本1]
> e study SignSGD as the simplest algorithm that exhibits the relevant batch-size dependence. Combining intuition from stochastic differential equations with nonconvex bounds, we isolate a simple mechanism directly affecting convergence rates: signed methods have a batch-dependent mean update, whereas unclipped SGD's drift is unchanged by batch size.
> [文本2]
> anslation pipeline powered by DeepSeek and GPT-4o, achieving high translation fidelity with a median BLEU score of 60.19 as validated through back-translation. The benchmark includes 2,916 professionally annotated question-answering pairs across four tasks designed to evaluate nuanced table reasoning capabilities. Experiments on state-of-the-art LLMs reveal critical insights into cross-lingual generalization, demonstrating that synthetically generated, unannotated QA data can significantly boost
> 
> ===== AR446 =====
> [文本1]
> nsistent evaluation system to enhance the efficiency of offline model optimization, which is an established yet persistent challenge within the multi-objective ranking domain in industry. Abundant empirical tests are conducted on a real industrial dataset, and the results well demonstrate the effectiveness of our proposed framework. In addition, our framework has been deployed in the primary scenarios of Kuaishou, a short video recommendation platform with hundreds of millions of daily active us
> [文本2]
> An Extra RMSNorm is All You Need for Fine Tuning to 1.58 Bits
> 
> ===== AR447 =====
> [文本1]
> Autoregressive language models dominate modern text generation, yet their sequential nature introduces fundamental limitations: decoding is slow, and maintaining global coherence remains challenging. Diffusion models offer a promising alternative by enabling parallel generation and flexible control; however, their application to text generation is hindered by the high dimensionality of token-level representations. We introduce Cosmos, a novel approach to text generation that operates entirely in
> [文本2]
> Filtering with Self-Attention and Storing with MLP: One-Layer Transformers Can Provably Acquire and Extract Knowledge
> 
> ===== AR448 =====
> [文本1]
> Bangla is a low-resource language for code generation, lacking large-scale annotated datasets and tools to transform natural language specifications into executable programs. This makes Bangla-to-code generation a challenging task requiring innovative solutions. To address this, we introduce BanglaForge, a novel framework for generating code from Bangla function descriptions. BanglaForge leverages a retrieval-augmented dual-model collaboration paradigm with self-refinement, combining in-context
> [文本2]
> Towards Graph Foundation Models: Training on Knowledge Graphs Enables Transferability to General Graphs

---

## 顾问答复

[
  {
    "pid": "AR435",
    "usable": true,
    "query": "一个把神经机器翻译、大模型后编辑与现有术语表和翻译记忆结合起来的开放平台怎样支持人机协作；通过受控消融考察代码示例特征的研究又发现，变量与函数命名不当会造成什么量级的影响？",
    "answer": "该平台让用户创建、编辑和利用术语资源，形成尊重并纳入领域知识的人机协作流程，同时提高机器翻译准确性；消融研究发现变量与函数的恰当命名对代码生成至关重要，将其消除可使性能下降最多30个百分点。",
    "quote1": "Our open-source web-based platform enables users to easily create, edit, and leverage terminology resources",
    "quote2": "appropriate naming of variables and functions is crucial for effective code generation"
  },
  {
    "pid": "AR436",
    "usable": true,
    "query": "关于 Transformer 学习上下文 n-gram，sub-n-gram 被描述为哪类点；训练数据组成的研究则针对哪类上下文感知模型的影响展开？",
    "answer": "sub-n-gram 被描述为近稳态点；另一研究考察训练数据组成对训练上下文感知机器翻译模型的影响。",
    "quote1": "Learning In-context n-grams with Transformers: Sub-n-grams Are Near-stationary Points",
    "quote2": "You Are What You Train: Effects of Data Composition on Training Context-aware Machine Translation Models"
  },
  {
    "pid": "AR437",
    "usable": true,
    "query": "围绕大语言模型能否学习形式逻辑的研究提出了什么样的训练与评估框架；把教师示范用于 BabyLM 最近发展区的工作又旨在支持哪种多轮交互？",
    "answer": "前者提出数据驱动的训练与评估框架；后者利用教师示范支持 contingent multi-turn interaction，即随情境调整的多轮交互。",
    "quote1": "Can Large Language Models Learn Formal Logic? A Data-Driven Training and Evaluation Framework",
    "quote2": "Teacher Demonstrations in a BabyLM's Zone of Proximal Development for Contingent Multi-Turn Interaction"
  },
  {
    "pid": "AR438",
    "usable": true,
    "query": "一项研究会话含义与人机对齐的工作把这种含义视为交互的何种基础，并考察大语言模型对哪类提示中用户意图的推断能力；面向企业问答的一套设计结合混合检索、后期交互重排器和多模态大模型阅读器后，报告了哪些可部署特性？",
    "answer": "研究指出会话含义是通过共享上下文传达的言外之意，对人的对齐至关重要，并考察模型推断上下文驱动提示中用户意图的能力；另一设计先检索最佳匹配页面，再由多模态大模型作为阅读器生成答案，实验显示其可显著加速且不降低质量，具有可扩展性和稳定性，可用于企业生产系统。",
    "quote1": "This study examines LLMs' ability to infer user intent embedded in context-driven prompts",
    "quote2": "MLLM are prompted as reader to generate answers from contextualized best matching pages"
  },
  {
    "pid": "AR439",
    "usable": true,
    "query": "排序模型校准为何不能只看相对次序，而现有校准方法通常采用哪类保持次序的变换；公开的 LMT 提供哪四种参数规模，并希望提供何种基线？",
    "answer": "某些下游任务需要准确的绝对预测值，因此必须校准原始预测；现有方法通常采用预定义的、保持次序的变换函数。LMT 提供0.6B、1.7B、4B和8B四种规模，旨在提供包容、可扩展且高质量的强基线。",
    "quote1": "accurate absolute values are essential for certain downstream tasks, necessitating the calibration of the original predictions",
    "quote2": "We release LMT in four sizes (0.6B/1.7B/4B/8B) to catalyze future research and provide strong baselines"
  },
  {
    "pid": "AR440",
    "usable": true,
    "query": "把多种翻译范式结合起来的实验相较提示式和代理式方法改善了文档级翻译的哪些指标；MET-Bench 又用于评估视觉语言与推理模型在哪方面的局限？",
    "answer": "结合多种翻译范式可同时提升文档级翻译质量和推理速度；MET-Bench 用于评估视觉语言与推理模型在多模态实体跟踪方面的局限。",
    "quote1": "incorporating multiple translation paradigms improves document-level translation quality and inference speed",
    "quote2": "MET-Bench: Multimodal Entity Tracking for Evaluating the Limitations of Vision-Language and Reasoning Models"
  },
  {
    "pid": "AR441",
    "usable": true,
    "query": "一个金融分析数据集的多模态语料包含哪些资料，其时间感知问题要求跨哪些周期取数；UniGRF 如何统一检索和排序，并用什么模块加强两阶段协作？",
    "answer": "语料混合了金融表格、新闻文章、每日股价和可视化技术图表；问题需要检索并解读日、周、月、季和年度周期的数据。UniGRF 把检索和排序都视为序列生成任务，统一到单一生成模型中；其排序驱动增强模块利用排序阶段的精度改进检索，形成增强闭环。",
    "quote1": "It encompasses a hybrid of financial tables, news articles, daily stock prices, and visual technical charts as the corpus",
    "quote2": "(UniGRF), a novel approach that integrates retrieval and ranking into a single generative model"
  },
  {
    "pid": "AR442",
    "usable": true,
    "query": "对可解释思维链推理的实证分析专注于何种推理动态；面对离线偏好强化学习中置信集构造难以计算的问题，又提出了什么算法？",
    "answer": "前者分析状态感知的推理动态；后者提出对抗式偏好策略优化 APPO，以应对不确定性下保守性保障所需的难处理置信集构造。",
    "quote1": "Explainable Chain-of-Thought Reasoning: An Empirical Analysis on State-Aware Reasoning Dynamics",
    "quote2": "We address this limitation by proposing Adversarial Preference-based Policy Optimization (APPO)"
  },
  {
    "pid": "AR443",
    "usable": true,
    "query": "ToM 启发的对齐使 3B 和 8B 模型的响应质量分别取得多少胜率；以检索何时成功与失败为题的研究重新审视的是哪类大模型方法？",
    "answer": "3B和8B模型分别取得67%和63%的胜率；另一研究重新审视面向大语言模型的检索增强生成。",
    "quote1": "ToM informed alignment improves response quality, achieving win rates of 67 and 63 percent for the 3B and 8B models",
    "quote2": "When Retrieval Succeeds and Fails: Rethinking Retrieval-Augmented Generation for LLMs"
  },
  {
    "pid": "AR444",
    "usable": true,
    "query": "抽取式与生成式摘要分别怎样形成摘要；ParamMute 为让检索增强生成更忠实而要抑制哪类知识关键模块？",
    "answer": "抽取式摘要从原文选取关键片段，生成式摘要则连贯地改写内容形成摘要；ParamMute 抑制知识关键的前馈网络。",
    "quote1": "extractive, which selects key segments from the original text",
    "quote2": "ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation"
  },
  {
    "pid": "AR445",
    "usable": true,
    "query": "对 SignSGD 的分析把批量大小依赖归因于有符号方法与未裁剪 SGD 在平均更新上的何种差异；由 DeepSeek 和 GPT-4o 驱动的翻译流程经回译验证达到怎样的中位 BLEU？",
    "answer": "有符号方法的平均更新依赖批量大小，而未裁剪 SGD 的漂移不随批量大小改变；该翻译流程的中位 BLEU 为60.19。",
    "quote1": "signed methods have a batch-dependent mean update, whereas unclipped SGD's drift is unchanged by batch size",
    "quote2": "achieving high translation fidelity with a median BLEU score of 60.19 as validated through back-translation"
  },
  {
    "pid": "AR446",
    "usable": true,
    "query": "面向多目标排序的离线模型优化框架已部署到哪个短视频推荐平台的哪些场景，该平台日活规模如何；要把模型微调到 1.58 位，只需额外加入什么归一化层？",
    "answer": "该框架已部署在快手的主要场景中；快手是拥有数亿日活用户的短视频推荐平台。微调到1.58位只需额外加入 RMSNorm。",
    "quote1": "our framework has been deployed in the primary scenarios of Kuaishou",
    "quote2": "An Extra RMSNorm is All You Need for Fine Tuning to 1.58 Bits"
  },
  {
    "pid": "AR447",
    "usable": true,
    "query": "自回归语言模型的顺序生成带来哪些基本局限，扩散模型用于文本生成又受到什么阻碍；单层 Transformer 的理论结果把知识过滤与存储分别归因于哪种结构？",
    "answer": "自回归生成解码慢且维持全局连贯性困难；扩散模型用于文本生成受到 token 级表示高维性的阻碍。单层 Transformer 的理论结果表明自注意力负责过滤，MLP负责存储。",
    "quote1": "decoding is slow, and maintaining global coherence remains challenging",
    "quote2": "Filtering with Self-Attention and Storing with MLP: One-Layer Transformers Can Provably Acquire and Extract Knowledge"
  },
  {
    "pid": "AR448",
    "usable": true,
    "query": "BanglaForge 为从孟加拉语函数描述生成代码采用怎样的检索增强双模型协作与自我修正范式；图基础模型研究希望通过知识图谱训练获得对哪类图的迁移能力？",
    "answer": "BanglaForge 采用带自我修正的检索增强双模型协作范式；图基础模型研究希望通过在知识图谱上训练，获得向一般图迁移的能力。",
    "quote1": "BanglaForge leverages a retrieval-augmented dual-model collaboration paradigm with self-refinement",
    "quote2": "Towards Graph Foundation Models: Training on Knowledge Graphs Enables Transferability to General Graphs"
  }
]
