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
>   "qid": "p2r6b_HP02",
>   "query": "基因疾病关联预测中链接预测与节点对分类的比较，同知识图谱链接预测中GCAT与规则方法及神经嵌入模型的比较，在结论侧重点上有何不同？",
>   "top5": [
>    {
>     "cid": 560,
>     "doc_id": "arxiv:2509.01916",
>     "text": "e that leveraging structured biological context improves prediction of interventional outcomes, including unseen perturbation combinations."
>    },
>    {
>     "cid": 567,
>     "doc_id": "arxiv:2507.03318",
>     "text": "raction activity data for specific protein targets, and plenty of subtle changes in molecular configuration sites significantly affecting molecular properties. We exploit pairs of molecules with activity cliffs that share scaffolds but differ at substituent sites, characterized by large potency differences for specific protein targets. We propose a framework by implementing graph neural networks (GNNs) to leverage property and structure information from activity cliff pairs to predict compound-p"
>    },
>    {
>     "cid": 566,
>     "doc_id": "arxiv:2507.03318",
>     "text": "Explainable artificial intelligence (XAI) approaches have been increasingly applied in drug discovery to learn molecular representations and identify substructures driving property predictions. However, building end-to-end explainable models for structure-activity relationship (SAR) modeling for compound property prediction faces many challenges, such as the limited number of compound-protein interaction activity data for specific protein targets, and plenty of subtle changes in molecular config"
>    },
>    {
>     "cid": 544,
>     "doc_id": "arxiv:2501.12309",
>     "text": "l processes the node embeddings to produce the final output. Experiments demonstrate that our model matches or exceeds existing methods for protein-protein interactions prediction and Gene Ontology (GO) terms prediction. The model also performs effectively with one-hot encoding for node features, providing a solution for the previously unsolved problem of predicting similarity between compounds with unknown structures."
>    },
>    {
>     "cid": 1429,
>     "doc_id": "arxiv:2509.12497",
>     "text": "Time-series forecasting and causal discovery are central in neuroscience, as predicting brain activity and identifying causal relationships between neural populations and circuits can shed light on the mechanisms underlying cognition and disease. With the rise of foundation models, an open question is how they compare to traditional methods for brain signal forecasting and causality analysis, and whether they can be applied in a zero-shot setting. In this work, we evaluate a foundation model aga"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP03",
>   "query": "长链推理中的奖励塑形与可验证奖励信号，同 Think When You Need 方法，在平衡推理准确性与链长时采用的奖励设计有何不同？",
>   "top5": [
>    {
>     "cid": 286,
>     "doc_id": "arxiv:2603.04738",
>     "text": "valuation paradigms that misalign with model optimization scenarios. To this end, we propose IF-RewardBench, a comprehensive meta-evaluation benchmark for instruction-following that covers diverse instruction and constraint types. For each instruction, we construct a preference graph containing all pairwise preferences among multiple responses based on instruction-following quality. This design enables a listwise evaluation paradigm that assesses the capabilities of judge models to rank multiple"
>    },
>    {
>     "cid": 287,
>     "doc_id": "arxiv:2603.04738",
>     "text": "ables a listwise evaluation paradigm that assesses the capabilities of judge models to rank multiple responses, which is essential in guiding model alignment. Extensive experiments on IF-RewardBench reveal significant deficiencies in current judge models and demonstrate that our benchmark achieves a stronger positive correlation with downstream task performance compared to existing benchmarks. Our codes and data are available at this https URL."
>    },
>    {
>     "cid": 285,
>     "doc_id": "arxiv:2603.04738",
>     "text": "Instruction-following is a foundational capability of large language models (LLMs), with its improvement hinging on scalable and accurate feedback from judge models. However, the reliability of current judge models in instruction-following remains underexplored due to several deficiencies of existing meta-evaluation benchmarks, such as their insufficient data coverage and oversimplified pairwise evaluation paradigms that misalign with model optimization scenarios. To this end, we propose IF-Rewa"
>    },
>    {
>     "cid": 1702,
>     "doc_id": "arxiv:2605.28591",
>     "text": "rametric knowledge about the structural traits that characterize evaluations. Similar to dataset contamination, where benchmark exposure leads to higher performance through memorization, we hypothesize that models trained on texts describing evaluation practices may implicitly learn to recognize and respond to evaluation-like contexts, for instance, through exposure to scientific articles or social media posts about AI benchmarking. To test this, we fine-tune models on synthetic documents descri"
>    },
>    {
>     "cid": 293,
>     "doc_id": "arxiv:2610.38076",
>     "text": "robust for model ranking. Finally, we show that multi-prompt aggregation substantially improves robustness by emphasizing judgments that remain consistent across prompt variants."
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP04",
>   "query": "XIFBench 与 MCBench 在指令跟随评估的可验证方式上有何不同？",
>   "top5": [
>    {
>     "cid": 329,
>     "doc_id": "arxiv:2605.07461",
>     "text": "Rubrics have been extensively utilized for evaluating unverifiable, open-ended tasks, with recent research incorporating them into reward systems for reinforcement learning. However, existing frameworks typically treat rubrics only as external evaluator disjointed from the policy's primary reasoning trace. Such design confines rubrics to post-hoc measurement, leaving them unable to actively guide the model's generation process. In this work, we introduce Think-with-Rubrics, a novel paradigm for"
>    },
>    {
>     "cid": 1057,
>     "doc_id": "arxiv:2605.26959",
>     "text": "g-exam theorems, MerLean-Prover solves 10/23, surpassing the strongest published open-source baseline (OpenGauss, 8/23). On Putnam2025, the same harness closes 12/12 with substantially lower total wall-clock than the next-best system that closes the full set. The harness also transfers to smaller models: Sonnet closes all four tested FormalQualBench problems, and Haiku closes the two short ones. These results suggest that harness design is a central factor in end-to-end Lean4 theorem proving, al"
>    },
>    {
>     "cid": 338,
>     "doc_id": "arxiv:2506.04772",
>     "text": "ss the quality of different revisions. Then, we investigate reference-free evaluation metrics from related NLP domains. Additionally, we examine LLM-as-a-judge approaches, analysing their ability to assess revisions with and without a gold reference. Our results show that LLMs effectively assess instruction-following but struggle with correctness, while domain-specific metrics provide complementary insights. We find that a hybrid approach combining LLM-as-a-judge evaluation and task-specific met"
>    },
>    {
>     "cid": 353,
>     "doc_id": "arxiv:2510.07315",
>     "text": "ass@k and captures only functional correctness, overlooking non-functional instructions that users routinely apply. In this paper, we hypothesize that instruction following is the missing piece underlying vibe check besides functional correctness. To quantify models' code instruction-following capabilities with measurable signals, we present VeriCode, a taxonomy of 30 verifiable code instructions together with deterministic verifiers. We use the taxonomy to augment established evaluation suites,"
>    },
>    {
>     "cid": 341,
>     "doc_id": "arxiv:2503.06139",
>     "text": "Pairwise LLM-as-a-judge evaluation asks the judge to identify the \\emph{better} of two candidate answers. We study a one-line modification that asks for the \\emph{worse} answer instead and recovers the preference by elimination, a procedure we call Goal-Reversed Prompting (GRP). GRP introduces no extra inference rounds, composes with any prompt template (direct, chain-of-thought, or Arena-Hard SOP), and leaves the rest of the evaluation pipeline untouched. Two observations motivate the reversal."
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP06",
>   "query": "LMT 的 Strategic Downsampling 与 Parallel Multilingual Prompting 同 HY-MT1.5 的训练框架在多语言翻译能力提升策略上有何不同？",
>   "top5": [
>    {
>     "cid": 8,
>     "doc_id": "arxiv:2512.24618",
>     "text": "proximately 11T tokens and implemented a multi-stage training strategy. By progressively shifting the pre-training data distribution from general commonsense to complex STEM and agentic tasks, we ensure the model acquires deep cognitive abilities rather than superficial alignment. (3) Scalable Agentic Mid-training: Specifically for the agentic mid-training, we employ diverse data construction schemes to synthesize rich and varied trajectories across math, coding, and tool-use domains. This high-"
>    },
>    {
>     "cid": 7,
>     "doc_id": "arxiv:2512.24618",
>     "text": "t Support: Built on a dense Multi-Latent Attention (MLA) architecture with a novel STEM-oriented vocabulary, Youtu-LLM supports a 128k context window. This design enables robust long-context reasoning and state tracking within a minimal memory footprint, making it ideal for long-horizon agent and reasoning tasks. (2) Principled \"Commonsense-STEM-Agent\" Curriculum: We curated a massive corpus of approximately 11T tokens and implemented a multi-stage training strategy. By progressively shifting th"
>    },
>    {
>     "cid": 333,
>     "doc_id": "arxiv:2612.22364",
>     "text": "Evaluation of Multilingual Competence in Multi-Turn Instruction Following for Low-Resource Languages"
>    },
>    {
>     "cid": 1676,
>     "doc_id": "arxiv:2505.24263",
>     "text": "The performance of large language models (LLMs) continues to improve, as reflected in rising scores on standard benchmarks. However, the lack of transparency around training data raises concerns about potential overlap with evaluation sets and the fairness of reported results. Although prior work has proposed methods for detecting data leakage, these approaches primarily focus on identifying outliers and have not been evaluated under controlled simulated leakage conditions. In this work, we comp"
>    },
>    {
>     "cid": 1631,
>     "doc_id": "arxiv:2610.36990",
>     "text": "lysis reveals that coverage is wide but thin with 36% of evaluated languages appearing in only a single benchmark, entire regions (Oceania, the Americas, Central Asia) are near-zero, and a stark task equity gap leaves low-resource languages evaluated on only 1-3 task categories versus 14 for high-resource languages. Representativeness is structurally compromised: translation from English remains the dominant construction strategy where 56% of all dataset-language instances are translated introdu"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP07",
>   "query": "Multilingual Vision-Language Models, A Survey 与 MSTS 的发现相结合，对多语言视觉语言模型评估应关注的核心问题有何启示？",
>   "top5": [
>    {
>     "cid": 1631,
>     "doc_id": "arxiv:2610.36990",
>     "text": "lysis reveals that coverage is wide but thin with 36% of evaluated languages appearing in only a single benchmark, entire regions (Oceania, the Americas, Central Asia) are near-zero, and a stark task equity gap leaves low-resource languages evaluated on only 1-3 task categories versus 14 for high-resource languages. Representativeness is structurally compromised: translation from English remains the dominant construction strategy where 56% of all dataset-language instances are translated introdu"
>    },
>    {
>     "cid": 1632,
>     "doc_id": "arxiv:2610.36990",
>     "text": "he dominant construction strategy where 56% of all dataset-language instances are translated introducing artifacts and English-centric framing, while culturally grounded content is concentrated in a handful of community-driven benchmarks with narrow language scope. The ecosystem thus forces a trade-off between breadth and validity. Rigor is undermined by benchmark contamination, including translated benchmark leakage and parallel corpus overlap that evade surface-form detection. We synthesize th"
>    },
>    {
>     "cid": 1630,
>     "doc_id": "arxiv:2610.36990",
>     "text": "Multilingual evaluation benchmarks are the primary instrument for assessing whether large language models generalize beyond English, yet the adequacy of these benchmarks has received little systematic scrutiny. We present a data-driven audit of 51 recent multilingual benchmarks spanning 242 datasets and 219 languages, organized around three pillars: coverage, representativeness, and rigor. Our analysis reveals that coverage is wide but thin with 36% of evaluated languages appearing in only a sin"
>    },
>    {
>     "cid": 1354,
>     "doc_id": "arxiv:2505.17625",
>     "text": ", images, and plain text-making it difficult to preserve and extract structural information. Therefore, multimodal LLMs are essential for robust and general-purpose table understanding. Despite their promise, current Large Vision-Language Models (LVLMs), which are major representatives of multimodal LLMs, still face challenges in accurately understanding characters and their spatial relationships within documents. In this study, we propose a method to enhance LVLM-based table understanding by in"
>    },
>    {
>     "cid": 1629,
>     "doc_id": "arxiv:2610.36990",
>     "text": "The State and Fate of Multilingual, Contextual Evaluation in the NLP World"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP08",
>   "query": "面向短答案评分的自适应RAG框架与Zero-RAG，在处理外部检索知识与模型内部知识关系上有何不同？",
>   "top5": [
>    {
>     "cid": 272,
>     "doc_id": "arxiv:2504.11972",
>     "text": "lysis reveals that LLM-as-a-judge performs particularly well on number-related answers but faces challenges with more complex types, such as job titles. Contrary to findings in other NLP tasks, we observe no self-preference bias, even when the same model serves as both QA model and judge. Finally, we find that prompt phrasing has minimal impact, and zero-shot, context-free judging often yields the best evaluation performance."
>    },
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
>     "cid": 1271,
>     "doc_id": "arxiv:2503.00179",
>     "text": "ess and efficiency compared with zero- and few-shot LLM-based CNP predictors."
>    },
>    {
>     "cid": 1206,
>     "doc_id": "arxiv:2505.15776",
>     "text": "approach combines Self-Driven Policy Warm-Up to address the cold-start problem through retrieval-guided self-distillation, followed by Retrieval-Guided Reinforcement Learning with a specially designed rank-incentive reward shaping mechanism that addresses the sparsity issue in conventional retrieval metrics. Extensive experiments on TopiOCQA and QReCC datasets demonstrate that ConvSearch-R1 significantly outperforms previous state-of-the-art methods, achieving over 10% improvement on the challen"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP09",
>   "query": "MULTITAT与m3TQA在构建多语言表格问答数据时使用的原始数据来源有何不同？",
>   "top5": [
>    {
>     "cid": 1325,
>     "doc_id": "arxiv:2501.03403",
>     "text": "We present a unified dataset for document Question-Answering (QA), which is obtained combining several public datasets related to Document AI and visually rich document understanding (VRDU). Our main contribution is twofold: on the one hand we reformulate existing Document AI tasks, such as Information Extraction (IE), into a Question-Answering task, making it a suitable resource for training and evaluating Large Language Models; on the other hand, we release the OCR of all the documents and inc"
>    },
>    {
>     "cid": 1033,
>     "doc_id": "arxiv:2505.24672",
>     "text": "Large Language Models (LLMs) excel in various natural language processing tasks but remain vulnerable to generating harmful content or being exploited for malicious purposes. Although safety alignment datasets have been introduced to mitigate such risks through supervised fine-tuning (SFT), these datasets often lack comprehensive risk coverage. Most existing datasets focus primarily on lexical diversity while neglecting other critical dimensions. To address this limitation, we propose a novel an"
>    },
>    {
>     "cid": 1283,
>     "doc_id": "arxiv:2603.26669",
>     "text": "e query rewriting dataset. Built on full dialogue histories, CQR rewrites users' final queries into concise, semantically complete ones that are better suited for retrieval. Specifically, We first leverage Large Language Models (LLMs) to generate rewritten candidates at scale and employ an LLM-as-Judge mechanism combined with manual review to curate approximately 7,000 high-quality multimodal dialogues, forming the ReCQR dataset. Then We benchmark several SOTA multimodal models on the ReCQR data"
>    },
>    {
>     "cid": 957,
>     "doc_id": "arxiv:2603.05094",
>     "text": "Large Audio-Language Models (LALMs) typically struggle with localized dialectal prosody due to the scarcity of specialized corpora. We present TW-Sound580K, a Taiwanese audio-text instruction dataset developed through a Verify-Generate-Critique (VGC) protocol. This pipeline leverages Dual-ASR validation to filter 522K raw clips, subsequently expanding them into 580,000 high-fidelity instruction pairs using a teacher model. The dataset's utility is demonstrated through Tai-LALM, which fine-tunes"
>    },
>    {
>     "cid": 1664,
>     "doc_id": "arxiv:2604.19016",
>     "text": "represented domains (or labels), and prevents data leakage with SimHash. Then, Response Generation pairs prompts with culturally grounded responses via two-stage rejection sampling. The final dataset contains 1,500 samples spanning 30 subdomains of tangible and intangible cultural forms. Stage II benchmarks CULTURAX on general-purpose models, culturally fine-tuned models, and open-weight LLMs (Qwen3-8B and DeepSeek-R1-Distill-Qwen-7B). Empirically, culturally fine-tuned models improve joint HHH"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP10",
>   "query": "GRIT和面向BERT的表示塑造方法在获得句子嵌入时对预训练模型做了什么不同处理？",
>   "top5": [
>    {
>     "cid": 1,
>     "doc_id": "arxiv:2512.12167",
>     "text": "So far, expensive finetuning beyond the pretraining sequence length has been a requirement for effectively extending the context of language models (LM). In this work, we break this key bottleneck by Dropping the Positional Embeddings of LMs after training (DroPE). Our simple method is motivated by three key theoretical and empirical observations. First, positional embeddings (PEs) serve a crucial role during pretraining, providing an important inductive bias that significantly facilitates conve"
>    },
>    {
>     "cid": 45,
>     "doc_id": "arxiv:2603.12191",
>     "text": "a high-quality Polish model capable of processing sequences of up to 8192 tokens. The model was developed by employing a two-stage training procedure that involves positional embedding adaptation and full parameter continuous pre-training. Furthermore, we propose compressed model variants trained via knowledge distillation. The models were evaluated on 25 tasks, including the KLEJ benchmark, a newly introduced financial task suite (FinBench), and other classification and regression tasks, speci"
>    },
>    {
>     "cid": 2,
>     "doc_id": "arxiv:2512.12167",
>     "text": "role during pretraining, providing an important inductive bias that significantly facilitates convergence. Second, over-reliance on this explicit positional information is also precisely what prevents test-time generalization to sequences of unseen length, even when using popular PE-scaling methods. Third, positional embeddings are not an inherent requirement of effective language modeling and can be safely removed after pretraining, following a short recalibration phase. Empirically, DroPE yie"
>    },
>    {
>     "cid": 8,
>     "doc_id": "arxiv:2512.24618",
>     "text": "proximately 11T tokens and implemented a multi-stage training strategy. By progressively shifting the pre-training data distribution from general commonsense to complex STEM and agentic tasks, we ensure the model acquires deep cognitive abilities rather than superficial alignment. (3) Scalable Agentic Mid-training: Specifically for the agentic mid-training, we employ diverse data construction schemes to synthesize rich and varied trajectories across math, coding, and tool-use domains. This high-"
>    },
>    {
>     "cid": 86,
>     "doc_id": "arxiv:2503.17287",
>     "text": "th a 1.5B parameter language model. \\textbf{\\textsc{FastCuRL}} consists of two main procedures: length-aware training data segmentation and context window extension training. Specifically, the former first splits the original training data into three different levels by the input prompt length, and then the latter leverages segmented training datasets with a progressively increasing context window length to train the reasoning model. Experimental results demonstrate that \\textbf{\\textsc{FastCuRL"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP12",
>   "query": "Think When You Need与多位乘法和动态规划任务上的CoT token作用分析在减少CoT冗余时分别依赖什么信号或结构？",
>   "top5": [
>    {
>     "cid": 1163,
>     "doc_id": "arxiv:2602.06935",
>     "text": "confirm that Cotten4Rec achieves considerable reductions in memory and runtime with minimal compromise in recommendation accuracy, demonstrating Cotten4Rec's viability as an efficient alternative for practical, large-scale sequential recommendation scenarios where computational resources are critical."
>    },
>    {
>     "cid": 1162,
>     "doc_id": "arxiv:2602.06935",
>     "text": "ity attention, implemented through a single optimized compute unified device architecture (CUDA) kernel. By minimizing intermediate buffers and kernel-launch overhead, Cotten4Rec substantially reduces resource usage compared to BERT4Rec and the linear-attention baseline, LinRec, especially for datasets with moderate sequence lengths and vocabulary sizes. Evaluations across three benchmark datasets confirm that Cotten4Rec achieves considerable reductions in memory and runtime with minimal comprom"
>    },
>    {
>     "cid": 1161,
>     "doc_id": "arxiv:2602.06935",
>     "text": "Sequential recommendation (SR) models predict a user's next interaction by modeling their historical behaviors. Transformer-based SR methods, notably BERT4Rec, effectively capture these patterns but incur significant computational overhead due to extensive intermediate computations associated with Softmax-based attention. We propose Cotten4Rec, a novel SR model utilizing linear-time cosine similarity attention, implemented through a single optimized compute unified device architecture (CUDA) ker"
>    },
>    {
>     "cid": 1291,
>     "doc_id": "arxiv:2507.08606",
>     "text": "eves state-of-the-art results. These results demonstrate that a carefully designed attention mechanism can compensate for reduced pre-training data, offering an efficient and effective alternative for document understanding."
>    },
>    {
>     "cid": 617,
>     "doc_id": "arxiv:2510.22058",
>     "text": "examine the effects of three pruning methods and three quantization methods on different GNN models, including graph classification tasks, node classification tasks, and link prediction. We conducted all experiments on three graph datasets, including Cora, Proteins, and BBBP. Our findings demonstrate that unstructured fine-grained and global pruning can significantly reduce the model's size(50\\%) while maintaining or even improving precision after fine-tuning the pruned model. The evaluation of"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP13",
>   "query": "Imit-MNMT与关于多语言翻译灾难性遗忘条件的实证研究在缓解灾难性遗忘时分别侧重哪些机制或条件？",
>   "top5": [
>    {
>     "cid": 1632,
>     "doc_id": "arxiv:2610.36990",
>     "text": "he dominant construction strategy where 56% of all dataset-language instances are translated introducing artifacts and English-centric framing, while culturally grounded content is concentrated in a handful of community-driven benchmarks with narrow language scope. The ecosystem thus forces a trade-off between breadth and validity. Rigor is undermined by benchmark contamination, including translated benchmark leakage and parallel corpus overlap that evade surface-form detection. We synthesize th"
>    },
>    {
>     "cid": 211,
>     "doc_id": "arxiv:2610.27034",
>     "text": "ut at the cost of the lowest recall and the highest response deviation. The results show a fundamental trade-off between response completeness and factual reliability, intensified by prompt complexity."
>    },
>    {
>     "cid": 1033,
>     "doc_id": "arxiv:2505.24672",
>     "text": "Large Language Models (LLMs) excel in various natural language processing tasks but remain vulnerable to generating harmful content or being exploited for malicious purposes. Although safety alignment datasets have been introduced to mitigate such risks through supervised fine-tuning (SFT), these datasets often lack comprehensive risk coverage. Most existing datasets focus primarily on lexical diversity while neglecting other critical dimensions. To address this limitation, we propose a novel an"
>    },
>    {
>     "cid": 207,
>     "doc_id": "arxiv:2610.27034",
>     "text": "Large Language Models (LLMs) have significantly advanced natural language processing and artificial intelligence applications through their capabilities in reasoning, text generation and knowledge retrieval. However, LLMs are still vulnerable to two important challenges: hallucination, generating factually incorrect or fabricated content, and response deviation, meaning systematic deviations from ground-truth responses. These limitations raise serious concerns regarding reliability and trustwort"
>    },
>    {
>     "cid": 203,
>     "doc_id": "arxiv:2506.01367",
>     "text": "Large Language Models (LLMs) are increasingly integrated into agentic AI systems, yet their propensity to generate hallucinations remains a critical safety concern. Detecting these factual errors at test-time, particularly without ground-truth labels, is essential for building trustworthy autonomous agents. We propose MMD-Flagger, an hallucination detection method that utilizes Maximum Mean Discrepancy (MMD) and monitors the stability of LLM outputs across varying decoding temperatures. Our meth"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP15",
>   "query": "零样本长度可控摘要方法与Progress Ratio Embeddings在实现长度控制时分别采用什么途径？",
>   "top5": [
>    {
>     "cid": 387,
>     "doc_id": "arxiv:2604.09034",
>     "text": "The nextAI Solution to the NeurIPS 2023 LLM Efficiency Challenge"
>    },
>    {
>     "cid": 1359,
>     "doc_id": "arxiv:2609.26638",
>     "text": "lso enables GRPO with sequence- and structure-level OCR rewards, avoiding diffusion-trajectory likelihood estimation while updating the shared drafter parameters. On OmniDocBench v1.6, AR-path GRPO improves the Overall score from 94.92 to 95.16 without reducing diffusion drafting efficiency, while the final model remains close to the original GLM-OCR score of 95.48. In an SGLang serving deployment, GravityOCR commits an average of 9.7 output tokens per forward pass and achieves a $3.94\\times$ de"
>    },
>    {
>     "cid": 443,
>     "doc_id": "arxiv:2611.32064",
>     "text": "ase of the same model, 93% of the update disappears. Instead of increasing the size of the update, we directly train on the surviving part. We introduce merge-aware fine-tuning. Standard LoRA rounds the merged weights to the storage format only at export, so the loss never sees the rounded weights. We instead round the sum of base weights and adapter update to the release format at every training step, keeping the vendor's quantization scales, and compute the loss on these weights. The forward p"
>    },
>    {
>     "cid": 405,
>     "doc_id": "arxiv:2602.13073",
>     "text": "r only a subset of layers per step. Our key insight is that residual connections guarantee gradient flow through identity paths, while AdamW momentum provides implicit updates for non-selected layers. We interpret LCSB as Block Coordinate Descent on the LoRA parameter space, providing theoretical justification for convergence. LCSB achieves up to 1.40\\times speedup with less than 2\\% quality degradation across five models and three tasks. Surprisingly, in 4-bit quantized settings, LCSB exhibits"
>    },
>    {
>     "cid": 444,
>     "doc_id": "arxiv:2611.32064",
>     "text": "step, keeping the vendor's quantization scales, and compute the loss on these weights. The forward pass matches the serving engine numerics, and the gradient passes straight through the rounding, so the model we train is the model we ship. The loss optimizes only the model's actions and keeps its reasoning close to the base model. Applied to Nemotron-3.5, the recipe improves agentic coding in both the BF16 and the NVFP4 release, by up to 8.4 points on Terminal-Bench 2.1, and we publicly release"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP17",
>   "query": "TREC Deep Learning 2019 的重标注结果与 NeuCLIRBench 的多语种集合设计在检索评测资源构建上如何互补？",
>   "top5": [
>    {
>     "cid": 1215,
>     "doc_id": "arxiv:2507.04072",
>     "text": "ptures diverse contextual signals to estimate fine-grained click-through rates; (2) a Diversity-Aware Preference Alignment strategy using CTR-weighted Direct Preference Optimization (DPO), which balances relevance and semantic diversity; and (3) a CTR-Calibrated Iterative Optimization process that jointly refines the CTR and generation models across training rounds. Experiments on two real-world tasks demonstrate that GQS outperforms strong baselines in CTR, relevance, and diversity."
>    },
>    {
>     "cid": 1270,
>     "doc_id": "arxiv:2503.00179",
>     "text": "queries, we devise a topic-, information-need-, and query-aware chain-of-thought (CoT) prompting strategy (TIQ-CoT). Moreover, we enhance TIQ-CoT with counterfactual query generation (CoQu), which guides LLMs first to generate a specific/ambiguous query and then sequentially generate its corresponding ambiguous/specific query. Experimental results show that Zef-CNP achieves superior CNP effectiveness and efficiency compared with zero- and few-shot LLM-based CNP predictors."
>    },
>    {
>     "cid": 1206,
>     "doc_id": "arxiv:2505.15776",
>     "text": "approach combines Self-Driven Policy Warm-Up to address the cold-start problem through retrieval-guided self-distillation, followed by Retrieval-Guided Reinforcement Learning with a specially designed rank-incentive reward shaping mechanism that addresses the sparsity issue in conventional retrieval metrics. Extensive experiments on TopiOCQA and QReCC datasets demonstrate that ConvSearch-R1 significantly outperforms previous state-of-the-art methods, achieving over 10% improvement on the challen"
>    },
>    {
>     "cid": 1155,
>     "doc_id": "arxiv:2505.22130",
>     "text": "ss in denoising user-interacted items. Further analysis reveals that the denoised interaction histories form semantically tighter clusters of user-preferred items, leading to higher relevance scores for ground-truth targets and more accurate recommendations. All codes are available at this https URL."
>    },
>    {
>     "cid": 1214,
>     "doc_id": "arxiv:2507.04072",
>     "text": "Generating effective query suggestions in conversational search requires aligning model outputs with user preferences, which is challenging due to sparse and noisy click signals. We propose GQS, a generative framework that integrates click modeling and preference optimization to enhance real-world user engagement. GQS consists of three key components: (1) a Multi-Source CTR Modeling module that captures diverse contextual signals to estimate fine-grained click-through rates; (2) a Diversity-Awar"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "qid": "p2r6b_HP02",
    "label": "Not",
    "evidence": "top5未涉及基因疾病关联、链接预测/节点对分类或GCAT比较",
    "doc_ids": []
  },
  {
    "qid": "p2r6b_HP03",
    "label": "Not",
    "evidence": "top5均为指令跟随评判或污染研究，未涉奖励塑形、链长或Think When You Need",
    "doc_ids": []
  },
  {
    "qid": "p2r6b_HP04",
    "label": "Partial",
    "evidence": "仅提供可验证代码指令及LLM评判等通用方式，未比较XIFBench与MCBench",
    "doc_ids": ["arxiv:2510.07315", "arxiv:2506.04772", "arxiv:2605.07461"]
  },
  {
    "qid": "p2r6b_HP06",
    "label": "Not",
    "evidence": "top5仅通用LLM课程训练与多语评测，未涉LMT、HY-MT1.5或翻译训练策略",
    "doc_ids": []
  },
  {
    "qid": "p2r6b_HP07",
    "label": "Partial",
    "evidence": "仅提供多语种文本基准覆盖/代表性/严谨性审计，未涉VLM与MSTS",
    "doc_ids": ["arxiv:2610.36990"]
  },
  {
    "qid": "p2r6b_HP08",
    "label": "Partial",
    "evidence": "仅示零样本无上下文评判常最佳，未比较自适应RAG与Zero-RAG",
    "doc_ids": ["arxiv:2504.11972"]
  },
  {
    "qid": "p2r6b_HP09",
    "label": "Not",
    "evidence": "top5未出现MULTITAT、m3TQA或多语言表格问答数据来源",
    "doc_ids": []
  },
  {
    "qid": "p2r6b_HP10",
    "label": "Not",
    "evidence": "top5未涉及GRIT、BERT表示塑造或句子嵌入生成处理",
    "doc_ids": []
  },
  {
    "qid": "p2r6b_HP12",
    "label": "Not",
    "evidence": "top5未涉及Think When You Need、CoT冗余或相应任务分析",
    "doc_ids": []
  },
  {
    "qid": "p2r6b_HP13",
    "label": "Not",
    "evidence": "top5未涉及Imit-MNMT、灾难性遗忘条件或多语言翻译训练",
    "doc_ids": []
  },
  {
    "qid": "p2r6b_HP15",
    "label": "Not",
    "evidence": "top5未涉及零样本长度可控摘要或Progress Ratio Embeddings",
    "doc_ids": []
  },
  {
    "qid": "p2r6b_HP17",
    "label": "Not",
    "evidence": "top5未涉及TREC DL 2019重标注或NeuCLIRBench多语种集合",
    "doc_ids": []
  }
]
