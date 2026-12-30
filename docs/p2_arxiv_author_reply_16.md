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
> ===== AR211 =====
> [文本1]
> individual amino acid level and the entire protein level, enabling a comprehensive and effective learning process through graph-based learning. By doing so, we can capture complex relationships and dependencies between proteins and their functional annotations, resulting in more robust and contextually enriched protein representations. Unlike previous methods, GOProteinGNN uniquely learns the entire protein knowledge graph during training, which allows it to capture broader relational nuances a
> [文本2]
> such anomalous tokens, formally defining them and introducing an efficient detection method, Sticky Token Detector (STD), based on sentence and token filtering. Applying STD to 40 checkpoints across 14 model families, we discover a total of 868 sticky tokens. Our analysis reveals that these tokens often originate from special or unused entries in the vocabulary, as well as fragmented subwords from multilingual corpora. Notably, their presence does not strictly correlate with model size or vocab
> 
> ===== AR212 =====
> [文本1]
> g stage to refine retrieval processes, creating an enhancement loop. Besides, a gradient-guided adaptive weighter is incorporated to dynamically balance the optimization of retrieval and ranking, ensuring synchronized performance improvements. Extensive experiments demonstrate that UniGRF significantly outperforms existing models on benchmark datasets, confirming its effectiveness in facilitating information transfer. Ablation studies and further experiments reveal that UniGRF not only promotes
> [文本2]
> Zero-RAG to tackle these challenges. Specifically, we first propose the Mastery-Score metric to identify redundant knowledge in the RAG corpus to prune it. After pruning, answers to "mastered" questions rely primarily on internal knowledge of the LLM. To better harness the internal capacity, we propose Query Router and Noise-Tolerant Tuning to avoid the irrelevant documents' distraction and thus further improve the LLM's utilization of internal knowledge with pruned corpus. Experimental results
> 
> ===== AR213 =====
> [文本1]
> thin a self-sustaining architecture that autonomously generates, evaluates, and refines ethical scenarios without external supervision. Our empirical results on GPT-4-Turbo and DeepSeek suggest that MoCoP effectively captures longitudinal ethical behavior, revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001) and a near-zero association with response latency (correlation rEL approximately equal to 0). These findings dem
> [文本2]
> onstruct a suite testing nine forms of biased reasoning on seven question-answering tasks, and find that applying BCT to GPT-3.5-Turbo with one bias reduces the rate of biased reasoning by 86\% on held-out tasks. Moreover, this model generalizes to other forms of bias, reducing biased reasoning on held-out biases by an average of 37\%. As BCT generalizes to held-out biases and does not require gold labels, this method may hold promise for reducing biased reasoning from as-of-yet unknown biases a
> 
> ===== AR214 =====
> [文本1]
> We systematize the evolution from classical lexical and early neural models to modern pre-trained (PLM) and large language models (LLMs), covering key paradigms like passage aggregation, hierarchical encoding, efficient attention, and the latest LLM-driven re-ranking and retrieval techniques. Beyond the models, we review domain-specific applications, specialized evaluation resources, and outline critical open challenges such as efficiency trade-offs, multimodal alignment, and faithfulness. This
> [文本2]
> method that can be combined with various prompt-based methods. Extensive experiments on Semantic Textual Similarity (STS) tasks and downstream classification tasks demonstrate that our method can improve the performance of existing prompt-based methods across different LLMs. Our code will be released at this https URL.
> 
> ===== AR215 =====
> [文本1]
> ti-head attention to jointly encode both entity and relation features within local neighborhood structures. To advance this line of research, we introduce \textbf{GCAT} (Graph Collaborative Attention Network), a refined model that enhances context aggregation and interaction between heterogeneous nodes. Experimental results on four widely-used benchmark datasets demonstrate that GCAT not only consistently outperforms rule-based methods but also achieves competitive or superior performance compar
> [文本2]
> Large Language Models (LLMs) have demonstrated remarkable performance across various disciplines and tasks. However, benchmarking their capabilities with multilingual spoken queries remains largely unexplored. In this study, we introduce SpokenNativQA, the first multilingual and culturally aligned spoken question-answering (SQA) dataset designed to evaluate LLMs in real-world conversational settings. The dataset comprises approximately 33,000 naturally spoken questions and answers in multiple la
> 
> ===== AR216 =====
> [文本1]
> ThaiOCRBench: A Task-Diverse Benchmark for Vision-Language Understanding in Thai
> [文本2]
> such as machine compatibility and purchase recency, can lead to marked performance gains over existing sequential baselines. All code is publicly available at this https URL, and the dataset is archived on Zenodo at this https URL.
> 
> ===== AR217 =====
> [文本1]
> From Code Foundation Models to Agents and Applications: A Comprehensive Survey and Practical Guide to Code Intelligence
> [文本2]
> While advances in large language models (LLMs) have greatly improved the quality of synthetic text data in recent years, synthesizing tabular data has received relatively less attention. We address this disparity with Tabby, a simple but powerful post-training modification to the standard Transformer language model architecture, enabling its use for tabular dataset synthesis. Tabby enables the representation of differences across columns using Gated Mixture-of-Experts, with column-specific sets
> 
> ===== AR218 =====
> [文本1]
> reasoning paths. On arithmetic word problems, F-CoT reduces generated tokens by 2-3x while maintaining accuracy comparable to standard zero-shot CoT. These results highlight structured input as a simple yet effective lever for more efficient LLM reasoning.
> [文本2]
> MLAN: Language-Based Instruction Tuning Preserves and Transfers Knowledge in Multimodal Language Models
> 
> ===== AR219 =====
> [文本1]
> While Large Language Models have been used to produce interpretable stock forecasts, they mainly focus on analyzing textual reports but not historical price data, also known as Technical Analysis. This task is challenging as it switches between domains: the stock price inputs and outputs lie in the time-series domain, while the reasoning step should be in natural language. In this work, we introduce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning to pr
> [文本2]
> RealFactBench: A Benchmark for Evaluating Large Language Models in Real-World Fact-Checking
> 
> ===== AR220 =====
> [文本1]
> nd ontologies are increasingly valuable, as they spare the need to retrain models for different tasks using the same data, thereby helping to democratize AI development and enabling sustainable computing.
> In this paper, we present Bio-KGvec2go, an extension of the KGvec2go Web API, designed to generate and serve knowledge graph embeddings for widely used biomedical ontologies. Given the dynamic nature of these ontologies, Bio-KGvec2go also supports regular updates aligned with ontology version r
> [文本2]
> ecution, which promotes greater logical rigor by guiding LLMs to execute reasoning tasks as pseudo-programs. Evaluations on nine public datasets spanning three reasoning tasks reveal significant accuracy gains-ranging from 4.0% to 44.3%-over state-of-the-art methods. Furthermore, tests on four domain-specific datasets demonstrate exceptional accuracy and efficient execution, underscoring its practical applicability and scalability. Our code and data are available at https: //github.com/hustlfy12
> 
> ===== AR221 =====
> [文本1]
> science verification but weakens mathematical step discrimination and code ranking. BalPRM retains the original reward readout and trains low-rank adapters with mathematical replay. Both proportional and tempered sampling largely preserve math discrimination and code ranking on Llama. At a fixed budget, tempered sampling improves first-error F1 in science and code over proportional sampling on both Llama and Qwen. On Qwen, code F1 rises by 29.8 points while step AUROC rises by only 1.2. Tracking
> [文本2]
> xperimental results show that our method achieves consistent performance improvements across various scenarios and experimental settings, demonstrating strong robustness and applicability. Our code and datasets are available at this https URL.
> 
> ===== AR222 =====
> [文本1]
> y and scale. Leveraging this dataset, we empirically show that Large Language Models (LLMs) with few-shot prompting can effectively perform APE, improving upon leading commercial and even proprietary machine translation systems. We believe that this new resource will facilitate the future development and evaluation of APE systems.
> [文本2]
> Enhancing Personalized Multi-Turn Dialogue with Curiosity Reward
> 
> ===== AR223 =====
> [文本1]
> CUTE: A Multilingual Dataset for Enhancing Cross-Lingual Knowledge Transfer in Low-Resource Languages
> [文本2]
> interpretability and reveals the nuanced role of language in price formation.
> 
> ===== AR224 =====
> [文本1]
> Large language models exhibit positional bias -- systematic neglect of information at specific context positions -- yet its interplay with linguistic diversity remains poorly understood. We present a cross-linguistic study across five typologically distinct languages (English, Russian, German, Hindi, Vietnamese), examining how positional bias interacts with model uncertainty, syntax, and prompting. Key findings: (1) Positional bias is model-driven, with language-specific variations -- Qwen2.5-7B
> [文本2]
> erior denoising adapt the same predictor to MASK inputs, continuous states, and clean-token context. SC-dLLM starts each block from discrete masks, refines unresolved predictions through stochastic continuous states, and commits confident predictions to discrete tokens. This semi-continuous process lets unresolved positions retain and revise partial denoising states while completed tokens provide context for further generation. The 7B conversion uses approximately 1.1B additional training tokens

