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
>   "qid": "p2r3_RP02",
>   "query": "结构化输入方法与基于压缩指令的压缩策略在缩短思维链的着力点上有何不同？",
>   "top5": [
>    {
>     "cid": 329,
>     "doc_id": "arxiv:2605.07461",
>     "text": "Rubrics have been extensively utilized for evaluating unverifiable, open-ended tasks, with recent research incorporating them into reward systems for reinforcement learning. However, existing frameworks typically treat rubrics only as external evaluator disjointed from the policy's primary reasoning trace. Such design confines rubrics to post-hoc measurement, leaving them unable to actively guide the model's generation process. In this work, we introduce Think-with-Rubrics, a novel paradigm for"
>    },
>    {
>     "cid": 1513,
>     "doc_id": "arxiv:2603.29844",
>     "text": "y, frequently degrading its rich semantic representations. To address these limitations, we introduce DIAL, a framework bridging high-level decision making and low-level motor execution through a differentiable latent intent bottleneck. Specifically, a VLM-based System-2 performs latent world modeling by synthesizing latent visual foresight within the VLM's native feature space; this foresight explicitly encodes intent and serves as the structural bottleneck. A lightweight System-1 policy then d"
>    },
>    {
>     "cid": 330,
>     "doc_id": "arxiv:2605.07461",
>     "text": "the model's generation process. In this work, we introduce Think-with-Rubrics, a novel paradigm for instruction following tasks. Think-with-Rubrics integrates rubric generation into the reasoning context, transforming the rubric from an independent artifact into an internal guidance of LLM's generation. During training, LLM sequentially generates a rubric followed by a response, while a trained rubric verifier provides joint supervision by evaluating the consistency between the answer and the se"
>    },
>    {
>     "cid": 13,
>     "doc_id": "arxiv:2512.14856",
>     "text": "e further propose two methods to improve the efficiency: tied word embedding that shares all embeddings across encoder and decoder, and merged attention that unifies decoder self- and cross-attention into a single joint module. Experiments demonstrate the generality of the adaptation strategy over architectures and modalities as well as the unique strength of the encoder-decoder architecture on long context modeling. Similar to T5Gemma, T5Gemma 2 yields comparable or better pretraining performan"
>    },
>    {
>     "cid": 67,
>     "doc_id": "arxiv:2602.05258",
>     "text": "Rotary Positional Embedding (RoPE) is a key component of context scaling in Large Language Models (LLMs). While various methods have been proposed to adapt RoPE to longer contexts, their guiding principles generally fall into two categories: (1) out-of-distribution (OOD) mitigation, which scales RoPE frequencies to accommodate unseen positions, and (2) Semantic Modeling, which posits that the attention scores computed with RoPE should always prioritize semantically similar tokens. In this work,"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP03",
>   "query": "语义条件消息传递与概率节点—关系等变在知识图谱基础模型跨图泛化中分别针对什么局限？",
>   "top5": [
>    {
>     "cid": 765,
>     "doc_id": "arxiv:2606.28225",
>     "text": "Temporal link prediction is usually evaluated by predictive performance on unseen edges, but in probabilistic temporal graphs this criterion can conflate model error with irreducible uncertainty. We study this issue by characterising an inherent estimation--prediction tradeoff in binary logistic models where regimes that maximise Fisher information and improve parameter recoverability are also those with the highest entropy, making individual predictions intrinsically harder even under perfect p"
>    },
>    {
>     "cid": 767,
>     "doc_id": "arxiv:2606.28225",
>     "text": "erive the Cramér--Rao bound and validate the tradeoff between parameter estimation error and irreducible predictive loss. Our results show that predictive accuracy alone may not reflect whether a model has learned the underlying causal mechanism, motivating benchmarks that distinguish reducible model error from intrinsic process uncertainty."
>    },
>    {
>     "cid": 766,
>     "doc_id": "arxiv:2606.28225",
>     "text": "se with the highest entropy, making individual predictions intrinsically harder even under perfect parameter recovery. We propose a probabilistic causal framework for generating temporal graphs with transient edges and known ground-truth causal structure, allowing temporal link prediction to be evaluated jointly with causal parameter recovery. For the proposed binary logistic parametrisation, we derive the Cramér--Rao bound and validate the tradeoff between parameter estimation error and irreduc"
>    },
>    {
>     "cid": 715,
>     "doc_id": "arxiv:2507.23495",
>     "text": "ertainty is moderate to high, (2) causal effects differ substantially between structures, and (3) loss functions are sufficiently sensitive to the size of the causal effect. We prove optimality results of our suggested methodological solution under regularity conditions and demonstrate through simulations that modern causal discovery methods can provide, within limits, the necessary quantification. Our framework complements existing robust causal inference approaches by addressing a distinct sou"
>    },
>    {
>     "cid": 559,
>     "doc_id": "arxiv:2509.01916",
>     "text": "ized inference, while the causal decoder remains a latent SCM with soft interventions. Assuming samples are i.i.d. within each intervention regime, we show that GraCE-VAE inherits the identifiability guarantees of causal discrepancy VAEs and identifies the latent causal graph and intervention targets up to the standard equivalence class. Experiments on three CRISPR perturbation datasets demonstrate that leveraging structured biological context improves prediction of interventional outcomes, incl"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP04",
>   "query": "多维度LLM反馈训练与基于自动指标的摘要评价在关注的质量维度上有何不同？",
>   "top5": [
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
>     "cid": 1702,
>     "doc_id": "arxiv:2605.28591",
>     "text": "rametric knowledge about the structural traits that characterize evaluations. Similar to dataset contamination, where benchmark exposure leads to higher performance through memorization, we hypothesize that models trained on texts describing evaluation practices may implicitly learn to recognize and respond to evaluation-like contexts, for instance, through exposure to scientific articles or social media posts about AI benchmarking. To test this, we fine-tune models on synthetic documents descri"
>    },
>    {
>     "cid": 280,
>     "doc_id": "arxiv:2609.13824",
>     "text": "Large language models (LLMs) are increasingly used to evaluate the responses of other language models. This approach, known as LLM-as-a-Judge, is faster and cheaper than human evaluation. However, a judge may produce consistent scores without necessarily agreeing with human evaluators. In this work, we study this issue using two local open-weight LLM judges, LLaMA-3-8B and Qwen2.5-7B. We evaluate 300 responses generated by an instruction-tuned GPT-2 (124M) model for 100 questions covering five c"
>    },
>    {
>     "cid": 1133,
>     "doc_id": "arxiv:2506.13315",
>     "text": "In Sequential Recommendation Systems (SRSs), Transformer models show remarkable performance but face computation cost challenges when modeling long-term user behavior sequences due to the quadratic complexity of the dot-product attention mechanism. By approximating the dot-product attention, linear attention provides an efficient option with linear complexity. However, existing linear attention methods face two limitations: 1) they often use learnable position encodings, which incur extra comput"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP05",
>   "query": "用于股票走势预测的新闻情绪方法与价格时间序列技术分析方法在核心输入信息上有何不同？",
>   "top5": [
>    {
>     "cid": 199,
>     "doc_id": "arxiv:2612.23642",
>     "text": "inguish claim errors from relation errors. To control retrieval cost, a graph-guided scheduler prioritizes highly connected units and reuses evidence across related units only when a coverage checker finds sufficient information for the target proposition. Otherwise, the system retrieves new evidence. We evaluate RelGraph-Judge on four complementary factuality benchmarks under a matched backbone, audit its relation predictions on a human-annotated subset of naturally generated responses, and use"
>    },
>    {
>     "cid": 1244,
>     "doc_id": "arxiv:2612.08838",
>     "text": "In this study, we investigate how response length affects the nugget-level stance distribution of information in large language model (LLM)-based conversational search. The balance of pro and con information presented in system responses may influence user opinion formation, but it remains unclear whether changing response length also changes this balance. We focus on eleven controversial topics, such as \"Are social networking sites good for our society?\" For each topic, we generated ten pro-, n"
>    },
>    {
>     "cid": 1253,
>     "doc_id": "arxiv:2501.02635",
>     "text": "The ability to predict a user's information need would have wide-ranging implications, from saving time and effort to mitigating vocabulary gaps. We study how to interactively predict a user's information need by letting them select a pre-search context (e.g., a paragraph, sentence, or singe word) and specify an optional partial search intent (e.g., \"how\", \"why\", \"applications\", etc.). We examine how various generative language models can explicitly make this prediction by generating a question"
>    },
>    {
>     "cid": 1246,
>     "doc_id": "arxiv:2612.08838",
>     "text": "d to contain fewer neutral nuggets and a higher proportion of nuggets aligned with the stance implied by the query than long responses. This tendency is especially clear for con-stance queries and is observed in both LLMs. We also find that the strength of this effect varies depending on the topic. These findings suggest that response length should be considered as a factor that can influence the balance of viewpoints presented in conversational search."
>    },
>    {
>     "cid": 1709,
>     "doc_id": "arxiv:2607.23514",
>     "text": ". Our experiments yield 16 findings, highlighting three key results: (1) Dynamic evaluation reduces but does not eliminate contamination risks, as 17.09\\%--29.30\\% of post-cut-off claims remain potentially contaminated; (2) Many newly published claims can be verified either directly or by synthesizing multiple pieces of public knowledge available before the cut-off; and (3) Contamination can induce statistically significant inflation in MAFC performance, increasing Macro-F1 by up to 11.34 points"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP06",
>   "query": "提示工程结合对比微调的文本嵌入方案与跨语言最小对评测框架在语言覆盖范围上有何不同？",
>   "top5": [
>    {
>     "cid": 1632,
>     "doc_id": "arxiv:2610.36990",
>     "text": "he dominant construction strategy where 56% of all dataset-language instances are translated introducing artifacts and English-centric framing, while culturally grounded content is concentrated in a handful of community-driven benchmarks with narrow language scope. The ecosystem thus forces a trade-off between breadth and validity. Rigor is undermined by benchmark contamination, including translated benchmark leakage and parallel corpus overlap that evade surface-form detection. We synthesize th"
>    },
>    {
>     "cid": 1128,
>     "doc_id": "arxiv:2511.18740",
>     "text": "in the textual modality and often miss users' fine-grained interests, especially when shaped by rich visual signals such as product images or movie posters. Multimodal Large Language Models (MLLMs) offer a promising alternative by aligning text and vision in a shared semantic space. A prevalent training paradigm applies Supervised Fine-Tuning (SFT) followed by Direct Preference Optimization (DPO) to model user preferences. Yet, two core challenges remain: 1) Imbalanced sample hardness, where ran"
>    },
>    {
>     "cid": 1364,
>     "doc_id": "arxiv:2501.05497",
>     "text": "ation method. We also show that, in some scenarios, text classification can improve when supported by bounding box information."
>    },
>    {
>     "cid": 1363,
>     "doc_id": "arxiv:2501.05497",
>     "text": "ay life (balance sheets, purchase orders, receipts), there is a lack of public datasets for training machine learning models for this type of document. In this investigation we propose a method to generate new, synthetic, layout information that can help overcoming this data shortage. According to our results, the proposed method performs better than LayoutTransformer, another popular layout generation method. We also show that, in some scenarios, text classification can improve when supported b"
>    },
>    {
>     "cid": 1631,
>     "doc_id": "arxiv:2610.36990",
>     "text": "lysis reveals that coverage is wide but thin with 36% of evaluated languages appearing in only a single benchmark, entire regions (Oceania, the Americas, Central Asia) are near-zero, and a stark task equity gap leaves low-resource languages evaluated on only 1-3 task categories versus 14 for high-resource languages. Representativeness is structurally compromised: translation from English remains the dominant construction strategy where 56% of all dataset-language instances are translated introdu"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP07",
>   "query": "推理时对比提示与双向量句子嵌入在语义表示策略上有何不同？",
>   "top5": [
>    {
>     "cid": 1523,
>     "doc_id": "arxiv:2505.22050",
>     "text": "Reinforced Reasoning for Embodied Planning"
>    },
>    {
>     "cid": 1197,
>     "doc_id": "arxiv:2505.16865",
>     "text": "LARES: Latent Reasoning for Sequential Recommendation"
>    },
>    {
>     "cid": 328,
>     "doc_id": "arxiv:2605.07461",
>     "text": "Think-with-Rubrics: From External Evaluator to Internal Reasoning Guidance"
>    },
>    {
>     "cid": 329,
>     "doc_id": "arxiv:2605.07461",
>     "text": "Rubrics have been extensively utilized for evaluating unverifiable, open-ended tasks, with recent research incorporating them into reward systems for reinforcement learning. However, existing frameworks typically treat rubrics only as external evaluator disjointed from the policy's primary reasoning trace. Such design confines rubrics to post-hoc measurement, leaving them unable to actively guide the model's generation process. In this work, we introduce Think-with-Rubrics, a novel paradigm for"
>    },
>    {
>     "cid": 1200,
>     "doc_id": "arxiv:2505.16865",
>     "text": "turing dynamic and intricate user interest patterns. A key difference of LARES lies in refining all input tokens at each implicit reasoning step to improve the computation utilization. To fully unlock the model's reasoning potential, we design a two-phase training strategy: (1) Self-supervised pre-training (SPT) with dual alignment objectives; (2) Reinforcement post-training (RPT). During the first phase, we introduce trajectory-level alignment and step-level alignment objectives, which enable t"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP08",
>   "query": "代码生成中的对抗结构化提示与思维链的理论扰动传播分析，分别揭示了哪些鲁棒性表现？",
>   "top5": [
>    {
>     "cid": 329,
>     "doc_id": "arxiv:2605.07461",
>     "text": "Rubrics have been extensively utilized for evaluating unverifiable, open-ended tasks, with recent research incorporating them into reward systems for reinforcement learning. However, existing frameworks typically treat rubrics only as external evaluator disjointed from the policy's primary reasoning trace. Such design confines rubrics to post-hoc measurement, leaving them unable to actively guide the model's generation process. In this work, we introduce Think-with-Rubrics, a novel paradigm for"
>    },
>    {
>     "cid": 173,
>     "doc_id": "arxiv:2512.02772",
>     "text": "he same goal, these paradigms have evolved in isolation, using distinct assumptions, datasets, and evaluation protocols. This separation has created a research schism that hinders their collective progress. In this work, we take a decisive step toward bridging this divide. We introduce UniFact, a unified evaluation framework that enables direct, instance-level comparison between FV and HD by dynamically generating model outputs and corresponding factuality labels. Through large-scale experiments"
>    },
>    {
>     "cid": 353,
>     "doc_id": "arxiv:2510.07315",
>     "text": "ass@k and captures only functional correctness, overlooking non-functional instructions that users routinely apply. In this paper, we hypothesize that instruction following is the missing piece underlying vibe check besides functional correctness. To quantify models' code instruction-following capabilities with measurable signals, we present VeriCode, a taxonomy of 30 verifiable code instructions together with deterministic verifiers. We use the taxonomy to augment established evaluation suites,"
>    },
>    {
>     "cid": 1061,
>     "doc_id": "arxiv:2605.28512",
>     "text": "adds chain-of-thought scaffolding to elicit rather than merely probe latent CLB competency. Cross-evaluating ten Lean~4 theorem provers on CLB competency in S2B-LM and miniF2F whole-proof performance, we find correlational and causal evidence of our claim: First, a necessary-condition analysis via quadrant test yields p=0.004, with model scale being ruled out as a confound. Second, extracting a CLB-encoding activation direction from DeepSeek-Prover-V2-7B using S2B-LM traces via Contrastive Activ"
>    },
>    {
>     "cid": 1395,
>     "doc_id": "arxiv:2506.14087",
>     "text": "formance. Given the diverse temporal patterns across sampling scales and the inherent multi-scale forecasting capabilities of TSFMs, we adopt a causal perspective to analyze finetuning process, through which we highlight the critical importance of explicitly modeling multiple scales and reveal the shortcomings of naive approaches. Focusing on \\textit{encoder-based} TSFMs, we propose \\textbf{M}ulti\\textbf{\\textsc{s}}cale \\textbf{\\textsc{f}}ine\\textbf{\\textsc{t}}uning (\\textbf{MSFT}), a simple yet"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP09",
>   "query": "ParamMute与FaithfulRAG在应对参数知识与检索上下文冲突时，对参数知识分别采取何种处理策略？",
>   "top5": [
>    {
>     "cid": 1180,
>     "doc_id": "arxiv:2606.16703",
>     "text": "Sequential Recommender Systems (SRS) predict the next item of interest based on users' interaction histories and have been widely deployed, but hindered by long-tail problem. Large Language Models (LLMs), with strong semantic understanding and reasoning capabilities, offer a promising way to enrich item semantics and have recently been used as embedding generators. However, two fundamental gaps remain. First, current LLM-based embedding methods fail to exploit the model's inner reasoning capacit"
>    },
>    {
>     "cid": 1206,
>     "doc_id": "arxiv:2505.15776",
>     "text": "approach combines Self-Driven Policy Warm-Up to address the cold-start problem through retrieval-guided self-distillation, followed by Retrieval-Guided Reinforcement Learning with a specially designed rank-incentive reward shaping mechanism that addresses the sparsity issue in conventional retrieval metrics. Extensive experiments on TopiOCQA and QReCC datasets demonstrate that ConvSearch-R1 significantly outperforms previous state-of-the-art methods, achieving over 10% improvement on the challen"
>    },
>    {
>     "cid": 1204,
>     "doc_id": "arxiv:2505.15776",
>     "text": "Conversational search systems require effective handling of context-dependent queries that often contain ambiguity, omission, and coreference. Conversational Query Reformulation (CQR) addresses this challenge by transforming these queries into self-contained forms suitable for off-the-shelf retrievers. However, existing CQR approaches suffer from two critical constraints: high dependency on costly external supervision from human annotations or large language models, and insufficient alignment be"
>    },
>    {
>     "cid": 1150,
>     "doc_id": "arxiv:2602.08678",
>     "text": "introduces a novel Fisher-weighted knowledge-screening mechanism that dynamically identifies outdated knowledge by estimating parameter-level conflicts between the old model and new data, selectively removing obsolete knowledge while preserving compatible historical patterns. This dynamic balance between stability and adaptability allows our method to achieve state-of-the-art performance in incremental SR. Specifically, SA-CAISR improves Recall@20 by 2.0% on average across datasets, while reduci"
>    },
>    {
>     "cid": 138,
>     "doc_id": "arxiv:2511.08798",
>     "text": "undant questioning. We demonstrate the versatility of this formulation through two applications. First, SAGE-Agent uses structured uncertainty for inference-time question selection, achieving 7-39% higher coverage on ambiguous tasks while reducing clarification questions by 1.5-2.7x compared to strong prompting and uncertainty-based baselines. Second, we show that structured uncertainty provides effective training signals: uncertainty-guided reward modeling boosts When2Call accuracy from 36.5% t"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP13",
>   "query": "重排序模型在指令遵循与位置变化上的表现是否一致？",
>   "top5": [
>    {
>     "cid": 1344,
>     "doc_id": "arxiv:2610.21300",
>     "text": "dels (seven models from three providers, through six routes) the same request repeatedly, with the deterministic sampling settings each accepted; every deployment returned differing assessments for at least one request, and in twelve the label changed. Reducing reasoning where the interface allows it did not reduce the variation, and prompts of retrieved passages removed it only for the smallest models. The same open-weight model was reproducible or not depending only on how it was served. A pip"
>    },
>    {
>     "cid": 2,
>     "doc_id": "arxiv:2512.12167",
>     "text": "role during pretraining, providing an important inductive bias that significantly facilitates convergence. Second, over-reliance on this explicit positional information is also precisely what prevents test-time generalization to sequences of unseen length, even when using popular PE-scaling methods. Third, positional embeddings are not an inherent requirement of effective language modeling and can be safely removed after pretraining, following a short recalibration phase. Empirically, DroPE yie"
>    },
>    {
>     "cid": 1105,
>     "doc_id": "arxiv:2510.24592",
>     "text": "l statements, assess its semantic fidelity, and self-correct identified errors through progressive refinement. To effectively train this reflective model, we introduce Prospective Bounded Sequence Optimization (PBSO), which employs different rewards at different sequence positions to ensure that the model develops both accurate autoformalization and correct semantic validations, preventing superficial critiques that would undermine the purpose of reflection. Extensive experiments across four aut"
>    },
>    {
>     "cid": 405,
>     "doc_id": "arxiv:2602.13073",
>     "text": "r only a subset of layers per step. Our key insight is that residual connections guarantee gradient flow through identity paths, while AdamW momentum provides implicit updates for non-selected layers. We interpret LCSB as Block Coordinate Descent on the LoRA parameter space, providing theoretical justification for convergence. LCSB achieves up to 1.40\\times speedup with less than 2\\% quality degradation across five models and three tasks. Surprisingly, in 4-bit quantized settings, LCSB exhibits"
>    },
>    {
>     "cid": 382,
>     "doc_id": "arxiv:2601.09865",
>     "text": "Correction notice (v2). Two implementation issues affect these experiments. All LoRA training ran under DeepSpeed, which replaced the optimizer passed to the Trainer with AdamW at a constant learning rate, so the Muon and Adam arms used the same optimizer. The cross-entropy term was computed without the next-token shift, so the preference for alpha = 1 reflects that objective rather than the value of the teacher. Each comparison also uses a single GPTQ quantization, and repeated quantizations di"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP14",
>   "query": "ClinIQLink与IMB在数据构成和评估设计上有何关键差异？",
>   "top5": [
>    {
>     "cid": 1154,
>     "doc_id": "arxiv:2505.22130",
>     "text": "Specifically, ConsRec constructs a user-interacted item graph, learns item similarities from their text representations, and then extracts the maximum connected subgraph from the user-interacted item graph for denoising items. Experimental results on the Yelp and Amazon Product datasets illustrate that ConsRec achieves a 13% improvement over baseline recommendation models, showing its effectiveness in denoising user-interacted items. Further analysis reveals that the denoised interaction histor"
>    },
>    {
>     "cid": 459,
>     "doc_id": "arxiv:2503.21721",
>     "text": "e experiments across multiple recently proposed text-to-image models and diverse prompt datasets, cFreD exhibits a higher correlation with human judgments compared to statistical metrics , including metrics trained with human preferences. Our findings validate cFreD as a robust, future-proof metric for the systematic evaluation of text conditioned models, standardizing benchmarking in this rapidly evolving field. We release our evaluation toolkit and benchmark."
>    },
>    {
>     "cid": 150,
>     "doc_id": "arxiv:2606.04874",
>     "text": "asks and 200 \\tau^2-bench tasks, where APB-guided refinement consistently improves plan correctness, plan grade, and downstream execution metrics across three representative models. APB thus serves as an upstream diagnostic complement to execution benchmarks. The APB benchmark and code are available in \\href{this https URL}{this URL}."
>    },
>    {
>     "cid": 338,
>     "doc_id": "arxiv:2506.04772",
>     "text": "ss the quality of different revisions. Then, we investigate reference-free evaluation metrics from related NLP domains. Additionally, we examine LLM-as-a-judge approaches, analysing their ability to assess revisions with and without a gold reference. Our results show that LLMs effectively assess instruction-following but struggle with correctness, while domain-specific metrics provide complementary insights. We find that a hybrid approach combining LLM-as-a-judge evaluation and task-specific met"
>    },
>    {
>     "cid": 234,
>     "doc_id": "arxiv:2601.05866",
>     "text": "d Network (recalling) pathways. We introduce FACTUM (Framework for Attesting Citation Trustworthiness via Underlying Mechanisms), a framework of four mechanistic scores: Contextual Alignment (CAS), Attention Sink Usage (BAS), Parametric Force (PFS), and Pathway Alignment (PAS). Our analysis reveals that correct citations are consistently marked by higher parametric force (PFS) and greater use of the attention sink (BAS) for information synthesis. Crucially, we find that \"one-size-fits-all\" theor"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP16",
>   "query": "EPPO与ORAC在探索机制上分别如何利用不确定性信息？",
>   "top5": [
>    {
>     "cid": 780,
>     "doc_id": "arxiv:2601.22736",
>     "text": "les, but not with more data, which we call non-ID uncertainty. The upper and lower bounds to this intersection are obtained by solving min-max and max-min problems with neural causal models by searching over all distributions that the dataset might have been sampled from, and all SCMs that entail the corresponding distribution. We demonstrate via extensive experiments on synthetic and real-world datasets that our algorithm can determine when collecting more samples will not help determine the be"
>    },
>    {
>     "cid": 1112,
>     "doc_id": "arxiv:2610.24944",
>     "text": "o,...Épi is designed to support human understanding by connecting computational results to explicit methods and mathematical arguments that researchers can examine and build upon."
>    },
>    {
>     "cid": 779,
>     "doc_id": "arxiv:2601.22736",
>     "text": "und the empirical observational distribution and obtaining the intersection of causal effect bounds for all distributions in this confidence set. This allows us to distinguish the part of the interval that can be reduced by collecting more samples, which we call sample uncertainty, from the part that can only be reduced by observing more variables, such as latent confounders or instrumental variables, but not with more data, which we call non-ID uncertainty. The upper and lower bounds to this in"
>    },
>    {
>     "cid": 1109,
>     "doc_id": "arxiv:2610.24944",
>     "text": "We present Épi, an autonomous research agent that sustains investigations across model sessions and evolves its methods through accumulated experience. Épi combines persistent research history, hierarchical memory, branching and independent review to maintain research continuity, learn from experiments, and explore and revisit alternative approaches. Its experiments run across session boundaries, and a fixed verifier evaluates their outputs. Épi produced 120 record-setting results, comprising 20"
>    },
>    {
>     "cid": 137,
>     "doc_id": "arxiv:2511.08798",
>     "text": "ion of structured uncertainty that operates directly over tool parameters and their domains, cleanly separating specification uncertainty (what the user wants) from model uncertainty (what the LLM predicts). Our formulation uses Expected Value of Perfect Information (EVPI) to quantify the disambiguation value of each potential question, balanced against aspect-based cost modeling that prevents redundant questioning. We demonstrate the versatility of this formulation through two applications. Fir"
>    }
>   ]
>  },
>  {
>   "qid": "p2r3_RP17",
>   "query": "多模态大语言模型视觉与语言信息整合不佳的症结可分别归到哪些环节？",
>   "top5": [
>    {
>     "cid": 1632,
>     "doc_id": "arxiv:2610.36990",
>     "text": "he dominant construction strategy where 56% of all dataset-language instances are translated introducing artifacts and English-centric framing, while culturally grounded content is concentrated in a handful of community-driven benchmarks with narrow language scope. The ecosystem thus forces a trade-off between breadth and validity. Rigor is undermined by benchmark contamination, including translated benchmark leakage and parallel corpus overlap that evade surface-form detection. We synthesize th"
>    },
>    {
>     "cid": 1631,
>     "doc_id": "arxiv:2610.36990",
>     "text": "lysis reveals that coverage is wide but thin with 36% of evaluated languages appearing in only a single benchmark, entire regions (Oceania, the Americas, Central Asia) are near-zero, and a stark task equity gap leaves low-resource languages evaluated on only 1-3 task categories versus 14 for high-resource languages. Representativeness is structurally compromised: translation from English remains the dominant construction strategy where 56% of all dataset-language instances are translated introdu"
>    },
>    {
>     "cid": 388,
>     "doc_id": "arxiv:2604.09034",
>     "text": "The rapid evolution of Large Language Models (LLMs) has significantly impacted the field of natural language processing, but their growing complexity raises concerns about resource usage and transparency. Addressing these challenges, we participated in the NeurIPS LLM Efficiency Challenge, aiming to fine-tune a foundation model within stringent constraints. Our focus was the LLaMa2 70 billion model, optimized on a single A100 40GB GPU within a 24-hour limit. Our methodology hinged on a custom da"
>    },
>    {
>     "cid": 1665,
>     "doc_id": "arxiv:2604.19016",
>     "text": "n3-8B and DeepSeek-R1-Distill-Qwen-7B). Empirically, culturally fine-tuned models improve joint HHH by 4%-6%, reduce cultural failures by 18%, achieve 10%-12% efficiency gains, and limit leakage to 0.3%."
>    },
>    {
>     "cid": 1363,
>     "doc_id": "arxiv:2501.05497",
>     "text": "ay life (balance sheets, purchase orders, receipts), there is a lack of public datasets for training machine learning models for this type of document. In this investigation we propose a method to generate new, synthetic, layout information that can help overcoming this data shortage. According to our results, the proposed method performs better than LayoutTransformer, another popular layout generation method. We also show that, in some scenarios, text classification can improve when supported b"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "qid": "p2r3_RP02",
    "label": "Not",
    "evidence": "候选仅涉评分规则、视觉意图瓶颈、T5Gemma与RoPE，未提结构化输入或压缩指令缩短思维链。",
    "doc_ids": ["arxiv:2605.07461", "arxiv:2603.29844", "arxiv:2512.14856", "arxiv:2602.05258"]
  },
  {
    "qid": "p2r3_RP03",
    "label": "Not",
    "evidence": "候选讨论时序链接预测、因果发现与GraCE-VAE，未涉及知识图谱基础模型或两类泛化机制。",
    "doc_ids": ["arxiv:2606.28225", "arxiv:2507.23495", "arxiv:2509.01916"]
  },
  {
    "qid": "p2r3_RP04",
    "label": "Not",
    "evidence": "候选聚焦数据泄漏、评测污染、LLM判官与推荐线性注意力，无多维反馈训练或摘要自动评价维度。",
    "doc_ids": ["arxiv:2505.24263", "arxiv:2605.28591", "arxiv:2609.13824", "arxiv:2506.13315"]
  },
  {
    "qid": "p2r3_RP05",
    "label": "Not",
    "evidence": "候选涉及事实性、会话搜索立场与信息需求预测，未涉及股票新闻情绪或价格技术分析输入。",
    "doc_ids": ["arxiv:2612.23642", "arxiv:2612.08838", "arxiv:2501.02635", "arxiv:2607.23514"]
  },
  {
    "qid": "p2r3_RP06",
    "label": "Not",
    "evidence": "虽有跨语言基准覆盖分析，但未提提示工程+对比微调嵌入或跨语言最小对评测框架。",
    "doc_ids": ["arxiv:2610.36990", "arxiv:2511.18740", "arxiv:2501.05497"]
  },
  {
    "qid": "p2r3_RP07",
    "label": "Not",
    "evidence": "候选为具身规划、序列推荐潜在推理及评分规则，未涉及推理时对比提示或双向量句嵌入。",
    "doc_ids": ["arxiv:2505.22050", "arxiv:2505.16865", "arxiv:2605.07461"]
  },
  {
    "qid": "p2r3_RP08",
    "label": "Not",
    "evidence": "候选涉代码指令遵循、定理证明CLB等，但未回答对抗结构化提示及思维链扰动传播的鲁棒性。",
    "doc_ids": ["arxiv:2605.07461", "arxiv:2512.02772", "arxiv:2510.07315", "arxiv:2605.28512", "arxiv:2506.14087"]
  },
  {
    "qid": "p2r3_RP09",
    "label": "Not",
    "evidence": "候选为推荐、会话检索与知识筛选，未出现ParamMute、FaithfulRAG或参数-检索冲突处理策略。",
    "doc_ids": ["arxiv:2606.16703", "arxiv:2505.15776", "arxiv:2602.08678", "arxiv:2511.08798"]
  },
  {
    "qid": "p2r3_RP13",
    "label": "Not",
    "evidence": "候选讨论输出可复现性、位置编码与LoRA训练，未评估重排序模型在指令遵循与位置变化上的一致性。",
    "doc_ids": ["arxiv:2610.21300", "arxiv:2512.12167", "arxiv:2510.24592", "arxiv:2602.13073", "arxiv:2601.09865"]
  },
  {
    "qid": "p2r3_RP14",
    "label": "Not",
    "evidence": "候选涉及推荐去噪、图像指标、计划基准与引用评估，均未出现ClinIQLink或IMB及其数据/评估设计。",
    "doc_ids": ["arxiv:2505.22130", "arxiv:2503.21721", "arxiv:2606.04874", "arxiv:2506.04772", "arxiv:2601.05866"]
  },
  {
    "qid": "p2r3_RP16",
    "label": "Not",
    "evidence": "候选仅涉因果不确定性、Épi代理与问题选择，未提及EPPO、ORAC或二者探索机制。",
    "doc_ids": ["arxiv:2601.22736", "arxiv:2610.24944", "arxiv:2511.08798"]
  },
  {
    "qid": "p2r3_RP17",
    "label": "Not",
    "evidence": "候选涉及多语言评测、LLM效率、文化微调与版面生成，未分析多模态大模型视语整合不佳环节。",
    "doc_ids": ["arxiv:2610.36990", "arxiv:2604.09034", "arxiv:2604.19016", "arxiv:2501.05497"]
  }
]
