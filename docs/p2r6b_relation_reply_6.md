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
> ===== P2R2C0183 =====
> [TITLE1] COOL: Efficient and Reliable Chain-Oriented Objective Logic with Neural Networks Feedback Control for Program Synthesis
> [TEXT1]
> COOL: Efficient and Reliable Chain-Oriented Objective Logic with Neural Networks Feedback Control for Program Synthesis
> 
> Program synthesis methods, whether formal or neural-based, lack fine-grained control and flexible modularity, which limits their adaptation to complex software development. These limitations stem from rigid Domain-Specific Language (DSL) frameworks and neural network incorrect predictions. To this end, we propose the Chain of Logic (CoL), which organizes the synthesis process into an activity flow and provides heuristic control to guide the process. Furthermore, by integrating neural networks with libraries and introducing a Neural Network Feedback Control (NNFC) mechanism, our approach modularizes synthesis and mitigates the impact of neural network mispredictions. Experiments on relational and symbolic synthesis tasks show that CoL significantly enhances the efficiency and reliability of DSL program synthesis across multiple metrics. Specifically, CoL improves accuracy by 70% while reducing tree operations by 91% and time by 95%. Additionally, NNFC further boosts accuracy by 6%, with a 64% reduction in tree operations under challenging conditions such as insufficient training data, increased difficulty, and multidomain synthesis. These improvements confirm COOL as a highly efficient and reliable program synthesis framework.
> 
> [TITLE2] Into the Continuum: Efficient Semi-Continuous Diffusion LLMs
> [TEXT2]
> Into the Continuum: Efficient Semi-Continuous Diffusion LLMs
> 
> Continuous diffusion language models refine partially resolved token representations across denoising steps, but learning this generation mechanism typically requires substantial training. We present Semi-Continuous Diffusion Language Model (SC-dLLM), the first low-data conversion of pretrained autoregressive (AR) LLMs to blockwise continuous-state generation. Joint endpoint reconstruction and interior denoising adapt the same predictor to MASK inputs, continuous states, and clean-token context. SC-dLLM starts each block from discrete masks, refines unresolved predictions through stochastic continuous states, and commits confident predictions to discrete tokens. This semi-continuous process lets unresolved positions retain and revise partial denoising states while completed tokens provide context for further generation. The 7B conversion uses approximately 1.1B additional training tokens, about 1/41 of ELF's OpenWebText training budget. Across seven benchmarks spanning code generation, mathematics, instruction following, and knowledge-intensive QA, our 1.5B and 7B models achieve overall scores of 46.8 and 63.89, outperforming their AR initializers, AR fine-tuning controls, Fast-dLLM v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\times and 1.14\times throughput, respectively. Code: this https URL & Model: this https URL
> 
> ===== P2R2C0185 =====
> [TITLE1] Reverse Question Answering: Can an LLM Write a Question so Hard (or Bad) that it Can't Answer?
> [TEXT1]
> Reverse Question Answering: Can an LLM Write a Question so Hard (or Bad) that it Can't Answer?
> 
> Question answering (QA), giving correct answers to questions, is a popular task, but we test reverse question answering (RQA): for an input answer, give a question with that answer. Past work tests QA and RQA separately, but we test them jointly, comparing their difficulty, aiding benchmark design, and checking reasoning consistency. We run 16 LLMs on QA and RQA with trivia questions/answers, revealing: 1) Versus QA, LLMs are much less accurate in RQA for numerical answers, but slightly more accurate in RQA for textual answers; 2) LLMs often answer their own invalid questions from RQA accurately in QA, so RQA errors are not from knowledge gaps alone; 3) RQA errors correlate with question difficulty and inversely correlate with answer frequencies in the Dolma corpus; and 4) LLMs struggle to provide valid multi-hop questions. By finding question and answer types that lead to RQA errors, we suggest improvements for LLM reasoning.
> 
> [TITLE2] Revisiting NLI: Towards Cost-Effective and Human-Aligned Metrics for Evaluating LLMs in Question Answering
> [TEXT2]
> Revisiting NLI: Towards Cost-Effective and Human-Aligned Metrics for Evaluating LLMs in Question Answering
> 
> Evaluating answers from state-of-the-art large language models (LLMs) is challenging: lexical metrics miss semantic nuances, whereas "LLM-as-Judge" scoring is computationally expensive. We re-evaluate a lightweight alternative -- off-the-shelf Natural Language Inference (NLI) scoring augmented by a simple lexical-match flag and find that this decades-old technique matches GPT-4o's accuracy (89.9%) on long-form QA, while requiring orders-of-magnitude fewer parameters. To test human alignment of these metrics rigorously, we introduce DIVER-QA, a new 3000-sample human-annotated benchmark spanning five QA datasets and five candidate LLMs. Our results highlight that inexpensive NLI-based evaluation remains competitive and offer DIVER-QA as an open resource for future metric research.
> 
> ===== P2R2C0187 =====
> [TITLE1] Representation Shattering in Transformers: A Synthetic Study with Knowledge Editing
> [TEXT1]
> Representation Shattering in Transformers: A Synthetic Study with Knowledge Editing
> 
> Knowledge Editing (KE) algorithms alter models' weights to perform targeted updates to incorrect, outdated, or otherwise unwanted factual associations. To better identify the possibilities and limitations of these approaches, recent work has shown that applying KE can adversely affect models' factual recall accuracy and diminish their general reasoning abilities. While these studies give broad insights into the potential harms of KE algorithms, e.g., via performance evaluations on benchmarks, we argue little is understood as to why such destructive failures occur. Is it possible KE methods distort representations of concepts beyond the targeted fact, hence hampering abilities at broad? If so, what is the extent of this distortion? Motivated by such questions, we define a novel synthetic task wherein a Transformer is trained from scratch to internalize a "structured" knowledge graph. The structure enforces relationships between entities of the graph, such that editing a factual association has "trickling effects" on other entities in the graph (e.g., altering X's parent is Y to Z affects who X's siblings' parent is). Through evaluations of edited models and analysis of extracted representations, we show that KE inadvertently affects representations of entities beyond the targeted one, distorting relevant structures that allow a model to infer unseen knowledge about an entity. We call this phenomenon representation shattering and demonstrate that it results in degradation of factual recall and reasoning performance more broadly. To corroborate our findings in a more naturalistic setup, we perform preliminary experiments with pre-trained Llama and Mamba models, reproducing the representation shattering effect therein as well. Overall, our work yields a precise mechanistic hypothesis to explain why KE has adverse effects on model abilities.
> 
> [TITLE2] A Systematic Evaluation of Knowledge Graph Embeddings for Gene-Disease Association Prediction
> [TEXT2]
> A Systematic Evaluation of Knowledge Graph Embeddings for Gene-Disease Association Prediction
> 
> Discovery gene-disease links is important in biology and medicine areas, enabling disease identification and drug repurposing. Machine learning approaches accelerate this process by leveraging biological knowledge represented in ontologies and the structure of knowledge graphs. Still, many existing works overlook ontologies explicitly representing diseases, missing causal and semantic relationships between them. The gene-disease association problem naturally frames itself as a link prediction task, where embedding algorithms directly predict associations by exploring the structure and properties of the knowledge graph. Some works frame it as a node-pair classification task, combining embedding algorithms with traditional machine learning algorithms. This strategy aligns with the logic of a machine learning pipeline. However, the use of negative examples and the lack of validated gene-disease associations to train embedding models may constrain its effectiveness. This work introduces a novel framework for comparing the performance of link prediction versus node-pair classification tasks, analyses the performance of state of the art gene-disease association approaches, and compares the different order-based formalizations of gene-disease association prediction. It also evaluates the impact of the semantic richness through a disease-specific ontology and additional links between ontologies. The framework involves five steps: data splitting, knowledge graph integration, embedding, modeling and prediction, and method evaluation. Results show that enriching the semantic representation of diseases slightly improves performance, while additional links generate a greater impact. Link prediction methods better explore the semantic richness encoded in knowledge graphs. Although node-pair classification methods identify all true positives, link prediction methods outperform overall.
> 
> ===== P2R2C0191 =====
> [TITLE1] LLMs are Biased Evaluators But Not Biased for Retrieval Augmented Generation
> [TEXT1]
> LLMs are Biased Evaluators But Not Biased for Retrieval Augmented Generation
> 
> Recent studies have demonstrated that large language models (LLMs) exhibit significant biases in evaluation tasks, particularly in preferentially rating and favoring self-generated content. However, the extent to which this bias manifests in fact-oriented tasks, especially within retrieval-augmented generation (RAG) frameworks, where keyword extraction and factual accuracy take precedence over stylistic elements, remains unclear. Our study addresses this knowledge gap by simulating two critical phases of the RAG framework. In the first phase, LLMs evaluated human-authored and model-generated passages, emulating the \textit{pointwise reranking phase}. The second phase involves conducting pairwise reading comprehension tests to simulate the \textit{generation phase}. Contrary to previous findings indicating a self-preference in rating tasks, our results reveal no significant self-preference effect in RAG frameworks. Instead, we observe that factual accuracy significantly influences LLMs' output, even in the absence of prior knowledge. These findings are consistent among three common QA datasets (NQ, MARCO, TriviaQA Datasets) and 5 widely adopted language models (GPT-3.5, GPT-4o-mini, Gemini, LLaMA3, and Mistral). Our research contributes to the ongoing discourse on LLM biases and their implications for RAG-based system, offering insights that may inform the development of more robust and unbiased LLM systems.
> 
> [TITLE2] Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation
> [TEXT2]
> Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation
> 
> Short answer assessment is a vital component of science education, allowing evaluation of students' complex three-dimensional understanding. Large language models (LLMs) that possess human-like ability in linguistic tasks are increasingly popular in assisting human graders to reduce their workload. However, LLMs' limitations in domain knowledge restrict their understanding in task-specific requirements and hinder their ability to achieve satisfactory performance. Retrieval-augmented generation (RAG) emerges as a promising solution by enabling LLMs to access relevant domain-specific knowledge during assessment. In this work, we propose an adaptive RAG framework for automated grading that dynamically retrieves and incorporates domain-specific knowledge based on the question and student answer context. Our approach combines semantic search and curated educational sources to retrieve valuable reference materials. Experimental results in a science education dataset demonstrate that our system achieves an improvement in grading accuracy compared to baseline LLM approaches. The findings suggest that RAG-enhanced grading systems can serve as reliable support with efficient performance gains.
> 
> ===== P2R2C0204 =====
> [TITLE1] MoCE: Adaptive Mixture of Contextualization Experts for Byte-based Neural Machine Translation
> [TEXT1]
> MoCE: Adaptive Mixture of Contextualization Experts for Byte-based Neural Machine Translation
> 
> Byte-based machine translation systems have shown significant potential in massively multilingual settings. Unicode encoding, which maps each character to specific byte(s), eliminates the emergence of unknown words, even in new languages. This avoids out-of-vocabulary risk in multilingual translation and enables broad language scalability. However, byte-level tokenization results in sequences that are hard to interpret due to limited semantic information per byte. Local contextualization has proven effective in assigning initial semantics to tokens, improving sentence comprehension. Nevertheless, variations in encoding rules across languages necessitate an adaptive approach for effective contextualization. To this end, we propose Mixture of Contextualization Experts (MoCE), adaptively selecting and mixing attention heads, which are treated as contextualization experts. This enhances the flexibility of contextualization scales and allows models to search for better contextualization combinations. Experiment results show that our method outperforms existing methods without extensive manual adjustment of hyper-parameters and surpasses subword-based models with fewer parameters in Ted-59 dataset. Our code is available at this https URL.
> 
> [TITLE2] Multilingual Contextualization of Large Language Models for Document-Level Machine Translation
> [TEXT2]
> Multilingual Contextualization of Large Language Models for Document-Level Machine Translation
> 
> Large language models (LLMs) have demonstrated strong performance in sentence-level machine translation, but scaling to document-level translation remains challenging, particularly in modeling long-range dependencies and discourse phenomena across sentences and paragraphs. In this work, we propose a method to improve LLM-based long-document translation through targeted fine-tuning on high-quality document-level data, which we curate and introduce as DocBlocks. Our approach supports multiple translation paradigms, including direct document-to-document and chunk-level translation, by integrating instructions both with and without surrounding context. This enables models to better capture cross-sentence dependencies while maintaining strong sentence-level translation performance. Experimental results show that incorporating multiple translation paradigms improves document-level translation quality and inference speed compared to prompting and agent-based methods.
> 
> ===== P2R2C0206 =====
> [TITLE1] Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> [TEXT1]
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
> [TITLE2] MLAN: Language-Based Instruction Tuning Preserves and Transfers Knowledge in Multimodal Language Models
> [TEXT2]
> MLAN: Language-Based Instruction Tuning Preserves and Transfers Knowledge in Multimodal Language Models
> 
> We present a novel visual instruction tuning strategy to improve the zero-shot task generalization of multimodal large language models by building a firm text-only knowledge base. Existing work lacks sufficient experimentation on the importance of each modality in the instruction tuning stage, often using a majority of vision-language data while keeping text-only data limited and fixing mixtures of modalities. By incorporating diverse text-only data in the visual instruction tuning stage, we vary vision-language data in various controlled experiments to investigate the importance of modality in visual instruction tuning. Our comprehensive evaluation shows that the text-heavy instruction tuning approach is able to perform on-par with traditional vision-heavy mixtures on both modalities across 12 general datasets while using as low as half the total training tokens. We find that simply increasing sufficiently diverse text-only data enables transfer of instruction following ability and domain knowledge across modalities while being more efficient than the vision-language approach.
> 
> ===== P2R2C0207 =====
> [TITLE1] Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> [TEXT1]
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
> [TITLE2] MSTS: A Multimodal Safety Test Suite for Vision-Language Models
> [TEXT2]
> MSTS: A Multimodal Safety Test Suite for Vision-Language Models
> 
> Vision-language models (VLMs), which process image and text inputs, are increasingly integrated into chat assistants and other consumer AI applications. Without proper safeguards, however, VLMs may give harmful advice (e.g. how to self-harm) or encourage unsafe behaviours (e.g. to consume drugs). Despite these clear hazards, little work so far has evaluated VLM safety and the novel risks created by multimodal inputs. To address this gap, we introduce MSTS, a Multimodal Safety Test Suite for VLMs. MSTS comprises 400 test prompts across 40 fine-grained hazard categories. Each test prompt consists of a text and an image that only in combination reveal their full unsafe meaning. With MSTS, we find clear safety issues in several open VLMs. We also find some VLMs to be safe by accident, meaning that they are safe because they fail to understand even simple test prompts. We translate MSTS into ten languages, showing non-English prompts to increase the rate of unsafe model responses. We also show models to be safer when tested with text only rather than multimodal prompts. Finally, we explore the automation of VLM safety assessments, finding even the best safety classifiers to be lacking.
> 
> ===== P2R2C0210 =====
> [TITLE1] Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> [TEXT1]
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
> [TITLE2] Integrating Chain-of-Thought for Multimodal Alignment: A Study on 3D Vision-Language Learning
> [TEXT2]
> Integrating Chain-of-Thought for Multimodal Alignment: A Study on 3D Vision-Language Learning
> 
> Chain-of-Thought (CoT) reasoning has proven effective in natural language tasks but remains underexplored in multimodal alignment. This study investigates its integration into 3D vision-language learning by embedding structured reasoning into alignment training. We introduce the 3D-CoT Benchmark, a dataset with hierarchical CoT annotations covering shape recognition, functional inference, and causal reasoning. Through controlled experiments, we compare CoT-structured and standard textual annotations across large reasoning models (LRMs) and large language models (LLMs). Our evaluation employs a dual-layer framework assessing both intermediate reasoning and final inference quality. Extensive experiments demonstrate that CoT significantly improves 3D semantic grounding, with LRMs leveraging CoT more effectively than LLMs. Furthermore, we highlight that annotation structure influences performance-explicit reasoning markers aid LLMs, while unmarked CoT better aligns with LRM inference patterns. Our analyses suggest that CoT is crucial for enhancing multimodal reasoning, with implications beyond 3D tasks. The dataset will be publicly available at this https URL
> 
> ===== P2R2C0211 =====
> [TITLE1] Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> [TEXT1]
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
> [TITLE2] VisualSimpleQA: A Benchmark for Decoupled Evaluation of Large Vision-Language Models in Fact-Seeking Question Answering
> [TEXT2]
> VisualSimpleQA: A Benchmark for Decoupled Evaluation of Large Vision-Language Models in Fact-Seeking Question Answering
> 
> Large vision-language models (LVLMs) have demonstrated remarkable achievements, yet the generation of non-factual responses remains prevalent in fact-seeking question answering (QA). Current multimodal fact-seeking benchmarks primarily focus on comparing model outputs to ground truth answers, providing limited insights into the performance of modality-specific modules. To bridge this gap, we introduce VisualSimpleQA, a multimodal fact-seeking benchmark with two key features. First, it enables streamlined and decoupled evaluation of LVLMs in visual and linguistic modalities. Second, it incorporates well-defined difficulty criteria to guide human annotation and facilitates the extraction of a challenging subset, VisualSimpleQA-hard. Experiments on 15 LVLMs show that even state-of-the-art models such as GPT-4o achieve merely 60%+ correctness in multimodal fact-seeking QA on VisualSimpleQA and 30%+ on VisualSimpleQA-hard. Furthermore, the decoupled evaluation across these models highlights substantial opportunities for improvement in both visual and linguistic modules. The dataset is available at this https URL.
> 
> ===== P2R2C0213 =====
> [TITLE1] Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> [TEXT1]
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
> [TITLE2] OmniV-Med: Scaling Medical Vision-Language Model for Universal Visual Understanding
> [TEXT2]
> OmniV-Med: Scaling Medical Vision-Language Model for Universal Visual Understanding
> 
> The practical deployment of medical vision-language models (Med-VLMs) necessitates seamless integration of textual data with diverse visual modalities, including 2D/3D images and videos, yet existing models typically employ separate encoders for different modalities. To address this limitation, we present OmniV-Med, a unified framework for multimodal medical understanding. Our technical contributions are threefold: First, we construct OmniV-Med-Instruct, a comprehensive multimodal medical dataset containing 252K instructional samples spanning 14 medical image modalities and 11 clinical tasks. Second, we devise a rotary position-adaptive encoder that processes multi-resolution 2D/3D images and videos within a unified architecture, diverging from conventional modality-specific encoders. Third, we introduce a medical-aware token pruning mechanism that exploits spatial-temporal redundancy in volumetric data (e.g., consecutive CT slices) and medical videos, effectively reducing 60\% of visual tokens without performance degradation. Empirical evaluations demonstrate that OmniV-Med-7B achieves state-of-the-art performance on 7 benchmarks spanning 2D/3D medical imaging and video understanding tasks. Notably, our lightweight variant (OmniV-Med-1.5B) attains comparable performance while requiring only 8 RTX3090 GPUs for training and supporting efficient long-video inference. Data, code and model will be released.
> 
> ===== P2R2C0214 =====
> [TITLE1] Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> [TEXT1]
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
> [TITLE2] MSA at ImageCLEF 2025 Multimodal Reasoning: Multilingual Multimodal Reasoning With Ensemble Vision Language Models
> [TEXT2]
> MSA at ImageCLEF 2025 Multimodal Reasoning: Multilingual Multimodal Reasoning With Ensemble Vision Language Models
> 
> We present a robust ensemble-based system for multilingual multimodal reasoning, designed for the ImageCLEF 2025 EXAMS V challenge. Our approach integrates Gemini 2.5 Flash for visual description, Gemini 1.5 Pro for caption refinement and consistency checks, and Gemini 2.5 Pro as a reasoner which handles final answer selection, all coordinated through carefully engineered few-shot and zero-shot prompts. We conducted an extensive ablation study, training several large language models (Gemini 2.5 Flash, Phi 4, Gemma 3, Mistral) on an English dataset and its multilingual augmented version. Additionally, we evaluated Gemini 2.5 Flash in a zero-shot setting for comparison and found it to substantially outperform the trained models. Prompt design also proved critical: enforcing concise, language-normalized formats and prohibiting explanatory text boosted model accuracy on the English validation set from 55.9% to 61.7%. On the official leaderboard, our system (Team MSA) achieved first place overall in the multilingual track with 81.4% accuracy, and led 11 out of 13 individual language tracks, with top results such as 95.07% for Croatian and 92.12% for Italian. These findings highlight that lightweight OCR-VLM ensembles, when paired with precise prompt strategies and cross-lingual augmentation, can outperform heavier end-to-end models in high-stakes, multilingual educational settings.
> 
> ===== P2R2C0215 =====
> [TITLE1] Multi3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision-Language Models
> [TEXT1]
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
> [TITLE2] Can Vision-Language Models Solve Visual Math Equations?
> [TEXT2]
> Can Vision-Language Models Solve Visual Math Equations?
> 
> Despite strong performance in visual understanding and language-based reasoning, Vision-Language Models (VLMs) struggle with tasks requiring integrated perception and symbolic computation. We study this limitation through visual equation solving, where mathematical equations are embedded in images, variables are represented by object icons, and coefficients must be inferred by counting. While VLMs perform well on textual equations, they fail on visually grounded counterparts. To understand this gap, we decompose the task into coefficient counting and variable recognition, and find that counting is the primary bottleneck, even when recognition is accurate. We also observe that composing recognition and reasoning introduces additional errors, highlighting challenges in multi-step visual reasoning. Finally, as equation complexity increases, symbolic reasoning itself becomes a limiting factor. These findings reveal key weaknesses in current VLMs and point toward future improvements in visually grounded mathematical reasoning.
> 
> ===== P2R2C0227 =====
> [TITLE1] Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment
> [TEXT1]
> Can ChatGPT Overcome Behavioral Biases in the Financial Sector? Classify-and-Rethink: Multi-Step Zero-Shot Reasoning in the Gold Investment
> 
> Large Language Models (LLMs) have achieved remarkable success recently, displaying exceptional capabilities in creating understandable and organized text. These LLMs have been utilized in diverse fields, such as clinical research, where domain-specific models like Med-Palm have achieved human-level performance. Recently, researchers have employed advanced prompt engineering to enhance the general reasoning ability of LLMs. Despite the remarkable success of zero-shot Chain-of-Thoughts (CoT) in solving general reasoning tasks, the potential of these methods still remains paid limited attention in the financial reasoning this http URL address this issue, we explore multiple prompt strategies and incorporated semantic news information to improve LLMs' performance on financial reasoning this http URL the best of our knowledge, we are the first to explore this important issue by applying ChatGPT to the gold this http URL this work, our aim is to investigate the financial reasoning capabilities of LLMs and their capacity to generate logical and persuasive investment opinions. We will use ChatGPT, one of the most powerful LLMs recently, and prompt engineering to achieve this goal. Our research will focus on understanding the ability of LLMs in sophisticated analysis and reasoning within the context of investment decision-making. Our study finds that ChatGPT with CoT prompt can provide more explainable predictions and overcome behavioral biases, which is crucial in finance-related tasks and can achieve higher investment returns.
> 
> [TITLE2] Bridging Language Models and Financial Analysis
> [TEXT2]
> Bridging Language Models and Financial Analysis
> 
> The rapid advancements in Large Language Models (LLMs) have unlocked transformative possibilities in natural language processing, particularly within the financial sector. Financial data is often embedded in intricate relationships across textual content, numerical tables, and visual charts, posing challenges that traditional methods struggle to address effectively. However, the emergence of LLMs offers new pathways for processing and analyzing this multifaceted data with increased efficiency and insight. Despite the fast pace of innovation in LLM research, there remains a significant gap in their practical adoption within the finance industry, where cautious integration and long-term validation are prioritized. This disparity has led to a slower implementation of emerging LLM techniques, despite their immense potential in financial applications. As a result, many of the latest advancements in LLM technology remain underexplored or not fully utilized in this domain. This survey seeks to bridge this gap by providing a comprehensive overview of recent developments in LLM research and examining their applicability to the financial sector. Building on previous survey literature, we highlight several novel LLM methodologies, exploring their distinctive capabilities and their potential relevance to financial data analysis. By synthesizing insights from a broad range of studies, this paper aims to serve as a valuable resource for researchers and practitioners, offering direction on promising research avenues and outlining future opportunities for advancing LLM applications in finance.
> 
> ===== P2R2C0232 =====
> [TITLE1] Don't Command, Cultivate: An Exploratory Study of System-2 Alignment
> [TEXT1]
> Don't Command, Cultivate: An Exploratory Study of System-2 Alignment
> 
> The o1 system card identifies the o1 models as the most robust within OpenAI, with their defining characteristic being the progression from rapid, intuitive thinking to slower, more deliberate reasoning. This observation motivated us to investigate the influence of System-2 thinking patterns on model safety. In our preliminary research, we conducted safety evaluations of the o1 model, including complex jailbreak attack scenarios using adversarial natural language prompts and mathematical encoding prompts. Our findings indicate that the o1 model demonstrates relatively improved safety performance; however, it still exhibits vulnerabilities, particularly against jailbreak attacks employing mathematical encoding. Through detailed case analysis, we identified specific patterns in the o1 model's responses. We also explored the alignment of System-2 safety in open-source models using prompt engineering and supervised fine-tuning techniques. Experimental results show that some simple methods to encourage the model to carefully scrutinize user requests are beneficial for model safety. Additionally, we proposed a implementation plan for process supervision to enhance safety alignment. The implementation details and experimental results will be provided in future versions.
> 
> [TITLE2] Towards Alignment-Centric Paradigm: A Survey of Instruction Tuning in Large Language Models
> [TEXT2]
> Towards Alignment-Centric Paradigm: A Survey of Instruction Tuning in Large Language Models
> 
> Instruction tuning is a pivotal technique for aligning large language models (LLMs) with human intentions, safety constraints, and domain-specific requirements. This survey provides a comprehensive overview of the full pipeline, encompassing (i) data collection methodologies, (ii) full-parameter and parameter-efficient fine-tuning strategies, and (iii) evaluation protocols. We categorized data construction into three major paradigms: expert annotation, distillation from larger models, and self-improvement mechanisms, each offering distinct trade-offs between quality, scalability, and resource cost. Fine-tuning techniques range from conventional supervised training to lightweight approaches, such as low-rank adaptation (LoRA) and prefix tuning, with a focus on computational efficiency and model reusability. We further examine the challenges of evaluating faithfulness, utility, and safety across multilingual and multimodal scenarios, highlighting the emergence of domain-specific benchmarks in healthcare, legal, and financial applications. Finally, we discuss promising directions for automated data generation, adaptive optimization, and robust evaluation frameworks, arguing that a closer integration of data, algorithms, and human feedback is essential for advancing instruction-tuned LLMs. This survey aims to serve as a practical reference for researchers and practitioners seeking to design LLMs that are both effective and reliably aligned with human intentions.
> 
> ===== P2R2C0233 =====
> [TITLE1] Don't Command, Cultivate: An Exploratory Study of System-2 Alignment
> [TEXT1]
> Don't Command, Cultivate: An Exploratory Study of System-2 Alignment
> 
> The o1 system card identifies the o1 models as the most robust within OpenAI, with their defining characteristic being the progression from rapid, intuitive thinking to slower, more deliberate reasoning. This observation motivated us to investigate the influence of System-2 thinking patterns on model safety. In our preliminary research, we conducted safety evaluations of the o1 model, including complex jailbreak attack scenarios using adversarial natural language prompts and mathematical encoding prompts. Our findings indicate that the o1 model demonstrates relatively improved safety performance; however, it still exhibits vulnerabilities, particularly against jailbreak attacks employing mathematical encoding. Through detailed case analysis, we identified specific patterns in the o1 model's responses. We also explored the alignment of System-2 safety in open-source models using prompt engineering and supervised fine-tuning techniques. Experimental results show that some simple methods to encourage the model to carefully scrutinize user requests are beneficial for model safety. Additionally, we proposed a implementation plan for process supervision to enhance safety alignment. The implementation details and experimental results will be provided in future versions.
> 
> [TITLE2] Improving Alignment Between Human and Machine Codes: An Empirical Assessment of Prompt Engineering for Construct Identification in Psychology
> [TEXT2]
> Improving Alignment Between Human and Machine Codes: An Empirical Assessment of Prompt Engineering for Construct Identification in Psychology
> 
> Due to their architecture and vast pre-training data, large language models (LLMs) demonstrate strong text classification performance. However, LLM output - here, the category assigned to a text - depends heavily on the wording of the prompt. While literature on prompt engineering is expanding, few studies focus on classification tasks, and even fewer address domains like psychology, where constructs have precise, theory-driven definitions that may not be well represented in pre-training data. We present an empirical framework for optimizing LLM performance for identifying constructs in texts via prompt engineering. We experimentally evaluate five prompting strategies --codebook-guided empirical prompt selection, automatic prompt engineering, persona prompting, chain-of-thought reasoning, and explanatory prompting - with zero-shot and few-shot classification. We find that persona, chain-of-thought, and explanations do not fully address performance loss accompanying a badly worded prompt. Instead, the most influential features of a prompt are the construct definition, task framing, and, to a lesser extent, the examples provided. Across three constructs and two models, the classifications most aligned with expert judgments resulted from a few-shot prompt combining codebook-guided empirical prompt selection with automatic prompt engineering. Based on our findings, we recommend that researchers generate and evaluate as many prompt variants as feasible, whether human-crafted, automatically generated, or ideally both, and select prompts and examples based on empirical performance in a training dataset, validating the final approach in a holdout set. This procedure offers a practical, systematic, and theory-driven method for optimizing LLM prompts in settings where alignment with expert judgment is critical.

---

## 顾问答复

```json
[
  {"pair_id":"P2R2C0183","related":false,"connection":"无具体连接","reason":"仅同属代码/程序生成，方法与任务目标不同"},
  {"pair_id":"P2R2C0185","related":false,"connection":"无具体连接","reason":"仅泛泛涉及QA评测，具体研究对象与方法不同"},
  {"pair_id":"P2R2C0187","related":false,"connection":"无具体连接","reason":"仅共享知识图谱术语，任务与机制无实质关联"},
  {"pair_id":"P2R2C0191","related":false,"connection":"无具体连接","reason":"均涉及RAG但一为偏差诊断一为短答案评分，对象不同"},
  {"pair_id":"P2R2C0204","related":false,"connection":"无具体连接","reason":"仅同属机器翻译与上下文建模，粒度与机制不同"},
  {"pair_id":"P2R2C0206","related":false,"connection":"无具体连接","reason":"仅同属视觉语言模型，任务与训练机制无具体连接"},
  {"pair_id":"P2R2C0207","related":true,"connection":"两文均评估视觉语言模型对多语言多模态有害内容的识别/安全性，可结合文化标注偏差与非英语测试风险。","reason":"同为VLM多语言多模态安全评测，文化偏差与危险内容测试互补"},
  {"pair_id":"P2R2C0210","related":false,"connection":"无具体连接","reason":"仅共享VLM与多模态标注，任务完全不同"},
  {"pair_id":"P2R2C0211","related":false,"connection":"无具体连接","reason":"均为VLM评测但一为仇恨言论一为事实问答，无具体连接"},
  {"pair_id":"P2R2C0213","related":false,"connection":"无具体连接","reason":"仅同属视觉语言模型，应用领域与问题不同"},
  {"pair_id":"P2R2C0214","related":false,"connection":"无具体连接","reason":"仅同属多语言多模态VLM评测，具体任务不同"},
  {"pair_id":"P2R2C0215","related":false,"connection":"无具体连接","reason":"均为VLM评测但一为仇恨言论一为视觉数学，无具体连接"},
  {"pair_id":"P2R2C0227","related":false,"connection":"无具体连接","reason":"仅泛泛同属金融LLM，一是具体投资研究一是综述"},
  {"pair_id":"P2R2C0232","related":false,"connection":"无具体连接","reason":"仅同属对齐安全，一为具体System-2研究一是宽泛综述"},
  {"pair_id":"P2R2C0233","related":false,"connection":"无具体连接","reason":"仅共享提示工程，安全对齐与心理学分类任务不同"}
]
```
