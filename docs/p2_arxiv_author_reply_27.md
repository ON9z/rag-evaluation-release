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
> ===== AR365 =====
> [文本1]
> Dense encoders and LLM-based rerankers struggle with long documents: single-vector representations dilute fine-grained relevance, while cross-encoders are often too expensive for practical reranking. We present an efficient long-document reranking framework based on block-level embeddings. Each document is segmented into short blocks and encoded into block embeddings that can be precomputed offline. Given a query, we encode it once and score each candidate document by aggregating top-k query-blo
> [文本2]
> methodology for leveraging fact-checking datasets to construct NATCONFQA, a new benchmark for realistic, conflict-aware MAQA, enriched with detailed conflict labels, for all answer pairs. We evaluate eight high-end LLMs on NATCONFQA, revealing their fragility in handling various types of conflicts and the flawed strategies they employ to resolve them.
> 
> ===== AR366 =====
> [文本1]
> s on non-stationary continuous control tasks, where the environment dynamics change at regular intervals, we demonstrate that EPPO outperforms state-of-the-art on-policy reinforcement learning variants in both task-specific and overall return.
> [文本2]
> How Accurate Are LLMs at Multi-Question Answering on Conversational Transcripts?
> 
> ===== AR367 =====
> [文本1]
> Extracting sentence embeddings from large language models (LLMs) is a practical direction, as it requires neither additional data nor fine-tuning. Previous studies usually focus on prompt engineering to guide LLMs to encode the core semantic information of the sentence into the embedding of the last token. However, the last token in these methods still encodes an excess of non-essential information, such as stop words, limiting its encoding capacity. To this end, we propose a Contrastive Prompti
> [文本2]
> m multilingual corpora. Notably, their presence does not strictly correlate with model size or vocabulary size. We further evaluate how sticky tokens affect downstream tasks like clustering and retrieval, observing significant performance drops of up to 50%. Through attention-layer analysis, we show that sticky tokens disproportionately dominate the model's internal representations, raising concerns about tokenization robustness. Our findings show the need for better tokenization strategies and
> 
> ===== AR368 =====
> [文本1]
> ical profiles, taking into account minimal data requirements, serving as a foundational step toward lexical alignment strategies in conversational agents.
> [文本2]
> Task decomposition is a fundamental mechanism in program synthesis, enabling complex problems to be broken down into manageable subtasks. ExeDec, a state-of-the-art program synthesis framework, employs this approach by combining a Subgoal Model for decomposition and a Synthesizer Model for program generation to facilitate compositional generalization. In this work, we develop REGISM, an adaptation of ExeDec that removes decomposition guidance and relies solely on iterative execution-driven synth
> 
> ===== AR369 =====
> [文本1]
> performs both non-location-aware RDF2Vec and GeoTransE.
> [文本2]
> Emerging techniques in computer science make it possible to "brain scan" large language models (LLMs), identify the plain-English concepts that guide their reasoning, and steer them while holding other factors constant. We show that this approach can map LLM-generated economic forecasts to concepts such as sentiment, technical analysis, and timing, and compute their relative importance without reducing performance. We also show that models can be steered to be more or less risk-averse, optimisti
> 
> ===== AR370 =====
> [文本1]
> n benchmark that allows for fair comparisons of these important abilities across languages. To maintain high quality, three distinct native-speaking annotators independently annotate each sample within all tasks after the data was machine-translated from English into 16 other languages. Additionally, we present a novel translation challenge stemming from dataset construction. Extensive experiments on BenchMAX reveal varying effectiveness of core capabilities across languages, highlighting perfor
> [文本2]
> Semi-gradient DICE for Offline Constrained Reinforcement Learning
> 
> ===== AR371 =====
> [文本1]
> This paper presents a novel hierarchical framework for portfolio optimization, integrating lightweight Large Language Models (LLMs) with Deep Reinforcement Learning (DRL) to combine sentiment signals from financial news with traditional market indicators. Our three-tier architecture employs base RL agents to process hybrid data, meta-agents to aggregate their decisions, and a super-agent to merge decisions based on market data and sentiment analysis. Evaluated on data from 2018 to 2024, after tr
> [文本2]
> systems, comprehensive evaluation becomes crucial. To this end, we propose FRAMES (Factuality, Retrieval, And reasoning MEasurement Set), a high-quality evaluation dataset designed to test LLMs' ability to provide factual responses, assess retrieval capabilities, and evaluate the reasoning required to generate final answers. While previous work has provided datasets and benchmarks to evaluate these abilities in isolation, FRAMES offers a unified framework that provides a clearer picture of LLM
> 
> ===== AR372 =====
> [文本1]
> niency, verbosity and world-knowledge reliance. Each candidate triple is evaluated with binary judgments of faithfulness, precision, and relevance, while comprehensiveness is assessed on a three-level ordinal scale (good, partial, bad) at the chunk level. Our findings suggest that, when equipped with explicit bias controls, LLM-as-Judge protocols provide a reliable and cost-efficient alternative to human annotation, while also enabling structured error analysis. Reflection-based extraction emerg
> [文本2]
> of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly improves reranking performance across different LLM backbones, increasing nDCG@10 from 32.0 to 39.7. Overall, these results highlight the value of information extraction for reranking in scientific retrieval.
> 
> ===== AR373 =====
> [文本1]
> Recommender systems (RS) research is dominated almost entirely by Business-to-Consumer (B2C) benchmarks, such as e-commerce and media streaming, partly because of the wide availability of public datasets in these domains. The Business-to-Business (B2B) domain remains comparatively unexplored, largely because inter-and intra-company transactional data are highly proprietary and no comparable public datasets exist. To support the development of RS tailored to the B2B setting, we introduce B2B-Part
> [文本2]
> oeconomic status, disability, and age. This study explores the presence of these biases within the responses given by the most recent LLMs, analyzing the impact on their fairness and reliability. We also investigate how known prompt engineering techniques can be exploited to effectively reveal hidden biases of LLMs, testing their adversarial robustness against jailbreak prompts specially crafted for bias elicitation. Extensive experiments are conducted using the most widespread LLMs at different
> 
> ===== AR374 =====
> [文本1]
> ers accordingly. Experiments demonstrate that models considering conditions before answering improve answer accuracy by 11.75%, with an additional 7.15% gain when conditions are explicitly provided. These results highlight that apparent hallucinations may stem from inherent query ambiguity rather than model failure, and demonstrate the effectiveness of condition reasoning in QA, providing researchers with tools for rigorous evaluation.
> [文本2]
> OpenEthics: A Comprehensive Ethical Evaluation of Open-Source Generative Large Language Models
> 
> ===== AR375 =====
> [文本1]
> ctional correctness before shifting its focus to gas optimization. Our empirical results show the RL agent learns to generate contracts with significant gas savings, achieving cost reductions of up to 35.59% on unseen test data compared to unoptimized baselines. This work presents a viable methodology for the automated synthesis of reliable and economically sustainable smart contracts, bridging the gap between high-level financial agreements and efficient on-chain execution.
> [文本2]
> entrate disproportionately in the latter parts of the generated long response. To understand this bias, we explore potential contributing factors related to the dynamics of attention and decoding over long sequences. Furthermore, we investigate methods to mitigate this positional hallucination, aiming to improve faithfulness specifically in the concluding segments of long outputs.
> 
> ===== AR376 =====
> [文本1]
> tem and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components
> [文本2]
> 3-5 runs dramatically improve consistency. We also find that aggregation may come with an additional benefit of improved accuracy for sentiment analysis when using newer models. Simulation analysis reveals that despite measurable inconsistency in LLM outputs, downstream statistical inferences remain remarkably robust. These findings address concerns about what we term "G-hacking," the selective reporting of favorable outcomes from multiple generative AI runs, by demonstrating that such risks ar
> 
> ===== AR377 =====
> [文本1]
> faithfulness and human alignment. Steering tasks boost sentiment shift by 0.252 versus 0.131 for random edits and lower attack success rates from 0.463 to 0.242, outperforming attribution and paraphrasing baselines. While prompt engineering and self-explaining methods sometimes yield safer responses, ConceptX offers a transparent and faithful alternative for improving LLM safety and alignment, demonstrating the practical value of attribution-based explainability in guiding LLM behavior.
> [文本2]
> We introduce a reinforcement learning (RL) based adaptive optimization algorithm for aerodynamic shape optimization focused on dimensionality reduction. The form in which RL is applied here is that of a surrogate-based, actor-critic policy evaluation MCMC approach allowing for temporal 'freezing' of some of the parameters to be optimized. The goals are to minimize computational effort, and to use the observed optimization results for interpretation of the discovered extrema in terms of their rol
> 
> ===== AR378 =====
> [文本1]
> ncy compared to the state-of-the-art baselines.
> [文本2]
> converted N-CoT auxiliary reward is designed to alleviate the sparse rewards in P-CoT optimization. Extensive experiments demonstrate that Parrot significantly enhances both the performance of N-CoT and P-CoT, especially on N-CoT. Using Parrot SFT, the N-CoT performance of LLaMA2 and CodeLLaMA achieve gains of +21.87 and +21.48 on MathQA over the RL baseline, which is resource-intensive.

