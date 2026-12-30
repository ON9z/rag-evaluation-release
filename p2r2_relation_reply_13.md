# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是论文配对关联审查员。下面每条给出同一检索主题下的两篇论文标题与摘要。请判断这两篇论文之间是否存在**具体的、可核验的研究关联**，足以自然地提出一个必须同时使用两篇摘要事实才能完整回答的单一问题。
> 判定 standard：
> - related=true 仅当两篇共享同一具体任务/问题/方法机制/评价对象，且能说清一个实质性连接（例如：解决同一问题的不同机制、同一任务上的互补方法、同一评测对象的不同诊断、彼此直接比较/对比）。
> - related=false 若只是同属一个大领域/宽泛主题（如都关于多模态、RAG、长文本、LLM评估），或仅共享通用术语/模型名，或只能机械并列成“两篇各自做了什么”，或一篇文章只是另一篇的背景/动机。
> - 不要因为都使用大模型、都做评测、都提同一模型名就判 true；必须有具体技术连接。
> - connection 用一句话（<=80中文）说明实质连接；related=false 时写“无具体连接”。
> 只输出一个 ```json 代码块，数组对象：{"pair_id":"P2R2C0001","related":true/false,"connection":"...","reason":"<=50字"}。不要输出解释或代码块外文字。
> 
> 下面是被审 pair：
> ===== P2R2C0395 =====
> [TITLE1] SQuARE: Sequential Question Answering Reasoning Engine for Enhanced Chain-of-Thought in Large Language Models
> [TEXT1]
> SQuARE: Sequential Question Answering Reasoning Engine for Enhanced Chain-of-Thought in Large Language Models
> 
> In the rapidly evolving field of Natural Language Processing, Large Language Models (LLMs) are tasked with increasingly complex reasoning challenges. Traditional methods like chain-of-thought prompting have shown promise but often fall short in fully leveraging a model's reasoning capabilities. This paper introduces SQuARE (Sequential Question Answering Reasoning Engine), a novel prompting technique designed to improve reasoning through a self-interrogation paradigm. Building upon CoT frameworks, SQuARE prompts models to generate and resolve multiple auxiliary questions before tackling the main query, promoting a more thorough exploration of various aspects of a topic. Our expansive evaluations, conducted with Llama 3 and GPT-4o models across multiple question-answering datasets, demonstrate that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in reasoning tasks. The code is publicly available at this https URL.
> 
> [TITLE2] Explainable Chain-of-Thought Reasoning: An Empirical Analysis on State-Aware Reasoning Dynamics
> [TEXT2]
> Explainable Chain-of-Thought Reasoning: An Empirical Analysis on State-Aware Reasoning Dynamics
> 
> Recent advances in chain-of-thought (CoT) prompting have enabled large language models (LLMs) to perform multi-step reasoning. However, the explainability of such reasoning remains limited, with prior work primarily focusing on local token-level attribution, such that the high-level semantic roles of reasoning steps and their transitions remain underexplored. In this paper, we introduce a state-aware transition framework that abstracts CoT trajectories into structured latent dynamics. Specifically, to capture the evolving semantics of CoT reasoning, each reasoning step is represented via spectral analysis of token-level embeddings and clustered into semantically coherent latent states. To characterize the global structure of reasoning, we model their progression as a Markov chain, yielding a structured and interpretable view of the reasoning process. This abstraction supports a range of analyses, including semantic role identification, temporal pattern visualization, and consistency evaluation.
> 
> ===== P2R2C0944 =====
> [TITLE1] Can Vision-Language Models Solve Visual Math Equations?
> [TEXT1]
> Can Vision-Language Models Solve Visual Math Equations?
> 
> Despite strong performance in visual understanding and language-based reasoning, Vision-Language Models (VLMs) struggle with tasks requiring integrated perception and symbolic computation. We study this limitation through visual equation solving, where mathematical equations are embedded in images, variables are represented by object icons, and coefficients must be inferred by counting. While VLMs perform well on textual equations, they fail on visually grounded counterparts. To understand this gap, we decompose the task into coefficient counting and variable recognition, and find that counting is the primary bottleneck, even when recognition is accurate. We also observe that composing recognition and reasoning introduces additional errors, highlighting challenges in multi-step visual reasoning. Finally, as equation complexity increases, symbolic reasoning itself becomes a limiting factor. These findings reveal key weaknesses in current VLMs and point toward future improvements in visually grounded mathematical reasoning.
> 
> [TITLE2] Multilingual Vision-Language Models, A Survey
> [TEXT2]
> Multilingual Vision-Language Models, A Survey
> 
> This survey examines multilingual vision-language models that process text and images across languages. We review 33 models and 23 benchmarks, spanning encoder-only and generative architectures, and identify a key tension between language neutrality (consistent cross-lingual representations) and cultural awareness (adaptation to cultural contexts). Current training methods favor neutrality through contrastive learning, while cultural awareness depends on diverse data. Two-thirds of evaluation benchmarks use translation-based approaches prioritizing semantic consistency, though recent work incorporates culturally grounded content. We find discrepancies in cross-lingual capabilities and gaps between training objectives and evaluation goals.
> 
> ===== P2R2C0997 =====
> [TITLE1] Intuition-Guided Latent Reasoning for LLM-Based Recommendation
> [TEXT1]
> Intuition-Guided Latent Reasoning for LLM-Based Recommendation
> 
> Large Language Models (LLMs) have demonstrated impressive reasoning capabilities in complex problem-solving tasks, motivating their use for preference reasoning in recommender systems. Latent reasoning, which operates in continuous hidden spaces rather than discrete tokens, has recently emerged as a promising paradigm for LLM-based recommendation. However, existing methods often start from unconstrained reasoning points, where hidden representations are misaligned with target item embeddings, leading to suboptimal reasoning trajectories.
> Inspired by cognitive neuroscience, which suggests that human multi-step reasoning is guided by intuition as a latent prior, we propose \emph{IntuRec}, a two-stage framework that anchors latent reasoning with \emph{recommendation intuition}. In the extraction stage, the LLM-based recommender generates a top- candidate set based on users' histories as the source of intuition. In the injection stage, the candidate set is transformed into a preference-aligned intuition embedding using self- and cross-attention mechanisms, which initializes the reasoning start point and guides subsequent latent reasoning. By providing a semantically grounded starting point, IntuRec efficiently explores the preference space along more accurate reasoning trajectories. Extensive experiments on multiple real-world datasets demonstrate that IntuRec consistently outperforms state-of-the-art baselines. We release our code at this https URL.
> 
> [TITLE2] B2B-Parts-Rec: A Novel Dataset to Study Business-to-Business Recommendation Problems
> [TEXT2]
> B2B-Parts-Rec: A Novel Dataset to Study Business-to-Business Recommendation Problems
> 
> Recommender systems (RS) research is dominated almost entirely by Business-to-Consumer (B2C) benchmarks, such as e-commerce and media streaming, partly because of the wide availability of public datasets in these domains. The Business-to-Business (B2B) domain remains comparatively unexplored, largely because inter-and intra-company transactional data are highly proprietary and no comparable public datasets exist. To support the development of RS tailored to the B2B setting, we introduce B2B-Parts-Rec, the first publicly available large-scale dataset of real-world B2B industrial procurement transactions, comprising 24,512 orders with 285,919 order lines collected over six years from a global network of industrial companies operating in the food and beverage manufacturing sector. After a rigorous anonymization process, we release an analysis pipeline that characterizes the domain's distinctive statistical properties, including a strong popularity skew, marked seasonality, and a pronounced dominance of repeat purchases over item discovery. Furthermore, we provide a reproducible evaluation framework for sequential recommendation models, including a repeat-aware baseline, considering two complementary evaluation protocols. To demonstrate that our dataset indeed contains features suitable for designing novel B2B recommendation models, we conduct experiments with a two-stage hybrid re-ranking approach, FASER (Feature-Augmented Sequential Ranking). FASER combines SASRec with LightGBM and serves as a proof of concept showing that explicitly encoding B2B-specific contextual features, such as machine compatibility and purchase recency, can lead to marked performance gains over existing sequential baselines. All code is publicly available at this https URL, and the dataset is archived on Zenodo at this https URL.
> 
> ===== P2R2C0236 =====
> [TITLE1] From Priest to Doctor: Domain Adaptation for Low-Resource Neural Machine Translation
> [TEXT1]
> From Priest to Doctor: Domain Adaptation for Low-Resource Neural Machine Translation
> 
> Many of the world's languages have insufficient data to train high-performing general neural machine translation (NMT) models, let alone domain-specific models, and often the only available parallel data are small amounts of religious texts. Hence, domain adaptation (DA) is a crucial issue faced by contemporary NMT and has, so far, been underexplored for low-resource languages. In this paper, we evaluate a set of methods from both low-resource NMT and DA in a realistic setting, in which we aim to translate between a high-resource and a low-resource language with access to only: a) parallel Bible data, b) a bilingual dictionary, and c) a monolingual target-domain corpus in the high-resource language. Our results show that the effectiveness of the tested methods varies, with the simplest one, DALI, being most effective. We follow up with a small human evaluation of DALI, which shows that there is still a need for more careful investigation of how to accomplish DA for low-resource NMT.
> 
> [TITLE2] Compensating for Data with Reasoning: Low-Resource Machine Translation with LLMs
> [TEXT2]
> Compensating for Data with Reasoning: Low-Resource Machine Translation with LLMs
> 
> Large Language Models (LLMs) have demonstrated strong capabilities in multilingual machine translation, sometimes even outperforming traditional neural systems. However, previous research has highlighted the challenges of using LLMs, particularly with prompt engineering, for low-resource languages. In this work, we introduce Fragment-Shot Prompting, a novel in-context learning method that segments input and retrieves translation examples based on syntactic coverage, along with Pivoted Fragment-Shot, an extension that enables translation without direct parallel data. We evaluate these methods using GPT-3.5, GPT-4o, o1-mini, LLaMA-3.3, and DeepSeek-R1 for translation between Italian and two Ladin variants, revealing three key findings: (1) Fragment-Shot Prompting is effective for translating into and between the studied low-resource languages, with syntactic coverage positively correlating with translation quality; (2) Models with stronger reasoning abilities make more effective use of retrieved knowledge, generally produce better translations, and enable Pivoted Fragment-Shot to significantly improve translation quality between the Ladin variants; and (3) prompt engineering offers limited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release our code and the retrieval corpora.
> 
> ===== P2R2C0011 =====
> [TITLE1] Financial sentiment analysis using FinBERT with application in predicting stock movement
> [TEXT1]
> Financial sentiment analysis using FinBERT with application in predicting stock movement
> 
> We apply sentiment analysis in financial context using FinBERT, and build a deep neural network model based on LSTM to predict the movement of financial market movement. We apply this model on stock news dataset, and compare its effectiveness to BERT, LSTM and classical ARIMA model. We find that sentiment is an effective factor in predicting market movement. We also propose several method to improve the model.
> 
> [TITLE2] Digital Transformation and Corporate Financial Asset Allocation: Evidence from China
> [TEXT2]
> Digital Transformation and Corporate Financial Asset Allocation: Evidence from China
> 
> Against the backdrop of rapid technological advancement and the deepening digital economy, this study examines the causal impact of digital transformation on corporate financial asset allocation in China. Using data from A-share listed companies from 2010 to 2022, we construct a firm-level digitalization index based on text analysis of annual reports and differentiate financial asset allocation into long-term and short-term dimensions. Employing fixed-effects models and a staggered difference-in-differences (DID) design, we find that digital transformation significantly promotes corporate financial asset allocation, with a more pronounced effect on short-term than long-term allocations. Mechanism analyses reveal that digitalization operates through dual channels: broadening investment avenues and enhancing information processing capabilities. Specifically, it enables firms to allocate long-term high-yield financial instruments, thereby optimizing the maturity structure of assets, while also improving information efficiency, curbing inefficient investments, and reallocating capital toward more productive financial assets. Heterogeneity analysis indicates that firms in non-eastern regions, state-owned enterprises, and larger firms are more responsive in short-term allocation, whereas eastern regions, non-state-owned enterprises, and small and medium-sized enterprises benefit more in long-term allocation. Our findings provide micro-level evidence and mechanistic insights into how digital transformation reshapes corporate financial decision-making, offering important implications for both policymakers and firms.
> 
> ===== P2R2C0905 =====
> [TITLE1] CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset
> [TEXT1]
> CUS-QA: Local-Knowledge-Oriented Open-Ended Question Answering Dataset
> 
> We introduce CUS-QA, a benchmark for open-ended regional question answering that encompasses both textual and visual modalities. We also provide strong baselines using state-of-the-art large language models (LLMs). Our dataset consists of manually curated questions and answers grounded in Wikipedia, created by native speakers from Czechia, Slovakia, and Ukraine, with accompanying English translations. It includes both purely textual questions and those requiring visual understanding. We evaluate state-of-the-art LLMs through prompting and complement this with human judgments of answer correctness. Using these human evaluations, we analyze the reliability of existing automatic evaluation metrics. Our baseline results show that even the best open-weight LLMs achieve only around 50% accuracy on textual questions and below 30% on visual questions. LLM-based evaluation metrics show strong correlation with human judgment, while traditional string-overlap metrics perform surprisingly well due to the prevalence of named entities in answers.
> 
> [TITLE2] M3TQA: Massively Multilingual Multitask Table Question Answering
> [TEXT2]
> M3TQA: Massively Multilingual Multitask Table Question Answering
> 
> Tabular data is a fundamental component of real-world information systems, yet most research in table understanding remains confined to English, leaving multilingual comprehension significantly underexplored. Existing multilingual table benchmarks suffer from geolinguistic imbalance - overrepresenting certain languages and lacking sufficient scale for rigorous cross-lingual analysis. To address these limitations, we introduce a comprehensive framework for massively multilingual multitask table question answering, featuring m3TQA-Instruct, a large-scale benchmark spanning 97 languages across diverse language families, including underrepresented and low-resource languages. We construct m3TQA by curating 50 real-world tables in Chinese and English, then applying a robust six-step LLM-based translation pipeline powered by DeepSeek and GPT-4o, achieving high translation fidelity with a median BLEU score of 60.19 as validated through back-translation. The benchmark includes 2,916 professionally annotated question-answering pairs across four tasks designed to evaluate nuanced table reasoning capabilities. Experiments on state-of-the-art LLMs reveal critical insights into cross-lingual generalization, demonstrating that synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages. M3T-Bench establishes a new standard for multilingual table understanding, providing both a challenging evaluation platform and a scalable methodology for future research.
> 
> ===== P2R2C0688 =====
> [TITLE1] Chain-of-Thought Tokens are Computer Program Variables
> [TEXT1]
> Chain-of-Thought Tokens are Computer Program Variables
> 
> Chain-of-thoughts (CoT) requires large language models (LLMs) to generate intermediate steps before reaching the final answer, and has been proven effective to help LLMs solve complex reasoning tasks. However, the inner mechanism of CoT still remains largely unclear. In this paper, we empirically study the role of CoT tokens in LLMs on two compositional tasks: multi-digit multiplication and dynamic programming. While CoT is essential for solving these problems, we find that preserving only tokens that store intermediate results would achieve comparable performance. Furthermore, we observe that storing intermediate results in an alternative latent form will not affect model performance. We also randomly intervene some values in CoT, and notice that subsequent CoT tokens and the final answer would change correspondingly. These findings suggest that CoT tokens may function like variables in computer programs but with potential drawbacks like unintended shortcuts and computational complexity limits between tokens. The code and data are available at this https URL.
> 
> [TITLE2] Explainable Chain-of-Thought Reasoning: An Empirical Analysis on State-Aware Reasoning Dynamics
> [TEXT2]
> Explainable Chain-of-Thought Reasoning: An Empirical Analysis on State-Aware Reasoning Dynamics
> 
> Recent advances in chain-of-thought (CoT) prompting have enabled large language models (LLMs) to perform multi-step reasoning. However, the explainability of such reasoning remains limited, with prior work primarily focusing on local token-level attribution, such that the high-level semantic roles of reasoning steps and their transitions remain underexplored. In this paper, we introduce a state-aware transition framework that abstracts CoT trajectories into structured latent dynamics. Specifically, to capture the evolving semantics of CoT reasoning, each reasoning step is represented via spectral analysis of token-level embeddings and clustered into semantically coherent latent states. To characterize the global structure of reasoning, we model their progression as a Markov chain, yielding a structured and interpretable view of the reasoning process. This abstraction supports a range of analyses, including semantic role identification, temporal pattern visualization, and consistency evaluation.
> 
> ===== P2R2C0071 =====
> [TITLE1] Modelling Multimodal Integration in Human Concept Processing with Vision-Language Models
> [TEXT1]
> Modelling Multimodal Integration in Human Concept Processing with Vision-Language Models
> 
> Text representations from language models have proven remarkably predictive of human neural activity involved in language processing, with the recent transformer-based models outperforming previous architectures in downstream tasks and prediction of brain responses. However, the word representations learnt by language-only models may be limited in that they lack sensory information from other modalities, which several cognitive and neuroscience studies showed to be reflected in human meaning representations. Here, we leverage current pre-trained vision-language models (VLMs) to investigate whether the integration of visuo-linguistic information they operate leads to representations that are more aligned with human brain activity than those obtained by models trained with language-only input. We focus on fMRI responses recorded while participants read concept words in the context of either a full sentence or a picture. Our results reveal that VLM representations correlate more strongly than those by language-only models with activations in brain areas functionally related to language processing. Additionally, we find that transformer-based vision-language encoders -- e.g., LXMERT and VisualBERT -- yield more brain-aligned representations than generative VLMs, whose autoregressive abilities do not seem to provide an advantage when modelling single words. Finally, our ablation analyses suggest that the high brain alignment achieved by some of the VLMs we evaluate results from semantic information acquired specifically during multimodal pretraining as opposed to being already encoded in their unimodal modules. Altogether, our findings indicate an advantage of multimodal models in predicting human brain activations, which reveals that modelling language and vision integration has the potential to capture the multimodal nature of human concept representations.
> 
> [TITLE2] Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> [TEXT2]
> Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> 
> # Computer Science > Computation and Language
> arXiv:2411.03888 (cs)
> [Submitted on 6 Nov 2024 (v1), last revised 17 Feb 2025 (this version, v2)]
> # Title:Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> View a PDF of the paper titled Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models, by Minh Duc Bui and 2 other authors
> Hate speech moderation on global platforms poses unique challenges due to the multimodal and multilingual nature of content, along with the varying cultural perceptions. How well do current vision-language models (VLMs) navigate these nuances? To investigate this, we create the first multimodal and multilingual parallel hate speech dataset, annotated by a multicultural set of annotators, called Multi3Hate. It contains 300 parallel meme samples across 5 languages: English, German, Spanish, Hindi, and Mandarin. We demonstrate that cultural background significantly affects multimodal hate speech annotation in our dataset. The average pairwise agreement among countries is just 74%, significantly lower than that of randomly selected annotator groups. Our qualitative analysis indicates that the lowest pairwise label agreement-only 67% between the USA and India-can be attributed to cultural factors. We then conduct experiments with 5 large VLMs in a zero-shot setting, finding that these models align more closely with annotations from the US than with those from other cultures, even when the memes and prompts are presented in the dominant language of the other culture. Code and dataset are available at this https URL.
> Comments: | Accepted to NAACL 2025 Main (Camera-Ready Version) 
> Subjects: | Computation and Language (cs.CL) 
> Cite as: | arXiv:2411.03888 [cs.CL] 
> (or arXiv:2411.03888v2 [cs.CL] for this version)  
>  https://doi.org/10.48550/arXiv.2411.03888
> arXiv-issued DOI via DataCite
> ## Submission history
> From: Minh Duc Bui [view email]
> 
> ===== P2R2C0128 =====
> [TITLE1] Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation
> [TEXT1]
> Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation
> 
> Large Language Models (LLMs) have demonstrated significant performance improvements across various cognitive tasks. An emerging application is using LLMs to enhance retrieval-augmented generation (RAG) capabilities. These systems require LLMs to understand user queries, retrieve relevant information, and synthesize coherent and accurate responses. Given the increasing real-world deployment of such systems, comprehensive evaluation becomes crucial. To this end, we propose FRAMES (Factuality, Retrieval, And reasoning MEasurement Set), a high-quality evaluation dataset designed to test LLMs' ability to provide factual responses, assess retrieval capabilities, and evaluate the reasoning required to generate final answers. While previous work has provided datasets and benchmarks to evaluate these abilities in isolation, FRAMES offers a unified framework that provides a clearer picture of LLM performance in end-to-end RAG scenarios. Our dataset comprises challenging multi-hop questions that require the integration of information from multiple sources. We present baseline results demonstrating that even state-of-the-art LLMs struggle with this task, achieving 0.40 accuracy with no retrieval. The accuracy is significantly improved with our proposed multi-step retrieval pipeline, achieving an accuracy of 0.66 (>50% improvement). We hope our work will help bridge evaluation gaps and assist in developing more robust and capable RAG systems.
> 
> [TITLE2] After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> [TEXT2]
> After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> 
> Retrieval-augmented generation (RAG) is a promising paradigm, yet its trustworthiness remains a critical concern. A major vulnerability arises prior to generation: models often fail to balance parametric (internal) and retrieved (external) knowledge, particularly when the two sources conflict or are unreliable. To analyze these scenarios comprehensively, we construct the Trustworthiness Response Dataset (TRD) with 36,266 questions spanning four RAG settings. We reveal that existing approaches address isolated scenarios-prioritizing one knowledge source, naively merging both, or refusing answers-but lack a unified framework to handle different real-world conditions simultaneously. Therefore, we propose the BRIDGE framework, which dynamically determines a comprehensive response strategy of large language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies (trust internal/external knowledge, or refuse). Experiments show BRIDGE outperforms baselines by 5-15% in accuracy while maintaining balanced performance across all scenarios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications.
> 
> ===== P2R2C0579 =====
> [TITLE1] Assessing Consistency and Reproducibility in the Outputs of Large Language Models: Evidence Across Diverse Finance and Accounting Tasks
> [TEXT1]
> Assessing Consistency and Reproducibility in the Outputs of Large Language Models: Evidence Across Diverse Finance and Accounting Tasks
> 
> This study provides the first comprehensive assessment of consistency and reproducibility in Large Language Model (LLM) outputs in finance and accounting research. We evaluate how consistently LLMs produce outputs given identical inputs through extensive experimentation with 50 independent runs across five common tasks: classification, sentiment analysis, summarization, text generation, and prediction. Using three OpenAI models (GPT-3.5-turbo, GPT-4o-mini, and GPT-4o), we generate over 3.4 million outputs from diverse financial source texts and data, covering MD&As, FOMC statements, finance news articles, earnings call transcripts, and financial statements. Our findings reveal substantial but task-dependent consistency, with binary classification and sentiment analysis achieving near-perfect reproducibility, while complex tasks show greater variability. More advanced models do not consistently demonstrate better consistency and reproducibility, with task-specific patterns emerging. LLMs significantly outperform expert human annotators in consistency and maintain high agreement even where human experts significantly disagree. We further find that simple aggregation strategies across 3-5 runs dramatically improve consistency. We also find that aggregation may come with an additional benefit of improved accuracy for sentiment analysis when using newer models. Simulation analysis reveals that despite measurable inconsistency in LLM outputs, downstream statistical inferences remain remarkably robust. These findings address concerns about what we term "G-hacking," the selective reporting of favorable outcomes from multiple generative AI runs, by demonstrating that such risks are relatively low for finance and accounting tasks.
> 
> [TITLE2] Sentiment Analysis of Financial Text Using Quantum Language Processing QDisCoCirc
> [TEXT2]
> Sentiment Analysis of Financial Text Using Quantum Language Processing QDisCoCirc
> 
> We apply quantum distributional compositional circuit (QDisCoCirc) to 3-class sentiment analysis of financial text. In our classical simulations, we keep the Hilbert-space dimension manageable by decomposing each sentence into short contiguous chunks. Each chunk is mapped to a shallow quantum circuit, and the resulting Bloch vectors are used as a sequence of quantum tokens. Simple averaging of chunk vectors ignores word order and syntactic roles. We therefore add a small Transformer encoder over the raw Bloch-vector sequence and attach a CCG-based type embedding to each chunk. This hybrid design preserves physically interpretable semantic axes of quantum tokens while allowing the classical side to model word order and long-range dependencies. The sequence model improves test macro-F1 over the averaging baseline and chunk-level attribution further shows that evidential mass concentrates on a small number of chunks, that type embeddings are used more reliably for correctly predicted sentences. For real-world quantum language processing applications in finance, future key challenges include circuit designs that avoid chunking and the design of inter-chunk fusion layers.
> 
> ===== P2R2C0348 =====
> [TITLE1] Demystifying Long Chain-of-Thought Reasoning in LLMs
> [TEXT1]
> Demystifying Long Chain-of-Thought Reasoning in LLMs
> 
> Scaling inference compute enhances reasoning in large language models (LLMs), with long chains-of-thought (CoTs) enabling strategies like backtracking and error correction. Reinforcement learning (RL) has emerged as a crucial method for developing these capabilities, yet the conditions under which long CoTs emerge remain unclear, and RL training requires careful design choices. In this study, we systematically investigate the mechanics of long CoT reasoning, identifying the key factors that enable models to generate long CoT trajectories. Through extensive supervised fine-tuning (SFT) and RL experiments, we present four main findings: (1) While SFT is not strictly necessary, it simplifies training and improves efficiency; (2) Reasoning capabilities tend to emerge with increased training compute, but their development is not guaranteed, making reward shaping crucial for stabilizing CoT length growth; (3) Scaling verifiable reward signals is critical for RL. We find that leveraging noisy, web-extracted solutions with filtering mechanisms shows strong potential, particularly for out-of-distribution (OOD) tasks such as STEM reasoning; and (4) Core abilities like error correction are inherently present in base models, but incentivizing these skills effectively for complex tasks via RL demands significant compute, and measuring their emergence requires a nuanced approach. These insights provide practical guidance for optimizing training strategies to enhance long CoT reasoning in LLMs. Our code is available at: this https URL.
> 
> [TITLE2] SQuARE: Sequential Question Answering Reasoning Engine for Enhanced Chain-of-Thought in Large Language Models
> [TEXT2]
> SQuARE: Sequential Question Answering Reasoning Engine for Enhanced Chain-of-Thought in Large Language Models
> 
> In the rapidly evolving field of Natural Language Processing, Large Language Models (LLMs) are tasked with increasingly complex reasoning challenges. Traditional methods like chain-of-thought prompting have shown promise but often fall short in fully leveraging a model's reasoning capabilities. This paper introduces SQuARE (Sequential Question Answering Reasoning Engine), a novel prompting technique designed to improve reasoning through a self-interrogation paradigm. Building upon CoT frameworks, SQuARE prompts models to generate and resolve multiple auxiliary questions before tackling the main query, promoting a more thorough exploration of various aspects of a topic. Our expansive evaluations, conducted with Llama 3 and GPT-4o models across multiple question-answering datasets, demonstrate that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in reasoning tasks. The code is publicly available at this https URL.
> 
> ===== P2R2C0752 =====
> [TITLE1] After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> [TEXT1]
> After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> 
> Retrieval-augmented generation (RAG) is a promising paradigm, yet its trustworthiness remains a critical concern. A major vulnerability arises prior to generation: models often fail to balance parametric (internal) and retrieved (external) knowledge, particularly when the two sources conflict or are unreliable. To analyze these scenarios comprehensively, we construct the Trustworthiness Response Dataset (TRD) with 36,266 questions spanning four RAG settings. We reveal that existing approaches address isolated scenarios-prioritizing one knowledge source, naively merging both, or refusing answers-but lack a unified framework to handle different real-world conditions simultaneously. Therefore, we propose the BRIDGE framework, which dynamically determines a comprehensive response strategy of large language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies (trust internal/external knowledge, or refuse). Experiments show BRIDGE outperforms baselines by 5-15% in accuracy while maintaining balanced performance across all scenarios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications.
> 
> [TITLE2] When Retrieval Succeeds and Fails: Rethinking Retrieval-Augmented Generation for LLMs
> [TEXT2]
> When Retrieval Succeeds and Fails: Rethinking Retrieval-Augmented Generation for LLMs
> 
> Large Language Models (LLMs) have enabled a wide range of applications through their powerful capabilities in language understanding and generation. However, as LLMs are trained on static corpora, they face difficulties in addressing rapidly evolving information or domain-specific queries. Retrieval-Augmented Generation (RAG) was developed to overcome this limitation by integrating LLMs with external retrieval mechanisms, allowing them to access up-to-date and contextually relevant knowledge. However, as LLMs themselves continue to advance in scale and capability, the relative advantages of traditional RAG frameworks have become less pronounced and necessary. Here, we present a comprehensive review of RAG, beginning with its overarching objectives and core components. We then analyze the key challenges within RAG, highlighting critical weakness that may limit its effectiveness. Finally, we showcase applications where LLMs alone perform inadequately, but where RAG, when combined with LLMs, can substantially enhance their effectiveness. We hope this work will encourage researchers to reconsider the role of RAG and inspire the development of next-generation RAG systems.
> 
> ===== P2R2C0494 =====
> [TITLE1] How Well do LLMs Compress Their Own Chain-of-Thought? A Token Complexity Approach
> [TEXT1]
> How Well do LLMs Compress Their Own Chain-of-Thought? A Token Complexity Approach
> 
> Chain-of-thought prompting has emerged as a powerful technique for enabling large language models (LLMs) to solve complex reasoning tasks. However, these reasoning chains can be verbose, raising concerns about efficiency. In response, recent works have sought to decrease response lengths through simple prompting strategies (e.g. 'be concise'). In this work, we conduct the first systematic study of the relationship between reasoning length and model performance across a diverse range of compression instructions (e.g. 'use 10 words or less' or 'remove all punctuation'). In doing so, we discover a universal tradeoff between reasoning length and accuracy that persists across even very distinct reasoning chains. We demonstrate that this tradeoff emerges from a sharp threshold behavior at the question level: each task has an intrinsic 'token complexity' - a minimal number of tokens required for successful problem-solving. We show how token complexity enables us to compute information-theoretic limits on the accuracy-compression tradeoff, and find that prompt-based compression strategies operate far from these theoretical limits. This suggests there may be significant room for improvement and our framework provides a benchmark to help researchers evaluate progress in reasoning efficiency. Our work also highlights the importance of adaptive compression -- giving shorter responses for easier questions -- and we show that token complexity is a useful tool for measuring this capability.
> 
> [TITLE2] Adaptive Deep Reasoning: Triggering Deep Thinking When Needed
> [TEXT2]
> Adaptive Deep Reasoning: Triggering Deep Thinking When Needed
> 
> Large language models (LLMs) have shown impressive capabilities in handling complex tasks through long-chain reasoning. However, the extensive reasoning steps involved can significantly increase computational costs, posing challenges for real-world deployment. Recent efforts have focused on optimizing reasoning efficiency by shortening the Chain-of-Thought (CoT) reasoning processes through various approaches, such as length-aware prompt engineering, supervised fine-tuning on CoT data with variable lengths, and reinforcement learning with length penalties. Although these methods effectively reduce reasoning length, they still necessitate an initial reasoning phase. More recent approaches have attempted to integrate long-chain and short-chain reasoning abilities into a single model, yet they still rely on manual control to toggle between short and long CoT. In this work, we propose a novel approach that autonomously switches between short and long reasoning chains based on problem complexity. Our method begins with supervised fine-tuning of the base model to equip both long-chain and short-chain reasoning abilities. We then employ reinforcement learning to further balance short and long CoT generation while maintaining accuracy through two key strategies: first, integrating reinforcement learning with a long-short adaptive group-wise reward strategy to assess prompt complexity and provide corresponding rewards; second, implementing a logit-based reasoning mode switching loss to optimize the model's initial token choice, thereby guiding the selection of the reasoning type. Evaluations on mathematical datasets demonstrate that our model can dynamically switch between long-chain and short-chain reasoning modes without substantially sacrificing performance. This advancement enhances the practicality of reasoning in large language models for real-world applications.
> 
> ===== P2R2C0514 =====
> [TITLE1] Vision-Language Models Struggle to Align Entities across Modalities
> [TEXT1]
> Vision-Language Models Struggle to Align Entities across Modalities
> 
> Cross-modal entity linking refers to the ability to align entities and their attributes across different modalities. While cross-modal entity linking is a fundamental skill needed for real-world applications such as multimodal code generation, fake news detection, or scene understanding, it has not been thoroughly studied in the literature. In this paper, we introduce a new task and benchmark to address this gap. Our benchmark, MATE, consists of 5.5k evaluation instances featuring visual scenes aligned with their textual representations. To evaluate cross-modal entity linking performance, we design a question-answering task that involves retrieving one attribute of an object in one modality based on a unique attribute of that object in another modality. We evaluate state-of-the-art Vision-Language Models (VLMs) and humans on this task, and find that VLMs struggle significantly compared to humans, particularly as the number of objects in the scene increases. Our analysis also shows that, while chain-of-thought prompting can improve VLM performance, models remain far from achieving human-level proficiency. These findings highlight the need for further research in cross-modal entity linking and show that MATE is a strong benchmark to support that progress.
> 
> [TITLE2] Multilingual Vision-Language Models, A Survey
> [TEXT2]
> Multilingual Vision-Language Models, A Survey
> 
> This survey examines multilingual vision-language models that process text and images across languages. We review 33 models and 23 benchmarks, spanning encoder-only and generative architectures, and identify a key tension between language neutrality (consistent cross-lingual representations) and cultural awareness (adaptation to cultural contexts). Current training methods favor neutrality through contrastive learning, while cultural awareness depends on diverse data. Two-thirds of evaluation benchmarks use translation-based approaches prioritizing semantic consistency, though recent work incorporates culturally grounded content. We find discrepancies in cross-lingual capabilities and gaps between training objectives and evaluation goals.
> 
> ===== P2R2C0304 =====
> [TITLE1] Improving Retrieval-Augmented Generation through Multi-Agent Reinforcement Learning
> [TEXT1]
> Improving Retrieval-Augmented Generation through Multi-Agent Reinforcement Learning
> 
> Retrieval-augmented generation (RAG) is widely utilized to incorporate external knowledge into large language models, thereby enhancing factuality and reducing hallucinations in question-answering (QA) tasks. A standard RAG pipeline consists of several components, such as query rewriting, document retrieval, document filtering, and answer generation. However, these components are typically optimized separately through supervised fine-tuning, which can lead to misalignments between the objectives of individual components and the overarching aim of generating accurate answers. Although recent efforts have explored using reinforcement learning (RL) to optimize specific RAG components, these approaches often focus on simple pipelines with only two components or do not adequately address the complex interdependencies and collaborative interactions among the modules. To overcome these limitations, we propose treating the complex RAG pipeline with multiple components as a multi-agent cooperative task, in which each component can be regarded as an RL agent. Specifically, we present MMOA-RAG, Multi-Module joint Optimization Algorithm for RAG, which employs multi-agent reinforcement learning to harmonize all agents' goals toward a unified reward, such as the F1 score of the final answer. Experiments conducted on various QA benchmarks demonstrate that MMOA-RAG effectively boost the overall performance of the pipeline and outperforms existing baselines. Furthermore, comprehensive ablation studies validate the contributions of individual components and demonstrate MMOA-RAG can be adapted to different RAG pipelines and benchmarks.
> 
> [TITLE2] ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation
> [TEXT2]
> ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation
> 
> Retrieval-Augmented Generation (RAG) augments Large Language Models (LLMs) with external knowledge to improve factuality. However, existing RAG systems frequently underutilize the retrieved documents, failing to extract and integrate the key clues needed to support faithful and interpretable reasoning, especially in cases where relevant evidence is implicit, scattered, or obscured by noise. To address this issue, we propose ClueAnchor, a novel framework for enhancing RAG via clue-anchored reasoning exploration and optimization. ClueAnchor extracts key clues from retrieved content and generates multiple reasoning paths based on different knowledge configurations, optimizing the model by selecting the most appropriate reasoning path for the given context through reward-based preference optimization. Experiments show that ClueAnchor significantly outperforms prior RAG baselines in the completeness and robustness of reasoning. Further analysis confirms its strong resilience to noisy or partially relevant retrieved content, as well as its capability to identify supporting evidence even in the absence of explicit clue supervision during inference. All codes are available at this https URL.

---

## 顾问答复

```json
[
  {"pair_id":"P2R2C0395","related":false,"connection":"无具体连接","reason":"仅共享CoT和LLM术语，方法与分析对象不同"},
  {"pair_id":"P2R2C0944","related":false,"connection":"无具体连接","reason":"仅同属VLM主题，分别做视觉数学与多语言综述"},
  {"pair_id":"P2R2C0997","related":false,"connection":"无具体连接","reason":"仅同属推荐系统，分别做LLM潜在推理与B2B数据集"},
  {"pair_id":"P2R2C0236","related":true,"connection":"均面向低资源机器翻译的数据不足问题；前者评估领域适应方法，后者提出LLM片段提示与枢轴提示，可对比。","reason":"同一低资源翻译任务下的不同方法路线"},
  {"pair_id":"P2R2C0011","related":false,"connection":"无具体连接","reason":"仅同属金融领域，分别做情感预测与资产配置"},
  {"pair_id":"P2R2C0905","related":false,"connection":"无具体连接","reason":"仅同属QA基准，语言范围和模态/表格任务不同"},
  {"pair_id":"P2R2C0688","related":true,"connection":"均分析CoT中间步骤的语义作用；前者视中间结果token为程序变量，后者建模步骤的潜在状态转移。","reason":"同一CoT内部机制的不同层级分析"},
  {"pair_id":"P2R2C0071","related":false,"connection":"无具体连接","reason":"仅同属VLM，分别做脑活动对齐与仇恨言论检测"},
  {"pair_id":"P2R2C0128","related":false,"connection":"无具体连接","reason":"仅同属RAG，分别做多跳评测与知识冲突策略"},
  {"pair_id":"P2R2C0579","related":false,"connection":"无具体连接","reason":"仅在金融情感分析上重叠，前者评估LLM一致性，后者为量子方法"},
  {"pair_id":"P2R2C0348","related":true,"connection":"均旨在提升LLM复杂推理的CoT能力；前者用RL训练长CoT，后者用自问提示分解查询，属不同机制。","reason":"同一CoT推理增强问题的互补机制"},
  {"pair_id":"P2R2C0752","related":false,"connection":"无具体连接","reason":"仅同属RAG，后者为综述，前者针对知识冲突问题"},
  {"pair_id":"P2R2C0494","related":true,"connection":"均关注按问题复杂度自适应压缩/切换CoT长度以平衡效率与准确率；前者提出token复杂度阈值，后者实现长短链自主切换。","reason":"同一推理效率与自适应长度问题"},
  {"pair_id":"P2R2C0514","related":false,"connection":"无具体连接","reason":"仅同属VLM，分别做跨模态实体链接与多语言综述"},
  {"pair_id":"P2R2C0304","related":true,"connection":"均针对RAG检索证据利用与推理优化；前者多智能体RL联合优化流水线，后者线索锚定并偏好优化推理路径。","reason":"同一RAG优化任务的不同方法"}
]
```
