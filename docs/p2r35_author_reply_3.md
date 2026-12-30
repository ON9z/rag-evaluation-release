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
> 2) 顶层必须是 JSON 数组；每个输入 `===== P2R35Cxxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"P2R35C001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `P2R35Cxxx`，不得输出 B001、AR001 或编号。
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
> ===== P2R35C012 =====
> [文本1]
> Are Engrams in Large Language Models the Same?
> 
> Many recent large language models have adopted conditional memory modules similar to DeepSeek's Engram. But do they play the same role across models? Their effects on reasoning differ sharply. Surprisingly, shuffling Engram entries leaves reasoning accuracy nearly unchanged on average, with moderate drops in both Qwen models and consistent gains for Hy4-Flash. This indicates that current LLMs with Engrams may not need correct Engram contents for reasoning. We propose two explanations. Some models may rely primarily on the component shared across Engram outputs. Replacing Engram tables with precomputed means can substantially reduce the model's memory footprint. In others, local cues from Engram may override conclusions reached earlier. Consistent with this hypothesis, weakening Engram when the model attends to distant tokens improves Hy4-Flash's accuracy on MMLU-Pro. This paper raises the question of whether current Engram design and training make full use of the information specific to each entry.
> [文本2]
> Large Language Model-Empowered Co-Evolutionary Model Merging for Neural Vehicle Routing Solvers
> 
> Neural Combinatorial Optimization (NCO) for multi-task Vehicle Routing Problems (VRPs) often struggles to balance specialization and generalization, as multi-task learning may sacrifice specialized capabilities due to negative transfer. While model merging offers a retraining-free alternative to synthesize a unified generalist from diverse experts, existing methods rely on fixed merging rules that are ill-suited to perturbation-sensitive NCO models and single-role populations that may lose task-specific capabilities. To address this, we propose Large Language Model (LLM)-Empowered Co-Evolutionary Model Merging (CEMM), a framework that co-evolves merging algorithms and source models. For algorithm evolution, CEMM uses LLMs to generate merging programs tailored to evolving NCO models and selects them according to their task-wise marginal contributions. For model evolution, CEMM uses task-wise NCO objectives to maintain a dual-role population, preserving specialized capabilities while continuously improving the generalist. Experiments on five representative VRP variants across two NCO backbones demonstrate that CEMM outperforms multi-task learning, model-merging baselines, and even several task-specific experts. When combined with ensemble inference, its performance can be further enhanced. Code is available at https://github.com/yuzikang0/CEMM.
> 
> ===== P2R35C017 =====
> [文本1]
> Query Likelihood, Three Decades Later
> 
> Nearly three decades ago, Ponte and Croft proposed a language modeling approach to information retrieval where relevance was reinterpreted in terms of query generation probabilities. At the core of their approach was the estimation of query likelihood: the probability $\Pr(Q \mid D)$ that a language model (LM) estimated from a document $D$ would "generate" the observed query $Q$. While language models have advanced considerably since Ponte and Croft's work, the field has largely moved away from this approach. In this paper, we revisit query likelihood, asking a simple question: How effective is query likelihood when estimated with modern transformer LMs? To stay true to the unsupervised nature of Ponte and Croft's original approach, we use a "pure" LM that has undergone only next-token pre-training on unstructured text. To this end, we introduce transformer Query Likelihood (tQL), which estimates query likelihood directly using a decoder-only transformer LM pre-trained entirely from scratch. We apply tQL as a component within relevance-based LMs (i.e., RM1 and RM3) and as a standalone query likelihood reranker, two "classic" language modeling approaches in information retrieval where estimating $\Pr(Q \mid D)$ plays a central role. Using a "pure" transformer LM with just 0.6B parameters, we show that tQL can (1) substantially improve the estimation of relevance-based LMs and (2) serve as an effective unsupervised pointwise reranker. Taken together, our findings demonstrate that advances in language modeling have indeed led to substantial improvements in query likelihood estimation.
> [文本2]
> Query-Aware Truncation and Evidence Recall for Long Inputs
> 
> When a long input exceeds a model's context window, an overflow policy must decide which text to remove. Long-context evaluations commonly cut out the middle of the prompt, keeping text by position alone. They do not report the cut's evidence recall: how often the kept text still holds the evidence. Their scores thus measure the cut as well as the model. Comparisons of truncation with retrieval usually use inputs the model cannot read whole, so they cannot show what truncation loses. We measure that loss and how much of it query-aware truncation recovers at the same budget by keeping the chunks that best match the question, in their original order. We test policies on AA-LCR, MRCR v2 and LongBench-v2 at windows of 32K to 262K tokens and on inputs of up to 1.06M tokens with Qwen3.6-35B-A3B and DeepSeek-V4-Flash. A query-aware configuration fixed before any reported run, the fusion recipe, recovers most of what middle truncation loses: its gain is significant at every window on AA-LCR and MRCR, but not on LongBench-v2, where truncation loses little. Ranking the same chunks without the question recovers less, although on AA-LCR the recipe's chunking and packing also help on their own. On MRCR, the recipe matches a prompt built around the passage to be reproduced whenever it keeps that passage, so its shortfall is one of evidence recall, not of reading. With thinking and the second model, the gain stays significant on MRCR at every window (32K-128K) and on AA-LCR at 32K. Middle truncation also distorts comparisons: in an exploratory comparison, thinking adds less under middle truncation than under the recipe at 12 of 18 model-window pairs, and on MRCR at 64K, it changes middle truncation's score by at most 2 points for either model but raises the recipe's by 9 and 15. Evaluations that truncate should therefore report their overflow policy and, where possible, its evidence recall.
> 
> ===== P2R35C009 =====
> [文本1]
> Rethinking Forward Noising: Calibrating Perturbation Directions for Training-Free Diffusion-Based Dataset Distillation
> 
> Training-free diffusion-based dataset distillation reuses pretrained diffusion priors, which enables the efficient synthesis of compact datasets and avoids costly dataset-specific generator adaptation. However, existing methods mainly refine initialization or reverse-denoising guidance while overlooking the forward noising process. In this paper, we propose FoNC, a lightweight Forward Noising Calibration framework that explicitly calibrates perturbation directions during forward noising. We first introduce latent-centroid anchoring (LCA), which selects cluster-centered real latents as reliable and representative clean anchors. Targeted perturbation alignment (TPA) then injects a conservative class-consistent direction into Gaussian noise while preserving its original scale. Finally, we use preview-guided block filtering (PBF) to retain reliable calibrated candidates and revert unsafe ones to isotropic noising under anchor-reliability and class-block-diversity constraints. Across ImageNette, ImageWoof, and ImageNet-100, integrating FoNC into three representative reverse-denoising baselines yields average Top-1 accuracy gains of 2.4, 1.8, and 1.7 percentage points, respectively, achieving state-of-the-art performance among training-free diffusion methods. To our knowledge, FoNC is the first diffusion-based dataset distillation method to explicitly calibrate the forward noising process.
> [文本2]
> 0-CLIP: Training-free Anomaly Detection Hidden in CLIP's Projection
> 
> CLIP-based zero-shot anomaly detection commonly improves dense discriminability through prompts or adapters trained on auxiliary data. However, reliable transfer to unseen domains remains a practical challenge. This motivates a closer examination of how much anomaly information is already present in CLIP itself. Our preliminary experiments show that CLIP's frozen visual projector $P$ contains useful dense anomaly structure, but its patch-level scores tend to rank normal and anomalous regions in the wrong order. Based on this observation, we introduce 0-CLIP, a training-free method that converts $P$ into a patch-to-text anomaly operator. The construction reverses the normal-abnormal score polarity, forms a compact operator from the principal singular directions of $P$, and selectively recovers lower-energy directions using a separation criterion computed on the first unlabeled test image of each category. Without any labeled data, the resulting operator yields both pixel-level anomaly maps and image-level anomaly scores. Across industrial and medical benchmarks, 0-CLIP achieves performance competitive with training-based methods, and ablation studies show the effectiveness of the proposed method. These results suggest that substantial dense anomaly discriminability is already latent in CLIP's frozen visual projector and can be exposed without training.
> 
> ===== P2R35C016 =====
> [文本1]
> Ignore Previous Scores: Measurement Error in Prompt-Injection and Jailbreak Evaluations of LLMs
> 
> Attack success rate (ASR) is the headline number of jailbreak and prompt-injection research, yet it often rests on one judge, one wording of each attack and one sampling run. We treat a security evaluation as a measurement process and apply measurement-systems analysis ("Gage R&R") and generalizability theory, with the system under test (model, defense, attack) as the measured part. In crossed studies of four open models of 0.5-3.8B parameters (10,800 generations), the measurement system fails the industrial acceptance limit in both tasks: measurement error is 77% of the study variation for jailbreak and 81% for prompt injection, against a limit of 30%. The source of error depends on the task. For jailbreak it is the choice of judge: on identical responses, four judges report ASRs from 18% to 61%, and on human-labeled responses one of them misses three quarters of the successful attacks. For prompt injection, where a canary string makes success objective, it is the wording of the attack: one rewording moves the ASR of the same attack on the same model from 50% to 0%. About three quarters of this wording variance is specific to the system, so a wording that defeats one model often fails on another. This sets the size of a sound evaluation. With shared wordings, 10 wordings and 50 items detect a 10-point effect of an injection defense, whereas comparing two models at that resolution needs roughly 45 wordings, and no number of items replaces them. Sampling seeds account for at most 5% of ASR variance. Defense conclusions flip across measurement conditions for up to two thirds of the cases, but a simulation shows that tests on 30 items would flip nearly as often by chance. We release the code and all item-level scores.
> [文本2]
> What Does a Fixed Probe Measure? Embedding Scale and Class Counts in Few-Shot Evaluation
> 
> Text benchmarks often compare encoders by fitting a classifier to each encoder's output. On a task about proposed bills, 19 of 24 encoders tie at 70.4% accuracy because the classifier always predicts the more frequent answer. We derive a sufficient condition under which the vectors vary too little to overcome the score advantage of a more frequent class. Across 16 datasets the classifier omits the class given two examples in 2,599 of 2,600 fits. The bound explains 1,900 omissions without test labels. After standardizing the vectors and balancing class weights, we correct for uncertainty in class centers by changing only the intercepts. Mean accuracy rises from 46.32% to 50.79%, while mean recall for the classes with the most examples falls by 10.99 percentage points.

---

## 顾问答复

```json
[
  {"pid":"P2R35C012","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"两篇仅共享LLM宽泛主题，Engram推理机制与VRP求解器模型合并无共同评价维度或可验证关系"},
  {"pid":"P2R35C017","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"两篇仅共享查询相关性这一宽泛信息检索主题，tQL估计与长输入截断证据召回无共同任务或直接对照"},
  {"pid":"P2R35C009","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"两篇仅共享无训练标签，扩散数据集蒸馏与CLIP异常检测无共同问题、评价维度或互补关系"},
  {"pid":"P2R35C016","usable":true,"query":"越狱和提示注入的ASR评测与编码器小样本分类器拟合评测在评分失真的主导来源上有何不同？","answer":"越狱与提示注入的ASR评测中测量误差占主导，分别占研究变异的77%和81%，且来源随任务而变：越狱是裁判选择，提示注入是攻击措辞；编码器小样本拟合评测中，分类器在16个数据集的2600次拟合里有2599次漏掉仅有两个示例的类，其充分条件是嵌入向量的变化不足以抵消多数类的分数优势。","quote1":"measurement error is 77% of the study variation for jailbreak and 81% for prompt injection","quote2":"Across 16 datasets the classifier omits the class given two examples in 2,599 of 2,600 fits.","note":""}
]
```
