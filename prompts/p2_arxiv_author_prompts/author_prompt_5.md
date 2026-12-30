你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。

规则：
1) 只依据给出的文本，不引入外部知识。
2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
{"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}


下面是本批源文本：

===== AR057 =====
[文本1]
Finding Flawed Fictions: Evaluating Complex Reasoning in Language Models via Plot Hole Detection
[文本2]
Large Language Models (LLMs) have achieved remarkable success recently, displaying exceptional capabilities in creating understandable and organized text. These LLMs have been utilized in diverse fields, such as clinical research, where domain-specific models like Med-Palm have achieved human-level performance. Recently, researchers have employed advanced prompt engineering to enhance the general reasoning ability of LLMs. Despite the remarkable success of zero-shot Chain-of-Thoughts (CoT) in so

===== AR058 =====
[文本1]
What Builds Effective In-Context Examples for Code Generation?
[文本2]
ce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning to produce stock time-series forecasts that are both accurate and interpretable. To reason over time-series, we convert stock price data into textual annotations and optimize the reasoning trace using an inverse Mean Squared Error (MSE) reward objective. To produce time-series outputs from textual reasoning, we condition the outputs of a time-series backbone model on the reasoning-based attributes. Exp

===== AR059 =====
[文本1]
are transition framework that abstracts CoT trajectories into structured latent dynamics. Specifically, to capture the evolving semantics of CoT reasoning, each reasoning step is represented via spectral analysis of token-level embeddings and clustered into semantically coherent latent states. To characterize the global structure of reasoning, we model their progression as a Markov chain, yielding a structured and interpretable view of the reasoning process. This abstraction supports a range of
[文本2]
Understanding representation transfer in multilingual neural machine translation (MNMT) can reveal the reason for the zero-shot translation deficiency. In this work, we systematically analyze the representational issue of MNMT models. We first introduce the identity pair, translating a sentence to itself, to address the lack of the base measure in multilingual investigations, as the identity pair can reflect the representation of a language within the model. Then, we demonstrate that the encoder

===== AR060 =====
[文本1]
ograms that would otherwise receive identical training signals. The resulting signal can be directly incorporated into existing optimization paradigms without changing their underlying objectives. Extensive experiments on multiple executable table reasoning datasets demonstrate consistent improvements in answer accuracy and support the empirical value of execution provenance as supervision beyond answer correctness.
[文本2]
antized LlaMA-3 models fine-tuned with low-rank adaptation (LoRA), enabling efficient training and inference on modest hardware. We evaluate GLoSS on three real-world Amazon review datasets: Beauty, Toys, and Sports, and find that it achieves state-of-the-art performance. Compared to traditional ID-based baselines, GLoSS improves Recall@5 by 33.3%, 52.8%, and 15.2%, and NDCG@5 by 30.0%, 42.6%, and 16.1%, respectively. It also outperforms LLM-based recommenders such as P5, GPT4Rec, LlamaRec and E

===== AR061 =====
[文本1]
XIFBench: Evaluating Large Language Models on Multilingual Instruction Following
[文本2]
Short answer assessment is a vital component of science education, allowing evaluation of students' complex three-dimensional understanding. Large language models (LLMs) that possess human-like ability in linguistic tasks are increasingly popular in assisting human graders to reduce their workload. However, LLMs' limitations in domain knowledge restrict their understanding in task-specific requirements and hinder their ability to achieve satisfactory performance. Retrieval-augmented generation (

===== AR062 =====
[文本1]
Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation
[文本2]
significant waste of computational resources. To systematically investigate this issue, we introduce Think-Bench, a benchmark designed to evaluate the reasoning efficiency of LRMs. We also propose novel efficiency metrics and conduct a comprehensive evaluation of various LRMs across multiple dimensions, including the reasoning process, outcome quality, and chain-of-thought (CoT) characteristics. Our analysis reveals that most LRMs exhibit overthinking in handling easy questions, generating unne

===== AR063 =====
[文本1]
ALEE: Any-Language Evaluation of Embeddings via English-Centric Minimal Pairs
[文本2]
Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models

===== AR064 =====
[文本1]
Pyserini. We discover that this difference is due to BRIGHT's implementation of BM25, which applies BM25 on the query rather than using the standard bag-of-words approach, as in Anserini, to construct query vectors. This difference has become increasingly relevant due to the rise of longer queries, with BRIGHT's lengthy reasoning-intensive queries being a prime example, and further accentuated by the increasing usage of retrieval-augmented generation, where LLM prompts can grow to be much longer
[文本2]
Bi-level Contrastive Learning for Knowledge-Enhanced Molecule Representations

===== AR065 =====
[文本1]
Controlling Summarization Length Through EOS Token Weighting
[文本2]
Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply

===== AR066 =====
[文本1]
olute improvement over GPT-4o in theorem proving and a 15.0% improvement over RL-based methods on the MATH benchmark in arithmetic tasks. These results show the enhanced mathematical comprehension ability of our model, enabling zero-shot generalization across tasks.
[文本2]
he different order-based formalizations of gene-disease association prediction. It also evaluates the impact of the semantic richness through a disease-specific ontology and additional links between ontologies. The framework involves five steps: data splitting, knowledge graph integration, embedding, modeling and prediction, and method evaluation. Results show that enriching the semantic representation of diseases slightly improves performance, while additional links generate a greater impact. L

===== AR067 =====
[文本1]
GReF: A Unified Generative Framework for Efficient Reranking via Ordered Multi-token Prediction
[文本2]
Many knowledge graphs contain a substantial number of spatial entities, such as cities, buildings, and natural landmarks. For many of these entities, exact geometries are stored within the knowledge graphs. However, most existing approaches for learning entity representations do not take these geometries into account. In this paper, we introduce a variant of RDF2Vec that incorporates geometric information to learn location-aware embeddings of entities. Our approach expands different nodes by flo

===== AR068 =====
[文本1]
ue designed to improve reasoning through a self-interrogation paradigm. Building upon CoT frameworks, SQuARE prompts models to generate and resolve multiple auxiliary questions before tackling the main query, promoting a more thorough exploration of various aspects of a topic. Our expansive evaluations, conducted with Llama 3 and GPT-4o models across multiple question-answering datasets, demonstrate that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond met
[文本2]
Question answering over mixed sources, like text and tables, has been advanced by verbalizing all contents and encoding it with a language model. A prominent case of such heterogeneous data is personal information: user devices log vast amounts of data every day, such as calendar entries, workout statistics, shopping records, streaming history, and more. Information needs range from simple look-ups to queries of analytical nature. The challenge is to provide humans with convenient access with sm

===== AR069 =====
[文本1]
lds higher profitability than the former. This study provides valuable insights into the transformative potential of generative AI in financial services.
[文本2]
CoRECT: A Framework for Evaluating Embedding Compression Techniques at Scale

===== AR070 =====
[文本1]
attribution-rich answers from over 150 submissions this year, the TREC 2025 RAG Track aims to foster innovation in creating trustworthy, context-aware systems for retrieval augmented generation.
[文本2]
, 91.91-93.80% of targets are blocked across three H&M windows with fixed catalogs and pre-return popularity counts. We then study 19,444 held-out September shoppers using completed-window statistics. Of 1,040 reachable targets missed with equal weights on all three signals, 203 enter the top ten under at least one of four alternatives. A single setting chosen on earlier windows yields fewer hits than equal fusion. Updating item representations raises Hit@10 by 0.737 percentage points for kNN-po
