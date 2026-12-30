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
> 2) 顶层必须是 JSON 数组；每个输入 `===== P2R31Cxxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"P2R31C001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `P2R31Cxxx`，不得输出 B001、AR001 或编号。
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
> ===== P2R31C011 =====
> [文本1]
> Composed Document Image Retrieval via Edit-Localized Patch Prediction
> 
> Composed image retrieval (CIR) uses a reference image and a short modification text to retrieve a target image. Existing CIR benchmarks pair separately collected images of natural scenes or fashion products, with text describing their differences. We study composed document image retrieval, where the target is a edited version of the reference, with page elements added, removed, replaced, moved, or restyled. We introduce CDocIR, the first benchmark for this setting, with 22,925 triplets, each containing a reference image, modification text, and a target image, built from public documents across five classes. For evaluation, the galleries include same-source distractors with different edits, requiring methods to distinguish versions of the same document. On CDocIR, the reference image alone is a strong baseline, while text alone performs poorly but improves retrieval when paired with the reference. Benchmarking existing CIR methods and multimodal large language models (MLLMs) shows that methods combining the image and text into a single query embedding struggle to distinguish edited document versions. Building on these findings, we propose EditPointer, a baseline which uses the text to predict how each reference patch feature should change. An edit gate gives greater weight to patches with larger predicted changes, and relative-edit matching favors candidate patches that match the predicted features more closely than the original ones. With a frozen CLIP encoder and 1.84M trainable parameters, EditPointer achieves 60.1 R@1, exceeding the strongest trained CIR method and zero-shot MLLMs by 4.8 and 7.1 points, respectively. The gate also supports sparse scoring and post-hoc delta-consistency reranking, which reaches 62.3 R@1 with hubness correction.
> [文本2]
> Coordinated Concept Erasure for Multimodal Similarity Models
> 
> Removing correlations with an unwanted attribute from image and text embeddings can alter the similarities used for retrieval. Minimizing changes to each embedding separately need not preserve their similarity. We therefore choose the edits jointly while requiring zero covariance with the attribute labels in each modality. For bilinear similarities such as dot products, we characterize the score matrices attainable under these constraints, allowing convex score-based objectives to be optimized directly in common dot-product models. We show that separate minimum-change erasure minimizes squared score change on independent pairs, derive when dependence permits improvement on matched pairs, and give conditions for attaining the separate score optima with shared edits across several modalities. In cosine retrieval on the COCO image-text dataset, we jointly erase associations with twelve groups of object categories. We measure recall at rank one, the fraction of queries with a correct match ranked first. Our edit penalizes changes in relative candidate scores and recovers $17$-$70\%$ of the recall lost to separate erasure, with comparable residual concept covariance on new images. In an audio-video-text model, shared edits nearly halve the total mean squared score change of separate erasure.
> 
> ===== P2R31C001 =====
> [文本1]
> Towards Measuring Secure Agent Deployment In The Indian Institutional Context
> 
> Agentic benchmarks are based on multi-turn QA framework for assessing model capabilities under agentic workload. Current benchmarks are primarily designed with tool-call-user interaction as the primary modality while neglecting subtle contextual, task-specific requirements, and linguistic differences for workflows. These limitations translate to an underestimation of the downside risk of large- scale deployment of agentic systems in digital public infrastructure. We present three proof-of-concept Inspect environments covering a range of specific Indian institutional use cases (Govt. welfare eligibility, UPI dispute triage, and IRCTC rail booking) and present validation baseline metrics on a set of five LLMs. We built a deterministic oracle-based evaluator, reporting per-step success in the agentic loop instead of aggregate success/failure metrics across more than 300 instances. We also introduced a probe for measuring model response to new rules in presence of prior seen stale rules. On our validation set, we could pinpoint the exact failure step in the pipeline due to the detailed environment design. We believe our environments will serve as a framework for future development of high-fidelity agentic environments focused on the needs of the user and provide a more trustworthy evaluation proxy to inform governance policies and vendors for the large-scale deployment of such systems while mitigating harm. The code repo can be found here.
> [文本2]
> Understanding and Improving the Reliability of Completion Claims in Agentic Program Repair
> 
> LLM-based coding agents are increasingly deployed for repository-level program repair, and developers act on their completion claims to decide whether to review a patch, schedule another attempt, or close the issue. However, a passing patch and a trustworthy completion claim are different outcomes: agents can report success after nearly every attempt, and evaluations that score only patch acceptance cannot reveal how much a success claim tells a developer. To address this limitation, we propose an evidence-carrying evaluation framework that treats each delivery as a patch paired with a claim and explicitly separates the reporting decision from patch generation and from the evidence supporting each recorded outcome. Holding submitted patches fixed, we replay reporting policies on 1,296 archived assignments, screen direct repairs with new issue-specific behavioral checks that the agents unseen, and audit patch and execution identity behind every label, thereby isolating what a check filters from what a revision changes. We validate the framework on 24 SWE-bench Verified issues across twelve agent--model configurations and three repair workflows. We show that the direct success signal retains only 263 passing patches against 261 expected under uniform selection (at most 269 attainable), while an independent behavioral check raises claim precision from 43.5\% to 54.3\% without losing any supported claim. Furthermore, a provenance audit of 2,341 executions reveals that five official-gate claims remain unverified. These results demonstrate that reliable repair evaluation must establish what a check filters, what a revision changes, and which execution supports the reported outcome.
> 
> ===== P2R31C016 =====
> [文本1]
> Read Grouping and the Capacity of DNA Storage Channels
> 
> We study how read grouping affects the capacity of DNA storage channels. The pooled decoder observes an unordered multiset of reads. The grouped decoder also knows which reads come from the same strand. Neither decoder knows the strand indices. We first consider a discrete memoryless read channel with independent and identically distributed read counts of finite mean. We determine the grouped and pooled capacities as the number of strands $M$ and the strand length $L$ tend to infinity with $(\log_2 M)/L\to r<\infty$. For a fixed input distribution, we bound the contribution of each read count to the pooled rate in two ways. A random coding argument shows that joint decoding without prior clustering achieves the expected minimum of the two bounds. Maximizing this expectation over the input distribution gives the pooled capacity. Grouping can strictly increase capacity even when both capacities are positive. Let $c_j$ denote the capacity with $j$ conditionally independent reads per input symbol. If $c_j>c_1$ for some $j$ that occurs with positive probability, the grouping gain is positive on a single open interval. Its unique maximum occurs at $r=c_1$, where the pooled capacity vanishes. If no such $j$ exists, the capacities coincide for all $r$. We extend the capacity formulas to channels with synchronization errors. At equal mean coverage, independent Poisson sampling and a fixed number of uniform draws with replacement give the same capacity. We identify the rate intervals on which fixing the total strictly increases the optimal error exponent below capacity and the optimal correct-decoding exponent~above~capacity.
> [文本2]
> Beezy: A Hybrid DNA Storage Architecture for Strand Order Recovery
> 
> DNA offers high information density and stability, but synthesis length limits require dividing files into short strands. Therefore, recovering block positions from unordered reads commonly requires indices whose length increases with storage scale, reducing space for data. Here we present Beezy, a hybrid DNA storage architecture that uses payload sequence features and short headers to recover strand order, while storing the complete position mapping digitally so that headers need not grow with storage scale. In simulations without error correction or sequence errors, Beezy correctly positions all remaining strands after 80\% strand loss. With error correction, it completely recovers an image file at $11\times$ depth under 10\% total insertion, deletion and substitution errors in simulations and at $7\times$ sequencing depth in vitro. Calculations show that, for a 48~nt strand budget, storing 1~PB requires 45.45\% fewer nucleotides than explicit indexing, excluding primers and error correction redundancy.
> 
> ===== P2R31C005 =====
> [文本1]
> Hearing Where It Is Seen: Training-free Joint Generation of 360-degree Video and Object-level Spatial Audio for Virtual Reality
> 
> The increasing demand for immersive VR environments has heightened the need for 360-degree video in which every sound comes from where, and when, its source is seen. However, 360-degree video generators produce no audio or only non-spatial audio, video-to-ambisonics methods require an existing video and paired training data, and training-free cascades rely on external segmenters and video-to-audio models that estimate the location and timing of each sound apart from the generation. We propose OmniEnv360, a training-free method that generates a looping 360-degree video together with object-level first-order ambisonics (FOA) from text with a single pretrained joint audio-video diffusion model (LTX-2.3). Our key observation is that, for generated content, the generator itself knows where and when each object sounds. We read the video-to-text attention of the model and aggregate it on the sphere, obtaining masks of the sounding objects without a detector. We then introduce in-generation object audio branches, in which the audio of each object attends through video-to-audio attention only to its own video tokens, so that every track follows the timing of its object while the video stays bit-identical; each track is encoded into FOA toward the direction where its object is seen. We also extend the latent shift of Mobius to both stages and to audio with a common physical time, and make every other module whose receptive field crosses the loop boundary periodic, so that the video and the FOA loop with the same 5-second period. Experiments show that our masks locate sounding objects with 42% lower error than a segmenter, and that our FOA lowers the direction error of OmniAudio by 41% and its audio-video desynchronization by 35%, and the desynchronization of a segmenter-based cascade by 21%, offering a training-free solution for immersive audio-visual scene creation.
> [文本2]
> Where Does the Video Go? Tracing and Steering Visual Evidence Flow for Hallucination Mitigation in VideoLLMs
> 
> Video Large Language Models (VideoLLMs) remain prone to spatial and temporal hallucinations. Existing methods often treat these two types of hallucination in isolation, steering model decoding through spatial or temporal perturbations. However, spatial and temporal understanding jointly emerge from a unified causal encoding process through which visual evidence propagates within the language model. By analyzing this process, we uncover a coarse-to-fine visual evidence pathway: the model first organizes and broadly integrates video information within and across frames, then selectively retrieves query-relevant evidence, and finally consolidates it into answer representations. Building on this finding, we propose Retrieval-Head Contrastive Decoding (RHCD), a training-free method that dynamically identifies query-relevant retrieval heads based on changes in visual attention induced by query conditioning. RHCD contrasts normal decoding with a counterfactual branch that suppresses the visual readout of these heads, thereby strengthening predictions supported by visual evidence. Experiments on video hallucination and general video understanding benchmarks demonstrate that RHCD effectively improves visual faithfulness without additional training or perturbing the input video.

---

## 顾问答复

```json
[
  {
    "pid": "P2R31C011",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇仅有检索与嵌入领域的宽泛重合，缺乏共同评价维度或可验证互补关系。"
  },
  {
    "pid": "P2R31C001",
    "usable": true,
    "query": "Inspect 环境中的 oracle 评估器与证据携带评测框架衡量代理表现的核心依据有何不同？",
    "answer": "oracle 评估器按多轮工具调用循环逐步报告成功，并可定位流水线中的具体失败步骤；证据携带评测框架把每次交付视为补丁与声明的配对，并将报告决策与补丁生成及支持结果的证据分开审查。前者关注代理执行步骤是否成功，后者关注完成声明是否可信及证据从何而来。",
    "quote1": "deterministic oracle-based evaluator, reporting per-step success in the agentic loop",
    "quote2": "separates the reporting decision from patch generation and from the evidence supporting each",
    "note": ""
  },
  {
    "pid": "P2R31C016",
    "usable": true,
    "query": "DNA 存储中的按链分组解码器所掌握的信息与 Beezy 恢复链顺序所依赖的信息有何不同？",
    "answer": "按链分组的解码器额外获知哪些读段来自同一条链，但不知道各链的索引；Beezy 则利用负载序列特征和短头恢复链顺序，并把完整位置映射数字化保存，使短头不必随存储规模增长。前者依赖读段的分组归属，后者依赖序列特征、短头与数字位置映射。",
    "quote1": "The grouped decoder also knows which reads come from the same strand",
    "quote2": "uses payload sequence features and short headers to recover strand order",
    "note": ""
  },
  {
    "pid": "P2R31C005",
    "usable": true,
    "query": "OmniEnv360 与 RHCD 在利用模型注意力信号方面有何不同？",
    "answer": "OmniEnv360 读取模型视频到文本的注意力并聚合到球面，从而得到发声对象掩码，再让对象音频支路只关注对应的视频 token；RHCD 根据查询条件引起的视觉注意力变化动态识别检索头，并在抑制这些头视觉读出的反事实分支中与正常解码对比。前者把注意力用于建立声画对象对应，后者用于筛选并强化有视觉证据支持的预测。",
    "quote1": "We read the video-to-text attention of the model and aggregate it on the sphere",
    "quote2": "a counterfactual branch that suppresses the visual readout of these heads",
    "note": ""
  }
]
```
