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
> 7) 只输出一个 ```json 代码块，数组含本批对象：{"pid":"PP01","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}。不要输出任何解释、审阅或代码块外文字。
> 
> 下面是本批源文本：
> 
> ===== PP01 =====
> [文本1]
> Lighting the Way for BRIGHT: Reproducible Baselines with Anserini, Pyserini, and RankLLM
> 
> The BRIGHT benchmark is a dataset consisting of reasoning-intensive queries over diverse domains. We explore retrieval results on BRIGHT using a range of retrieval techniques, including sparse, dense, and fusion methods, and establish reproducible baselines. We then apply listwise reranking with large language models (LLMs) to further investigate the impact of reranking on reasoning-intensive queries. These baselines are integrated into popular retrieval and reranking toolkits Anserini, Pyserini, and RankLLM, with two-click reproducibility that makes them easy to build upon and convenient for further development. While attempting to reproduce the results reported in the original BRIGHT paper, we find that the provided BM25 scores differ notably from those that we obtain using Anserini and Pyserini. We discover that this difference is due to BRIGHT's implementation of BM25, which applies BM25 on the query rather than using the standard bag-of-words approach, as in Anserini, to construct query vectors. This difference has become increasingly relevant due to the rise of longer queries, with BRIGHT's lengthy reasoning-intensive queries being a prime example, and further accentuated by the increasing usage of retrieval-augmented generation, where LLM prompts can grow to be much longer than ''traditional'' search engine queries. Our observation signifies that it may be time to reconsider BM25 approaches going forward in order to better accommodate emerging applications. To facilitate this, we integrate query-side BM25 into both Anserini and Pyserini.
> [文本2]
> $\text{E}^2\text{Rank}$: Your Text Embedding can Also be an Effective and Efficient Listwise Reranker
> 
> Text embedding models serve as a fundamental component in real-world search applications. By mapping queries and documents into a shared embedding space, they deliver competitive retrieval performance with high efficiency. However, their ranking fidelity remains limited compared to dedicated rerankers, especially recent LLM-based listwise rerankers, which capture fine-grained query-document and document-document interactions. In this paper, we propose a simple yet effective unified framework \text{E}^2\text{Rank}, means Efficient Embedding-based Ranking (also means Embedding-to-Rank), which extends a single text embedding model to perform both high-quality retrieval and listwise reranking through continued training under a listwise ranking objective, thereby achieving strong effectiveness with remarkable efficiency. By applying cosine similarity between the query and document embeddings as a unified ranking function, the listwise ranking prompt, which is constructed from the original query and its candidate documents, serves as an enhanced query enriched with signals from the top-K documents, akin to pseudo-relevance feedback (PRF) in traditional retrieval models. This design preserves the efficiency and representational quality of the base embedding model while significantly improving its reranking performance. Empirically, \textrm{E}^2\text{Rank} achieves state-of-the-art results on the BEIR reranking benchmark and demonstrates competitive performance on the reasoning-intensive BRIGHT benchmark, with very low reranking latency. We also show that the ranking training process improves embedding performance on the MTEB benchmark. Our findings indicate that a single embedding model can effectively unify retrieval and reranking, offering both computational efficiency and competitive ranking accuracy.
> 
> ===== PP02 =====
> [文本1]
> Self-Routing RAG: Binding Selective Retrieval with Knowledge Verbalization
> 
> Selective retrieval improves the accuracy and efficiency of retrieval-augmented generation (RAG) by reducing distractions from low-quality retrievals. However, existing approaches underutilize the inherent knowledge of large language models (LLMs), leading to suboptimal retrieval decisions and degraded generation performance. To bridge this gap, we propose Self-Routing RAG (SR-RAG), a novel framework that binds selective retrieval with knowledge verbalization. SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge. To this end, we design a multi-task objective that jointly optimizes an LLM for knowledge source selection, knowledge verbalization, and response generation. SR-RAG further incorporates a nearest neighbor search mechanism at inference time to improve the accuracy of knowledge source decisions under domain shifts. Fine-tuning three LLMs with SR-RAG significantly improves both their response accuracy and reduces the inference latency. Compared to the strongest selective retrieval baseline, SR-RAG reduces the number of retrievals by 29% while improving performance by 5.1%.
> [文本2]
> After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> 
> Retrieval-augmented generation (RAG) is a promising paradigm, yet its trustworthiness remains a critical concern. A major vulnerability arises prior to generation: models often fail to balance parametric (internal) and retrieved (external) knowledge, particularly when the two sources conflict or are unreliable. To analyze these scenarios comprehensively, we construct the Trustworthiness Response Dataset (TRD) with 36,266 questions spanning four RAG settings. We reveal that existing approaches address isolated scenarios-prioritizing one knowledge source, naively merging both, or refusing answers-but lack a unified framework to handle different real-world conditions simultaneously. Therefore, we propose the BRIDGE framework, which dynamically determines a comprehensive response strategy of large language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies (trust internal/external knowledge, or refuse). Experiments show BRIDGE outperforms baselines by 5-15% in accuracy while maintaining balanced performance across all scenarios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications.
> 
> ===== PP03 =====
> [文本1]
> Unleashing the power of text for credit default prediction: Comparing human-written and generative AI-refined texts
> 
> This study explores the integration of a representative large language model, ChatGPT, into lending decision-making with a focus on credit default prediction. Specifically, we use ChatGPT to analyse and interpret loan assessments written by loan officers and generate refined versions of these texts. Our comparative analysis reveals significant differences between generative artificial intelligence (AI)-refined and human-written texts in terms of text length, semantic similarity, and linguistic representations. Using deep learning techniques, we show that incorporating unstructured text data, particularly ChatGPT-refined texts, alongside conventional structured data significantly enhances credit default predictions. Furthermore, we demonstrate how the contents of both human-written and ChatGPT-refined assessments contribute to the models' prediction and show that the effect of essential words is highly context-dependent. Moreover, we find that ChatGPT's analysis of borrower delinquency contributes the most to improving predictive accuracy. We also evaluate the business impact of the models based on human-written and ChatGPT-refined texts, and find that, in most cases, the latter yields higher profitability than the former. This study provides valuable insights into the transformative potential of generative AI in financial services.
> [文本2]
> A Financial Brain Scan of the LLM
> 
> Emerging techniques in computer science make it possible to "brain scan" large language models (LLMs), identify the plain-English concepts that guide their reasoning, and steer them while holding other factors constant. We show that this approach can map LLM-generated economic forecasts to concepts such as sentiment, technical analysis, and timing, and compute their relative importance without reducing performance. We also show that models can be steered to be more or less risk-averse, optimistic, or pessimistic, which allows researchers to correct or simulate biases. The method is transparent, lightweight, and replicable for empirical research in the social sciences.
> 
> ===== PP04 =====
> [文本1]
> Exploration of Plan-Guided Summarization for Narrative Texts: the Case of Small Language Models
> 
> Plan-guided summarization attempts to reduce hallucinations in small language models (SLMs) by grounding generated summaries to the source text, typically by targeting fine-grained details such as dates or named entities. In this work, we investigate whether plan-based approaches in SLMs improve summarization in long document, narrative tasks. Narrative texts' length and complexity often mean they are difficult to summarize faithfully. We analyze existing plan-guided solutions targeting fine-grained details, and also propose our own higher-level, narrative-based plan formulation. Our results show that neither approach significantly improves on a baseline without planning in either summary quality or faithfulness. Human evaluation reveals that while plan-guided approaches are often well grounded to their plan, plans are equally likely to contain hallucinations compared to summaries. As a result, the plan-guided summaries are just as unfaithful as those from models without planning. Our work serves as a cautionary tale to plan-guided approaches to summarization, especially for long, complex domains such as narrative texts. Code available at this https URL
> [文本2]
> Markov-Enhanced Clustering for Long Document Summarization: Tackling the 'Lost in the Middle' Challenge with Large Language Models
> 
> The rapid expansion of information from diverse sources has heightened the need for effective automatic text summarization, which condenses documents into shorter, coherent texts. Summarization methods generally fall into two categories: extractive, which selects key segments from the original text, and abstractive, which generates summaries by rephrasing the content coherently. Large language models have advanced the field of abstractive summarization, but they are resourceintensive and face significant challenges in retaining key information across lengthy documents, which we call being "lost in the middle". To address these issues, we propose a hybrid summarization approach that combines extractive and abstractive techniques. Our method splits the document into smaller text chunks, clusters their vector embeddings, generates a summary for each cluster that represents a key idea in the document, and constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas.
> 
> ===== PP05 =====
> [文本1]
> Exploration of Plan-Guided Summarization for Narrative Texts: the Case of Small Language Models
> 
> Plan-guided summarization attempts to reduce hallucinations in small language models (SLMs) by grounding generated summaries to the source text, typically by targeting fine-grained details such as dates or named entities. In this work, we investigate whether plan-based approaches in SLMs improve summarization in long document, narrative tasks. Narrative texts' length and complexity often mean they are difficult to summarize faithfully. We analyze existing plan-guided solutions targeting fine-grained details, and also propose our own higher-level, narrative-based plan formulation. Our results show that neither approach significantly improves on a baseline without planning in either summary quality or faithfulness. Human evaluation reveals that while plan-guided approaches are often well grounded to their plan, plans are equally likely to contain hallucinations compared to summaries. As a result, the plan-guided summaries are just as unfaithful as those from models without planning. Our work serves as a cautionary tale to plan-guided approaches to summarization, especially for long, complex domains such as narrative texts. Code available at this https URL
> [文本2]
> Beyond In-Context Learning: Aligning Long-form Generation of Large Language Models via Task-Inherent Attribute Guidelines
> 
> In-context learning (ICL) is an important yet not fully understood ability of pre-trained large language models (LLMs). It can greatly enhance task performance using a few examples, termed demonstrations, without fine-tuning. Although effective in question answering, ICL often underperforms in long-form generation tasks such as summarization. Under appropriately realistic assumptions, we empirically and theoretically show that ICL demonstrations alone are insufficient to teach LLMs the task language and format distributions for generation. We argue for explicit exposure to the task distributions and hypothesize that defining them by prompting enhances model performance. To this end, we present LongGuide, which efficiently generates two parallel streams of guidelines capturing task language and format properties: (i) Metric Guidelines (MGs) that instruct models to optimize self-evaluated metrics; and (ii) Output Constraint Guidelines (OCGs) that constrain generation at both token and sentence levels. LongGuide automatically selects the best combination of guidelines, improving both strong open- and closed-source LLMs by over 5% in both zero- and few-shot settings. We show that LongGuide is generalizable, learnable by weak models to enhance strong ones, and integrates synergistically with automatic prompt optimizers.
> 
> ===== PP06 =====
> [文本1]
> Beyond In-Context Learning: Aligning Long-form Generation of Large Language Models via Task-Inherent Attribute Guidelines
> 
> In-context learning (ICL) is an important yet not fully understood ability of pre-trained large language models (LLMs). It can greatly enhance task performance using a few examples, termed demonstrations, without fine-tuning. Although effective in question answering, ICL often underperforms in long-form generation tasks such as summarization. Under appropriately realistic assumptions, we empirically and theoretically show that ICL demonstrations alone are insufficient to teach LLMs the task language and format distributions for generation. We argue for explicit exposure to the task distributions and hypothesize that defining them by prompting enhances model performance. To this end, we present LongGuide, which efficiently generates two parallel streams of guidelines capturing task language and format properties: (i) Metric Guidelines (MGs) that instruct models to optimize self-evaluated metrics; and (ii) Output Constraint Guidelines (OCGs) that constrain generation at both token and sentence levels. LongGuide automatically selects the best combination of guidelines, improving both strong open- and closed-source LLMs by over 5% in both zero- and few-shot settings. We show that LongGuide is generalizable, learnable by weak models to enhance strong ones, and integrates synergistically with automatic prompt optimizers.
> [文本2]
> Cosmos: Compressed and Smooth Latent Space for Text Diffusion Modeling
> 
> Autoregressive language models dominate modern text generation, yet their sequential nature introduces fundamental limitations: decoding is slow, and maintaining global coherence remains challenging. Diffusion models offer a promising alternative by enabling parallel generation and flexible control; however, their application to text generation is hindered by the high dimensionality of token-level representations. We introduce Cosmos, a novel approach to text generation that operates entirely in a compressed, smooth latent space tailored specifically for diffusion. This space is learned using an autoencoder trained simultaneously for token-level reconstruction and alignment with frozen activations from a pretrained language encoder, providing robust semantic grounding and enabling effective perturbation-based augmentations. Empirically, we demonstrate that text representations can be compressed by $8\times$ while maintaining generation quality comparable to token-level diffusion models. Furthermore, increasing the latent sequence length allows Cosmos to surpass both diffusion-based and autoregressive baselines. We evaluate Cosmos on four diverse generative tasks including story generation, question generation, summarization, and detoxification and compare it with various generative paradigms. Cosmos achieves comparable or superior generation quality while offering more than $2\times$ faster inference. Code is released at \href{this https URL}{GitHub}
> 
> ===== PP07 =====
> [文本1]
> Interpersonal Memory Matters: A New Task for Proactive Dialogue Utilizing Conversational History
> 
> Proactive dialogue systems aim to empower chatbots with the capability of leading conversations towards specific targets, thereby enhancing user engagement and service autonomy. Existing systems typically target pre-defined keywords or entities, neglecting user attributes and preferences implicit in dialogue history, hindering the development of long-term user intimacy. To address these challenges, we take a radical step towards building a more human-like conversational agent by integrating proactive dialogue systems with long-term memory into a unified framework. Specifically, we define a novel task named Memory-aware Proactive Dialogue (MapDia). By decomposing the task, we then propose an automatic data construction method and create the first Chinese Memory-aware Proactive Dataset (ChMapData). Furthermore, we introduce a joint framework based on Retrieval Augmented Generation (RAG), featuring three modules: Topic Summarization, Topic Retrieval, and Proactive Topic-shifting Detection and Generation, designed to steer dialogues towards relevant historical topics at the right time. The effectiveness of our dataset and models is validated through both automatic and human evaluations. We release the open-source framework and dataset at this https URL.
> [文本2]
> Teacher Demonstrations in a BabyLM's Zone of Proximal Development for Contingent Multi-Turn Interaction
> 
> Multi-turn dialogues between a child and a caregiver are characterized by a property called contingency - that is, prompt, direct, and meaningful exchanges between interlocutors. We introduce ContingentChat, a teacher-student framework that benchmarks and improves multi-turn contingency in a BabyLM trained on 100M words. Using a novel alignment dataset for post-training, BabyLM generates responses that are more grammatical and cohesive. Experiments with adaptive teacher decoding strategies show limited additional gains. ContingentChat demonstrates the benefits of targeted post-training for dialogue quality and indicates that contingency remains a challenging goal for BabyLMs.
> 
> ===== PP08 =====
> [文本1]
> Finding Flawed Fictions: Evaluating Complex Reasoning in Language Models via Plot Hole Detection
> 
> Stories are a fundamental aspect of human experience. Engaging deeply with stories and spotting plot holes -- inconsistencies in a storyline that break the internal logic or rules of a story's world -- requires nuanced reasoning skills, including tracking entities and events and their interplay, abstract thinking, pragmatic narrative understanding, commonsense and social reasoning, and theory of mind. As Large Language Models (LLMs) increasingly generate, interpret, and modify text, rigorously assessing their narrative consistency and deeper language understanding becomes critical. However, existing benchmarks focus mainly on surface-level comprehension. In this work, we propose plot hole detection in stories as a proxy to evaluate language understanding and reasoning in LLMs. We introduce FlawedFictionsMaker, a novel algorithm to controllably and carefully synthesize plot holes in human-written stories. Using this algorithm, we construct a benchmark to evaluate LLMs' plot hole detection abilities in stories -- FlawedFictions -- , which is robust to contamination, with human filtering ensuring high quality. We find that state-of-the-art LLMs struggle in accurately solving FlawedFictions regardless of the reasoning effort allowed, with performance significantly degrading as story length increases. Finally, we show that LLM-based story summarization and story generation are prone to introducing plot holes, with more than 50% and 100% increases in plot hole detection rates with respect to human-written originals.
> [文本2]
> Metric Calculating Benchmark: Code-Verifiable Complicate Instruction Following Benchmark for Large Language Models
> 
> Recent frontier-level LLMs have saturated many previously difficult benchmarks, leaving little room for further differentiation. This progress highlights the need for challenging benchmarks that provide objective verification. In this paper, we introduce MCBench, a benchmark designed to evaluate whether LLMs can execute string-matching NLP metrics by strictly following step-by-step instructions. Unlike prior benchmarks that depend on subjective judgments or general reasoning, MCBench offers an objective, deterministic and codeverifiable evaluation. This setup allows us to systematically test whether LLMs can maintain accurate step-by-step execution, including instruction adherence, numerical computation, and long-range consistency in handling intermediate results. To ensure objective evaluation of these abilities, we provide a parallel reference code that can evaluate the accuracy of LLM output. We provide three evaluative metrics and three benchmark variants designed to measure the detailed instruction understanding capability of LLMs. Our analyses show that MCBench serves as an effective and objective tool for evaluating the capabilities of cutting-edge LLMs.

---

## 顾问答复

```json
[
  {
    "pid": "PP01",
    "usable": true,
    "query": "面对 BRIGHT 这类长而推理密集的查询，查询侧 BM25 所揭示的复现差异与 E²Rank 的嵌入式统一重排应如何在检索排序流程中区分作用层面，才不至于把二者误当作同一层面的替代？",
    "answer": "查询侧 BM25 涉及查询向量构造与词法匹配的复现口径：BRIGHT 的 BM25 在查询文本上应用 BM25，而 Anserini 等通常用词袋方式构造查询向量，这会显著影响长查询和 RAG 提示上的 BM25 分数，因此相关工具集成了 query-side BM25。E²Rank 则是在统一嵌入框架中让同一文本嵌入模型同时完成高质量检索与列表重排，通过列表排序目标继续训练，并用查询—文档嵌入的余弦相似度作为统一排序函数，把列表重排提示视为类似伪相关反馈的增强查询；它在 BRIGHT 上表现有竞争力且重排延迟低。二者分属查询与词法评分口径问题和嵌入检索—重排架构及效率问题。",
    "quote1": "BRIGHT's implementation of BM25, which applies BM25 on the query rather than using the standard bag-of-words approach",
    "quote2": "extends a single text embedding model to perform both high-quality retrieval and listwise reranking"
  },
  {
    "pid": "PP02",
    "usable": true,
    "query": "当检索结果不可靠或与模型内部知识冲突时，SR-RAG 的检索或自答动态选择与 BRIDGE 在生成前的知识采用或拒答策略，在决策机制上有何不同？",
    "answer": "SR-RAG 让 LLM 动态选择检索外部知识或表达自身参数知识，并用联合优化知识来源选择、知识表达和回答生成的多任务目标，同时在推理时加入最近邻搜索以应对域偏移；其结果显示相对最强选择性检索基线减少 29% 检索且性能提升 5.1%。BRIDGE 则针对生成前内部与外部知识冲突或不可靠的问题，用名为 soft bias 的自适应加权引导知识收集，再由 Maximum Soft-bias Decision Tree 判断应信任内部知识、外部知识还是拒答；在含 36,266 个问题、覆盖四种 RAG 设置的 TRD 上，准确率比基线高 5–15%。",
    "quote1": "SR-RAG enables an LLM to dynamically decide whether to retrieve external knowledge or verbalize its own parametric knowledge.",
    "quote2": "an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree"
  },
  {
    "pid": "PP03",
    "usable": true,
    "query": "同样考察大语言模型在金融判断中的作用时，ChatGPT 精炼贷款评估中贡献最大的分析内容，与通过“脑扫描”从经济预测中映射并可调节的概念，在可解释线索和干预方式上有何差异？",
    "answer": "前者显示，ChatGPT 对借款人拖欠情况的分析对提高违约预测准确率的贡献最大，精炼文本还总体提升预测并常在盈利性上优于人工文本，且关键词作用高度依赖语境。后者把 LLM 生成的经济预测映射到情绪、技术分析和择时等可解释概念，计算其相对重要性且不降低表现，还可把模型调节得更规避或偏好风险、更乐观或更悲观。前者是可验证的文本内容贡献与业务结果，后者是可映射、可操控的预测概念。",
    "quote1": "we find that ChatGPT's analysis of borrower delinquency contributes the most to improving predictive accuracy.",
    "quote2": "map LLM-generated economic forecasts to concepts such as sentiment, technical analysis, and timing"
  },
  {
    "pid": "PP04",
    "usable": true,
    "query": "面对长文档关键信息丢失和总结结果忠实度不足，计划引导的小模型方案与分块聚类后用马尔可夫链组织语义顺序的混合方案，在处理单元和控制方式上有何不同取向？",
    "answer": "计划引导方案在长叙事总结中即使紧贴计划，计划本身也可能与总结一样出现幻觉，因此两种计划方案在总结质量和忠实度上都未显著超过无计划基线。分块聚类—马尔可夫链方案则先切分长文档、对向量嵌入聚类并为各簇生成代表要点的总结，再用马尔可夫链图选择要点的语义顺序来构造最终总结，主要流程取向是以抽取式分块聚类和顺序组织缓解长文关键信息丢失。",
    "quote1": "neither approach significantly improves on a baseline without planning in either summary quality or faithfulness.",
    "quote2": "constructs the final summary by relying on a Markov chain graph when selecting the semantic order of ideas"
  },
  {
    "pid": "PP05",
    "usable": true,
    "query": "在长篇叙事总结这类长文本生成中，计划引导小模型方案因计划本身也会出现幻觉而未能改善忠实度，这一局限与 LongGuide 用指标指南和输出约束指南补足示例学习对任务分布暴露不足的做法有何不同？",
    "answer": "计划引导的小模型方案试图把生成总结锚定到源文本，但计划本身与总结一样可能出现幻觉，因而在长叙事任务上未能显著改善质量或忠实度。LongGuide 认为单靠上下文示例不足以教 LLM 生成所需的任务语言与格式分布，于是生成指标指南和输出约束指南两路显式规则，自动选择最佳组合，在零样本和少样本设置中把开源与闭源强模型的性能提高超过 5%。前者暴露的是计划层幻觉风险，后者重在显式补足任务分布和格式约束。",
    "quote1": "plans are equally likely to contain hallucinations compared to summaries",
    "quote2": "two parallel streams of guidelines capturing task language and format properties"
  },
  {
    "pid": "PP06",
    "usable": true,
    "query": "同样面向长文本生成，LongGuide 的显式任务指南与 Cosmos 的压缩平滑潜在空间扩散生成，在应对上下文示例不足和生成架构效率瓶颈上分别位于什么层面？",
    "answer": "LongGuide 针对上下文学习示范不足以暴露任务语言与格式分布的问题，用指标指南和输出约束指南从提示层面约束长文本生成，并在零样本与少样本下带来超过 5% 的提升。Cosmos 则针对自回归生成解码慢和全局连贯性问题，在压缩、平滑且为扩散设计的潜在空间中生成，通过同时做词级重建和与冻结语言编码器激活对齐的自编码器学习该空间，实现约 8 倍表示压缩，在四类生成任务上保持相当或更优质量且推理快两倍以上。二者分别属于提示与任务分布对齐层和生成架构与效率层。",
    "quote1": "ICL demonstrations alone are insufficient to teach LLMs the task language and format distributions for generation.",
    "quote2": "operates entirely in a compressed, smooth latent space tailored specifically for diffusion"
  },
  {
    "pid": "PP07",
    "usable": true,
    "query": "在需要利用多轮历史推进交流的对话系统中，MapDia 的检索增强历史话题机制与 ContingentChat 面向在 100M 词上训练的 BabyLM 的师生后训练，各自侧重培养哪一层面的对话能力？",
    "answer": "MapDia 把长期记忆与主动对话统一起来，面向历史中的用户属性和偏好，通过 RAG 的话题总结、话题检索及主动话题转移检测与生成，在合适时机把对话引向相关历史话题，并构建了 ChMapData。ContingentChat 则聚焦多轮交流中的回合间契合性，以师生框架和新的对齐数据后训练一个在 1 亿词上训练的 BabyLM，使其回应更合语法、更连贯；自适应教师解码只带来有限额外收益，而且回合间契合性仍是难点。前者侧重长期历史记忆驱动的话题主动性，后者侧重多轮回合的即时契合与连贯。",
    "quote1": "featuring three modules: Topic Summarization, Topic Retrieval, and Proactive Topic-shifting Detection and Generation",
    "quote2": "benchmarks and improves multi-turn contingency in a BabyLM trained on 100M words"
  },
  {
    "pid": "PP08",
    "usable": true,
    "query": "在评估大语言模型能力时，以故事情节漏洞检测为核心的 FlawedFictions 与要求按步骤执行字符串匹配指标的 MCBench，在推理对象和评分客观性上有何不同？",
    "answer": "FlawedFictions 用情节漏洞检测考察叙事推理，需要跟踪实体事件及其互动，还涉及抽象、语用叙事理解、常识与社会推理、心理理论等；它通过 FlawedFictionsMaker 可控合成漏洞并经人工筛选以抗污染，结果显示最先进 LLM 无论允许多少推理努力都难以准确解决，故事越长表现越差，且模型做故事总结或生成更易引入漏洞。MCBench 则考察模型能否严格按逐步指令执行字符串匹配类 NLP 指标，覆盖指令遵循、数值计算和中间结果的长程一致性，采用确定、可代码验证的评估并提供并行参考代码、三种指标和三种变体。前者侧重复杂叙事推理，后者侧重客观可验证的程序化指令执行。",
    "quote1": "state-of-the-art LLMs struggle in accurately solving FlawedFictions regardless of the reasoning effort allowed",
    "quote2": "execute string-matching NLP metrics by strictly following step-by-step instructions"
  }
]
```
