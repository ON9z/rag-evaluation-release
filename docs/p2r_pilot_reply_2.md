# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两篇**同一研究主题**的相关论文摘要全文（文本1、文本2）。请为每条写**一个自然、自包含的简体中文问题**，必须同时依赖两篇摘要中的具体事实才能完整回答。
> 
> 严格规则：
> 1) 只依据给出的两篇摘要，不引入外部知识。
> 2) 问题必须是**一个单一的自然问句**：只能有一个问号、问一件事；禁止写成两个独立问题用“并/另外/此外/以及/同时/and”等机械并列，禁止两个子问拼在一起，禁止逐条罗列两篇各自的问题。
> 3) 问题要真正同时需要两篇摘要的事实（比较、综合、条件关联或共同推断）；若某条两篇主题仍无法自然联合，设 usable=false 并在 note 说明，不要硬造。
> 4) 问题不得出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/论文/摘要/原文等指代。
> 5) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写、补标点或跨多句拼凑；必须来自摘要主要事实。
> 6) 问题不要整段包含 quote；用自然语言重述，必要数字/实体可保留；与任一原文连续重合尽量不超过 15 字符。
> 7) 只输出一个 ```json 代码块，数组含本批对象：{"pid":"PP09","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}。不要输出任何解释、审阅或代码块外文字。
> 
> 下面是本批源文本：
> 
> ===== PP09 =====
> [文本1]
> Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks: Explainable Metrics and Diverse Prompt Templates
> 
> LLM-as-a-Judge has been widely applied to evaluate and compare different LLM alignmnet approaches (e.g., RLHF and DPO). However, concerns regarding its reliability have emerged, due to LLM judges' biases and inconsistent decision-making. Previous research has developed evaluation frameworks to assess reliability of LLM judges and their alignment with human preferences. However, the employed evaluation metrics often lack adequate explainability and fail to address LLM internal inconsistency. Additionally, existing studies inadequately explore the impact of various prompt templates when applying LLM-as-a-Judge methods, leading to potentially inconsistent comparisons between different alignment algorithms. In this work, we systematically evaluate LLM-as-a-Judge on alignment tasks by defining more theoretically interpretable evaluation metrics and explicitly mitigating LLM internal inconsistency from reliability metrics. We develop an open-source framework to evaluate, compare, and visualize the reliability and alignment of LLM judges, which facilitates practitioners to choose LLM judges for alignment tasks. In the experiments, we examine effects of diverse prompt templates on LLM-judge reliability and also demonstrate our developed framework by comparing various LLM judges on two common alignment datasets (i.e., TL;DR Summarization and HH-RLHF-Helpfulness). Our results indicate a significant impact of prompt templates on LLM judge performance, as well as a mediocre alignment level between the tested LLM judges and human evaluators.
> [文本2]
> Large Language Models for Predictive Analysis: How Far Are They?
> 
> Predictive analysis is a cornerstone of modern decision-making, with applications in various domains. Large Language Models (LLMs) have emerged as powerful tools in enabling nuanced, knowledge-intensive conversations, thus aiding in complex decision-making tasks. With the burgeoning expectation to harness LLMs for predictive analysis, there is an urgent need to systematically assess their capability in this domain. However, there is a lack of relevant evaluations in existing studies. To bridge this gap, we introduce the \textbf{PredictiQ} benchmark, which integrates 1130 sophisticated predictive analysis queries originating from 44 real-world datasets of 8 diverse fields. We design an evaluation protocol considering text analysis, code generation, and their alignment. Twelve renowned LLMs are evaluated, offering insights into their practical use in predictive analysis. Generally, we believe that existing LLMs still face considerable challenges in conducting predictive analysis. See \href{this https URL}{Github}.
> 
> ===== PP10 =====
> [文本1]
> Hallucinate at the Last in Long Response Generation: A Case Study on Long Document Summarization
> 
> Large Language Models (LLMs) have significantly advanced text generation capabilities, including tasks like summarization, often producing coherent and fluent outputs. However, faithfulness to source material remains a significant challenge due to the generation of hallucinations. While extensive research focuses on detecting and reducing these inaccuracies, less attention has been paid to the positional distribution of hallucination within generated text, particularly in long outputs. In this work, we investigate where hallucinations occur in LLM-based long response generation, using long document summarization as a key case study. Focusing on the challenging setting of long context-aware long response generation, we find a consistent and concerning phenomenon: hallucinations tend to concentrate disproportionately in the latter parts of the generated long response. To understand this bias, we explore potential contributing factors related to the dynamics of attention and decoding over long sequences. Furthermore, we investigate methods to mitigate this positional hallucination, aiming to improve faithfulness specifically in the concluding segments of long outputs.
> [文本2]
> Cosmos: Compressed and Smooth Latent Space for Text Diffusion Modeling
> 
> Autoregressive language models dominate modern text generation, yet their sequential nature introduces fundamental limitations: decoding is slow, and maintaining global coherence remains challenging. Diffusion models offer a promising alternative by enabling parallel generation and flexible control; however, their application to text generation is hindered by the high dimensionality of token-level representations. We introduce Cosmos, a novel approach to text generation that operates entirely in a compressed, smooth latent space tailored specifically for diffusion. This space is learned using an autoencoder trained simultaneously for token-level reconstruction and alignment with frozen activations from a pretrained language encoder, providing robust semantic grounding and enabling effective perturbation-based augmentations. Empirically, we demonstrate that text representations can be compressed by $8\times$ while maintaining generation quality comparable to token-level diffusion models. Furthermore, increasing the latent sequence length allows Cosmos to surpass both diffusion-based and autoregressive baselines. We evaluate Cosmos on four diverse generative tasks including story generation, question generation, summarization, and detoxification and compare it with various generative paradigms. Cosmos achieves comparable or superior generation quality while offering more than $2\times$ faster inference. Code is released at \href{this https URL}{GitHub}
> 
> ===== PP11 =====
> [文本1]
> Self-Routing RAG: Binding Selective Retrieval with Knowledge Verbalization
> 
> Selective retrieval improves the accuracy and efficiency of retrieval-augmented generation (RAG) by reducing distractions from low-quality retrievals. However, existing approaches underutilize the inherent knowledge of large language models (LLMs), leading to suboptimal retrieval decisions and degraded generation performance. To bridge this gap, we propose Self-Routing RAG (SR-RAG), a novel framework that binds selective retrieval with knowledge verbalization. SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge. To this end, we design a multi-task objective that jointly optimizes an LLM for knowledge source selection, knowledge verbalization, and response generation. SR-RAG further incorporates a nearest neighbor search mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their response accuracy and reduces the inference latency. Compared to the strongest selective retrieval baseline, SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%.
> [文本2]
> Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation
> 
> Retrieval-Augmented Generation (RAG) has emerged as a widely adopted approach for knowledge injection during large language model (LLM) inference in recent years. However, due to their limited ability to exploit fine-grained inter-document relationships, current RAG implementations face challenges in effectively addressing the retrieved noise and redundancy content, which may cause error in the generation results. To address these limitations, we propose an Efficient Dynamic Clustering-based document Compression framework (EDC2-RAG) that utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content. We validate our approach, built upon GPT-3.5-Turbo and GPT-4o-mini, on widely used knowledge-QA and Hallucination-Detection datasets. Experimental results show that our method achieves consistent performance improvements across various scenarios and experimental settings, demonstrating strong robustness and applicability. Our code and datasets are available at this https URL.
> 
> ===== PP12 =====
> [文本1]
> Predictable Scale: Part I -- Optimal Hyperparameter Scaling Law in Large Language Model Pretraining
> 
> The impressive capabilities of Large Language Models (LLMs) across diverse tasks are now well-established, yet their effective deployment necessitates careful hyperparameter optimization. Through extensive empirical studies involving grid searches across diverse configurations, we discover universal scaling laws governing these hyperparameters: optimal learning rate follows a power-law relationship with both model parameters and data sizes, while optimal batch size scales primarily with data sizes. Our analysis reveals a convex optimization landscape for hyperparameters under fixed models and data size conditions. This convexity implies an optimal hyperparameter plateau. We contribute a universal, plug-and-play optimal hyperparameter tool for the community. Its estimated values on the test set are merely 0.09% away from the globally optimal LLM performance found via an exhaustive search. These laws demonstrate remarkable robustness across variations in model sparsity, training data distribution, and model shape. To our best known, this is the first work that unifies different model shapes and structures, such as Mixture-of-Experts models and dense transformers, as well as establishes optimal hyperparameter scaling laws across diverse data distributions. This exhaustive optimization process demands substantial computational resources, utilizing nearly one million NVIDIA H800 GPU hours to train 3,700 LLMs of varying sizes and hyperparameters from scratch and consuming approximately 100 trillion tokens in total. To facilitate reproducibility and further research, we will progressively release all loss measurements and model checkpoints through our designated repository this https URL
> [文本2]
> Growing Transformers: Modular Composition and Layer-wise Expansion on a Frozen Substrate
> 
> We study a constrained training regime for decoder-only Transformers in which the token interface is fixed, previously trained dense blocks are not reopened, and the active trainable parameter set is kept approximately constant as depth grows. Starting from a shallow model, we stack new blocks and train only the newest blocks and the LM head; optional LoRA phases provide limited global readjustment under the same active-parameter budget. The paper asks a feasibility/tradeoff question, not whether this regime matches tuned monolithic pretraining.
> In a common-protocol 9-layer study on a frozen Unicode substrate, the constructive frozen-Unicode model uses 105.0M active trainable parameters, compared with 180.5M for the interface-matched monolithic frozen baseline and 247.6M for the fully trainable monolithic baseline. We then consider an extreme fixed interface: each token is represented only by a frozen 16-dim binary token-ID code, deterministically lifted to d_model, so the resulting token embedding matrix has rank at most 16. Even in this setting, continued growth remains viable. In a 68.9B-token run on FineWeb-Edu + Cosmopedia, a 16-layer 269.7M model trained above this fixed interface reaches 28.92\% MMLU after an interleaved LoRA stage. Reported final metrics are measured after merging the last-stage LoRA adapters into the 269.7M base model. Because the data mixture changes across stages in this long-horizon run, we interpret it as a viability demonstration rather than a clean causal comparison.
> Overall, the evidence supports a narrow claim: useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget, with a clear tradeoff against dense monolithic training in final perplexity.
> 
> ===== PP13 =====
> [文本1]
> CriSPO: Multi-Aspect Critique-Suggestion-guided Automatic Prompt Optimization for Text Generation
> 
> Existing automatic prompt engineering methods are typically designed for discriminative tasks, where new task prompts are iteratively refined with limited feedback from a single metric reflecting a single aspect. However, these approaches are suboptimal for generative tasks, which require more nuanced guidance beyond a single numeric metric to improve the prompt and optimize multiple aspects of the generated text. To address these challenges, we propose a novel multi-aspect Critique-Suggestion-guided automatic Prompt Optimization (CriSPO) approach. CriSPO introduces a critique-suggestion module as its core component. This module spontaneously discovers aspects, and compares generated and reference texts across these aspects, providing specific suggestions for prompt modification. These clear critiques and actionable suggestions guide a receptive optimizer module to make more substantial changes, exploring a broader and more effective search space. To further improve CriSPO with multi-metric optimization, we introduce an Automatic Suffix Tuning (AST) extension to enhance the performance of task prompts across multiple metrics. We evaluate CriSPO on 4 state-of-the-art LLMs across 4 summarization and 5 QA datasets. Extensive experiments show 3-4% ROUGE score improvement on summarization and substantial improvement of various metrics on QA. Code available at this https URL
> [文本2]
> Beyond In-Context Learning: Aligning Long-form Generation of Large Language Models via Task-Inherent Attribute Guidelines
> 
> In-context learning (ICL) is an important yet not fully understood ability of pre-trained large language models (LLMs). It can greatly enhance task performance using a few examples, termed demonstrations, without fine-tuning. Although effective in question answering, ICL often underperforms in long-form generation tasks such as summarization. Under appropriately realistic assumptions, we empirically and theoretically show that ICL demonstrations alone are insufficient to teach LLMs the task language and format distributions for generation. We argue for explicit exposure to the task distributions and hypothesize that defining them by prompting enhances model performance. To this end, we present LongGuide, which efficiently generates two parallel streams of guidelines capturing task language and format properties: (i) Metric Guidelines (MGs) that instruct models to optimize self-evaluated metrics; and (ii) Output Constraint Guidelines (OCGs) that constrain generation at both token and sentence levels. LongGuide automatically selects the best combination of guidelines, improving both strong open- and closed-source LLMs by over 5% in both zero- and few-shot settings. We show that LongGuide is generalizable, learnable by weak models to enhance strong ones, and integrates synergistically with automatic prompt optimizers.
> 
> ===== PP14 =====
> [文本1]
> Enhancing Conversational Agents with Theory of Mind: Aligning Beliefs, Desires, and Intentions for Human-Like Interaction
> 
> Natural language interaction with agentic Artificial Intelligence (AI), driven by Large Language Models (LLMs), is expected to remain a dominant paradigm in the near future. While humans instinctively align their communication with mental states -- an ability known as Theory of Mind (ToM), current LLM powered systems exhibit significant limitations in this regard. This study examines the extent to which open source language models (LLaMA) can capture and preserve ToM related information and how effectively it contributes to consistent ToM reasoning in generated responses. We further investigate whether explicit manipulation of ToM related components, such as beliefs, desires, and intentions, can enhance response alignment. Experiments on two LLaMA 3 variants demonstrate that incorporating ToM informed alignment improves response quality, achieving win rates of 67 and 63 percent for the 3B and 8B models, respectively. These findings highlight the potential of ToM driven strategies to improve alignment in LLM based conversational agents.
> [文本2]
> Towards Stable and Personalised Profiles for Lexical Alignment in Spoken Human-Agent Dialogue
> 
> Lexical alignment, where speakers start to use similar words across conversation, is known to contribute to successful communication. However, its implementation in conversational agents remains underexplored, particularly considering the recent advancements in large language models (LLMs). As a first step towards enabling lexical alignment in human-agent dialogue, this study draws on strategies for personalising conversational agents and investigates the construction of stable, personalised lexical profiles as a basis for lexical alignment. Specifically, we varied the amounts of transcribed spoken data used for construction as well as the number of items included in the profiles per part-of-speech (POS) category and evaluated profile performance across time using recall, coverage, and cosine similarity metrics. It was shown that smaller and more compact profiles, created after 10 min of transcribed speech containing 5 items for adjectives, 5 items for conjunctions, and 10 items for adverbs, nouns, pronouns, and verbs each, offered the best balance in both performance and data efficiency. In conclusion, this study offers practical insights into constructing stable, personalised lexical profiles, taking into account minimal data requirements, serving as a foundational step toward lexical alignment strategies in conversational agents.
> 
> ===== PP15 =====
> [文本1]
> Constella: Reducing the Cost of Dense Retrieval on a Frozen Index
> 
> Replacing an embedding model can require re-encoding the entire corpus. We trained two query encoders for an existing index built with Stella, a 400-million-parameter English embedding model. Constella Nano uses a smaller transformer. Constella Zero produces dense query vectors from a learned lookup table without running a neural network. An application can choose among all three encoders for each request while keeping the same index.
> On a binary-quantized index of one million MS MARCO passages, Stella took a median of 21.3 ms for query encoding and search. Zero took 1.1 ms, a 19x speedup, and retained 85% of Stella's relevance score. Nano took 2.5 ms, an 8.6x speedup, and retained 95%.
> In a matched test on the same workload, Zero scored 24.5% higher than BM25 on relevance and took 0.45 ms longer at the median. That makes a lookup table a practical option for traffic where it meets the application's relevance target. We show how to test that choice on an existing index, using judged queries to determine where a cheaper encoder is good enough and timing the full request to see what it saves.
> [文本2]
> B2B-Parts-Rec: A Novel Dataset to Study Business-to-Business Recommendation Problems
> 
> Recommender systems (RS) research is dominated almost entirely by Business-to-Consumer (B2C) benchmarks, such as e-commerce and media streaming, partly because of the wide availability of public datasets in these domains. The Business-to-Business (B2B) domain remains comparatively unexplored, largely because inter-and intra-company transactional data are highly proprietary and no comparable public datasets exist. To support the development of RS tailored to the B2B setting, we introduce B2B-Parts-Rec, the first publicly available large-scale dataset of real-world B2B industrial procurement transactions, comprising 24,512 orders with 285,919 order lines collected over six years from a global network of industrial companies operating in the food and beverage manufacturing sector. After a rigorous anonymization process, we release an analysis pipeline that characterizes the domain's distinctive statistical properties, including a strong popularity skew, marked seasonality, and a pronounced dominance of repeat purchases over item discovery. Furthermore, we provide a reproducible evaluation framework for sequential recommendation models, including a repeat-aware baseline, considering two complementary evaluation protocols. To demonstrate that our dataset indeed contains features suitable for designing novel B2B recommendation models, we conduct experiments with a two-stage hybrid re-ranking approach, FASER (Feature-Augmented Sequential Ranking). FASER combines SASRec with LightGBM and serves as a proof of concept showing that explicitly encoding B2B-specific contextual features, such as machine compatibility and purchase recency, can lead to marked performance gains over existing sequential baselines. All code is publicly available at this https URL, and the dataset is archived on Zenodo at this https URL.
> 
> ===== PP16 =====
> [文本1]
> Self-Adaptive Cognitive Debiasing for Large Language Models in Decision-Making
> 
> Large language models (LLMs) have shown potential in supporting decision-making applications, particularly as personal assistants in the financial, healthcare, and legal domains. While prompt engineering strategies have enhanced the capabilities of LLMs in decision-making, cognitive biases inherent to LLMs present significant challenges. Cognitive biases are systematic patterns of deviation from norms or rationality in decision-making that can lead to the production of inaccurate outputs. Existing cognitive bias mitigation strategies assume that input prompts only contain one type of cognitive bias, limiting their effectiveness in more challenging scenarios involving multiple cognitive biases. To fill this gap, we propose a cognitive debiasing approach, self-adaptive cognitive debiasing (SACD), that enhances the reliability of LLMs by iteratively refining prompts. Our method follows three sequential steps - bias determination, bias analysis, and cognitive debiasing - to iteratively mitigate potential cognitive biases in prompts. We evaluate SACD on finance, healthcare, and legal decision-making tasks using both open-weight and closed-weight LLMs. Compared to advanced prompt engineering methods and existing cognitive debiasing techniques, SACD achieves the lowest average bias scores in both single-bias and multi-bias settings.
> [文本2]
> S2LPP: Small-to-Large Prompt Prediction across LLMs
> 
> The performance of pre-trained Large Language Models (LLMs) is often sensitive to nuances in prompt templates, requiring careful prompt engineering, adding costs in terms of computing and human effort. In this study, we present experiments encompassing multiple LLMs variants of varying sizes aimed at probing their preference with different prompts. Through experiments on Question Answering, we show prompt preference consistency across LLMs of different sizes. We also show that this consistency extends to other tasks, such as Natural Language Inference. Utilizing this consistency, we propose a method to use a smaller model to select effective prompt templates for a larger model. We show that our method substantially reduces the cost of prompt engineering while consistently matching performance with optimal prompts among candidates. More importantly, our experiment shows the efficacy of our strategy across fourteen LLMs and its applicability to a broad range of NLP tasks, highlighting its robustness

---

## 顾问答复

```json
[
  {
    "pid": "PP09",
    "usable": true,
    "query": "对LLM-as-a-Judge对齐评估和对预测分析能力的系统评估，各自揭示的模型可靠性或能力短板有什么不同？",
    "answer": "前者表明提示模板会显著影响LLM裁判的表现，而且被测裁判与人工评价者的一致性仅为中等；后者通过覆盖1130个查询、44个数据集和8个领域的PredictiQ评估发现，现有LLM在预测分析上仍面临相当大的挑战。",
    "quote1": "Our results indicate a significant impact of prompt templates on LLM judge performance",
    "quote2": "existing LLMs still face considerable challenges in conducting predictive analysis"
  },
  {
    "pid": "PP10",
    "usable": true,
    "query": "当长文档摘要等长输出中的幻觉被发现不成比例地集中在回复后段时，Cosmos在压缩、平滑潜空间中做扩散生成所报告的质量与速度结果，能为改善这类长输出提供怎样的效率依据？",
    "answer": "长输出中的幻觉倾向于集中在生成回复的后段，并引导研究针对结尾片段提升忠实性；Cosmos则表明压缩、平滑潜空间可支持与词元级扩散模型相当的生成质量，同时提供超过2倍的推理加速，说明扩散式生成可在保持质量的同时改善长文本生成效率。",
    "quote1": "hallucinations tend to concentrate disproportionately in the latter parts of the generated long response",
    "quote2": "Cosmos achieves comparable or superior generation quality while offering more than $2\\times$ faster inference."
  },
  {
    "pid": "PP11",
    "usable": true,
    "query": "在RAG中抑制低质量检索干扰时，SR-RAG让模型在外部检索和自身参数知识表达之间作选择，与EDC2-RAG依赖文档间潜在关系清除无关和冗余内容，这两种路线在核心机制上有什么差异？",
    "answer": "SR-RAG通过多任务目标联合优化知识源选择、知识表达和回复生成，并在推理时用最近邻搜索改善域偏移下的决策，相对最强选择性检索基线减少29%的检索量并提升5.1%的表现；EDC2-RAG利用文档间的潜在关系进行动态聚类压缩，以去除无关信息和冗余内容，并在多种知识问答与幻觉检测场景中稳定改善表现。",
    "quote1": "SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge.",
    "quote2": "utilizes latent inter-document relationships while simultaneously removing irrelevant information and redundant content"
  },
  {
    "pid": "PP12",
    "usable": true,
    "query": "普适超参数缩放律对哪些模型和数据变化保持稳健，与冻结接口上逐层增长方案在何种受约束条件下仍能继续学习，这两者所覆盖的条件范围有何关键差异？",
    "answer": "缩放律在模型稀疏度、训练数据分布和模型形状变化下仍表现稳健，并统一了混合专家与稠密Transformer等结构；逐层增长方案只支持较窄的可行性主张，即在冻结令牌接口、不重开已训练块且活跃可训练参数预算受限时仍可继续学习，但最终困惑度相对稠密单体训练存在明显取舍。",
    "quote1": "These laws demonstrate remarkable robustness across variations in model sparsity, training data distribution, and model shape.",
    "quote2": "useful continued learning can proceed above a frozen minimal interface under a bounded active trainable-parameter budget"
  },
  {
    "pid": "PP13",
    "usable": true,
    "query": "面对长文本生成中少量示例和单一指标反馈不足以指导模型的问题，CriSPO的多面向批评—建议与LongGuide的任务语言和格式指南在指导内容上有什么互补差异？",
    "answer": "CriSPO自动发现多个评价面向，比较生成文本与参考文本并据此给出具体修改建议，还通过自动后缀调优支持多指标优化，在摘要任务上带来3%至4%的ROUGE提升；LongGuide针对示例不足以传授任务语言和格式分布的问题，生成分别优化自评指标以及约束词元和句子层面输出的两类并行指南，在零样本和少样本设置中均提升超过5%。",
    "quote1": "compares generated and reference texts across these aspects, providing specific suggestions for prompt modification",
    "quote2": "generates two parallel streams of guidelines capturing task language and format properties"
  },
  {
    "pid": "PP14",
    "usable": true,
    "query": "在提升对话智能体的类人交互时，显式操纵信念、欲望和意图的ToM对齐与基于词性词汇画像的词汇对齐，在依赖的信息类型及所报告的效果或资源取舍上有什么不同？",
    "answer": "ToM对齐显式操纵信念、欲望和意图等心理状态信息，在两个LLaMA 3变体上把回复质量胜率分别提高到67%和63%；词汇对齐则从转写口语中构建按词性组织的个性化词汇画像，发现用10分钟语音形成、含5个形容词和连词条目及各10个其他词类条目的较小画像，能在表现与数据效率之间取得最佳平衡。",
    "quote1": "Experiments on two LLaMA 3 variants demonstrate that incorporating ToM informed alignment improves response quality",
    "quote2": "offered the best balance in both performance and data efficiency"
  },
  {
    "pid": "PP15",
    "usable": true,
    "query": "当检索与推荐系统都要在计算成本和输出有效性之间取舍时，Constella以查表编码器加速查询的时延—相关性结果，与B2B-Parts-Rec用业务上下文特征增强序列推荐的做法，各自依赖什么依据来证明值得采用？",
    "answer": "Constella允许在同一冻结索引上按请求切换编码器，其中查表式Zero把查询编码与搜索的中位耗时从21.3毫秒降到1.1毫秒，速度提升19倍并保留Stella相关分数的85%；B2B-Parts-Rec的FASER把SASRec与LightGBM结合，证明显式编码机器兼容性和购买近期性等B2B上下文特征可相对现有序列基线带来明显性能增益。",
    "quote1": "Zero took 1.1 ms, a 19x speedup, and retained 85% of Stella's relevance score.",
    "quote2": "FASER combines SASRec with LightGBM and serves as a proof of concept showing that explicitly encoding B2B-specific contextual features"
  },
  {
    "pid": "PP16",
    "usable": true,
    "query": "SACD依靠迭代式偏差辨析来降低单偏差和多偏差决策中的平均偏差，与S2LPP利用小模型选择模板以匹配大模型最优提示并降低成本，这两种提示适配思路所依赖的判断依据有何不同？",
    "answer": "SACD依据偏差判定、偏差分析和认知去偏三个顺序步骤反复改进提示，从而在金融、医疗和法律任务中处理单偏差及多偏差情形；S2LPP则依据不同规模LLM在问答和自然语言推理等任务上表现出的提示偏好一致性，让小模型为大模型挑选有效模板，在14个LLM上以较低提示工程成本匹配候选中的最优提示表现。",
    "quote1": "SACD achieves the lowest average bias scores in both single-bias and multi-bias settings.",
    "quote2": "use a smaller model to select effective prompt templates for a larger model"
  }
]
```
