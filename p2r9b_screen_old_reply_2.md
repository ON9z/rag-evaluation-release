# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是旧结论可答性审计员。下面每条给出旧 query、其 gold_answer、以及旧语料按 BGE hybrid+rerank 取出的 top10 候选文本（截断展示；仅用于旧-330 正控，不是实验检索）。请严格判断仅依据这些 top10 文本能否回答旧 query，并与 gold_answer 对齐：
> Full：top10 能完整回答且与 gold_answer 关键结论一致；Partial：含相关具体信息但不足以完整回答；Not：不能回答。
> 不要仅因同主题给 Partial。只输出 JSON 数组，每项 {"idx":0,"label":"Full|Partial|Not","evidence":"<=60字","doc_ids":["..."]}。
> 
> 待审条目：
> [
>  {
>   "idx": 12,
>   "query": "动态聚类文档压缩与线索锚定推理分别依靠什么机制处理含噪或冗余的检索内容？",
>   "gold_answer": "EDC2-RAG 利用文档间潜在关系并同时删除不相关信息和冗余内容来压缩检索文档；ClueAnchor 先从检索内容抽取关键线索，并在不同知识配置下生成多条推理路径，再依据给定上下文通过奖励式偏好优化选出最合适路径，因而对噪声或部分相关内容更具韧性。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.03165",
>     "text": "Efficient Dynamic Clustering-Based Document Compression for Retrieval-Augmented-Generation"
>    },
>    {
>     "doc_id": "arxiv:2504.03165",
>     "text": "neration results. To address these limitations, we propose an Efficient Dynamic Clustering-based document Compression framework (EDC2-RAG) that utilizes latent inter-document relat"
>    },
>    {
>     "doc_id": "arxiv:2510.19340",
>     "text": "and document length strongly affect dense retrieval performance. In this paper, we introduce CoRECT (Controlled Retrieval Evaluation of Compression Techniques), a framework for lar"
>    },
>    {
>     "doc_id": "arxiv:2505.13757",
>     "text": "LLM-Based Compact Reranking with Document Features for Scientific Retrieval"
>    },
>    {
>     "doc_id": "arxiv:2510.19340",
>     "text": "Dense retrieval systems have proven to be effective across various benchmarks, but require substantial memory to store large search indices. Recent advances in embedding compressio"
>    },
>    {
>     "doc_id": "arxiv:2504.12140",
>     "text": "results show that incorporating multiple translation paradigms improves document-level translation quality and inference speed compared to prompting and agent-based methods."
>    },
>    {
>     "doc_id": "arxiv:2511.22176",
>     "text": "Focused Chain-of-Thought: Efficient LLM Reasoning via Structured Input Information"
>    },
>    {
>     "doc_id": "arxiv:2511.22176",
>     "text": "pproach. Inspired by cognitive psychology, we introduce Focused Chain-of-Thought (F-CoT), which separates information extraction from the reasoning process. F-CoT first organizes t"
>    },
>    {
>     "doc_id": "arxiv:2501.17039",
>     "text": "Dense encoders and LLM-based rerankers struggle with long documents: single-vector representations dilute fine-grained relevance, while cross-encoders are often too expensive for p"
>    },
>    {
>     "doc_id": "arxiv:2502.09390",
>     "text": "te that SQuARE significantly surpasses traditional CoT prompts and existing rephrase-and-respond methods. By systematically decomposing queries, SQuARE advances LLM capabilities in"
>    }
>   ]
>  },
>  {
>   "idx": 13,
>   "query": "长链思维的分块压缩与推理效率基准在评价目标上存在怎样的互补关系？",
>   "gold_answer": "R1-Compress 通过片段内压缩和片段间搜索选出短而连贯的序列，目标是减少 token 用量同时保持相近推理准确率；Think-Bench 则把推理过程、结果质量和思维链特征分开考察，并揭示模型在简单问题上仍生成冗长链、思维链质量高不等于效率高。二者一方面给出缩短序列并保持准确性的方法，另一方面提供识别冗余并区分质量与效率的评测依据。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2505.22113",
>     "text": "THINK-Bench: Evaluating Thinking Efficiency and Chain-of-Thought Quality of Large Reasoning Models"
>    },
>    {
>     "doc_id": "arxiv:2503.01141",
>     "text": "and our framework provides a benchmark to help researchers evaluate progress in reasoning efficiency. Our work also highlights the importance of adaptive compression -- giving shor"
>    },
>    {
>     "doc_id": "arxiv:2505.22113",
>     "text": "Our analysis reveals that most LRMs exhibit overthinking in handling easy questions, generating unnecessarily lengthy reasoning chains. While many LRMs demonstrate high CoT quality"
>    },
>    {
>     "doc_id": "arxiv:2503.01141",
>     "text": "estion level: each task has an intrinsic 'token complexity' - a minimal number of tokens required for successful problem-solving. We show how token complexity enables us to compute"
>    },
>    {
>     "doc_id": "arxiv:2405.07765",
>     "text": "verall F1 score of 60.7, lagging behind human performance by 12.3 points. We analyse baselines' performance across different dataset attributes such as different skills required fo"
>    },
>    {
>     "doc_id": "arxiv:2503.07018",
>     "text": "e significantly improves the ability of LLMs to reason over long-term conversations with implicit contextual dependencies."
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": "Current RAG retrievers are designed primarily for human readers, emphasizing complete, readable, and coherent paragraphs. However, LLMs benefit more from precise, compact, and well"
>    },
>    {
>     "doc_id": "arxiv:2510.01510",
>     "text": "somorphism-invariant link-level functions over KGs. Empirically, Flock perfectly solves our new diagnostic dataset Petals where current KGFMs fail, and achieves state-of-the-art pe"
>    },
>    {
>     "doc_id": "arxiv:2508.14614",
>     "text": "Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity"
>    },
>    {
>     "doc_id": "arxiv:2504.20157",
>     "text": "Toward Evaluative Thinking: Meta Policy Optimization with Evolving Reward Models"
>    }
>   ]
>  },
>  {
>   "idx": 14,
>   "query": "LLM 评判者在测试时扩展流程与真实开放任务中分别暴露出的可靠性局限是什么？",
>   "gold_answer": "在测试时扩展中，LLM 评判者虽可在响应重排上与结果奖励模型竞争，但在步骤级束搜索中持续弱于过程奖励模型，其自然语言评语目前也无助于把生成器引向更好回答；在真实开放任务中，已校准评判者常与人类判断弱相关甚至负相关。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2408.13006",
>     "text": "more theoretically interpretable evaluation metrics and explicitly mitigating LLM internal inconsistency from reliability metrics. We develop an open-source framework to evaluate, "
>    },
>    {
>     "doc_id": "arxiv:2410.20833",
>     "text": "dings indicating a self-preference in rating tasks, our results reveal no significant self-preference effect in RAG frameworks. Instead, we observe that factual accuracy significan"
>    },
>    {
>     "doc_id": "arxiv:2408.13006",
>     "text": "LLM-as-a-Judge has been widely applied to evaluate and compare different LLM alignmnet approaches (e.g., RLHF and DPO). However, concerns regarding its reliability have emerged, du"
>    },
>    {
>     "doc_id": "arxiv:2504.19076",
>     "text": "of LLMs in IR evaluation."
>    },
>    {
>     "doc_id": "arxiv:2505.07610",
>     "text": "onstrating the practical value of attribution-based explainability in guiding LLM behavior."
>    },
>    {
>     "doc_id": "arxiv:2509.21732",
>     "text": "loyment in real-world applications."
>    },
>    {
>     "doc_id": "arxiv:2408.13006",
>     "text": "e reliability and also demonstrate our developed framework by comparing various LLM judges on two common alignment datasets (i.e., TL;DR Summarization and HH-RLHF-Helpfulness). Our"
>    },
>    {
>     "doc_id": "arxiv:2605.27810",
>     "text": "Large language models (LLMs) offer strong semantic representations for ranking, but processing candidate texts within limited contexts and repeatedly invoking an LLM for candidate-"
>    },
>    {
>     "doc_id": "arxiv:2505.13757",
>     "text": "of document semantics, expands candidate coverage, and retains critical details required for precise ranking. Experiments on LitSearch and CSFCube show that CoRank significantly im"
>    },
>    {
>     "doc_id": "arxiv:2505.08823",
>     "text": "orate knowledge-distillation pipelines on standard language-modeling benchmarks without adding model complexity. These results indicate that careful normalization alone can close m"
>    }
>   ]
>  },
>  {
>   "idx": 15,
>   "query": "两种强化学习方法在不确定性下实现保守性所采用的可计算机制有何不同？",
>   "gold_answer": "一种方法把离线偏好强化学习构造成策略与模型之间的双人博弈，以可处理的方式施加保守性而无需显式置信集；另一种则在悲观原则下构造并优化目标域性能的保守估计，由此给出性能下界并避免负迁移。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2508.17448",
>     "text": "The goal of robust constrained reinforcement learning (RL) is to optimize an agent's performance under the worst-case model uncertainty while satisfying safety or resource constrai"
>    },
>    {
>     "doc_id": "arxiv:2505.19630",
>     "text": "ints are vague. Traditional multi-turn dialogue methods based on supervised learning are constrained by static data-driven paradigms, lacking generalizability and struggling to int"
>    },
>    {
>     "doc_id": "arxiv:2502.16328",
>     "text": "The primary goal of reinforcement learning is to develop decision-making policies that prioritize optimal performance, frequently without considering safety. In contrast, safe rein"
>    },
>    {
>     "doc_id": "arxiv:2508.17448",
>     "text": "Rectified Robust Policy Optimization for Model-Uncertain Constrained Reinforcement Learning without Strong Duality"
>    },
>    {
>     "doc_id": "arxiv:2508.17448",
>     "text": "ncertainty set diameter is controlled in a specific level. Empirical results in a grid-world environment validate the effectiveness of our approach, demonstrating that RRPO achieve"
>    },
>    {
>     "doc_id": "arxiv:2501.15228",
>     "text": "ed separately through supervised fine-tuning, which can lead to misalignments between the objectives of individual components and the overarching aim of generating accurate answers"
>    },
>    {
>     "doc_id": "arxiv:2505.18447",
>     "text": "g negative transfer. We construct two types of conservative estimations, rigorously characterize their effectiveness, and develop efficient distributed algorithms with convergence "
>    },
>    {
>     "doc_id": "arxiv:2505.18447",
>     "text": "Pessimism Principle Can Be Effective: Towards a Framework for Zero-Shot Transfer Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2501.07755",
>     "text": "Performance Optimization of Ratings-Based Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2501.15228",
>     "text": "Improving Retrieval-Augmented Generation through Multi-Agent Reinforcement Learning"
>    }
>   ]
>  },
>  {
>   "idx": 16,
>   "query": "余弦相似度所刻画的嵌入空间几何关系，在图像文本表示与句子表示中分别能可靠揭示什么？",
>   "gold_answer": "在图像文本表示中，与模态均值向量的余弦相似度可准确估计实例的一致性度量，且模态间隔优化了图像与文本一致性分布的匹配；在句子表示中，余弦相似度只反映浅层的共同点或差异，不能预测具体任务表现，语言信息更多编码在不同维度的加权组合中。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2411.14517",
>     "text": "estimated by simply computing the cosine similarity to the modality mean vector. Furthermore, we find that CLIP's modality gap optimizes the matching of the conformity distribution"
>    },
>    {
>     "doc_id": "arxiv:2510.22897",
>     "text": "Charting the Design Space of Neural Graph Representations for Subgraph Matching"
>    },
>    {
>     "doc_id": "arxiv:2502.01341",
>     "text": "Aligning visual features with language embeddings is a key challenge in vision-language models (VLMs). The performance of such models hinges on having a good connector that maps vi"
>    },
>    {
>     "doc_id": "arxiv:2502.01341",
>     "text": "noisy inputs, leading to misalignment between the modalities. In this work, we propose a novel vision-text alignment method, AlignVLM, that maps visual features to a weighted avera"
>    },
>    {
>     "doc_id": "arxiv:2510.22897",
>     "text": "charted. We undertake the first comprehensive exploration of this space, featuring such axes as attention-based vs. soft permutation-based interaction between query and corpus grap"
>    },
>    {
>     "doc_id": "arxiv:2502.01341",
>     "text": "AlignVLM: Bridging Vision and Language Latent Spaces for Multimodal Understanding"
>    },
>    {
>     "doc_id": "arxiv:2506.21170",
>     "text": "Cosmos: Compressed and Smooth Latent Space for Text Diffusion Modeling"
>    },
>    {
>     "doc_id": "arxiv:2506.21170",
>     "text": "representations. We introduce Cosmos, a novel approach to text generation that operates entirely in a compressed, smooth latent space tailored specifically for diffusion. This spac"
>    },
>    {
>     "doc_id": "arxiv:2510.22897",
>     "text": "Subgraph matching is vital in knowledge graph (KG) question answering, molecule design, scene graph, code and circuit search, etc. Neural methods have shown promising results for s"
>    },
>    {
>     "doc_id": "arxiv:2508.14614",
>     "text": "Close is Good Enough: Component-Based Synthesis Modulo Logical Similarity"
>    }
>   ]
>  },
>  {
>   "idx": 17,
>   "query": "两种安全强化学习方法在不确定性下降低风险时所依赖的核心机制有何不同？",
>   "gold_answer": "一种方法用最优传输量化动作相关的不确定性，并把该分数纳入决策目标以偏向结果更可预测的动作，从而降低进入不安全状态的概率；另一种方法指出强对偶在鲁棒约束强化学习中一般不成立，因而直接在原始问题上优化，在模型不确定下寻求近似最优的可行策略并保持安全。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2502.16328",
>     "text": "The primary goal of reinforcement learning is to develop decision-making policies that prioritize optimal performance, frequently without considering safety. In contrast, safe rein"
>    },
>    {
>     "doc_id": "arxiv:2507.08793",
>     "text": "Optimistic Exploration for Risk-Averse Constrained Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2502.16328",
>     "text": "Optimal Transport-Guided Safety in Temporal Difference Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2507.08793",
>     "text": "Risk-averse Constrained Reinforcement Learning (RaCRL) aims to learn policies that minimise the likelihood of rare and catastrophic constraint violations caused by an environment's"
>    },
>    {
>     "doc_id": "arxiv:2508.17448",
>     "text": "ncertainty set diameter is controlled in a specific level. Empirical results in a grid-world environment validate the effectiveness of our approach, demonstrating that RRPO achieve"
>    },
>    {
>     "doc_id": "arxiv:2505.18447",
>     "text": "Transfer reinforcement learning aims to derive a near-optimal policy for a target environment with limited data by leveraging abundant data from related source domains. However, it"
>    },
>    {
>     "doc_id": "arxiv:2612.34377",
>     "text": "# Title:Beyond Averages: Learning with Annotator Disagreement in STS\nBy leveraging the disaggregated SemEval-2015 dataset (Soft-STS-15), this paper proposes and compares two disagr"
>    },
>    {
>     "doc_id": "arxiv:2505.18447",
>     "text": "Pessimism Principle Can Be Effective: Towards a Framework for Zero-Shot Transfer Reinforcement Learning"
>    },
>    {
>     "doc_id": "arxiv:2507.17786",
>     "text": "Reinforcement Learning for Accelerated Aerodynamic Shape Optimisation"
>    },
>    {
>     "doc_id": "arxiv:2509.23976",
>     "text": "Smart contract-based automation of financial derivatives offers substantial efficiency gains, but its real-world adoption is constrained by the complexity of translating financial "
>    }
>   ]
>  },
>  {
>   "idx": 18,
>   "query": "两类基于大语言模型的文档重排方法在组织候选文档内容供模型评分时有何不同？",
>   "gold_answer": "一类先选出并聚合最相关的文本块，再连同每篇文档的摘要一起送入LLM评分，以同时保留局部证据和全局语义；另一类先基于类别、章节、关键词等语义特征提取紧凑文档表示进行粗排，再对粗排靠前的候选使用全文做细排，以扩大候选覆盖并保留细节。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2509.07759",
>     "text": "We systematize the evolution from classical lexical and early neural models to modern pre-trained (PLM) and large language models (LLMs), covering key paradigms like passage aggreg"
>    },
>    {
>     "doc_id": "arxiv:2505.13757",
>     "text": "keywords, and propose a training-free, model-agnostic reranking framework for scientific retrieval called CoRank. The framework involves three stages: (i) offline extraction of doc"
>    },
>    {
>     "doc_id": "arxiv:2505.08823",
>     "text": "Large language models (LLMs) have transformed natural-language processing, yet their scale makes real-world deployment costly. Post-training quantization reduces memory and computa"
>    },
>    {
>     "doc_id": "arxiv:2402.09906",
>     "text": "All text-based language problems can be reduced to either generation or embedding. Current models only perform well at one or the other. We introduce generative representational in"
>    },
>    {
>     "doc_id": "arxiv:2502.08026",
>     "text": "Contextual Subspace Manifold Projection for Structural Refinement of Large Language Model Representations"
>    },
>    {
>     "doc_id": "arxiv:2502.05395",
>     "text": "of embeddings provides greater interpretability in lexical modeling, facilitating enhanced generalization capabilities across diverse text processing tasks."
>    },
>    {
>     "doc_id": "arxiv:2502.08026",
>     "text": "refinements did not introduce significant trade-offs in model efficiency or inference speed. Comparisons with standard embedding refinement techniques highlighted that structured m"
>    },
>    {
>     "doc_id": "arxiv:2510.15511",
>     "text": "Transformer components such as non-linear activations and normalization are inherently non-injective, suggesting that different inputs could map to the same output and prevent exac"
>    },
>    {
>     "doc_id": "arxiv:2505.08823",
>     "text": "orate knowledge-distillation pipelines on standard language-modeling benchmarks without adding model complexity. These results indicate that careful normalization alone can close m"
>    },
>    {
>     "doc_id": "arxiv:2510.22733",
>     "text": "rves the efficiency and representational quality of the base embedding model while significantly improving its reranking performance. Empirically, \\textrm{E}^2\\text{Rank} achieves "
>    }
>   ]
>  },
>  {
>   "idx": 19,
>   "query": "两种低资源机器翻译方法在平行数据受限时分别依靠什么途径弥补数据不足？",
>   "gold_answer": "一种在仅有平行圣经数据、双语词典和高资源语单语目标域语料的条件下评估域适应方法，并发现最简单的DALI最有效；另一种使用分片示例提示按句法覆盖检索翻译示例，还可通过枢轴分片提示在缺少直接平行数据时完成翻译。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2504.14669",
>     "text": "The rise of Large Language Models (LLMs) has reshaped machine translation (MT), but multilingual MT still relies heavily on parallel data for supervised fine-tuning (SFT), facing c"
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "Compensating for Data with Reasoning: Low-Resource Machine Translation with LLMs"
>    },
>    {
>     "doc_id": "arxiv:2412.00966",
>     "text": "Many of the world's languages have insufficient data to train high-performing general neural machine translation (NMT) models, let alone domain-specific models, and often the only "
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "input and retrieves translation examples based on syntactic coverage, along with Pivoted Fragment-Shot, an extension that enables translation without direct parallel data. We evalu"
>    },
>    {
>     "doc_id": "arxiv:2505.18683",
>     "text": "Machine translation (MT) systems that support low-resource languages often struggle on specialized domains. While researchers have proposed various techniques for domain adaptation"
>    },
>    {
>     "doc_id": "arxiv:2412.00966",
>     "text": "From Priest to Doctor: Domain Adaptation for Low-Resource Neural Machine Translation"
>    },
>    {
>     "doc_id": "arxiv:2511.17153",
>     "text": "Automatic post-editing (APE) aims to correct errors in machine-translated text, enhancing translation quality, while reducing the need for human intervention. Despite advances in n"
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "Large Language Models (LLMs) have demonstrated strong capabilities in multilingual machine translation, sometimes even outperforming traditional neural systems. However, previous r"
>    },
>    {
>     "doc_id": "arxiv:2505.22299",
>     "text": "achieves superior zero-shot retrieval performance on web search and low-resource retrieval tasks, but also performs better on negative-constraint queries. Our scource code and data"
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "into and between the studied low-resource languages, with syntactic coverage positively correlating with translation quality; (2) Models with stronger reasoning abilities make more"
>    }
>   ]
>  },
>  {
>   "idx": 20,
>   "query": "两类面向低资源语言的机器翻译方案在构建翻译能力时分别依赖哪些资源和技术路径？",
>   "gold_answer": "一类把神经机器翻译与由既有术语表和翻译记忆引导的大语言模型后编辑结合，并让用户协作建设术语资源；另一类探索在NLLB-200多语翻译模型中加入新语言的微调能力，并配套发布平行语料和适配车臣语的句子编码器。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2412.00966",
>     "text": "Many of the world's languages have insufficient data to train high-performing general neural machine translation (NMT) models, let alone domain-specific models, and often the only "
>    },
>    {
>     "doc_id": "arxiv:2505.18683",
>     "text": "Machine translation (MT) systems that support low-resource languages often struggle on specialized domains. While researchers have proposed various techniques for domain adaptation"
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "into and between the studied low-resource languages, with syntactic coverage positively correlating with translation quality; (2) Models with stronger reasoning abilities make more"
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "Large Language Models (LLMs) have demonstrated strong capabilities in multilingual machine translation, sometimes even outperforming traditional neural systems. However, previous r"
>    },
>    {
>     "doc_id": "arxiv:2509.16914",
>     "text": "ese-Uyghur and Chinese-Tibetan approaches that of Chinese-English translation. CUTE represents the largest open-source corpus for Uyghur and Tibetan languages to date, and we demon"
>    },
>    {
>     "doc_id": "arxiv:2412.00966",
>     "text": "From Priest to Doctor: Domain Adaptation for Low-Resource Neural Machine Translation"
>    },
>    {
>     "doc_id": "arxiv:2412.00966",
>     "text": "valuate a set of methods from both low-resource NMT and DA in a realistic setting, in which we aim to translate between a high-resource and a low-resource language with access to o"
>    },
>    {
>     "doc_id": "arxiv:2511.07003",
>     "text": "Beyond English: Toward Inclusive and Scalable Multilingual Machine Translation with LLMs"
>    },
>    {
>     "doc_id": "arxiv:2505.22293",
>     "text": "imited, if any, improvements when translating from a low-resource to a high-resource language, where zero-shot prompting already yields satisfactory results. We publicly release ou"
>    },
>    {
>     "doc_id": "arxiv:2411.01474",
>     "text": "Byte-based machine translation systems have shown significant potential in massively multilingual settings. Unicode encoding, which maps each character to specific byte(s), elimina"
>    }
>   ]
>  },
>  {
>   "idx": 21,
>   "query": "两项信息检索评估研究分别指出了哪些会削弱性能结论可比性的变异来源？",
>   "gold_answer": "一项研究指出随机种子的变化会使transformer类检索模型出现很大性能波动而统计模型较稳定，因而小于0.02的差异被当作改进并不可靠；另一项研究指出嵌入压缩的最优方法会随模型而变，并且语料规模与文档长度也会强烈影响稠密检索表现，因此需要受控的大规模比较。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2503.08046",
>     "text": "lly assess retrieval and reranking models on multi-condition robustness, monotonic relevance ranking, and query format sensitivity. Our findings reveal that existing retrieval and "
>    },
>    {
>     "doc_id": "arxiv:2502.13506",
>     "text": "ueries with extensive negation, to assess the generalisability of negation understanding. Our findings suggest that fine-tuning on one dataset does not reliably improve performance"
>    },
>    {
>     "doc_id": "arxiv:2410.17194",
>     "text": "Knowledge Editing (KE) algorithms alter models' weights to perform targeted updates to incorrect, outdated, or otherwise unwanted factual associations. To better identify the possi"
>    },
>    {
>     "doc_id": "arxiv:2612.33328",
>     "text": "Typed decision models predict probability distributions over a specified answer set given an input state and a question. This makes them a natural fit for reranking in information "
>    },
>    {
>     "doc_id": "arxiv:2508.20408",
>     "text": "models. This degradation intensifies under a more demanding condition: when the candidate pool per question is expanded from four options to one thousand, the strongest retriever's"
>    },
>    {
>     "doc_id": "arxiv:2502.01523",
>     "text": "ers accordingly. Experiments demonstrate that models considering conditions before answering improve answer accuracy by 11.75%, with an additional 7.15% gain when conditions are ex"
>    },
>    {
>     "doc_id": "arxiv:2510.07238",
>     "text": "ble portion of samples in the widely used factuality benchmarks are outdated, leading to unreliable assessments of LLM factuality. We hope our work can provide a testbed to assess "
>    },
>    {
>     "doc_id": "arxiv:2512.06938",
>     "text": "l to unseen target lengths. Experiments on two widely used news-summarization benchmarks validate these findings."
>    },
>    {
>     "doc_id": "arxiv:2508.16265",
>     "text": "eralization, demonstrating that synthetically generated, unannotated QA data can significantly boost performance, particularly for low-resource languages. M3T-Bench establishes a n"
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": "e truncated text containing the minimum sufficient clues for answering the question as fine-tuning targets, thereby enabling efficient RAG reasoning. Experiments on three QA datase"
>    }
>   ]
>  },
>  {
>   "idx": 22,
>   "query": "RPO与CompSelect在提升RAG对检索知识的利用上采取了怎样不同的技术路径？",
>   "gold_answer": "RPO通过奖励模型中的检索相关性隐表示，把检索评估与回答生成整合到同一模型，从而按检索相关性自适应利用多源知识；CompSelect则用线索提取器、重排器和截断器组织紧凑线索，在最小充分线索集下完成RAG推理。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2501.13726",
>     "text": "While Retrieval-Augmented Generation (RAG) has exhibited promise in utilizing external knowledge, its generation process heavily depends on the quality and accuracy of the retrieve"
>    },
>    {
>     "doc_id": "arxiv:2501.13726",
>     "text": "that previous methods necessitate the additional procedure to assess the retrieval quality. Notably, RPO is the only RAG-dedicated alignment approach that quantifies the awareness "
>    },
>    {
>     "doc_id": "arxiv:2501.13726",
>     "text": "eration. To this end, we introduce the Retrieval Preference Optimization (RPO), a lightweight and effective alignment method to adaptively leverage multi-source knowledge based on "
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": "iently extracting and organizing answer-relevant clues from large-scale documents while reducing LLM reasoning costs remains a challenge for RAG. Inspired by Occam's razor, we fram"
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": ". In this paper, we propose CompSelect, a Compact clue Selection mechanism for LLM-centric RAG, consisting of a clue extractor, a reranker, and a truncator. (1) The clue extractor "
>    },
>    {
>     "doc_id": "arxiv:2502.11811",
>     "text": "e truncated text containing the minimum sufficient clues for answering the question as fine-tuning targets, thereby enabling efficient RAG reasoning. Experiments on three QA datase"
>    },
>    {
>     "doc_id": "arxiv:2501.13726",
>     "text": "RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation"
>    },
>    {
>     "doc_id": "arxiv:2601.19535",
>     "text": "Most conventional Retrieval-Augmented Generation (RAG) pipelines rely on relevance-based retrieval, which often misaligns with utility -- that is, whether the retrieved passages ac"
>    },
>    {
>     "doc_id": "arxiv:2505.10792",
>     "text": "Retrieval-Augmented Generation (RAG) has emerged as a powerful framework to improve factuality in large language models (LLMs) by grounding their outputs in retrieved documents. Ho"
>    },
>    {
>     "doc_id": "arxiv:2505.17238",
>     "text": "Personalizing Student-Agent Interactions Using Log-Contextualized Retrieval Augmented Generation (RAG)"
>    }
>   ]
>  },
>  {
>   "idx": 23,
>   "query": "RealFactBench与考察事实性基准时效性的研究在提升事实性评测可信度上分别补充了什么能力？",
>   "gold_answer": "RealFactBench扩展了面向真实错误信息场景的评测覆盖，涵盖知识验证、谣言检测和事件核查等任务，包含多模态内容并引入Unknown Rate考察不确定性处理；考察事实性基准时效性的研究则用最新事实检索流程和多项指标量化基准老化，揭示大量过期样本会导致不可靠的模型事实性评估。二者分别补充了任务覆盖与不确定性评估，以及时间有效性与基准可靠性诊断。",
>   "top10": [
>    {
>     "doc_id": "arxiv:2506.12538",
>     "text": "Large Language Models (LLMs) hold significant potential for advancing fact-checking by leveraging their capabilities in reasoning, evidence retrieval, and explanation generation. H"
>    },
>    {
>     "doc_id": "arxiv:2506.12538",
>     "text": "more nuanced assessment of models' ability to handle uncertainty and balance between over-conservatism and over-confidence. Extensive experiments on 7 representative LLMs and 4 MLL"
>    },
>    {
>     "doc_id": "arxiv:2506.12538",
>     "text": "ark designed to assess the fact-checking capabilities of LLMs and MLLMs across diverse real-world tasks, including Knowledge Validation, Rumor Detection, and Event Verification. Re"
>    },
>    {
>     "doc_id": "arxiv:2506.12538",
>     "text": "RealFactBench: A Benchmark for Evaluating Large Language Models in Real-World Fact-Checking"
>    },
>    {
>     "doc_id": "arxiv:2502.06006",
>     "text": "ean toward supporting them, but often struggle with more complex claims requiring indirect reasoning. While some existing benchmarks and methods target retrieval for fact-checking,"
>    },
>    {
>     "doc_id": "arxiv:2508.12355",
>     "text": "tensive, while existing benchmarks often rely on synthetic data, restrict the task to yes/no questions, or apply unverified automated annotation. To advance research in this area, "
>    },
>    {
>     "doc_id": "arxiv:2508.20408",
>     "text": "leased embedding checkpoints with their original base LLMs and evaluate both sets on a factuality benchmark. Across every model evaluated, the embedding variants achieve markedly l"
>    },
>    {
>     "doc_id": "arxiv:2410.17194",
>     "text": "Knowledge Editing (KE) algorithms alter models' weights to perform targeted updates to incorrect, outdated, or otherwise unwanted factual associations. To better identify the possi"
>    },
>    {
>     "doc_id": "arxiv:2508.20408",
>     "text": "are significantly higher than those for incorrect ones (p < 0.01), indicating decisions driven largely by surface-level semantic proximity rather than factual reasoning. To probe t"
>    },
>    {
>     "doc_id": "arxiv:2409.12941",
>     "text": "systems, comprehensive evaluation becomes crucial. To this end, we propose FRAMES (Factuality, Retrieval, And reasoning MEasurement Set), a high-quality evaluation dataset designed"
>    }
>   ]
>  }
> ]

