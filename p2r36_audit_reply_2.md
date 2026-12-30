# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是中文问答质检员。下面每条给出两篇论文全文（文本1、文本2）、候选 query、answer、quote1、quote2。请逐条审核：query 是否为单一自然问句；query 的回答是否两篇都必需（both_required）；query 是否不泄漏答案/quote（no_leak）；两篇是否确有可比较关系（relation_real）；quote1/quote2 是否逐字来自对应文本并支撑 answer（quotes_support）。任一项不满足则 verdict=ISSUE，否则 PASS。
> 只输出一个 JSON 数组，每项恰好 7 键：{"pid":"P2R36C001","verdict":"PASS","both_required":true,"no_leak":true,"relation_real":true,"quotes_support":true,"reason":"..."}；顺序与输入一致，无缺失/重复/额外项；不要输出其他文字。
> 
> 待审条目：
> [
>  {
>   "pid": "P2R36C005",
>   "文本1": "DualGate: Early Stopping for Reasoning Language Models via Selective KV Cache Probing\n\nReasoning language models often continue thinking after their answers have stabilized, yet convergence does not guarantee correctness, and generating trial answers to check whether to stop adds decoding overhead and complicates state restoration in hybrid recurrent architectures. We present \\textbf{DualGate}, an adaptive early-stopping framework that separates redundancy detection from correctness prediction through selective key-value (KV) cache probing. The first gate monitors representation drift, relative KV norm, and page-level cache similarity for sustained signs of redundancy; only then does the second gate activate a learned, read-only probe that queries the KV cache of full-attention layers to predict whether stopping would yield a correct answer. DualGate ends reasoning only when both gates agree, avoiding trial decoding and state rollback. In offline replay on Qwen3.5-9B (using checkpoints subsampled by completed trace length), the three-probe ensemble saves 72.1\\%, 43.1\\%, and 13.8\\% of total tokens on GSM8K, MATH-500, and AIME, with paired 95\\% accuracy-delta lower bounds exceeding $-1$ percentage point on each benchmark. In a separate live test on 16 paired problems at a 2K cap, DualGate yields a $1.59\\times$ speedup.",
>   "文本2": "SourceKV: Efficient KV Retrieval for Long-Context LLM Inference via Head-Level Index Sharing\n\nLong-context LLM inference is increasingly constrained by the KV cache, whose memory footprint and per-step access cost grow with context length. To mitigate this bottleneck, KV retrieval preserves the complete historical cache for later access and dynamically selects a subset of KV pairs at each decode step. However, many existing retrieval methods reduce per-head selection cost by grouping tokens into pages and ranking pages rather than individual positions. We instead reduce full-history scoring along the head dimension. We find that each KV head can reuse token indices from one of a few source KV heads, yielding outputs closer to those under its own token-level top-$b$ indices than those from page-level proxies. Based on this observation, we propose SourceKV, which performs one-time offline calibration to select source heads and target-to-source routes. During decoding, only the selected source heads perform token-level scoring over the complete history; each KV head reuses its routed source indices and computes attention with its own retrieved KV pairs. Experiments on four long-context benchmarks and six models spanning dense, MoE, and hybrid-attention architectures show that SourceKV matches or outperforms all evaluated KV cache compression baselines while remaining close to FullKV, with 17.7% lower decode latency than FreeKV on an A800 GPU at 128K context.",
>   "query": "DualGate与SourceKV在利用KV cache降低推理开销的机制上有何不同？",
>   "answer": "DualGate通过选择性探测KV cache来提前终止推理：先由第一门监测冗余迹象，再由第二门用只读探针查询全注意力层的KV cache以判断停止是否仍能得到正确答案，只有两门同意才停止；SourceKV则通过离线校准选择源KV头和路由，使各KV头复用源头的token级索引，只有源头对完整历史评分，从而降低长上下文解码延迟。",
>   "quote1": "a learned, read-only probe that queries the KV cache of full-attention layers",
>   "quote2": "each KV head can reuse token indices from one of a few source KV heads"
>  },
>  {
>   "pid": "P2R36C006",
>   "文本1": "Count Bytes, Not Vectors: At Equal Storage, Many Low-Bit Vectors Beat Few Full-Precision Ones\n\nLate-interaction retrievers such as ColPali store about a thousand vectors per page, totalling 258 KB in bf16. A page's size in bits is its number of vectors x dimensions per vector x bits per dimension, so a compressor can reduce any of the three. With the dimensions fixed by the retriever, most compressors either keep fewer vectors or store every vector in fewer bits, and are evaluated on that axis alone. We compare compressors at equal bytes per page, from 256 B to 16 KB. When k-means merges each page's vectors into centroids, storing more centroids at 1-2 bits per dimension beats storing fewer centroids in bf16 at every budget up to 4 KB. On ViDoRe v1 at 1 KB, 64 centroids at 1 bit score 12.6 nDCG@5 points above 4 centroids in bf16. The effect holds for a second retriever and on ViDoRe v2 and v3. No compressor we test, whether it prunes, merges or quantises, significantly beats k-means with 1-bit centroids at any budget.",
>   "文本2": "Bits Are Cheap, Dimensions Are Not: Compression Hurts Language Models by Erasing Their Own Signal\n\nCompressing language-model representations, whether by quantization or dimensionality reduction, is standardly guided by mean squared error (MSE). Yet MSE fails to predict functional harm: scaling up a 1-bit Lloyd-Max quantized hidden state increases MSE by 16% while cutting output KL divergence by up to 48%, and at matched per-token MSE, dropping principal components inflicts 5.5-11.7x more damage than random noise. We show that compression error splits orthogonally into signal erasure (attenuation of the token's own state, $-ax$) and uncorrelated noise ($n$). Language models tolerate noise far better than erasure, unifying precision and rank on one axis: 3-bit quantization is 3% erasure, 1-bit is 36%, and dropping a dimension is 100%. Across 23 compressors, five LLMs, three depths, and two domains (460 settings), a synthetic perturbation copying only subspace erasure and noise energy reproduces output KL within $1.5\\times$ in 96% of cases (vs. 36% for error magnitude alone) and predicts scaling direction in 15/15 settings, with sparse autoencoders marking its boundary. In gated MLPs, 76-91% of this excess damage flows through the ~20% of downstream neurons active per token, and the erasure penalty holds across 19 LLMs (0.4B-15B). For sub-2-bit KV caches, penalizing dropped blocks and rescaling attenuated values raises pooled GSM8K and HumanEval accuracy from 28.3% to 48.4% at 1 bit and from 52.9% to 63.0% at 1.5 bits (vs. 67.5% uncompressed).",
>   "query": "ColPali 的 k-means 质心压缩与语言模型的 Lloyd-Max 量化、主成分降维在比特精度和向量数量或维度的权衡上有何不同？",
>   "answer": "在等字节预算下，ColPali 用更多 1–2 比特质心替代更少 bf16 质心可在 4 KB 以内取得更好结果，说明低精度保留更多向量更有利；语言模型方面，MSE 不能预测功能损伤，压缩误差分为自身状态擦除与噪声，丢弃维度相当于 100% 擦除，而 1 比特和 3 比特量化分别为 36% 与 3%，模型更耐受噪声而非擦除，因此降维的伤害远大于相应量化噪声。",
>   "quote1": "storing more centroids at 1-2 bits per dimension beats storing fewer centroids in bf16",
>   "quote2": "3-bit quantization is 3% erasure, 1-bit is 36%, and dropping a dimension is 100%"
>  },
>  {
>   "pid": "P2R36C007",
>   "文本1": "Searching Places in Historical Photo Archives by Fusing Complementary Visual Features\n\nFinding other photographs of the same building or place in a historical archives supports metadata enrichment and search. This is usually treated as instance-level image retrieval and solved with a single model which generates an image embedding trained to match the same place across viewpoints. However, it remains unclear how well such approaches perform on historical photo collections. We hypothesise that deep neural networks trained on related tasks have learned complementary features for this retrieval task. In this paper, we therefore investigate models for visual place recognition, geolocation and general image representation and propose two methods of fusing these models to combine their strengths: reciprocal rank fusion and distillation. We also suggest a fine-tuning approach that uses synthetically aged images for domain adaptation. The experimental results show that instance-retrieval models indeed perform significantly worse on four historical photo archives (mean average precision, mAP, below 0.70) compared to contemporary image retrieval benchmarks (mAP 0.85 to 0.92 on rOxford5k and rParis6k). The combination of complementary models using reciprocal rank fusion performs best and improves over the strongest single model on all four benchmarks by 1.6 to 2.7 mAP points, significantly on two of them. These results give first insights into the complementary strengths of different model types for instance-level place retrieval in historical photo archives.",
>   "文本2": "MetaCAM++ for Learned Aggregation of Class Activation Maps in Fetal Ultrasound and Natural Image Classification: Algorithm Development and Validation\n\nBackground: Class activation maps (CAMs) are widely used to interpret image classifiers, but different methods can highlight different regions for the same prediction. Whether learned aggregation improves explanation faithfulness on unseen images remains uncertain. Objective: To develop MetaCAM++, a learned CAM aggregator trained using a differentiable perturbation-based objective, and evaluate its faithfulness across classifier architectures on fetal ultrasound and natural images. Methods: The CAM Aggregator Network (CAN) combines 14 normalized attribution maps using per-map embeddings, cross-map attention, and per-location gating. CAN was trained with frozen classifiers using a differentiable surrogate of a local-mean variant of Remove and Debias (ROAD). Evaluation included 5271 fetal ultrasound images from 896 patients in a patient-disjoint test split and 10,000 ImageNetV2 matched-frequency images. The primary outcome was the paired mean ROAD difference relative to the best reference component, with 95% bootstrap CIs. Insertion and deletion were secondary outcomes. Ultrasound model selection was examined retrospectively. Results: On ImageNetV2, MetaCAM++ outperformed the best single CAM for 1 of 7 backbones (EfficientNet-B3: ROAD 0.0573 vs 0.0466; difference +0.0107, 95% CI +0.0091 to +0.0122) and underperformed for the remaining 6 (differences -0.0020 to -0.0617). On fetal ultrasound, MetaCAM++ achieved higher mean ROAD for 5 of 7 backbones, tied for DenseNet-161, and underperformed for Swin-T. Conclusions: MetaCAM++ did not consistently improve explanation faithfulness across classifiers. Results were sensitive to evaluation metrics, training runs, and imaging modalities, highlighting the importance of controlled evaluation and model selection when assessing learned attribution methods. Clinical usefulness and anatomical localization remain unestablished.",
>   "query": "历史照片地点检索中的倒数排名融合与 MetaCAM++ 的类激活图聚合在跨模型或跨数据集的增益稳定性上有何不同？",
>   "answer": "倒数排名融合在四个历史照片档案基准上均优于最强单模型，提升 1.6 至 2.7 mAP，其中两个显著；MetaCAM++ 的类激活图聚合没有在所有分类器上稳定提升解释忠实度，在 ImageNetV2 仅 7 个骨干中的 1 个胜出、其余 6 个落后，在胎儿超声中则为 5 个胜出、1 个持平、1 个落后，因此增益一致性不同。",
>   "quote1": "improves over the strongest single model on all four benchmarks by 1.6 to 2.7 mAP points",
>   "quote2": "MetaCAM++ did not consistently improve explanation faithfulness across classifiers"
>  },
>  {
>   "pid": "P2R36C009",
>   "文本1": "Evaluating AI Assistants for Scientific Computing with Archi\n\nAI agents are increasingly deployed for operations in scientific computing facilities, but how accurate they are, and which design choices matter, is rarely measured. We evaluate agents built with Archi, an open-source framework for operational AI agents in scientific computing, across three deployments. Two serve the CMS experiment at CERN, CMS Computing Operations and the CMS Remote Analysis Builder (CRAB), and one serves MIT's SubMIT Analysis Facility. In each deployment, we consolidate internal sources such as tickets, documentation, code, and commit history into one knowledge base, and agents search the identical data through five retrieval interfaces, from grep to vector search and a knowledge graph. We collect benchmarks of questions from real user traffic in each deployment, and grade the agents' answers, fact by fact, against expert-reviewed references. We compare accuracy and cost of different models, retrieval interfaces, number of search rounds, pseudonymization, and access to live services. The best setups state 81-90% of reference facts, driven by grounding in the knowledge base and live services. We see no consistent difference in recall between the five retrieval interfaces. Model choice matters more: even without the two smallest models, the best and the worst model differ by 6-16 points of recall. Among the models we tested, the best open-weight ones match or beat every commercial one except the largest in recall, but make more errors. This study provides quantitative evidence for selecting knowledge representations, models, and tools when building agents for scientific computing operations and balancing accuracy, privacy, and cost.",
>   "文本2": "EEG-Council: Knowledge-Constrained and Audited Multi-Agent Systems for Trustworthy EEG Analysis\n\nEEG analysis has long relied on manual feature and model selection, while pretraining-based routes demand large-scale data and compute. We present EEG-Council, an end-to-end, traceable, low-cost agent team for EEG analysis: it writes human knowledge as testable rules and a candidate space, completes the full pipeline from data reading and preprocessing to analysis under frozen preprocessing and splits, audits every run with two in-loop and one release-time audit, and supports automatic approval by an authorized agent or approval by a human. On nine EEG datasets, EEG-Council performs no representation pretraining and relies on lightweight models with 382-3,992 parameters (or tens of thousands to about a hundred thousand tree nodes) on a single CPU. It ranks first or near the top on most tasks and is broadly comparable to large-scale pretrained foundation models, while gaps remain on rare events, cross-subject transfer, and tasks with strong patient heterogeneity. Each run records its rules, run configuration, split and metrics, so a result can be traced item by item. Open source software implementing the system design, together with the experimental environment, is publicly available at https://github.com/wwiinndd/EEGC.",
>   "query": "Archi与EEG-Council在兼顾准确性与成本的核心设计上有何不同？",
>   "answer": "Archi的评测显示，最佳设置能陈述81–90%的参考事实，关键在于以知识库和实时服务接地；五种检索接口之间召回无一致差异，而模型选择可造成6–16个百分点的召回差，最佳开放权重模型除最大商用模型外可匹配或超过商用模型，但错误更多。EEG-Council则把人工知识写成可测试规则，并用两次环内审计和一次发布时审计追踪每次运行；在不做表示预训练、仅用单CPU轻量模型的条件下，它在多数EEG任务上排名居首或接近榜首，大致可比大型预训练基础模型，但在罕见事件等任务上仍有差距。因此，Archi强调知识和服务接地，并显示模型选择影响显著；EEG-Council强调规则化与审计的轻量流程，二者以不同方式在准确性、可靠性与成本之间取舍。",
>   "quote1": "Model choice matters more: even without the two smallest models",
>   "quote2": "performs no representation pretraining and relies on lightweight models"
>  }
> ]

