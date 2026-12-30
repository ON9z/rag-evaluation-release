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
> ===== AR267 =====
> [文本1]
> BanglaForge: LLM Collaboration with Self-Refinement for Bangla Code Generation
> [文本2]
> mple hidden activations that vary along personality traits in known, quantifiable ways. Using linear regression, we learn a set of per-layer directions in activation space, and test their effectiveness for probing and steering model behavior. Our results suggest that linear directions aligned with trait-scores are effective probes for personality detection, while their steering capabilities strongly depend on context, producing reliable effects in forced-choice tasks but limited influence in ope
> 
> ===== AR268 =====
> [文本1]
> of embeddings provides greater interpretability in lexical modeling, facilitating enhanced generalization capabilities across diverse text processing tasks.
> [文本2]
> s in natural language processing seeking an overview of the field and promising research directions, and senior researchers who need a recent overview of the main tasks, evaluation, challenges, and mitigation strategies.
> 
> ===== AR269 =====
> [文本1]
> cts have precise, theory-driven definitions that may not be well represented in pre-training data. We present an empirical framework for optimizing LLM performance for identifying constructs in texts via prompt engineering. We experimentally evaluate five prompting strategies --codebook-guided empirical prompt selection, automatic prompt engineering, persona prompting, chain-of-thought reasoning, and explanatory prompting - with zero-shot and few-shot classification. We find that persona, chain-
> [文本2]
> Shedding Light in Task Decomposition in Program Synthesis: The Driving Force of the Synthesizer Model
> 
> ===== AR270 =====
> [文本1]
> GPT-refined assessments contribute to the models' prediction and show that the effect of essential words is highly context-dependent. Moreover, we find that ChatGPT's analysis of borrower delinquency contributes the most to improving predictive accuracy. We also evaluate the business impact of the models based on human-written and ChatGPT-refined texts, and find that, in most cases, the latter yields higher profitability than the former. This study provides valuable insights into the transformat
> [文本2]
> Large reasoning models (LRMs) have achieved impressive performance in complex tasks, often outperforming conventional large language models (LLMs). However, the prevalent issue of overthinking severely limits their computational efficiency. Overthinking occurs when models generate excessive and redundant tokens that contribute little to accurate outcomes, especially in simple tasks, resulting in a significant waste of computational resources. To systematically investigate this issue, we introduc
> 
> ===== AR271 =====
> [文本1]
> low-horizon tabular MDPs): exploration is not a significant barrier to replicable learning! Our main result is a replicable RL algorithm on $\tilde{O}(S^2A)$ samples, bridging the gap between the generative and episodic settings. We complement this with a matching $\tilde{\Omega}(S^2A)$ lower bound in the generative setting (under the common parallel sampling assumption) and an unconditional lower bound in the episodic setting of $\tilde{\Omega}(S^2)$ showcasing the near-optimality of our algori
> [文本2]
> Charting the Design Space of Neural Graph Representations for Subgraph Matching
> 
> ===== AR272 =====
> [文本1]
> The Price of a Second Thought: On the Evaluation of Reasoning Efficiency in Large Language Models
> [文本2]
> provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning.
> 
> ===== AR273 =====
> [文本1]
> B Instruct and Mistral 7B v0.2 Instruct and show that activation-space interventions achieve competitive, if not superior, performance compared to traditional CoT prompting across multiple reasoning benchmarks, including GSM8k, MMLU, AGI Eval, and ARC AI2. These findings suggest that neural network activations can encode reasoning patterns, offering a new application of activation space manipulation as a tool for tuning model behavior.
> [文本2]
> s of the input embedding and hidden state vectors. To validate this theoretical analysis, we conduct experiments on three mainstream datasets and four mainstream models. The experimental results align with our theoretical analysis, empirically demonstrating the correctness of our findings.
> 
> ===== AR274 =====
> [文本1]
> tions regardless of the reasoning effort allowed, with performance significantly degrading as story length increases. Finally, we show that LLM-based story summarization and story generation are prone to introducing plot holes, with more than 50% and 100% increases in plot hole detection rates with respect to human-written originals.
> [文本2]
> ropose Conditional Ambiguous Question-Answering (CondAmbigQA), a benchmark comprising 2,000 ambiguous queries and condition-aware evaluation metrics. Our study pioneers "conditions" as explicit contextual constraints that resolve ambiguities in QA tasks through retrieval-based annotation, where retrieved Wikipedia fragments help identify possible interpretations for a given query and annotate answers accordingly. Experiments demonstrate that models considering conditions before answering improve
> 
> ===== AR275 =====
> [文本1]
> Extending Multilingual Machine Translation through Imitation Learning
> [文本2]
> d effective fine-tuning approach that features the first-of-its-kind RAG training dataset constructed to mimic real-world imperfections. Experimental results show that Finetune-RAG improves factual accuracy by 21.2% over the base model. We also propose Bench-RAG, an LLM-as-a-judge evaluation pipeline that stress tests models under realistic imperfect retrieval scenarios. Our codebase and dataset are fully open sourced for community use.
> 
> ===== AR276 =====
> [文本1]
> nal context. We conduct extensive experiments and benchmark a range of both proprietary and public models on this challenging task. Our findings highlight that while strong proprietary LLMs like GPT-4o achieve the best overall performance, fine-tuned public LLMs with up to 8 billion parameters can surpass GPT-4o in accuracy, which demonstrates their potential for transparent and cost-effective deployment in real-world applications.
> [文本2]
> Personalizing Student-Agent Interactions Using Log-Contextualized Retrieval Augmented Generation (RAG)
> 
> ===== AR277 =====
> [文本1]
> Resource-Efficient Adaptation of Large Language Models for Text Embeddings via Prompt Engineering and Contrastive Fine-tuning
> [文本2]
> Negation is a fundamental aspect of human communication, yet it remains a challenge for Language Models (LMs) in Information Retrieval (IR). Despite the heavy reliance of modern neural IR systems on LMs, little attention has been given to their handling of negation. In this study, we reproduce and extend the findings of NevIR, a benchmark study that revealed most IR models perform at or below the level of random ranking when dealing with negation. We replicate NevIR's original experiments and ev
> 
> ===== AR278 =====
> [文本1]
> Text summarization plays a crucial role in natural language processing by condensing large volumes of text into concise and coherent summaries. As digital content continues to grow rapidly and the demand for effective information retrieval increases, text summarization has become a focal point of research in recent years. This study offers a thorough evaluation of four leading pre-trained and open-source large language models: BART, FLAN-T5, LLaMA-3-8B, and Gemma-7B, across five diverse datasets
> [文本2]
> odels to match the performance of models with significantly larger representations, while being up to 14x faster and requiring 54x less memory. Our findings show that GQR effectively pushes the Pareto frontier for performance and efficiency in multimodal retrieval. We release our code at this https URL
> 
> ===== AR279 =====
> [文本1]
> k (UMNN), which can learn arbitrary monotonic functions with great modeling power. This approach significantly relaxes the constraints on the calibrator, improving its flexibility and expressiveness while avoiding excessively distorting the original predictions by requiring monotonicity. Furthermore, to optimize this highly flexible network for calibration, we introduce a novel additional loss function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a necessary condition for achie
> [文本2]
> ntage calculation$\unicode{x2013}$by modeling the epistemic and aleatoric uncertainty contributions to the approximation's total variance. We achieve this by using an evidential neural network, which serves as a regularizer to prevent overfitting. The resulting probabilistic interpretation of the advantage function enables optimistic exploration, thus maintaining the plasticity. Through experiments on non-stationary continuous control tasks, where the environment dynamics change at regular inter
> 
> ===== AR280 =====
> [文本1]
> at model accuracy across turns can be effectively modeled using Markov chains, enabling the prediction of accuracy probabilities over time. This allows for estimation of the model's stationary (long-run) accuracy, which we find to be on average approximately 8% lower than its first-turn accuracy for Gemini 1.5 Flash. Our results from a model's hidden states also reveal evidence that linear probes can help predict future answer changes. Together, these results establish stationary accuracy as a p
> [文本2]
> Dense retrievers and rerankers are central to retrieval-augmented generation (RAG) pipelines, where accurately retrieving factual information is crucial for maintaining system trustworthiness and defending against RAG poisoning. However, little is known about how much factual competence these components inherit or lose from the large language models (LLMs) they are based on. We pair 12 publicly released embedding checkpoints with their original base LLMs and evaluate both sets on a factuality be

