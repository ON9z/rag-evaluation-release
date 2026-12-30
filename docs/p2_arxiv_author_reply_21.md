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
> ===== AR281 =====
> [文本1]
> c programming. While CoT is essential for solving these problems, we find that preserving only tokens that store intermediate results would achieve comparable performance. Furthermore, we observe that storing intermediate results in an alternative latent form will not affect model performance. We also randomly intervene some values in CoT, and notice that subsequent CoT tokens and the final answer would change correspondingly. These findings suggest that CoT tokens may function like variables in
> [文本2]
> inement. We evaluate 10 different judge models (7B-70B parameters) for 8 different base generator models (6.7B-72B parameters). Our benchmark shows that while judges are competitive with outcome reward models in reranking, they are consistently worse than process reward models in beam search procedures. Furthermore, though unique to LLM-judges, their natural language critiques are currently ineffective in guiding the generator towards better responses.
> 
> ===== AR282 =====
> [文本1]
> n entity-aware retrieval.
> [文本2]
> ns for both policymakers and firms.
> 
> ===== AR283 =====
> [文本1]
> ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation
> [文本2]
> o address this specific limitation and provide a case study. Through strategic prompt engineering that incorporates explicit importance weighting mechanisms, we enhance using LLM-as-a-Judge ability to prioritize relevant information effectively, as demonstrated by an average improvement of 6% in the Human Alignment Rate (HAR) metric.
> 
> ===== AR284 =====
> [文本1]
> HARLF: Hierarchical Reinforcement Learning and Lightweight LLM-Driven Sentiment Integration for Financial Portfolio Optimization
> [文本2]
> presence of each token in the output separately, rather than the underlying semantics of the entire LLM response. We introduce ConceptX, a model-agnostic, concept-level explainability method that identifies the concepts, i.e., semantically rich tokens in the prompt, and assigns them importance based on the outputs' semantic similarity. Unlike current token-level methods, ConceptX also offers to preserve context integrity through in-place token replacements and supports flexible explanation goal
> 
> ===== AR285 =====
> [文本1]
> nd exceeded the fraction of visits retained in every case. Median fractions relative to exhaustive search were 15.85% for visits, 34.36% for the bound and 81.90% and 92.20% for observed peaks under random placement and balanced clustering, respectively. Both peaks strictly exceeded the bound in all 45 cases where every query skipped at least one block. At equal total visits, clustering retained more reference identifiers in every case and left a higher peak in 61. Workload concentration does not
> [文本2]
> that are more grammatical and cohesive. Experiments with adaptive teacher decoding strategies show limited additional gains. ContingentChat demonstrates the benefits of targeted post-training for dialogue quality and indicates that contingency remains a challenging goal for BabyLMs.
> 
> ===== AR286 =====
> [文本1]
> Motivated by empirical observations of prolonged plateaus and stage-wise progression during training, we investigate the loss landscape of transformer models trained on in-context next-token prediction tasks. In particular, we focus on learning in-context $n$-gram language models under cross-entropy loss, and establish a sufficient condition for parameter configurations to be stationary points. We then construct a set of parameter configurations for a simplified transformer model that represent
> [文本2]
> Multimodal Large Language Models (MLLMs) have shown strong performance in document image tasks, especially Optical Character Recognition (OCR). However, they struggle with Document Image Machine Translation (DIMT), which requires handling both cross-modal and cross-lingual challenges. Previous efforts to enhance DIMT capability through Supervised Fine-Tuning (SFT) on the DIMT dataset often result in the forgetting of the model's existing monolingual abilities, such as OCR. To address these chall
> 
> ===== AR287 =====
> [文本1]
> Conversational agents built on large language models (LLMs) are becoming increasingly prevalent, yet most systems are designed for one-on-one, turn-based exchanges rather than natural, asynchronous group chats. As AI assistants become widespread throughout digital platforms, from virtual assistants to customer service, developing natural and humanlike interaction patterns seems crucial for maintaining user trust and engagement. We present the Humanlike Multi-user Agent (HUMA), an LLM-based facil
> [文本2]
> se abilities in isolation, FRAMES offers a unified framework that provides a clearer picture of LLM performance in end-to-end RAG scenarios. Our dataset comprises challenging multi-hop questions that require the integration of information from multiple sources. We present baseline results demonstrating that even state-of-the-art LLMs struggle with this task, achieving 0.40 accuracy with no retrieval. The accuracy is significantly improved with our proposed multi-step retrieval pipeline, achievin
> 
> ===== AR288 =====
> [文本1]
> Can We Reliably Predict the Fed's Next Move? A Multi-Modal Approach to U.S. Monetary Policy Forecasting
> [文本2]
> Question answering on the hybrid context of tables and text (TATQA) is a critical task, with broad applications in data-intensive domains. However, existing TATQA datasets are limited to English, leading to several drawbacks: (i) They overlook the challenges of multilingual TAT-QA and cannot assess model performance in the multilingual setting. (ii) They do not reflect real-world scenarios where tables and texts frequently appear in non-English languages. To address the limitations, we propose t
> 
> ===== AR289 =====
> [文本1]
> mplementation details and experimental results will be provided in future versions.
> [文本2]
> g negative transfer. We construct two types of conservative estimations, rigorously characterize their effectiveness, and develop efficient distributed algorithms with convergence guarantees. Our framework provides a theoretically sound and practically robust solution for transfer learning in reinforcement learning.
> 
> ===== AR290 =====
> [文本1]
> ring speakers within the same conversation, the model captures differences in speaking styles and thematic transitions. To the best of our knowledge, this is the first approach to apply contrastive learning in multi-party dialogue generation. Experimental results show that CMR significantly outperforms state-of-the-art models in multi-party dialogue response tasks.
> [文本2]
> namically refines the reward model's prompt throughout training. In MPO, the meta-reward model monitors the evolving training context and continuously adjusts the reward model's prompt to maintain high alignment, providing an adaptive reward signal that resists exploitation by the policy. This meta-learning approach promotes a more stable policy optimization, and greatly reduces the need for manual reward prompt design. It yields performance on par with or better than models guided by extensivel
> 
> ===== AR291 =====
> [文本1]
> # Title:Beyond Averages: Learning with Annotator Disagreement in STS
> By leveraging the disaggregated SemEval-2015 dataset (Soft-STS-15), this paper proposes and compares two disagreement-aware strategies that treat STS as an ordinal distribution prediction problem: a lightweight truncated Gaussian head for standard regression models, and a cross-encoder trained with a distance-aware objective, refined with temperature scaling. Results show improved performance in distance-based metrics, with the
> [文本2]
> Constella: Reducing the Cost of Dense Retrieval on a Frozen Index
> 
> ===== AR292 =====
> [文本1]
> TANQ: An open domain dataset of table answered questions
> [文本2]
> diagnostic metric, the Position Sensitivity Index (PSI), for quantifying position bias from a worst-case perspective. We conduct a comprehensive evaluation across the full retrieval pipeline, including BM25, dense embedding models, ColBERT-style late-interaction models, and full-interaction reranker models. Our experiments show that when relevant information appears later in the passage, dense embedding models and ColBERT-style models suffer significant performance degradation (an average drop o
> 
> ===== AR293 =====
> [文本1]
> int types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on model behavior than system/user roles, suggesting that pretraining-derived social structures function as latent behavioral priors with potentially greater impact than post-training guardrails.
> [文本2]
> Modern language models paradoxically combine unprecedented capability with persistent vulnerability in that they can draft poetry yet cannot reliably refuse harmful requests. We reveal this fragility stems not from inadequate training, but from a fundamental architectural limitation: transformers process all tokens as equals. Transformers operate as computational democracies, granting equal voice to all tokens. This is a design tragically unsuited for AGI, where we cannot risk adversarial "candi
> 
> ===== AR294 =====
> [文本1]
> s to queries of analytical nature. The challenge is to provide humans with convenient access with small footprint, so that all personal data stays on the user devices. We present ReQAP, a novel method that creates an executable operator tree for a given question, via recursive decomposition. Operators are designed to enable seamless integration of structured and unstructured sources, and the execution of the operator tree yields a traceable answer. We further release the PerQA benchmark, with pe
> [文本2]
> form similarity-guided contrastive learning, effectively addressing the false negative separation issue. Experimental results demonstrate that the proposed \textbf{AECL} outperforms state-of-the-art methods. If the paper is accepted, we will open-source the code.

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "只保留存储中间结果的 token 是否能取得接近的表现？在 LLM 评判模型评测中，它们在重排序任务上与结果奖励模型相比如何？",
    "answer": "能取得相近表现；评判模型在重排序中与结果奖励模型具有竞争力。",
    "quote1": "preserving only tokens that store intermediate results would achieve comparable performance.",
    "quote2": "judges are competitive with outcome reward models in reranking"
  },
  {
    "pid": "B002",
    "usable": false,
    "reason": "现有内容只是不完整片段，仅有实体感知检索和面向政策制定者与企业等零散信息，无法构成同时依赖两边具体事实的可核验问题。"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "ClueAnchor 面向检索增强生成关注的是哪类知识推理探索与优化？通过加入显式重要性权重的提示工程来增强 LLM 作为判别者优先处理相关信息的能力后，HAR 平均提升多少？",
    "answer": "关注线索锚定的知识推理探索与优化；HAR 平均提升 6%。",
    "quote1": "ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation",
    "quote2": "an average improvement of 6% in the Human Alignment Rate (HAR) metric."
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "HARLF 把分层强化学习与什么样的情感整合方法结合，用于哪类组合优化？ConceptX 又会怎样处理提示中的语义丰富 token，并依据什么给它们分配重要性？",
    "answer": "HARLF 结合轻量级、由 LLM 驱动的情感整合方法，用于金融投资组合优化；ConceptX 识别提示中作为概念的语义丰富 token，并依据输出的语义相似度为其分配重要性。",
    "quote1": "Hierarchical Reinforcement Learning and Lightweight LLM-Driven Sentiment Integration for Financial Portfolio Optimization",
    "quote2": "semantically rich tokens in the prompt, and assigns them importance based on the outputs' semantic similarity."
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "相对穷举搜索，访问量、界和观测峰的中位保留比例分别是多少（观测峰需区分随机放置与均衡聚类）？ContingentChat 显示出有针对性的后训练对对话质量有哪些益处，并指出什么目标对 BabyLMs 仍具挑战？",
    "answer": "访问量为 15.85%，界为 34.36%；观测峰在随机放置下为 81.90%，在均衡聚类下为 92.20%。ContingentChat 显示有针对性的后训练有益于对话质量，并指出 contingency 对 BabyLMs 仍是艰难目标。",
    "quote1": "15.85% for visits, 34.36% for the bound and 81.90% and 92.20% for observed peaks",
    "quote2": "ContingentChat demonstrates the benefits of targeted post-training for dialogue quality"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "为研究 in-context 下一词预测任务中 transformer 的损失景观，工作聚焦哪类 n-gram 语言模型、又在什么损失下建立参数配置成为平稳点的何种条件？MLLM 虽在文档图像 OCR 等任务表现较强，但通过 DIMT 数据集监督微调来提升文档图像机器翻译时，常会造成哪种既有单语能力被遗忘？",
    "answer": "聚焦 cross-entropy 损失下的 in-context n-gram 语言模型，并建立参数配置成为平稳点的充分条件；在 DIMT 数据集上做 SFT 常导致模型既有单语能力（如 OCR）被遗忘。",
    "quote1": "establish a sufficient condition for parameter configurations to be stationary points.",
    "quote2": "often result in the forgetting of the model's existing monolingual abilities, such as OCR."
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "现有基于 LLM 的对话代理主要面向什么样的交互形式，HUMA 希望支持哪种更自然、异步的交流？FRAMES 使用哪类多跳问题来考察端到端 RAG，LLM 在无检索时准确率是多少，加入多步检索流程后又有何变化？",
    "answer": "现有系统主要面向一对一、轮流式交流，HUMA 希望支持自然、异步的群聊；FRAMES 使用需整合多来源信息的挑战性多跳问题，无检索时准确率为 0.40，多步检索流程会显著提高准确率。",
    "quote1": "most systems are designed for one-on-one, turn-based exchanges rather than natural, asynchronous group chats.",
    "quote2": "even state-of-the-art LLMs struggle with this task, achieving 0.40 accuracy with no retrieval."
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "这篇关于可靠预测美联储下一步行动的研究，采用多模态方法面向哪国的货币政策预测？现有多语言表文混合问答数据集只限英语，会忽略什么评估挑战、无法在什么设置下评估模型，并且不能反映怎样的现实场景？",
    "answer": "面向美国货币政策预测；只限英语会忽略多语言 TAT-QA 的挑战、无法评估多语言设置下的模型表现，并且不能反映表格和文本经常以非英语出现的现实场景。",
    "quote1": "Can We Reliably Predict the Fed's Next Move? A Multi-Modal Approach to U.S. Monetary Policy Forecasting",
    "quote2": "They overlook the challenges of multilingual TAT-QA and cannot assess model performance in the multilingual setting."
  },
  {
    "pid": "B009",
    "usable": true,
    "query": "某研究把实现细节和实验结果留到未来版本再提供；它为强化学习中的迁移学习构建了多少类保守估计，对这些估计的有效性做了怎样的刻画，并开发了具有什么保证的分布式算法？",
    "answer": "实现细节和实验结果将在未来版本提供；该工作构建两类保守估计，严格刻画其有效性，并开发具有收敛保证的高效分布式算法。",
    "quote1": "mplementation details and experimental results will be provided in future versions.",
    "quote2": "We construct two types of conservative estimations, rigorously characterize their effectiveness"
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "CMR 如何捕捉同一对话内说话者之间的差异，它是首次将什么学习用于哪类对话生成，实验结果怎样？MPO 的元奖励模型会怎样动态调整奖励模型提示，从而提供何种能抵抗策略利用的信号？",
    "answer": "CMR 捕捉说话风格和主题转换的差异，是首次将对比学习用于多方对话生成的方法，实验结果显示其显著优于现有最先进模型；MPO 的元奖励模型持续监控训练上下文并调整奖励模型提示以保持高度一致，提供可抵抗策略利用的自适应奖励信号，促进更稳定的策略优化并减少人工提示设计。",
    "quote1": "the model captures differences in speaking styles and thematic transitions.",
    "quote2": "continuously adjusts the reward model's prompt to maintain high alignment"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "面对 STS 中标注者分歧，研究采用哪个数据集，并提出哪两种把任务视为有序分布预测的策略？Constella 则希望在何种索引上降低哪类检索的成本？",
    "answer": "采用去聚合的 SemEval-2015 数据集 Soft-STS-15，提出用于标准回归模型的轻量截断高斯头，以及用距离感知目标训练并以温度缩放精炼的交叉编码器；Constella 旨在降低冻结索引上稠密检索的成本。",
    "quote1": "a lightweight truncated Gaussian head for standard regression models, and a cross-encoder trained with a distance-aware objective",
    "quote2": "Constella: Reducing the Cost of Dense Retrieval on a Frozen Index"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "TANQ 是哪种开放域数据集？用于从最坏情形角度量化位置偏差的 PSI 属于什么类型的指标，而当相关信息出现在段落较后位置时，哪些检索模型会显著掉性能？",
    "answer": "TANQ 是开放式域的表格问答数据集；PSI 是诊断指标，用于从最坏情形角度量化位置偏差；相关信息靠后时，稠密嵌入模型和 ColBERT 风格模型会出现显著性能下降。",
    "quote1": "TANQ: An open domain dataset of table answered questions",
    "quote2": "for quantifying position bias from a worst-case perspective"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "权威、专业能力和共识等社会层级框架对模型行为的影响，相比系统/用户角色更强还是更弱，这提示预训练形成的社会结构可能起什么作用？现代语言模型能写诗却难以稳定拒绝有害请求，其脆弱性又被归因于 transformer 的哪项架构特点？",
    "answer": "影响更强；这提示预训练形成的社会结构可能作为潜在行为先验，其影响甚至可能超过后训练护栏。其脆弱性并非源于训练不足，而源于 transformer 将所有 token 视为平等，像计算民主一样赋予所有 token 同等发言权。",
    "quote1": "show stronger influence on model behavior than system/user roles",
    "quote2": "Transformers operate as computational democracies, granting equal voice to all tokens."
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "为满足个人数据留在用户设备上、占用小的需求，ReQAP 如何为分析型问题构造可执行结构，并使结果具备什么性质？AECL 又借助哪类对比学习来处理假阴性分离问题，实验表现如何？",
    "answer": "ReQAP 通过递归分解创建可执行算子树，运算符可整合结构化与非结构化来源，执行后得到可追溯答案；AECL 采用相似度引导的对比学习，有效处理假阴性分离问题，并优于当前最先进方法。",
    "quote1": "ReQAP, a novel method that creates an executable operator tree for a given question, via recursive decomposition.",
    "quote2": "similarity-guided contrastive learning, effectively addressing the false negative separation issue."
  }
]
