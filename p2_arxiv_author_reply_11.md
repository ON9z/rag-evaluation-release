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
> ===== AR141 =====
> [文本1]
> decisions based on market data and sentiment analysis. Evaluated on data from 2018 to 2024, after training on 2000-2017, the framework achieves a 26% annualized return and a Sharpe ratio of 1.2, outperforming equal-weighted and S&P 500 benchmarks. Key contributions include scalable cross-modal integration, a hierarchical RL structure for enhanced stability, and open-source reproducibility.
> [文本2]
> The ability to accurately predict how different population groups would answer subjective questions would have great value. In this work, we show that use of relatively simple supervision can greatly improve language model alignment with diverse population groups, as measured over three datasets spanning various topics. Beyond evaluating average performance, we also report how alignment varies across specific groups. The simplicity and generality of our approach promotes easy adoption, while our
> 
> ===== AR142 =====
> [文本1]
> nlike prior benchmarks that depend on subjective judgments or general reasoning, MCBench offers an objective, deterministic and codeverifiable evaluation. This setup allows us to systematically test whether LLMs can maintain accurate step-by-step execution, including instruction adherence, numerical computation, and long-range consistency in handling intermediate results. To ensure objective evaluation of these abilities, we provide a parallel reference code that can evaluate the accuracy of LLM
> [文本2]
> oped Transformers in-context learning on linear vector generation tasks. We show that linear looped Transformers can implement multi-step gradient descent efficiently for in-context learning. Our results demonstrate that as long as the input data has a constant condition number, e.g., n = O(d), the linear looped Transformers can achieve a small error by multi-step gradient descent during in-context learning. Furthermore, our preliminary experiments validate our theoretical analysis. Our findings
> 
> ===== AR143 =====
> [文本1]
> QDER: Query-Specific Document and Entity Representations for Multi-Vector Document Re-Ranking
> [文本2]
> s the cross entropy loss that quantifies the differences between human ratings and estimated ratings derived from the inferred reward. Hence, a low loss means a high degree of consistency between human ratings and estimated ratings. Despite its simple form, RbRL has various hyperparameters and can be sensitive to various factors. Therefore, it is critical to provide comprehensive experiments to understand the impact of various hyperparameters on the performance of RbRL. This paper is a work in p
> 
> ===== AR144 =====
> [文本1]
> ages within the same sub-family. Finally, we propose and empirically evaluate two training strategies designed to leverage the available data. These strategies improve context utilization, resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively.
> [文本2]
> Contrastive Language-Image Pre-Training (CLIP) is highly instrumental in machine learning applications within a large variety of domains. We investigate the geometry of this embedding, which is still not well understood. We examine the raw unnormalized embedding and show that text and image reside on linearly separable ellipsoid shells, not centered at the origin. We explain the benefits of having this structure, allowing to better embed instances according to their uncertainty during contrastiv
> 
> ===== AR145 =====
> [文本1]
> successes, their effectiveness as evaluators in test-time scaling settings is largely unknown. In this paper, we introduce the Judge Evaluation for Test-Time Scaling (JETTS) benchmark, which evaluates judge performance in three domains (math reasoning, code generation, and instruction following) under three task settings: response reranking, step-level beam search, and critique-based response refinement. We evaluate 10 different judge models (7B-70B parameters) for 8 different base generator mo
> [文本2]
> ert programmatic ensemble online. Comparing symbolic programs against surface lookup and selection-gated belief patches shows that surface fidelity decouples from actiondiscriminative control utility along a protocol-dependent frontier. Code, induced world models, and split manifests are available at this https URL.
> 
> ===== AR146 =====
> [文本1]
> guage processing. Specifically, we leverage an expert model to generate pseudo-parallel corpora between the new language and the existing languages. We then introduce a data distribution imitation strategy using language-specific weighting, alongside a translation behavior imitation mechanism. Extensive experiments show that our approach significantly improves translation performance between the new and existing languages while mitigating catastrophic forgetting.
> [文本2]
> unstable. Building on recent work showing that a bias-free, RMS-normalized Transformer with straight-through estimation can reach 1.58-bit precision, we demonstrate that simply inserting RMS normalization before every linear projection and applying a gradual, layer-wise quantization schedule stably fine-tunes full-precision checkpoints into ternary LLMs. Our approach matches or surpasses more elaborate knowledge-distillation pipelines on standard language-modeling benchmarks without adding model
> 
> ===== AR147 =====
> [文本1]
> This research presents a novel framework for translating extractive question-answering datasets into low-resource languages, as demonstrated by the creation of the AmaSQuAD dataset, a translation of SQuAD 2.0 into Amharic. The methodology addresses challenges related to misalignment between translated questions and answers, as well as the presence of multiple answer instances in the translated context. For this purpose, we used cosine similarity utilizing embeddings from a fine-tuned BERT-based
> [文本2]
> Towards Enhanced Immersion and Agency for LLM-based Interactive Drama
> 
> ===== AR148 =====
> [文本1]
> Knowledge graphs offer a structured representation of real-world entities and their relationships, enabling a wide range of applications from information retrieval to automated reasoning. In this paper, we conduct a systematic comparison between traditional rule-based approaches and modern deep learning methods for link prediction. We focus on KBGAT, a graph neural network model that leverages multi-head attention to jointly encode both entity and relation features within local neighborhood stru
> [文本2]
> more theoretically interpretable evaluation metrics and explicitly mitigating LLM internal inconsistency from reliability metrics. We develop an open-source framework to evaluate, compare, and visualize the reliability and alignment of LLM judges, which facilitates practitioners to choose LLM judges for alignment tasks. In the experiments, we examine effects of diverse prompt templates on LLM-judge reliability and also demonstrate our developed framework by comparing various LLM judges on two co
> 
> ===== AR149 =====
> [文本1]
> Think When You Need: Self-Adaptive Chain-of-Thought Learning
> [文本2]
> w that while raw queries yield poor performance, our lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%, MRR by 29.92%, and MAP@10 by 29.98%, offering a cost-effective intervention that unlocks the potential of downstream rankers. Code and data: this https URL
> 
> ===== AR150 =====
> [文本1]
> Retrieval-Augmented Generation (RAG) enhances language models by grounding responses in external information, yet explainability remains a critical challenge, particularly when retrieval relies on unstructured text. Knowledge graphs (KGs) offer a solution by introducing structured, semantically rich representations of entities and their relationships, enabling transparent retrieval paths and interpretable reasoning. In this work, we present KGRAG-Ex, a RAG system that improves both factual groun
> [文本2]
> Chain-of-Thought (CoT) reasoning has proven effective in natural language tasks but remains underexplored in multimodal alignment. This study investigates its integration into 3D vision-language learning by embedding structured reasoning into alignment training. We introduce the 3D-CoT Benchmark, a dataset with hierarchical CoT annotations covering shape recognition, functional inference, and causal reasoning. Through controlled experiments, we compare CoT-structured and standard textual annotat
> 
> ===== AR151 =====
> [文本1]
> While Large Language Models (LLMs) have emerged as promising tools for evaluating Natural Language Generation (NLG) tasks, their effectiveness is limited by their inability to appropriately weigh the importance of different topics, often overemphasizing minor details while undervaluing critical information, leading to misleading assessments. Our work proposes an efficient prompt design mechanism to address this specific limitation and provide a case study. Through strategic prompt engineering th
> [文本2]
> Lowering the numerical precision of model parameters and computations is widely adopted to improve the efficiency of retrieval systems. However, when computing relevance scores between the query and documents in low-precision, we observe spurious ties due to the reduced granularity. This introduces high variability in the results based on tie resolution, making the evaluation less reliable. To address this, we propose a more robust retrieval evaluation protocol designed to reduce score variation
> 
> ===== AR152 =====
> [文本1]
> Emotionally Intelligent Task-oriented Dialogue Systems: Architecture, Representation, and Optimisation
> [文本2]
> Sticking to the Mean: Detecting Sticky Tokens in Text Embedding Models
> 
> ===== AR153 =====
> [文本1]
> and efficient alternative. In this paper, we investigate whether linear directions aligned with the Big Five personality traits can be used for probing and steering model behavior. Using Llama 3.3 70B, we generate descriptions of 406 fictional characters and their Big Five trait scores. We then prompt the model with these descriptions and questions from the Alpaca questionnaire, allowing us to sample hidden activations that vary along personality traits in known, quantifiable ways. Using linear
> [文本2]
> o acid sequence of proteins and lack factual knowledge about proteins and their interactions, thus limiting their performance. In this study, we present GOProteinGNN, a novel architecture that enhances protein language models by integrating protein knowledge graph information during the creation of amino acid level representations. Our approach allows for the integration of information at both the individual amino acid level and the entire protein level, enabling a comprehensive and effective le
> 
> ===== AR154 =====
> [文本1]
> UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders
> [文本2]
> The LLM-as-a-Judge paradigm offers a scalable, reference-free approach for evaluating language models. Although several calibration techniques have been proposed to better align these evaluators with human judgment, prior studies focus primarily on narrow, well-structured benchmarks. As a result, it remains unclear whether such calibrations generalize to real-world, open-ended tasks.
> In this work, we show that SOTA calibrated evaluators often fail in these settings, exhibiting weak or even negat

