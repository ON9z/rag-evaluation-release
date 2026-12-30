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
> ===== AR393 =====
> [文本1]
> Multimodal knowledge graphs (MMKGs) enrich traditional knowledge graphs (KGs) by incorporating diverse modalities such as images and text. multimodal knowledge graph completion (MMKGC) seeks to exploit these heterogeneous signals to infer missing facts, thereby mitigating the intrinsic incompleteness of MMKGs. Existing MMKGC methods typically leverage only the information contained in the MMKGs under the closed-world assumption and adopt discriminative training objectives, which limits their rea
> [文本2]
> Mixed-Integer Linear Programming (MILP) lies at the core of many real-world combinatorial optimization (CO) problems, traditionally solved by branch-and-bound (B&B). A key driver influencing B&B solvers efficiency is the variable selection heuristic that guides branching decisions. Looking to move beyond static, hand-crafted heuristics, recent work has explored adapting traditional reinforcement learning (RL) algorithms to the B&B setting, aiming to learn branching strategies tailored to specifi
> 
> ===== AR394 =====
> [文本1]
> Language Models (LMs) have revolutionized natural language processing, enabling high-quality text generation through prompting and in-context learning. However, models often struggle with long-context summarization due to positional biases, leading to suboptimal extraction of critical information. There are techniques to improve this with fine-tuning, pipelining, or using complex techniques, which have their own challenges. To solve these challenges, we propose QA-prompting - a simple prompting
> [文本2]
> An Empirical Study of Position Bias in Modern Information Retrieval
> 
> ===== AR395 =====
> [文本1]
> pendence on the quality of the input query for accurate retrieval. In this paper, we investigate the sensitivity of different components in the RAG pipeline to various types of query perturbations. Our analysis reveals that the performance of commonly used retrievers can degrade significantly even under minor query variations. We study each module in isolation as well as their combined effect in an end-to-end question answering setting, using both general-domain and domain-specific datasets. Add
> [文本2]
> PART: Pre-trained Authorship Representation Transformer
> 
> ===== AR396 =====
> [文本1]
> en reasoning tasks. We take a step towards compositional generalization of reasoning skills when addressing a target compositional task that has no labeled CoT data. We find that simply training models on CoT data of atomic tasks leads to limited generalization, but minimally modifying CoT formats of constituent atomic tasks to be composable can lead to improvements. We can train "atomic CoT" models on the atomic tasks with Composable CoT data and combine them with multitask learning or model me
> [文本2]
> ing, we condition the outputs of a time-series backbone model on the reasoning-based attributes. Experiments on stock datasets across U.S., Chinese, and European markets show that VTA achieves state-of-the-art forecasting accuracy, while the reasoning traces also perform well on evaluation by industry experts.
> 
> ===== AR397 =====
> [文本1]
> tion metrics often lack adequate explainability and fail to address LLM internal inconsistency. Additionally, existing studies inadequately explore the impact of various prompt templates when applying LLM-as-a-Judge methods, leading to potentially inconsistent comparisons between different alignment algorithms. In this work, we systematically evaluate LLM-as-a-Judge on alignment tasks by defining more theoretically interpretable evaluation metrics and explicitly mitigating LLM internal inconsist
> [文本2]
> address these challenges, we introduce a set of methods: length approximation, target adjustment, sample filtering, and automated revisions. By combining these methods, we demonstrate substantial improvements in length compliance while maintaining or enhancing summary quality, providing highly effective zero-shot strategies for precise length control without the need for model fine-tuning or architectural changes. With our work, we not only advance our understanding of LLM behavior in controlle
> 
> ===== AR398 =====
> [文本1]
> oss specific groups. The simplicity and generality of our approach promotes easy adoption, while our broad findings provide useful guidance for when to use or not use our approach in practice. By conducting evaluation over many LLMs and prompting strategies, along with open-sourcing our work, we provide a useful benchmark to stimulate future research.
> [文本2]
> Self-attention is essential to Transformer architectures, yet how information is embedded in the self-attention matrices and how different objective functions impact this process remains unclear. We present a mathematical framework to analyze self-attention matrices by deriving the structures governing their weight updates. Using this framework, we demonstrate that bidirectional training induces symmetry in the weight matrices, while autoregressive training results in directionality and column d
> 
> ===== AR399 =====
> [文本1]
> ffectively fuses molecular structures with their corresponding knowledge graph substructures. This fusion yields a more robust and informative representation, enhancing molecular property predictions by leveraging both chemical and biological information. When fine-tuned across 11 chemical property tasks, our model significantly outperforms existing benchmarks, achieving an average ROC-AUC improvement of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression t
> [文本2]
> benchmarking LLM performance, this approach helps identify shortcomings in third-party libraries, such as unclear documentation or obscure implementation bugs. Overall, these findings highlight current limitations of LLMs for end-to-end scientific automation and emphasize the need for careful prompt design, comprehensive library documentation, and continued advances in language model capabilities.
> 
> ===== AR400 =====
> [文本1]
> ar critiques and actionable suggestions guide a receptive optimizer module to make more substantial changes, exploring a broader and more effective search space. To further improve CriSPO with multi-metric optimization, we introduce an Automatic Suffix Tuning (AST) extension to enhance the performance of task prompts across multiple metrics. We evaluate CriSPO on 4 state-of-the-art LLMs across 4 summarization and 5 QA datasets. Extensive experiments show 3-4% ROUGE score improvement on summariza
> [文本2]
> Retrieval, re-ranking, and retrieval-augmented generation (RAG) are critical components of modern natural language processing (NLP) applications in information retrieval, question answering, and knowledge-based text generation. However, existing solutions are often fragmented, lacking a unified framework that easily integrates these essential processes. The absence of a standardized implementation, coupled with the complexity of retrieval and re-ranking workflows, makes it challenging for resear
> 
> ===== AR401 =====
> [文本1]
> t uses optimal transport theory to quantify the uncertainty associated with actions. By integrating this uncertainty score into the decision-making objective, the agent is encouraged to favor actions with more predictable outcomes. We theoretically prove that our algorithm leads to a reduction in the probability of visiting unsafe states. We evaluate the proposed algorithm on several case studies in the presence of various forms of environment uncertainty. The results demonstrate that our method
> [文本2]
> nce was comparable across conditions: community-manager effectiveness, social presence, and engagement/satisfaction differed only modestly with small effect sizes. Our results suggest that, in natural group chat settings, an AI facilitator can match human quality while remaining difficult to identify as nonhuman.
> 
> ===== AR402 =====
> [文本1]
> derstand the impact of various hyperparameters on the performance of RbRL. This paper is a work in progress, providing users some general guidelines on how to select hyperparameters in RbRL.
> [文本2]
> to all tokens. This is a design tragically unsuited for AGI, where we cannot risk adversarial "candidates" hijacking the system. Through formal analysis, we demonstrate that safety instructions fundamentally lack privileged status in transformer architectures, that they compete with adversarial inputs in the same computational arena, making robust alignment through prompting or fine-tuning inherently limited. This "token democracy" explains why jailbreaks bypass even extensively safety-trained m
> 
> ===== AR403 =====
> [文本1]
> Vision-language models (VLMs), which process image and text inputs, are increasingly integrated into chat assistants and other consumer AI applications. Without proper safeguards, however, VLMs may give harmful advice (e.g. how to self-harm) or encourage unsafe behaviours (e.g. to consume drugs). Despite these clear hazards, little work so far has evaluated VLM safety and the novel risks created by multimodal inputs. To address this gap, we introduce MSTS, a Multimodal Safety Test Suite for VLMs
> [文本2]
> framework for data curation designed as a downstream stage of from-scratch synthesis pipelines. BridgeSQL introduces two core mechanisms: (1) Code-Driven Database Population, which transforms empty schemas into realistic, large-scale databases via LLM-generated code, and (2) Execution-Grounded Peer Review, which uses multi-model agreement over execution results to screen candidates and construct training targets. The resulting curated datasets naturally support both Supervised Fine-Tuning and Re
> 
> ===== AR404 =====
> [文本1]
> Unveiling Hedge Funds: Topic Modeling and Sentiment Correlation with Fund Performance
> [文本2]
> Transformer components such as non-linear activations and normalization are inherently non-injective, suggesting that different inputs could map to the same output and prevent exact recovery of the input from a model's representations. In this paper, we challenge this view. First, we prove mathematically that transformer language models mapping discrete input sequences to their corresponding sequence of continuous representations are injective and therefore lossless, a property established at in
> 
> ===== AR405 =====
> [文本1]
> Graph Collaborative Attention Network for Link Prediction in Knowledge Graphs
> [文本2]
> ork that binds selective retrieval with knowledge verbalization. SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge. To this end, we design a multi-task objective that jointly optimizes an LLM for knowledge source selection, knowledge verbalization, and response generation. SR-RAG further incorporates a nearest neighbor search mechanism at inference time to improve the accuracy of knowledge source decisions under domain sh
> 
> ===== AR406 =====
> [文本1]
> mplex jailbreak attack scenarios using adversarial natural language prompts and mathematical encoding prompts. Our findings indicate that the o1 model demonstrates relatively improved safety performance; however, it still exhibits vulnerabilities, particularly against jailbreak attacks employing mathematical encoding. Through detailed case analysis, we identified specific patterns in the o1 model's responses. We also explored the alignment of System-2 safety in open-source models using prompt en
> [文本2]
> rse-only baseline and allows our collaborative peer agent, Copa, to deliver relevant, personalized guidance that supports students' critical thinking and epistemic decision-making in a collaborative computational modeling environment,

