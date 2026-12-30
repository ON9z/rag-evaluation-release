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
> ===== AR491 =====
> [文本1]
> tance and their structural positions, the influence of semantic node types, and how graph metrics correspond to the influence of components within the explanations process.
> [文本2]
> tion of the operator tree yields a traceable answer. We further release the PerQA benchmark, with persona-based data and questions, covering a diverse spectrum of realistic user needs.
> 
> ===== AR492 =====
> [文本1]
> Operating Large Language Models (LLMs) on edge devices is increasingly challenged by limited communication bandwidth and strained computational and memory costs. Thus, cloud-assisted remote fine-tuning becomes indispensable. Nevertheless, existing Low-Rank Adaptation (LoRA) approaches typically employ fixed or heuristic rank configurations, and the subsequent over-the-air transmission of all LoRA parameters could be rather inefficient. To address this limitation, we develop AirLLM, a hierarchica
> [文本2]
> Conversations with LMs involve two participants: a human user leading the conversation, and an LM assistant responding to the user's request. To satisfy this specific role, LMs are post-trained to be helpful assistants -- optimized to produce exhaustive and well-structured responses, free of ambiguity and grammar errors. User utterances, on the other hand, are rarely perfected, with each user phrasing requests in unique ways, sometimes putting in partial effort at each turn and refining on the f
> 
> ===== AR493 =====
> [文本1]
> ompts. We conducted an extensive ablation study, training several large language models (Gemini 2.5 Flash, Phi 4, Gemma 3, Mistral) on an English dataset and its multilingual augmented version. Additionally, we evaluated Gemini 2.5 Flash in a zero-shot setting for comparison and found it to substantially outperform the trained models. Prompt design also proved critical: enforcing concise, language-normalized formats and prohibiting explanatory text boosted model accuracy on the English validatio
> [文本2]
> downstream task.
> 
> ===== AR494 =====
> [文本1]
> and Diffusion Models through gradient-based optimization on the Gibbs measure. We first show that MPPI can be interpreted as performing gradient ascent on a smoothed energy function. We then demonstrate that Policy Gradient methods reduce to MPPI by applying an exponential transformation to the objective function. Additionally, we establish that the reverse sampling process in diffusion models follows the same update rule as MPPI.
> [文本2]
> Replacing an embedding model can require re-encoding the entire corpus. We trained two query encoders for an existing index built with Stella, a 400-million-parameter English embedding model. Constella Nano uses a smaller transformer. Constella Zero produces dense query vectors from a learned lookup table without running a neural network. An application can choose among all three encoders for each request while keeping the same index.
> On a binary-quantized index of one million MS MARCO passages,
> 
> ===== AR495 =====
> [文本1]
> dicated models, Tool-Embed and Tool-Rank. We design a scalable document expansion pipeline that leverages both open- and closed-source LLMs to generate, validate, and refine enriched tool profiles at low cost, producing large-scale corpora with 50k instances for embedding-based retrievers and 200k for rerankers. On top of this data, we develop two models specifically tailored for tool retrieval: Tool-Embed, a dense retriever, and Tool-Rank, an LLM-based reranker. Extensive experiments on ToolRet
> [文本2]
> Chain-of-Code Collapse: Reasoning Failures in LLMs via Adversarial Prompting in Code Generation
> 
> ===== AR496 =====
> [文本1]
> ScoreRAG: A Retrieval-Augmented Generation Framework with Consistency-Relevance Scoring and Structured Summarization for News Generation
> [文本2]
> lly assess retrieval and reranking models on multi-condition robustness, monotonic relevance ranking, and query format sensitivity. Our findings reveal that existing retrieval and reranking models struggle with multi-condition retrieval, with rerankers suffering severe performance degradation as query complexity increases. We further investigate the performance gap between retrieval and reranking models, exploring potential reasons for these discrepancies, and analysis the impact of different po
> 
> ===== AR497 =====
> [文本1]
> AlignVLM: Bridging Vision and Language Latent Spaces for Multimodal Understanding
> [文本2]
> Adversarial Policy Optimization for Offline Preference-based Reinforcement Learning
> 
> ===== AR498 =====
> [文本1]
> QA-prompting: Improving Summarization with Large Language Models using Question-Answering
> [文本2]
> # Computer Science > Computation and Language
> arXiv:2411.03888 (cs)
> [Submitted on 6 Nov 2024 (v1), last revised 17 Feb 2025 (this version, v2)]
> 
> ===== AR499 =====
> [文本1]
> The rise of Large Language Models (LLMs) has reshaped machine translation (MT), but multilingual MT still relies heavily on parallel data for supervised fine-tuning (SFT), facing challenges like data scarcity for low-resource languages and catastrophic forgetting. To address these issues, we propose TRANS-ZERO, a self-play framework that leverages only monolingual data and the intrinsic multilingual knowledge of LLM. TRANS-ZERO combines Genetic Monte-Carlo Tree Search (G-MCTS) with preference op
> [文本2]
> Background: With the increasing availability of healthcare data, predictive modeling finds many applications in the biomedical domain, such as the evaluation of the level of risk for various conditions, which in turn can guide clinical decision making. However, it is unclear how knowledge graph data representations and their embedding, which are competitive in some settings, could be of interest in biomedical predictive modeling. Method: We simulated synthetic but realistic data of patients with
> 
> ===== AR500 =====
> [文本1]
> Advancing Multi-Party Dialogue Systems with Speaker-ware Contrastive Learning
> [文本2]
> Modern neural language models achieve high accuracy in text generation, yet precise control over generation length remains underdeveloped. In this paper, we first investigate a recent length control method based on Reverse Positional Embeddings (RPE) and show its limits when control is requested beyond the training distribution. In particular, using a discrete countdown signal tied to the absolute remaining token count leads to instability. To provide robust length control, we introduce Progress
> 
> ===== AR501 =====
> [文本1]
> duce VisualSimpleQA, a multimodal fact-seeking benchmark with two key features. First, it enables streamlined and decoupled evaluation of LVLMs in visual and linguistic modalities. Second, it incorporates well-defined difficulty criteria to guide human annotation and facilitates the extraction of a challenging subset, VisualSimpleQA-hard. Experiments on 15 LVLMs show that even state-of-the-art models such as GPT-4o achieve merely 60%+ correctness in multimodal fact-seeking QA on VisualSimpleQA a
> [文本2]
> ion (RAG) grounds LLM outputs in curated knowledge, but its effectiveness depends on clear semantic links between user input and a knowledge base, which are often weak in student dialogue. We propose log-contextualized RAG (LC-RAG), which enhances RAG retrieval by incorporating environment logs to contextualize collaborative discourse. Our findings show that LC-RAG improves retrieval over a discourse-only baseline and allows our collaborative peer agent, Copa, to deliver relevant, personalized g
> 
> ===== AR502 =====
> [文本1]
> ation of these abilities, we provide a parallel reference code that can evaluate the accuracy of LLM output. We provide three evaluative metrics and three benchmark variants designed to measure the detailed instruction understanding capability of LLMs. Our analyses show that MCBench serves as an effective and objective tool for evaluating the capabilities of cutting-edge LLMs.
> [文本2]
> Planning in Branch-and-Bound: Model-Based Reinforcement Learning for Exact Combinatorial Optimization
> 
> ===== AR503 =====
> [文本1]
> Evaluating Personality Traits in Large Language Models: Insights from Psychological Questionnaires
> [文本2]
> Exploration of Plan-Guided Summarization for Narrative Texts: the Case of Small Language Models
> 
> ===== AR504 =====
> [文本1]
> loyment in real-world applications.
> [文本2]
> trongly correlate with task accuracy at the language level, the sample-level alignment often fails to distinguish correct from incorrect predictions, exposing alignment as a necessary but insufficient condition for success.

