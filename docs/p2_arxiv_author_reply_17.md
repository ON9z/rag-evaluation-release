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
> ===== AR225 =====
> [文本1]
> Large language models (LLMs) integrated with retrieval-augmented generation (RAG) have improved factuality by grounding outputs in external evidence. However, they remain susceptible to unfaithful generation, where outputs contradict retrieved context despite its relevance and accuracy. Existing approaches aiming to improve faithfulness primarily focus on enhancing the utilization of external context, but often overlook the persistent influence of internal parametric knowledge during generation.
> [文本2]
> resentation post-processing techniques. We also test multiple ways of using a general Wikitext dataset to complement BERT's sentence embeddings. All methods are tested on eight Semantic Textual Similarity (STS), six short text clustering, and twelve classification tasks. We also evaluate our representation-shaping techniques on other static models, including random token representations. Proposed representation extraction methods improve the performance on STS and clustering tasks for all models
> 
> ===== AR226 =====
> [文本1]
> The Curse of Depth in Large Language Models
> [文本2]
> oding2Anything, in which code serves as an interface for generation and control. We review representative systems, methods, and benchmarks across seven domains, examining what generated code controls, how it is executed, and how its outcomes are evaluated. Our analysis distinguishes successful execution from task completion and examines whether requirements are preserved across revisions. By bringing these findings together, we aim to clarify what these systems share as a generative paradigm. We
> 
> ===== AR227 =====
> [文本1]
> Seeing Sarcasm Through Different Eyes: Analyzing Multimodal Sarcasm Perception in Large Vision-Language Models
> [文本2]
> To address this challenge, we introduce a novel method called "Guided Attention Map Editing" (GAME), which dynamically adjusts attention maps to improve contextual relevance. During inference, GAME employs a trained classifier to identify attention maps prone to inducing hallucinations and executes targeted interventions. These interventions, guided by gradient-informed "edit directions'', strategically redistribute attention weights across various heads to effectively reduce hallucination. Com
> 
> ===== AR228 =====
> [文本1]
> ure, such as the use of tags; and (3) structured CoT prompting--CoT prompting with explicit instructions or examples that define structured reasoning steps. Previously, FinNLP has primarily focused on prompt engineering with either standard or unstructured CoT prompting. However, structured CoT prompting has received limited attention in prior work. Furthermore, the design of reasoning structures in structured CoT prompting is often based on heuristics from non-domain experts. In this study, we
> [文本2]
> Provenance-Verified Training Signals for Executable Table Reasoning
> 
> ===== AR229 =====
> [文本1]
> that previous methods necessitate the additional procedure to assess the retrieval quality. Notably, RPO is the only RAG-dedicated alignment approach that quantifies the awareness of retrieval relevance in training, overcoming mathematical obstacles. Experiments on four datasets demonstrate that RPO outperforms RAG by 4-10% in accuracy without any extra component, exhibiting its robust generalization.
> [文本2]
> deed learned to reason. We propose tests to measure the reasoning ability of a black-box LLM. By these measures, experiments demonstrate strong reasoning capabilities for assertions with short proofs, which decline with proof complexity. Notably, template transformation improves accuracy even for smaller models, suggesting its effectiveness across model scales.
> 
> ===== AR230 =====
> [文本1]
> raining targets. The resulting curated datasets naturally support both Supervised Fine-Tuning and Reinforcement Learning from Verifiable Rewards. Using the same SFT recipe on a 7B model, BridgeSQL-48k achieves 60.1% average execution accuracy across seven cross-domain benchmarks, surpassing the 58.2% achieved by SynSQL-2.5M; GRPO-based RLVR further raises its performance to 61.7%.
> [文本2]
> Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training
> 
> ===== AR231 =====
> [文本1]
> Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks: Explainable Metrics and Diverse Prompt Templates
> [文本2]
> GraphOracle: A Foundation Model for Knowledge Graph Reasoning
> 
> ===== AR232 =====
> [文本1]
> Rectified Robust Policy Optimization for Model-Uncertain Constrained Reinforcement Learning without Strong Duality
> [文本2]
> mental challenge of defining effective supervision for ensemble ranking, where no single ground-truth signal can fully capture user satisfaction. Moreover, EMER introduces novel sample organization method and transformer-based network architecture to capture the comparative relationships among candidates, which are critical for effective ranking. Additionally, we have proposed an offline-online consistent evaluation system to enhance the efficiency of offline model optimization, which is an esta
> 
> ===== AR233 =====
> [文本1]
> peed without a significant loss of generation quality or additional memory consumption.
> [文本2]
> Psychometrics measures people from their responses but usually describes the materials they respond to by experts' codes or word counts. Named scores derived from text embeddings describe each text on many named coordinates, yet the usual evidence, accurate prediction of item difficulty, reproducibility and correspondence with learners' responses, would remain unchanged if the names were reassigned. This study proposes a framework of three perspectives, Foundation, Interpretation and Application
> 
> ===== AR234 =====
> [文本1]
> e. Given a query, we encode it once and score each candidate document by aggregating top-k query-block similarities with a simple weighted sum, yielding a strong and interpretable block-level relevance signal. To capture dependencies among the selected blocks and suppress redundancy, we introduce Top-k Interaction Refinement (TIR), a lightweight setwise module that applies query-conditioned attention over the top-k blocks and produces a bounded residual correction to block scores. TIR introduces
> [文本2]
> ddress this gap. Our benchmark, MATE, consists of 5.5k evaluation instances featuring visual scenes aligned with their textual representations. To evaluate cross-modal entity linking performance, we design a question-answering task that involves retrieving one attribute of an object in one modality based on a unique attribute of that object in another modality. We evaluate state-of-the-art Vision-Language Models (VLMs) and humans on this task, and find that VLMs struggle significantly compared t
> 
> ===== AR235 =====
> [文本1]
> nal retrieval mechanisms, allowing them to access up-to-date and contextually relevant knowledge. However, as LLMs themselves continue to advance in scale and capability, the relative advantages of traditional RAG frameworks have become less pronounced and necessary. Here, we present a comprehensive review of RAG, beginning with its overarching objectives and core components. We then analyze the key challenges within RAG, highlighting critical weakness that may limit its effectiveness. Finally,
> [文本2]
> principles approaches to reasoning alignments and prompting robustness. We release our perturbation datasets and evaluation framework to promote further research in trustworthy and resilient LLM reasoning.
> 
> ===== AR236 =====
> [文本1]
> and provides heuristic control to guide the process. Furthermore, by integrating neural networks with libraries and introducing a Neural Network Feedback Control (NNFC) mechanism, our approach modularizes synthesis and mitigates the impact of neural network mispredictions. Experiments on relational and symbolic synthesis tasks show that CoL significantly enhances the efficiency and reliability of DSL program synthesis across multiple metrics. Specifically, CoL improves accuracy by 70% while red
> [文本2]
> Large Language Models (LLMs) are increasingly used to evaluate information retrieval (IR) systems, generating relevance judgments traditionally made by human assessors. Recent empirical studies suggest that LLM-based evaluations often align with human judgments, leading some to suggest that human judges may no longer be necessary, while others highlight concerns about judgment reliability, validity, and long-term impact. As IR systems begin incorporating LLM-generated signals, evaluation outcome
> 
> ===== AR237 =====
> [文本1]
> Text embeddings, i.e. vector representations of entire texts, play an important role in many NLP applications, such as retrieval-augmented generation, clustering, or visualizing collections of texts for data exploration. Currently, top-performing embedding models are derived from pre-trained language models via supervised contrastive fine-tuning. This fine-tuning strategy relies on an external notion of similarity and annotated data for generation of positive pairs. Here we study self-supervised
> [文本2]
> BenchMAX: A Comprehensive Multilingual Evaluation Suite for Large Language Models
> 
> ===== AR238 =====
> [文本1]
> se HERGC, a flexible Heterogeneous Experts Representation and Generative Completion framework for MMKGs. HERGC first deploys a Heterogeneous Experts Representation Retriever that enriches and fuses multimodal information and retrieves a compact candidate set for each incomplete triple. It then uses a Generative LLM Predictor, implemented via either in-context learning or lightweight fine-tuning, to accurately identify the correct answer from these candidates. Extensive experiments on three stand
> [文本2]
> Large Language Models (LLMs) have revolutionized artificial intelligence, demonstrating remarkable computational power and linguistic capabilities. However, these models are inherently prone to various biases stemming from their training data. These include selection, linguistic, and confirmation biases, along with common stereotypes related to gender, ethnicity, sexual orientation, religion, socioeconomic status, disability, and age. This study explores the presence of these biases within the r