---

## 顾问答复

[
  {
    "pid": "AR393",
    "usable": true,
    "query": "为什么现有基于闭环假设的多模态知识图谱补全方法会受到限制，而在混合整数线性规划的 B&B 求解中，哪项启发式是影响效率的关键，近期又尝试引入什么算法来学习分支策略？",
    "answer": "现有 MMKGC 方法通常只利用闭环假设下 MMKG 内含的信息，并采用判别式训练目标，因此存在限制。MILP 的 B&B 求解效率关键受引导分支决策的变量选择启发式影响，近期工作尝试把传统强化学习算法适配到 B&B，以学习分支策略。",
    "quote1": "Existing MMKGC methods typically leverage only the information contained in the MMKGs under the closed-world assumption",
    "quote2": "A key driver influencing B&B solvers efficiency is the variable selection heuristic that guides branching decisions"
  },
  {
    "pid": "AR394",
    "usable": true,
    "query": "长上下文摘要为何会因位置偏差而难以充分提取关键信息，针对这一挑战提出了什么简单提示方案，而现代信息检索领域又有哪项关于位置偏差的实证研究主题？",
    "answer": "模型在长上下文摘要中常受位置偏差影响，导致关键信息提取不理想；为此提出了 QA-prompting 这一简单提示方案。现代信息检索方面，相关研究主题是位置偏差的实证研究，标题为 An Empirical Study of Position Bias in Modern Information Retrieval。",
    "quote1": "models often struggle with long-context summarization due to positional biases",
    "quote2": "An Empirical Study of Position Bias in Modern Information Retrieval"
  },
  {
    "pid": "AR395",
    "usable": true,
    "query": "在考察检索增强生成对输入查询质量的依赖以及作者表示建模时，查询的轻微变化会让常用检索器出现怎样的性能表现，而 PART 代表哪几个英文词？",
    "answer": "即使查询发生轻微变化，常用检索器的性能也可能显著退化；研究还分别考察各模块及端到端问答中的组合效应。PART 是 Pre-trained Authorship Representation Transformer 的缩写。",
    "quote1": "the performance of commonly used retrievers can degrade significantly even under minor query variations",
    "quote2": "PART: Pre-trained Authorship Representation Transformer"
  },
  {
    "pid": "AR396",
    "usable": true,
    "query": "在把推理能力迁移到没有标注 CoT 数据的目标组合任务时，只用原子任务 CoT 数据训练为何不够、怎样最小改动格式才有帮助；而将时序骨干模型输出以推理属性为条件后，VTA 在美中欧股票数据集和行业专家评估中的表现如何？",
    "answer": "仅用原子任务 CoT 数据训练只能带来有限泛化；把构成目标任务的原子任务 CoT 格式最小改为可组合，可带来改进，还可结合多任务学习等方式。VTA 在美国、中国和欧洲市场的股票数据集上达到最先进预测准确率，其推理轨迹在行业专家评估中也表现良好。",
    "quote1": "simply training models on CoT data of atomic tasks leads to limited generalization",
    "quote2": "VTA achieves state-of-the-art forecasting accuracy, while the reasoning traces also perform well on evaluation by industry experts"
  },
  {
    "pid": "AR397",
    "usable": true,
    "query": "在评估 LLM-as-a-Judge 进行对齐任务时，现有评价指标与不同提示模板研究分别有什么不足，而要把摘要长度精确控制在目标范围内，可组合哪些零样本方法且不必微调模型或改架构？",
    "answer": "现有评价指标常缺乏足够可解释性且未处理 LLM 内部不一致，相关研究对提示模板影响也探索不足；零样本长度控制可组合长度近似、目标调整、样本筛选和自动修订，在保持或提升摘要质量的同时显著提高长度合规性，无需模型微调或架构调整。",
    "quote1": "metrics often lack adequate explainability and fail to address LLM internal inconsistency",
    "quote2": "length approximation, target adjustment, sample filtering, and automated revisions"
  },
  {
    "pid": "AR398",
    "usable": true,
    "query": "为更全面地理解 LLM 行为，覆盖多种 LLM 与提示策略并开源工作的评测能提供什么；而在分析 Transformer 自注意力矩阵的权重更新时，双向训练和自回归训练会分别让权重矩阵呈现什么结构特征？",
    "answer": "这类评测提供可用于推动后续研究的有用基准；数学分析显示，双向训练使权重矩阵呈现对称性，自回归训练则带来方向性。",
    "quote1": "evaluation over many LLMs and prompting strategies, along with open-sourcing our work",
    "quote2": "bidirectional training induces symmetry in the weight matrices, while autoregressive training results in directionality"
  },
  {
    "pid": "AR399",
    "usable": true,
    "query": "在科学任务中，把分子结构与对应知识图谱子结构融合并在 11 项化学性质任务上微调，分类和回归指标分别平均改善多少；而对 LLM 做基准测试又可能暴露第三方库的哪些问题，并说明其端到端科学自动化有哪些局限？",
    "answer": "融合表示在 11 项任务微调后，分类任务平均 ROC-AUC 提升 12.7%，回归任务平均 RMSE/MAE 改善 34.4%。对 LLM 的基准测试可识别第三方库文档不清或实现缺陷等短板，并凸显当前 LLM 在端到端科学自动化上的局限，需要细致提示设计、完整库文档和持续提升模型能力。",
    "quote1": "achieving an average ROC-AUC improvement of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4%",
    "quote2": "this approach helps identify shortcomings in third-party libraries, such as unclear documentation or obscure implementation bugs"
  },
  {
    "pid": "AR400",
    "usable": true,
    "query": "在同时优化摘要与问答任务时，CriSPO 如何利用批评和建议推动搜索，AST 扩展又增强什么；而把检索、重排与检索增强生成整合起来时，现有方案面临什么统一化难题？",
    "answer": "批评和可操作建议会引导接受式优化器作出更实质的修改，从而探索更广、更有效的搜索空间；AST 扩展用于提升任务提示在多个指标上的表现。现有检索、重排与 RAG 方案常呈碎片化，缺少能便捷整合这些流程的统一框架，加之缺乏标准化实现及工作流复杂，研究者使用起来仍有挑战。",
    "quote1": "we introduce an Automatic Suffix Tuning (AST) extension to enhance the performance of task prompts across multiple metrics",
    "quote2": "existing solutions are often fragmented, lacking a unified framework that easily integrates these essential processes"
  },
  {
    "pid": "AR401",
    "usable": true,
    "query": "在让自动代理既更安全又更自然地参与交互时，把最优传输得到的动作不确定度纳入决策目标会促使代理偏好什么、理论上降低什么概率，而自然群聊中的 AI 主持人相对人类表现如何？",
    "answer": "该得分促使代理偏向结果更可预测的动作，理论上减少访问不安全状态的概率；在自然群聊中，AI 主持人在社区管理者效能、社交存在、参与/满意度等方面的差异仅较小且效应量小，能够达到与人类相当的质量，同时仍难以被识别为非人类。",
    "quote1": "our algorithm leads to a reduction in the probability of visiting unsafe states",
    "quote2": "an AI facilitator can match human quality while remaining difficult to identify as nonhuman"
  },
  {
    "pid": "AR402",
    "usable": true,
    "query": "在讨论 RbRL 的实际使用与 Transformer 安全对齐时，目前关于超参数选择能给用户什么指导，为什么通过提示或微调实现稳健对齐会存在根本限制？",
    "answer": "RbRL 相关论文仍是进行中的工作，旨在为用户提供如何选择超参数的一般性指南。形式化分析表明，安全指令在 Transformer 架构中没有根本性的特权地位，会与对抗输入在同一计算场域竞争，因此仅靠提示或微调实现稳健对齐本身受限。",
    "quote1": "This paper is a work in progress, providing users some general guidelines on how to select hyperparameters in RbRL",
    "quote2": "safety instructions fundamentally lack privileged status in transformer architectures"
  },
  {
    "pid": "AR403",
    "usable": true,
    "query": "面对视觉语言模型可能给出伤害性建议或鼓励危险行为，现有安全评估缺口是什么、MSTS 面向哪类模型；而 BridgeSQL 在从空模式构建大规模数据库并筛选候选训练目标时采用哪两项核心机制？",
    "answer": "此前很少有工作评估 VLM 安全及多模态输入带来的新风险，MSTS 是面向 VLM 的多模态安全测试套件。BridgeSQL 的两项核心机制是代码驱动的数据库填充，以及基于执行结果和多模型一致性的同行评审，用来筛选候选并构建训练目标。",
    "quote1": "little work so far has evaluated VLM safety and the novel risks created by multimodal inputs",
    "quote2": "Code-Driven Database Population, which transforms empty schemas into realistic, large-scale databases via LLM-generated code"
  },
  {
    "pid": "AR404",
    "usable": true,
    "query": "在把基金主题与情绪信号和业绩联系起来以及考察 Transformer 表示能否完整保留离散输入这两类研究中，基金研究关注哪些变量之间的关系，而数学证明又给语言模型的连续表示映射什么结论？",
    "answer": "基金研究题为 Unveiling Hedge Funds: Topic Modeling and Sentiment Correlation with Fund Performance，关注主题建模、情绪与基金业绩的相关性；数学证明则表明，把离散输入序列映射到对应连续表示序列的 Transformer 语言模型是单射，因此无损。",
    "quote1": "Unveiling Hedge Funds: Topic Modeling and Sentiment Correlation with Fund Performance",
    "quote2": "language models mapping discrete input sequences to their corresponding sequence of continuous representations are injective"
  },
  {
    "pid": "AR405",
    "usable": true,
    "query": "为处理知识图谱链接预测和 LLM 对不同知识来源的调用，图方法标题提出了什么网络，而 SR-RAG 如何让模型在外部检索与自身参数知识表达间动态决策、用什么多任务目标联合优化，并在推理时加入什么机制提高来源选择准确性？",
    "answer": "图方法标题提出图谱协作注意力网络用于知识图谱链接预测；SR-RAG 让 LLM 动态判断是检索外部知识还是表达自身参数知识，并通过多任务目标联合优化知识来源选择、知识表达和响应生成，在推理时加入最近邻搜索机制提升来源选择决策的准确性。",
    "quote1": "Graph Collaborative Attention Network for Link Prediction in Knowledge Graphs",
    "quote2": "SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge"
  },
  {
    "pid": "AR406",
    "usable": true,
    "query": "在评估 o1 的越狱安全性与教育协作代理的能力时，o1 面对对抗性自然语言和数学编码提示表现如何、尤其对哪类攻击仍有漏洞，而 Copa 在计算建模环境中能给学生提供怎样的指导并支持哪些能力？",
    "answer": "o1 的安全性能相对有所改善，但仍存在漏洞，尤其容易受到采用数学编码的越狱攻击；Copa 作为协作同伴代理，可提供相关且个性化的指导，支持学生的批判性思维和认知决策。",
    "quote1": "it still exhibits vulnerabilities, particularly against jailbreak attacks employing mathematical encoding",
    "quote2": "Copa, to deliver relevant, personalized guidance that supports students' critical thinking and epistemic decision-making"
  }
]
