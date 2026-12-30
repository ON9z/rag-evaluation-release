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
> ===== P2R2C0551 =====
> [TITLE1] MultiConIR: Towards multi-condition Information Retrieval
> [TEXT1]
> MultiConIR: Towards multi-condition Information Retrieval
> 
> In this paper, we introduce MultiConIR, the first benchmark designed to evaluate retrieval models in multi-condition scenarios. Unlike existing datasets that primarily focus on single-condition queries from search engines, MultiConIR captures real-world complexity by incorporating five diverse domains: books, movies, people, medical cases, and legal documents. We propose three tasks to systematically assess retrieval and reranking models on multi-condition robustness, monotonic relevance ranking, and query format sensitivity. Our findings reveal that existing retrieval and reranking models struggle with multi-condition retrieval, with rerankers suffering severe performance degradation as query complexity increases. We further investigate the performance gap between retrieval and reranking models, exploring potential reasons for these discrepancies, and analysis the impact of different pooling strategies on condition placement sensitivity. Finally, we highlight the strengths of GritLM and Nv-Embed, which demonstrate enhanced adaptability to multi-condition queries, offering insights for future retrieval models. The code and datasets are available at this https URL.
> 
> [TITLE2] Reliable Evaluation Protocol for Low-Precision Retrieval
> [TEXT2]
> Reliable Evaluation Protocol for Low-Precision Retrieval
> 
> Lowering the numerical precision of model parameters and computations is widely adopted to improve the efficiency of retrieval systems. However, when computing relevance scores between the query and documents in low-precision, we observe spurious ties due to the reduced granularity. This introduces high variability in the results based on tie resolution, making the evaluation less reliable. To address this, we propose a more robust retrieval evaluation protocol designed to reduce score variation. It consists of: (1) High-Precision Scoring (HPS), which upcasts the final scoring step to higher precision to resolve tied candidates with minimal computational cost; and (2) Tie-aware Retrieval Metrics (TRM), which report expected scores, range, and bias to quantify order uncertainty of tied candidates. Our experiments test multiple models with three scoring functions on two retrieval datasets to demonstrate that HPS dramatically reduces tie-induced instability, and TRM accurately recovers expected metric values. This combination enables a more consistent and reliable evaluation system for lower-precision retrievals.
> 
> ===== P2R2C0987 =====
> [TITLE1] BanglaForge: LLM Collaboration with Self-Refinement for Bangla Code Generation
> [TEXT1]
> BanglaForge: LLM Collaboration with Self-Refinement for Bangla Code Generation
> 
> Bangla is a low-resource language for code generation, lacking large-scale annotated datasets and tools to transform natural language specifications into executable programs. This makes Bangla-to-code generation a challenging task requiring innovative solutions. To address this, we introduce BanglaForge, a novel framework for generating code from Bangla function descriptions. BanglaForge leverages a retrieval-augmented dual-model collaboration paradigm with self-refinement, combining in-context learning, llm-based translation, systematic prompt engineering, and iterative self-refinement based on execution feedback, where a coder generates initial solutions and a reviewer enhances them for robustness. On the BLP-2025 Bangla Code Generation benchmark, BanglaForge achieves a competitive Pass@1 accuracy of 84.00%, demonstrating the effectiveness of retrieval, model collaboration, and self-refinement for low-resource Bangla code generation.
> 
> [TITLE2] Into the Continuum: Efficient Semi-Continuous Diffusion LLMs
> [TEXT2]
> Into the Continuum: Efficient Semi-Continuous Diffusion LLMs
> 
> Continuous diffusion language models refine partially resolved token representations across denoising steps, but learning this generation mechanism typically requires substantial training. We present Semi-Continuous Diffusion Language Model (SC-dLLM), the first low-data conversion of pretrained autoregressive (AR) LLMs to blockwise continuous-state generation. Joint endpoint reconstruction and interior denoising adapt the same predictor to MASK inputs, continuous states, and clean-token context. SC-dLLM starts each block from discrete masks, refines unresolved predictions through stochastic continuous states, and commits confident predictions to discrete tokens. This semi-continuous process lets unresolved positions retain and revise partial denoising states while completed tokens provide context for further generation. The 7B conversion uses approximately 1.1B additional training tokens, about 1/41 of ELF's OpenWebText training budget. Across seven benchmarks spanning code generation, mathematics, instruction following, and knowledge-intensive QA, our 1.5B and 7B models achieve overall scores of 46.8 and 63.89, outperforming their AR initializers, AR fine-tuning controls, Fast-dLLM v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27\times and 1.14\times throughput, respectively. Code: this https URL & Model: this https URL
> 
> ===== P2R2C0451 =====
> [TITLE1] ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation
> [TEXT1]
> ParamMute: Suppressing Knowledge-Critical FFNs for Faithful Retrieval-Augmented Generation
> 
> Large language models (LLMs) integrated with retrieval-augmented generation (RAG) have improved factuality by grounding outputs in external evidence. However, they remain susceptible to unfaithful generation, where outputs contradict retrieved context despite its relevance and accuracy. Existing approaches aiming to improve faithfulness primarily focus on enhancing the utilization of external context, but often overlook the persistent influence of internal parametric knowledge during generation. In this work, we investigate the internal mechanisms behind unfaithful generation and identify a subset of mid-to-deep feed-forward networks (FFNs) that are disproportionately activated in such cases. Building on this insight, we propose Parametric Knowledge Muting through FFN Suppression (ParamMute), a framework that improves contextual faithfulness by suppressing the activation of unfaithfulness-associated FFNs and calibrating the model toward retrieved knowledge. To evaluate our approach, we introduce CoFaithfulQA, a benchmark specifically designed to evaluate faithfulness in scenarios where internal knowledge conflicts with accurate external evidence. Experimental results show that ParamMute significantly enhances faithfulness across both CoFaithfulQA and the established ConFiQA benchmark, achieving substantial reductions in reliance on parametric memory. These findings underscore the importance of mitigating internal knowledge dominance and provide a new direction for improving LLM trustworthiness in RAG. All codes are available at this https URL.
> 
> [TITLE2] Finetune-RAG: Fine-Tuning Language Models to Resist Hallucination in Retrieval-Augmented Generation
> [TEXT2]
> Finetune-RAG: Fine-Tuning Language Models to Resist Hallucination in Retrieval-Augmented Generation
> 
> Retrieval-Augmented Generation (RAG) has emerged as a powerful framework to improve factuality in large language models (LLMs) by grounding their outputs in retrieved documents. However, ensuring perfect retrieval of relevant information remains challenging, and when irrelevant content is passed downstream to an LLM, it can lead to hallucinations. In this work, we propose Finetune-RAG, a simple and effective fine-tuning approach that features the first-of-its-kind RAG training dataset constructed to mimic real-world imperfections. Experimental results show that Finetune-RAG improves factual accuracy by 21.2% over the base model. We also propose Bench-RAG, an LLM-as-a-judge evaluation pipeline that stress tests models under realistic imperfect retrieval scenarios. Our codebase and dataset are fully open sourced for community use.
> 
> ===== P2R2C0802 =====
> [TITLE1] Climate Finance Bench
> [TEXT1]
> Climate Finance Bench
> 
> Climate Finance Bench introduces an open benchmark that targets question-answering over corporate climate disclosures using Large Language Models. We curate 33 recent sustainability reports in English drawn from companies across all 11 GICS sectors and annotate 330 expert-validated question-answer pairs that span pure extraction, numerical reasoning, and logical reasoning. Building on this dataset, we propose a comparison of RAG (retrieval-augmented generation) approaches. We show that the retriever's ability to locate passages that actually contain the answer is the chief performance bottleneck. We further argue for transparent carbon reporting in AI-for-climate applications, highlighting advantages of techniques such as Weight Quantization.
> 
> [TITLE2] Consensus or Conflict? Fine-Grained Evaluation of Conflicting Answers in Question-Answering
> [TEXT2]
> Consensus or Conflict? Fine-Grained Evaluation of Conflicting Answers in Question-Answering
> 
> Large Language Models (LLMs) have demonstrated strong performance in question answering (QA) tasks. However, Multi-Answer Question Answering (MAQA), where a question may have several valid answers, remains challenging. Traditional QA settings often assume consistency across evidences, but MAQA can involve conflicting answers. Constructing datasets that reflect such conflicts is costly and labor-intensive, while existing benchmarks often rely on synthetic data, restrict the task to yes/no questions, or apply unverified automated annotation. To advance research in this area, we extend the conflict-aware MAQA setting to require models not only to identify all valid answers, but also to detect specific conflicting answer pairs, if any. To support this task, we introduce a novel cost-effective methodology for leveraging fact-checking datasets to construct NATCONFQA, a new benchmark for realistic, conflict-aware MAQA, enriched with detailed conflict labels, for all answer pairs. We evaluate eight high-end LLMs on NATCONFQA, revealing their fragility in handling various types of conflicts and the flawed strategies they employ to resolve them.
> 
> ===== P2R2C0336 =====
> [TITLE1] AmaSQuAD: A Benchmark for Amharic Extractive Question Answering
> [TEXT1]
> AmaSQuAD: A Benchmark for Amharic Extractive Question Answering
> 
> This research presents a novel framework for translating extractive question-answering datasets into low-resource languages, as demonstrated by the creation of the AmaSQuAD dataset, a translation of SQuAD 2.0 into Amharic. The methodology addresses challenges related to misalignment between translated questions and answers, as well as the presence of multiple answer instances in the translated context. For this purpose, we used cosine similarity utilizing embeddings from a fine-tuned BERT-based model for Amharic and Longest Common Subsequence (LCS). Additionally, we fine-tune the XLM-R model on the AmaSQuAD synthetic dataset for Amharic Question-Answering. The results show an improvement in baseline performance, with the fine-tuned model achieving an increase in the F1 score from 36.55% to 44.41% and 50.01% to 57.5% on the AmaSQuAD development dataset. Moreover, the model demonstrates improvement on the human-curated AmQA dataset, increasing the F1 score from 67.80% to 68.80% and the exact match score from 52.50% to 52.66%.The AmaSQuAD dataset is publicly available Datasets
> 
> [TITLE2] MULTITAT: Benchmarking Multilingual Table-and-Text Question Answering
> [TEXT2]
> MULTITAT: Benchmarking Multilingual Table-and-Text Question Answering
> 
> Question answering on the hybrid context of tables and text (TATQA) is a critical task, with broad applications in data-intensive domains. However, existing TATQA datasets are limited to English, leading to several drawbacks: (i) They overlook the challenges of multilingual TAT-QA and cannot assess model performance in the multilingual setting. (ii) They do not reflect real-world scenarios where tables and texts frequently appear in non-English languages. To address the limitations, we propose the first multilingual TATQA dataset (MULTITAT). Specifically, we sample data from 3 mainstream TATQA datasets and translate it into 10 diverse languages. To align the model TATQA capabilities in English with other languages, we develop a baseline, Ours. Experimental results reveal that the performance on non-English data in MULTITAT drops by an average of 19.4% compared to English, proving the necessity of MULTITAT. We further analyze the reasons for this performance gap. Furthermore, Ours outperforms other baselines by an average of 3.3, demonstrating its effectiveness.
> 
> ===== P2R2C0386 =====
> [TITLE1] Contextual Subspace Manifold Projection for Structural Refinement of Large Language Model Representations
> [TEXT1]
> Contextual Subspace Manifold Projection for Structural Refinement of Large Language Model Representations
> 
> Internal representations within deep neural architectures encode high-dimensional abstractions of linguistic structures, yet they often exhibit inefficiencies in feature distribution, limiting expressiveness and adaptability. Contextual Subspace Manifold Projection introduces a structured refinement technique that selectively reconfigures token embeddings through controlled subspace constraints, ensuring more stable and geometrically well-defined feature distributions. Empirical evaluations demonstrated that the structured intervention reduced anisotropy, leading to improved representation compactness while preserving semantic fidelity across transformer layers. Clustering analyses indicated that token embeddings exhibited greater feature separability, reinforcing the hypothesis that structured projection techniques enhance internal representation organization without sacrificing linguistic coherence. Gradient magnitude distributions suggested that the method introduced a smoother optimization trajectory, potentially contributing to more stable parameter updates throughout training. Computational overhead associated with the projection operations remained minimal, ensuring that the refinements did not introduce significant trade-offs in model efficiency or inference speed. Comparisons with standard embedding refinement techniques highlighted that structured manifold constraints provided a direct mechanism for improving representation quality without requiring additional gradient-based optimization. Perplexity evaluations confirmed that the adjustments did not negatively impact sequence coherence, further validating the effectiveness of the proposed approach.
> 
> [TITLE2] Resource-Efficient Adaptation of Large Language Models for Text Embeddings via Prompt Engineering and Contrastive Fine-tuning
> [TEXT2]
> Resource-Efficient Adaptation of Large Language Models for Text Embeddings via Prompt Engineering and Contrastive Fine-tuning
> 
> Large Language Models (LLMs) have become a cornerstone in Natural Language Processing (NLP), achieving impressive performance in text generation. Their token-level representations capture rich, human-aligned semantics. However, pooling these vectors into a text embedding discards crucial information. Nevertheless, many non-generative downstream tasks, such as clustering, classification, or retrieval, still depend on accurate and controllable sentence- or document-level embeddings. We explore several adaptation strategies for pre-trained, decoder-only LLMs: (i) various aggregation techniques for token embeddings, (ii) task-specific prompt engineering, and (iii) text-level augmentation via contrastive fine-tuning. Combining these components yields competitive performance on the English clustering track of the Massive Text Embedding Benchmark (MTEB). An analysis of the attention map further shows that fine-tuning shifts focus from prompt tokens to semantically relevant words, indicating more effective compression of meaning into the final hidden state. Our experiments demonstrate that LLMs can be effectively adapted as text embedding models through a combination of prompt engineering and resource-efficient contrastive fine-tuning on synthetically generated positive pairs.
> 
> ===== P2R2C0763 =====
> [TITLE1] TULUN: Transparent and Adaptable Low-resource Machine Translation
> [TEXT1]
> TULUN: Transparent and Adaptable Low-resource Machine Translation
> 
> Machine translation (MT) systems that support low-resource languages often struggle on specialized domains. While researchers have proposed various techniques for domain adaptation, these approaches typically require model fine-tuning, making them impractical for non-technical users and small organizations. To address this gap, we propose Tulun, a versatile solution for terminology-aware translation, combining neural MT with large language model (LLM)-based post-editing guided by existing glossaries and translation memories. Our open-source web-based platform enables users to easily create, edit, and leverage terminology resources, fostering a collaborative human-machine translation process that respects and incorporates domain expertise while increasing MT accuracy. Evaluations show effectiveness in both real-world and benchmark scenarios: on medical and disaster relief translation tasks for Tetun and Bislama, our system achieves improvements of 16.90-22.41 ChrF++ points over baseline MT systems. Across six low-resource languages on the FLORES dataset, Tulun outperforms both standalone MT and LLM approaches, achieving an average improvement of 2.8 ChrF points over NLLB-54B.
> 
> [TITLE2] Compensating for Data with Reasoning: Low-Resource Machine Translation with LLMs
> [TEXT2]
> Compensating for Data with Reasoning: Low-Resource Machine Translation with LLMs
> 
> Large Language Models (LLMs) have demonstrated strong capabilities in multilingual machine translation, sometimes even outperforming traditional neural systems. However, previous research has highlighted the challenges of using LLMs, particularly with prompt engineering, for low-resource languages. In this work, we introduce Fragment-Shot Prompting, a novel in-context learning method that segments input and retrieves translation examples based on syntactic coverage, along with Pivoted Fragment-Shot, an extension that enables translation without direct parallel data. We evaluate these methods using GPT-3.5, GPT-4o, o1-mini, LLaMA-3.3, and DeepSeek-R1 for translation between Italian and two Ladin variants, revealing three key findings: (1) Fragment-Shot Prompting is effective for translating into and between the studied low-resource languages, with syntactic coverage positively correlating with translation quality; (2) Models with stronger reasoning abilities make more effective use of retrieved knowledge, generally produce better translations, and enable Pivoted Fragment-Shot to significantly improve translation quality between the Ladin variants; and (3) prompt engineering offers limited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release our code and the retrieval corpora.
> 
> ===== P2R2C0200 =====
> [TITLE1] Beyond Content Relevance: Evaluating Instruction Following in Retrieval Models
> [TEXT1]
> Beyond Content Relevance: Evaluating Instruction Following in Retrieval Models
> 
> Instruction-following capabilities in large language models (LLMs) have significantly progressed, enabling more complex user interactions through detailed prompts. However, retrieval systems have not matched these advances, most of them still relies on traditional lexical and semantic matching techniques that fail to fully capture user intent. Recent efforts have introduced instruction-aware retrieval models, but these primarily focus on intrinsic content relevance, which neglects the importance of customized preferences for broader document-level attributes. This study evaluates the instruction-following capabilities of various retrieval models beyond content relevance, including LLM-based dense retrieval and reranking models. We develop InfoSearch, a novel retrieval evaluation benchmark spanning six document-level attributes: Audience, Keyword, Format, Language, Length, and Source, and introduce novel metrics -- Strict Instruction Compliance Ratio (SICR) and Weighted Instruction Sensitivity Evaluation (WISE) to accurately assess the models' responsiveness to instructions. Our findings reveal that while reranking models generally surpass retrieval models in instruction following, they still face challenges in handling certain attributes. Moreover, although instruction fine-tuning and increased model size lead to better performance, most models fall short of achieving comprehensive instruction compliance as assessed by our benchmark.
> 
> [TITLE2] A Survey of Long-Document Retrieval in the PLM and LLM Era
> [TEXT2]
> A Survey of Long-Document Retrieval in the PLM and LLM Era
> 
> The proliferation of long-form documents presents a fundamental challenge to information retrieval (IR), as their length, dispersed evidence, and complex structures demand specialized methods beyond standard passage-level techniques. This survey provides the first comprehensive treatment of long-document retrieval (LDR), consolidating methods, challenges, and applications across three major eras. We systematize the evolution from classical lexical and early neural models to modern pre-trained (PLM) and large language models (LLMs), covering key paradigms like passage aggregation, hierarchical encoding, efficient attention, and the latest LLM-driven re-ranking and retrieval techniques. Beyond the models, we review domain-specific applications, specialized evaluation resources, and outline critical open challenges such as efficiency trade-offs, multimodal alignment, and faithfulness. This survey aims to provide both a consolidated reference and a forward-looking agenda for advancing long-document retrieval in the era of foundation models.
> 
> ===== P2R2C0718 =====
> [TITLE1] Contrastive Prompting Enhances Sentence Embeddings in LLMs through Inference-Time Steering
> [TEXT1]
> Contrastive Prompting Enhances Sentence Embeddings in LLMs through Inference-Time Steering
> 
> Extracting sentence embeddings from large language models (LLMs) is a practical direction, as it requires neither additional data nor fine-tuning. Previous studies usually focus on prompt engineering to guide LLMs to encode the core semantic information of the sentence into the embedding of the last token. However, the last token in these methods still encodes an excess of non-essential information, such as stop words, limiting its encoding capacity. To this end, we propose a Contrastive Prompting (CP) method that introduces an extra auxiliary prompt to elicit better sentence embedding. By contrasting with the auxiliary prompt, CP can steer existing prompts to encode the core semantics of the sentence, rather than non-essential information. CP is a plug-and-play inference-time intervention method that can be combined with various prompt-based methods. Extensive experiments on Semantic Textual Similarity (STS) tasks and downstream classification tasks demonstrate that our method can improve the performance of existing prompt-based methods across different LLMs. Our code will be released at this https URL.
> 
> [TITLE2] Beyond Averages: Learning with Annotator Disagreement in STS
> [TEXT2]
> Beyond Averages: Learning with Annotator Disagreement in STS
> 
> # Computer Science > Computation and Language
> # Title:Beyond Averages: Learning with Annotator Disagreement in STS
> By leveraging the disaggregated SemEval-2015 dataset (Soft-STS-15), this paper proposes and compares two disagreement-aware strategies that treat STS as an ordinal distribution prediction problem: a lightweight truncated Gaussian head for standard regression models, and a cross-encoder trained with a distance-aware objective, refined with temperature scaling. Results show improved performance in distance-based metrics, with the calibrated soft-label model proving best overall and notably more accurate on the most ambiguous pairs. This demonstrates that modeling disagreement benefits both calibration and ranking accuracy,
> Comments: | 7 pages. Published at EMNLP 2025 
> Subjects: | Computation and Language (cs.CL) 
> Cite as: | arXiv:2612.34377 [cs.CL] 
> (or arXiv:2612.34377v1 [cs.CL] for this version)  
>  https://doi.org/10.48550/arXiv.2612.34377
> Journal reference: | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35551-35557, 2025 
> Related DOI:  | https://doi.org/10.18653/v1/2025.emnlp-main.1800
> 
> ===== P2R2C0408 =====
> [TITLE1] The underlying structures of self-attention: symmetry, directionality, and emergent dynamics in Transformer training
> [TEXT1]
> The underlying structures of self-attention: symmetry, directionality, and emergent dynamics in Transformer training
> 
> Self-attention is essential to Transformer architectures, yet how information is embedded in the self-attention matrices and how different objective functions impact this process remains unclear. We present a mathematical framework to analyze self-attention matrices by deriving the structures governing their weight updates. Using this framework, we demonstrate that bidirectional training induces symmetry in the weight matrices, while autoregressive training results in directionality and column dominance. Our theoretical findings are validated across multiple Transformer models - including ModernBERT, GPT, LLaMA3, and Mistral - and input modalities like text, vision, and audio. Finally, we apply these insights by showing that symmetric initialization improves the performance of encoder-only models on language tasks. This mathematical analysis offers a novel theoretical perspective on how information is embedded through self-attention, thereby improving the interpretability of Transformer models.
> 
> [TITLE2] Filtering with Self-Attention and Storing with MLP: One-Layer Transformers Can Provably Acquire and Extract Knowledge
> [TEXT2]
> Filtering with Self-Attention and Storing with MLP: One-Layer Transformers Can Provably Acquire and Extract Knowledge
> 
> Modern large language models excel in knowledge-intensive tasks, yet how transformers acquire (store) knowledge during pre-training and extract (retrieve) it during post-fine-tuning inference remains theoretically opaque. While prior theoretical work has begun to investigate these questions through the analysis of training dynamics, such studies are limited to single-layer, attention-only architectures. However, most existing studies suggest that MLPs are the most contributing components for storing knowledge in transformer-based language models. Meanwhile, our empirical investigations reveal that such simplified models, when trained using standard next-token prediction objectives, may be incapable of acquiring or extracting factual knowledge. To overcome this limitation, we introduce a tractable one-layer transformer framework that crucially incorporates both self-attention and MLP modules. By tracking its gradient dynamics, we establish convergence and generalization guarantees that illuminate the ability of knowledge acquisition and extraction. We prove that 1) Transformers can achieve near-optimal training loss during pre-training, signifying effective knowledge acquisition; 2) With a large fine-tuning dataset and specific data multiplicity conditions met, transformers can achieve low generalization error when tested on factual knowledge learned during pre-training but not reinforced during the fine-tuning, indicating successful knowledge extraction; 3) When the conditions are not satisfied, transformers exhibit high generalization loss, resulting in hallucinations. Our analysis includes both full fine-tuning and low-rank fine-tuning. Furthermore, our analysis offers theoretical insights into several pertinent empirical phenomena, such as the role of learning rate schedules. Experiments on synthetic and real-world PopQA datasets with GPT-2 and Llama-3.2-1B validate our results.
> 
> ===== P2R2C0459 =====
> [TITLE1] Control Illusion: The Failure of Instruction Hierarchies in Large Language Models
> [TEXT1]
> Control Illusion: The Failure of Instruction Hierarchies in Large Language Models
> 
> Large language models (LLMs) are increasingly deployed with hierarchical instruction schemes, where certain instructions (e.g., system-level directives) are expected to take precedence over others (e.g., user messages). Yet, we lack a systematic understanding of how effectively these hierarchical control mechanisms work. We introduce a systematic evaluation framework based on constraint prioritization to assess how well LLMs enforce instruction hierarchies. Our experiments across six state-of-the-art LLMs reveal that models struggle with consistent instruction prioritization, even for simple formatting conflicts. We find that the widely-adopted system/user prompt separation fails to establish a reliable instruction hierarchy, and models exhibit strong inherent biases toward certain constraint types regardless of their priority designation. Interestingly, we also find that societal hierarchy framings (e.g., authority, expertise, consensus) show stronger influence on model behavior than system/user roles, suggesting that pretraining-derived social structures function as latent behavioral priors with potentially greater impact than post-training guardrails.
> 
> [TITLE2] Self-Adaptive Cognitive Debiasing for Large Language Models in Decision-Making
> [TEXT2]
> Self-Adaptive Cognitive Debiasing for Large Language Models in Decision-Making
> 
> Large language models (LLMs) have shown potential in supporting decision-making applications, particularly as personal assistants in the financial, healthcare, and legal domains. While prompt engineering strategies have enhanced the capabilities of LLMs in decision-making, cognitive biases inherent to LLMs present significant challenges. Cognitive biases are systematic patterns of deviation from norms or rationality in decision-making that can lead to the production of inaccurate outputs. Existing cognitive bias mitigation strategies assume that input prompts only contain one type of cognitive bias, limiting their effectiveness in more challenging scenarios involving multiple cognitive biases. To fill this gap, we propose a cognitive debiasing approach, self-adaptive cognitive debiasing (SACD), that enhances the reliability of LLMs by iteratively refining prompts. Our method follows three sequential steps - bias determination, bias analysis, and cognitive debiasing - to iteratively mitigate potential cognitive biases in prompts. We evaluate SACD on finance, healthcare, and legal decision-making tasks using both open-weight and closed-weight LLMs. Compared to advanced prompt engineering methods and existing cognitive debiasing techniques, SACD achieves the lowest average bias scores in both single-bias and multi-bias settings.
> 
> ===== P2R2C0492 =====
> [TITLE1] How Well do LLMs Compress Their Own Chain-of-Thought? A Token Complexity Approach
> [TEXT1]
> How Well do LLMs Compress Their Own Chain-of-Thought? A Token Complexity Approach
> 
> Chain-of-thought prompting has emerged as a powerful technique for enabling large language models (LLMs) to solve complex reasoning tasks. However, these reasoning chains can be verbose, raising concerns about efficiency. In response, recent works have sought to decrease response lengths through simple prompting strategies (e.g. 'be concise'). In this work, we conduct the first systematic study of the relationship between reasoning length and model performance across a diverse range of compression instructions (e.g. 'use 10 words or less' or 'remove all punctuation'). In doing so, we discover a universal tradeoff between reasoning length and accuracy that persists across even very distinct reasoning chains. We demonstrate that this tradeoff emerges from a sharp threshold behavior at the question level: each task has an intrinsic 'token complexity' - a minimal number of tokens required for successful problem-solving. We show how token complexity enables us to compute information-theoretic limits on the accuracy-compression tradeoff, and find that prompt-based compression strategies operate far from these theoretical limits. This suggests there may be significant room for improvement and our framework provides a benchmark to help researchers evaluate progress in reasoning efficiency. Our work also highlights the importance of adaptive compression -- giving shorter responses for easier questions -- and we show that token complexity is a useful tool for measuring this capability.
> 
> [TITLE2] Chain-of-Thought Tokens are Computer Program Variables
> [TEXT2]
> Chain-of-Thought Tokens are Computer Program Variables
> 
> Chain-of-thoughts (CoT) requires large language models (LLMs) to generate intermediate steps before reaching the final answer, and has been proven effective to help LLMs solve complex reasoning tasks. However, the inner mechanism of CoT still remains largely unclear. In this paper, we empirically study the role of CoT tokens in LLMs on two compositional tasks: multi-digit multiplication and dynamic programming. While CoT is essential for solving these problems, we find that preserving only tokens that store intermediate results would achieve comparable performance. Furthermore, we observe that storing intermediate results in an alternative latent form will not affect model performance. We also randomly intervene some values in CoT, and notice that subsequent CoT tokens and the final answer would change correspondingly. These findings suggest that CoT tokens may function like variables in computer programs but with potential drawbacks like unintended shortcuts and computational complexity limits between tokens. The code and data are available at this https URL.
> 
> ===== P2R2C0820 =====
> [TITLE1] Chain-of-Code Collapse: Reasoning Failures in LLMs via Adversarial Prompting in Code Generation
> [TEXT1]
> Chain-of-Code Collapse: Reasoning Failures in LLMs via Adversarial Prompting in Code Generation
> 
> Large Language Models (LLMs) have achieved remarkable success in tasks requiring complex reasoning, such as code generation, mathematical problem solving, and algorithmic synthesis -- especially when aided by reasoning tokens and Chain-of-Thought prompting. Yet, a core question remains: do these models truly reason, or do they merely exploit shallow statistical patterns? In this paper, we introduce Chain-of-Code Collapse, where we systematically investigate the robustness of reasoning LLMs by introducing a suite of semantically faithful yet adversarially structured prompt perturbations. Our evaluation -- spanning 700 perturbed code generations derived from LeetCode-style problems -- applies transformations such as storytelling reframing, irrelevant constraint injection, example reordering, and numeric perturbation. We observe that while certain modifications severely degrade performance (with accuracy drops up to -42.1%), others surprisingly improve model accuracy by up to 35.3%, suggesting sensitivity not only to semantics but also to surface-level prompt dynamics. These findings expose the fragility and unpredictability of current reasoning systems, underscoring the need for more principles approaches to reasoning alignments and prompting robustness. We release our perturbation datasets and evaluation framework to promote further research in trustworthy and resilient LLM reasoning.
> 
> [TITLE2] CoT-Evo: Evolutionary Distillation of Chain-of-Thought for Scientific Reasoning
> [TEXT2]
> CoT-Evo: Evolutionary Distillation of Chain-of-Thought for Scientific Reasoning
> 
> While chain-of-thought (CoT) distillation from advanced large language models (LLMs) has proven effective in general reasoning tasks, it struggles in scientific domains where even advanced models often produce incorrect or superficial reasoning due to high complexity and specialized knowledge requirements. Directly distilling from such flawed outputs results in low-quality training data and limits the performance of smaller student models. To overcome this, we propose CoT-Evo, an evolutionary CoT distillation framework. It begins by constructing a diverse pool of reasoning trajectories from multiple LLM thinkers, enriches them with automatically retrieved domain knowledge, and iteratively refines the trajectories using novelty-driven selection, reflective recombination and mutation. The refinement is guided by a fitness function that evaluates answer correctness, coherence, and effective knowledge utilization. This results in a high-quality CoT dataset tailored for scientific reasoning. We employ this evolved dataset to fine-tune a compact model, which achieves state-of-the-art performance on scientific reasoning benchmarks. Our work establishes a scalable approach to synthesizing high-fidelity scientific reasoning data from diverse and fallible LLMs.
> 
> ===== P2R2C0083 =====
> [TITLE1] Modelling Multimodal Integration in Human Concept Processing with Vision-Language Models
> [TEXT1]
> Modelling Multimodal Integration in Human Concept Processing with Vision-Language Models
> 
> Text representations from language models have proven remarkably predictive of human neural activity involved in language processing, with the recent transformer-based models outperforming previous architectures in downstream tasks and prediction of brain responses. However, the word representations learnt by language-only models may be limited in that they lack sensory information from other modalities, which several cognitive and neuroscience studies showed to be reflected in human meaning representations. Here, we leverage current pre-trained vision-language models (VLMs) to investigate whether the integration of visuo-linguistic information they operate leads to representations that are more aligned with human brain activity than those obtained by models trained with language-only input. We focus on fMRI responses recorded while participants read concept words in the context of either a full sentence or a picture. Our results reveal that VLM representations correlate more strongly than those by language-only models with activations in brain areas functionally related to language processing. Additionally, we find that transformer-based vision-language encoders -- e.g., LXMERT and VisualBERT -- yield more brain-aligned representations than generative VLMs, whose autoregressive abilities do not seem to provide an advantage when modelling single words. Finally, our ablation analyses suggest that the high brain alignment achieved by some of the VLMs we evaluate results from semantic information acquired specifically during multimodal pretraining as opposed to being already encoded in their unimodal modules. Altogether, our findings indicate an advantage of multimodal models in predicting human brain activations, which reveals that modelling language and vision integration has the potential to capture the multimodal nature of human concept representations.
> 
> [TITLE2] Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization
> [TEXT2]
> Guided Query Refinement: Multimodal Hybrid Retrieval with Test-Time Optimization
> 
> Multimodal encoders have pushed the boundaries of visual document retrieval, matching textual query tokens directly to image patches and achieving state-of-the-art performance on public benchmarks. Recent models relying on this paradigm have massively scaled the sizes of their query and document representations, presenting obstacles to deployment and scalability in real-world pipelines. Furthermore, purely vision-centric approaches may be constrained by the inherent modality gap still exhibited by modern vision-language models. In this work, we connect these challenges to the paradigm of hybrid retrieval, investigating whether a lightweight dense text retriever can enhance a stronger vision-centric model. Existing hybrid methods, which rely on coarse-grained fusion of ranks or scores, fail to exploit the rich interactions within each model's representation space. To address this, we introduce Guided Query Refinement (GQR), a novel test-time optimization method that refines a primary retriever's query embedding using guidance from a complementary retriever's scores. Through extensive experiments on visual document retrieval benchmarks, we demonstrate that GQR allows vision-centric models to match the performance of models with significantly larger representations, while being up to 14x faster and requiring 54x less memory. Our findings show that GQR effectively pushes the Pareto frontier for performance and efficiency in multimodal retrieval. We release our code at this https URL
> 
> ===== P2R2C0994 =====
> [TITLE1] Intuition-Guided Latent Reasoning for LLM-Based Recommendation
> [TEXT1]
> Intuition-Guided Latent Reasoning for LLM-Based Recommendation
> 
> Large Language Models (LLMs) have demonstrated impressive reasoning capabilities in complex problem-solving tasks, motivating their use for preference reasoning in recommender systems. Latent reasoning, which operates in continuous hidden spaces rather than discrete tokens, has recently emerged as a promising paradigm for LLM-based recommendation. However, existing methods often start from unconstrained reasoning points, where hidden representations are misaligned with target item embeddings, leading to suboptimal reasoning trajectories.
> Inspired by cognitive neuroscience, which suggests that human multi-step reasoning is guided by intuition as a latent prior, we propose \emph{IntuRec}, a two-stage framework that anchors latent reasoning with \emph{recommendation intuition}. In the extraction stage, the LLM-based recommender generates a top- candidate set based on users' histories as the source of intuition. In the injection stage, the candidate set is transformed into a preference-aligned intuition embedding using self- and cross-attention mechanisms, which initializes the reasoning start point and guides subsequent latent reasoning. By providing a semantically grounded starting point, IntuRec efficiently explores the preference space along more accurate reasoning trajectories. Extensive experiments on multiple real-world datasets demonstrate that IntuRec consistently outperforms state-of-the-art baselines. We release our code at this https URL.
> 
> [TITLE2] Say What You Want, Skip What You Don't: Steering Generative Recommenders via Decoupled Reading and Descendant Look-Ahead
> [TEXT2]
> Say What You Want, Skip What You Don't: Steering Generative Recommenders via Decoupled Reading and Descendant Look-Ahead
> 
> Generative recommenders decode items as semantic IDs (SIDs) from interaction history, yet users often express immediate preferences in natural language, including negations and mixed requests like "something lighthearted, no politics." Fine-tuning the recommender on such requests causes request misreading: in diagnostic probes, polarity accuracy on held-out negation idioms falls from 67.6% to 40.0%, and single-polarity controllers cannot express mixed constraints. We propose ReqSteer, which keeps the recommender frozen and delegates parsing to a Compositional Request Reader scoring attributes and constraint count via textual entailment. Because SIDs form a finite catalog trie, Cumulative Descendant Look-Ahead aggregates over real descendant items so compliant candidates survive early beam pruning, while Co-Visitation History Support addresses user-agnostic tie-breaking. Under cross-annotation and dual-threshold evaluation on MIND, Beauty, and ML-25M, ReqSteer attains the highest positive satisfaction among frozen-backbone controllers in all three domains, outperforms a backbone-retrained controller sharing the same Reader on every ML-25M request metric and every Beauty ranking metric, improves joint satisfaction across all six MIND dual-condition groups, and transfers across five backbones and two domains without retraining.