---

## 顾问答复

[
  {
    "idx": 12,
    "label": "Partial",
    "evidence": "仅见EDC2利用文档间潜在关系；缺ClueAnchor抽取线索、多路径生成与奖励选择机制，亦未离去冗余",
    "doc_ids": ["arxiv:2504.03165"]
  },
  {
    "idx": 13,
    "label": "Partial",
    "evidence": "有Think-Bench过思考/CoT质量及自适应压缩、token复杂度；缺R1-Compress片段内外搜索机制",
    "doc_ids": ["arxiv:2505.22113", "arxiv:2503.01141"]
  },
  {
    "idx": 14,
    "label": "Not",
    "evidence": "仅泛称LLM评判存在可靠性与内部一致性问题，未涉测试时扩展重排/束搜索及开放任务校准弱相关",
    "doc_ids": []
  },
  {
    "idx": 15,
    "label": "Partial",
    "evidence": "仅见悲观原则下两类保守估计并避免负迁移；缺离线偏好RL的策模型博弈及无需显式置信集机制",
    "doc_ids": ["arxiv:2505.18447"]
  },
  {
    "idx": 16,
    "label": "Partial",
    "evidence": "支持余弦相似度估计模态均值一致性及模态间隔分布匹配；缺句子表示浅层性、不能预测任务表现等结论",
    "doc_ids": ["arxiv:2411.14517"]
  },
  {
    "idx": 17,
    "label": "Partial",
    "evidence": "仅有OT引导安全标题及RRPO片段；缺动作不确定性纳入目标、无强对偶直接原问题优化等机制",
    "doc_ids": ["arxiv:2502.16328", "arxiv:2508.17448"]
  },
  {
    "idx": 18,
    "label": "Partial",
    "evidence": "CoRank显示依关键词等离线提取并三阶段重排；缺另一类聚合相关块+文档摘要供LLM评分",
    "doc_ids": ["arxiv:2505.13757"]
  },
  {
    "idx": 19,
    "label": "Partial",
    "evidence": "明确分片示例按句法覆盖检索及枢轴分片；缺圣经/词典/单语资源与DALI最有效结论",
    "doc_ids": ["arxiv:2505.22293"]
  },
  {
    "idx": 20,
    "label": "Not",
    "evidence": "仅泛论低资源MT、LLM多语或语料；未提NMT+LLM术语/翻译记忆后编辑及NLLB-200车臣语适配",
    "doc_ids": []
  },
  {
    "idx": 21,
    "label": "Not",
    "evidence": "无随机种子波动或嵌入压缩/语料规模/文档长度影响结论；仅见鲁棒、查询格式等其它稳健性",
    "doc_ids": []
  },
  {
    "idx": 22,
    "label": "Full",
    "evidence": "RPO基于检索质量感知对齐、自适应利用多源知识；CompSelect用提取/重排/截断保留最小充分线索",
    "doc_ids": ["arxiv:2501.13726", "arxiv:2502.11811"]
  },
  {
    "idx": 23,
    "label": "Partial",
    "evidence": "RealFactBench覆盖知识验证、谣言检测、事件核查并评估不确定性；缺基准时效性/过期样本诊断研究",
    "doc_ids": ["arxiv:2506.12538"]
  }
]
