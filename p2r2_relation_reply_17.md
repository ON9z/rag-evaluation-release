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
> ===== P2R2C0908 =====
> [TITLE1] GPT-4.1 Sets the Standard in Automated Experiment Design Using Novel Python Libraries
> [TEXT1]
> GPT-4.1 Sets the Standard in Automated Experiment Design Using Novel Python Libraries
> 
> Large Language Models (LLMs) have advanced rapidly as tools for automating code generation in scientific research, yet their ability to interpret and use unfamiliar Python APIs for complex computational experiments remains poorly characterized. This study systematically benchmarks a selection of state-of-the-art LLMs in generating functional Python code for two increasingly challenging scenarios: conversational data analysis with the \textit{ParShift} library, and synthetic data generation and clustering using \textit{pyclugen} and \textit{scikit-learn}. Both experiments use structured, zero-shot prompts specifying detailed requirements but omitting in-context examples. Model outputs are evaluated quantitatively for functional correctness and prompt compliance over multiple runs, and qualitatively by analyzing the errors produced when code execution fails. Results show that only a small subset of models consistently generate correct, executable code. GPT-4.1 achieved a 100\% success rate across all runs in both experimental tasks, whereas most other models succeeded in fewer than half of the runs, with only Grok-3 and Mistral-Large approaching comparable performance. In addition to benchmarking LLM performance, this approach helps identify shortcomings in third-party libraries, such as unclear documentation or obscure implementation bugs. Overall, these findings highlight current limitations of LLMs for end-to-end scientific automation and emphasize the need for careful prompt design, comprehensive library documentation, and continued advances in language model capabilities.
> 
> [TITLE2] From Code Foundation Models to Agents and Applications: A Comprehensive Survey and Practical Guide to Code Intelligence
> [TEXT2]
> From Code Foundation Models to Agents and Applications: A Comprehensive Survey and Practical Guide to Code Intelligence
> 
> Large language models (LLMs) have fundamentally transformed automated software development by enabling direct translation of natural language descriptions into functional code, driving commercial adoption through tools like Github Copilot (Microsoft), Cursor (Anysphere), Trae (ByteDance), and Claude Code (Anthropic). While the field has evolved dramatically from rule-based systems to Transformer-based architectures, achieving performance improvements from single-digit to over 95\% success rates on benchmarks like HumanEval. In this work, we provide a comprehensive synthesis and practical guide (a series of analytic and probing experiments) about code LLMs, systematically examining the complete model life cycle from data curation to post-training through advanced prompting paradigms, code pre-training, supervised fine-tuning, reinforcement learning, and autonomous coding agents. We analyze the code capability of the general LLMs (GPT-4, Claude, LLaMA) and code-specialized LLMs (StarCoder, Code LLaMA, DeepSeek-Coder, and QwenCoder), critically examining the techniques, design decisions, and trade-offs. Further, we articulate the research-practice gap between academic research (e.g., benchmarks and tasks) and real-world deployment (e.g., software-related code tasks), including code correctness, security, contextual awareness of large codebases, and integration with development workflows, and map promising research directions to practical needs. Last, we conduct a series of experiments to provide a comprehensive analysis of code pre-training, supervised fine-tuning, and reinforcement learning, covering scaling law, framework selection, hyperparameter sensitivity, model architectures, and dataset comparisons.
> 
> ===== P2R2C0877 =====
> [TITLE1] A Comparative Approach to Assessing Linguistic Creativity of Large Language Models and Humans
> [TEXT1]
> A Comparative Approach to Assessing Linguistic Creativity of Large Language Models and Humans
> 
> The following paper introduces a general linguistic creativity test for humans and Large Language Models (LLMs). The test consists of various tasks aimed at assessing their ability to generate new original words and phrases based on word formation processes (derivation and compounding) and on metaphorical language use. We administered the test to 24 humans and to an equal number of LLMs, and we automatically evaluated their answers using OCSAI tool for three criteria: Originality, Elaboration, and Flexibility. The results show that LLMs not only outperformed humans in all the assessed criteria, but did better in six out of the eight test tasks. We then computed the uniqueness of the individual answers, which showed some minor differences between humans and LLMs. Finally, we performed a short manual analysis of the dataset, which revealed that humans are more inclined towards E(extending)-creativity, while LLMs favor F(ixed)-creativity.
> 
> [TITLE2] LexInstructEval: Lexical Instruction Following Evaluation for Large Language Models
> [TEXT2]
> LexInstructEval: Lexical Instruction Following Evaluation for Large Language Models
> 
> The ability of Large Language Models (LLMs) to precisely follow complex and fine-grained lexical instructions is a cornerstone of their utility and controllability. However, evaluating this capability remains a significant challenge. Current methods either rely on subjective and costly human evaluation or on automated LLM-as-a-judge systems, which suffer from inherent biases and unreliability. Existing programmatic benchmarks, while objective, often lack the expressiveness to test intricate, compositional constraints at a granular level. To address these limitations, we introduce LexInstructEval, a new benchmark and evaluation framework for fine-grained lexical instruction following. Our framework is built upon a formal, rule-based grammar that deconstructs complex instructions into a canonical <Procedure, Relation, Value> triplet. This grammar enables the systematic generation of a diverse dataset through a multi-stage, human-in-the-loop pipeline and facilitates objective verification via a transparent, programmatic engine. We release our dataset and open-source evaluation tools to facilitate further research into the controllability and reliability of LLMs.
> 
> ===== P2R2C0306 =====
> [TITLE1] Improving Retrieval-Augmented Generation through Multi-Agent Reinforcement Learning
> [TEXT1]
> Improving Retrieval-Augmented Generation through Multi-Agent Reinforcement Learning
> 
> Retrieval-augmented generation (RAG) is widely utilized to incorporate external knowledge into large language models, thereby enhancing factuality and reducing hallucinations in question-answering (QA) tasks. A standard RAG pipeline consists of several components, such as query rewriting, document retrieval, document filtering, and answer generation. However, these components are typically optimized separately through supervised fine-tuning, which can lead to misalignments between the objectives of individual components and the overarching aim of generating accurate answers. Although recent efforts have explored using reinforcement learning (RL) to optimize specific RAG components, these approaches often focus on simple pipelines with only two components or do not adequately address the complex interdependencies and collaborative interactions among the modules. To overcome these limitations, we propose treating the complex RAG pipeline with multiple components as a multi-agent cooperative task, in which each component can be regarded as an RL agent. Specifically, we present MMOA-RAG, Multi-Module joint Optimization Algorithm for RAG, which employs multi-agent reinforcement learning to harmonize all agents' goals toward a unified reward, such as the F1 score of the final answer. Experiments conducted on various QA benchmarks demonstrate that MMOA-RAG effectively boost the overall performance of the pipeline and outperforms existing baselines. Furthermore, comprehensive ablation studies validate the contributions of individual components and demonstrate MMOA-RAG can be adapted to different RAG pipelines and benchmarks.
> 
> [TITLE2] KinyaColBERT: A Lexically Grounded Retrieval Model for Low-Resource Retrieval-Augmented Generation
> [TEXT2]
> KinyaColBERT: A Lexically Grounded Retrieval Model for Low-Resource Retrieval-Augmented Generation
> 
> The recent mainstream adoption of large language model (LLM) technology is enabling novel applications in the form of chatbots and virtual assistants across many domains. With the aim of grounding LLMs in trusted domains and avoiding the problem of hallucinations, retrieval-augmented generation (RAG) has emerged as a viable solution. In order to deploy sustainable RAG systems in low-resource settings, achieving high retrieval accuracy is not only a usability requirement but also a cost-saving strategy. Through empirical evaluations on a Kinyarwanda-language dataset, we find that the most limiting factors in achieving high retrieval accuracy are limited language coverage and inadequate sub-word tokenization in pre-trained language models. We propose a new retriever model, KinyaColBERT, which integrates two key concepts: late word-level interactions between queries and documents, and a morphology-based tokenization coupled with two-tier transformer encoding. This methodology results in lexically grounded contextual embeddings that are both fine-grained and self-contained. Our evaluation results indicate that KinyaColBERT outperforms strong baselines and leading commercial text embedding APIs on a Kinyarwanda agricultural retrieval benchmark. By adopting this retrieval strategy, we believe that practitioners in other low-resource settings can not only achieve reliable RAG systems but also deploy solutions that are more cost-effective.
> 
> ===== P2R2C0478 =====
> [TITLE1] Evaluating LLMs and Pre-trained Models for Text Summarization Across Diverse Datasets
> [TEXT1]
> Evaluating LLMs and Pre-trained Models for Text Summarization Across Diverse Datasets
> 
> Text summarization plays a crucial role in natural language processing by condensing large volumes of text into concise and coherent summaries. As digital content continues to grow rapidly and the demand for effective information retrieval increases, text summarization has become a focal point of research in recent years. This study offers a thorough evaluation of four leading pre-trained and open-source large language models: BART, FLAN-T5, LLaMA-3-8B, and Gemma-7B, across five diverse datasets CNN/DM, Gigaword, News Summary, XSum, and BBC News. The evaluation employs widely recognized automatic metrics, including ROUGE-1, ROUGE-2, ROUGE-L, BERTScore, and METEOR, to assess the models' capabilities in generating coherent and informative summaries. The results reveal the comparative strengths and limitations of these models in processing various text types.
> 
> [TITLE2] QA-prompting: Improving Summarization with Large Language Models using Question-Answering
> [TEXT2]
> QA-prompting: Improving Summarization with Large Language Models using Question-Answering
> 
> Language Models (LMs) have revolutionized natural language processing, enabling high-quality text generation through prompting and in-context learning. However, models often struggle with long-context summarization due to positional biases, leading to suboptimal extraction of critical information. There are techniques to improve this with fine-tuning, pipelining, or using complex techniques, which have their own challenges. To solve these challenges, we propose QA-prompting - a simple prompting method for summarization that utilizes question-answering as an intermediate step prior to summary generation. Our method extracts key information and enriches the context of text to mitigate positional biases and improve summarization in a single LM call per task without requiring fine-tuning or pipelining. Experiments on multiple datasets belonging to different domains using ten state-of-the-art pre-trained models demonstrate that QA-prompting outperforms baseline and other state-of-the-art methods, achieving up to 29% improvement in ROUGE scores. This provides an effective and scalable solution for summarization and highlights the importance of domain-specific question selection for optimal performance.
> 
> ===== P2R2C0252 =====
> [TITLE1] Discriminative Representation learning via Attention-Enhanced Contrastive Learning for Short Text Clustering
> [TEXT1]
> Discriminative Representation learning via Attention-Enhanced Contrastive Learning for Short Text Clustering
> 
> Contrastive learning has gained significant attention in short text clustering, yet it has an inherent drawback of mistakenly identifying samples from the same category as negatives and then separating them in the feature space (false negative separation), which hinders the generation of superior representations. To generate more discriminative representations for efficient clustering, we propose a novel short text clustering method, called Discriminative Representation learning via \textbf{A}ttention-\textbf{E}nhanced \textbf{C}ontrastive \textbf{L}earning for Short Text Clustering (\textbf{AECL}). The \textbf{AECL} consists of two modules which are the pseudo-label generation module and the contrastive learning module. Both modules build a sample-level attention mechanism to capture similarity relationships between samples and aggregate cross-sample features to generate consistent representations. Then, the former module uses the more discriminative consistent representation to produce reliable supervision information for assist clustering, while the latter module explores similarity relationships and consistent representations optimize the construction of positive samples to perform similarity-guided contrastive learning, effectively addressing the false negative separation issue. Experimental results demonstrate that the proposed \textbf{AECL} outperforms state-of-the-art methods. If the paper is accepted, we will open-source the code.
> 
> [TITLE2] One Sentence, Two Embeddings: Contrastive Learning of Explicit and Implicit Semantic Representations
> [TEXT2]
> One Sentence, Two Embeddings: Contrastive Learning of Explicit and Implicit Semantic Representations
> 
> Sentence embedding methods have made remarkable progress, yet they still struggle to capture the implicit semantics within sentences. This can be attributed to the inherent limitations of conventional sentence embedding methods that assign only a single vector per sentence. To overcome this limitation, we propose DualCSE, a sentence embedding method that assigns two embeddings to each sentence: one representing the explicit semantics and the other representing the implicit semantics. These embeddings coexist in the shared space, enabling the selection of the desired semantics for specific purposes such as information retrieval and text classification. Experimental results demonstrate that DualCSE can effectively encode both explicit and implicit meanings and improve the performance of the downstream task.
> 
> ===== P2R2C0876 =====
> [TITLE1] A Comparative Approach to Assessing Linguistic Creativity of Large Language Models and Humans
> [TEXT1]
> A Comparative Approach to Assessing Linguistic Creativity of Large Language Models and Humans
> 
> The following paper introduces a general linguistic creativity test for humans and Large Language Models (LLMs). The test consists of various tasks aimed at assessing their ability to generate new original words and phrases based on word formation processes (derivation and compounding) and on metaphorical language use. We administered the test to 24 humans and to an equal number of LLMs, and we automatically evaluated their answers using OCSAI tool for three criteria: Originality, Elaboration, and Flexibility. The results show that LLMs not only outperformed humans in all the assessed criteria, but did better in six out of the eight test tasks. We then computed the uniqueness of the individual answers, which showed some minor differences between humans and LLMs. Finally, we performed a short manual analysis of the dataset, which revealed that humans are more inclined towards E(extending)-creativity, while LLMs favor F(ixed)-creativity.
> 
> [TITLE2] Modeling and Predicting Multi-Turn Answer Instability in Large Language Models
> [TEXT2]
> Modeling and Predicting Multi-Turn Answer Instability in Large Language Models
> 
> As large language models (LLMs) are adopted in an increasingly wide range of applications, user-model interactions have grown in both frequency and scale. Consequently, research has focused on evaluating the robustness of LLMs, an essential quality for real-world tasks. In this paper, we employ simple multi-turn follow-up prompts to evaluate models' answer changes, model accuracy dynamics across turns with Markov chains, and examine whether linear probes can predict these changes. Our results show significant vulnerabilities in LLM robustness: a simple "Think again" prompt led to an approximate 10% accuracy drop for Gemini 1.5 Flash over nine turns, while combining this prompt with a semantically equivalent reworded question caused a 7.5% drop for Claude 3.5 Haiku. Additionally, we find that model accuracy across turns can be effectively modeled using Markov chains, enabling the prediction of accuracy probabilities over time. This allows for estimation of the model's stationary (long-run) accuracy, which we find to be on average approximately 8% lower than its first-turn accuracy for Gemini 1.5 Flash. Our results from a model's hidden states also reveal evidence that linear probes can help predict future answer changes. Together, these results establish stationary accuracy as a principled robustness metric for interactive settings and expose the fragility of models under repeated questioning. Addressing this instability will be essential for deploying LLMs in high-stakes and interactive settings where consistent reasoning is as important as initial accuracy.
> 
> ===== P2R2C0633 =====
> [TITLE1] Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation
> [TEXT1]
> Enhancing LLM-Based Short Answer Grading with Retrieval-Augmented Generation
> 
> Short answer assessment is a vital component of science education, allowing evaluation of students' complex three-dimensional understanding. Large language models (LLMs) that possess human-like ability in linguistic tasks are increasingly popular in assisting human graders to reduce their workload. However, LLMs' limitations in domain knowledge restrict their understanding in task-specific requirements and hinder their ability to achieve satisfactory performance. Retrieval-augmented generation (RAG) emerges as a promising solution by enabling LLMs to access relevant domain-specific knowledge during assessment. In this work, we propose an adaptive RAG framework for automated grading that dynamically retrieves and incorporates domain-specific knowledge based on the question and student answer context. Our approach combines semantic search and curated educational sources to retrieve valuable reference materials. Experimental results in a science education dataset demonstrate that our system achieves an improvement in grading accuracy compared to baseline LLM approaches. The findings suggest that RAG-enhanced grading systems can serve as reliable support with efficient performance gains.
> 
> [TITLE2] ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation
> [TEXT2]
> ClueAnchor: Clue-Anchored Knowledge Reasoning Exploration and Optimization for Retrieval-Augmented Generation
> 
> Retrieval-Augmented Generation (RAG) augments Large Language Models (LLMs) with external knowledge to improve factuality. However, existing RAG systems frequently underutilize the retrieved documents, failing to extract and integrate the key clues needed to support faithful and interpretable reasoning, especially in cases where relevant evidence is implicit, scattered, or obscured by noise. To address this issue, we propose ClueAnchor, a novel framework for enhancing RAG via clue-anchored reasoning exploration and optimization. ClueAnchor extracts key clues from retrieved content and generates multiple reasoning paths based on different knowledge configurations, optimizing the model by selecting the most appropriate reasoning path for the given context through reward-based preference optimization. Experiments show that ClueAnchor significantly outperforms prior RAG baselines in the completeness and robustness of reasoning. Further analysis confirms its strong resilience to noisy or partially relevant retrieved content, as well as its capability to identify supporting evidence even in the absence of explicit clue supervision during inference. All codes are available at this https URL.
> 
> ===== P2R2C0256 =====
> [TITLE1] Performance Optimization of Ratings-Based Reinforcement Learning
> [TEXT1]
> Performance Optimization of Ratings-Based Reinforcement Learning
> 
> This paper explores multiple optimization methods to improve the performance of rating-based reinforcement learning (RbRL). RbRL, a method based on the idea of human ratings, has been developed to infer reward functions in reward-free environments for the subsequent policy learning via standard reinforcement learning, which requires the availability of reward functions. Specifically, RbRL minimizes the cross entropy loss that quantifies the differences between human ratings and estimated ratings derived from the inferred reward. Hence, a low loss means a high degree of consistency between human ratings and estimated ratings. Despite its simple form, RbRL has various hyperparameters and can be sensitive to various factors. Therefore, it is critical to provide comprehensive experiments to understand the impact of various hyperparameters on the performance of RbRL. This paper is a work in progress, providing users some general guidelines on how to select hyperparameters in RbRL.
> 
> [TITLE2] Adversarial Policy Optimization for Offline Preference-based Reinforcement Learning
> [TEXT2]
> Adversarial Policy Optimization for Offline Preference-based Reinforcement Learning
> 
> In this paper, we study offline preference-based reinforcement learning (PbRL), where learning is based on pre-collected preference feedback over pairs of trajectories. While offline PbRL has demonstrated remarkable empirical success, existing theoretical approaches face challenges in ensuring conservatism under uncertainty, requiring computationally intractable confidence set constructions. We address this limitation by proposing Adversarial Preference-based Policy Optimization (APPO), a computationally efficient algorithm for offline PbRL that guarantees sample complexity bounds without relying on explicit confidence sets. By framing PbRL as a two-player game between a policy and a model, our approach enforces conservatism in a tractable manner. Using standard assumptions on function approximation and bounded trajectory concentrability, we derive a sample complexity bound. To our knowledge, APPO is the first offline PbRL algorithm to offer both statistical efficiency and practical applicability. Experimental results on continuous control tasks demonstrate that APPO effectively learns from complex datasets, showing comparable performance with existing state-of-the-art methods.
> 
> ===== P2R2C1028 =====
> [TITLE1] Exploiting Complementary Item Information for Generative Recommendation
> [TEXT1]
> Exploiting Complementary Item Information for Generative Recommendation
> 
> Semantic IDs (SIDs) compress continuous item representations into discrete codes for generative recommendation. However, relying solely on a single SID limits the information available for prediction in two respects: a single SID space struggles to capture diverse item relationships, and quantization obscures fine-grained item information. To address these limitations, we introduce multiple independently constructed SID views to capture different types of item relationships and dense representations to supplement information lost during quantization. Yet richer input information does not necessarily translate into better recommendation performance. We propose CVGR^2, a Complementary-View Generative Recommendation and Re-Ranking framework that jointly models multiple SID views through interleaved temporal-view interaction while retaining independent prediction spaces and incorporating dense refinement. Its reranker further exploits multi-view predictions by combining generation evidence with directly learned item-level relevance. In both generation and re-ranking, we observe that joint training may favor readily exploitable signals, limiting the utilization of other complementary pathways. To mitigate this issue, we introduce Learn-Before-Fuse (LBF), a training strategy that first establishes complementary predictive capabilities before introducing more readily exploitable signals for refinement. Extensive controlled experiments demonstrate the benefits of multi-view modeling, dense refinement, history-aware re-ranking, and LBF. Across ten public datasets, CVGR^2 improves mean Recall@10 by 23.06% over the strongest baseline.
> 
> [TITLE2] B2B-Parts-Rec: A Novel Dataset to Study Business-to-Business Recommendation Problems
> [TEXT2]
> B2B-Parts-Rec: A Novel Dataset to Study Business-to-Business Recommendation Problems
> 
> Recommender systems (RS) research is dominated almost entirely by Business-to-Consumer (B2C) benchmarks, such as e-commerce and media streaming, partly because of the wide availability of public datasets in these domains. The Business-to-Business (B2B) domain remains comparatively unexplored, largely because inter-and intra-company transactional data are highly proprietary and no comparable public datasets exist. To support the development of RS tailored to the B2B setting, we introduce B2B-Parts-Rec, the first publicly available large-scale dataset of real-world B2B industrial procurement transactions, comprising 24,512 orders with 285,919 order lines collected over six years from a global network of industrial companies operating in the food and beverage manufacturing sector. After a rigorous anonymization process, we release an analysis pipeline that characterizes the domain's distinctive statistical properties, including a strong popularity skew, marked seasonality, and a pronounced dominance of repeat purchases over item discovery. Furthermore, we provide a reproducible evaluation framework for sequential recommendation models, including a repeat-aware baseline, considering two complementary evaluation protocols. To demonstrate that our dataset indeed contains features suitable for designing novel B2B recommendation models, we conduct experiments with a two-stage hybrid re-ranking approach, FASER (Feature-Augmented Sequential Ranking). FASER combines SASRec with LightGBM and serves as a proof of concept showing that explicitly encoding B2B-specific contextual features, such as machine compatibility and purchase recency, can lead to marked performance gains over existing sequential baselines. All code is publicly available at this https URL, and the dataset is archived on Zenodo at this https URL.
> 
> ===== P2R2C0844 =====
> [TITLE1] Overview of the ClinIQLink 2025 Shared Task on Medical Question-Answering
> [TEXT1]
> Overview of the ClinIQLink 2025 Shared Task on Medical Question-Answering
> 
> In this paper, we present an overview of ClinIQLink, a shared task, collocated with the 24th BioNLP workshop at ACL 2025, designed to stress-test large language models (LLMs) on medically-oriented question answering aimed at the level of a General Practitioner. The challenge supplies 4,978 expert-verified, medical source-grounded question-answer pairs that cover seven formats: true/false, multiple choice, unordered list, short answer, short-inverse, multi-hop, and multi-hop-inverse. Participating systems, bundled in Docker or Apptainer images, are executed on the CodaBench platform or the University of Maryland's Zaratan cluster. An automated harness (Task 1) scores closed-ended items by exact match and open-ended items with a three-tier embedding metric. A subsequent physician panel (Task 2) audits the top model responses.
> 
> [TITLE2] IMB: An Italian Medical Benchmark for Question Answering
> [TEXT2]
> IMB: An Italian Medical Benchmark for Question Answering
> 
> Online medical forums have long served as vital platforms where patients seek professional healthcare advice, generating vast amounts of valuable knowledge. However, the informal nature and linguistic complexity of forum interactions pose significant challenges for automated question answering systems, especially when dealing with non-English languages. We present two comprehensive Italian medical benchmarks: \textbf{IMB-QA}, containing 782,644 patient-doctor conversations from 77 medical categories, and \textbf{IMB-MCQA}, comprising 25,862 multiple-choice questions from medical specialty examinations. We demonstrate how Large Language Models (LLMs) can be leveraged to improve the clarity and consistency of medical forum data while retaining their original meaning and conversational style, and compare a variety of LLM architectures on both open and multiple-choice question answering tasks. Our experiments with Retrieval Augmented Generation (RAG) and domain-specific fine-tuning reveal that specialized adaptation strategies can outperform larger, general-purpose models in medical question answering tasks. These findings suggest that effective medical AI systems may benefit more from domain expertise and efficient information retrieval than from increased model scale. We release both datasets and evaluation frameworks in our GitHub repository to support further research on multilingual medical question answering: this https URL.
> 
> ===== P2R2C0751 =====
> [TITLE1] After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> [TEXT1]
> After Retrieval, Before Generation: Enhancing the Trustworthiness of Large Language Models in Retrieval-Augmented Generation
> 
> Retrieval-augmented generation (RAG) is a promising paradigm, yet its trustworthiness remains a critical concern. A major vulnerability arises prior to generation: models often fail to balance parametric (internal) and retrieved (external) knowledge, particularly when the two sources conflict or are unreliable. To analyze these scenarios comprehensively, we construct the Trustworthiness Response Dataset (TRD) with 36,266 questions spanning four RAG settings. We reveal that existing approaches address isolated scenarios-prioritizing one knowledge source, naively merging both, or refusing answers-but lack a unified framework to handle different real-world conditions simultaneously. Therefore, we propose the BRIDGE framework, which dynamically determines a comprehensive response strategy of large language models (LLMs). BRIDGE leverages an adaptive weighting mechanism named soft bias to guide knowledge collection, followed by a Maximum Soft-bias Decision Tree to evaluate knowledge and select optimal response strategies (trust internal/external knowledge, or refuse). Experiments show BRIDGE outperforms baselines by 5-15% in accuracy while maintaining balanced performance across all scenarios. Our work provides an effective solution for LLMs' trustworthy responses in real-world RAG applications.
> 
> [TITLE2] A Survey on Retrieval And Structuring Augmented Generation with Large Language Models
> [TEXT2]
> A Survey on Retrieval And Structuring Augmented Generation with Large Language Models
> 
> Large Language Models (LLMs) have revolutionized natural language processing with their remarkable capabilities in text generation and reasoning. However, these models face critical challenges when deployed in real-world applications, including hallucination generation, outdated knowledge, and limited domain expertise. Retrieval And Structuring (RAS) Augmented Generation addresses these limitations by integrating dynamic information retrieval with structured knowledge representations. This survey (1) examines retrieval mechanisms including sparse, dense, and hybrid approaches for accessing external knowledge; (2) explore text structuring techniques such as taxonomy construction, hierarchical classification, and information extraction that transform unstructured text into organized representations; and (3) investigate how these structured representations integrate with LLMs through prompt-based methods, reasoning frameworks, and knowledge embedding techniques. It also identifies technical challenges in retrieval efficiency, structure quality, and knowledge integration, while highlighting research opportunities in multimodal retrieval, cross-lingual structures, and interactive systems. This comprehensive overview provides researchers and practitioners with insights into RAS methods, applications, and future directions.
> 
> ===== P2R2C0166 =====
> [TITLE1] Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent
> [TEXT1]
> Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent
> 
> In-context learning has been recognized as a key factor in the success of Large Language Models (LLMs). It refers to the model's ability to learn patterns on the fly from provided in-context examples in the prompt during inference. Previous studies have demonstrated that the Transformer architecture used in LLMs can implement a single-step gradient descent update by processing in-context examples in a single forward pass. Recent work has further shown that, during in-context learning, a looped Transformer can implement multi-step gradient descent updates in forward passes. However, their theoretical results require an exponential number of in-context examples, n = \exp(\Omega(T)), where T is the number of loops or passes, to achieve a reasonably low error. In this paper, we study linear looped Transformers in-context learning on linear vector generation tasks. We show that linear looped Transformers can implement multi-step gradient descent efficiently for in-context learning. Our results demonstrate that as long as the input data has a constant condition number, e.g., n = O(d), the linear looped Transformers can achieve a small error by multi-step gradient descent during in-context learning. Furthermore, our preliminary experiments validate our theoretical analysis. Our findings reveal that the Transformer architecture possesses a stronger in-context learning capability than previously understood, offering new insights into the mechanisms behind LLMs and potentially guiding the better design of efficient inference algorithms for LLMs.
> 
> [TITLE2] Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training
> [TEXT2]
> Dense Local Dependencies Induce Attention-Logit Explosion and Training Instability During Long-Sequence Transformer Training
> 
> Autoregressive transformer language models frequently exhibit training instability when trained on long sequences, particularly under low-precision arithmetic. Although this instability is often accompanied by attention-logit explosion, its underlying cause remains poorly understood. In this work, we present analytical insights and empirical evidence that dense local dependencies are a major contributor to attention-logit explosion. We demonstrate that dense local dependency patterns yield an effectively high-rank attention structure, which the low-rank parameterization of self-attention can only approximate with increasingly large logits as the sequence length grows. This logit inflation ultimately leads to training instability under low-precision arithmetic. We support this explanation through extensive experiments on synthetic and language modeling tasks. Our results consistently show that attention-logit growth increases with sequence length, is mitigated by increasing the attention dimension, and is substantially reduced by explicitly modeling dense local dependencies. Furthermore, we show that this growth is driven by the density of local dependencies rather than by locality alone. More broadly, our findings suggest that explicitly modeling dense local dependencies constitutes an important design principle for developing stable, efficient, and scalable long-context transformer architectures for autoregressive language modeling.
> 
> ===== P2R2C0946 =====
> [TITLE1] Digital Transformation and Corporate Financial Asset Allocation: Evidence from China
> [TEXT1]
> Digital Transformation and Corporate Financial Asset Allocation: Evidence from China
> 
> Against the backdrop of rapid technological advancement and the deepening digital economy, this study examines the causal impact of digital transformation on corporate financial asset allocation in China. Using data from A-share listed companies from 2010 to 2022, we construct a firm-level digitalization index based on text analysis of annual reports and differentiate financial asset allocation into long-term and short-term dimensions. Employing fixed-effects models and a staggered difference-in-differences (DID) design, we find that digital transformation significantly promotes corporate financial asset allocation, with a more pronounced effect on short-term than long-term allocations. Mechanism analyses reveal that digitalization operates through dual channels: broadening investment avenues and enhancing information processing capabilities. Specifically, it enables firms to allocate long-term high-yield financial instruments, thereby optimizing the maturity structure of assets, while also improving information efficiency, curbing inefficient investments, and reallocating capital toward more productive financial assets. Heterogeneity analysis indicates that firms in non-eastern regions, state-owned enterprises, and larger firms are more responsive in short-term allocation, whereas eastern regions, non-state-owned enterprises, and small and medium-sized enterprises benefit more in long-term allocation. Our findings provide micro-level evidence and mechanistic insights into how digital transformation reshapes corporate financial decision-making, offering important implications for both policymakers and firms.
> 
> [TITLE2] Reasoning on Time-Series for Financial Technical Analysis
> [TEXT2]
> Reasoning on Time-Series for Financial Technical Analysis
> 
> While Large Language Models have been used to produce interpretable stock forecasts, they mainly focus on analyzing textual reports but not historical price data, also known as Technical Analysis. This task is challenging as it switches between domains: the stock price inputs and outputs lie in the time-series domain, while the reasoning step should be in natural language. In this work, we introduce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning to produce stock time-series forecasts that are both accurate and interpretable. To reason over time-series, we convert stock price data into textual annotations and optimize the reasoning trace using an inverse Mean Squared Error (MSE) reward objective. To produce time-series outputs from textual reasoning, we condition the outputs of a time-series backbone model on the reasoning-based attributes. Experiments on stock datasets across U.S., Chinese, and European markets show that VTA achieves state-of-the-art forecasting accuracy, while the reasoning traces also perform well on evaluation by industry experts.
> 
> ===== P2R2C0047 =====
> [TITLE1] TANQ: An open domain dataset of table answered questions
> [TEXT1]
> TANQ: An open domain dataset of table answered questions
> 
> Language models, potentially augmented with tool usage such as retrieval are becoming the go-to means of answering questions. Understanding and answering questions in real-world settings often requires retrieving information from different sources, processing and aggregating data to extract insights, and presenting complex findings in form of structured artifacts such as novel tables, charts, or infographics. In this paper, we introduce TANQ, the first open domain question answering dataset where the answers require building tables from information across multiple sources. We release the full source attribution for every cell in the resulting table and benchmark state-of-the-art language models in open, oracle, and closed book setups. Our best-performing baseline, Gemini Flash reaches an overall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required for this task, including multi-hop reasoning, math operations, and unit conversions. We further discuss common failures in model-generated answers, suggesting that TANQ is a complex task with many challenges ahead.
> 
> [TITLE2] MULTITAT: Benchmarking Multilingual Table-and-Text Question Answering
> [TEXT2]
> MULTITAT: Benchmarking Multilingual Table-and-Text Question Answering
> 
> Question answering on the hybrid context of tables and text (TATQA) is a critical task, with broad applications in data-intensive domains. However, existing TATQA datasets are limited to English, leading to several drawbacks: (i) They overlook the challenges of multilingual TAT-QA and cannot assess model performance in the multilingual setting. (ii) They do not reflect real-world scenarios where tables and texts frequently appear in non-English languages. To address the limitations, we propose the first multilingual TATQA dataset (MULTITAT). Specifically, we sample data from 3 mainstream TATQA datasets and translate it into 10 diverse languages. To align the model TATQA capabilities in English with other languages, we develop a baseline, Ours. Experimental results reveal that the performance on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Furthermore, Ours outperforms other baselines by an average of 3.3, demonstrating its effectiveness.
> 
> ===== P2R2C0699 =====
> [TITLE1] Finetune-RAG: Fine-Tuning Language Models to Resist Hallucination in Retrieval-Augmented Generation
> [TEXT1]
> Finetune-RAG: Fine-Tuning Language Models to Resist Hallucination in Retrieval-Augmented Generation
> 
> Retrieval-Augmented Generation (RAG) has emerged as a powerful framework to improve factuality in large language models (LLMs) by grounding their outputs in retrieved documents. However, ensuring perfect retrieval of relevant information remains challenging, and when irrelevant content is passed downstream to an LLM, it can lead to hallucinations. In this work, we propose Finetune-RAG, a simple and effective fine-tuning approach that features the first-of-its-kind RAG training dataset constructed to mimic real-world imperfections. Experimental results show that Finetune-RAG improves factual accuracy by 21.2% over the base model. We also propose Bench-RAG, an LLM-as-a-judge evaluation pipeline that stress tests models under realistic imperfect retrieval scenarios. Our codebase and dataset are fully open sourced for community use.
> 
> [TITLE2] FaithfulRAG: Fact-Level Conflict Modeling for Context-Faithful Retrieval-Augmented Generation
> [TEXT2]
> FaithfulRAG: Fact-Level Conflict Modeling for Context-Faithful Retrieval-Augmented Generation
> 
> Large language models (LLMs) augmented with retrieval systems have demonstrated significant potential in handling knowledge-intensive tasks. However, these models often struggle with unfaithfulness issues, generating outputs that either ignore the retrieved context or inconsistently blend it with the LLM`s parametric knowledge. This issue is particularly severe in cases of knowledge conflict, where the retrieved context conflicts with the model`s parametric knowledge. While existing faithful RAG approaches enforce strict context adherence through well-designed prompts or modified decoding strategies, our analysis reveals a critical limitation: they achieve faithfulness by forcibly suppressing the model`s parametric knowledge, which undermines the model`s internal knowledge structure and increases the risk of misinterpreting the context. To this end, this paper proposes FaithfulRAG, a novel framework that resolves knowledge conflicts by explicitly modeling discrepancies between the model`s parametric knowledge and retrieved context. Specifically, FaithfulRAG identifies conflicting knowledge at the fact level and designs a self-thinking process, allowing LLMs to reason about and integrate conflicting facts before generating responses. Extensive experiments demonstrate that our method outperforms state-of-the-art methods. The code is available at this https URL

---

## 顾问答复

```json
[
  {
    "pair_id": "P2R2C0908",
    "related": false,
    "connection": "无具体连接",
    "reason": "前者具体评测新库代码生成，后者为代码LLM广泛综述，仅同领域"
  },
  {
    "pair_id": "P2R2C0877",
    "related": false,
    "connection": "无具体连接",
    "reason": "前者测语言创造力，后者测词汇指令遵循，仅同属LLM语言能力评估"
  },
  {
    "pair_id": "P2R2C0306",
    "related": false,
    "connection": "无具体连接",
    "reason": "均涉RAG但前者多模块RL优化，后者低资源检索模型，无直接关联"
  },
  {
    "pair_id": "P2R2C0478",
    "related": false,
    "connection": "无具体连接",
    "reason": "均做文本摘要但前者模型评测，后者提出QA提示方法，关联泛化"
  },
  {
    "pair_id": "P2R2C0252",
    "related": false,
    "connection": "无具体连接",
    "reason": "均用对比学习但任务不同：短文本聚类与双语义句嵌入"
  },
  {
    "pair_id": "P2R2C0876",
    "related": false,
    "connection": "无具体连接",
    "reason": "前者测语言创造力，后者测多轮答案稳定性，仅同属LLM评测"
  },
  {
    "pair_id": "P2R2C0633",
    "related": false,
    "connection": "无具体连接",
    "reason": "均用RAG但前者用于短答评分，后者用于线索推理优化"
  },
  {
    "pair_id": "P2R2C0256",
    "related": true,
    "connection": "同属人类反馈式强化学习：前者优化评分式RbRL超参数，后者提出离线偏好式PbRL算法APPO",
    "reason": "评分与偏好反馈的奖励学习机制互补"
  },
  {
    "pair_id": "P2R2C1028",
    "related": false,
    "connection": "无具体连接",
    "reason": "均涉推荐重排但前者生成式多SID模型，后者B2B数据集，无具体连接"
  },
  {
    "pair_id": "P2R2C0844",
    "related": true,
    "connection": "同为医学问答基准：前者以英文多题型共享任务压力测试LLM，后者提供意大利语论坛与考试题评测",
    "reason": "同一医学QA任务，语言与题型互补"
  },
  {
    "pair_id": "P2R2C0751",
    "related": false,
    "connection": "无具体连接",
    "reason": "前者具体RAG知识冲突策略，后者RAS综述，仅同RAG主题"
  },
  {
    "pair_id": "P2R2C0166",
    "related": false,
    "connection": "无具体连接",
    "reason": "前者研究循环Transformer上下文学习，后者长序列注意力稳定性"
  },
  {
    "pair_id": "P2R2C0946",
    "related": false,
    "connection": "无具体连接",
    "reason": "前者企业数字化与资产配置，后者股票时序技术分析，无具体关联"
  },
  {
    "pair_id": "P2R2C0047",
    "related": false,
    "connection": "无具体连接",
    "reason": "一为跨源构建答案表的表格问答，一为多语言表文混合QA，仅共享表格主题"
  },
  {
    "pair_id": "P2R2C0699",
    "related": true,
    "connection": "均针对RAG检索不完美/知识冲突下的不忠实与幻觉：前者微调抗噪并建Bench-RAG，后者事实级冲突建模",
    "reason": "同一RAG忠实性问题，互补方法与评测"
  }
]
```