---

## 顾问答复

[
  {
    "pid": "AR365",
    "usable": false,
    "reason": "长文档块嵌入重排与NATCONFQA冲突感知问答基准之间没有自然共同对象或依赖关系，无法写成必须综合两边具体事实的问题。"
  },
  {
    "pid": "AR366",
    "usable": false,
    "reason": "非平稳连续控制任务中的EPPO与关于LLM多问答准确性的标题互不相关，无法自然构成一个需要双方事实的问题。"
  },
  {
    "pid": "AR367",
    "usable": true,
    "query": "研究句子嵌入和词元级表示时，需要同时关注语义承载与表示稳健性：为什么依靠大语言模型最后一个词元的嵌入会被停用词等非关键内容限制编码容量？当多语言语料中的黏性词元过度支配模型内部表示时，聚类和检索最多会下降多少，又说明分词策略需要怎样改进？",
    "answer": "最后一个词元仍会编码停用词等额外且非必要的信息，从而限制其承载整句核心语义的容量；黏性词元则会不成比例地支配模型内部表示，其出现并不严格对应模型或词表规模，并可使聚类、检索等下游性能最多下降50%，因此需要更稳健、更好的分词策略。",
    "quote1": "encodes an excess of non-essential information, such as stop words, limiting its encoding capacity.",
    "quote2": "sticky tokens disproportionately dominate the model's internal representations, raising concerns about tokenization robustness."
  },
  {
    "pid": "AR368",
    "usable": false,
    "reason": "对话代理中的词汇对齐片段与ExeDec、REGISM的程序合成机制没有自然联系，不能合并成可核验的单一问题。"
  },
  {
    "pid": "AR369",
    "usable": false,
    "reason": "RDF2Vec与GeoTransE的性能比较片段和LLM经济预测中的概念映射、风险偏好操纵互不相关。"
  },
  {
    "pid": "AR370",
    "usable": false,
    "reason": "多语言BenchMAX的标注与构建挑战同离线约束强化学习的Semi-gradient DICE没有共同任务或结论可结合。"
  },
  {
    "pid": "AR371",
    "usable": false,
    "reason": "LLM与深度强化学习结合的分层投资组合优化同FRAMES对事实性、检索和推理的统一评测没有自然依赖关系。"
  },
  {
    "pid": "AR372",
    "usable": false,
    "reason": "候选三元组的LLM裁判评估与科学检索中的CoRank重排提升属于不同任务，无法自然组成一个必须同时依靠双方事实的问题。"
  },
  {
    "pid": "AR373",
    "usable": false,
    "reason": "B2B推荐系统基准的需求与LLM社会经济偏见、越狱提示鲁棒性之间没有自然共同问题。"
  },
  {
    "pid": "AR374",
    "usable": false,
    "reason": "条件推理提升问答准确率、缓解查询歧义的结论与OpenEthics伦理评估标题没有可直接结合的关系。"
  },
  {
    "pid": "AR375",
    "usable": false,
    "reason": "强化学习优化智能合约gas成本同长回复末尾的位置性幻觉及缓解方法互不相关。"
  },
  {
    "pid": "AR376",
    "usable": false,
    "reason": "教师排序蒸馏与学生模型特征选择同多次生成结果聚合、G-hacking风险属于不同研究问题，无法自然合并。"
  },
  {
    "pid": "AR377",
    "usable": false,
    "reason": "ConceptX对LLM安全与对齐的引导实验同气动外形优化的强化学习降维算法没有共同对象或依赖关系。"
  },
  {
    "pid": "AR378",
    "usable": false,
    "reason": "一边仅有无法确定主体的性能比较残句，另一边是Parrot的N-CoT与P-CoT奖励设计，无法形成语义完整且可核验的问题。"
  }
]