---

## 顾问答复

```json
[
  {"pair_id":"P2R2C0551","related":false,"connection":"无具体连接","reason":"同属检索评估但分别针对多条件查询和低精度并列，问题不同。"},
  {"pair_id":"P2R2C0987","related":false,"connection":"无具体连接","reason":"仅共享代码生成/LLM，具体任务与机制不同。"},
  {"pair_id":"P2R2C0451","related":true,"connection":"均针对RAG输出不忠实，分别抑制内部知识主导的FFN与微调抵抗不完美检索引发的幻觉。","reason":"同一RAG忠实性问题，不同缓解机制。"},
  {"pair_id":"P2R2C0802","related":false,"connection":"无具体连接","reason":"同属RAG/QA但应用场景与核心问题不同。"},
  {"pair_id":"P2R2C0336","related":false,"connection":"无具体连接","reason":"仅同属多语言QA基准，任务与评价对象不同。"},
  {"pair_id":"P2R2C0386","related":false,"connection":"无具体连接","reason":"仅共享LLM表示/嵌入宽泛主题，目标不同。"},
  {"pair_id":"P2R2C0763","related":true,"connection":"均研究低资源机器翻译，分别用术语表/翻译记忆引导LLM后编辑与片段检索提示提升质量。","reason":"同一低资源MT任务的不同增强机制。"},
  {"pair_id":"P2R2C0200","related":false,"connection":"无具体连接","reason":"同属检索但一为指令遵循评估，一为长文档综述。"},
  {"pair_id":"P2R2C0718","related":true,"connection":"均针对STS任务，前者改进LLM句子嵌入表示，后者建模标注者分歧以优化相似度预测。","reason":"同一STS任务上的表示改进与标签分歧建模互补。"},
  {"pair_id":"P2R2C0408","related":false,"connection":"无具体连接","reason":"都分析Transformer自注意力，但矩阵结构与知识获取问题不同。"},
  {"pair_id":"P2R2C0459","related":false,"connection":"无具体连接","reason":"同涉LLM约束/偏差，但指令层级与认知去偏问题不同。"},
  {"pair_id":"P2R2C0492","related":true,"connection":"均考察CoT令牌对推理的必要性，前者度量最小token复杂度，后者发现仅中间结果令牌关键。","reason":"同一CoT令牌信息角色问题的互补发现。"},
  {"pair_id":"P2R2C0820","related":false,"connection":"无具体连接","reason":"都涉及CoT推理，但对抗代码生成与科学推理蒸馏不同。"},
  {"pair_id":"P2R2C0083","related":false,"connection":"无具体连接","reason":"都涉及VLM，但脑活动预测与视觉文档检索不同。"},
  {"pair_id":"P2R2C0994","related":true,"connection":"均研究推荐生成中的偏好引导，分别以历史候选直觉嵌入和自然语言请求解析来控制生成。","reason":"同一推荐偏好引导问题的不同控制机制。"}
]
```