---

## 顾问答复

[
  {
    "pid": "AR491",
    "usable": true,
    "query": "在解释生成分析中，需要考察语义节点类型的影响以及图指标如何对应解释过程内各组件的影响力；另有方案借助对算子树的处理得到可追溯答案并发布基准。该基准叫什么，它用哪类数据和问题覆盖多样的现实用户需求，而前者所说的图指标对应的是哪一层面的影响力？",
    "answer": "前者关注语义节点类型的影响，以及图指标如何对应解释过程内各组件的影响力；后者发布了 PerQA 基准，采用基于 persona 的数据和问题，覆盖多样化的现实用户需求。",
    "quote1": "the influence of semantic node types, and how graph metrics correspond to the influence of components",
    "quote2": "We further release the PerQA benchmark, with persona-based data and questions"
  },
  {
    "pid": "AR492",
    "usable": true,
    "query": "在带宽、算力和内存受限的边缘场景中依赖云端远程微调时，AirLLM 是为克服现有 LoRA 的哪些低效而提出；若要处理人机对话，语言模型助手又会因特定角色被后训练成什么样？",
    "answer": "现有 LoRA 常用固定或启发式秩配置，且把所有 LoRA 参数通过空口传输可能很低效，AirLLM 正是为应对这一限制而提出。对话中的语言模型助手被后训练为有用的助手，优化为给出详尽、结构良好、无歧义且无语法错误的回复。",
    "quote1": "existing Low-Rank Adaptation (LoRA) approaches typically employ fixed or heuristic rank configurations",
    "quote2": "LMs are post-trained to be helpful assistants -- optimized to produce exhaustive and well-structured responses"
  },
  {
    "pid": "AR493",
    "usable": false,
    "reason": "所给摘录之一仅有“downstream task.”，去除空白后不足20个字符，且没有足够具体、可核验的事实来与另一段构成必须同时依赖两者的问题。"
  },
  {
    "pid": "AR494",
    "usable": true,
    "query": "在基于 Gibbs 测度的梯度优化视角下，MPPI 被解释为对什么执行梯度上升；而在保留 Stella 索引的检索系统中，Constella Nano 与 Zero 各自采用什么结构或查表方式产生查询向量，应用能否逐请求在三者中选择？",
    "answer": "MPPI 可被解释为对平滑能量函数执行梯度上升。Constella Nano 使用更小的 transformer，Constella Zero 通过学习到的查找表产生稠密查询向量而不运行神经网络；应用可以为每个请求在三种编码器中选择，同时保留同一个索引。",
    "quote1": "MPPI can be interpreted as performing gradient ascent on a smoothed energy function",
    "quote2": "An application can choose among all three encoders for each request while keeping the same index."
  },
  {
    "pid": "AR495",
    "usable": true,
    "query": "在面向工具检索的扩充流程中，为嵌入检索器和重排器分别构建了多少条实例，并形成了哪两个专用模型；而代码生成中由对抗提示引发的 LLM 推理失败现象被称作什么？",
    "answer": "扩充语料为基于嵌入的检索器提供 5 万条实例，为重排器提供 20 万条实例；据此形成了稠密检索器 Tool-Embed 和基于 LLM 的重排器 Tool-Rank。代码生成中的这一现象被称为 Chain-of-Code Collapse。",
    "quote1": "producing large-scale corpora with 50k instances for embedding-based retrievers and 200k for rerankers",
    "quote2": "Chain-of-Code Collapse: Reasoning Failures in LLMs via Adversarial Prompting in Code Generation"
  },
  {
    "pid": "AR496",
    "usable": true,
    "query": "用于新闻生成的 ScoreRAG 框架包含哪些评分与摘要机制；而在多条件鲁棒性、单调相关排序和查询格式敏感性评估中，现有重排器随查询复杂度提高会出现什么严重问题？",
    "answer": "ScoreRAG 包含一致性—相关性评分和结构化摘要；评估发现重排器会随查询复杂度上升而出现严重的性能退化。",
    "quote1": "Consistency-Relevance Scoring and Structured Summarization for News Generation",
    "quote2": "rerankers suffering severe performance degradation as query complexity increases"
  },
  {
    "pid": "AR497",
    "usable": true,
    "query": "如果研究一边要桥接视觉与语言潜在空间以支持多模态理解，另一边要把对抗式策略优化用于离线偏好强化学习，那么对应的两项工作分别叫什么？",
    "answer": "前者是 AlignVLM: Bridging Vision and Language Latent Spaces for Multimodal Understanding，后者是 Adversarial Policy Optimization for Offline Preference-based Reinforcement Learning。",
    "quote1": "AlignVLM: Bridging Vision and Language Latent Spaces for Multimodal Understanding",
    "quote2": "Adversarial Policy Optimization for Offline Preference-based Reinforcement Learning"
  },
  {
    "pid": "AR498",
    "usable": true,
    "query": "利用问答来改进大语言模型摘要的 QA-prompting 采用什么机制；在编号 arXiv:2411.03888 的记录中，该工作最初何时提交、最后修订于何时且当前版本号是多少？",
    "answer": "QA-prompting 利用问答来改进大语言模型摘要。该记录显示初稿于 2024 年 11 月 6 日提交（v1），最后于 2025 年 2 月 17 日修订，当前版本为 v2。",
    "quote1": "QA-prompting: Improving Summarization with Large Language Models using Question-Answering",
    "quote2": "arXiv:2411.03888 (cs) [Submitted on 6 Nov 2024 (v1), last revised 17 Feb 2025 (this version, v2)]"
  },
  {
    "pid": "AR499",
    "usable": true,
    "query": "为缓解低资源语言平行数据不足和灾难性遗忘，TRANS-ZERO 只利用什么数据并借助模型的哪种能力；生物医学预测建模研究在考察知识图谱表示及其嵌入时，又模拟了哪类患者数据？",
    "answer": "TRANS-ZERO 是只利用单语数据和 LLM 内在多语言知识的自博弈框架；生物医学研究模拟了合成但逼真的患者数据。",
    "quote1": "TRANS-ZERO, a self-play framework that leverages only monolingual data and the intrinsic multilingual knowledge of LLM",
    "quote2": "We simulated synthetic but realistic data of patients"
  },
  {
    "pid": "AR500",
    "usable": true,
    "query": "以说话人感知对比学习推进多参与者对话系统的研究关注哪种学习方式；而稳健长度控制研究发现，在反向位置嵌入框架中把离散倒计时信号绑定到绝对剩余 token 数会导致什么局限？",
    "answer": "前者使用说话人感知对比学习来推进多参与者对话系统；后者发现与绝对剩余 token 数绑定的离散倒计时信号会导致不稳定。",
    "quote1": "Advancing Multi-Party Dialogue Systems with Speaker-ware Contrastive Learning",
    "quote2": "using a discrete countdown signal tied to the absolute remaining token count leads to instability"
  },
  {
    "pid": "AR501",
    "usable": true,
    "query": "多模态事实寻求问答基准如何实现视觉与语言模态的解耦评估，并借助什么标准提取困难子集；在语义链接常较弱的学生对话中，LC-RAG 又引入什么上下文来改进检索？",
    "answer": "VisualSimpleQA 支持对 LVLM 的视觉与语言模态进行解耦评估，并借助明确的难度标准指导标注和提取 VisualSimpleQA-hard 困难子集。LC-RAG 引入环境日志来为协作话语提供上下文，从而改进检索并优于仅依赖话语的基线。",
    "quote1": "it enables streamlined and decoupled evaluation of LVLMs in visual and linguistic modalities",
    "quote2": "LC-RAG, which enhances RAG retrieval by incorporating environment logs to contextualize collaborative discourse"
  },
  {
    "pid": "AR502",
    "usable": true,
    "query": "为评估大模型对详细指令的理解能力，MCBench 提供多少种评测指标和多少种基准变体，还给出什么参考代码；而将基于模型的强化学习用于分支定界规划以求解精确组合优化的工作题名是什么？",
    "answer": "MCBench 提供三种评测指标和三种基准变体，并给出可评估 LLM 输出准确性的并行参考代码。另一项工作的题名是 Planning in Branch-and-Bound: Model-Based Reinforcement Learning for Exact Combinatorial Optimization。",
    "quote1": "three evaluative metrics and three benchmark variants designed to measure the detailed instruction understanding capability of LLMs",
    "quote2": "Planning in Branch-and-Bound: Model-Based Reinforcement Learning for Exact Combinatorial Optimization"
  },
  {
    "pid": "AR503",
    "usable": true,
    "query": "用心理问卷评估大语言模型人格特质的研究关注什么；而面向叙事文本、以小语言模型为案例的计划引导摘要又探索什么？",
    "answer": "前者评估大语言模型中的人格特质，并从心理问卷中获得洞察；后者探索面向叙事文本的计划引导摘要，并以小语言模型为案例。",
    "quote1": "Evaluating Personality Traits in Large Language Models: Insights from Psychological Questionnaires",
    "quote2": "Exploration of Plan-Guided Summarization for Narrative Texts: the Case of Small Language Models"
  },
  {
    "pid": "AR504",
    "usable": false,
    "reason": "其中一段只残留“loyment in real-world applications.”，缺少可确定的主语和具体技术事实，无法据此形成必须同时依赖两段摘录的可核验问题。"
  }
]
