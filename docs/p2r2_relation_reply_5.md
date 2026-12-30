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
> ===== P2R2C0012 =====
> [TITLE1] Financial sentiment analysis using FinBERT with application in predicting stock movement
> [TEXT1]
> Financial sentiment analysis using FinBERT with application in predicting stock movement
> 
> We apply sentiment analysis in financial context using FinBERT, and build a deep neural network model based on LSTM to predict the movement of financial market movement. We apply this model on stock news dataset, and compare its effectiveness to BERT, LSTM and classical ARIMA model. We find that sentiment is an effective factor in predicting market movement. We also propose several method to improve the model.
> 
> [TITLE2] Extracting the Structure of Press Releases for Predicting Earnings Announcement Returns
> [TEXT2]
> Extracting the Structure of Press Releases for Predicting Earnings Announcement Returns
> 
> We examine how textual features in earnings press releases predict stock returns on earnings announcement days. Using over 138,000 press releases from 2005 to 2023, we compare traditional bag-of-words and BERT-based embeddings. We find that press release content (soft information) is as informative as earnings surprise (hard information), with FinBERT yielding the highest predictive power. Combining models enhances explanatory strength and interpretability of the content of press releases. Stock prices fully reflect the content of press releases at market open. If press releases are leaked, it offers predictive advantage. Topic analysis reveals self-serving bias in managerial narratives. Our framework supports real-time return prediction through the integration of online learning, provides interpretability and reveals the nuanced role of language in price formation.
> 
> ===== P2R2C0013 =====
> [TITLE1] Financial sentiment analysis using FinBERT with application in predicting stock movement
> [TEXT1]
> Financial sentiment analysis using FinBERT with application in predicting stock movement
> 
> We apply sentiment analysis in financial context using FinBERT, and build a deep neural network model based on LSTM to predict the movement of financial market movement. We apply this model on stock news dataset, and compare its effectiveness to BERT, LSTM and classical ARIMA model. We find that sentiment is an effective factor in predicting market movement. We also propose several method to improve the model.
> 
> [TITLE2] Reasoning on Time-Series for Financial Technical Analysis
> [TEXT2]
> Reasoning on Time-Series for Financial Technical Analysis
> 
> While Large Language Models have been used to produce interpretable stock forecasts, they mainly focus on analyzing textual reports but not historical price data, also known as Technical Analysis. This task is challenging as it switches between domains: the stock price inputs and outputs lie in the time-series domain, while the reasoning step should be in natural language. In this work, we introduce Verbal Technical Analysis (VTA), a novel framework that combine verbal and latent reasoning to produce stock time-series forecasts that are both accurate and interpretable. To reason over time-series, we convert stock price data into textual annotations and optimize the reasoning trace using an inverse Mean Squared Error (MSE) reward objective. To produce time-series outputs from textual reasoning, we condition the outputs of a time-series backbone model on the reasoning-based attributes. Experiments on stock datasets across U.S., Chinese, and European markets show that VTA achieves state-of-the-art forecasting accuracy, while the reasoning traces also perform well on evaluation by industry experts.
> 
> ===== P2R2C0950 =====
> [TITLE1] Performance Consistency of Learning Methods for Information Retrieval Tasks
> [TEXT1]
> Performance Consistency of Learning Methods for Information Retrieval Tasks
> 
> A range of approaches have been proposed for estimating the accuracy or robustness of the measured performance of IR methods. One is to use bootstrapping of test sets, which, as we confirm, provides an estimate of variation in performance. For IR methods that rely on a seed, such as those that involve machine learning, another approach is to use a random set of seeds to examine performance variation. Using three different IR tasks we have used such randomness to examine a range of traditional statistical learning models and transformer-based learning models. While the statistical models are stable, the transformer models show huge variation as seeds are changed. In 9 of 11 cases the F1-scores (in the range 0.0--1.0) had a standard deviation of over 0.075; while 7 of 11 precision values (also in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices.
> 
> [TITLE2] CoRECT: A Framework for Evaluating Embedding Compression Techniques at Scale
> [TEXT2]
> CoRECT: A Framework for Evaluating Embedding Compression Techniques at Scale
> 
> Dense retrieval systems have proven to be effective across various benchmarks, but require substantial memory to store large search indices. Recent advances in embedding compression show that index sizes can be greatly reduced with minimal loss in ranking quality. However, existing studies often overlook the role of corpus complexity -- a critical factor, as recent work shows that both corpus size and document length strongly affect dense retrieval performance. In this paper, we introduce CoRECT (Controlled Retrieval Evaluation of Compression Techniques), a framework for large-scale evaluation of embedding compression methods, supported by a newly curated dataset collection. To demonstrate its utility, we benchmark eight representative types of compression methods. Notably, we show that non-learned compression achieves substantial index size reduction, even on up to 100M passages, with statistically insignificant performance loss. However, selecting the optimal compression method remains challenging, as performance varies across models. Such variability highlights the necessity of CoRECT to enable consistent comparison and informed selection of compression methods. All code, data, and results are available on GitHub and HuggingFace.
> 
> ===== P2R2C0004 =====
> [TITLE1] Bi-level Contrastive Learning for Knowledge-Enhanced Molecule Representations
> [TEXT1]
> Bi-level Contrastive Learning for Knowledge-Enhanced Molecule Representations
> 
> Molecular representation learning is vital for various downstream applications, including the analysis and prediction of molecular properties and side effects. While Graph Neural Networks (GNNs) have been a popular framework for modeling molecular data, they often struggle to capture the full complexity of molecular representations. In this paper, we introduce a novel method called GODE, which accounts for the dual-level structure inherent in molecules. Molecules possess an intrinsic graph structure and simultaneously function as nodes within a broader molecular knowledge graph. GODE integrates individual molecular graph representations with multi-domain biochemical data from knowledge graphs. By pre-training two GNNs on different graph structures and employing contrastive learning, GODE effectively fuses molecular structures with their corresponding knowledge graph substructures. This fusion yields a more robust and informative representation, enhancing molecular property predictions by leveraging both chemical and biological information. When fine-tuned across 11 chemical property tasks, our model significantly outperforms existing benchmarks, achieving an average ROC-AUC improvement of 12.7% for classification tasks and an average RMSE/MAE improvement of 34.4% for regression tasks. Notably, GODE surpasses the current leading model in property prediction, with advancements of 2.2% in classification and 7.2% in regression tasks.
> 
> [TITLE2] GOProteinGNN: Leveraging Protein Knowledge Graphs for Protein Representation Learning
> [TEXT2]
> GOProteinGNN: Leveraging Protein Knowledge Graphs for Protein Representation Learning
> 
> Proteins play a vital role in biological processes and are indispensable for living organisms. Accurate representation of proteins is crucial, especially in drug development. Recently, there has been a notable increase in interest in utilizing machine learning and deep learning techniques for unsupervised learning of protein representations. However, these approaches often focus solely on the amino acid sequence of proteins and lack factual knowledge about proteins and their interactions, thus limiting their performance. In this study, we present GOProteinGNN, a novel architecture that enhances protein language models by integrating protein knowledge graph information during the creation of amino acid level representations. Our approach allows for the integration of information at both the individual amino acid level and the entire protein level, enabling a comprehensive and effective learning process through graph-based learning. By doing so, we can capture complex relationships and dependencies between proteins and their functional annotations, resulting in more robust and contextually enriched protein representations. Unlike previous methods, GOProteinGNN uniquely learns the entire protein knowledge graph during training, which allows it to capture broader relational nuances and dependencies beyond mere triplets as done in previous work. We perform a comprehensive evaluation on several downstream tasks demonstrating that GOProteinGNN consistently outperforms previous methods, showcasing its effectiveness and establishing it as a state-of-the-art solution for protein representation learning.
> 
> ===== P2R2C1018 =====
> [TITLE1] Scaling Sequential Recommendation to Large Catalogs via Importance-Resampled Negatives
> [TEXT1]
> Scaling Sequential Recommendation to Large Catalogs via Importance-Resampled Negatives
> 
> Sequential recommender systems use a user's interaction history, such as clicks, views or purchases, to predict what the user will interact with next. They are commonly trained with a softmax that scores the observed next item against every other item in the catalog. For large catalogs containing millions of items, computing this full softmax is very expensive, so these models are usually trained against a small sample of negative items, i.e., other catalog items that the model learns to rank below the true next item. However, negatives drawn from a fixed distribution are usually too easy: the model already ranks them far below the target item, while informative hard negatives, which the model ranks near the top, are rarely sampled. In this paper, we present pool-and-resample training, where at each step, the model scores a large candidate pool without backpropagating through it, then samples the training negatives from that pool using importance resampling. The resulting loss is an importance-weighted approximation to the full softmax. We also propose rank-band, a resampling proposal that combines broad coverage of the pool with a small number of hard negatives. On two public e-commerce datasets, OTTO (1.86M items) and MegaMarket (1.66M items), pool-and-resample improves test Recall@20 over tuned gBCE by 18% and 32%, respectively. When given the same matrix-multiplication cost per training step, it also outperforms top-k selection from the same pool. Compared with full softmax, it improves Recall@20 by 4--5% while using less than a quarter of its training time, with MRR@20 comparable on OTTO and up to 5.4% lower on MegaMarket. Rank-band matches the Recall@20 of the classical score-proportional proposal while remaining stable in performance across various learning rates.
> 
> [TITLE2] DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation
> [TEXT2]
> DualSpec: Joint Spectral Inversion and Distillation for LLM-enhanced Sequential Recommendation
> 
> A detail that varies little across product descriptions can determine what a user chooses next. Sequential recommenders that compress text embeddings before learning from behavior risk losing such details, especially for rare items with few interactions. We introduce DualSpec, which learns directed item relations before compression. A linear teacher uses the same coefficients to predict the next item and reconstruct the original language embeddings. The teacher can rank items directly, but each past item contributes a fixed score at a given position. We distill these scores into a neural student that also learns from observed choices how the influence of an item varies with its context. We test which semantic directions matter by fixing the student's initialization and varying the features available to the teacher. Restricting the teacher to the leading 128 of 3,072 principal components reduces long-tail NDCG@10 by 11.3% on Beauty and 5.4% on Toys. On both datasets, the remaining components alone outperform the leading 128 on rare targets. Across three Amazon categories, combining student and teacher scores improves NDCG@10 by 71.6% to 89.5% over the strongest baseline in each category. The student alone (DualSpec-Lite) retains 84% to 91% of these gains. On Yelp, adding teacher scores improves discovery of unseen items but lowers the ranks of repeat targets. This explains why the student achieves the highest NDCG while the combined model achieves the highest recall. Code is available at this https URL.
> 
> ===== P2R2C0552 =====
> [TITLE1] MultiConIR: Towards multi-condition Information Retrieval
> [TEXT1]
> MultiConIR: Towards multi-condition Information Retrieval
> 
> In this paper, we introduce MultiConIR, the first benchmark designed to evaluate retrieval models in multi-condition scenarios. Unlike existing datasets that primarily focus on single-condition queries from search engines, MultiConIR captures real-world complexity by incorporating five diverse domains: books, movies, people, medical cases, and legal documents. We propose three tasks to systematically assess retrieval and reranking models on multi-condition robustness, monotonic relevance ranking, and query format sensitivity. Our findings reveal that existing retrieval and reranking models struggle with multi-condition retrieval, with rerankers suffering severe performance degradation as query complexity increases. We further investigate the performance gap between retrieval and reranking models, exploring potential reasons for these discrepancies, and analysis the impact of different pooling strategies on condition placement sensitivity. Finally, we highlight the strengths of GritLM and Nv-Embed, which demonstrate enhanced adaptability to multi-condition queries, offering insights for future retrieval models. The code and datasets are available at this https URL.
> 
> [TITLE2] Performance Consistency of Learning Methods for Information Retrieval Tasks
> [TEXT2]
> Performance Consistency of Learning Methods for Information Retrieval Tasks
> 
> A range of approaches have been proposed for estimating the accuracy or robustness of the measured performance of IR methods. One is to use bootstrapping of test sets, which, as we confirm, provides an estimate of variation in performance. For IR methods that rely on a seed, such as those that involve machine learning, another approach is to use a random set of seeds to examine performance variation. Using three different IR tasks we have used such randomness to examine a range of traditional statistical learning models and transformer-based learning models. While the statistical models are stable, the transformer models show huge variation as seeds are changed. In 9 of 11 cases the F1-scores (in the range 0.0--1.0) had a standard deviation of over 0.075; while 7 of 11 precision values (also in the range 0.0--1.0) had a standard deviation of over 0.125. This is in a context where differences of less than 0.02 have been used as evidence of method improvement. Our findings highlight the vulnerability of transformer models to training instabilities and moreover raise questions about the reliability of previous results, thus underscoring the need for rigorous evaluation practices.
> 
> ===== P2R2C0775 =====
> [TITLE1] Towards Multi-Granularity Memory Association and Selection for Long-Term Conversational Agents
> [TEXT1]
> Towards Multi-Granularity Memory Association and Selection for Long-Term Conversational Agents
> 
> Large Language Models (LLMs) have recently been widely adopted in conversational agents. However, the increasingly long interactions between users and agents accumulate extensive dialogue records, making it difficult for LLMs with limited context windows to maintain a coherent long-term dialogue memory and deliver personalized responses. While retrieval-augmented memory systems have emerged to address this issue, existing methods often depend on single-granularity memory segmentation and retrieval. This approach falls short in capturing deep memory connections, leading to partial retrieval of useful information or substantial noise, resulting in suboptimal performance. To tackle these limits, we propose MemGAS, a framework that enhances memory consolidation by constructing multi-granularity association, adaptive selection, and retrieval. MemGAS is based on multi-granularity memory units and employs Gaussian Mixture Models to cluster and associate new memories with historical ones. An entropy-based router adaptively selects optimal granularity by evaluating query relevance distributions and balancing information completeness and noise. Retrieved memories are further refined via LLM-based filtering. Experiments on four long-term memory benchmarks demonstrate that MemGAS outperforms state-of-the-art methods on both question answer and retrieval tasks, achieving superior performance across different query types and top-K settings.
> 
> [TITLE2] Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents
> [TEXT2]
> Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents
> 
> Temporal reasoning over long, multi-session dialogues is a critical capability for conversational agents. However, existing works and our pilot study have shown that as dialogue histories grow in length and accumulate noise, current long-context models struggle to accurately identify temporally pertinent information, significantly impairing reasoning performance. To address this, we introduce Memory-T1, a framework that learns a time-aware memory selection policy using reinforcement learning (RL). It employs a coarse-to-fine strategy, first pruning the dialogue history into a candidate set using temporal and relevance filters, followed by an RL agent that selects the precise evidence sessions. The RL training is guided by a multi-level reward function optimizing (i) answer accuracy, (ii) evidence grounding, and (iii) temporal consistency. In particular, the temporal consistency reward provides a dense signal by evaluating alignment with the query time scope at both the session-level (chronological proximity) and the utterance-level (chronological fidelity), enabling the agent to resolve subtle chronological ambiguities. On the Time-Dialog benchmark, Memory-T1 boosts a 7B model to an overall score of 67.0\%, establishing a new state-of-the-art performance for open-source models and outperforming a 14B baseline by 10.2\%. Ablation studies show temporal consistency and evidence grounding rewards jointly contribute to a 15.0\% performance gain. Moreover, Memory-T1 maintains robustness up to 128k tokens, where baseline models collapse, proving effectiveness against noise in extensive dialogue histories. The code and datasets are publicly available at this https URL
> 
> ===== P2R2C0739 =====
> [TITLE1] R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search
> [TEXT1]
> R1-Compress: Long Chain-of-Thought Compression via Chunk Compression and Search
> 
> Chain-of-Thought (CoT) reasoning enhances large language models (LLMs) by enabling step-by-step problem-solving, yet its extension to Long-CoT introduces substantial computational overhead due to increased token length. Existing compression approaches -- instance-level and token-level -- either sacrifice essential local reasoning signals like reflection or yield incoherent outputs. To address these limitations, we propose R1-Compress, a two-stage chunk-level compression framework that preserves both local information and coherence. Our method segments Long-CoT into manageable chunks, applies LLM-driven inner-chunk compression, and employs an inter-chunk search mechanism to select the short and coherent sequence. Experiments on Qwen2.5-Instruct models across MATH500, AIME24, and GPQA-Diamond demonstrate that R1-Compress significantly reduces token usage while maintaining comparable reasoning accuracy. On MATH500, R1-Compress achieves an accuracy of 92.4%, with only a 0.6% drop compared to the Long-CoT baseline, while reducing token usage by about 20%. Source code will be available at this https URL
> 
> [TITLE2] Adaptive Deep Reasoning: Triggering Deep Thinking When Needed
> [TEXT2]
> Adaptive Deep Reasoning: Triggering Deep Thinking When Needed
> 
> Large language models (LLMs) have shown impressive capabilities in handling complex tasks through long-chain reasoning. However, the extensive reasoning steps involved can significantly increase computational costs, posing challenges for real-world deployment. Recent efforts have focused on optimizing reasoning efficiency by shortening the Chain-of-Thought (CoT) reasoning processes through various approaches, such as length-aware prompt engineering, supervised fine-tuning on CoT data with variable lengths, and reinforcement learning with length penalties. Although these methods effectively reduce reasoning length, they still necessitate an initial reasoning phase. More recent approaches have attempted to integrate long-chain and short-chain reasoning abilities into a single model, yet they still rely on manual control to toggle between short and long CoT. In this work, we propose a novel approach that autonomously switches between short and long reasoning chains based on problem complexity. Our method begins with supervised fine-tuning of the base model to equip both long-chain and short-chain reasoning abilities. We then employ reinforcement learning to further balance short and long CoT generation while maintaining accuracy through two key strategies: first, integrating reinforcement learning with a long-short adaptive group-wise reward strategy to assess prompt complexity and provide corresponding rewards; second, implementing a logit-based reasoning mode switching loss to optimize the model's initial token choice, thereby guiding the selection of the reasoning type. Evaluations on mathematical datasets demonstrate that our model can dynamically switch between long-chain and short-chain reasoning modes without substantially sacrificing performance. This advancement enhances the practicality of reasoning in large language models for real-world applications.
> 
> ===== P2R2C0904 =====
> [TITLE1] Resource-Efficient Adaptation of Large Language Models for Text Embeddings via Prompt Engineering and Contrastive Fine-tuning
> [TEXT1]
> Resource-Efficient Adaptation of Large Language Models for Text Embeddings via Prompt Engineering and Contrastive Fine-tuning
> 
> Large Language Models (LLMs) have become a cornerstone in Natural Language Processing (NLP), achieving impressive performance in text generation. Their token-level representations capture rich, human-aligned semantics. However, pooling these vectors into a text embedding discards crucial information. Nevertheless, many non-generative downstream tasks, such as clustering, classification, or retrieval, still depend on accurate and controllable sentence- or document-level embeddings. We explore several adaptation strategies for pre-trained, decoder-only LLMs: (i) various aggregation techniques for token embeddings, (ii) task-specific prompt engineering, and (iii) text-level augmentation via contrastive fine-tuning. Combining these components yields competitive performance on the English clustering track of the Massive Text Embedding Benchmark (MTEB). An analysis of the attention map further shows that fine-tuning shifts focus from prompt tokens to semantically relevant words, indicating more effective compression of meaning into the final hidden state. Our experiments demonstrate that LLMs can be effectively adapted as text embedding models through a combination of prompt engineering and resource-efficient contrastive fine-tuning on synthetically generated positive pairs.
> 
> [TITLE2] Aligning Parallel Literary Texts: Construction and Evaluation of a Marathi--English Corpus
> [TEXT2]
> Aligning Parallel Literary Texts: Construction and Evaluation of a Marathi--English Corpus
> 
> Independently digitized literary texts can differ in numbering and segmentation, making verse identifiers unreliable keys for parallel corpus construction. We present a Marathi--English resource with 8,824 human-resolved verse-to-passage links, occurrence-specific target identifiers, and explicit coverage labels. We evaluate how numbering, query representation, and alignment procedure affect correspondence recovery. With shared Qwen embeddings, global dynamic programming (DP) and restricted Vecalign reach 97.98% and 98.18% exact-link recall, compared with 23.65% for verse-number matching. With LaBSE, DP and restricted Bertalign reach 98.33% and 97.96%, respectively. Modern Marathi explanations improve Qwen-based alignment, while translating them provides no demonstrated additional benefit for DP. A fixed-hypothesis reference-substitution analysis finds large score changes with a weak heuristic, but differences below 0.09 chrF points with DP and Vecalign on a common subset. The resource comprises correspondence metadata, text-free vector benchmarks, and software for reproducing alignment experiments.
> 
> ===== P2R2C0231 =====
> [TITLE1] The Double-Ellipsoid Geometry of CLIP
> [TEXT1]
> The Double-Ellipsoid Geometry of CLIP
> 
> Contrastive Language-Image Pre-Training (CLIP) is highly instrumental in machine learning applications within a large variety of domains. We investigate the geometry of this embedding, which is still not well understood. We examine the raw unnormalized embedding and show that text and image reside on linearly separable ellipsoid shells, not centered at the origin. We explain the benefits of having this structure, allowing to better embed instances according to their uncertainty during contrastive training. Frequent concepts in the dataset yield more false negatives, inducing greater uncertainty. A new notion of conformity is introduced, which measures the average cosine similarity of an instance to any other instance within a representative data set. We show this measure can be accurately estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distributions of image and text.
> 
> [TITLE2] Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply
> [TEXT2]
> Testing the assumptions about the geometry of sentence embedding spaces: the cosine measure need not apply
> 
> Transformer models learn to encode and decode an input text, and produce contextual token embeddings as a side-effect. The mapping from language into the embedding space maps words expressing similar concepts onto points that are close in the space. In practice, the reverse implication is also assumed: words corresponding to close points in this space are similar or related, those that are further are not.
> Does closeness in the embedding space extend to shared properties for sentence embeddings? We present an investigation of sentence embeddings and show that the geometry of their embedding space is not predictive of their relative performances on a variety of tasks.
> We compute sentence embeddings in three ways: as averaged token embeddings, as the embedding of the special [CLS] token, and as the embedding of a random token from the sentence. We explore whether there is a correlation between the distance between sentence embedding variations and their performance on linguistic tasks, and whether despite their distances, they do encode the same information in the same manner.
> The results show that the cosine similarity -- which treats dimensions shallowly -- captures (shallow) commonalities or differences between sentence embeddings, which are not predictive of their performance on specific tasks. Linguistic information is rather encoded in weighted combinations of different dimensions, which are not reflected in the geometry of the sentence embedding space.
> 
> ===== P2R2C0148 =====
> [TITLE1] Uncovering Latent Chain of Thought Vectors in Language Models
> [TEXT1]
> Uncovering Latent Chain of Thought Vectors in Language Models
> 
> In this work, we examine how targeted perturbations in the activation space of Language Models (LMs) can encode complex reasoning patterns. We inject steering vectors, derived from LM activations, into LMs during inference time and study whether these vectors can induce Chain-of-Thought (CoT) reasoning in LMs without the need for natural language prompting. We demonstrate this approach on Llama3 8B Instruct and Mistral 7B v0.2 Instruct and show that activation-space interventions achieve competitive, if not superior, performance compared to traditional CoT prompting across multiple reasoning benchmarks, including GSM8k, MMLU, AGI Eval, and ARC AI2. These findings suggest that neural network activations can encode reasoning patterns, offering a new application of activation space manipulation as a tool for tuning model behavior.
> 
> [TITLE2] Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information
> [TEXT2]
> Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information
> 
> Recent large language models achieve strong reasoning performance by generating detailed chain-of-thought traces, but this often leads to excessive token use and high inference latency. Existing efficiency approaches typically focus on model-centric interventions, such as reinforcement learning or supervised fine-tuning, to reduce verbosity. In contrast, we propose a training-free, input-centric approach. Inspired by cognitive psychology, we introduce Focused Chain-of-Thought (F-CoT), which separates information extraction from the reasoning process. F-CoT first organizes the essential information from a query into a concise, structured context and then guides the model to reason exclusively over this context. By preventing attention to irrelevant details, F-CoT naturally produces shorter reasoning paths. On arithmetic word problems, F-CoT reduces generated tokens by 2-3x while maintaining accuracy comparable to standard zero-shot CoT. These results highlight structured input as a simple yet effective lever for more efficient LLM reasoning.
> 
> ===== P2R2C0268 =====
> [TITLE1] MSTS: A Multimodal Safety Test Suite for Vision-Language Models
> [TEXT1]
> MSTS: A Multimodal Safety Test Suite for Vision-Language Models
> 
> Vision-language models (VLMs), which process image and text inputs, are increasingly integrated into chat assistants and other consumer AI applications. Without proper safeguards, however, VLMs may give harmful advice (e.g. how to self-harm) or encourage unsafe behaviours (e.g. to consume drugs). Despite these clear hazards, little work so far has evaluated VLM safety and the novel risks created by multimodal inputs. To address this gap, we introduce MSTS, a Multimodal Safety Test Suite for VLMs. MSTS comprises 400 test prompts across 40 fine-grained hazard categories. Each test prompt consists of a text and an image that only in combination reveal their full unsafe meaning. With MSTS, we find clear safety issues in several open VLMs. We also find some VLMs to be safe by accident, meaning that they are safe because they fail to understand even simple test prompts. We translate MSTS into ten languages, showing non-English prompts to increase the rate of unsafe model responses. We also show models to be safer when tested with text only rather than multimodal prompts. Finally, we explore the automation of VLM safety assessments, finding even the best safety classifiers to be lacking.
> 
> [TITLE2] Can Vision-Language Models Solve Visual Math Equations?
> [TEXT2]
> Can Vision-Language Models Solve Visual Math Equations?
> 
> Despite strong performance in visual understanding and language-based reasoning, Vision-Language Models (VLMs) struggle with tasks requiring integrated perception and symbolic computation. We study this limitation through visual equation solving, where mathematical equations are embedded in images, variables are represented by object icons, and coefficients must be inferred by counting. While VLMs perform well on textual equations, they fail on visually grounded counterparts. To understand this gap, we decompose the task into coefficient counting and variable recognition, and find that counting is the primary bottleneck, even when recognition is accurate. We also observe that composing recognition and reasoning introduces additional errors, highlighting challenges in multi-step visual reasoning. Finally, as equation complexity increases, symbolic reasoning itself becomes a limiting factor. These findings reveal key weaknesses in current VLMs and point toward future improvements in visually grounded mathematical reasoning.
> 
> ===== P2R2C0246 =====
> [TITLE1] AIR-Bench: Automated Heterogeneous Information Retrieval Benchmark
> [TEXT1]
> AIR-Bench: Automated Heterogeneous Information Retrieval Benchmark
> 
> Evaluation plays a crucial role in the advancement of information retrieval (IR) models. However, current benchmarks, which are based on predefined domains and human-labeled data, face limitations in addressing evaluation needs for emerging domains both cost-effectively and efficiently. To address this challenge, we propose the Automated Heterogeneous Information Retrieval Benchmark (AIR-Bench). AIR-Bench is distinguished by three key features: 1) Automated. The testing data in AIR-Bench is automatically generated by large language models (LLMs) without human intervention. 2) Heterogeneous. The testing data in AIR-Bench is generated with respect to diverse tasks, domains and languages. 3) Dynamic. The domains and languages covered by AIR-Bench are constantly augmented to provide an increasingly comprehensive evaluation benchmark for community developers. We develop a reliable and robust data generation pipeline to automatically create diverse and high-quality evaluation datasets based on real-world corpora. Our findings demonstrate that the generated testing data in AIR-Bench aligns well with human-labeled testing data, making AIR-Bench a dependable benchmark for evaluating IR models. The resources in AIR-Bench are publicly available at this https URL.
> 
> [TITLE2] MultiConIR: Towards multi-condition Information Retrieval
> [TEXT2]
> MultiConIR: Towards multi-condition Information Retrieval
> 
> In this paper, we introduce MultiConIR, the first benchmark designed to evaluate retrieval models in multi-condition scenarios. Unlike existing datasets that primarily focus on single-condition queries from search engines, MultiConIR captures real-world complexity by incorporating five diverse domains: books, movies, people, medical cases, and legal documents. We propose three tasks to systematically assess retrieval and reranking models on multi-condition robustness, monotonic relevance ranking, and query format sensitivity. Our findings reveal that existing retrieval and reranking models struggle with multi-condition retrieval, with rerankers suffering severe performance degradation as query complexity increases. We further investigate the performance gap between retrieval and reranking models, exploring potential reasons for these discrepancies, and analysis the impact of different pooling strategies on condition placement sensitivity. Finally, we highlight the strengths of GritLM and Nv-Embed, which demonstrate enhanced adaptability to multi-condition queries, offering insights for future retrieval models. The code and datasets are available at this https URL.
> 
> ===== P2R2C0732 =====
> [TITLE1] SLMEval: Entropy-Based Calibration for Human-Aligned Evaluation of Large Language Models
> [TEXT1]
> SLMEval: Entropy-Based Calibration for Human-Aligned Evaluation of Large Language Models
> 
> The LLM-as-a-Judge paradigm offers a scalable, reference-free approach for evaluating language models. Although several calibration techniques have been proposed to better align these evaluators with human judgment, prior studies focus primarily on narrow, well-structured benchmarks. As a result, it remains unclear whether such calibrations generalize to real-world, open-ended tasks.
> In this work, we show that SOTA calibrated evaluators often fail in these settings, exhibiting weak or even negative correlation with human judgments. To address this, we propose SLMEval, a novel and efficient calibration method based on entropy maximization over a small amount of human preference data. By estimating a latent distribution over model quality and reweighting evaluator scores accordingly, SLMEval achieves strong correlation with human evaluations across two real-world production use cases and the public benchmark. For example, on one such task, SLMEval achieves a Spearman correlation of 0.57 with human judgments, while G-Eval yields a negative correlation. In addition, SLMEval reduces evaluation costs by 5-30x compared to GPT-4-based calibrated evaluators such as G-eval.
> 
> [TITLE2] OpenEthics: A Comprehensive Ethical Evaluation of Open-Source Generative Large Language Models
> [TEXT2]
> OpenEthics: A Comprehensive Ethical Evaluation of Open-Source Generative Large Language Models
> 
> Generative large language models present significant potential but also raise critical ethical concerns. Most studies focus on narrow ethical dimensions, and also limited diversity of languages and models. To address these gaps, we conduct a broad ethical evaluation of 29 recent open-source large language models using a novel data collection including four ethical aspects: Robustness, reliability, safety, and fairness. We analyze model behavior in both a commonly used language, English, and a low-resource language, Turkish. Our aim is to provide a comprehensive ethical assessment and guide safer model development by filling existing gaps in evaluation breadth, language coverage, and model diversity. Our experimental results, based on LLM-as-a-Judge, reveal that optimization efforts for many open-source models appear to have prioritized safety and fairness, and demonstrated good robustness while reliability remains a concern. We demonstrate that ethical evaluation can be effectively conducted independently of the language used. In addition, models with larger parameter counts tend to exhibit better ethical performance, with Gemma and Qwen models demonstrating the most ethical behavior among those evaluated.
> 
> ===== P2R2C0682 =====
> [TITLE1] Can Large Language Models Learn Formal Logic? A Data-Driven Training and Evaluation Framework
> [TEXT1]
> Can Large Language Models Learn Formal Logic? A Data-Driven Training and Evaluation Framework
> 
> This paper investigates the logical reasoning capabilities of large language models (LLMs). For a precisely defined yet tractable formulation, we choose the conceptually simple but technically complex task of constructing proofs in Boolean logic. A trained LLM receives as input a set of assumptions and a goal, and produces as output a proof that formally derives the goal from the assumptions. Incorrect proofs are caught by an automated proof checker. A critical obstacle for training is the scarcity of real-world proofs. We propose an efficient, randomized procedure for synthesizing valid proofs and introduce Template Transformation, a data augmentation technique that enhances the model's ability to handle complex logical expressions. The central evaluation question is whether an LLM has indeed learned to reason. We propose tests to measure the reasoning ability of a black-box LLM. By these measures, experiments demonstrate strong reasoning capabilities for assertions with short proofs, which decline with proof complexity. Notably, template transformation improves accuracy even for smaller models, suggesting its effectiveness across model scales.
> 
> [TITLE2] Language Models are Injective and Hence Invertible
> [TEXT2]
> Language Models are Injective and Hence Invertible
> 
> Transformer components such as non-linear activations and normalization are inherently non-injective, suggesting that different inputs could map to the same output and prevent exact recovery of the input from a model's representations. In this paper, we challenge this view. First, we prove mathematically that transformer language models mapping discrete input sequences to their corresponding sequence of continuous representations are injective and therefore lossless, a property established at initialization and preserved during training. Second, we confirm this result empirically through billions of collision tests on six state-of-the-art language models, and observe no collisions. Third, we operationalize injectivity: we introduce SipIt, the first algorithm that provably and efficiently reconstructs the exact input text from hidden activations, establishing linear-time guarantees and demonstrating exact invertibility in practice. Overall, our work establishes injectivity as a fundamental and exploitable property of language models, with direct implications for transparency, interpretability, and safe deployment.

