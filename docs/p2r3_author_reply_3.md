# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是多文档问答出题人，同时负责在输出前做严格自检。下面每条给出两篇同一检索主题下经关联预筛的论文摘要全文（文本1、文本2）。请逐条判断能否出好题：能则 usable=true 并写一个单一自然问句；不能则 usable=false 并说明原因。宁可 usable=false，绝不允许硬造、拼凑或把一篇当背景。所有输出只依据两篇摘要，不引入外部知识。
> 
> 【一、好题必须同时满足】
> 1) 单一自然问句：只问一件事、只有一个疑问焦点；整句恰好一个问号且位于句末。
> 2) 两篇都必需：答案必须同时使用文本1和文本2各自至少一个“承重事实”；两篇事实共同进入答案核心推理（比较、差异、条件、互补或共同推断）。**答案的核心结论不能只由一篇摘要单独支撑；若删除另一篇的事实后核心答案仍完整，必须 usable=false。**
> 3) 不是背景/前提：若删去任一文本后核心问题仍可完整回答，或另一文本只提供背景、动机、定义、铺垫、数据背景、评价指标或泛泛主题，均不算必需。
> 4) 真实关系：两篇必须有明确共同维度、共享问题、直接对照、条件依赖或可验证的互补关系；仅“都关于多模态/问答/LLM/长文本/金融”等宽泛主题不算；不得编造原文没有的因果或优劣关系。
> 5) 不泄漏：问句不得包含 quote 原文、翻译、近义改写、压缩版，也不得把 quote 中的结果数字当前提或把答案先说在问题里。
> 6) 引用合规：quote1/quote2 逐字连续来自对应摘要；去空白后 20–80 个 Unicode 字符，且原文（含空格）长度 ≤100 字符（保证完整落入单一检索分块），来自主要事实（方法机制、结果、条件、对比），不能是标题、作者单位、URL、代码链接、致谢或“code available”等套话；必须位于同一连续片段内。
> 7) 自包含：问句不出现任何来源标签或元话语。
> 
> 【二、单一自然问句硬规则】
> 1) 恰好一个问号（？或?），只能是全句最后一个非空白字符；问号不得出现在句中。
> 2) 问句只能是一句：不得含句号（。）、感叹号（！/!）、分号（；/;）或换行；不得用编号、项目符号、冒号列表组织两个问题。
> 3) 不得把两个独立问题或两个子问用“并/并且/另外/此外/同时/以及/and”等连接；不得写“A如何……？B如何……？”“A有什么特点，B有什么特点？”“第一……第二……”“一方面……另一方面……”。
> 4) “与/和/及”只允许在同一个问句内连接两个比较对象或并列名词（如“A与B在X上有何不同？”），不得用来引出第二个问句。
> 5) 禁止任何标签或元话语：PPxx、P2R2Cxxxx、ARxxx、Bxxx、文本1/文本2/文本一/文本二、A/B、第一篇/第二篇、第一段/第二段、上述/该摘要/本文/文中等。问句必须独立可读。
> 6) 避免“在……背景下/既然……/面对……时/当……时/鉴于……”式长铺垫。只有在该条件本身来自两篇共同事实、且删去后问题无法成立、答案确实同时依赖两篇时，才允许条件从句；否则删掉铺垫，直接问核心关系。
> 7) 禁止伪连接：坏例：既然[文本1的事实]，为什么[文本2的问题]？坏例：在[文本1的背景/数字]下，[文本2的方法]表现如何？坏例：一篇只给定义/动机/背景/评价指标，另一篇给实质答案。
> 8) 问句尽量 20–100 个汉字，不得超过 120 个汉字（不含标点）；不得用逗号堆叠多个主题。
> 
> 【三、both_required 消融（必须逐条在草稿中做）】
> 先写 answer，再分别假设只能看文本1、只能看文本2：若任一单篇即可完整回答核心问句，或把某篇事实从答案中删去核心答案仍完整成立，则 usable=false。answer 里出现两篇内容不等于 both_required；若一篇事实只是在答案开头复述问题前提，而删掉它核心结论仍成立，该篇不算必需。
> 
> 【四、反泄漏规则（零容忍）】
> 1) 不得在问句中包含 quote 原文片段；不得把 quote 翻译成中文、换同义词、压缩成半句、改写成“背景/前提/条件”。只要问句中的某个陈述与 quote 的核心谓词/结论语义一一对应，即使没有逐字重合，也算泄漏。仅点出对象名/主题/比较维度不算泄漏；但若主题短语本身编码了 quote 的机制/结论/结果数字，则算泄漏。
> 2) 不得把 quote 中的结果数字（分数、百分比、倍数、排名、准确率、F1、耗时等）搬进问句当前提或背景。仅用于识别对象所必需的方法名、数据集名、模型名、版本号可保留；但不得同时复述该 quote 的谓词和结论。
> 3) 问句不得直接给出答案、结论或“为什么……还不能……”中的已知理由。问题应让答题者从两篇摘要中读出事实并建立关系，而不是从问题里读到事实。
> 4) 与任一原文去空白后的最长连续公共子串（LCS）不得超过 15 个字符（必要的专有名词本身除外，且专有名词不得带谓词/结果）；不得包含完整 quote（去空白后）。
> 5) 若无法在不翻译/不改写 quote 的情况下提问，必须 usable=false，不要绕行。
> 
> 【五、quote 与 answer 规则】
> 1) quote1 必须逐字连续复制自文本1摘要，quote2 必须逐字连续复制自文本2摘要；只允许忽略空白与换行差异；不得改写、补标点、拼贴、跨句截取；去空白后 20–80 个 Unicode 字符，且原文（含空格）长度 ≤100 字符（确保落单 chunk）。
> 2) quote 必须来自摘要的主要事实，不能是标题、作者单位、URL、代码链接、致谢或套话；必须位于同一句/同一连续片段内。
> 3) quote1/quote2 必须分别是 answer 的承重证据；answer 必须说明两篇事实如何共同回答问句；answer 不得只复述一篇或只复述问题前提。
> 4) answer 只依据两篇摘要，简洁完整，不引入外部知识；不得包含“根据文本1/文本2”等标签。
> 
> 【六、usable=false 条件（满足任一即 false）】
> 1) 无法写出单一自然问句；必须用两个问题、并列子问、编号列举或“并/另外/此外/同时/以及”拼接才能成形。
> 2) 任一单文本消融成立：一篇仅背景/前提/动机/定义/数据背景/评价指标/宽泛主题，另一篇即可完整回答；或答案删去某篇事实仍完整成立。
> 3) 两篇只有宽泛领域重合，没有共同评价维度、共享问题、直接对照或可验证的互补关系；或需要编造原文未支持的因果/优劣/互补关系。
> 4) 无法从两篇各取得 20–80 字符（去空白；原文含空格≤100）、逐字、来自主要事实的 quote；或必须把 quote 翻译/改写成问句才能提问。
> 5) 问句需要外部知识、需要源文本没有的事实、或必须用来源标签才能说清。
> 6) 两篇是同一文档，或文本不完整到无法出题。
> 7) 任何一条硬规则你无法同时满足。
> usable=false 时：query、answer、quote1、quote2 必须为空字符串，note 写明原因（<=60 汉字）。usable=false 是合法结果，不是失败；但不得用 false 逃避本可自然出题的条目。
> 
> 【七、输出 schema 与 pid（严格）】
> 1) 只输出一个 ```json 代码块；代码块前后不得有任何文字、解释、标题或第二个代码块。
> 2) 顶层必须是 JSON 数组；每个输入 `===== RPxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"RP17","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `RPxx`，不得输出 B001、AR001 或编号。
> 5) usable 必须是 JSON 布尔值 true/false，不得输出字符串 "true"/"false"。
> 6) usable=true 时：query/answer/quote1/quote2 必须为非空字符串，note 必须为空字符串；usable=false 时：四个字段为空字符串，note 为非空字符串。
> 7) 不得有注释、尾随逗号、额外键、字段缺失、单对象包裹或 markdown 表格。
> 
> 【八、输出前自检（任何一项不过就改或 usable=false）】
> - 恰好一个问号且在句末；无内部问号/句号/感叹号/分号/换行。
> - 无并列连接词拼接两个疑问；无编号/列表/两段式。
> - 无来源标签、无元话语。
> - 问句不含 quote 原文/翻译/改写/压缩/结果数字；无“既然/在……背景下”式伪连接。
> - 单文本消融：text1-only 与 text2-only 都不能完整回答。
> - quote1/quote2 逐字、去空白 20–80 字符（原文≤100）、单句、主要事实、能支撑 answer。
> - answer 同时使用两篇承重事实，不只是复述前提。
> - schema 7 键、pid 精确、数组完整、布尔值类型正确。
> 
> 下面是本批源文本：
> 
> ===== RP17 =====
> [文本1]
> Pixels to Principles: Probing Intuitive Physics Understanding in Multimodal Language Models
> 
> This paper presents a systematic evaluation of state-of-the-art multimodal large language models (MLLMs) on intuitive physics tasks using the GRASP and IntPhys 2 datasets. We assess the open-source models InternVL 2.5, Qwen 2.5 VL, LLaVA-OneVision, and the proprietary Gemini 2.0 Flash Thinking, finding that even the latest models struggle to reliably distinguish physically plausible from implausible scenarios. To go beyond performance metrics, we conduct a probing analysis of model embeddings, extracting intermediate representations at key processing stages to examine how well task-relevant information is preserved. Our results show that, depending on task difficulty, a critical vision-language misalignment can emerge: vision encoders successfully capture physical plausibility cues, but this information is not effectively utilized by the language model, leading to failures in reasoning. This misalignment suggests that the primary limitation of MLLMs in intuitive physics tasks is not the vision component but the ineffective integration of visual and linguistic information. Our findings highlight vision-language alignment as a key area for improvement, offering insights for future MLLMs development.
> [文本2]
> Decoupled Proxy Alignment: Mitigating Language Prior Conflict for Multimodal Alignment in MLLM
> 
> Multimodal large language models (MLLMs) have gained significant attention due to their impressive ability to integrate vision and language modalities. Recent advancements in MLLMs have primarily focused on improving performance through high-quality datasets, novel architectures, and optimized training strategies. However, in this paper, we identify a previously overlooked issue, language prior conflict, a mismatch between the inherent language priors of large language models (LLMs) and the language priors in training datasets. This conflict leads to suboptimal vision-language alignment, as MLLMs are prone to adapting to the language style of training samples. To address this issue, we propose a novel training method called Decoupled Proxy Alignment (DPA). DPA introduces two key innovations: (1) the use of a proxy LLM during pretraining to decouple the vision-language alignment process from language prior interference, and (2) dynamic loss adjustment based on visual relevance to strengthen optimization signals for visually relevant tokens. Extensive experiments demonstrate that DPA significantly mitigates the language prior conflict, achieving superior alignment performance across diverse datasets, model families, and scales. Our method not only improves the effectiveness of MLLM training but also shows exceptional generalization capabilities, making it a robust approach for vision-language alignment. Our code is available at this https URL.
> 
> ===== RP18 =====
> [文本1]
> Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation
> 
> Retrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to their limited ability to exploit fine-grained inter-document relationships, current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content, which may cause error in the generation results. To address these limitations, we propose an Efficient Dynamic Clustering-based document Compression framework (EDC2-RAG) that utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content. We validate our approach, built upon GPT-3.5-Turbo and GPT-4o-mini, on widely used knowledge-QA and Hallucination-Detection datasets. Experimental results show that our method achieves consistent performance improvements across various scenarios and experimental settings, demonstrating strong robustness and applicability. Our code and datasets are available at this https URL.
> [文本2]
> ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation
> 
> Retrieval-Augmented Generation (RAG) augments Large Language Models (LLMs) with external knowledge to improve factuality. However, existing RAG systems frequently underutilize the retrieved documents, failing to extract and integrate the key clues needed to support faithful and interpretable reasoning, especially in cases where relevant evidence is implicit, scattered, or obscured by noise. To address this issue, we propose ClueAnchor, a novel framework for enhancing RAG via clue-anchored reasoning exploration and optimization. ClueAnchor extracts key clues from retrieved content and generates multiple reasoning paths based on different knowledge configurations, optimizing the model by selecting the most appropriate reasoning path for the given context through reward-based preference optimization. Experiments show that ClueAnchor significantly outperforms prior RAG baselines in the completeness and robustness of reasoning. Further analysis confirms its strong resilience to noisy or partially relevant retrieved content, as well as its capability to identify supporting evidence even in the absence of explicit clue supervision during inference. All codes are available at this https URL.
> 
> ===== RP19 =====
> [文本1]
> R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search
> 
> Chain-of-Thought (CoT) reasoning enhances large language models (LLMs) by enabling step-by-step problem-solving, yet its extension to Long-CoT introduces substantial computational overhead due to increased token length. Existing compression approaches -- instance-level and token-level -- either sacrifice essential local reasoning signals like reflection or yield incoherent outputs. To address these limitations, we propose R1-Compress, a two-stage chunk-level compression framework that preserves both local information and coherence. Our method segments Long-CoT into manageable chunks, applies LLM-driven inner-chunk compression, and employs an inter-chunk search mechanism to select the short and coherent sequence. Experiments on Qwen2.5-Instruct models across MATH500, AIME24, and GPQA-Diamond demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reasoning accuracy. On MATH500, R1-Compress achieves an accuracy of 92.4%, with only a 0.6% drop compared to the Long-CoT baseline, while reducing token usage by about 20%. Source code will be available at this https URL
> [文本2]
> THINK-Bench: Evaluating Thinking Efficiency and Chain-of-Thought Quality of Large Reasoning Models
> 
> Large reasoning models (LRMs) have achieved impressive performance in complex tasks, often outperforming conventional large language models (LLMs). However, the prevalent issue of overthinking severely limits their computational efficiency. Overthinking occurs when models generate excessive and redundant tokens that contribute little to accurate outcomes, especially in simple tasks, resulting in a significant waste of computational resources. To systematically investigate this issue, we introduce Think-Bench, a benchmark designed to evaluate the reasoning efficiency of LRMs. We also propose novel efficiency metrics and conduct a comprehensive evaluation of various LRMs across multiple dimensions, including the reasoning process, outcome quality, and chain-of-thought (CoT) characteristics. Our analysis reveals that most LRMs exhibit overthinking in handling easy questions, generating unnecessarily lengthy reasoning chains. While many LRMs demonstrate high CoT quality, several suffer from low efficiency. We hope that Think-Bench can serve as a robust foundation for advancing research into LRMs.
> 
> ===== RP20 =====
> [文本1]
> Evaluating Judges as Evaluators: The JETTS Benchmark of LLM-as-Judges as Test-Time Scaling Evaluators
> 
> Scaling test-time computation, or affording a generator large language model (LLM) extra compute during inference, typically employs the help of external non-generative evaluators (i.e., reward models). Concurrently, LLM-judges, models trained to generate evaluations and critiques (explanations) in natural language, are becoming increasingly popular in automatic evaluation. Despite judge empirical successes, their effectiveness as evaluators in test-time scaling settings is largely unknown. In this paper, we introduce the Judge Evaluation for Test-Time Scaling (JETTS) benchmark, which evaluates judge performance in three domains (math reasoning, code generation, and instruction following) under three task settings: response reranking, step-level beam search, and critique-based response refinement. We evaluate 10 different judge models (7B-70B parameters) for 8 different base generator models (6.7B-72B parameters). Our benchmark shows that while judges are competitive with outcome reward models in reranking, they are consistently worse than process reward models in beam search procedures. Furthermore, though unique to LLM-judges, their natural language critiques are currently ineffective in guiding the generator towards better responses.
> [文本2]
> SLMEval: Entropy-Based Calibration for Human-Aligned Evaluation of Large Language Models
> 
> The LLM-as-a-Judge paradigm offers a scalable, reference-free approach for evaluating language models. Although several calibration techniques have been proposed to better align these evaluators with human judgment, prior studies focus primarily on narrow, well-structured benchmarks. As a result, it remains unclear whether such calibrations generalize to real-world, open-ended tasks.
> In this work, we show that SOTA calibrated evaluators often fail in these settings, exhibiting weak or even negative correlation with human judgments. To address this, we propose SLMEval, a novel and efficient calibration method based on entropy maximization over a small amount of human preference data. By estimating a latent distribution over model quality and reweighting evaluator scores accordingly, SLMEval achieves strong correlation with human evaluations across two real-world production use cases and the public benchmark. For example, on one such task, SLMEval achieves a Spearman correlation of 0.57 with human judgments, while G-Eval yields a negative correlation. In addition, SLMEval reduces evaluation costs by 5-30x compared to GPT-4-based calibrated evaluators such as G-eval.
> 
> ===== RP21 =====
> [文本1]
> Efficient Long-Document Reranking via Block-Level Embeddings and Top-k Interaction Refinement
> 
> Dense encoders and LLM-based rerankers struggle with long documents: single-vector representations dilute fine-grained relevance, while cross-encoders are often too expensive for practical reranking. We present an efficient long-document reranking framework based on block-level embeddings. Each document is segmented into short blocks and encoded into block embeddings that can be precomputed offline. Given a query, we encode it once and score each candidate document by aggregating top-k query-block similarities with a simple weighted sum, yielding a strong and interpretable block-level relevance signal. To capture dependencies among the selected blocks and suppress redundancy, we introduce Top-k Interaction Refinement (TIR), a lightweight setwise module that applies query-conditioned attention over the top-k blocks and produces a bounded residual correction to block scores. TIR introduces only a small number of parameters and operates on top-k blocks, keeping query-time overhead low. Experiments on long-document reranking benchmarks (TREC DL and MLDR-zh) show that block representations substantially improve over single-vector encoders, and TIR provides consistent additional gains over strong long-document reranking baselines while maintaining practical reranking latency. For example, on TREC DL 2023, NDCG at 10 improves from 0.395 to 0.451 with the same block budget k = 65, using at most 4095 tokens. The resulting model supports interpretability by exposing which blocks drive each document's score and how refinement redistributes their contributions.
> [文本2]
> A Survey of Long-Document Retrieval in the PLM and LLM Era
> 
> The proliferation of long-form documents presents a fundamental challenge to information retrieval (IR), as their length, dispersed evidence, and complex structures demand specialized methods beyond standard passage-level techniques. This survey provides the first comprehensive treatment of long-document retrieval (LDR), consolidating methods, challenges, and applications across three major eras. We systematize the evolution from classical lexical and early neural models to modern pre-trained (PLM) and large language models (LLMs), covering key paradigms like passage aggregation, hierarchical encoding, efficient attention, and the latest LLM-driven re-ranking and retrieval techniques. Beyond the models, we review domain-specific applications, specialized evaluation resources, and outline critical open challenges such as efficiency trade-offs, multimodal alignment, and faithfulness. This survey aims to provide both a consolidated reference and a forward-looking agenda for advancing long-document retrieval in the era of foundation models.
> 
> ===== RP22 =====
> [文本1]
> Rankify: A Comprehensive Python Toolkit for Retrieval, Re-Ranking, and Retrieval-Augmented Generation
> 
> Retrieval, re-ranking, and retrieval-augmented generation (RAG) are critical components of modern natural language processing (NLP) applications in information retrieval, question answering, and knowledge-based text generation. However, existing solutions are often fragmented, lacking a unified framework that easily integrates these essential processes. The absence of a standardized implementation, coupled with the complexity of retrieval and re-ranking workflows, makes it challenging for researchers to compare and evaluate different approaches in a consistent environment. While existing toolkits such as Rerankers and RankLLM provide general-purpose reranking pipelines, they often lack the flexibility required for fine-grained experimentation and benchmarking. In response to these challenges, we introduce \textbf{Rankify}, a powerful and modular open-source toolkit designed to unify retrieval, re-ranking, and RAG within a cohesive framework. Rankify supports a wide range of retrieval techniques, including dense and sparse retrievers, while incorporating state-of-the-art re-ranking models to enhance retrieval quality. Additionally, Rankify includes a collection of pre-retrieved datasets to facilitate benchmarking, available at Huggingface (this https URL). To encourage adoption and ease of integration, we provide comprehensive documentation (this http URL), an open-source implementation on GitHub(this https URL), and a PyPI package for effortless installation(this https URL). By providing a unified and lightweight framework, Rankify allows researchers and practitioners to advance retrieval and re-ranking methodologies while ensuring consistency, scalability, and ease of use.
> [文本2]
> $\text{E}^2\text{Rank}$: Your Text Embedding can Also be an Effective and Efficient Listwise Reranker
> 
> Text embedding models serve as a fundamental component in real-world search applications. By mapping queries and documents into a shared embedding space, they deliver competitive retrieval performance with high efficiency. However, their ranking fidelity remains limited compared to dedicated rerankers, especially recent LLM-based listwise rerankers, which capture fine-grained query-document and document-document interactions. In this paper, we propose a simple yet effective unified framework \text{E}^2\text{Rank}, means Efficient Embedding-based Ranking (also means Embedding-to-Rank), which extends a single text embedding model to perform both high-quality retrieval and listwise reranking through continued training under a listwise ranking objective, thereby achieving strong effectiveness with remarkable efficiency. By applying cosine similarity between the query and document embeddings as a unified ranking function, the listwise ranking prompt, which is constructed from the original query and its candidate documents, serves as an enhanced query enriched with signals from the top-K documents, akin to pseudo-relevance feedback (PRF) in traditional retrieval models. This design preserves the efficiency and representational quality of the base embedding model while significantly improving its reranking performance. Empirically, \textrm{E}^2\text{Rank} achieves state-of-the-art results on the BEIR reranking benchmark and demonstrates competitive performance on the reasoning-intensive BRIGHT benchmark, with very low reranking latency. We also show that the ranking training process improves embedding performance on the MTEB benchmark. Our findings indicate that a single embedding model can effectively unify retrieval and reranking, offering both computational efficiency and competitive ranking accuracy.
> 
> ===== RP23 =====
> [文本1]
> Improving Retrieval-Augmented Generation through Multi-Agent Reinforcement Learning
> 
> Retrieval-augmented generation (RAG) is widely utilized to incorporate external knowledge into large language models, thereby enhancing factuality and reducing hallucinations in question-answering (QA) tasks. A standard RAG pipeline consists of several components, such as query rewriting, document retrieval, document filtering, and answer generation. However, these components are typically optimized separately through supervised fine-tuning, which can lead to misalignments between the objectives of individual components and the overarching aim of generating accurate answers. Although recent efforts have explored using reinforcement learning (RL) to optimize specific RAG components, these approaches often focus on simple pipelines with only two components or do not adequately address the complex interdependencies and collaborative interactions among the modules. To overcome these limitations, we propose treating the complex RAG pipeline with multiple components as a multi-agent cooperative task, in which each component can be regarded as an RL agent. Specifically, we present MMOA-RAG, Multi-Module joint Optimization Algorithm for RAG, which employs multi-agent reinforcement learning to harmonize all agents' goals toward a unified reward, such as the F1 score of the final answer. Experiments conducted on various QA benchmarks demonstrate that MMOA-RAG effectively boost the overall performance of the pipeline and outperforms existing baselines. Furthermore, comprehensive ablation studies validate the contributions of individual components and demonstrate MMOA-RAG can be adapted to different RAG pipelines and benchmarks.
> [文本2]
> After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> 
> Retrieval-augmented generation (RAG) is a promising paradigm, yet its trustworthiness remains a critical concern. A major vulnerability arises prior to generation: models often fail to balance parametric (internal) and retrieved (external) knowledge, particularly when the two sources conflict or are unreliable. To analyze these scenarios comprehensively, we construct the Trustworthiness Response Dataset (TRD) with 36,266 questions spanning four RAG settings. We reveal that existing approaches address isolated scenarios-prioritizing one knowledge source, naively merging both, or refusing answers-but lack a unified framework to handle different real-world conditions simultaneously. Therefore, we propose the BRIDGE framework, which dynamically determines a comprehensive response strategy of large language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies (trust internal/external knowledge, or refuse). Experiments show BRIDGE outperforms baselines by 5-15% in accuracy while maintaining balanced performance across all scenarios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications.
> 
> ===== RP24 =====
> [文本1]
> Chain-of-Thought Tokens are Computer Program Variables
> 
> Chain-of-thoughts (CoT) requires large language models (LLMs) to generate intermediate steps before reaching the final answer, and has been proven effective to help LLMs solve complex reasoning tasks. However, the inner mechanism of CoT still remains largely unclear. In this paper, we empirically study the role of CoT tokens in LLMs on two compositional tasks: multi-digit multiplication and dynamic programming. While CoT is essential for solving these problems, we find that preserving only tokens that store intermediate results would achieve comparable performance. Furthermore, we observe that storing intermediate results in an alternative latent form will not affect model performance. We also randomly intervene some values in CoT, and notice that subsequent CoT tokens and the final answer would change correspondingly. These findings suggest that CoT tokens may function like variables in computer programs but with potential drawbacks like unintended shortcuts and computational complexity limits between tokens. The code and data are available at this https URL.
> [文本2]
> Adaptive Deep Reasoning: Triggering Deep Thinking When Needed
> 
> Large language models (LLMs) have shown impressive capabilities in handling complex tasks through long-chain reasoning. However, the extensive reasoning steps involved can significantly increase computational costs, posing challenges for real-world deployment. Recent efforts have focused on optimizing reasoning efficiency by shortening the Chain-of-Thought (CoT) reasoning processes through various approaches, such as length-aware prompt engineering, supervised fine-tuning on CoT data with variable lengths, and reinforcement learning with length penalties. Although these methods effectively reduce reasoning length, they still necessitate an initial reasoning phase. More recent approaches have attempted to integrate long-chain and short-chain reasoning abilities into a single model, yet they still rely on manual control to toggle between short and long CoT. In this work, we propose a novel approach that autonomously switches between short and long reasoning chains based on problem complexity. Our method begins with supervised fine-tuning of the base model to equip both long-chain and short-chain reasoning abilities. We then employ reinforcement learning to further balance short and long CoT generation while maintaining accuracy through two key strategies: first, integrating reinforcement learning with a long-short adaptive group-wise reward strategy to assess prompt complexity and provide corresponding rewards; second, implementing a logit-based reasoning mode switching loss to optimize the model's initial token choice, thereby guiding the selection of the reasoning type. Evaluations on mathematical datasets demonstrate that our model can dynamically switch between long-chain and short-chain reasoning modes without substantially sacrificing performance. This advancement enhances the practicality of reasoning in large language models for real-world applications.

