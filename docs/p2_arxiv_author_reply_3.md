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
> ===== AR029 =====
> [文本1]
> he scenarios of complex queries such as \emph{negative-constraint queries}, their retrieval performance could be catastrophic. To address the issue, we propose a neuro-symbolic information retrieval method, namely \textbf{NS-IR}, that leverages first-order logic (FOL) to optimize the embeddings of naive natural language by considering the \emph{logical consistency} between queries and documents. Specifically, we introduce two novel techniques, \emph{logic alignment} and \emph{connective constrai
> [文本2]
> licly available to the research community.
> 
> ===== AR030 =====
> [文本1]
> n remain underexplored. Therefore, in this work, we present a systematic investigation of this issue by examining five popular factuality benchmarks and eight LLMs released across different years. An up-to-date fact retrieval pipeline and three metrics are tailored to quantify benchmark aging and its impact on LLM factuality evaluation. Experimental results and analysis illustrate that a considerable portion of samples in the widely used factuality benchmarks are outdated, leading to unreliable
> [文本2]
> Zero-RAG: Towards Retrieval-Augmented Generation with Zero Redundant Knowledge
> 
> ===== AR031 =====
> [文本1]
> The o1 system card identifies the o1 models as the most robust within OpenAI, with their defining characteristic being the progression from rapid, intuitive thinking to slower, more deliberate reasoning. This observation motivated us to investigate the influence of System-2 thinking patterns on model safety. In our preliminary research, we conducted safety evaluations of the o1 model, including complex jailbreak attack scenarios using adversarial natural language prompts and mathematical encodin
> [文本2]
> M3TQA: Massively Multilingual Multitask Table Question Answering
> 
> ===== AR032 =====
> [文本1]
> unded to their plan, plans are equally likely to contain hallucinations compared to summaries. As a result, the plan-guided summaries are just as unfaithful as those from models without planning. Our work serves as a cautionary tale to plan-guided approaches to summarization, especially for long, complex domains such as narrative texts. Code available at this https URL
> [文本2]
> ing APIs on a Kinyarwanda agricultural retrieval benchmark. By adopting this retrieval strategy, we believe that practitioners in other low-resource settings can not only achieve reliable RAG systems but also deploy solutions that are more cost-effective.
> 
> ===== AR033 =====
> [文本1]
> The ability of Large Language Models (LLMs) to precisely follow complex and fine-grained lexical instructions is a cornerstone of their utility and controllability. However, evaluating this capability remains a significant challenge. Current methods either rely on subjective and costly human evaluation or on automated LLM-as-a-judge systems, which suffer from inherent biases and unreliability. Existing programmatic benchmarks, while objective, often lack the expressiveness to test intricate, com
> [文本2]
> Beyond Content Relevance: Evaluating Instruction Following in Retrieval Models
> 
> ===== AR034 =====
> [文本1]
> spondence recovery. With shared Qwen embeddings, global dynamic programming (DP) and restricted Vecalign reach 97.98% and 98.18% exact-link recall, compared with 23.65% for verse-number matching. With LaBSE, DP and restricted Bertalign reach 98.33% and 97.96%, respectively. Modern Marathi explanations improve Qwen-based alignment, while translating them provides no demonstrated additional benefit for DP. A fixed-hypothesis reference-substitution analysis finds large score changes with a weak heu
> [文本2]
> tary LLMs. In particular, pointwise Jev shows a clear advantage over the evaluated proprietary pointwise LLMs on reasoning-intensive retrieval tasks. These findings establish Jev as a viable reranker, with its effectiveness depending on both the ranking formulation and the retrieval scenario.
> 
> ===== AR035 =====
> [文本1]
> Interpretable LLMs for Credit Risk: A Systematic Review and Taxonomy
> [文本2]
> A Theoretical Framework for OOD Robustness in Transformers using Gevrey Classes
> 
> ===== AR036 =====
> [文本1]
> In-context learning (ICL) is an important yet not fully understood ability of pre-trained large language models (LLMs). It can greatly enhance task performance using a few examples, termed demonstrations, without fine-tuning. Although effective in question answering, ICL often underperforms in long-form generation tasks such as summarization. Under appropriately realistic assumptions, we empirically and theoretically show that ICL demonstrations alone are insufficient to teach LLMs the task lang
> [文本2]
> y loss}, offering theoretical insight into widely observed phenomena such as stage-wise learning dynamics and emergent phase transitions. These insights are further supported by numerical experiments that illustrate the learning dynamics of $n$-grams, characterized by discrete transitions between near-stationary solutions.
> 
> ===== AR037 =====
> [文本1]
> ight-fold compared to structured CoT prompting. Our findings show that domain-aligned structured prompts not only improve performance and reduce inference costs but also yield more interpretable and expert-aligned reasoning traces.
> [文本2]
> Pessimism Principle Can Be Effective: Towards a Framework for Zero-Shot Transfer Reinforcement Learning
> 
> ===== AR038 =====
> [文本1]
> ving accuracy in linguistic benchmarks while maintaining lower computational overhead. Comparative analysis across multiple domains highlights the ability of hierarchical embeddings to retain contextual consistency, particularly in specialized language applications where structured lexical alignment is essential. Statistical assessments further demonstrate that hierarchical embeddings exhibit enhanced robustness under perturbation conditions, ensuring that linguistic structures remain stable acr
> [文本2]
> . The framework proceeds to generate graded summaries based on relevance scores, which guide the large language model in producing complete news articles following professional journalistic standards. Through this methodical approach, ScoreRAG aims to significantly improve the accuracy, coherence, informativeness, and professionalism of generated news articles while maintaining stability and consistency throughout the generation process. The code and demo are available at: this https URL.
> 
> ===== AR039 =====
> [文本1]
> Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning
> [文本2]
> Large language models (LLMs) pre-trained predominantly on English text exhibit surprising multilingual capabilities, yet the mechanisms driving cross-lingual generalization remain poorly understood. This work investigates how the alignment of representations for text written in different languages correlates with LLM performance on natural language understanding tasks and translation tasks, both at the language and the instance level. For this purpose, we introduce cross-lingual alignment metric
> 
> ===== AR040 =====
> [文本1]
> Fine-tuning multilingual foundation models on specific languages often induces catastrophic forgetting, degrading performance on languages unseen in fine-tuning. While this phenomenon is widely-documented, the literature presents fragmented results about when forgetting occurs. To address this ambiguity, we conduct a systematic empirical study using machine translation as a testbed to identify the conditions that trigger catastrophic forgetting in multilingual fine-tuning. Through controlled exp
> [文本2]
> LongEval at CLEF 2025: Longitudinal Evaluation of IR Model Performance
> 
> ===== AR041 =====
> [文本1]
> ptimization. The latent representation captures vital signal integrity features, offering a fast alternative to direct eye diagram analysis during optimization, while the reinforcement learning agent derives optimal equalizer settings without explicit system models. Applied to industry-standard Dynamic Random Access Memory waveforms, the method achieved significant eye-opening window area improvements: 42.7\% for cascaded Continuous-Time Linear Equalizer and Decision Feedback Equalizer structure
> [文本2]
> econstructs the exact input text from hidden activations, establishing linear-time guarantees and demonstrating exact invertibility in practice. Overall, our work establishes injectivity as a fundamental and exploitable property of language models, with direct implications for transparency, interpretability, and safe deployment.
> 
> ===== AR042 =====
> [文本1]
> on. Using three different IR tasks we have used such randomness to examine a range of traditional statistical learning models and transformer-based learning models. While the statistical models are stable, the transformer models show huge variation as seeds are changed. In 9 of 11 cases the F1-scores (in the range 0.0--1.0) had a standard deviation of over 0.075; while 7 of 11 precision values (also in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differe
> [文本2]
> The first open machine translation system for the Chechen language

---

## 顾问答复

[
  {
    "pid": "AR029",
    "usable": false,
    "reason": "第二段只有“licly available to the research community.”这一缺少主语的句尾片段，无法确定被公开的对象，也就无法构造同时依赖两段可核验事实的自然问题。"
  },
  {
    "pid": "AR030",
    "usable": true,
    "query": "一项考察事实性评测基准老化的系统调查覆盖了多少个事实性基准、多少个不同年份发布的大模型，并设计了几个指标；另外，以消除知识冗余为目标的检索增强生成方法在标题中叫什么？",
    "answer": "该调查考察了5个热门事实性基准和8个不同年份发布的大模型，并定制了3个指标；以零冗余知识为目标的检索增强生成方法名为“Zero-RAG: Towards Retrieval-Augmented Generation with Zero Redundant Knowledge”。",
    "quote1": "examining five popular factuality benchmarks and eight LLMs released across different years",
    "quote2": "Zero-RAG: Towards Retrieval-Augmented Generation with Zero Redundant Knowledge"
  },
  {
    "pid": "AR031",
    "usable": true,
    "query": "对 o1 模型所做的初步安全评估包含哪些复杂越狱场景；而以 M3TQA 为缩写的方法标题所指向的任务是什么？",
    "answer": "初步安全评估包含使用对抗性自然语言提示和数学编码的复杂越狱攻击场景；M3TQA 指大规模多语言多任务表格问答（Massively Multilingual Multitask Table Question Answering）。",
    "quote1": "including complex jailbreak attack scenarios using adversarial natural language prompts and mathematical encodin",
    "quote2": "M3TQA: Massively Multilingual Multitask Table Question Answering"
  },
  {
    "pid": "AR032",
    "usable": true,
    "query": "在叙事文本这类又长又复杂的领域，计划引导式摘要相比没有计划时是否更忠实或更少幻觉；同时，在 Kinyarwanda 农业检索基准上采用相应的检索策略，能让低资源环境的从业者获得哪两项价值？",
    "answer": "不会：计划与摘要出现幻觉的可能性相当，计划引导式摘要与没有计划的模型一样不忠实。相关检索策略可使低资源环境从业者既获得可靠的 RAG 系统，又部署成本效益更高的方案。",
    "quote1": "the plan-guided summaries are just as unfaithful as those from models without planning",
    "quote2": "can not only achieve reliable RAG systems but also deploy solutions that are more cost-effective"
  },
  {
    "pid": "AR033",
    "usable": true,
    "query": "衡量大模型精确遵循复杂细粒度词汇指令的能力为何仍不容易，现有评估路径在人工评判、自动 LLM 评审和程序化基准上各有何缺陷；此外，一项强调超越内容相关性的研究要在检索模型中评价什么能力？",
    "answer": "人工评估主观且昂贵；自动 LLM-as-a-judge 系统存在固有偏差且不可靠；程序化基准虽客观，却缺乏检验错综复杂指令的表达力。那项研究要在检索模型中评价指令遵循能力（instruction following）。",
    "quote1": "either rely on subjective and costly human evaluation or on automated LLM-as-a-judge systems",
    "quote2": "Beyond Content Relevance: Evaluating Instruction Following in Retrieval Models"
  },
  {
    "pid": "AR034",
    "usable": true,
    "query": "在共享 Qwen 嵌入的对应关系恢复中，动态规划与受限 Vecalign 的精确链接召回率分别达到多少，经文编号匹配又是多少；此外，逐点 Jev 在何种检索任务上优于所评估的专有逐点模型，并被证明可充当什么角色？",
    "answer": "动态规划达到97.98%，受限 Vecalign 达到98.18%，而经文编号匹配为23.65%。逐点 Jev 在推理密集型检索任务上优于所评估的专有逐点大模型，并被确立为可行的重排序器（reranker）。",
    "quote1": "DP and restricted Vecalign reach 97.98% and 98.18% exact-link recall, compared with 23.65% for verse-number matching",
    "quote2": "pointwise Jev shows a clear advantage over the evaluated proprietary pointwise LLMs on reasoning-intensive retrieval tasks"
  },
  {
    "pid": "AR035",
    "usable": true,
    "query": "关于面向信用风险的可解释大模型研究，系统综述与分类法所覆盖的主题是什么；而针对 Transformer 分布外稳健性的理论框架使用了哪类数学对象？",
    "answer": "前者的主题是“可解释大模型用于信用风险：系统综述与分类法”（Interpretable LLMs for Credit Risk: A Systematic Review and Taxonomy）；后者是使用 Gevrey 类的 Transformer 分布外稳健性理论框架。",
    "quote1": "Interpretable LLMs for Credit Risk: A Systematic Review and Taxonomy",
    "quote2": "A Theoretical Framework for OOD Robustness in Transformers using Gevrey Classes"
  },
  {
    "pid": "AR036",
    "usable": true,
    "query": "在适当现实的假设下，ICL 在长文本生成任务上的表现如何，仅靠示例被证明不足以教会大模型什么；另外，有关阶段性学习动态和涌现相变的理论洞见由哪类数值实验支持，这些实验呈现怎样的转移？",
    "answer": "ICL 在摘要等长文本生成任务上常表现不佳；在适当现实的假设下，仅凭 ICL 示例不足以教会模型任务语言。相关理论洞见由 n-gram 学习动态的数值实验支持，这些实验呈现近稳态解之间的离散转移。",
    "quote1": "ICL often underperforms in long-form generation tasks such as summarization",
    "quote2": "offering theoretical insight into widely observed phenomena such as stage-wise learning dynamics and emergent phase transitions"
  },
  {
    "pid": "AR037",
    "usable": true,
    "query": "与结构化 CoT 提示相比，面向特定领域对齐的结构化提示除提高表现和降低推理成本外，还能产生什么样的推理轨迹；另有标题认为哪种原则对零样本迁移强化学习框架可能有效？",
    "answer": "它还能产生更易解释且与专家更一致的推理轨迹；另一项工作认为“悲观原则”（Pessimism Principle）可以有效地服务于零样本迁移强化学习框架。",
    "quote1": "improve performance and reduce inference costs but also yield more interpretable and expert-aligned reasoning traces",
    "quote2": "Pessimism Principle Can Be Effective: Towards a Framework for Zero-Shot Transfer Reinforcement Learning"
  },
  {
    "pid": "AR038",
    "usable": true,
    "query": "层次化嵌入在扰动条件下表现出怎样的稳健性；ScoreRAG 又依据什么生成分级摘要，并借此引导大模型写出符合什么专业标准的完整新闻文章？",
    "answer": "层次化嵌入在扰动条件下表现出增强的稳健性；ScoreRAG 依据相关性分数生成分级摘要，再引导大模型按照专业新闻标准产出完整新闻文章。",
    "quote1": "hierarchical embeddings exhibit enhanced robustness under perturbation conditions",
    "quote2": "generate graded summaries based on relevance scores, which guide the large language model in producing complete news articles"
  },
  {
    "pid": "AR039",
    "usable": true,
    "query": "以“少即是多”为主旨的工作，为提升检索增强生成的推理效率而强调哪种线索选择策略；另一项研究在自然语言理解与翻译两类任务、语言与实例两个层级上考察什么与 LLM 表现的相关性？",
    "answer": "前者强调紧凑线索选择（Compact Clue Selection）；后者考察不同语言文本表示的对齐程度与 LLM 在自然语言理解和翻译任务上表现的相关性，并同时覆盖语言层级和实例层级。",
    "quote1": "Less is More: Compact Clue Selection for Efficient Retrieval-Augmented Generation Reasoning",
    "quote2": "LLM performance on natural language understanding tasks and translation tasks, both at the language and the instance level"
  },
  {
    "pid": "AR040",
    "usable": true,
    "query": "为识别多语言微调中灾难性遗忘的触发条件，这项系统性实证研究用什么任务作测试平台；而一项在 CLEF 2025 举行的纵向评测又针对哪类模型的什么表现进行评价？",
    "answer": "该研究以机器翻译作为测试平台来识别触发条件；CLEF 2025 上的纵向评测关注信息检索模型性能的长期变化（Longitudinal Evaluation of IR Model Performance）。",
    "quote1": "using machine translation as a testbed to identify the conditions that trigger catastrophic forgetting in multilingual fine-tuning",
    "quote2": "LongEval at CLEF 2025: Longitudinal Evaluation of IR Model Performance"
  },
  {
    "pid": "AR041",
    "usable": true,
    "query": "在 DRAM 波形优化中，该方法针对级联的连续时间线性均衡器与决策反馈均衡器结构把眼开窗面积提高了多少；而关于隐藏激活的研究能够从激活中重建什么，并给出了怎样的时间复杂度保证？",
    "answer": "该结构上的眼开窗窗口面积提高了42.7%；关于隐藏激活的研究可从激活中精确重建输入文本，给出线性时间保证，并在实践中证明了精确可逆性。",
    "quote1": "42.7\\% for cascaded Continuous-Time Linear Equalizer and Decision Feedback Equalizer structure",
    "quote2": "econstructs the exact input text from hidden activations, establishing linear-time guarantees"
  },
  {
    "pid": "AR042",
    "usable": true,
    "query": "在三个信息检索任务上改变随机种子时，传统统计模型与 Transformer 模型的稳定性有何差别，Transformer 在多少比例案例中使 F1 与精确率的标准差超过相应阈值；另外，一项介绍首个开放车臣语机器翻译系统的工作，其标题是什么？",
    "answer": "统计模型较稳定，而 Transformer 模型随种子变化波动很大：11个案例中有9个的 F1 标准差超过0.075，11个精确率值中有7个的标准差超过0.125。另一项工作的标题为“The first open machine translation system for the Chechen language”。",
    "quote1": "In 9 of 11 cases the F1-scores (in the range 0.0--1.0) had a standard deviation of over 0.075",
    "quote2": "The first open machine translation system for the Chechen language"
  }
]