---

## 顾问答复

[
  {
    "pid": "AR225",
    "usable": true,
    "query": "RAG借助外部证据提升事实性，但为何仍可能输出与相关且准确的检索上下文相矛盾的内容，现有方法又忽略了什么？使用通用Wikitext数据补充BERT句子嵌入的表示提取方案，在八项语义文本相似度、六项短文本聚类和十二项分类任务中又改善了哪些任务上的表现？",
    "answer": "生成时内部参数化知识仍会持续施加影响，而现有方法多只关注更好利用外部上下文，因而可能忽略这一点，并在检索内容相关且准确时仍产生与上下文矛盾的输出。表示提取方法在STS和短文本聚类任务上改善了所有被测模型的表现，分类任务不在该改进结论中。",
    "quote1": "they remain susceptible to unfaithful generation, where outputs contradict retrieved context despite its relevance and accuracy.",
    "quote2": "All methods are tested on eight Semantic Textual Similarity (STS), six short text clustering, and twelve classification tasks."
  },
  {
    "pid": "AR226",
    "usable": true,
    "query": "大语言模型研究中有一个题为“大语言模型中的深度诅咒”的议题；另一项把代码当作生成与控制接口的系统综述在七个领域回顾代表性系统、方法和基准时，特别要区分哪两种状态，并检查修订过程中什么是否得以保持？",
    "answer": "前者聚焦的是大语言模型中的深度诅咒议题；后者区分成功执行与任务完成，并检查相关需求在多次修订后是否仍被保留。",
    "quote1": "The Curse of Depth in Large Language Models",
    "quote2": "Our analysis distinguishes successful execution from task completion and examines whether requirements are preserved across revisions."
  },
  {
    "pid": "AR227",
    "usable": true,
    "query": "一项题为“透过不同视角看讽刺”的工作分析大型视觉-语言模型的多模态讽刺感知；GAME方法在推理时则用什么识别易诱发幻觉的注意力图，并按照何种编辑方向重新分配不同注意力头的权重以减轻幻觉？",
    "answer": "该工作分析的是大型视觉-语言模型对多模态讽刺的感知。GAME在推理时用训练好的分类器找出易导致幻觉的注意力图，并依据由梯度信息给出的“编辑方向”实施定向干预，把注意力权重跨不同注意力头重新分配，从而降低幻觉。",
    "quote1": "Seeing Sarcasm Through Different Eyes: Analyzing Multimodal Sarcasm Perception in Large Vision-Language Models",
    "quote2": "GAME employs a trained classifier to identify attention maps prone to inducing hallucinations and executes targeted interventions."
  },
  {
    "pid": "AR228",
    "usable": true,
    "query": "在FinNLP的提示工程里，结构化思维链提示此前得到的关注如何，其推理结构设计通常依据谁的经验？面向可执行表格推理的方法则提供何种训练信号？",
    "answer": "此前研究主要集中于标准或非结构化思维链提示，结构化思维链提示受到的关注有限；其推理结构常依据非领域专家的启发式经验来设计。面向可执行表格推理的方法提供的是经来源验证的训练信号。",
    "quote1": "Furthermore, the design of reasoning structures in structured CoT prompting is often based on heuristics from non-domain experts.",
    "quote2": "Provenance-Verified Training Signals for Executable Table Reasoning"
  },
  {
    "pid": "AR229",
    "usable": true,
    "query": "RPO为什么不需要额外组件就能把准确率比RAG提高4%到10%，并具有怎样的泛化表现？衡量黑箱大模型推理能力的测试中，短证明的断言与证明复杂度上升后的表现有什么差别，哪种变换还能提升较小模型的准确率？",
    "answer": "RPO在训练阶段直接量化对检索相关性的意识并克服相关数学障碍，因此无需额外组件就能比RAG取得4%到10%的准确率提升，并表现出较强泛化性。黑箱推理测试显示，短证明断言上的推理能力较强，且会随证明复杂度上升而下降；模板变换还能提升准确率，对较小模型也有效。",
    "quote1": "Experiments on four datasets demonstrate that RPO outperforms RAG by 4-10% in accuracy without any extra component",
    "quote2": "experiments demonstrate strong reasoning capabilities for assertions with short proofs, which decline with proof complexity."
  },
  {
    "pid": "AR230",
    "usable": true,
    "query": "BridgeSQL-48k在7B模型上使用同一SFT方案，于七项跨域基准上达到多少平均执行准确率、超过SynSQL-2.5M的多少，并在GRPO式RLVR后提高到多少？长序列Transformer训练中又是什么局部依赖会诱发注意力logit爆炸和训练不稳定？",
    "answer": "BridgeSQL-48k的平均执行准确率为60.1%，超过SynSQL-2.5M的58.2%；经GRPO式RLVR进一步提高到61.7%。在长序列Transformer训练中，密集局部依赖会诱发注意力logit爆炸和训练不稳定。",
    "quote1": "BridgeSQL-48k achieves 60.1% average execution accuracy across seven cross-domain benchmarks",
    "quote2": "Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training"
  },
  {
    "pid": "AR231",
    "usable": true,
    "query": "一项工作系统评估大模型充当裁判时在何种对齐任务中的表现，并关注可解释指标和多样提示模板；GraphOracle作为基础模型又面向哪类推理任务？",
    "answer": "前者评估的是大模型作为裁判在LLM对齐任务中的表现；GraphOracle面向知识图谱推理。",
    "quote1": "Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks: Explainable Metrics and Diverse Prompt Templates",
    "quote2": "GraphOracle: A Foundation Model for Knowledge Graph Reasoning"
  },
  {
    "pid": "AR232",
    "usable": true,
    "query": "针对没有强对偶性的模型不确定约束强化学习，一项研究提出哪种修正鲁棒策略优化方法？面对集成排序中不存在单一真值信号能完整反映用户满意度的问题，EMER引入怎样的样本组织方式和网络架构来捕捉候选间的比较关系，还提出了什么评价系统？",
    "answer": "前者提出修正鲁棒策略优化。EMER引入新的样本组织方法和基于Transformer的网络架构来捕捉候选间的比较关系，并提出离线—在线一致的评测系统以提高离线模型优化效率。",
    "quote1": "Rectified Robust Policy Optimization for Model-Uncertain Constrained Reinforcement Learning without Strong Duality",
    "quote2": "EMER introduces novel sample organization method and transformer-based network architecture"
  },
  {
    "pid": "AR233",
    "usable": true,
    "query": "有方法声称能在不显著损失生成质量且不增加额外内存消耗的情况下提升哪项性能？用文本嵌入导出的命名分数描述材料时，即使这些坐标名称被重新分配，对题目难度的准确预测、可复现性以及与学习者回答的对应性等证据会怎样，该研究又提出哪三个观察视角？",
    "answer": "该方法声称提升的是速度。即使命名坐标被重新分配，对题目难度的准确预测、可复现性以及与学习者回答的对应性等证据仍会保持不变；研究提出的三个视角是Foundation、Interpretation和Application。",
    "quote1": "without a significant loss of generation quality or additional memory consumption.",
    "quote2": "accurate prediction of item difficulty, reproducibility and correspondence with learners' responses"
  },
  {
    "pid": "AR234",
    "usable": true,
    "query": "一种查询—文档匹配方案先只编码查询一次，再如何聚合前k个查询块相似度以形成可解释的块级相关性信号，并让TIR对这些块做什么？MATE基准包含多少条视觉场景与文本表示对齐的评测实例，并设计成怎样的问答任务来检验跨模态实体链接？",
    "answer": "该方案用简单加权和聚合前k个查询块相似度，为候选文档打分并得到块级相关性信号；TIR在这些块上施加查询条件注意力，并产生有界的残差修正。MATE包含5.5k个评测实例，其问答任务要求根据一个模态中物体的唯一属性，到另一个模态中检索该物体的某个属性，以检验跨模态实体链接；视觉-语言模型在该任务上明显落后于人类。",
    "quote1": "we encode it once and score each candidate document by aggregating top-k query-block similarities with a simple weighted sum",
    "quote2": "Our benchmark, MATE, consists of 5.5k evaluation instances featuring visual scenes aligned with their textual representations."
  },
  {
    "pid": "AR235",
    "usable": true,
    "query": "一项综述注意到随着大模型自身规模和能力增强，传统RAG的相对优势已不那么突出，因而计划从哪些总体目标与核心组成入手梳理RAG，并分析哪些关键挑战和弱点？关于推理对齐原则与提示鲁棒性的研究又发布了什么，以推动可信且有韧性的大模型推理研究？",
    "answer": "该综述从RAG的总体目标和核心组件入手梳理，并分析其中的关键挑战和可能限制其效果的严重弱点。相关研究发布了扰动数据集和评测框架，以推动可信且具韧性的大模型推理研究。",
    "quote1": "Here, we present a comprehensive review of RAG, beginning with its overarching objectives and core components.",
    "quote2": "We release our perturbation datasets and evaluation framework to promote further research in trustworthy and resilient LLM reasoning."
  },
  {
    "pid": "AR236",
    "usable": true,
    "query": "CoL通过整合神经网络与库并引入什么机制来模块化合成、减轻网络误预测影响，在关系与符号合成任务上又把准确率提高了多少？当大模型日益用于生成检索相关性判断时，除了与人工判断一致的观点，还有哪些关于判断可靠性和长期影响的担忧？",
    "answer": "CoL引入神经网络反馈控制（NNFC）机制来模块化合成并减轻误预测影响，准确率提高了70%。围绕大模型生成检索相关性判断，除与人工判断较为一致的观点外，还存在对判断可靠性、有效性及长期影响的担忧。",
    "quote1": "by integrating neural networks with libraries and introducing a Neural Network Feedback Control (NNFC) mechanism",
    "quote2": "others highlight concerns about judgment reliability, validity, and long-term impact."
  },
  {
    "pid": "AR237",
    "usable": true,
    "query": "当前表现最好的文本嵌入模型通常通过对预训练语言模型做哪类微调得到，这种策略依赖怎样的相似性判断和什么数据来生成正例？BenchMAX这个综合多语言评测套件又是面向何种模型提出的？",
    "answer": "顶尖文本嵌入模型通常通过监督对比微调从预训练语言模型得到；这种策略依赖外部的相似性概念以及标注数据来生成正例对。BenchMAX是面向大语言模型的综合多语言评测套件。",
    "quote1": "Currently, top-performing embedding models are derived from pre-trained language models via supervised contrastive fine-tuning.",
    "quote2": "BenchMAX: A Comprehensive Multilingual Evaluation Suite for Large Language Models"
  },
  {
    "pid": "AR238",
    "usable": true,
    "query": "HERGC补全多模态知识图谱中的不完整三元组时，检索器先为每个三元组取出怎样的候选集，随后由哪种生成式预测器从候选中找正确答案，其实现方式有哪些？大模型因训练数据可能带有选择、语言、确认等偏差及多类刻板印象，这项研究关注的刻板印象涉及哪些群体属性？",
    "answer": "检索器先为每个不完整三元组取出一个紧凑的候选集；随后由生成式LLM预测器从候选中识别正确答案，其实现可通过上下文学习或轻量微调。相关刻板印象涉及性别、族裔、性取向、宗教、社会经济地位、残障和年龄。",
    "quote1": "retrieves a compact candidate set for each incomplete triple",
    "quote2": "along with common stereotypes related to gender, ethnicity, sexual orientation, religion, socioeconomic status, disability, and age."
  }
]