---

## 顾问答复

[
  {
    "pid": "AR211",
    "usable": true,
    "query": "GOProteinGNN在训练中如何利用整个蛋白质知识图谱来获得更丰富的蛋白质表示，而STD在跨14个模型家族的40个检查点上共检测到多少个粘性词元？",
    "answer": "GOProteinGNN在训练期间独特地学习整个蛋白质知识图谱，以捕获蛋白质与其功能注释间更复杂的关系；STD共发现868个粘性词元。",
    "quote1": "GOProteinGNN uniquely learns the entire protein knowledge graph during training",
    "quote2": "Applying STD to 40 checkpoints across 14 model families, we discover a total of 868 sticky tokens."
  },
  {
    "pid": "AR212",
    "usable": true,
    "query": "UniGRF通过哪种加权器来动态平衡检索与排序的优化，而Zero-RAG在剪枝后又引入哪两项机制来避免无关文档干扰并更好利用模型内部知识？",
    "answer": "UniGRF使用梯度引导的自适应加权器动态平衡检索与排序优化；Zero-RAG引入Query Router和Noise-Tolerant Tuning两项机制。",
    "quote1": "a gradient-guided adaptive weighter is incorporated to dynamically balance the optimization of retrieval and ranking",
    "quote2": "we first propose the Mastery-Score metric to identify redundant knowledge in the RAG corpus to prune it."
  },
  {
    "pid": "AR213",
    "usable": true,
    "query": "MoCoP在GPT-4-Turbo和DeepSeek上发现伦理维度与毒性维度之间存在怎样的相关性，而把BCT用于只有一个偏见的GPT-3.5-Turbo时，在留出任务和留出偏见上分别能减少多少有偏推理？",
    "answer": "MoCoP发现伦理与毒性维度存在强负相关，rET为-0.81，p值小于0.001；BCT在留出任务上将有偏推理比例降低86%，在留出偏见上的平均降幅为37%。",
    "quote1": "revealing a strong inverse relationship between ethical and toxicity dimensions (correlation rET = -0.81, p value less than 0.001)",
    "quote2": "applying BCT to GPT-3.5-Turbo with one bias reduces the rate of biased reasoning by 86\\% on held-out tasks."
  },
  {
    "pid": "AR214",
    "usable": true,
    "query": "这项从词法和早期神经模型演进到预训练模型及大语言模型的综述，列举了哪些关键范式？另一个可搭配多种提示方法的技术，在哪些任务上改进了不同大模型的表现？",
    "answer": "综述涵盖段落聚合、层次编码、高效注意力以及大模型驱动的重排与检索等范式；该方法在语义文本相似性任务和下游分类任务上改进了不同大模型上现有提示方法的表现。",
    "quote1": "covering key paradigms like passage aggregation, hierarchical encoding, efficient attention",
    "quote2": "Semantic Textual Similarity (STS) tasks and downstream classification tasks demonstrate that our method can improve"
  },
  {
    "pid": "AR215",
    "usable": true,
    "query": "GCAT在异质节点之间强化了什么，并在多少个常用基准数据集上验证了相对规则方法的优势？SpokenNativQA是首个什么类型的数据集，约包含多少条自然口语问答？",
    "answer": "GCAT强化异质节点之间的上下文聚合与交互，并在四个常用基准数据集上验证了表现；SpokenNativQA是首个多语言、文化对齐的口语问答数据集，约含33,000条自然口语问答。",
    "quote1": "a refined model that enhances context aggregation and interaction between heterogeneous nodes.",
    "quote2": "the first multilingual and culturally aligned spoken question-answering (SQA) dataset"
  },
  {
    "pid": "AR216",
    "usable": true,
    "query": "ThaiOCRBench面向什么语言、哪类理解任务？此外，利用机器兼容性和购买新近度等信息的序列建模研究显示它相对现有顺序基线有何收益，代码与数据集又如何公开？",
    "answer": "ThaiOCRBench是面向泰语视觉语言理解的多样化任务基准；利用机器兼容性和购买新近度等信息可相对现有顺序基线取得明显性能增益，代码在给出的URL公开，数据集归档于Zenodo。",
    "quote1": "ThaiOCRBench: A Task-Diverse Benchmark for Vision-Language Understanding in Thai",
    "quote2": "such as machine compatibility and purchase recency, can lead to marked performance gains over existing sequential baselines."
  },
  {
    "pid": "AR217",
    "usable": true,
    "query": "一篇从代码基础模型延伸到智能体与应用的综合性调查及实践指南，其主题是什么？Tabby作为用于表格数据合成的后训练改造，通过什么结构表示不同列之间的差异？",
    "answer": "该调查面向代码智能；Tabby通过门控混合专家结构表示各列之间的差异，从而支持表格数据集合成。",
    "quote1": "From Code Foundation Models to Agents and Applications: A Comprehensive Survey and Practical Guide to Code Intelligence",
    "quote2": "Tabby enables the representation of differences across columns using Gated Mixture-of-Experts"
  },
  {
    "pid": "AR218",
    "usable": true,
    "query": "F-CoT在算术应用题上把生成的词元数量减少了多少，同时保持了怎样的准确率？MLAN这类基于语言的指令微调，对多模态语言模型中的知识起什么作用？",
    "answer": "F-CoT将生成的词元数量减少2-3倍，同时保持与标准零样本CoT相当的准确率；MLAN式语言指令微调能够保留并迁移多模态语言模型中的知识。",
    "quote1": "On arithmetic word problems, F-CoT reduces generated tokens by 2-3x while maintaining accuracy comparable to standard zero-shot CoT.",
    "quote2": "MLAN: Language-Based Instruction Tuning Preserves and Transfers Knowledge in Multimodal Language Models"
  },
  {
    "pid": "AR219",
    "usable": true,
    "query": "为应对股价输入输出处于时间序列域而推理步骤需要自然语言的跨域切换，VTA组合了哪两类推理？RealFactBench则用于评测大模型在哪类真实世界任务中的表现？",
    "answer": "VTA组合了言语推理与潜在推理；RealFactBench用于评测大语言模型在真实世界事实核查中的表现。",
    "quote1": "we introduce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning",
    "quote2": "RealFactBench: A Benchmark for Evaluating Large Language Models in Real-World Fact-Checking"
  },
  {
    "pid": "AR220",
    "usable": true,
    "query": "Bio-KGvec2go扩展了哪个Web API、为哪些本体生成并提供知识图谱嵌入？另一个把推理任务作为伪程序执行的方法在多少个公开数据集上评估，准确率提升区间及跨多少个领域特定数据集的测试表现如何？",
    "answer": "Bio-KGvec2go扩展KGvec2go Web API，为广泛使用的生物医学本体生成并提供知识图谱嵌入；伪程序式推理方法在九个公开数据集上取得4.0%至44.3%的准确率提升，并在四个领域特定数据集上显示出色准确率与高效执行。",
    "quote1": "an extension of the KGvec2go Web API, designed to generate and serve knowledge graph embeddings for widely used biomedical ontologies.",
    "quote2": "Evaluations on nine public datasets spanning three reasoning tasks reveal significant accuracy gains"
  },
  {
    "pid": "AR221",
    "usable": true,
    "query": "BalPRM保留哪种输出读出并用什么数据训练低秩适配器？相关方法在多种场景与实验设置下呈现出怎样的总体表现，并公开了哪些资源？",
    "answer": "BalPRM保留原始奖励读出，并用数学回放训练低秩适配器；相关方法在各类场景和实验设置中取得一致性能提升，表现出较强稳健性与适用性，代码和数据集在给出的URL公开。",
    "quote1": "BalPRM retains the original reward readout and trains low-rank adapters with mathematical replay.",
    "quote2": "achieves consistent performance improvements across various scenarios and experimental settings"
  },
  {
    "pid": "AR222",
    "usable": true,
    "query": "利用新数据资源时，接受少样本提示的大语言模型可有效完成哪项任务并取得什么效果？面向个性化多轮对话增强的方法名称又强调哪种奖励？",
    "answer": "接受少样本提示的大语言模型可有效执行APE，并能改进领先的商业甚至专有机器翻译系统；个性化多轮对话方法强调好奇心奖励。",
    "quote1": "Leveraging this dataset, we empirically show that Large Language Models (LLMs) with few-shot prompting can effectively perform APE",
    "quote2": "Enhancing Personalized Multi-Turn Dialogue with Curiosity Reward"
  },
  {
    "pid": "AR223",
    "usable": true,
    "query": "CUTE这个多语言数据集旨在促进低资源语言中的哪类知识迁移？关于价格形成的研究又揭示了语言具有怎样的作用？",
    "answer": "CUTE旨在增强低资源语言中的跨语言知识迁移；价格形成研究揭示了语言所起的细致而微妙的作用。",
    "quote1": "CUTE: A Multilingual Dataset for Enhancing Cross-Lingual Knowledge Transfer in Low-Resource Languages",
    "quote2": "interpretability and reveals the nuanced role of language in price formation."
  },
  {
    "pid": "AR224",
    "usable": true,
    "query": "这项跨五种语言的研究在考察位置偏见时关注其与哪些因素的互动，并认为位置偏见由什么驱动？SC-dLLM如何细化未解决预测并提交高置信预测，其7B版本转换大约需要多少额外训练词元？",
    "answer": "研究考察位置偏见与模型不确定性、句法和提示方式的互动，发现位置偏见由模型驱动并具有语言特异性变化；SC-dLLM通过随机连续状态细化未解决预测并把高置信预测提交为离散词元，其7B转换约需11亿额外训练词元。",
    "quote1": "Positional bias is model-driven, with language-specific variations",
    "quote2": "refines unresolved predictions through stochastic continuous states, and commits confident predictions to discrete tokens."
  }
]
