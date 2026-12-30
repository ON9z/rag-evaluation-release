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
> ===== AR001 =====
> [文本1]
> The application of Reinforcement Learning with Verifiable Rewards (RLVR) to mathematical and coding domains has demonstrated significant improvements in the reasoning and problem-solving abilities of Large Language Models. Despite its success in single generation problem solving, the reinforcement learning fine-tuning process may harm the model's exploration ability, as reflected in decreased diversity of generations and a resulting degradation of performance during Best-of-N sampling for large
> [文本2]
> e representing the explicit semantics and the other representing the implicit semantics. These embeddings coexist in the shared space, enabling the selection of the desired semantics for specific purposes such as information retrieval and text classification. Experimental results demonstrate that DualCSE can effectively encode both explicit and implicit meanings and improve the performance of the downstream task.
> 
> ===== AR002 =====
> [文本1]
> e Chain-of-Code Collapse, where we systematically investigate the robustness of reasoning LLMs by introducing a suite of semantically faithful yet adversarially structured prompt perturbations. Our evaluation -- spanning 700 perturbed code generations derived from LeetCode-style problems -- applies transformations such as storytelling reframing, irrelevant constraint injection, example reordering, and numeric perturbation. We observe that while certain modifications severely degrade performance
> [文本2]
> , coupled with the complexity of retrieval and re-ranking workflows, makes it challenging for researchers to compare and evaluate different approaches in a consistent environment. While existing toolkits such as Rerankers and RankLLM provide general-purpose reranking pipelines, they often lack the flexibility required for fine-grained experimentation and benchmarking. In response to these challenges, we introduce \textbf{Rankify}, a powerful and modular open-source toolkit designed to unify retr
> 
> ===== AR003 =====
> [文本1]
> nment frameworks. Overall, this method addresses theoretical and practical challenges in reward-based RL alignment for LLMs, paving the way for more robust and adaptable alignment strategies. The code and data can be accessed at: this https URL
> [文本2]
> on over multiple document representations: raw abstracts, extracted triples, and hybrid formats that integrate both. Using a filtered arXiv corpus, we extract relational triples from abstracts and construct four text representations, which we embed using four state-of-the-art transformer models: MiniLM, MPNet, SciBERT, and SPECTER. We evaluate the resulting embeddings with KMeans, GMM, and HDBSCAN for unsupervised clustering, and fine-tune classification models for arXiv subject prediction. Our
> 
> ===== AR004 =====
> [文本1]
> Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation
> [文本2]
> nce on single-phase benchmarks (double integrator and Van der Pol oscillator), then extending to multiphase waypoint navigation variants, and finally tackling a complex multiphase rocket ascent problem that includes atmospheric flight, stage separation, and vacuum operations. Results demonstrate that the transformer-based framework not only matches analytical solutions in simple cases but also effectively learns coherent control policies across dynamically distinct regimes, establishing a founda
> 
> ===== AR005 =====
> [文本1]
> ress this issue, we propose ClueAnchor, a novel framework for enhancing RAG via clue-anchored reasoning exploration and optimization. ClueAnchor extracts key clues from retrieved content and generates multiple reasoning paths based on different knowledge configurations, optimizing the model by selecting the most appropriate reasoning path for the given context through reward-based preference optimization. Experiments show that ClueAnchor significantly outperforms prior RAG baselines in the compl
> [文本2]
> Overview of the ClinIQLink 2025 Shared Task on Medical Question-Answering
> 
> ===== AR006 =====
> [文本1]
> tured data, reaching parity with real data on a nested JSON dataset as well.
> [文本2]
> ing knowledge graphs, a unique tool for biomedical data integration. Then, vector representations are produced using knowledge graph embedding techniques, which are used as inputs for a graph neural network and a multi-layer perceptron. We evaluate the efficacy of our methodology in three settings: single-dataset learning, multi-dataset learning, and transfer learning. The experimental results show that combining gene expression datasets and domain-specific knowledge improves patient diagnosis i
> 
> ===== AR007 =====
> [文本1]
> Existing automatic prompt engineering methods are typically designed for discriminative tasks, where new task prompts are iteratively refined with limited feedback from a single metric reflecting a single aspect. However, these approaches are suboptimal for generative tasks, which require more nuanced guidance beyond a single numeric metric to improve the prompt and optimize multiple aspects of the generated text. To address these challenges, we propose a novel multi-aspect Critique-Suggestion-g
> [文本2]
> y effective for document understanding tasks, where scanned document images must be accurately mapped to their textual content. Our extensive experiments show that AlignVLM achieves state-of-the-art performance compared to prior alignment methods. We provide further analysis demonstrating improved vision-text feature alignment and robustness to noise.
> 
> ===== AR008 =====
> [文本1]
> Language Models (VLMs) and humans on this task, and find that VLMs struggle significantly compared to humans, particularly as the number of objects in the scene increases. Our analysis also shows that, while chain-of-thought prompting can improve VLM performance, models remain far from achieving human-level proficiency. These findings highlight the need for further research in cross-modal entity linking and show that MATE is a strong benchmark to support that progress.
> [文本2]
> ion of similarity and annotated data for generation of positive pairs. Here we study self-supervised fine-tuning and systematically compare the two most well-known augmentation strategies used for fine-tuning text embeddings models. We assess embedding quality on MTEB and additional in-domain evaluations and show that cropping augmentation strongly outperforms the dropout-based approach. We find that on out-of-domain data, the quality of resulting embeddings is substantially below the supervised
> 
> ===== AR009 =====
> [文本1]
> the performance of smaller student models. To overcome this, we propose CoT-Evo, an evolutionary CoT distillation framework. It begins by constructing a diverse pool of reasoning trajectories from multiple LLM thinkers, enriches them with automatically retrieved domain knowledge, and iteratively refines the trajectories using novelty-driven selection, reflective recombination and mutation. The refinement is guided by a fitness function that evaluates answer correctness, coherence, and effective
> [文本2]
> nd simple baseline models.
> 
> ===== AR010 =====
> [文本1]
> sk wherein a Transformer is trained from scratch to internalize a "structured" knowledge graph. The structure enforces relationships between entities of the graph, such that editing a factual association has "trickling effects" on other entities in the graph (e.g., altering X's parent is Y to Z affects who X's siblings' parent is). Through evaluations of edited models and analysis of extracted representations, we show that KE inadvertently affects representations of entities beyond the targeted
> [文本2]
> in a training dataset, validating the final approach in a holdout set. This procedure offers a practical, systematic, and theory-driven method for optimizing LLM prompts in settings where alignment with expert judgment is critical.
> 
> ===== AR011 =====
> [文本1]
> are hard to interpret due to limited semantic information per byte. Local contextualization has proven effective in assigning initial semantics to tokens, improving sentence comprehension. Nevertheless, variations in encoding rules across languages necessitate an adaptive approach for effective contextualization. To this end, we propose Mixture of Contextualization Experts (MoCE), adaptively selecting and mixing attention heads, which are treated as contextualization experts. This enhances the
> [文本2]
> ufficiently large to compete with the grid-sized steps and its large number of simulations, and (b) the estimates of the rewards and costs on these neighbourhoods necessary for a good step-wise parameter adaption are sufficiently accurate. We give an example of a simple fluid-dynamical problem on which the method allows interpretation in the sense of a feature importance scoring.
> 
> ===== AR012 =====
> [文本1]
> hrough extensive experiments on synthetic and language modeling tasks. Our results consistently show that attention-logit growth increases with sequence length, is mitigated by increasing the attention dimension, and is substantially reduced by explicitly modeling dense local dependencies. Furthermore, we show that this growth is driven by the density of local dependencies rather than by locality alone. More broadly, our findings suggest that explicitly modeling dense local dependencies constitu
> [文本2]
> momentum, and gradient clipping affect rankings. The resulting picture is not a monolithic Adam-SGD separation: at a fixed token budget, SGD is inefficient compared to Adam when common batch size values are used; however, while Adam's performance is only marginally affected when reducing the batch size, well-tuned SGD quickly catches up in this regime, drastically shrinking the gap. Interestingly, SignSGD with momentum behaves similarly to Adam as the batch size varies. We revisit existing expla
> 
> ===== AR013 =====
> [文本1]
> d labels, this method may hold promise for reducing biased reasoning from as-of-yet unknown biases and on tasks where ground truth reasoning is unavailable.
> [文本2]
> Optimal Transport-Guided Safety in Temporal Difference Reinforcement Learning
> 
> ===== AR014 =====
> [文本1]
> From Priest to Doctor: Domain Adaptation for Low-Resource Neural Machine Translation
> [文本2]
> ymmetry in the weight matrices, while autoregressive training results in directionality and column dominance. Our theoretical findings are validated across multiple Transformer models - including ModernBERT, GPT, LLaMA3, and Mistral - and input modalities like text, vision, and audio. Finally, we apply these insights by showing that symmetric initialization improves the performance of encoder-only models on language tasks. This mathematical analysis offers a novel theoretical perspective on how

---

## 顾问答复

[
  {
    "pid": "B001",
    "usable": true,
    "query": "在面向数学与编程任务的RLVR微调中，单次生成任务的成功之外出现了什么影响探索能力的问题，并具体如何体现在生成多样性和Best-of-N采样上；DualCSE又是怎样处理显式与隐式语义以服务检索、分类等下游用途的？",
    "answer": "RLVR微调可能损害模型的探索能力，表现为生成多样性下降，并在Best-of-N采样时造成性能退化；DualCSE让分别表示显式与隐式语义的两个嵌入共存于共享空间，从而可按具体用途选择所需语义，同时编码两种含义并提升下游任务表现。",
    "quote1": "may harm the model's exploration ability, as reflected in decreased diversity of generations",
    "quote2": "DualCSE can effectively encode both explicit and implicit meanings and improve the performance of the downstream task."
  },
  {
    "pid": "B002",
    "usable": true,
    "query": "对推理大模型鲁棒性的考察用700个衍生自LeetCode风格问题的受扰动代码生成，测试了哪些提示扰动；为解决检索与重排流程中难以在一致环境下比较评估、现有工具又不够灵活的问题，又提出了什么模块化开源工具包？",
    "answer": "测试的扰动包括故事化重构、无关约束注入、示例重排和数值扰动；提出的Rankify被描述为强大、模块化的开源工具包，用来统一相关流程，并应对检索与重排工作流复杂、现有工具难做细粒度实验和基准测试等问题。",
    "quote1": "applies transformations such as storytelling reframing, irrelevant constraint injection, example reordering, and numeric perturbation",
    "quote2": "they often lack the flexibility required for fine-grained experimentation and benchmarking"
  },
  {
    "pid": "B003",
    "usable": true,
    "query": "奖励式强化学习对齐LLM的方法声称要应对哪两类挑战；在基于过滤后的arXiv语料、从摘要抽取关系三元组并构建四种文本表示的研究中，除使用四类Transformer嵌入模型外，又采用哪三种算法做无监督聚类？",
    "answer": "要应对奖励式强化学习对齐中的理论与实际挑战；无监督聚类使用KMeans、GMM和HDBSCAN。",
    "quote1": "this method addresses theoretical and practical challenges in reward-based RL alignment for LLMs",
    "quote2": "evaluate the resulting embeddings with KMeans, GMM, and HDBSCAN for unsupervised clustering"
  },
  {
    "pid": "B004",
    "usable": true,
    "query": "一项研究要借助什么技术让LLM判断名人的善/恶声誉；另一项基于Transformer的框架在单相基准之外还扩展到多相航点导航及包含大气飞行、级分离和真空操作的多相火箭上升问题，结果表明它具备什么能力？",
    "answer": "前者借助检索增强生成；后者除在简单情形匹配解析解外，还能在动态迥异的运行区间学到连贯控制策略。",
    "quote1": "Good/Evil Reputation Judgment of Celebrities by LLMs via Retrieval Augmented Generation",
    "quote2": "tackling a complex multiphase rocket ascent problem that includes atmospheric flight, stage separation, and vacuum operations"
  },
  {
    "pid": "B005",
    "usable": true,
    "query": "ClueAnchor从检索内容中抽取关键线索并按不同知识配置生成多条推理路径后，通过什么偏好优化来选定当前上下文最合适的路径；ClinIQLink 2025共享任务聚焦的主题是什么？",
    "answer": "通过奖励式偏好优化选择最适合给定上下文的推理路径；ClinIQLink 2025是一项医学问答共享任务。",
    "quote1": "ClueAnchor extracts key clues from retrieved content and generates multiple reasoning paths based on different knowledge configurations",
    "quote2": "Overview of the ClinIQLink 2025 Shared Task on Medical Question-Answering"
  },
  {
    "pid": "B006",
    "usable": true,
    "query": "一项涉及结构化数据的方法在嵌套JSON数据集上达到了与真实数据怎样的关系；另一项用于生物医学数据整合的知识图谱方法，把知识图谱嵌入向量送入哪两类模型，并在结合基因表达数据集与领域知识后对患者诊断显示了什么效果？",
    "answer": "前者在嵌套JSON数据集上也达到与真实数据持平；后者将嵌入向量输入图神经网络和多层感知机，结合基因表达数据集与领域知识可改善患者诊断。",
    "quote1": "reaching parity with real data on a nested JSON dataset as well",
    "quote2": "used as inputs for a graph neural network and a multi-layer perceptron"
  },
  {
    "pid": "B007",
    "usable": true,
    "query": "现有自动提示工程方法为何不适合生成任务，需要超越单一数值指标获得什么；AlignVLM在扫描文档图像映射为文本的文档理解中相较以往对齐方法达到怎样表现，并改善了哪些方面？",
    "answer": "这些方法通常面向判别任务、只靠单一指标反馈迭代，对需要多面向细致指导以优化生成文本多个方面的生成任务并不理想；AlignVLM在文档理解中达到最先进表现，并改善视觉—文本特征对齐及抗噪稳健性。",
    "quote1": "suboptimal for generative tasks, which require more nuanced guidance beyond a single numeric metric to improve the prompt",
    "quote2": "AlignVLM achieves state-of-the-art performance compared to prior alignment methods"
  },
  {
    "pid": "B008",
    "usable": true,
    "query": "在跨模态实体链接任务中，视觉语言模型相对人类表现如何，尤其随场景物体数量增加会怎样；而在文本嵌入模型的自监督微调里，哪种增强策略明显优于基于dropout的方法？",
    "answer": "VLMs相比人类明显吃力，且场景物体数量增加时更突出；cropping增强显著优于dropout-based方法。",
    "quote1": "VLMs struggle significantly compared to humans, particularly as the number of objects in the scene increases",
    "quote2": "cropping augmentation strongly outperforms the dropout-based approach"
  },
  {
    "pid": "B009",
    "usable": false,
    "reason": "其中一段仅剩“nd simple baseline models.”这一残片，无法据此写出自然、自包含且可核验地同时依赖两段内容的问题。",
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": ""
  },
  {
    "pid": "B010",
    "usable": true,
    "query": "让Transformer从零开始内化结构化知识图谱时，修改X的父节点会通过什么结构效应影响X兄弟姐妹的父节点；一种先作训练集相关处理、再到保留集验证并优化LLM提示的方法，适用于什么重视专家判断一致性的场景？",
    "answer": "结构化关系使事实关联编辑产生牵连效应，所以把X的父节点从Y改为Z也会影响X兄弟姐妹的父节点判断；该提示优化方法适合需要与专家判断保持一致的场景，并提供了实用、系统且理论驱动的手段。",
    "quote1": "altering X's parent is Y to Z affects who X's siblings' parent is",
    "quote2": "optimizing LLM prompts in settings where alignment with expert judgment is critical"
  },
  {
    "pid": "B011",
    "usable": true,
    "query": "Mixture of Contextualization Experts为何要自适应选择和混合被视为上下文专家的注意力头；另一项方法需满足哪两方面的条件才能与网格规模步长竞争，并在简单流体动力学问题上可给出何种解释？",
    "answer": "因不同语言的编码规则不同，需要自适应地进行上下文化，MoCE把注意力头当作上下文专家进行自适应选择与混合；另一方法需邻域足够大以匹敌网格步长及大量模拟，并且对这些邻域的奖励与成本估计足够准确以支持逐步参数适配；它在简单流体动力学问题上可作特征重要性评分式解释。",
    "quote1": "adaptively selecting and mixing attention heads, which are treated as contextualization experts",
    "quote2": "estimates of the rewards and costs on these neighbourhoods necessary for a good step-wise parameter adaption are sufficiently accurate"
  },
  {
    "pid": "B012",
    "usable": true,
    "query": "关于注意力logit增长的研究中，增长随序列长度、注意力维度和显式建模稠密局部依赖分别怎样变化，真正驱动因素是局部性本身还是局部依赖密度；在固定token预算并减小批次大小时，Adam性能受何影响，调优后的SGD又会如何追赶，带动量的SignSGD在批次变化时又与哪种优化器相似？",
    "answer": "随序列长度增加而增长，增大注意力维度可缓解，显式建模稠密局部依赖会显著降低；驱动因素是局部依赖密度而非仅有局部性。固定token预算下减小batch，Adam仅受轻微影响，调优后的SGD迅速追上并大幅缩小差距；带动量的SignSGD随batch变化与Adam相似。",
    "quote1": "attention-logit growth increases with sequence length, is mitigated by increasing the attention dimension",
    "quote2": "while Adam's performance is only marginally affected when reducing the batch size, well-tuned SGD quickly catches up in this regime"
  },
  {
    "pid": "B013",
    "usable": true,
    "query": "一种方法对减少由尚未知晓的偏差引发的偏置推理以及应对缺乏推理真值的任务有何潜在价值；另一项结合最优传输来约束时序差分强化学习安全性的研究主题是什么？",
    "answer": "该方法可能有助于减少来自未知偏差的偏置推理，并对无真值推理可用的任务有前景；另一研究主题是Optimal Transport-Guided Safety in Temporal Difference Reinforcement Learning。",
    "quote1": "may hold promise for reducing biased reasoning from as-of-yet unknown biases and on tasks where ground truth reasoning is unavailable",
    "quote2": "Optimal Transport-Guided Safety in Temporal Difference Reinforcement Learning"
  },
  {
    "pid": "B014",
    "usable": true,
    "query": "一项以从牧师到医生为喻的领域适应研究面向哪种低资源翻译任务；另一项Transformer权重分析发现自回归训练会带来什么结构特征，并表明对称初始化能提升哪类模型在语言任务上的表现？",
    "answer": "前者研究低资源神经机器翻译的领域适应；该分析发现自回归训练导致方向性和列主导，并表明对称初始化可提升仅编码器模型在语言任务上的表现。",
    "quote1": "From Priest to Doctor: Domain Adaptation for Low-Resource Neural Machine Translation",
    "quote2": "autoregressive training results in directionality and column dominance"
  }
]