---

## 顾问答复

[
  {
    "pid": "AR141",
    "usable": true,
    "query": "一个以市场数据与情绪分析作决策的框架在2018—2024年的评估中取得了怎样的收益与风险表现，而一项以简单监督提升语言模型对多元人群对齐的研究，如何衡量改进并说明其推广特点？",
    "answer": "基于市场数据和情绪分析的框架在2018—2024年评估中年化收益率为26%、夏普比率为1.2，并优于等权基准和标普500基准；多元人群对齐研究在覆盖多种主题的三个数据集上衡量改进，发现简单通用的方法便于采用，并报告不同群体间的对齐差异。",
    "quote1": "the framework achieves a 26% annualized return and a Sharpe ratio of 1.2, outperforming equal-weighted and S&P 500 benchmarks.",
    "quote2": "simple supervision can greatly improve language model alignment with diverse population groups, as measured over three datasets"
  },
  {
    "pid": "AR142",
    "usable": true,
    "query": "MCBench这类强调客观、确定且可由代码核验的评测，会系统检查大语言模型在逐步执行中的哪些能力；另一项工作表明线性循环Transformer在输入数据条件数保持恒定时，可通过什么方式取得较小的上下文学习误差？",
    "answer": "它检查指令遵循、数值计算和长程一致性等逐步执行能力；当输入数据条件数保持恒定（如n=O(d)）时，线性循环Transformer可通过多步梯度下降实现较小误差，初步实验也验证了理论分析。",
    "quote1": "test whether LLMs can maintain accurate step-by-step execution, including instruction adherence, numerical computation",
    "quote2": "linear looped Transformers can implement multi-step gradient descent efficiently for in-context learning."
  },
  {
    "pid": "AR143",
    "usable": true,
    "query": "QDER为多向量文档重排提出怎样的查询特定表示；同时，RbRL中较低的交叉熵损失意味着人类评分与由推断奖励得到的估计评分之间具有怎样的关系，为什么需要全面研究其超参数影响？",
    "answer": "QDER使用查询特定的文档与实体表示进行多向量文档重排；RbRL的交叉熵损失越低，人类评分与推断奖励所得估计评分之间的一致性越高，而RbRL超参数较多且易受多种因素影响，因此需通过全面实验理解其作用。",
    "quote1": "QDER: Query-Specific Document and Entity Representations for Multi-Vector Document Re-Ranking",
    "quote2": "a low loss means a high degree of consistency between human ratings and estimated ratings."
  },
  {
    "pid": "AR144",
    "usable": true,
    "query": "两种旨在利用可用数据的训练策略在提升上下文利用率后，于单语和多语设置的ctxPro评测上分别带来最多多少个百分点增益；CLIP的原始未归一化嵌入中，文本和图像呈现怎样的几何结构？",
    "answer": "单语和多语设置下最多分别提升6和8个百分点；CLIP原始未归一化嵌入中的文本和图像位于线性可分的椭球壳上，且这些椭球壳不以原点为中心。",
    "quote1": "resulting in accuracy gains of up to 6 and 8 percentage points on the ctxPro evaluation in single- and multilingual settings respectively.",
    "quote2": "text and image reside on linearly separable ellipsoid shells, not centered at the origin."
  },
  {
    "pid": "AR145",
    "usable": true,
    "query": "JETTS在哪些领域和任务设置下考察裁判模型在测试时扩展中的表现，覆盖多少及何种参数规模的裁判模型；另一项程序化集成研究比较符号程序与表面查询、选择门控信念补丁后，对表面保真度与动作判别控制效用的关系得出什么结论？",
    "answer": "JETTS在数学推理、代码生成和指令遵循三个领域，以及响应重排、步骤级束搜索和基于批评的响应改进三种设置下，评估10个7B—70B参数的裁判模型；程序化集成比较发现，表面保真度与动作判别控制效用沿一条依赖协议的边界彼此解耦。",
    "quote1": "evaluates judge performance in three domains (math reasoning, code generation, and instruction following)",
    "quote2": "surface fidelity decouples from actiondiscriminative control utility along a protocol-dependent frontier."
  },
  {
    "pid": "AR146",
    "usable": true,
    "query": "一项面向新语言翻译的方法如何利用专家模型构造语料，并通过哪些加权与行为模仿机制改善翻译；另一项将全精度检查点稳定量化成三元大语言模型的方法，要在哪些位置插入RMS归一化并采用怎样的逐层量化安排？",
    "answer": "前者用专家模型在新语言与现有语言之间生成伪平行语料，采用语言特定加权的数据分布模仿和翻译行为模仿，提升翻译并缓解灾难性遗忘；后者在每个线性投影前插入RMS归一化，并采用渐进的逐层量化安排，把全精度检查点稳定微调为三元LLM。",
    "quote1": "leverage an expert model to generate pseudo-parallel corpora between the new language and the existing languages.",
    "quote2": "inserting RMS normalization before every linear projection and applying a gradual, layer-wise quantization schedule"
  },
  {
    "pid": "AR147",
    "usable": true,
    "query": "把抽取式问答数据集翻译到低资源语言时，AmaSQuAD以什么数据集为基础、翻成哪种语言，并借助哪类嵌入的相似度处理译文中的问答错位和多答案现象；另一项面向基于LLM的互动戏剧的研究，其标题所指的目标是什么？",
    "answer": "AmaSQuAD是把SQuAD 2.0翻译成阿姆哈拉语的数据集，并使用基于微调BERT的嵌入计算余弦相似度来应对翻译后问题与答案错位及多个答案实例的问题；互动戏剧研究的目标是增强基于LLM的互动戏剧的沉浸感与能动性。",
    "quote1": "creation of the AmaSQuAD dataset, a translation of SQuAD 2.0 into Amharic",
    "quote2": "Towards Enhanced Immersion and Agency for LLM-based Interactive Drama"
  },
  {
    "pid": "AR148",
    "usable": true,
    "query": "对链接预测进行规则方法与深度学习方法的系统比较时，KBGAT依靠什么结构联合编码局部邻域中的实体和关系特征；另一个开源框架为帮助从业者挑选面向对齐任务的LLM裁判，能够评估、比较和可视化哪些方面，并考察提示模板会产生什么影响？",
    "answer": "KBGAT是借助多头注意力联合编码局部邻域中实体和关系特征的图神经网络模型；开源框架可评估、比较和可视化LLM裁判的可靠性与对齐程度，并考察不同提示模板对裁判可靠性的影响。",
    "quote1": "KBGAT, a graph neural network model that leverages multi-head attention to jointly encode both entity and relation features",
    "quote2": "open-source framework to evaluate, compare, and visualize the reliability and alignment of LLM judges"
  },
  {
    "pid": "AR149",
    "usable": true,
    "query": "一项以“需要时才思考”为标题的研究关注哪类自适应思维链学习；在检索流程中，轻量预检索变换使Recall提升多少，随后重排又使nDCG@10提升多少，并带来哪些其他排序指标收益？",
    "answer": "该研究关注自适应思维链学习；轻量预检索变换将Recall提高20.61%，随后重排使nDCG@10提高33.88%、MRR提高29.92%、MAP@10提高29.98%，被视为解锁下游排序器的低成本干预。",
    "quote1": "Think When You Need: Self-Adaptive Chain-of-Thought Learning",
    "quote2": "lightweight pre-retrieval transformation improves Recall by 20.61%. Subsequent reranking improves nDCG@10 by 33.88%"
  },
  {
    "pid": "AR150",
    "usable": true,
    "query": "KGRAG-Ex这类检索增强生成系统为何要引入知识图谱，以改善哪些与透明检索和可解释推理有关的问题；面向3D视觉语言学习的3D-CoT基准，其分层思维链标注覆盖哪些能力，并用于比较哪两类标注方式？",
    "answer": "知识图谱以结构化、语义丰富的实体及其关系表示提供透明检索路径和可解释推理，用来应对尤其是非结构化文本检索中的可解释性挑战；3D-CoT基准的分层标注覆盖形状识别、功能推断和因果推理，并用于比较思维链结构化标注与标准文本标注。",
    "quote1": "structured, semantically rich representations of entities and their relationships",
    "quote2": "3D-CoT Benchmark, a dataset with hierarchical CoT annotations covering shape recognition, functional inference, and causal reasoning."
  },
  {
    "pid": "AR151",
    "usable": true,
    "query": "大语言模型用于评估自然语言生成任务时，在权衡不同主题重要性方面存在什么缺陷，所提出的提示设计机制意在解决什么；检索系统采用低精度计算相关性分数时，为何会因并列分数及排序决断而产生评估波动，所提议的评测协议如何应对？",
    "answer": "这类评估者难以适当权衡不同主题的重要性，往往强调次要细节而低估关键信息并造成误导，提示设计机制即为解决这一局限并提供案例；低精度会因粒度降低产生虚假并列，使结果随并列处理方式大幅波动、评估可靠性下降，所提协议旨在减少分数波动。",
    "quote1": "inability to appropriately weigh the importance of different topics",
    "quote2": "spurious ties due to the reduced granularity. This introduces high variability in the results based on tie resolution"
  },
  {
    "pid": "AR152",
    "usable": true,
    "query": "一项聚焦任务型对话系统情感智能的研究，在架构之外还强调哪些表示与优化层面；另一项以“黏附于均值”为题的研究，要在文本嵌入模型中检测什么问题？",
    "answer": "前者强调架构、表示与优化；后者旨在检测文本嵌入模型中的黏性词元（sticky tokens）。",
    "quote1": "Emotionally Intelligent Task-oriented Dialogue Systems: Architecture, Representation, and Optimisation",
    "quote2": "Sticking to the Mean: Detecting Sticky Tokens in Text Embedding Models"
  },
  {
    "pid": "AR153",
    "usable": true,
    "query": "一项用Llama 3.3 70B考察大五人格线性方向能否用于探测和引导模型行为的研究，构造了多少个虚构角色及其特质分数，并借助什么问卷采样隐藏激活；GOProteinGNN为增强蛋白质语言模型，在生成哪一层面的表示时融入蛋白质知识图谱信息，并覆盖哪些范围？",
    "answer": "该研究生成406个虚构角色及其大五人格特质分数，并用Alpaca问卷中的问题提示模型以采样隐藏激活；GOProteinGNN在生成氨基酸层面表示时融入蛋白质知识图谱信息，并兼顾单个氨基酸和整个蛋白两个层面。",
    "quote1": "we generate descriptions of 406 fictional characters and their Big Five trait scores.",
    "quote2": "integrating protein knowledge graph information during the creation of amino acid level representations"
  },
  {
    "pid": "AR154",
    "usable": true,
    "query": "UniMixer-V2的标题表明它要协同扩展推荐系统中的哪两类建模；而在真实、开放式的LLM裁判任务中，经校准的最先进评估器能否保持与人类判断一致，研究观察到了怎样的表现？",
    "answer": "UniMixer-V2协同扩展推荐系统中的特征交互与序列建模；关于LLM裁判，现有校准主要针对狭窄且结构良好的基准，在真实开放任务中其泛化性并不清楚，而经校准的最先进评估器常在这些设置下失败，表现出较弱甚至负面的效果。",
    "quote1": "UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders",
    "quote2": "SOTA calibrated evaluators often fail in these settings, exhibiting weak or even negat"
  }
]
