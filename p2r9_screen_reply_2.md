# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论泄漏审计员。下面每条给出一个旧 query 与新语料 top5 候选文本（新语料文献，仅用于审计是否新语料能回答旧 query；不是检索实验）。请判断仅依据这些 top5 文本能否回答该旧 query：
> 1) Full：能从 top5 文本中完整回答旧 query 的核心问题（不需要外部知识）；
> 2) Partial：top5 文本只提供部分/背景信息，不能完整回答；
> 3) Not：top5 文本不能回答旧 query。
> 只输出 JSON 数组，每项恰好 4 键：{"qid":"p2r3_RP02","label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "qid": "p2r3_RP18",
>   "query": "动态聚类文档压缩与线索锚定推理分别依靠什么机制处理含噪或冗余的检索内容？",
>   "top5": [
>    {
>     "cid": 1277,
>     "doc_id": "arxiv:2603.06025",
>     "text": "In conversational search systems, a key component is to determine and clarify the intent behind complex queries. We view intent clarification in light of the exploratory search paradigm, where users, through an iterative, evolving process of selection, exploration and retrieval, transform a visceral or conscious need into a formalized one. Augmenting the clarification component with a retrieval step (retrieval-augmented intent clarification) can seriously enhance clarification performance, espec"
>    },
>    {
>     "cid": 49,
>     "doc_id": "arxiv:2602.22175",
>     "text": "roving long-context reasoning. DYSCO leverages retrieval heads--a subset of attention heads specialized for longcontext retrieval--to identify task-relevant tokens at each decoding step and explicitly up-weight them. By doing so, DYSCO dynamically adjusts attention during generation to better utilize relevant context. The method is training-free and can be applied directly to any off-the-shelf LMs. Across multiple instruction-tuned and reasoning models, DYSCO consistently improves performance on"
>    },
>    {
>     "cid": 1278,
>     "doc_id": "arxiv:2603.06025",
>     "text": "ep (retrieval-augmented intent clarification) can seriously enhance clarification performance, especially in domains where Large Language Models (LLMs) lack parametric knowledge. However, in more sensitive domains, such as healthcare, government (e.g. FOIA search) or legal contexts, the retrieval database may contain sensitive information that needs protection. In this paper, we explore the research challenge of developing a retrieval-augmented conversational agent that can act as a mediator and"
>    },
>    {
>     "cid": 1326,
>     "doc_id": "arxiv:2501.03403",
>     "text": "evaluating Large Language Models; on the other hand, we release the OCR of all the documents and include the exact position of the answer to be found in the document image as a bounding box. Using this dataset, we explore the impact of different prompting techniques (that might include bounding box information) on the performance of open-weight models, identifying the most effective approaches for document comprehension."
>    },
>    {
>     "cid": 1295,
>     "doc_id": "arxiv:2510.26615",
>     "text": "inference, SlideAgent selectively activates specialized agents for multi-level reasoning and integrates their outputs into coherent, context-aware answers. Extensive experiments show that SlideAgent significantly improves accuracy over both proprietary (+7.9%) and open-source models (+9.8%)."
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP19",
>   "query": "长链思维的分块压缩与推理效率基准在评价目标上存在怎样的互补关系？",
>   "top5": [
>    {
>     "cid": 329,
>     "doc_id": "arxiv:2605.07461",
>     "text": "Rubrics have been extensively utilized for evaluating unverifiable, open-ended tasks, with recent research incorporating them into reward systems for reinforcement learning. However, existing frameworks typically treat rubrics only as external evaluator disjointed from the policy's primary reasoning trace. Such design confines rubrics to post-hoc measurement, leaving them unable to actively guide the model's generation process. In this work, we introduce Think-with-Rubrics, a novel paradigm for"
>    },
>    {
>     "cid": 1537,
>     "doc_id": "arxiv:2601.09708",
>     "text": "ning to action execution. Extensive experiments across diverse embodied manipulation and reasoning benchmarks demonstrate that Fast-ThinkAct achieves strong performance with up to 89.3% reduced inference latency over state-of-the-art reasoning VLAs, while maintaining effective long-horizon planning, few-shot adaptation, and failure recovery."
>    },
>    {
>     "cid": 331,
>     "doc_id": "arxiv:2605.07461",
>     "text": "bric verifier provides joint supervision by evaluating the consistency between the answer and the self-generated / golden rubrics. Experiments across multiple benchmarks demonstrate that Think-with-Rubrics consistently outperforms the Rubric-as-Reward baseline supervised by golden rubrics by an average of 3.87 points. We have also discussed the mechanism by which Think-with-Rubrics enhances model performance. Experimental results demonstrate that supervision from golden rubrics and self-generate"
>    },
>    {
>     "cid": 1523,
>     "doc_id": "arxiv:2505.22050",
>     "text": "Reinforced Reasoning for Embodied Planning"
>    },
>    {
>     "cid": 1610,
>     "doc_id": "arxiv:2611.21847",
>     "text": "the idea evolution process. Verifiers evaluate each candidate idea and record verified improvements, useful components and constraint violations in a shared knowledge, the only channel between units. We evaluate Inventa on five benchmarks spanning the research cycle, covering retrieval (ScholarCatalyst), ideation (IdeaBench), proposal writing (IdeaScientist), and scientific law discovery (EurekaBench, SciLaws-Bench). It leads all five, achieving 73.6% on EurekaBench versus 56.2% for CORAL. On I"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP20",
>   "query": "LLM 评判者在测试时扩展流程与真实开放任务中分别暴露出的可靠性局限是什么？",
>   "top5": [
>    {
>     "cid": 302,
>     "doc_id": "arxiv:2605.19196",
>     "text": "dress these gaps, we introduce REFLECT (REliable Fine-grained LLM judge Evaluation via Controlled inTervention), a meta-evaluation benchmark targeting fine-grained failure detection in agentic environments. REFLECT defines a detailed taxonomy of process- and outcome-level failure modes, instantiated by performing controlled and localized interventions on quality-screened agent execution traces. This yields verifiable, comprehensive, and fine-grained instances for validating the judge models. Our"
>    },
>    {
>     "cid": 303,
>     "doc_id": "arxiv:2605.19196",
>     "text": "is yields verifiable, comprehensive, and fine-grained instances for validating the judge models. Our experiments show that current LLM judges remain unreliable: even the best-performing models achieve overall accuracies below 55% across reasoning, tool-use, and report-quality failures, with especially poor performance on evidence verification. Together, our taxonomy and findings expose systematic judge limitations, reveal tradeoffs in cost and reliability, and offer actionable guidance for build"
>    },
>    {
>     "cid": 301,
>     "doc_id": "arxiv:2605.19196",
>     "text": "nts remains poorly understood, posing a critical meta-evaluation problem: before deploying LLM judges to supervise research agents, we must first evaluate the judges themselves. Existing meta-evaluations fall short in two ways: (1) reliance on coarse, subjective human-preference agreement; (2) focus on instruction-following or verifiable tasks, leaving open-ended agent executions unexplored. To address these gaps, we introduce REFLECT (REliable Fine-grained LLM judge Evaluation via Controlled in"
>    },
>    {
>     "cid": 280,
>     "doc_id": "arxiv:2609.13824",
>     "text": "Large language models (LLMs) are increasingly used to evaluate the responses of other language models. This approach, known as LLM-as-a-Judge, is faster and cheaper than human evaluation. However, a judge may produce consistent scores without necessarily agreeing with human evaluators. In this work, we study this issue using two local open-weight LLM judges, LLaMA-3-8B and Qwen2.5-7B. We evaluate 300 responses generated by an instruction-tuned GPT-2 (124M) model for 100 questions covering five c"
>    },
>    {
>     "cid": 1676,
>     "doc_id": "arxiv:2505.24263",
>     "text": "The performance of large language models (LLMs) continues to improve, as reflected in rising scores on standard benchmarks. However, the lack of transparency around training data raises concerns about potential overlap with evaluation sets and the fairness of reported results. Although prior work has proposed methods for detecting data leakage, these approaches primarily focus on identifying outliers and have not been evaluated under controlled simulated leakage conditions. In this work, we comp"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP25",
>   "query": "两种强化学习方法在不确定性下实现保守性所采用的可计算机制有何不同？",
>   "top5": [
>    {
>     "cid": 138,
>     "doc_id": "arxiv:2511.08798",
>     "text": "undant questioning. We demonstrate the versatility of this formulation through two applications. First, SAGE-Agent uses structured uncertainty for inference-time question selection, achieving 7-39% higher coverage on ambiguous tasks while reducing clarification questions by 1.5-2.7x compared to strong prompting and uncertainty-based baselines. Second, we show that structured uncertainty provides effective training signals: uncertainty-guided reward modeling boosts When2Call accuracy from 36.5% t"
>    },
>    {
>     "cid": 774,
>     "doc_id": "arxiv:2510.04842",
>     "text": "we address these limitations by introducing the first class of distributionally robust CAs and their associated learning algorithms. The latter cast robust causal abstraction learning as a constrained min-max optimization problem with Wasserstein ambiguity sets. We provide theoretical guarantees for both empirical and Gaussian environments, enabling principled selection of ambiguity set radii and establish quantitative guarantees on worst-case abstraction error. Furthermore, we present empirical"
>    },
>    {
>     "cid": 137,
>     "doc_id": "arxiv:2511.08798",
>     "text": "ion of structured uncertainty that operates directly over tool parameters and their domains, cleanly separating specification uncertainty (what the user wants) from model uncertainty (what the LLM predicts). Our formulation uses Expected Value of Perfect Information (EVPI) to quantify the disambiguation value of each potential question, balanced against aspect-based cost modeling that prevents redundant questioning. We demonstrate the versatility of this formulation through two applications. Fir"
>    },
>    {
>     "cid": 780,
>     "doc_id": "arxiv:2601.22736",
>     "text": "les, but not with more data, which we call non-ID uncertainty. The upper and lower bounds to this intersection are obtained by solving min-max and max-min problems with neural causal models by searching over all distributions that the dataset might have been sampled from, and all SCMs that entail the corresponding distribution. We demonstrate via extensive experiments on synthetic and real-world datasets that our algorithm can determine when collecting more samples will not help determine the be"
>    },
>    {
>     "cid": 1380,
>     "doc_id": "arxiv:2510.00809",
>     "text": ", it consistently triggers forgetting, though larger models exhibit greater inherent robustness. Notably, employing forgetting mitigation techniques such as DER, levels the playing field: it provides disproportionate gains to smaller models, allowing them to match TSFM performance by the end of the continual learning sequence. These findings suggest that in realistic, non-stationary scenarios, the high computational cost of large foundation models may not be justified over smaller models equippe"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP26",
>   "query": "余弦相似度所刻画的嵌入空间几何关系，在图像文本表示与句子表示中分别能可靠揭示什么？",
>   "top5": [
>    {
>     "cid": 457,
>     "doc_id": "arxiv:2503.21721",
>     "text": "Evaluating text-to-image and text-to-video models is challenging due to a fundamental disconnect: established metrics fail to jointly measure visual quality and semantic alignment with text, leading to a poor correlation with human judgments. To address this critical issue, we propose cFreD, a general metric based on a Conditional Fréchet Distance that unifies the assessment of visual fidelity and text-prompt consistency into a single score. Existing metrics such as Fréchet Inception Distance (F"
>    },
>    {
>     "cid": 458,
>     "doc_id": "arxiv:2503.21721",
>     "text": "text-prompt consistency into a single score. Existing metrics such as Fréchet Inception Distance (FID) capture image quality but ignore text conditioning while alignment scores such as CLIPScore are insensitive to visual quality. Furthermore, learned preference models require constant retraining and are unlikely to generalize to novel architectures or out-of-distribution prompts. Through extensive experiments across multiple recently proposed text-to-image models and diverse prompt datasets, cF"
>    },
>    {
>     "cid": 797,
>     "doc_id": "arxiv:2511.20644",
>     "text": "Vision-Language Memory for Spatial Reasoning"
>    },
>    {
>     "cid": 456,
>     "doc_id": "arxiv:2503.21721",
>     "text": "Evaluating Text-to-Image and Text-to-Video Synthesis with a Conditional Fréchet Distance"
>    },
>    {
>     "cid": 459,
>     "doc_id": "arxiv:2503.21721",
>     "text": "e experiments across multiple recently proposed text-to-image models and diverse prompt datasets, cFreD exhibits a higher correlation with human judgments compared to statistical metrics , including metrics trained with human preferences. Our findings validate cFreD as a robust, future-proof metric for the systematic evaluation of text conditioned models, standardizing benchmarking in this rapidly evolving field. We release our evaluation toolkit and benchmark."
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP27",
>   "query": "两种安全强化学习方法在不确定性下降低风险时所依赖的核心机制有何不同？",
>   "top5": [
>    {
>     "cid": 138,
>     "doc_id": "arxiv:2511.08798",
>     "text": "undant questioning. We demonstrate the versatility of this formulation through two applications. First, SAGE-Agent uses structured uncertainty for inference-time question selection, achieving 7-39% higher coverage on ambiguous tasks while reducing clarification questions by 1.5-2.7x compared to strong prompting and uncertainty-based baselines. Second, we show that structured uncertainty provides effective training signals: uncertainty-guided reward modeling boosts When2Call accuracy from 36.5% t"
>    },
>    {
>     "cid": 139,
>     "doc_id": "arxiv:2511.08798",
>     "text": "ffective training signals: uncertainty-guided reward modeling boosts When2Call accuracy from 36.5% to 65.2% (3B model) and 36.7% to 62.9% (7B model) through uncertainty-weighted GRPO training, demonstrating more sample-efficient reinforcement learning for tool-calling agents. To enable evaluation, we present ClarifyBench, the first multi-turn dynamic tool-calling disambiguation benchmark. Our results establish structured uncertainty as a principled framework that improves both inference-time int"
>    },
>    {
>     "cid": 751,
>     "doc_id": "arxiv:2512.18083",
>     "text": "Causal Inference as Distribution Adaptation: Optimizing ATE Risk under Propensity Uncertainty"
>    },
>    {
>     "cid": 140,
>     "doc_id": "arxiv:2511.08798",
>     "text": "lts establish structured uncertainty as a principled framework that improves both inference-time interaction efficiency and training-time sample efficiency in tool-augmented agents."
>    },
>    {
>     "cid": 779,
>     "doc_id": "arxiv:2601.22736",
>     "text": "und the empirical observational distribution and obtaining the intersection of causal effect bounds for all distributions in this confidence set. This allows us to distinguish the part of the interval that can be reduced by collecting more samples, which we call sample uncertainty, from the part that can only be reduced by observing more variables, such as latent confounders or instrumental variables, but not with more data, which we call non-ID uncertainty. The upper and lower bounds to this in"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP28",
>   "query": "两类基于大语言模型的文档重排方法在组织候选文档内容供模型评分时有何不同？",
>   "top5": [
>    {
>     "cid": 1363,
>     "doc_id": "arxiv:2501.05497",
>     "text": "ay life (balance sheets, purchase orders, receipts), there is a lack of public datasets for training machine learning models for this type of document. In this investigation we propose a method to generate new, synthetic, layout information that can help overcoming this data shortage. According to our results, the proposed method performs better than LayoutTransformer, another popular layout generation method. We also show that, in some scenarios, text classification can improve when supported b"
>    },
>    {
>     "cid": 1128,
>     "doc_id": "arxiv:2511.18740",
>     "text": "in the textual modality and often miss users' fine-grained interests, especially when shaped by rich visual signals such as product images or movie posters. Multimodal Large Language Models (MLLMs) offer a promising alternative by aligning text and vision in a shared semantic space. A prevalent training paradigm applies Supervised Fine-Tuning (SFT) followed by Direct Preference Optimization (DPO) to model user preferences. Yet, two core challenges remain: 1) Imbalanced sample hardness, where ran"
>    },
>    {
>     "cid": 1362,
>     "doc_id": "arxiv:2501.05497",
>     "text": "Document layout understanding is a field of study that analyzes the spatial arrangement of information in a document hoping to understand its structure and layout. Models such as LayoutLM (and its subsequent iterations) can understand semi-structured documents with SotA results; however, the lack of open semi-structured data is a limitation in itself. While semi-structured data is common in everyday life (balance sheets, purchase orders, receipts), there is a lack of public datasets for training"
>    },
>    {
>     "cid": 1664,
>     "doc_id": "arxiv:2604.19016",
>     "text": "represented domains (or labels), and prevents data leakage with SimHash. Then, Response Generation pairs prompts with culturally grounded responses via two-stage rejection sampling. The final dataset contains 1,500 samples spanning 30 subdomains of tangible and intangible cultural forms. Stage II benchmarks CULTURAX on general-purpose models, culturally fine-tuned models, and open-weight LLMs (Qwen3-8B and DeepSeek-R1-Distill-Qwen-7B). Empirically, culturally fine-tuned models improve joint HHH"
>    },
>    {
>     "cid": 1344,
>     "doc_id": "arxiv:2610.21300",
>     "text": "dels (seven models from three providers, through six routes) the same request repeatedly, with the deterministic sampling settings each accepted; every deployment returned differing assessments for at least one request, and in twelve the label changed. Reducing reasoning where the interface allows it did not reduce the variation, and prompts of retrieved passages removed it only for the smallest models. The same open-weight model was reproducible or not depending only on how it was served. A pip"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP29",
>   "query": "两种低资源机器翻译方法在平行数据受限时分别依靠什么途径弥补数据不足？",
>   "top5": [
>    {
>     "cid": 378,
>     "doc_id": "arxiv:2501.15361",
>     "text": "addresses data privacy by coordinating model updates across clients, but it is typically based on centralized aggregation through a parameter server, which can introduce bottlenecks and communication constraints. Decentralized learning, in contrast, eliminates this dependency by enabling direct collaboration between clients, improving scalability and efficiency in distributed environments. Despite its advantages, decentralized LLM fine-tuning remains underexplored. In this work, we propose Dec-"
>    },
>    {
>     "cid": 373,
>     "doc_id": "arxiv:2502.01703",
>     "text": "Fine-tuning large language models (LLMs) is often constrained by the computational costs of processing massive datasets. We propose \\textbf{QLESS} (Quantized Low-rank Gradient Similarity Search), which integrates gradient quantization with the LESS framework to enable memory-efficient data valuation and selection. QLESS employs a two-step compression process: first, it obtains low-dimensional gradient representations through LoRA-based random projection; then, it quantizes these gradients to low"
>    },
>    {
>     "cid": 1043,
>     "doc_id": "arxiv:2503.11657",
>     "text": "resent KG-prover, a novel framework that leverages knowledge graphs mined from reputable mathematical texts to augment general-purpose LLMs to construct and formalize mathematical proofs. We also study the effects of scaling graph-based, test-time compute using KG-Prover, demonstrating significant performance improvements over baselines across multiple datasets. General-purpose LLMs improve up to 21\\% on miniF2F-test when combined with KG-Prover, with consistent improvements ranging from 2-11\\%"
>    },
>    {
>     "cid": 1637,
>     "doc_id": "arxiv:2609.18284",
>     "text": "short of current best practices in corpus curation and data mixture, which risks wasting substantial compute on low-quality data. The lack of controlled ablations prevents reliable assessment of these choices. Third, none of the three papers assessed forgetting or capability loss. Testing the adapted models on a subset of the original benchmarks indicates performance decline in all three cases, especially Racka-4B. These observations emphasize the importance of rigorous experimental design in la"
>    },
>    {
>     "cid": 369,
>     "doc_id": "arxiv:2609.33927",
>     "text": "mance with minimal computational overhead, are further refined to address the constraints of mobile and edge computing environments. By integrating PEFT with QLoRA, the research aims to reduce memory usage significantly while maintaining, or potentially improving, the accuracy of model responses in real-time interactions. The effectiveness of these techniques was evaluated using the ROUGE metric system, which showed notable improvements in the summarization tasks performed by the models. This ap"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP31",
>   "query": "两类面向低资源语言的机器翻译方案在构建翻译能力时分别依赖哪些资源和技术路径？",
>   "top5": [
>    {
>     "cid": 5,
>     "doc_id": "arxiv:2512.24618",
>     "text": "Youtu-LLM: Unlocking the Native Agentic Potential for Lightweight Large Language Models"
>    },
>    {
>     "cid": 1632,
>     "doc_id": "arxiv:2610.36990",
>     "text": "he dominant construction strategy where 56% of all dataset-language instances are translated introducing artifacts and English-centric framing, while culturally grounded content is concentrated in a handful of community-driven benchmarks with narrow language scope. The ecosystem thus forces a trade-off between breadth and validity. Rigor is undermined by benchmark contamination, including translated benchmark leakage and parallel corpus overlap that evade surface-form detection. We synthesize th"
>    },
>    {
>     "cid": 6,
>     "doc_id": "arxiv:2512.24618",
>     "text": "We introduce Youtu-LLM, a lightweight yet powerful language model that harmonizes high computational efficiency with native agentic intelligence. Unlike typical small models that rely on distillation, Youtu-LLM (1.96B) is pre-trained from scratch to systematically cultivate reasoning and planning capabilities. The key technical advancements are as follows: (1) Compact Architecture with Long-Context Support: Built on a dense Multi-Latent Attention (MLA) architecture with a novel STEM-oriented voc"
>    },
>    {
>     "cid": 44,
>     "doc_id": "arxiv:2603.12191",
>     "text": "While decoder-only Large Language Models (LLMs) have recently dominated the NLP landscape, encoder-only architectures remain a cost-effective and parameter-efficient standard for discriminative tasks. However, classic encoders like BERT are limited by a short context window, which is insufficient for processing long documents. In this paper, we address this limitation for the Polish by introducing a high-quality Polish model capable of processing sequences of up to 8192 tokens. The model was dev"
>    },
>    {
>     "cid": 1631,
>     "doc_id": "arxiv:2610.36990",
>     "text": "lysis reveals that coverage is wide but thin with 36% of evaluated languages appearing in only a single benchmark, entire regions (Oceania, the Americas, Central Asia) are near-zero, and a stark task equity gap leaves low-resource languages evaluated on only 1-3 task categories versus 14 for high-resource languages. Representativeness is structurally compromised: translation from English remains the dominant construction strategy where 56% of all dataset-language instances are translated introdu"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP32",
>   "query": "两项信息检索评估研究分别指出了哪些会削弱性能结论可比性的变异来源？",
>   "top5": [
>    {
>     "cid": 1709,
>     "doc_id": "arxiv:2607.23514",
>     "text": ". Our experiments yield 16 findings, highlighting three key results: (1) Dynamic evaluation reduces but does not eliminate contamination risks, as 17.09\\%--29.30\\% of post-cut-off claims remain potentially contaminated; (2) Many newly published claims can be verified either directly or by synthesizing multiple pieces of public knowledge available before the cut-off; and (3) Contamination can induce statistically significant inflation in MAFC performance, increasing Macro-F1 by up to 11.34 points"
>    },
>    {
>     "cid": 200,
>     "doc_id": "arxiv:2612.23642",
>     "text": "audit its relation predictions on a human-annotated subset of naturally generated responses, and use a separate LongFact set for efficiency analysis. RelGraph-Judge achieves a score MAE of 1.07 points against human F1@K' on FaStFact-Bench and 84.29% pairwise accuracy on RelPerturb. Coverage-constrained evidence reuse cuts search queries by 27.90% over retrieving independently for every unit, while the reported quality differences are not statistically significant. These results indicate that exp"
>    },
>    {
>     "cid": 1703,
>     "doc_id": "arxiv:2605.28591",
>     "text": "l media posts about AI benchmarking. To test this, we fine-tune models on synthetic documents describing evaluation traits such as verifiable structures or harmful requests. Evaluating this fine-tuned model on five safety benchmarks, we find that it is significantly safer than the base model and control model. This behavioral shift persists even when restricting the analysis to responses lacking explicit verbalization of evaluation awareness. Our results demonstrate that evaluation meta-knowledg"
>    },
>    {
>     "cid": 1189,
>     "doc_id": "arxiv:2510.26407",
>     "text": "Sequential recommendation models must navigate sparse interaction data popularity bias and conflicting objectives like accuracy versus diversity While recent contrastive selfsupervised learning SSL methods offer improved accuracy they come with tradeoffs large batch requirements reliance on handcrafted augmentations and negative sampling that can reinforce popularity bias In this paper we introduce BT-SR a novel noncontrastive SSL framework that integrates the Barlow Twins redundancyreduction pr"
>    },
>    {
>     "cid": 1702,
>     "doc_id": "arxiv:2605.28591",
>     "text": "rametric knowledge about the structural traits that characterize evaluations. Similar to dataset contamination, where benchmark exposure leads to higher performance through memorization, we hypothesize that models trained on texts describing evaluation practices may implicitly learn to recognize and respond to evaluation-like contexts, for instance, through exposure to scientific articles or social media posts about AI benchmarking. To test this, we fine-tune models on synthetic documents descri"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP34",
>   "query": "RPO与CompSelect在提升RAG对检索知识的利用上采取了怎样不同的技术路径？",
>   "top5": [
>    {
>     "cid": 1275,
>     "doc_id": "arxiv:2601.11722",
>     "text": "supported by retrieved passages over ungrounded alternatives. Evaluated on four benchmarks, RAC demonstrate significant improvements over baselines. In addition to LLM-as-Judge assessments, we introduce novel metrics derived from NLI and data-to-text to assess how well questions are anchored in the context, and we demonstrate that our approach consistently enhances faithfulness."
>    },
>    {
>     "cid": 1273,
>     "doc_id": "arxiv:2601.11722",
>     "text": "Clarification questions help conversational search systems resolve ambiguous or underspecified user queries. While prior work has focused on fluency and alignment with user intent, especially through facet extraction, much less attention has been paid to grounding clarifications in the underlying corpus. Without such grounding, systems risk asking questions that cannot be answered from the available documents. We introduce RAC (Retrieval-Augmented Clarification), a framework for generating corpu"
>    },
>    {
>     "cid": 222,
>     "doc_id": "arxiv:2603.10143",
>     "text": "Retrieval-Augmented Generation (RAG) significantly improves the factuality of Large Language Models (LLMs), yet standard pipelines often lack mechanisms to verify inter- mediate reasoning, leaving them vulnerable to hallucinations in high-stakes domains. To address this, we propose a domain-specific RAG framework that integrates explicit rea- soning and faithfulness verification. Our architecture augments standard retrieval with neural query rewriting, BGE-based cross-encoder reranking, and a ra"
>    },
>    {
>     "cid": 1274,
>     "doc_id": "arxiv:2601.11722",
>     "text": "le documents. We introduce RAC (Retrieval-Augmented Clarification), a framework for generating corpus-faithful clarification questions. After comparing several indexing strategies for retrieval, we fine-tune a large language model to make optimal use of research context and to encourage the generation of evidence-based question. We then apply contrastive preference optimization to favor questions supported by retrieved passages over ungrounded alternatives. Evaluated on four benchmarks, RAC demo"
>    },
>    {
>     "cid": 1150,
>     "doc_id": "arxiv:2602.08678",
>     "text": "introduces a novel Fisher-weighted knowledge-screening mechanism that dynamically identifies outdated knowledge by estimating parameter-level conflicts between the old model and new data, selectively removing obsolete knowledge while preserving compatible historical patterns. This dynamic balance between stability and adaptability allows our method to achieve state-of-the-art performance in incremental SR. Specifically, SA-CAISR improves Recall@20 by 2.0% on average across datasets, while reduci"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP35",
>   "query": "RealFactBench与考察事实性基准时效性的研究在提升事实性评测可信度上分别补充了什么能力？",
>   "top5": [
>    {
>     "cid": 200,
>     "doc_id": "arxiv:2612.23642",
>     "text": "audit its relation predictions on a human-annotated subset of naturally generated responses, and use a separate LongFact set for efficiency analysis. RelGraph-Judge achieves a score MAE of 1.07 points against human F1@K' on FaStFact-Bench and 84.29% pairwise accuracy on RelPerturb. Coverage-constrained evidence reuse cuts search queries by 27.90% over retrieving independently for every unit, while the reported quality differences are not statistically significant. These results indicate that exp"
>    },
>    {
>     "cid": 201,
>     "doc_id": "arxiv:2612.23642",
>     "text": "the reported quality differences are not statistically significant. These results indicate that explicit relation verification can improve factuality evaluation while controlling the additional cost."
>    },
>    {
>     "cid": 1650,
>     "doc_id": "arxiv:2610.04888",
>     "text": "As automated fact-checking scales on social media, large language model (LLM) verdict scores can look stronger than warranted. One reason is that evaluations mix in information that was not knowable at claim time. Two channels are easy to conflate: outcomes memorized in pre-training and retrieved evidence published after the claim. Yet standard benchmarks rarely separate the two. In this study we measure both channels on AVeriTeC and QuanTemp++ by reconstructing point-in-time evidence conditions"
>    },
>    {
>     "cid": 220,
>     "doc_id": "arxiv:2601.14210",
>     "text": "LM families, with gains of up to 13 points over prior methods, and generalizes across dataset shifts without retraining."
>    },
>    {
>     "cid": 217,
>     "doc_id": "arxiv:2601.14210",
>     "text": "DRIFT: Detecting Representational Inconsistencies for Factual Truthfulness"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "qid": "p2r3_RP18",
    "label": "Partial",
    "evidence": "DYSCO通过检索头识别并加权任务相关词，属线索锚定；未提动态聚类压缩。",
    "doc_ids": ["arxiv:2602.22175"]
  },
  {
    "qid": "p2r3_RP19",
    "label": "Not",
    "evidence": "top5涉及评分规则、具身规划延迟等，未涉及长链思维分块压缩及二者互补关系。",
    "doc_ids": []
  },
  {
    "qid": "p2r3_RP20",
    "label": "Partial",
    "evidence": "REFLECT显示开放智能体任务中评判者准确率不足55%、证据核验差；未涉测试时扩展流程。",
    "doc_ids": ["arxiv:2605.19196", "arxiv:2609.13824"]
  },
  {
    "qid": "p2r3_RP25",
    "label": "Partial",
    "evidence": "Wasserstein模糊集约束的min-max提供一种不确定性保守机制；未见两种强化学习机制对比。",
    "doc_ids": ["arxiv:2510.04842", "arxiv:2511.08798"]
  },
  {
    "qid": "p2r3_RP26",
    "label": "Partial",
    "evidence": "CLIPScore等对齐分数忽视视觉质量，仅支持图文对齐而非视觉质量；未涉句子表示。",
    "doc_ids": ["arxiv:2503.21721"]
  },
  {
    "qid": "p2r3_RP27",
    "label": "Not",
    "evidence": "仅有结构化不确定性与GRPO、因果效应边界等，未涉及两种安全强化学习降险机制。",
    "doc_ids": []
  },
  {
    "qid": "p2r3_RP28",
    "label": "Not",
    "evidence": "top5为文档布局、多模态推荐等，未涉及LLM文档重排及候选组织方式。",
    "doc_ids": []
  },
  {
    "qid": "p2r3_RP29",
    "label": "Not",
    "evidence": "top5涉及分布式或量化微调、知识图谱证明等，未涉及低资源翻译平行数据补足方案。",
    "doc_ids": []
  },
  {
    "qid": "p2r3_RP31",
    "label": "Partial",
    "evidence": "低资源基准多由英语翻译构建且覆盖狭窄，提供数据路径背景；未比较两类MT方案。",
    "doc_ids": ["arxiv:2610.36990"]
  },
  {
    "qid": "p2r3_RP32",
    "label": "Partial",
    "evidence": "动态评测指出污染可虚增Macro-F1达11.34点，评估意识亦影响安全基准；但非两项IR评估研究。",
    "doc_ids": ["arxiv:2607.23514", "arxiv:2605.28591"]
  },
  {
    "qid": "p2r3_RP34",
    "label": "Not",
    "evidence": "top5涉及检索增强澄清、推理核验与知识筛选，未出现RPO或CompSelect及其技术路径。",
    "doc_ids": []
  },
  {
    "qid": "p2r3_RP35",
    "label": "Partial",
    "evidence": "时点证据研究区分预训练记忆与事后检索证据，补充时效评测；未提RealFactBench。",
    "doc_ids": ["arxiv:2610.04888"]
  }
]
