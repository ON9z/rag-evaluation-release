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
> ===== AR169 =====
> [文本1]
> , fail to achieve the goal. In this paper, we propose an exploration-based approach for RaCRL called Optimistic Risk-averse Actor Critic (ORAC), which constructs an exploratory policy by maximising a local upper confidence bound of the state-action reward value function whilst minimising a local lower confidence bound of the risk-averse state-action cost value function. Specifically, at each step, the weighting assigned to the cost value is increased or decreased if it exceeds or falls below the
> [文本2]
> In this paper, we present an overview of ClinIQLink, a shared task, collocated with the 24th BioNLP workshop at ACL 2025, designed to stress-test large language models (LLMs) on medically-oriented question answering aimed at the level of a General Practitioner. The challenge supplies 4,978 expert-verified, medical source-grounded question-answer pairs that cover seven formats: true/false, multiple choice, unordered list, short answer, short-inverse, multi-hop, and multi-hop-inverse. Participatin
> 
> ===== AR170 =====
> [文本1]
> PatchWorld: Gradient-Free Optimization of Executable World Models for Agent Environments
> [文本2]
> Hallucinate at the Last in Long Response Generation: A Case Study on Long Document Summarization
> 
> ===== AR171 =====
> [文本1]
> ks: one in the area of ad-hoc web retrieval, and another focusing on scientific article retrieval. We present an overview of this year's tasks and datasets, as well as the participating systems. A total of 19 teams submitted their approaches, which we evaluated using nDCG and a variety of measures that quantify changes in retrieval effectiveness over time.
> [文本2]
> former encoder-decoder structure, enabling the agent to maintain coherent memory across mission phases spanning seconds to minutes during critical operations. By integrating a Gated Transformer-XL (GTrXL) architecture, the framework eliminates manual phase transitions while maintaining stability in control decisions. We validate our approach progressively: first demonstrating near-optimal performance on single-phase benchmarks (double integrator and Van der Pol oscillator), then extending to mul
> 
> ===== AR172 =====
> [文本1]
> -art LLMs for synthesising this kind of code, given in-context examples. Evaluating in a simulated environment, we find that LLMs are capable of generating accurate `first order code' (instruction sequences), but have problems producing `higher-order code' (abstractions such as functions, or use of loops).
> [文本2]
> raining datasets with a controlled proportions of contextually relevant examples. We demonstrate a strong association between training data sparsity and model performance confirming sparsity as a key bottleneck. Importantly, we reveal that improvements in one contextual phenomenon do no generalize to others. While we observe some cross-lingual transfer, it is not significantly higher between languages within the same sub-family. Finally, we propose and empirically evaluate two training strategie
> 
> ===== AR173 =====
> [文本1]
> vance retrieval and re-ranking methodologies while ensuring consistency, scalability, and ease of use.
> [文本2]
> Molecular representation learning is vital for various downstream applications, including the analysis and prediction of molecular properties and side effects. While Graph Neural Networks (GNNs) have been a popular framework for modeling molecular data, they often struggle to capture the full complexity of molecular representations. In this paper, we introduce a novel method called GODE, which accounts for the dual-level structure inherent in molecules. Molecules possess an intrinsic graph struc
> 
> ===== AR174 =====
> [文本1]
> The following paper introduces a general linguistic creativity test for humans and Large Language Models (LLMs). The test consists of various tasks aimed at assessing their ability to generate new original words and phrases based on word formation processes (derivation and compounding) and on metaphorical language use. We administered the test to 24 humans and to an equal number of LLMs, and we automatically evaluated their answers using OCSAI tool for three criteria: Originality, Elaboration, a
> [文本2]
> of content, along with the varying cultural perceptions. How well do current vision-language models (VLMs) navigate these nuances? To investigate this, we create the first multimodal and multilingual parallel hate speech dataset, annotated by a multicultural set of annotators, called Multi3Hate. It contains 300 parallel meme samples across 5 languages: English, German, Spanish, Hindi, and Mandarin. We demonstrate that cultural background significantly affects multimodal hate speech annotation i
> 
> ===== AR175 =====
> [文本1]
> Reliable Evaluation Protocol for Low-Precision Retrieval
> [文本2]
> ficient to simulate how the Gödel Machine would behave under certain assumptions. We introduce the Huxley-Gödel Machine (HGM), which, by estimating \mathrm{CMP} and using it as guidance, searches the tree of self-modifications. On SWE-bench Verified and Polyglot, HGM outperforms prior self-improving coding agent development methods while using fewer allocated CPU hours. Last but not least, HGM demonstrates strong transfer to other coding datasets and large language models. The agent optimized by
> 
> ===== AR176 =====
> [文本1]
> e truncated text containing the minimum sufficient clues for answering the question as fine-tuning targets, thereby enabling efficient RAG reasoning. Experiments on three QA datasets show that CompSelect improves QA performance by approximately 11\% and reduces Total Latency and Online Latency by approximately 17\% and 67\% compared to various baseline methods on both LLaMA3 and Qwen3. Further analysis confirms its robustness to unreliable retrieval and generalization across different scenarios,
> [文本2]
> We present a robust ensemble-based system for multilingual multimodal reasoning, designed for the ImageCLEF 2025 EXAMS V challenge. Our approach integrates Gemini 2.5 Flash for visual description, Gemini 1.5 Pro for caption refinement and consistency checks, and Gemini 2.5 Pro as a reasoner which handles final answer selection, all coordinated through carefully engineered few-shot and zero-shot prompts. We conducted an extensive ablation study, training several large language models (Gemini 2.5
> 
> ===== AR177 =====
> [文本1]
> Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation
> [文本2]
> s such as Logistic Regression, Naive Bayes, Random Forest, and XGBoost. Interpretability was ensured through SHAP-based token attribution, while bias analysis and robustness checks confirmed the model's stability across sentence lengths, adversarial inputs, and temporal samples. Theoretically, the study advances financial NLP by operationalizing fine-grained, theme-specific classification using transformer architectures. Practically, it offers a scalable, transparent solution for analysts, regul
> 
> ===== AR178 =====
> [文本1]
> KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings
> [文本2]
> the relationship between reasoning length and model performance across a diverse range of compression instructions (e.g. 'use 10 words or less' or 'remove all punctuation'). In doing so, we discover a universal tradeoff between reasoning length and accuracy that persists across even very distinct reasoning chains. We demonstrate that this tradeoff emerges from a sharp threshold behavior at the question level: each task has an intrinsic 'token complexity' - a minimal number of tokens required fo
> 
> ===== AR179 =====
> [文本1]
> In-Context Learning (ICL) has emerged as a promising solution to enhance the code generation capabilities of Large Language Models (LLMs), which incorporates code examples inside the prompt to let LLMs learn from demonstrations. However, despite the substantial effectiveness of the code example-based ICL approach, the specific features (e.g., identifier naming styles, code formatting, solution insight) within the ICL-provided code examples that significantly contribute to the ICL's effectiveness
> [文本2]
> achieves strong correlation with human evaluations across two real-world production use cases and the public benchmark. For example, on one such task, SLMEval achieves a Spearman correlation of 0.57 with human judgments, while G-Eval yields a negative correlation. In addition, SLMEval reduces evaluation costs by 5-30x compared to GPT-4-based calibrated evaluators such as G-eval.
> 
> ===== AR180 =====
> [文本1]
> al knowledge of LLM. TRANS-ZERO combines Genetic Monte-Carlo Tree Search (G-MCTS) with preference optimization, achieving strong translation performance that rivals supervised methods. Experiments demonstrate that this approach not only matches the performance of models trained on large-scale parallel data but also excels in non-English translation directions. Further analysis reveals that G-MCTS itself significantly enhances translation quality by exploring semantically consistent candidates th
> [文本2]
> In-context learning has been recognized as a key factor in the success of Large Language Models (LLMs). It refers to the model's ability to learn patterns on the fly from provided in-context examples in the prompt during inference. Previous studies have demonstrated that the Transformer architecture used in LLMs can implement a single-step gradient descent update by processing in-context examples in a single forward pass. Recent work has further shown that, during in-context learning, a looped T
> 
> ===== AR181 =====
> [文本1]
> \url{this https URL}}.
> [文本2]
> imited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release our code and the retrieval corpora.
> 
> ===== AR182 =====
> [文本1]
> Text embeddings are standard for semantic similarity tasks, yet their evaluation remains an open challenge. Current benchmarks are static, cover only a limited set of languages, are often domain-specific, susceptible to overfitting, and poorly representative of low-resource languages. To address these limitations, we introduce ALEE, a framework that extends Sentence Smith (Li et al., 2025) to the cross-lingual and paragraph level. ALEE uses Abstract Meaning Representations (AMR) to generate Engl
> [文本2]
> Sentiment Analysis of Financial Text Using Quantum Language Processing QDisCoCirc