---

## 顾问答复

[
  {
    "pid": "AR267",
    "usable": true,
    "query": "一项名为 BanglaForge 的工作把大模型协作与自我精炼用于哪类代码生成；另一项研究用线性回归学习激活空间中的逐层方向后，这些方向用于人格检测与行为引导时分别呈现出什么特点？",
    "answer": "BanglaForge 面向孟加拉语代码生成；用线性回归得到的逐层方向可作为人格检测的有效探针，而引导能力高度依赖情境，在强制选择任务中能产生可靠效果。",
    "quote1": "BanglaForge: LLM Collaboration with Self-Refinement",
    "quote2": "their steering capabilities strongly depend on context"
  },
  {
    "pid": "AR268",
    "usable": true,
    "query": "对于需要近年主要任务、评估、挑战与缓解策略概览的资深研究者，若还要概括嵌入在词汇建模可解释性和跨多种文本处理任务泛化上的优势，应把握哪两方面要点？",
    "answer": "面向这类资深研究者，概览应覆盖近期的主要任务、评估、挑战与缓解策略；嵌入方面则可概括为提升词汇建模的可解释性，并促进跨多种文本处理任务的泛化。",
    "quote1": "embeddings provides greater interpretability in lexical modeling",
    "quote2": "senior researchers who need a recent overview of the main tasks"
  },
  {
    "pid": "AR269",
    "usable": true,
    "query": "一项针对文本中构念识别的实证框架比较了哪五种提示策略；另一项关于程序合成的研究又把任务分解的驱动力量归于什么模型？",
    "answer": "比较的五种提示策略是 codebook-guided empirical prompt selection、automatic prompt engineering、persona prompting、chain-of-thought reasoning 和 explanatory prompting，并覆盖零样本与少样本分类；程序合成中任务分解的驱动力量是 Synthesizer 模型。",
    "quote1": "codebook-guided empirical prompt selection, automatic prompt engineering, persona prompting",
    "quote2": "Shedding Light in Task Decomposition in Program Synthesis: The Driving Force of the Synthesizer Model"
  },
  {
    "pid": "AR270",
    "usable": true,
    "query": "在借款人违约预测中，哪类 ChatGPT 分析对提升准确率贡献最大，基于经其精炼文本的模型通常在盈利性上表现如何；大型推理模型的过度思考又会生成怎样的低效 token，且在哪些任务中尤其突出？",
    "answer": "ChatGPT 对借款人违约情况的分析对预测准确率提升最大；在多数情况下，使用 ChatGPT 精炼文本的模型比使用人工撰写文本的模型盈利性更高。大型推理模型的过度思考会生成大量多余、冗余且对准确结果贡献很小的 token，这种情况在简单任务中尤其明显，并造成算力浪费。",
    "quote1": "ChatGPT's analysis of borrower delinquency contributes the most to improving predictive accuracy",
    "quote2": "generate excessive and redundant tokens that contribute little to accurate outcomes, especially in simple tasks"
  },
  {
    "pid": "AR271",
    "usable": true,
    "query": "在低时域表格 MDP 中，探索是否构成可复现学习的主要障碍，主结果对样本量和生成式/回合式设置给出了怎样的结论；另一项工作围绕子图匹配要梳理哪类表示的设计空间？",
    "answer": "对低时域表格 MDP，探索不是可复现学习的显著障碍；主结果是样本复杂度为 Õ(S²A) 的可复现强化学习算法，连接生成式与回合式设置，并给出匹配下界说明其近最优。另一项工作梳理的是用于子图匹配的神经图表示设计空间。",
    "quote1": "exploration is not a significant barrier to replicable learning",
    "quote2": "Charting the Design Space of Neural Graph Representations for Subgraph Matching"
  },
  {
    "pid": "AR272",
    "usable": true,
    "query": "以“第二次思考的代价”为题的工作关注大语言模型哪方面的评估；另一项围绕有效多跳问题与 RQA 错误的研究，打算通过识别怎样的问答类型来提出哪些方面的改进？",
    "answer": "该标题指向大语言模型的推理效率评估；另一项研究通过找出会导致 RQA 错误的问答类型，为改进 LLM 推理提出建议，其内容还涉及提供有效的多跳问题。",
    "quote1": "The Price of a Second Thought: On the Evaluation of Reasoning Efficiency in Large Language Models",
    "quote2": "By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning"
  },
  {
    "pid": "AR273",
    "usable": true,
    "query": "一项工作分析了输入嵌入与隐藏状态向量，并在三个数据集和四个模型上验证其理论结论；另一项工作发现激活空间干预相较传统 CoT 提示在哪些推理基准上有竞争力甚至更优，并由此提出激活可充当什么工具？",
    "answer": "对输入嵌入和隐藏状态向量的分析在三个主流数据集和四个主流模型上得到验证；激活空间干预在 GSM8k、MMLU、AGI Eval 和 ARC AI2 等推理基准上可达与 CoT 相当甚至更优的表现，并提示神经激活可编码推理模式，激活空间操纵可作为调节模型行为的工具。",
    "quote1": "activation-space interventions achieve competitive, if not superior, performance",
    "quote2": "conduct experiments on three mainstream datasets and four mainstream models"
  },
  {
    "pid": "AR274",
    "usable": true,
    "query": "当允许的推理投入不同时，故事长度增加会使模型表现怎样变化，LLM 做故事摘要和生成时情节漏洞检测率相对人类原作分别增加多少；CondAmbigQA 又包含多少条歧义查询，并如何利用检索到的 Wikipedia 片段来帮助确定解释？",
    "answer": "无论允许的推理投入如何，故事越长表现都会显著下降；LLM 摘要与生成分别使情节漏洞检测率提高 50% 以上和 100% 以上。CondAmbigQA 有 2,000 条歧义查询，并把条件作为显式上下文约束，利用检索到的 Wikipedia 片段识别可能的解释并据此标注答案。",
    "quote1": "with more than 50% and 100% increases in plot hole detection rates with respect to human-written originals",
    "quote2": "a benchmark comprising 2,000 ambiguous queries and condition-aware evaluation metrics"
  },
  {
    "pid": "AR275",
    "usable": true,
    "query": "一项工作用模仿学习来扩展多语言机器翻译；另一项提出的 Finetune-RAG 相对于基座模型把事实准确性提高了多少，而 Bench-RAG 用什么方式进行评估并在何种检索情景下测试模型？",
    "answer": "多语言机器翻译的扩展采用模仿学习；Finetune-RAG 相对基座模型将事实准确性提高 21.2%；Bench-RAG 是以 LLM 作为评判者的评估流水线，在贴近现实但检索不完美的情景下对模型进行压力测试。",
    "quote1": "Extending Multilingual Machine Translation through Imitation Learning",
    "quote2": "Finetune-RAG improves factual accuracy by 21.2% over the base model"
  },
  {
    "pid": "AR276",
    "usable": true,
    "query": "在比较专有与公开模型的任务中，GPT-4o 的整体表现如何，至多 80 亿参数的微调公开模型又能在哪项指标上超过它；关于学生—智能体交互个性化的工作采用了什么具体形式的检索增强生成？",
    "answer": "GPT-4o 整体表现最佳，而参数量不超过 80 亿的微调公开模型可在准确率上超过它，显示出透明且具成本效益的部署潜力；个性化学生—智能体交互采用的是日志上下文化的检索增强生成。",
    "quote1": "fine-tuned public LLMs with up to 8 billion parameters can surpass GPT-4o in accuracy",
    "quote2": "Personalizing Student-Agent Interactions Using Log-Contextualized Retrieval Augmented Generation (RAG)"
  },
  {
    "pid": "AR277",
    "usable": true,
    "query": "一项工作如何以资源高效的方式把大语言模型适配成文本嵌入；另一项复现并扩展 NevIR 后发现，多数信息检索模型处理否定时排名表现处于什么水平，并指出语言模型在信息检索中哪方面处理仍受较少关注？",
    "answer": "该适配通过提示工程与对比微调实现；复现并扩展 NevIR 的结果显示，多数 IR 模型处理否定时表现处于随机排名或更低水平，并指出语言模型对否定的处理仍未受到足够关注。",
    "quote1": "Resource-Efficient Adaptation of Large Language Models for Text Embeddings via Prompt Engineering and Contrastive Fine-tuning",
    "quote2": "most IR models perform at or below the level of random ranking when dealing with negation"
  },
  {
    "pid": "AR278",
    "usable": true,
    "query": "一项文本摘要评估比较了哪四个开源大模型、覆盖多少个数据集；另一项多模态检索工作提出的 GQR 相比使用显著更大表示的模型，速度可快多少、内存可省多少，并推进了怎样的性能—效率前沿？",
    "answer": "评估覆盖 BART、FLAN-T5、LLaMA-3-8B 和 Gemma-7B 四个开源模型及五类数据集；GQR 最多快 14 倍、所需内存少 54 倍，并推动多模态检索的性能与效率帕累托前沿。",
    "quote1": "BART, FLAN-T5, LLaMA-3-8B, and Gemma-7B, across five diverse datasets",
    "quote2": "up to 14x faster and requiring 54x less memory"
  },
  {
    "pid": "AR279",
    "usable": true,
    "query": "UMNN 能学习哪类函数并被用来放宽校准器约束，它如何在提升灵活性的同时避免过度扭曲原预测；在优势函数计算中，证据神经网络用于刻画哪两类不确定性及其对总方差的贡献，并起什么正则作用？",
    "answer": "UMNN 可学习任意单调函数并具有较强建模能力，从而放宽校准器约束、提高灵活性和表达力；要求单调性可避免过度扭曲原始预测。证据神经网络则刻画 epistemic 与 aleatoric 两类不确定性对近似总方差的贡献，并作为正则器防止过拟合。",
    "quote1": "which can learn arbitrary monotonic functions with great modeling power",
    "quote2": "modeling the epistemic and aleatoric uncertainty contributions to the approximation's total variance"
  },
  {
    "pid": "AR280",
    "usable": true,
    "query": "一项工作用马尔可夫链建模跨轮准确率后发现，Gemini 1.5 Flash 的长期平稳准确率平均比首轮低多少；另一项核查稠密检索器和重排器事实能力的实验，把多少个公开嵌入检查点与其原始基座模型进行了配对评估？",
    "answer": "其长期平稳准确率平均比首轮约低 8%；另一项工作把 12 个公开嵌入检查点分别与原始基座 LLM 配对并评估其事实能力，关注这些检索组件从基座模型中继承或损失了多少事实能力。",
    "quote1": "on average approximately 8% lower than its first-turn accuracy for Gemini 1.5 Flash",
    "quote2": "We pair 12 publicly released embedding checkpoints with their original base LLMs"
  }
]