---

## 顾问答复

```json
[
  {"pair_id":"P2R2C0012","related":true,"connection":"两者均用FinBERT从金融文本提取情感或内容信息预测股价/收益变动，可比较新闻情绪与财报新闻稿在股价预测中的有效性。","reason":"共同任务与FinBERT机制具体相连"},
  {"pair_id":"P2R2C0013","related":true,"connection":"两者均预测股价或市场走势：一篇用新闻情感文本，一篇用历史价格技术分析，构成同一预测任务的互补输入机制。","reason":"同一股价预测任务的文本与时序互补"},
  {"pair_id":"P2R2C0950","related":true,"connection":"均关注IR模型性能比较的可靠性；种子不稳定可直接检验CoRECT压缩基准中“统计不显著”结论是否可信。","reason":"IR评测可靠性与压缩基准直接相关"},
  {"pair_id":"P2R2C0004","related":true,"connection":"两者都以知识图谱增强图神经网络或图学习来学习生物分子表示，分别针对小分子与蛋白质进行多层级融合。","reason":"共享KG增强图表示学习机制"},
  {"pair_id":"P2R2C1018","related":false,"connection":"无具体连接","reason":"仅同属序列推荐，负采样与文本蒸馏无直接关联"},
  {"pair_id":"P2R2C0552","related":false,"connection":"无具体连接","reason":"仅同属IR评测，多条件基准与种子稳定性无具体连接"},
  {"pair_id":"P2R2C0775","related":true,"connection":"同属长程多会话对话代理的记忆选择问题，一篇多粒度聚类路由，一篇时序过滤加RL选择，可直接互补比较。","reason":"共同解决长程对话记忆选择"},
  {"pair_id":"P2R2C0739","related":true,"connection":"均针对长链CoT计算开销，一篇分块压缩后搜索，一篇自适应切换长短推理，是同一效率问题的不同机制。","reason":"同一CoT推理效率问题不同机制"},
  {"pair_id":"P2R2C0904","related":false,"connection":"无具体连接","reason":"仅都使用文本嵌入，任务与适配机制不同"},
  {"pair_id":"P2R2C0231","related":true,"connection":"均考察Transformer嵌入空间几何与余弦相似度的语义有效性，一篇分析CLIP双椭球，一篇检验句子嵌入。","reason":"共同诊断嵌入几何与余弦假设"},
  {"pair_id":"P2R2C0148","related":false,"connection":"无具体连接","reason":"仅同属CoT，激活诱导与输入结构化目标不同"},
  {"pair_id":"P2R2C0268","related":false,"connection":"无具体连接","reason":"仅同属VLM评测，安全测试与视觉数学任务无关"},
  {"pair_id":"P2R2C0246","related":true,"connection":"均构建IR评测基准：AIR-Bench自动生成多域多语言测试，MultiConIR专测多条件查询，可形成互补评测设计。","reason":"同为IR检索基准构建可互补"},
  {"pair_id":"P2R2C0732","related":false,"connection":"无具体连接","reason":"仅都用LLM评审，校准方法与伦理评测无直接关联"},
  {"pair_id":"P2R2C0682","related":false,"connection":"无具体连接","reason":"仅同属LLM推理与可解释性，任务机制不同"}
]
```