---

## 顾问答复

[
  {
    "pid": "P2R36C005",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较两篇论文利用KV cache降低开销的机制，需同时参考两文；未泄漏答案或引文；两文在KV cache作用机制上确有可比较关系，两段引文均逐字来自对应文本并支撑回答。"
  },
  {
    "pid": "P2R36C006",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，围绕比特精度与向量数量/维度的压缩权衡比较两文，回答必须综合两篇；未泄漏结论；两文均讨论表示压缩中的精度与维度/数量取舍，引文逐字且支撑答案。"
  },
  {
    "pid": "P2R36C007",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较两种聚合方法在不同模型或数据集上增益是否稳定，需两文共同回答；未泄漏具体结果；两文均报告聚合方法相对基线的一致性，具有真实可比性，两段引文逐字且支撑回答。"
  },
  {
    "pid": "P2R36C009",
    "verdict": "PASS",
    "both_required": true,
    "no_leak": true,
    "relation_real": true,
    "quotes_support": true,
    "reason": "query为单一自然问句，比较两个系统在准确性与成本取舍上的核心设计，必须结合两文；未泄漏答案或引文；两文均涉及专用AI代理系统的准确性、可靠性与成本权衡，关系真实；两段引文逐字来自对应文本并支撑回答。"
  }
]
