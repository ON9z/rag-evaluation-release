# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是多文档问答出题人，同时负责在输出前做严格自检。下面每条给出两篇同一检索主题下经关联预筛的论文摘要全文（文本1、文本2）。请逐条判断能否出好题：能则 usable=true 并写一个单一自然问句；不能则 usable=false 并说明原因。宁可 usable=false，绝不允许硬造、拼凑或把一篇当背景。所有输出只依据两篇摘要，不引入外部知识。
> 
> 【一、好题必须同时满足】
> 1) 单一自然问句：只问一件事、只有一个疑问焦点；整句恰好一个问号且位于句末。
> 2) 两篇都必需：答案必须同时使用文本1和文本2各自至少一个“承重事实”；两篇事实共同进入答案核心推理（比较、差异、条件、互补或共同推断）。**答案的核心结论不能只由一篇摘要单独支撑；若删除另一篇的事实后核心答案仍完整，必须 usable=false。**
> 3) 不是背景/前提：若删去任一文本后核心问题仍可完整回答，或另一文本只提供背景、动机、定义、铺垫、数据背景、评价指标或泛泛主题，均不算必需。
> 4) 真实关系：两篇必须有明确共同维度、共享问题、直接对照、条件依赖或可验证的互补关系；仅“都关于多模态/问答/LLM/长文本/金融”等宽泛主题不算；不得编造原文没有的因果或优劣关系。
> 5) 不泄漏：问句不得包含 quote 原文、翻译、近义改写、压缩版，也不得把 quote 中的结果数字当前提或把答案先说在问题里。
> 6) 引用合规：quote1/quote2 逐字连续来自对应摘要；去空白后 20–80 个 Unicode 字符，且原文（含空格）长度 ≤100 字符（保证完整落入单一检索分块），来自主要事实（方法机制、结果、条件、对比），不能是标题、作者单位、URL、代码链接、致谢或“code available”等套话；必须位于同一连续片段内。
> 7) 自包含：问句不出现任何来源标签或元话语；**不得使用“这/该/上述/前述 + 两种/两类/两项/两套/两篇”等依赖上下文的指代**；必须从摘要点名具体的方法/模型/数据集/机制/对象名称（可用摘要中出现的简称）；若无法点名，必须 usable=false。
> 
> 【二、单一自然问句硬规则】
> 1) 恰好一个问号（？或?），只能是全句最后一个非空白字符；问号不得出现在句中。
> 2) 问句只能是一句：不得含句号（。）、感叹号（！/!）、分号（；/;）或换行；不得用编号、项目符号、冒号列表组织两个问题。
> 3) 不得把两个独立问题或两个子问用“并/并且/另外/此外/同时/以及/and”等连接；不得写“A如何……？B如何……？”“A有什么特点，B有什么特点？”“第一……第二……”“一方面……另一方面……”。
> 4) “与/和/及”只允许在同一个问句内连接两个比较对象或并列名词（如“A与B在X上有何不同？”），不得用来引出第二个问句。
> 5) 禁止任何标签或元话语：PPxx、P2R2Cxxxx、ARxxx、Bxxx、文本1/文本2/文本一/文本二、A/B、第一篇/第二篇、第一段/第二段、上述/该摘要/本文/文中等。问句必须独立可读。
> 6) 避免“在……背景下/既然……/面对……时/当……时/鉴于……”式长铺垫。只有在该条件本身来自两篇共同事实、且删去后问题无法成立、答案确实同时依赖两篇时，才允许条件从句；否则删掉铺垫，直接问核心关系。
> 7) 禁止伪连接：坏例：既然[文本1的事实]，为什么[文本2的问题]？坏例：在[文本1的背景/数字]下，[文本2的方法]表现如何？坏例：一篇只给定义/动机/背景/评价指标，另一篇给实质答案。
> 8) 问句尽量 20–100 个汉字，不得超过 120 个汉字（不含标点）；不得用逗号堆叠多个主题。
> 
> 【三、both_required 消融（必须逐条在草稿中做）】
> 先写 answer，再分别假设只能看文本1、只能看文本2：若任一单篇即可完整回答核心问句，或把某篇事实从答案中删去核心答案仍完整成立，则 usable=false。answer 里出现两篇内容不等于 both_required；若一篇事实只是在答案开头复述问题前提，而删掉它核心结论仍成立，该篇不算必需。
> 
> 【四、反泄漏规则（零容忍）】
> 1) 不得在问句中包含 quote 原文片段；不得把 quote 翻译成中文、换同义词、压缩成半句、改写成“背景/前提/条件”。只要问句中的某个陈述与 quote 的核心谓词/结论语义一一对应，即使没有逐字重合，也算泄漏。仅点出对象名/主题/比较维度不算泄漏；但若主题短语本身编码了 quote 的机制/结论/结果数字，则算泄漏。
> 2) 不得把 quote 中的结果数字（分数、百分比、倍数、排名、准确率、F1、耗时等）搬进问句当前提或背景。仅用于识别对象所必需的方法名、数据集名、模型名、版本号可保留；但不得同时复述该 quote 的谓词和结论。
> 3) 问句不得直接给出答案、结论或“为什么……还不能……”中的已知理由。问题应让答题者从两篇摘要中读出事实并建立关系，而不是从问题里读到事实。
> 4) 与任一原文去空白后的最长连续公共子串（LCS）不得超过 15 个字符（必要的专有名词本身除外，且专有名词不得带谓词/结果）；不得包含完整 quote（去空白后）。
> 5) 若无法在不翻译/不改写 quote 的情况下提问，必须 usable=false，不要绕行。
> 
> 【五、quote 与 answer 规则】
> 1) quote1 必须逐字连续复制自文本1摘要，quote2 必须逐字连续复制自文本2摘要；只允许忽略空白与换行差异；不得改写、补标点、拼贴、跨句截取；去空白后 20–80 个 Unicode 字符，且原文（含空格）长度 ≤100 字符（确保落单 chunk）。
> 2) quote 必须来自摘要的主要事实，不能是标题、作者单位、URL、代码链接、致谢或套话；必须位于同一句/同一连续片段内。
> 3) quote1/quote2 必须分别是 answer 的承重证据；answer 必须说明两篇事实如何共同回答问句；answer 不得只复述一篇或只复述问题前提。
> 4) answer 只依据两篇摘要，简洁完整，不引入外部知识；不得包含“根据文本1/文本2”等标签。
> 
> 【六、usable=false 条件（满足任一即 false）】
> 1) 无法写出单一自然问句；必须用两个问题、并列子问、编号列举或“并/另外/此外/同时/以及”拼接才能成形。
> 2) 任一单文本消融成立：一篇仅背景/前提/动机/定义/数据背景/评价指标/宽泛主题，另一篇即可完整回答；或答案删去某篇事实仍完整成立。
> 3) 两篇只有宽泛领域重合，没有共同评价维度、共享问题、直接对照或可验证的互补关系；或需要编造原文未支持的因果/优劣/互补关系。
> 4) 无法从两篇各取得 20–80 字符（去空白；原文含空格≤100）、逐字、来自主要事实的 quote；或必须把 quote 翻译/改写成问句才能提问。
> 5) 问句需要外部知识、需要源文本没有的事实、或必须用来源标签才能说清。
> 5b) 问句只能依赖“这两种/该两类”等上下文指代才能说清，无法点名摘要中的具体对象名称。
> 6) 两篇是同一文档，或文本不完整到无法出题。
> 7) 任何一条硬规则你无法同时满足。
> usable=false 时：query、answer、quote1、quote2 必须为空字符串，note 写明原因（<=60 汉字）。usable=false 是合法结果，不是失败；但不得用 false 逃避本可自然出题的条目。
> 
> 【七、输出 schema 与 pid（严格）】
> 1) 只输出一个 ```json 代码块；代码块前后不得有任何文字、解释、标题或第二个代码块。
> 2) 顶层必须是 JSON 数组；每个输入 `===== P2R36Cxxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"P2R36C001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `P2R36Cxxx`，不得输出 B001、AR001 或编号。
> 5) usable 必须是 JSON 布尔值 true/false，不得输出字符串 "true"/"false"。
> 6) usable=true 时：query/answer/quote1/quote2 必须为非空字符串，note 必须为空字符串；usable=false 时：四个字段为空字符串，note 为非空字符串。
> 7) 不得有注释、尾随逗号、额外键、字段缺失、单对象包裹或 markdown 表格。
> 
> 【八、输出前自检（任何一项不过就改或 usable=false）】
> - 恰好一个问号且在句末；无内部问号/句号/感叹号/分号/换行。
> - 无并列连接词拼接两个疑问；无编号/列表/两段式。
> - 无来源标签、无元话语；无“这/该+两种/两类/两项/两套/两篇”等上下文指代，具体对象/方法名已在问句中点名。
> - 问句不含 quote 原文/翻译/改写/压缩/结果数字；无“既然/在……背景下”式伪连接。
> - 单文本消融：text1-only 与 text2-only 都不能完整回答。
> - quote1/quote2 逐字、去空白 20–80 字符（原文≤100）、单句、主要事实、能支撑 answer。
> - answer 同时使用两篇承重事实，不只是复述前提。
> - schema 7 键、pid 精确、数组完整、布尔值类型正确。
> 
> 下面是本批源文本：
> 
> ===== P2R36C002 =====
> [文本1]
> Retrieving Surgical Experience: Video Foundation Models for Similar-Case Robotic Surgical Assistance
> 
> Video-to-video retrieval in robotic surgery is a challenging yet potentially valuable capability for surgical education, preoperative preparation, and intraoperative decision support. By retrieving relevant segments from previously recorded procedures, surgeons can access reference cases exhibiting similar operative phases, steps, or anatomical situations. However, retrieval from large-scale surgical video archives remains difficult. Existing medical retrieval systems have primarily focused on text-based queries over clinical reports or image-based queries over preoperative imaging, while video-based retrieval remains comparatively underexplored despite video being the primary source of visual information during minimally invasive and robotic procedures. In this work, we present a training-free framework for efficient robotic surgical video retrieval. Our approach leverages foundation video encoders to extract semantic representations of surgical clips and uses FAISS-based similarity search for efficient nearest-neighbor retrieval, enabling real-time querying without task-specific model training. The framework is integrated into \textbf{SurgiMatch}, a web-based platform that manages surgical videos and their associated feature representations and supports both offline video queries and live-stream-based retrieval. We evaluate the proposed approach on three datasets: two public surgical video datasets, Cholec80 and MultiByPass140, and a private dataset of robotic urological procedures acquired with the daVinci Single-Port system, including prostatectomy and nephrectomy cases. The results demonstrate that foundation video representations enable meaningful retrieval across different surgical procedures and datasets without task-specific training, highlighting the potential of the proposed framework as a generalizable and real-time solution for surgical video retrieval.
> [文本2]
> Adaptive Multimodal Video Retrieval under Resource Constraints for Known-Item Search
> 
> Interactive known-item search seeks an exact video moment under time and hardware constraints. Visual retrieval alone can miss text, speech, and actions, while additional models increase memory use and latency. We present two retrieval strategies over shared visual, caption, OCR, and ASR indexes. Hardware Adaptive Multimodal Retrieval (HAMR) supports CPU and GPU configurations with optional vision-language reranking. LLM Managed Sparse Dense Retrieval (LMSDR) uses a hosted language model to rewrite queries, select channels, and set fusion weights while retaining one local dense encoder. Offline evaluation on TKIS, QA, and TRAKE queries from the Ho Chi Minh City AI Challenge 2026 shows task-dependent effectiveness--latency trade-offs: CPU Lite achieves synthetic KIS MRR of 0.334 versus 0.328 for GPU, while reranking improves audited KIS and TRAKE at increased latency. Our team, MLIoT_GPUOverHeat, scored 79.1/86 points in the qualifying round and received an overall assessment of Good in the final round across 35 TKIS, QA, TRAKE, and VKIS queries.
> 
> ===== P2R36C003 =====
> [文本1]
> Recovering Affective Signals in Baroque Opera: A Comparative Evaluation of Human and LLM Annotation
> 
> We investigate whether affective annotations of 18th-century opera aria texts can be predicted from symbolic musical features beyond chance-level. Leveraging the Metastasian repertoire, in which single libretti were set by dozens of composers, we analyse 1,668 distinct musical settings across 85 aria texts. Evaluating 19 conditions, we contrast human expert annotations against zero-shot LLM labelling (Gemma 3, Phi-4) over three label space types: human-defined, historically motivated (Descartes' taxonomy of passions), and LLM-proposed. Classification skill is assessed using symbolic music features under aria-grouped cross-validation, normalised against a stratified dummy baseline. While human schemes yield statistically significant but modest predictive signal (skill=0.024-0.045), Gemma 3 re-annotation more than doubles this performance. Notably, the best-performing conditions across historically motivated and LLM-proposed taxonomies achieve skill comparable to human schemes, suggesting that composers' choices reflect textual affect under multiple taxonomy designs with capable annotation. Negative silhouette coefficients across all conditions indicate that affective categories do not form geometrically coherent clusters, suggesting that Baroque composers realised the same affect through musically heterogeneous strategies. However, the significant recovery of text-derived labels indicates that affective distinctions encoded in Metastasio's aria texts remain detectable across diverse musical settings despite compositional variance.
> [文本2]
> Evaluating and Improving Search Relevance in Two-sided Marketplaces with Human-Aligned Multimodal LLMs
> 
> Search relevance in large e-commerce marketplaces is difficult to optimize using engagement signals alone: clicks and purchases are sparse, delayed, and biased toward popular or highly exposed items, while semantic relevance is often subjective and multimodal. We present an end-to-end, production-deployed system for improving search relevance in Etsy's two-sided marketplace using human-aligned multimodal large language models (LLMs). We first align an LLM annotator to expert relevance judgments with curated examples, reasoning-based prompting, and self-consistent inference, enabling scalable relevance labeling in a subjective domain. We then train a multimodal offline teacher on LLM-annotated data and distill its semantic knowledge into a low-latency three-tower student model for online retrieval-stage filtering. Across offline experiments, multimodal signals and rationale supervision consistently improve relevance classification, with gains concentrated on partially relevant and irrelevant cases. In online A/B tests on live production traffic, the deployed student model significantly reduces candidate irrelevance at the retrieval stage and enhances downstream search conversion when leveraged in ranking. These results demonstrate a practical, end-to-end path for integrating aligned multimodal LLMs into industrial search systems under strict real-time serving constraints.
> 
> ===== P2R36C006 =====
> [文本1]
> Count Bytes, Not Vectors: At Equal Storage, Many Low-Bit Vectors Beat Few Full-Precision Ones
> 
> Late-interaction retrievers such as ColPali store about a thousand vectors per page, totalling 258 KB in bf16. A page's size in bits is its number of vectors x dimensions per vector x bits per dimension, so a compressor can reduce any of the three. With the dimensions fixed by the retriever, most compressors either keep fewer vectors or store every vector in fewer bits, and are evaluated on that axis alone. We compare compressors at equal bytes per page, from 256 B to 16 KB. When k-means merges each page's vectors into centroids, storing more centroids at 1-2 bits per dimension beats storing fewer centroids in bf16 at every budget up to 4 KB. On ViDoRe v1 at 1 KB, 64 centroids at 1 bit score 12.6 nDCG@5 points above 4 centroids in bf16. The effect holds for a second retriever and on ViDoRe v2 and v3. No compressor we test, whether it prunes, merges or quantises, significantly beats k-means with 1-bit centroids at any budget.
> [文本2]
> Bits Are Cheap, Dimensions Are Not: Compression Hurts Language Models by Erasing Their Own Signal
> 
> Compressing language-model representations, whether by quantization or dimensionality reduction, is standardly guided by mean squared error (MSE). Yet MSE fails to predict functional harm: scaling up a 1-bit Lloyd-Max quantized hidden state increases MSE by 16% while cutting output KL divergence by up to 48%, and at matched per-token MSE, dropping principal components inflicts 5.5-11.7x more damage than random noise. We show that compression error splits orthogonally into signal erasure (attenuation of the token's own state, $-ax$) and uncorrelated noise ($n$). Language models tolerate noise far better than erasure, unifying precision and rank on one axis: 3-bit quantization is 3% erasure, 1-bit is 36%, and dropping a dimension is 100%. Across 23 compressors, five LLMs, three depths, and two domains (460 settings), a synthetic perturbation copying only subspace erasure and noise energy reproduces output KL within $1.5\times$ in 96% of cases (vs. 36% for error magnitude alone) and predicts scaling direction in 15/15 settings, with sparse autoencoders marking its boundary. In gated MLPs, 76-91% of this excess damage flows through the ~20% of downstream neurons active per token, and the erasure penalty holds across 19 LLMs (0.4B-15B). For sub-2-bit KV caches, penalizing dropped blocks and rescaling attenuated values raises pooled GSM8K and HumanEval accuracy from 28.3% to 48.4% at 1 bit and from 52.9% to 63.0% at 1.5 bits (vs. 67.5% uncompressed).
> 
> ===== P2R36C007 =====
> [文本1]
> Searching Places in Historical Photo Archives by Fusing Complementary Visual Features
> 
> Finding other photographs of the same building or place in a historical archives supports metadata enrichment and search. This is usually treated as instance-level image retrieval and solved with a single model which generates an image embedding trained to match the same place across viewpoints. However, it remains unclear how well such approaches perform on historical photo collections. We hypothesise that deep neural networks trained on related tasks have learned complementary features for this retrieval task. In this paper, we therefore investigate models for visual place recognition, geolocation and general image representation and propose two methods of fusing these models to combine their strengths: reciprocal rank fusion and distillation. We also suggest a fine-tuning approach that uses synthetically aged images for domain adaptation. The experimental results show that instance-retrieval models indeed perform significantly worse on four historical photo archives (mean average precision, mAP, below 0.70) compared to contemporary image retrieval benchmarks (mAP 0.85 to 0.92 on rOxford5k and rParis6k). The combination of complementary models using reciprocal rank fusion performs best and improves over the strongest single model on all four benchmarks by 1.6 to 2.7 mAP points, significantly on two of them. These results give first insights into the complementary strengths of different model types for instance-level place retrieval in historical photo archives.
> [文本2]
> MetaCAM++ for Learned Aggregation of Class Activation Maps in Fetal Ultrasound and Natural Image Classification: Algorithm Development and Validation
> 
> Background: Class activation maps (CAMs) are widely used to interpret image classifiers, but different methods can highlight different regions for the same prediction. Whether learned aggregation improves explanation faithfulness on unseen images remains uncertain. Objective: To develop MetaCAM++, a learned CAM aggregator trained using a differentiable perturbation-based objective, and evaluate its faithfulness across classifier architectures on fetal ultrasound and natural images. Methods: The CAM Aggregator Network (CAN) combines 14 normalized attribution maps using per-map embeddings, cross-map attention, and per-location gating. CAN was trained with frozen classifiers using a differentiable surrogate of a local-mean variant of Remove and Debias (ROAD). Evaluation included 5271 fetal ultrasound images from 896 patients in a patient-disjoint test split and 10,000 ImageNetV2 matched-frequency images. The primary outcome was the paired mean ROAD difference relative to the best reference component, with 95% bootstrap CIs. Insertion and deletion were secondary outcomes. Ultrasound model selection was examined retrospectively. Results: On ImageNetV2, MetaCAM++ outperformed the best single CAM for 1 of 7 backbones (EfficientNet-B3: ROAD 0.0573 vs 0.0466; difference +0.0107, 95% CI +0.0091 to +0.0122) and underperformed for the remaining 6 (differences -0.0020 to -0.0617). On fetal ultrasound, MetaCAM++ achieved higher mean ROAD for 5 of 7 backbones, tied for DenseNet-161, and underperformed for Swin-T. Conclusions: MetaCAM++ did not consistently improve explanation faithfulness across classifiers. Results were sensitive to evaluation metrics, training runs, and imaging modalities, highlighting the importance of controlled evaluation and model selection when assessing learned attribution methods. Clinical usefulness and anatomical localization remain unestablished.

---

## 顾问答复

```json
[
  {
    "pid": "P2R36C002",
    "usable": true,
    "query": "SurgiMatch 与 HAMR 在控制检索计算开销上分别依赖什么策略？",
    "answer": "SurgiMatch 用基础视频编码器提取语义表征，并通过 FAISS 相似度搜索进行高效最近邻检索，从而无需任务特定训练即可实时查询；HAMR 则支持 CPU 和 GPU 配置，并可选择启用视觉-语言重排，以适配时间和硬件约束下的效果与延迟权衡。",
    "quote1": "enabling real-time querying without task-specific model training",
    "quote2": "supports CPU and GPU configurations with optional vision-language reranking",
    "note": ""
  },
  {
    "pid": "P2R36C003",
    "usable": true,
    "query": "Gemma 3 零样本情感标注与 Etsy 搜索相关性多模态 LLM 标注器在人工监督环节上有何差异？",
    "answer": "Gemma 3 以零样本方式产生情感标注，并与人工专家标注在不同标签空间下对照，不由专家样例对齐；Etsy 则先用精选样例、推理式提示和自洽推断将 LLM 标注器对齐到专家相关性判断，再进行可扩展标注。",
    "quote1": "we contrast human expert annotations against zero-shot LLM labelling (Gemma 3, Phi-4)",
    "quote2": "We first align an LLM annotator to expert relevance judgments",
    "note": ""
  },
  {
    "pid": "P2R36C006",
    "usable": true,
    "query": "ColPali 的 k-means 质心压缩与语言模型的 Lloyd-Max 量化、主成分降维在比特精度和向量数量或维度的权衡上有何不同？",
    "answer": "在等字节预算下，ColPali 用更多 1–2 比特质心替代更少 bf16 质心可在 4 KB 以内取得更好结果，说明低精度保留更多向量更有利；语言模型方面，MSE 不能预测功能损伤，压缩误差分为自身状态擦除与噪声，丢弃维度相当于 100% 擦除，而 1 比特和 3 比特量化分别为 36% 与 3%，模型更耐受噪声而非擦除，因此降维的伤害远大于相应量化噪声。",
    "quote1": "storing more centroids at 1-2 bits per dimension beats storing fewer centroids in bf16",
    "quote2": "3-bit quantization is 3% erasure, 1-bit is 36%, and dropping a dimension is 100%",
    "note": ""
  },
  {
    "pid": "P2R36C007",
    "usable": true,
    "query": "历史照片地点检索中的倒数排名融合与 MetaCAM++ 的类激活图聚合在跨模型或跨数据集的增益稳定性上有何不同？",
    "answer": "倒数排名融合在四个历史照片档案基准上均优于最强单模型，提升 1.6 至 2.7 mAP，其中两个显著；MetaCAM++ 的类激活图聚合没有在所有分类器上稳定提升解释忠实度，在 ImageNetV2 仅 7 个骨干中的 1 个胜出、其余 6 个落后，在胎儿超声中则为 5 个胜出、1 个持平、1 个落后，因此增益一致性不同。",
    "quote1": "improves over the strongest single model on all four benchmarks by 1.6 to 2.7 mAP points",
    "quote2": "MetaCAM++ did not consistently improve explanation faithfulness across classifiers",
    "note": ""
  }
]
```