---

## 顾问答复

[
  {
    "pid": "AR169",
    "usable": true,
    "query": "ClinIQLink 的医学问答评测包含多少对专家核验样本、覆盖哪些题型，而 ORAC 如何通过上下置信界平衡奖励探索与风险规避成本？",
    "answer": "ClinIQLink 提供 4,978 对专家核验且以医学来源为依据的问答样本，覆盖七种题型：判断题、选择题、无序列表、简答题、短反答题、多跳题和多跳反答题。ORAC 通过最大化状态—动作奖励价值函数的局部置信上界来构造探索策略，同时最小化风险规避状态—动作成本价值函数的局部置信下界。",
    "quote1": "constructs an exploratory policy by maximising a local upper confidence bound of the state-action reward value function",
    "quote2": "The challenge supplies 4,978 expert-verified, medical source-grounded question-answer pairs that cover seven formats"
  },
  {
    "pid": "AR170",
    "usable": true,
    "query": "面向智能体环境的可执行世界模型无梯度优化研究，以及长文档摘要中长回复生成末尾幻觉的案例研究，它们的论文标题分别是什么？",
    "answer": "前者标题为《PatchWorld: Gradient-Free Optimization of Executable World Models for Agent Environments》；后者标题为《Hallucinate at the Last in Long Response Generation: A Case Study on Long Document Summarization》。",
    "quote1": "PatchWorld: Gradient-Free Optimization of Executable World Models for Agent Environments",
    "quote2": "Hallucinate at the Last in Long Response Generation: A Case Study on Long Document Summarization"
  },
  {
    "pid": "AR171",
    "usable": true,
    "query": "一个包含网页检索和科学文章检索任务的年度评测共有多少支队伍提交方法、使用哪些指标，而融合门控 Transformer-XL 的框架如何省去人工阶段切换并保持控制决策稳定？",
    "answer": "共有 19 支队伍提交方法；两项任务分别是 ad-hoc 网页检索和科学文章检索；评测使用 nDCG 以及多种衡量检索效果随时间变化的指标。集成门控 Transformer-XL（GTrXL）的框架消除了手动阶段切换，同时保持控制决策的稳定性。",
    "quote1": "which we evaluated using nDCG and a variety of measures that quantify changes in retrieval effectiveness over time.",
    "quote2": "integrating a Gated Transformer-XL (GTrXL) architecture, the framework eliminates manual phase transitions"
  },
  {
    "pid": "AR172",
    "usable": true,
    "query": "大模型在借助上下文示例生成代码时，哪类指令序列代码已能准确产出、哪类抽象代码仍有困难；训练数据稀疏与模型表现之间又呈现出怎样的关系、被确认为什么瓶颈？",
    "answer": "大模型能准确生成“一阶代码”（指令序列），但在生成“高阶代码”（如函数或循环等抽象）时存在问题。训练数据稀疏与模型表现有强关联，并被确认是关键的瓶颈。",
    "quote1": "LLMs are capable of generating accurate `first order code' (instruction sequences), but have problems producing `higher-order code'",
    "quote2": "We demonstrate a strong association between training data sparsity and model performance confirming sparsity as a key bottleneck."
  },
  {
    "pid": "AR173",
    "usable": true,
    "query": "改进检索与重排方法时要同时保证哪三项特性；面向分子表示学习时，GODE 被设计来考虑分子的什么固有结构特征，而图神经网络通常面临什么困难？",
    "answer": "检索与重排方法需要兼顾一致性、可扩展性和易用性。GODE 考虑分子固有的双层次结构；图神经网络则往往难以捕捉分子表示的全部复杂性。",
    "quote1": "retrieval and re-ranking methodologies while ensuring consistency, scalability, and ease of use.",
    "quote2": "we introduce a novel method called GODE, which accounts for the dual-level structure inherent in molecules."
  },
  {
    "pid": "AR174",
    "usable": true,
    "query": "一项面向人类和大模型的语言创造力测试，依据哪些构词过程来考查生成新词新短语的能力；另一个多模态多语言仇恨言论数据集包含多少条平行表情包样本、覆盖哪五种语言？",
    "answer": "该创造力测试依据派生和复合这两类构词过程。Multi3Hate 数据集包含 300 条平行表情包样本，覆盖英语、德语、西班牙语、印地语和普通话五种语言。",
    "quote1": "assessing their ability to generate new original words and phrases based on word formation processes (derivation and compounding)",
    "quote2": "It contains 300 parallel meme samples across 5 languages: English, German, Spanish, Hindi, and Mandarin."
  },
  {
    "pid": "AR175",
    "usable": true,
    "query": "低精度检索的可靠评估协议这项研究的标题是什么；Huxley-Gödel Machine 相对此前的自我改进型编程代理开发方法，在表现和资源消耗上有什么优势？",
    "answer": "该研究标题为《Reliable Evaluation Protocol for Low-Precision Retrieval》。HGM 在表现上超过此前的自我改进型编程代理开发方法，同时使用更少的已分配 CPU 时间。",
    "quote1": "Reliable Evaluation Protocol for Low-Precision Retrieval",
    "quote2": "HGM outperforms prior self-improving coding agent development methods while using fewer allocated CPU hours."
  },
  {
    "pid": "AR176",
    "usable": true,
    "query": "CompSelect 把总延迟和在线延迟分别降低约多少，并在哪些模型上与基线比较；面向 ImageCLEF 2025 EXAMS V 的集成方案又分别用哪些 Gemini 模型完成视觉描述与说明文字细化、一致性检查？",
    "answer": "CompSelect 将 Total Latency 和 Online Latency 分别降低约 17% 和 67%，并在 LLaMA3 与 Qwen3 上和多类基线方法比较。该集成方案用 Gemini 2.5 Flash 生成视觉描述，用 Gemini 1.5 Pro 做说明文字细化与一致性检查。",
    "quote1": "reduces Total Latency and Online Latency by approximately 17\\% and 67\\% compared to various baseline methods on both LLaMA3 and Qwen3",
    "quote2": "Gemini 2.5 Flash for visual description, Gemini 1.5 Pro for caption refinement and consistency checks"
  },
  {
    "pid": "AR177",
    "usable": true,
    "query": "一项利用检索增强生成改进大模型短答案评分的研究标题是什么；另一项金融文本研究比较了哪几种模型，并通过什么方式实现可解释性？",
    "answer": "该研究标题为《Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation》。金融文本研究比较了 Logistic Regression、Naive Bayes、Random Forest 和 XGBoost，并通过基于 SHAP 的 token 归因实现可解释性。",
    "quote1": "Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation",
    "quote2": "Logistic Regression, Naive Bayes, Random Forest, and XGBoost. Interpretability was ensured through SHAP-based token attribution"
  },
  {
    "pid": "AR178",
    "usable": true,
    "query": "把医学本体与临床数据整合以获得鲁棒代码嵌入的工作标题是什么；在多种长度压缩指令下，推理长度与准确率的权衡被发现源于哪个层面的何种阈值行为，并对应每项任务的什么内在量？",
    "answer": "该工作标题为《KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings》。这种权衡源于问题层面上的尖锐阈值行为，并对应每项任务固有的“token complexity”。",
    "quote1": "KEEP: Integrating Medical Ontologies with Clinical Data for Robust Code Embeddings",
    "quote2": "this tradeoff emerges from a sharp threshold behavior at the question level: each task has an intrinsic 'token complexity'"
  },
  {
    "pid": "AR179",
    "usable": true,
    "query": "在代码生成的上下文学习里，值得识别其贡献的示例特征包括哪些命名、格式或解题思路因素；SLMEval 在一个真实任务上与人类判断的 Spearman 相关性是多少，而 G-Eval 的表现如何？",
    "answer": "这些示例特征包括标识符命名风格、代码格式和解题思路。SLMEval 在该任务上与人类判断的 Spearman 相关系数为 0.57，而 G-Eval 得到负相关。",
    "quote1": "specific features (e.g., identifier naming styles, code formatting, solution insight) within the ICL-provided code examples",
    "quote2": "SLMEval achieves a Spearman correlation of 0.57 with human judgments, while G-Eval yields a negative correlation."
  },
  {
    "pid": "AR180",
    "usable": true,
    "query": "TRANS-ZERO 将哪两类方法结合，从而取得可媲美监督训练的翻译表现；关于大模型上下文学习的研究认为 Transformer 在一次前向中处理示例时能实现什么形式的更新？",
    "answer": "TRANS-ZERO 将遗传蒙特卡洛树搜索（G-MCTS）与偏好优化结合，其翻译表现可媲美使用大规模平行数据训练的监督方法。相关研究认为 Transformer 可通过一次前向处理上下文示例，实现单步梯度下降更新。",
    "quote1": "TRANS-ZERO combines Genetic Monte-Carlo Tree Search (G-MCTS) with preference optimization",
    "quote2": "can implement a single-step gradient descent update by processing in-context examples in a single forward pass"
  },
  {
    "pid": "AR181",
    "usable": false,
    "reason": "其中一条摘录仅含不完整的 LaTeX 链接占位片段“this https URL”，没有可核验的技术事实，无法构造一个完整且必须同时依赖两条摘录的问题。"
  },
  {
    "pid": "AR182",
    "usable": true,
    "query": "为改进文本嵌入的语义相似度评测，ALEE 把 Sentence Smith 扩展到了哪些语言覆盖与文本粒度层面；另一项把量子语言处理用于金融文本情感分析的研究，其标题是什么？",
    "answer": "ALEE 将 Sentence Smith 扩展到跨语言层面和段落层面。另一项研究的标题为《Sentiment Analysis of Financial Text Using Quantum Language Processing QDisCoCirc》。",
    "quote1": "we introduce ALEE, a framework that extends Sentence Smith (Li et al., 2025) to the cross-lingual and paragraph level.",
    "quote2": "Sentiment Analysis of Financial Text Using Quantum Language Processing QDisCoCirc"
  }
]