---

## 顾问答复

```json
[
  {
    "pid": "RP17",
    "usable": true,
    "query": "多模态大语言模型视觉与语言信息整合不佳的症结可分别归到哪些环节？",
    "answer": "可分别归到两类环节：一类在视觉编码之后的信息利用与整合，即视觉编码器已能捕获物理合理性线索，但语言模型未能有效利用这些信息，限制不在视觉组件；另一类在训练中的语言先验匹配，即模型固有语言先验与训练数据语言先验冲突，导致适应样本语言风格、视觉—语言对齐次优，可通过代理语言模型解耦并以视觉相关性动态调整损失来缓解。",
    "quote1": "vision encoders successfully capture physical plausibility cues",
    "quote2": "language prior conflict, a mismatch between the inherent language priors",
    "note": ""
  },
  {
    "pid": "RP18",
    "usable": true,
    "query": "动态聚类文档压缩与线索锚定推理分别依靠什么机制处理含噪或冗余的检索内容？",
    "answer": "EDC2-RAG 利用文档间潜在关系并同时删除不相关信息和冗余内容来压缩检索文档；ClueAnchor 先从检索内容抽取关键线索，并在不同知识配置下生成多条推理路径，再依据给定上下文通过奖励式偏好优化选出最合适路径，因而对噪声或部分相关内容更具韧性。",
    "quote1": "while simultaneously removing irrelevant information and redundant content",
    "quote2": "extracts key clues from retrieved content and generates multiple reasoning paths",
    "note": ""
  },
  {
    "pid": "RP19",
    "usable": true,
    "query": "长链思维的分块压缩与推理效率基准在评价目标上存在怎样的互补关系？",
    "answer": "R1-Compress 通过片段内压缩和片段间搜索选出短而连贯的序列，目标是减少 token 用量同时保持相近推理准确率；Think-Bench 则把推理过程、结果质量和思维链特征分开考察，并揭示模型在简单问题上仍生成冗长链、思维链质量高不等于效率高。二者一方面给出缩短序列并保持准确性的方法，另一方面提供识别冗余并区分质量与效率的评测依据。",
    "quote1": "significantly reduces token usage while maintaining comparable reasoning accuracy",
    "quote2": "most LRMs exhibit overthinking in handling easy questions",
    "note": ""
  },
  {
    "pid": "RP20",
    "usable": true,
    "query": "LLM 评判者在测试时扩展流程与真实开放任务中分别暴露出的可靠性局限是什么？",
    "answer": "在测试时扩展中，LLM 评判者虽可在响应重排上与结果奖励模型竞争，但在步骤级束搜索中持续弱于过程奖励模型，其自然语言评语目前也无助于把生成器引向更好回答；在真实开放任务中，已校准评判者常与人类判断弱相关甚至负相关。",
    "quote1": "they are consistently worse than process reward models in beam search procedures",
    "quote2": "exhibiting weak or even negative correlation with human judgments",
    "note": ""
  },
  {
    "pid": "RP21",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "综述仅提供领域背景与泛化挑战，删去后方法篇的机制与结果仍可独立回答核心问题。"
  },
  {
    "pid": "RP22",
    "usable": true,
    "query": "检索与重排在工具框架层面和单一嵌入模型层面的整合方式各侧重解决什么瓶颈？",
    "answer": "Rankify 在工具框架层面针对方案分散、缺少统一实现及难以在一致环境中比较评估的问题，把稠密与稀疏检索、先进重排模型、RAG 流程和预检索基准数据纳入同一套模块化工具；E²Rank 在单一嵌入模型层面针对嵌入检索保真度不足与专用重排器成本高的问题，通过列表式排序目标继续训练同一文本嵌入模型，使其同时完成检索与列表式重排并保持低延迟。",
    "quote1": "a powerful and modular open-source toolkit designed to unify retrieval, re-ranking, and RAG",
    "quote2": "a single text embedding model to perform both high-quality retrieval and listwise reranking",
    "note": ""
  },
  {
    "pid": "RP23",
    "usable": true,
    "query": "多模块检索增强生成与检索后可信响应框架分别把什么信号作为决策依据？",
    "answer": "MMOA-RAG 把最终答案的 F1 分数等作为统一奖励，让查询改写、检索、文档过滤和答案生成等组件作为协同强化学习代理朝同一目标优化；BRIDGE 则用软偏置自适应加权知识收集与最大软偏置决策树，评估内外部知识并选择信任内部、信任外部或拒答等响应策略。",
    "quote1": "harmonize all agents' goals toward a unified reward",
    "quote2": "adaptive weighting mechanism named soft bias to guide knowledge collection",
    "note": ""
  },
  {
    "pid": "RP24",
    "usable": true,
    "query": "长链思维成本控制中 token 作用机制与任务级推理模式选择分别提供什么着力点？",
    "answer": "在 token 层面，CoT 中只有保存中间结果的 token 对性能起关键作用，保留这些 token 即可达到相近表现，中间结果也可改用潜在形式存储，随机改动其值还会连带改变后续 CoT 与最终答案，因此可聚焦于承载中间结果的部分；在任务层面，可先用监督微调赋予长短链能力，再以结合题目复杂度的自适应组奖励和基于 logit 的模式切换损失进行强化学习，使模型自主选择短链或长链推理。",
    "quote1": "only tokens that store intermediate results would achieve comparable performance",
    "quote2": "autonomously switches between short and long reasoning chains based on problem complexity",
    "note": ""
  }
]
```
