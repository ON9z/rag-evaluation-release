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
>   "qid": "p2r6b_HP18",
>   "query": "MMOA-RAG 与 Finetune-RAG 在提升检索增强生成表现时采用的训练机制有何不同？",
>   "top5": [
>    {
>     "cid": 382,
>     "doc_id": "arxiv:2601.09865",
>     "text": "Correction notice (v2). Two implementation issues affect these experiments. All LoRA training ran under DeepSpeed, which replaced the optimizer passed to the Trainer with AdamW at a constant learning rate, so the Muon and Adam arms used the same optimizer. The cross-entropy term was computed without the next-token shift, so the preference for alpha = 1 reflects that objective rather than the value of the teacher. Each comparison also uses a single GPTQ quantization, and repeated quantizations di"
>    },
>    {
>     "cid": 1676,
>     "doc_id": "arxiv:2505.24263",
>     "text": "The performance of large language models (LLMs) continues to improve, as reflected in rising scores on standard benchmarks. However, the lack of transparency around training data raises concerns about potential overlap with evaluation sets and the fairness of reported results. Although prior work has proposed methods for detecting data leakage, these approaches primarily focus on identifying outliers and have not been evaluated under controlled simulated leakage conditions. In this work, we comp"
>    },
>    {
>     "cid": 1678,
>     "doc_id": "arxiv:2505.24263",
>     "text": "lysis shows that the n-gram method consistently achieves the highest F1-score. We also refine these techniques to support instance-level detection and reduce computational overhead. Leveraging the best-performing method, we create cleaned versions of MMLU and HellaSwag, and re-evaluate several LLMs. Our findings present a practical path toward more reliable and transparent evaluations, and we recommend contamination checks as a standard step before releasing benchmark results."
>    },
>    {
>     "cid": 409,
>     "doc_id": "arxiv:2501.18475",
>     "text": "ization for Quantized LLMs), a simplistic initialization strategy designed to overcome these challenges. Our approach focuses on minimizing the layer-wise discrepancy between the original LLM and its quantized counterpart with LoRA components during initialization. By leveraging a small calibration dataset, CLoQ quantizes a pre-trained LLM and determines the optimal LoRA components for each layer, ensuring a strong foundation for subsequent fine-tuning. A key contribution of this work is a novel"
>    },
>    {
>     "cid": 134,
>     "doc_id": "arxiv:2604.10917",
>     "text": "ly reduces context overhead compared to strong baselines. Furthermore, in a production deployment, HTAA substantially reduces manual validation effort and operational cost, demonstrating its practical efficacy."
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP19",
>   "query": "ZIP 与心理学构念识别的五项提示策略评估，在提示成分如何影响模型表现上有何异同？",
>   "top5": [
>    {
>     "cid": 1175,
>     "doc_id": "arxiv:2508.17618",
>     "text": "Sequential recommendation predicts each user's next item based on their historical interaction sequence. Recently, diffusion models have attracted significant attention in this area due to their strong ability to model user interest distributions. They typically generate target items by denoising Gaussian noise conditioned on historical interactions. However, these models face two critical limitations. First, they exhibit high sensitivity to the condition, making it difficult to recover target i"
>    },
>    {
>     "cid": 1702,
>     "doc_id": "arxiv:2605.28591",
>     "text": "rametric knowledge about the structural traits that characterize evaluations. Similar to dataset contamination, where benchmark exposure leads to higher performance through memorization, we hypothesize that models trained on texts describing evaluation practices may implicitly learn to recognize and respond to evaluation-like contexts, for instance, through exposure to scientific articles or social media posts about AI benchmarking. To test this, we fine-tune models on synthetic documents descri"
>    },
>    {
>     "cid": 1703,
>     "doc_id": "arxiv:2605.28591",
>     "text": "l media posts about AI benchmarking. To test this, we fine-tune models on synthetic documents describing evaluation traits such as verifiable structures or harmful requests. Evaluating this fine-tuned model on five safety benchmarks, we find that it is significantly safer than the base model and control model. This behavioral shift persists even when restricting the analysis to responses lacking explicit verbalization of evaluation awareness. Our results demonstrate that evaluation meta-knowledg"
>    },
>    {
>     "cid": 560,
>     "doc_id": "arxiv:2509.01916",
>     "text": "e that leveraging structured biological context improves prediction of interventional outcomes, including unseen perturbation combinations."
>    },
>    {
>     "cid": 1704,
>     "doc_id": "arxiv:2605.28591",
>     "text": "xplicit verbalization of evaluation awareness. Our results demonstrate that evaluation meta-knowledge may inflate safety benchmark performance, introducing a novel confounder that is independent of explicit memorization or verbalized evaluation awareness, thus, challenging to detect. These findings have important implications for the design and interpretation of AI safety evaluations. Our code and models are available at this https URL."
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP20",
>   "query": "对 RAG 而言，查询级扰动实验与不同 LLM 能力条件下检索贡献的分析在判断系统适用性时如何互补？",
>   "top5": [
>    {
>     "cid": 1659,
>     "doc_id": "arxiv:2502.16268",
>     "text": "and offers an OOD dataset that contains 2,912 samples drawn from reasoning tasks. ThinkBench unifies the evaluation of reasoning models and non-reasoning models. We evaluate 16 LLMs and 4 PRMs under identical experimental conditions and show that most of the LLMs' performance are far from robust and they face a certain level of data leakage. By dynamically generating OOD datasets, ThinkBench effectively provides a reliable evaluation of LLMs and reduces the impact of data contamination."
>    },
>    {
>     "cid": 280,
>     "doc_id": "arxiv:2609.13824",
>     "text": "Large language models (LLMs) are increasingly used to evaluate the responses of other language models. This approach, known as LLM-as-a-Judge, is faster and cheaper than human evaluation. However, a judge may produce consistent scores without necessarily agreeing with human evaluators. In this work, we study this issue using two local open-weight LLM judges, LLaMA-3-8B and Qwen2.5-7B. We evaluate 300 responses generated by an instruction-tuned GPT-2 (124M) model for 100 questions covering five c"
>    },
>    {
>     "cid": 338,
>     "doc_id": "arxiv:2506.04772",
>     "text": "ss the quality of different revisions. Then, we investigate reference-free evaluation metrics from related NLP domains. Additionally, we examine LLM-as-a-judge approaches, analysing their ability to assess revisions with and without a gold reference. Our results show that LLMs effectively assess instruction-following but struggle with correctness, while domain-specific metrics provide complementary insights. We find that a hybrid approach combining LLM-as-a-judge evaluation and task-specific met"
>    },
>    {
>     "cid": 272,
>     "doc_id": "arxiv:2504.11972",
>     "text": "lysis reveals that LLM-as-a-judge performs particularly well on number-related answers but faces challenges with more complex types, such as job titles. Contrary to findings in other NLP tasks, we observe no self-preference bias, even when the same model serves as both QA model and judge. Finally, we find that prompt phrasing has minimal impact, and zero-shot, context-free judging often yields the best evaluation performance."
>    },
>    {
>     "cid": 270,
>     "doc_id": "arxiv:2504.11972",
>     "text": "Extractive QA tasks are commonly evaluated using Exact Match (EM) and F1-score, but these metrics often fail to reflect true model performance. Recent studies have proposed using large language models (LLMs) as judges (LLM-as-a-judge), yet they often lack comprehensive evaluation across datasets and overlook key factors such as sensitivity to answer types, prompt variations, and self-preference bias. In this work, we conduct a systematic study of LLM-as-a-judge across four extractive QA datasets"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP21",
>   "query": "长上下文和 RAG 在长临床记录摘要与预测上的表现与长文档摘要中的幻觉位置分布共同揭示了哪些长回应忠实性改进方向？",
>   "top5": [
>    {
>     "cid": 200,
>     "doc_id": "arxiv:2612.23642",
>     "text": "audit its relation predictions on a human-annotated subset of naturally generated responses, and use a separate LongFact set for efficiency analysis. RelGraph-Judge achieves a score MAE of 1.07 points against human F1@K' on FaStFact-Bench and 84.29% pairwise accuracy on RelPerturb. Coverage-constrained evidence reuse cuts search queries by 27.90% over retrieving independently for every unit, while the reported quality differences are not statistically significant. These results indicate that exp"
>    },
>    {
>     "cid": 236,
>     "doc_id": "arxiv:2601.05866",
>     "text": "rplay, FACTUM outperforms state-of-the-art baselines by up to 37.5% in AUC. Our results demonstrate that high parametric force is constructive when successfully coordinated with the Attention pathway, paving the way for more nuanced and reliable RAG systems."
>    },
>    {
>     "cid": 233,
>     "doc_id": "arxiv:2601.05866",
>     "text": "Retrieval-Augmented Generation (RAG) models are critically undermined by citation hallucinations, a deceptive failure where a model cites a source that fails to support its claim. While existing work attributes hallucination to a simple over-reliance on parametric knowledge, we reframe this failure as an evolving, scale-dependent coordination failure between the Attention (reading) and Feed-Forward Network (recalling) pathways. We introduce FACTUM (Framework for Attesting Citation Trustworthines"
>    },
>    {
>     "cid": 1136,
>     "doc_id": "arxiv:2506.13315",
>     "text": "model determine whether a user's behavior indicates local interest or a genuine shift in long-term preferences. Experimental results on four public datasets demonstrate that our RecGRELA achieves state-of-the-art performance compared to existing SRSs while maintaining low memory overhead."
>    },
>    {
>     "cid": 257,
>     "doc_id": "arxiv:2604.03173",
>     "text": "nated -- they have no record in the Wayback Machine and likely never existed -- while 5--18\\% are non-resolving overall. Deep research agents generate substantially more citations per query than search-augmented LLMs but hallucinate URLs at higher rates. Domain effects are pronounced: non-resolving rates range from 5.4\\% (Business) to 11.4\\% (Theology), with per-model effects even larger. Decomposing failures reveals that some models fabricate every non-resolving URL, while others show substanti"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP23",
>   "query": "GLoSS 与 IntuRec 在利用用户历史改进 LLM 推荐时的核心机制有何不同？",
>   "top5": [
>    {
>     "cid": 1195,
>     "doc_id": "arxiv:2601.03259",
>     "text": "ls (LLMs) into an intent-aware diffusion model. Our approach combines collaborative signals from ID embeddings with rich semantic representations from LLMs, using a dynamic fusion mechanism and a multi-task objective to align both views. We run extensive experiments on five public datasets. We run extensive experiments on five public datasets. We demonstrate that \\modelname outperforms state-of-the-art algorithms, with particularly strong improvements in capturing complex user intents and enhanc"
>    },
>    {
>     "cid": 1161,
>     "doc_id": "arxiv:2602.06935",
>     "text": "Sequential recommendation (SR) models predict a user's next interaction by modeling their historical behaviors. Transformer-based SR methods, notably BERT4Rec, effectively capture these patterns but incur significant computational overhead due to extensive intermediate computations associated with Softmax-based attention. We propose Cotten4Rec, a novel SR model utilizing linear-time cosine similarity attention, implemented through a single optimized compute unified device architecture (CUDA) ker"
>    },
>    {
>     "cid": 134,
>     "doc_id": "arxiv:2604.10917",
>     "text": "ly reduces context overhead compared to strong baselines. Furthermore, in a production deployment, HTAA substantially reduces manual validation effort and operational cost, demonstrating its practical efficacy."
>    },
>    {
>     "cid": 1180,
>     "doc_id": "arxiv:2606.16703",
>     "text": "Sequential Recommender Systems (SRS) predict the next item of interest based on users' interaction histories and have been widely deployed, but hindered by long-tail problem. Large Language Models (LLMs), with strong semantic understanding and reasoning capabilities, offer a promising way to enrich item semantics and have recently been used as embedding generators. However, two fundamental gaps remain. First, current LLM-based embedding methods fail to exploit the model's inner reasoning capacit"
>    },
>    {
>     "cid": 1194,
>     "doc_id": "arxiv:2601.03259",
>     "text": "Existing sequential recommendation models, even advanced diffusion-based approaches, often struggle to capture the rich semantic intent underlying user behavior, especially for new users or long-tail items. This limitation stems from their reliance on ID-based embeddings, which lack semantic grounding. We introduce LLMDiRec, a new approach that addresses this gap by integrating Large Language Models (LLMs) into an intent-aware diffusion model. Our approach combines collaborative signals from ID"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP25",
>   "query": "DualSpec与CVGR^2在弥补物品表示压缩造成的推荐信息缺失方面有何关键差异？",
>   "top5": [
>    {
>     "cid": 1125,
>     "doc_id": "arxiv:2507.11866",
>     "text": "ive, the proposed augmentation technique provides more discriminative positive and negative samples, simultaneously improving training efficiency and recommendation performance. Experimental results on five benchmark datasets show that SimDiffRec outperforms the existing baseline models."
>    },
>    {
>     "cid": 343,
>     "doc_id": "arxiv:2503.06139",
>     "text": "ngs agree with the gold preference, GRP improves all three closed-source judges we test across both response-pair sources. With GPT-4o-generated pairs, the Arena-Hard SOP baseline improves from 61.71\\% to 66.23\\% for GPT-4o (+4.52) and from 60.00\\% to 66.00\\% for Claude-3.5-Sonnet (+6.00), with the largest absolute gains on Reasoning and Mathematics. The lift persists when response pairs come from Claude-3.5-Sonnet and when the SOP scaffolding is stripped to a minimal direct-prompting template,"
>    },
>    {
>     "cid": 1151,
>     "doc_id": "arxiv:2602.08678",
>     "text": "ental SR. Specifically, SA-CAISR improves Recall@20 by 2.0% on average across datasets, while reducing memory usage by 97.5% and training time by 46.9% compared to the best baseline. This efficiency allows real-world systems to rapidly update user profiles with minimal computational overhead, ensuring more timely and accurate recommendations."
>    },
>    {
>     "cid": 1124,
>     "doc_id": "arxiv:2507.11866",
>     "text": "uential Recommendation. Our method leverages the similarity between item embedding vectors to generate semantically consistent noise. Moreover, we utilize high confidence score in the denoising process to select our augmentation positions. This approach more effectively reflects contextual and structural information compared to augmentation at random positions. From a contrastive learning perspective, the proposed augmentation technique provides more discriminative positive and negative samples,"
>    },
>    {
>     "cid": 424,
>     "doc_id": "arxiv:2503.01905",
>     "text": "ers are much smaller than the pretrained layers, it is well known that those two types of layers are processed sequentially on GPUs, resulting in significant latency overhead. LoRA and its variants merge low-rank adapter matrices with pretrained weights during inference to avoid latency overhead, but during training, the pretrained weights remain frozen while the adapter matrices are continuously updated, preventing such merging. To mitigate this issue, we propose Partial Connection Adaptation ("
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP26",
>   "query": "Argument-Based Comparative Question Answering Evaluation Benchmark与CUS-QA在检验LLM自动评价与人工判断一致性方面有何异同？",
>   "top5": [
>    {
>     "cid": 275,
>     "doc_id": "arxiv:2606.10296",
>     "text": "Multi-agent debate systems are typically evaluated only on whether the final answer is correct, overlooking the quality of the intermediate reasoning that debate is designed to produce. This paper studies the relationship between three signals in multi-agent debate: token-level log-probability distributions over reasoning tokens, LLM-as-judge rubric scores assigned to those tokens, and final task accuracy. We examine whether internal confidence signals predict externally evaluated reasoning qual"
>    },
>    {
>     "cid": 272,
>     "doc_id": "arxiv:2504.11972",
>     "text": "lysis reveals that LLM-as-a-judge performs particularly well on number-related answers but faces challenges with more complex types, such as job titles. Contrary to findings in other NLP tasks, we observe no self-preference bias, even when the same model serves as both QA model and judge. Finally, we find that prompt phrasing has minimal impact, and zero-shot, context-free judging often yields the best evaluation performance."
>    },
>    {
>     "cid": 276,
>     "doc_id": "arxiv:2606.10296",
>     "text": "accuracy. We examine whether internal confidence signals predict externally evaluated reasoning quality, and whether either signal aligns with task correctness, across three domains: rubric-based scoring, mathematical reasoning, and factual question answering. Our framework pairs a two-agent debate architecture -- a Constructor and an Auditor -- with an LLM-as-judge that scores each agent's reasoning along instruction following, justification quality, and evidence grounding, together with a crit"
>    },
>    {
>     "cid": 230,
>     "doc_id": "arxiv:2505.21072",
>     "text": "ment is faithful to the retrieved context. To evaluate FRANQ and competing UQ methods, we construct a new long-form question answering dataset annotated for both factuality and faithfulness, combining automated labeling with manual validation of challenging cases. Extensive experiments across multiple datasets, tasks, and LLMs show that FRANQ achieves more accurate detection of factual errors in RAG-generated responses compared to existing approaches."
>    },
>    {
>     "cid": 1207,
>     "doc_id": "arxiv:2505.15776",
>     "text": "icantly outperforms previous state-of-the-art methods, achieving over 10% improvement on the challenging TopiOCQA dataset while using smaller 3B parameter models without any external supervision."
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP28",
>   "query": "TaciTree与Memory-T1在多会话长对话中定位相关历史的机制有何关键差异？",
>   "top5": [
>    {
>     "cid": 1648,
>     "doc_id": "arxiv:2606.02991",
>     "text": "s: History-LIMA and History-SelfInstruct. To evaluate capability and temporal consistency, we introduce History-Event, a benchmark suite for evaluating competence, temporal grounding and data leakage. We release TypewriterLM and all associated resources to support future research on historical language models."
>    },
>    {
>     "cid": 13,
>     "doc_id": "arxiv:2512.14856",
>     "text": "e further propose two methods to improve the efficiency: tied word embedding that shares all embeddings across encoder and decoder, and merged attention that unifies decoder self- and cross-attention into a single joint module. Experiments demonstrate the generality of the adaptation strategy over architectures and modalities as well as the unique strength of the encoder-decoder architecture on long context modeling. Similar to T5Gemma, T5Gemma 2 yields comparable or better pretraining performan"
>    },
>    {
>     "cid": 1647,
>     "doc_id": "arxiv:2606.02991",
>     "text": "orical corpus collected from diverse archival and linguistically annotated sources with extensive data cleaning and leakage mitigation procedures. Furthermore, we introduce lexically grounded instructing tuning, a post-training framework that constraints responses to remain directly grounded in historical source documents. Using this framework we construct two historical instruction tuning datasets: History-LIMA and History-SelfInstruct. To evaluate capability and temporal consistency, we introd"
>    },
>    {
>     "cid": 804,
>     "doc_id": "arxiv:2508.11576",
>     "text": "sized through inter-frame attention, aggregated in the final frame, and subsequently integrated into the query tokens. This emergent mechanism shows that temporal reasoning emerges from inter-visual token interactions under the constraints of causal attention, which implicitly encodes temporal structure. Based on these insights, we propose two efficiency-oriented strategies: staged cross-modal attention and a temporal exit mechanism for early token truncation. Experiments on two benchmarks valid"
>    },
>    {
>     "cid": 803,
>     "doc_id": "arxiv:2508.11576",
>     "text": "o inputs yields minimal degradation in the performance of temporal understanding. In contrast, reversing the frame sequence while preserving the original PEs causes a substantial drop. To explain this behavior, we conduct substantial analysis experiments to trace how temporal information is integrated within the model. We uncover a causal information pathway: temporal cues are progressively synthesized through inter-frame attention, aggregated in the final frame, and subsequently integrated into"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP31",
>   "query": "DocBlocks与You Are What You Train在改善文档翻译上下文利用的训练路径上有何关键差异？",
>   "top5": [
>    {
>     "cid": 1052,
>     "doc_id": "arxiv:2512.17260",
>     "text": "ined via large-scale agentic reinforcement learning, alongside an efficient test-time scaling (TTS) workflow. Through extensive interactions with Lean and other tools, the model continuously accumulates experience during the RL process, substantially enhancing the capability and efficiency of formal theorem proving. Furthermore, leveraging recent advancements in natural language proving, our TTS workflow efficiently bridges the gap between natural and formal languages. Compared to state-of-the-a"
>    },
>    {
>     "cid": 1291,
>     "doc_id": "arxiv:2507.08606",
>     "text": "eves state-of-the-art results. These results demonstrate that a carefully designed attention mechanism can compensate for reduced pre-training data, offering an efficient and effective alternative for document understanding."
>    },
>    {
>     "cid": 1632,
>     "doc_id": "arxiv:2610.36990",
>     "text": "he dominant construction strategy where 56% of all dataset-language instances are translated introducing artifacts and English-centric framing, while culturally grounded content is concentrated in a handful of community-driven benchmarks with narrow language scope. The ecosystem thus forces a trade-off between breadth and validity. Rigor is undermined by benchmark contamination, including translated benchmark leakage and parallel corpus overlap that evade surface-form detection. We synthesize th"
>    },
>    {
>     "cid": 8,
>     "doc_id": "arxiv:2512.24618",
>     "text": "proximately 11T tokens and implemented a multi-stage training strategy. By progressively shifting the pre-training data distribution from general commonsense to complex STEM and agentic tasks, we ensure the model acquires deep cognitive abilities rather than superficial alignment. (3) Scalable Agentic Mid-training: Specifically for the agentic mid-training, we employ diverse data construction schemes to synthesize rich and varied trajectories across math, coding, and tool-use domains. This high-"
>    },
>    {
>     "cid": 7,
>     "doc_id": "arxiv:2512.24618",
>     "text": "t Support: Built on a dense Multi-Latent Attention (MLA) architecture with a novel STEM-oriented vocabulary, Youtu-LLM supports a 128k context window. This design enables robust long-context reasoning and state tracking within a minimal memory footprint, making it ideal for long-horizon agent and reasoning tasks. (2) Principled \"Commonsense-STEM-Agent\" Curriculum: We curated a massive corpus of approximately 11T tokens and implemented a multi-stage training strategy. By progressively shifting th"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP32",
>   "query": "KEEP与基于基因表达知识图谱的多数据集迁移学习方法在融合患者数据的方式上有何关键差异？",
>   "top5": [
>    {
>     "cid": 1125,
>     "doc_id": "arxiv:2507.11866",
>     "text": "ive, the proposed augmentation technique provides more discriminative positive and negative samples, simultaneously improving training efficiency and recommendation performance. Experimental results on five benchmark datasets show that SimDiffRec outperforms the existing baseline models."
>    },
>    {
>     "cid": 1123,
>     "doc_id": "arxiv:2507.11866",
>     "text": "In sequential recommendation systems, data augmentation and contrastive learning techniques have recently been introduced using diffusion models to achieve robust representation learning. However, most of the existing approaches use random augmentation, which risk damaging the contextual information of the original sequence. Accordingly, we propose a Similarity-Guided Diffusion for Contrastive Sequential Recommendation. Our method leverages the similarity between item embedding vectors to genera"
>    },
>    {
>     "cid": 560,
>     "doc_id": "arxiv:2509.01916",
>     "text": "e that leveraging structured biological context improves prediction of interventional outcomes, including unseen perturbation combinations."
>    },
>    {
>     "cid": 668,
>     "doc_id": "arxiv:2509.14603",
>     "text": "ask learning that tailors submodel structures to each client's local data. For system heterogeneity, we introduce a layer-wise knowledge compensation mechanism, enabling clients with varying resources to participate effectively under adaptive model splitting. Theoretical analysis confirms its privacy protection, and experiments on image and wireless sensing tasks demonstrate that PM-SFL consistently improves accuracy, communication efficiency, and robustness to privacy attacks, with particularly"
>    },
>    {
>     "cid": 521,
>     "doc_id": "arxiv:2508.12880",
>     "text": "iding the model away from potential low-quality predictions and toward high-quality outputs. Extensive qualitative and quantitative experiments on text-to-image and text-to-video generation tasks demonstrate that S^2-Guidance delivers superior performance, consistently surpassing CFG and other advanced guidance strategies. Our code will be released."
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP37",
>   "query": "UniRec与UniMixer-V2分别采用什么模型结构组织方式来实现联合优化？",
>   "top5": [
>    {
>     "cid": 314,
>     "doc_id": "arxiv:2606.07520",
>     "text": "e. Our work provides a scalable and robust path for aligning LLMs with unverifiable human instructions."
>    },
>    {
>     "cid": 1514,
>     "doc_id": "arxiv:2603.29844",
>     "text": "licitly encodes intent and serves as the structural bottleneck. A lightweight System-1 policy then decodes this predicted intent together with the current observation into precise robot actions via latent inverse dynamics. To ensure optimization stability, we employ a two-stage training paradigm: a decoupled warmup phase where System-2 learns to predict latent futures while System-1 learns motor control under ground-truth future guidance within a unified feature space, followed by seamless end-t"
>    },
>    {
>     "cid": 1515,
>     "doc_id": "arxiv:2603.29844",
>     "text": "ontrol under ground-truth future guidance within a unified feature space, followed by seamless end-to-end joint optimization. This enables action-aware gradients to refine the VLM backbone in a controlled manner, preserving pre-trained knowledge. Extensive experiments on the RoboCasa GR1 Tabletop benchmark show that DIAL establishes a new state-of-the-art, achieving superior performance with 10x fewer demonstrations than prior methods. Furthermore, by leveraging heterogeneous human demonstration"
>    },
>    {
>     "cid": 160,
>     "doc_id": "arxiv:2510.15283",
>     "text": "emantic embeddings and an efficient FAISS index. These retrieved exemplars dynamically guide the LLM's planning process in two key phases: (1) Task Decomposition, by aligning generated sub-objectives with proven reasoning steps, and (2) Relation Exploration, by providing high-quality auxiliary information to improve relation pruning accuracy. Additionally, we introduce a Smart Lookahead mechanism during relation exploration to improve efficiency by preemptively exploring promising paths and pote"
>    },
>    {
>     "cid": 313,
>     "doc_id": "arxiv:2606.07520",
>     "text": ") to provide rewards for soft constraints. By distilling expertise from frontier models into these tiny models, it achieves high-precision, lightweight evaluation. Extensive evaluations across five benchmarks demonstrate that TinyJudge outperforms the baselines by $\\sim10\\%$ in average performance and $12\\%$ in reward precision. Crucially, it also achieves a $3\\times$ speedup in total training time. Our work provides a scalable and robust path for aligning LLMs with unverifiable human instructio"
>    }
>   ]
>  },
>  {
>   "qid": "p2r6b_HP39",
>   "query": "Demystifying Long Chain-of-Thought Reasoning in LLMs与CoT-Evo分别采用什么处理流程来获得可用于训练的长链思维推理轨迹？",
>   "top5": [
>    {
>     "cid": 330,
>     "doc_id": "arxiv:2605.07461",
>     "text": "the model's generation process. In this work, we introduce Think-with-Rubrics, a novel paradigm for instruction following tasks. Think-with-Rubrics integrates rubric generation into the reasoning context, transforming the rubric from an independent artifact into an internal guidance of LLM's generation. During training, LLM sequentially generates a rubric followed by a response, while a trained rubric verifier provides joint supervision by evaluating the consistency between the answer and the se"
>    },
>    {
>     "cid": 28,
>     "doc_id": "arxiv:2512.12967",
>     "text": "QwenLong-L1.5: Post-Training Recipe for Long-Context Reasoning and Memory Management"
>    },
>    {
>     "cid": 1180,
>     "doc_id": "arxiv:2606.16703",
>     "text": "Sequential Recommender Systems (SRS) predict the next item of interest based on users' interaction histories and have been widely deployed, but hindered by long-tail problem. Large Language Models (LLMs), with strong semantic understanding and reasoning capabilities, offer a promising way to enrich item semantics and have recently been used as embedding generators. However, two fundamental gaps remain. First, current LLM-based embedding methods fail to exploit the model's inner reasoning capacit"
>    },
>    {
>     "cid": 30,
>     "doc_id": "arxiv:2512.12967",
>     "text": "By deconstructing documents into atomic facts and their underlying relationships, and then programmatically composing verifiable reasoning questions, our approach creates high-quality training data at scale, moving substantially beyond simple retrieval tasks to enable genuine long-range reasoning capabilities. (2) Stabilized Reinforcement Learning for Long-Context Training: To overcome the critical instability in long-context RL, we introduce task-balanced sampling with task-specific advantage"
>    },
>    {
>     "cid": 32,
>     "doc_id": "arxiv:2512.12967",
>     "text": "ily long sequences, we develop a memory management framework with multi-stage fusion RL training that seamlessly integrates single-pass reasoning with iterative memory-based processing for tasks exceeding 4M tokens. Based on Qwen3-30B-A3B-Thinking, QwenLong-L1.5 achieves performance comparable to GPT-5 and Gemini-2.5-Pro on long-context reasoning benchmarks, surpassing its baseline by 9.90 points on average. On ultra-long tasks (1M~4M tokens), QwenLong-L1.5's memory-agent framework yields a 9.48"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "qid": "p2r6b_HP18",
    "label": "Not",
    "evidence": "top5未提及MMOA-RAG或Finetune-RAG，无法比较两者训练机制。",
    "doc_ids": ["arxiv:2601.09865", "arxiv:2505.24263", "arxiv:2501.18475", "arxiv:2604.10917"]
  },
  {
    "qid": "p2r6b_HP19",
    "label": "Not",
    "evidence": "top5未涉及ZIP、心理学构念识别或五项提示策略评估。",
    "doc_ids": ["arxiv:2508.17618", "arxiv:2605.28591", "arxiv:2509.01916"]
  },
  {
    "qid": "p2r6b_HP20",
    "label": "Not",
    "evidence": "top5未涉及查询级扰动或不同LLM能力下RAG检索贡献分析。",
    "doc_ids": ["arxiv:2502.16268", "arxiv:2609.13824", "arxiv:2506.04772", "arxiv:2504.11972"]
  },
  {
    "qid": "p2r6b_HP21",
    "label": "Not",
    "evidence": "top5仅涉引用幻觉等片段，未涉及长临床记录或长文档幻觉位置分布。",
    "doc_ids": ["arxiv:2612.23642", "arxiv:2601.05866", "arxiv:2506.13315", "arxiv:2604.03173"]
  },
  {
    "qid": "p2r6b_HP23",
    "label": "Not",
    "evidence": "top5未提及GLoSS或IntuRec，无法比较其利用用户历史的核心机制。",
    "doc_ids": ["arxiv:2601.03259", "arxiv:2602.06935", "arxiv:2604.10917", "arxiv:2606.16703"]
  },
  {
    "qid": "p2r6b_HP25",
    "label": "Not",
    "evidence": "top5未提及DualSpec或CVGR^2，无法比较物品压缩信息弥补差异。",
    "doc_ids": ["arxiv:2507.11866", "arxiv:2503.06139", "arxiv:2602.08678", "arxiv:2503.01905"]
  },
  {
    "qid": "p2r6b_HP26",
    "label": "Not",
    "evidence": "top5未提及Argument-Based Comparative QA Benchmark或CUS-QA。",
    "doc_ids": ["arxiv:2606.10296", "arxiv:2504.11972", "arxiv:2505.21072", "arxiv:2505.15776"]
  },
  {
    "qid": "p2r6b_HP28",
    "label": "Not",
    "evidence": "top5未提及TaciTree或Memory-T1，也无多会话历史定位机制。",
    "doc_ids": ["arxiv:2606.02991", "arxiv:2512.14856", "arxiv:2508.11576"]
  },
  {
    "qid": "p2r6b_HP31",
    "label": "Not",
    "evidence": "top5未提及DocBlocks或You Are What You Train及文档翻译训练路径。",
    "doc_ids": ["arxiv:2512.17260", "arxiv:2507.08606", "arxiv:2610.36990", "arxiv:2512.24618"]
  },
  {
    "qid": "p2r6b_HP32",
    "label": "Not",
    "evidence": "top5未提及KEEP或基因表达知识图谱多数据集迁移学习方法。",
    "doc_ids": ["arxiv:2507.11866", "arxiv:2509.01916", "arxiv:2509.14603", "arxiv:2508.12880"]
  },
  {
    "qid": "p2r6b_HP37",
    "label": "Not",
    "evidence": "top5未提及UniRec或UniMixer-V2，无法比较联合优化模型结构。",
    "doc_ids": ["arxiv:2606.07520", "arxiv:2603.29844", "arxiv:2510.15283"]
  },
  {
    "qid": "p2r6b_HP39",
    "label": "Not",
    "evidence": "top5未提及Demystifying Long Chain-of-Thought Reasoning或CoT-Evo处理流程。",
    "doc_ids": ["arxiv:2605.07461", "arxiv:2512.12967", "arxiv:2606.16703"]
  }
]
