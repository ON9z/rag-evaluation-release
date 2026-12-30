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
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"RP45","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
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
> ===== RP45 =====
> [文本1]
> Think When You Need: Self-Adaptive Chain-of-Thought Learning
> 
> Chain of Thought (CoT) reasoning enhances language models' performance but often leads to inefficient "overthinking" on simple problems. We identify that existing approaches directly penalizing reasoning length fail to account for varying problem complexity. Our approach constructs rewards through length and quality comparisons, guided by theoretical assumptions that jointly enhance solution correctness with conciseness. Moreover, we further demonstrate our method to fuzzy tasks where ground truth is unavailable. Experiments across multiple reasoning benchmarks demonstrate that our method maintains accuracy while generating significantly more concise explanations, effectively teaching models to "think when needed."
> [文本2]
> Bounds of Chain-of-Thought Robustness: Reasoning Steps, Embed Norms, and Beyond
> 
> Existing research indicates that the output of Chain-of-Thought (CoT) is significantly affected by input perturbations. Although many methods aim to mitigate such impact by optimizing prompts, a theoretical explanation of how these perturbations influence CoT outputs remains an open area of research. This gap limits our in-depth understanding of how input perturbations propagate during the reasoning process and hinders further improvements in prompt optimization methods. Therefore, in this paper, we theoretically analyze the effect of input perturbations on the fluctuation of CoT outputs. We first derive an upper bound for input perturbations under the condition that the output fluctuation is within an acceptable range, based on which we prove that: (i) This upper bound is positively correlated with the number of reasoning steps in the CoT; (ii) Even an infinitely long reasoning process cannot eliminate the impact of input perturbations. We then apply these conclusions to the Linear Self-Attention (LSA) model, which can be viewed as a simplified version of the Transformer. For the LSA model, we prove that the upper bound for input perturbation is negatively correlated with the norms of the input embedding and hidden state vectors. To validate this theoretical analysis, we conduct experiments on three mainstream datasets and four mainstream models. The experimental results align with our theoretical analysis, empirically demonstrating the correctness of our findings.
> 
> ===== RP46 =====
> [文本1]
> Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks: Explainable Metrics and Diverse Prompt Templates
> 
> LLM-as-a-Judge has been widely applied to evaluate and compare different LLM alignmnet approaches (e.g., RLHF and DPO). However, concerns regarding its reliability have emerged, due to LLM judges' biases and inconsistent decision-making. Previous research has developed evaluation frameworks to assess reliability of LLM judges and their alignment with human preferences. However, the employed evaluation metrics often lack adequate explainability and fail to address LLM internal inconsistency. Additionally, existing studies inadequately explore the impact of various prompt templates when applying LLM-as-a-Judge methods, leading to potentially inconsistent comparisons between different alignment algorithms. In this work, we systematically evaluate LLM-as-a-Judge on alignment tasks by defining more theoretically interpretable evaluation metrics and explicitly mitigating LLM internal inconsistency from reliability metrics. We develop an open-source framework to evaluate, compare, and visualize the reliability and alignment of LLM judges, which facilitates practitioners to choose LLM judges for alignment tasks. In the experiments, we examine effects of diverse prompt templates on LLM-judge reliability and also demonstrate our developed framework by comparing various LLM judges on two common alignment datasets (i.e., TL;DR Summarization and HH-RLHF-Helpfulness). Our results indicate a significant impact of prompt templates on LLM judge performance, as well as a mediocre alignment level between the tested LLM judges and human evaluators.
> [文本2]
> S2LPP: Small-to-Large Prompt Prediction across LLMs
> 
> The performance of pre-trained Large Language Models (LLMs) is often sensitive to nuances in prompt templates, requiring careful prompt engineering, adding costs in terms of computing and human effort. In this study, we present experiments encompassing multiple LLMs variants of varying sizes aimed at probing their preference with different prompts. Through experiments on Question Answering, we show prompt preference consistency across LLMs of different sizes. We also show that this consistency extends to other tasks, such as Natural Language Inference. Utilizing this consistency, we propose a method to use a smaller model to select effective prompt templates for a larger model. We show that our method substantially reduces the cost of prompt engineering while consistently matching performance with optimal prompts among candidates. More importantly, our experiment shows the efficacy of our strategy across fourteen LLMs and its applicability to a broad range of NLP tasks, highlighting its robustness
> 
> ===== RP47 =====
> [文本1]
> RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation
> 
> While Retrieval-Augmented Generation (RAG) has exhibited promise in utilizing external knowledge, its generation process heavily depends on the quality and accuracy of the retrieved context. Large language models (LLMs) struggle to evaluate the correctness of non-parametric knowledge retrieved externally when it differs from internal memorization, leading to knowledge conflicts during response generation. To this end, we introduce the Retrieval Preference Optimization (RPO), a lightweight and effective alignment method to adaptively leverage multi-source knowledge based on retrieval relevance. An implicit representation of retrieval relevance is derived and incorporated into the reward model to integrate retrieval evaluation and response generation into a single model, solving the problem that previous methods necessitate the additional procedure to assess the retrieval quality. Notably, RPO is the only RAG-dedicated alignment approach that quantifies the awareness of retrieval relevance in training, overcoming mathematical obstacles. Experiments on four datasets demonstrate that RPO outperforms RAG by 4-10% in accuracy without any extra component, exhibiting its robust generalization.
> [文本2]
> Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation
> 
> Retrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to their limited ability to exploit fine-grained inter-document relationships, current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content, which may cause error in the generation results. To address these limitations, we propose an Efficient Dynamic Clustering-based document Compression framework (EDC2-RAG) that utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content. We validate our approach, built upon GPT-3.5-Turbo and GPT-4o-mini, on widely used knowledge-QA and Hallucination-Detection datasets. Experimental results show that our method achieves consistent performance improvements across various scenarios and experimental settings, demonstrating strong robustness and applicability. Our code and datasets are available at this https URL.
> 
> ===== RP48 =====
> [文本1]
> Finetune-RAG: Fine-Tuning Language Models to Resist Hallucination in Retrieval-Augmented Generation
> 
> Retrieval-Augmented Generation (RAG) has emerged as a powerful framework to improve factuality in large language models (LLMs) by grounding their outputs in retrieved documents. However, ensuring perfect retrieval of relevant information remains challenging, and when irrelevant content is passed downstream to an LLM, it can lead to hallucinations. In this work, we propose Finetune-RAG, a simple and effective fine-tuning approach that features the first-of-its-kind RAG training dataset constructed to mimic real-world imperfections. Experimental results show that Finetune-RAG improves factual accuracy by 21.2% over the base model. We also propose Bench-RAG, an LLM-as-a-judge evaluation pipeline that stress tests models under realistic imperfect retrieval scenarios. Our codebase and dataset are fully open sourced for community use.
> [文本2]
> FaithfulRAG: Fact-Level Conflict Modeling for Context-Faithful Retrieval-Augmented Generation
> 
> Large language models (LLMs) augmented with retrieval systems have demonstrated significant potential in handling knowledge-intensive tasks. However, these models often struggle with unfaithfulness issues, generating outputs that either ignore the retrieved context or inconsistently blend it with the LLM`s parametric knowledge. This issue is particularly severe in cases of knowledge conflict, where the retrieved context conflicts with the model`s parametric knowledge. While existing faithful RAG approaches enforce strict context adherence through well-designed prompts or modified decoding strategies, our analysis reveals a critical limitation: they achieve faithfulness by forcibly suppressing the model`s parametric knowledge, which undermines the model`s internal knowledge structure and increases the risk of misinterpreting the context. To this end, this paper proposes FaithfulRAG, a novel framework that resolves knowledge conflicts by explicitly modeling discrepancies between the model`s parametric knowledge and retrieved context. Specifically, FaithfulRAG identifies conflicting knowledge at the fact level and designs a self-thinking process, allowing LLMs to reason about and integrate conflicting facts before generating responses. Extensive experiments demonstrate that our method outperforms state-of-the-art methods. The code is available at this https URL
> 
> ===== RP49 =====
> [文本1]
> Self-Routing RAG: Binding Selective Retrieval with Knowledge Verbalization
> 
> Selective retrieval improves the accuracy and efficiency of retrieval-augmented generation (RAG) by reducing distractions from low-quality retrievals. However, existing approaches underutilize the inherent knowledge of large language models (LLMs), leading to suboptimal retrieval decisions and degraded generation performance. To bridge this gap, we propose Self-Routing RAG (SR-RAG), a novel framework that binds selective retrieval with knowledge verbalization. SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge. To this end, we design a multi-task objective that jointly optimizes an LLM for knowledge source selection, knowledge verbalization, and response generation. SR-RAG further incorporates a nearest neighbor search mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their response accuracy and reduces the inference latency. Compared to the strongest selective retrieval baseline, SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%.
> [文本2]
> Zero-RAG: Towards Retrieval-Augmented Generation with Zero Redundant Knowledge
> 
> Retrieval-Augmented Generation has shown remarkable results to address Large Language Models' hallucinations, which usually uses a large external corpus to supplement knowledge to LLMs. However, with the development of LLMs, the internal knowledge of LLMs has expanded significantly, thus causing significant knowledge redundancy between the external corpus and LLMs. On the one hand, the indexing cost of dense retrieval is highly related to the corpus size and thus significant redundant knowledge intensifies the dense retrieval's workload. On the other hand, the redundant knowledge in the external corpus is not helpful to LLMs and our exploratory analysis shows that it instead hurts the RAG performance on those questions which the LLM can answer by itself. To address these issues, we propose Zero-RAG to tackle these challenges. Specifically, we first propose the Mastery-Score metric to identify redundant knowledge in the RAG corpus to prune it. After pruning, answers to "mastered" questions rely primarily on internal knowledge of the LLM. To better harness the internal capacity, we propose Query Router and Noise-Tolerant Tuning to avoid the irrelevant documents' distraction and thus further improve the LLM's utilization of internal knowledge with pruned corpus. Experimental results show that Zero-RAG prunes the Wikipedia corpus by 30\% and accelerates the retrieval stage by 22\%, without compromising RAG's performance.
> 
> ===== RP50 =====
> [文本1]
> Performance Optimization of Ratings-Based Reinforcement Learning
> 
> This paper explores multiple optimization methods to improve the performance of rating-based reinforcement learning (RbRL). RbRL, a method based on the idea of human ratings, has been developed to infer reward functions in reward-free environments for the subsequent policy learning via standard reinforcement learning, which requires the availability of reward functions. Specifically, RbRL minimizes the cross entropy loss that quantifies the differences between human ratings and estimated ratings derived from the inferred reward. Hence, a low loss means a high degree of consistency between human ratings and estimated ratings. Despite its simple form, RbRL has various hyperparameters and can be sensitive to various factors. Therefore, it is critical to provide comprehensive experiments to understand the impact of various hyperparameters on the performance of RbRL. This paper is a work in progress, providing users some general guidelines on how to select hyperparameters in RbRL.
> [文本2]
> Adversarial Policy Optimization for Offline Preference-based Reinforcement Learning
> 
> In this paper, we study offline preference-based reinforcement learning (PbRL), where learning is based on pre-collected preference feedback over pairs of trajectories. While offline PbRL has demonstrated remarkable empirical success, existing theoretical approaches face challenges in ensuring conservatism under uncertainty, requiring computationally intractable confidence set constructions. We address this limitation by proposing Adversarial Preference-based Policy Optimization (APPO), a computationally efficient algorithm for offline PbRL that guarantees sample complexity bounds without relying on explicit confidence sets. By framing PbRL as a two-player game between a policy and a model, our approach enforces conservatism in a tractable manner. Using standard assumptions on function approximation and bounded trajectory concentrability, we derive a sample complexity bound. To our knowledge, APPO is the first offline PbRL algorithm to offer both statistical efficiency and practical applicability. Experimental results on continuous control tasks demonstrate that APPO effectively learns from complex datasets, showing comparable performance with existing state-of-the-art methods.
> 
> ===== RP51 =====
> [文本1]
> ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation
> 
> Large language models (LLMs) integrated with retrieval-augmented generation (RAG) have improved factuality by grounding outputs in external evidence. However, they remain susceptible to unfaithful generation, where outputs contradict retrieved context despite its relevance and accuracy. Existing approaches aiming to improve faithfulness primarily focus on enhancing the utilization of external context, but often overlook the persistent influence of internal parametric knowledge during generation. In this work, we investigate the internal mechanisms behind unfaithful generation and identify a subset of mid-to-deep feed-forward networks (FFNs) that are disproportionately activated in such cases. Building on this insight, we propose Parametric Knowledge Muting through FFN Suppression (ParamMute), a framework that improves contextual faithfulness by suppressing the activation of unfaithfulness-associated FFNs and calibrating the model toward retrieved knowledge. To evaluate our approach, we introduce CoFaithfulQA, a benchmark specifically designed to evaluate faithfulness in scenarios where internal knowledge conflicts with accurate external evidence. Experimental results show that ParamMute significantly enhances faithfulness across both CoFaithfulQA and the established ConFiQA benchmark, achieving substantial reductions in reliance on parametric memory. These findings underscore the importance of mitigating internal knowledge dominance and provide a new direction for improving LLM trustworthiness in RAG. All codes are available at this https URL.
> [文本2]
> After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> 
> Retrieval-augmented generation (RAG) is a promising paradigm, yet its trustworthiness remains a critical concern. A major vulnerability arises prior to generation: models often fail to balance parametric (internal) and retrieved (external) knowledge, particularly when the two sources conflict or are unreliable. To analyze these scenarios comprehensively, we construct the Trustworthiness Response Dataset (TRD) with 36,266 questions spanning four RAG settings. We reveal that existing approaches address isolated scenarios-prioritizing one knowledge source, naively merging both, or refusing answers-but lack a unified framework to handle different real-world conditions simultaneously. Therefore, we propose the BRIDGE framework, which dynamically determines a comprehensive response strategy of large language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies (trust internal/external knowledge, or refuse). Experiments show BRIDGE outperforms baselines by 5-15% in accuracy while maintaining balanced performance across all scenarios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications.
> 
> ===== RP52 =====
> [文本1]
> GLoSS: Generative Language Models with Semantic Search for Sequential Recommendation
> 
> We propose Generative Low-rank language model with Semantic Search (GLoSS), a generative recommendation framework that combines large language models with dense retrieval for sequential recommendation. Unlike prior methods such as GPT4Rec, which rely on lexical matching via BM25, GLoSS uses semantic search to retrieve relevant items beyond lexical matching. For query generation, we employ 4-bit quantized LlaMA-3 models fine-tuned with low-rank adaptation (LoRA), enabling efficient training and inference on modest hardware. We evaluate GLoSS on three real-world Amazon review datasets: Beauty, Toys, and Sports, and find that it achieves state-of-the-art performance. Compared to traditional ID-based baselines, GLoSS improves Recall@5 by 33.3%, 52.8%, and 15.2%, and NDCG@5 by 30.0%, 42.6%, and 16.1%, respectively. It also outperforms LLM-based recommenders such as P5, GPT4Rec, LlamaRec and E4SRec with Recall@5 gains of 4.3%, 22.8%, and 29.5%. Additionally, user segment evaluations show that GLoSS performs particularly well for cold-start users in the Amazon Toys and Sports datasets, and benefits from longer user histories in Amazon Beauty dataset, demonstrating robustness across different levels of interaction lengths.
> [文本2]
> Exploiting Complementary Item Information for Generative Recommendation
> 
> Semantic IDs (SIDs) compress continuous item representations into discrete codes for generative recommendation. However, relying solely on a single SID limits the information available for prediction in two respects: a single SID space struggles to capture diverse item relationships, and quantization obscures fine-grained item information. To address these limitations, we introduce multiple independently constructed SID views to capture different types of item relationships and dense representations to supplement information lost during quantization. Yet richer input information does not necessarily translate into better recommendation performance. We propose CVGR^2, a Complementary-View Generative Recommendation and Re-Ranking framework that jointly models multiple SID views through interleaved temporal-view interaction while retaining independent prediction spaces and incorporating dense refinement. Its reranker further exploits multi-view predictions by combining generation evidence with directly learned item-level relevance. In both generation and re-ranking, we observe that joint training may favor readily exploitable signals, limiting the utilization of other complementary pathways. To mitigate this issue, we introduce Learn-Before-Fuse (LBF), a training strategy that first establishes complementary predictive capabilities before introducing more readily exploitable signals for refinement. Extensive controlled experiments demonstrate the benefits of multi-view modeling, dense refinement, history-aware re-ranking, and LBF. Across ten public datasets, CVGR^2 improves mean Recall@10 by 23.06% over the strongest baseline.

---

## 顾问答复

```json
[
  {
    "pid": "RP45",
    "usable": true,
    "query": "思维链的篇幅控制与推理步数设计应如何兼顾正确性和抗扰动能力？",
    "answer": "思维链训练不能只按长度施加惩罚，而应通过长度与质量的比较构造奖励，在保持解答正确性的同时压缩解释；同时需注意，可容许的输入扰动上界与推理步数正相关，但即使推理无限长也不能消除扰动影响，因此不能把延长推理当作消除扰动的办法。",
    "quote1": "constructs rewards through length and quality comparisons",
    "quote2": "This upper bound is positively correlated with the number of reasoning steps in the CoT",
    "note": ""
  },
  {
    "pid": "RP46",
    "usable": true,
    "query": "应如何为LLM评判选择提示模板以兼顾其可靠性和与人类评价的对齐？",
    "answer": "测试显示提示模板会显著影响LLM评判者的表现，且评判者与人类评价的对齐仅为中等；鉴于不同规模模型之间存在提示偏好一致性，可用较小模型为较大模型筛选有效模板，从而降低提示工程成本并达到候选最优模板的表现。",
    "quote1": "a significant impact of prompt templates on LLM judge performance",
    "quote2": "a method to use a smaller model to select effective prompt templates for a larger model",
    "note": ""
  },
  {
    "pid": "RP47",
    "usable": true,
    "query": "RPO与EDC2-RAG在处理检索到的外部内容时分别依赖什么信号来改进生成？",
    "answer": "RPO从检索相关性构造隐式表示并纳入奖励模型，使检索评估与回答生成合为一体，且在四个数据集上比普通RAG准确率高4-10%；EDC2-RAG则利用文档间潜在关系进行动态文档压缩，去除无关和冗余内容，并在知识问答与幻觉检测场景中取得一致提升。",
    "quote1": "retrieval relevance is derived and incorporated into the reward model",
    "quote2": "utilizes latent inter-document relationships",
    "note": ""
  },
  {
    "pid": "RP48",
    "usable": true,
    "query": "Finetune-RAG与FaithfulRAG在应对不可靠或冲突的检索信息时分别采用什么策略？",
    "answer": "Finetune-RAG构造模拟真实检索缺陷的训练数据对模型微调，以提升其在有无关内容时的事实准确性，比基础模型提高21.2%；FaithfulRAG则在事实层面识别模型参数知识与检索内容的冲突，并用自我思考过程推理和整合冲突事实后再生成回答。",
    "quote1": "training dataset constructed to mimic real-world imperfections",
    "quote2": "identifies conflicting knowledge at the fact level and designs a self-thinking process",
    "note": ""
  },
  {
    "pid": "RP49",
    "usable": true,
    "query": "SR-RAG与Zero-RAG在减少不必要的外部检索时分别依赖什么机制？",
    "answer": "SR-RAG让LLM在检索外部知识与表达自身参数知识之间动态选择，并用多任务目标联合优化知识来源选择、知识表达和回答生成，还以最近邻搜索提高来源决策准确性；Zero-RAG先用Mastery-Score识别并剪除语料中的冗余知识，再通过Query Router和噪声容忍调优减少无关文档干扰。",
    "quote1": "retrieve external knowledge or verbalize its own parametric knowledge",
    "quote2": "Mastery-Score metric to identify redundant knowledge in the RAG corpus to prune it",
    "note": ""
  },
  {
    "pid": "RP50",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "仅同属强化学习，评分RL超参指南与离线偏好RL算法无共同评价维度或直接互补关系"
  },
  {
    "pid": "RP51",
    "usable": true,
    "query": "ParamMute与BRIDGE在应对内部知识与检索知识冲突时分别采用什么机制？",
    "answer": "ParamMute通过抑制与不忠实生成相关的FFN激活并校准模型对检索知识的利用来减少参数记忆主导；BRIDGE则用soft bias自适应引导知识收集，并由Maximum Soft-bias决策树评估知识后选择信任内部知识、外部知识或拒答等响应策略。",
    "quote1": "suppressing the activation of unfaithfulness-associated FFNs",
    "quote2": "Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies",
    "note": ""
  },
  {
    "pid": "RP52",
    "usable": true,
    "query": "GLoSS与CVGR²在生成推荐中利用稠密语义信息的方式有何不同？",
    "answer": "GLoSS以LLM生成查询并用语义搜索检索超出词面匹配的相关物品；CVGR²则构建多个独立SID视图，并以稠密表示补充量化时丢失的细粒度信息，还在生成与重排中融合多维预测。",
    "quote1": "uses semantic search to retrieve relevant items beyond lexical matching",
    "quote2": "dense representations to supplement information lost during quantization",
    "note": ""
  }
]
```
