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
> ===== P2R36C005 =====
> [文本1]
> DualGate: Early Stopping for Reasoning Language Models via Selective KV Cache Probing
> 
> Reasoning language models often continue thinking after their answers have stabilized, yet convergence does not guarantee correctness, and generating trial answers to check whether to stop adds decoding overhead and complicates state restoration in hybrid recurrent architectures. We present \textbf{DualGate}, an adaptive early-stopping framework that separates redundancy detection from correctness prediction through selective key-value (KV) cache probing. The first gate monitors representation drift, relative KV norm, and page-level cache similarity for sustained signs of redundancy; only then does the second gate activate a learned, read-only probe that queries the KV cache of full-attention layers to predict whether stopping would yield a correct answer. DualGate ends reasoning only when both gates agree, avoiding trial decoding and state rollback. In offline replay on Qwen3.5-9B (using checkpoints subsampled by completed trace length), the three-probe ensemble saves 72.1\%, 43.1\%, and 13.8\% of total tokens on GSM8K, MATH-500, and AIME, with paired 95\% accuracy-delta lower bounds exceeding $-1$ percentage point on each benchmark. In a separate live test on 16 paired problems at a 2K cap, DualGate yields a $1.59\times$ speedup.
> [文本2]
> SourceKV: Efficient KV Retrieval for Long-Context LLM Inference via Head-Level Index Sharing
> 
> Long-context LLM inference is increasingly constrained by the KV cache, whose memory footprint and per-step access cost grow with context length. To mitigate this bottleneck, KV retrieval preserves the complete historical cache for later access and dynamically selects a subset of KV pairs at each decode step. However, many existing retrieval methods reduce per-head selection cost by grouping tokens into pages and ranking pages rather than individual positions. We instead reduce full-history scoring along the head dimension. We find that each KV head can reuse token indices from one of a few source KV heads, yielding outputs closer to those under its own token-level top-$b$ indices than those from page-level proxies. Based on this observation, we propose SourceKV, which performs one-time offline calibration to select source heads and target-to-source routes. During decoding, only the selected source heads perform token-level scoring over the complete history; each KV head reuses its routed source indices and computes attention with its own retrieved KV pairs. Experiments on four long-context benchmarks and six models spanning dense, MoE, and hybrid-attention architectures show that SourceKV matches or outperforms all evaluated KV cache compression baselines while remaining close to FullKV, with 17.7% lower decode latency than FreeKV on an A800 GPU at 128K context.
> 
> ===== P2R36C004 =====
> [文本1]
> BenchSage: Building Executable Agent Benchmarks from Plain-Language Requests
> 
> Evaluating AI agents requires testing how they act in real environments, which are costly to build and verify by hand. Existing automated methods either generate static question--answer sets or rely on agents to design and check tasks from scratch, which often yields unreliable tests. We introduce BenchSage, an autonomous pipeline that turns a plain-language request into a verified agent benchmark. BenchSage distills 1167 existing benchmark papers and repositories across 15 domains into 269 reusable skills. It pairs this library with a four-role pipeline where independent agents review the plan before construction and verify the finished tasks through execution. We evaluate $14$ solver models across $30$ benchmarks constructed for Coding and Scientific Discovery. Baseline methods produce easy tasks where most models score above 81% and ranking reliability drops near zero. BenchSage instead achieves the highest task discrimination, split-half reliability, and LLM-judged validity. Inspecting solver trajectories on the BenchSage benchmarks further reveals where agents fail. On Coding, agents often stop as soon as existing tests pass, so their changes fail on edge cases or break existing functionality. On Scientific Discovery, scripts run cleanly, yet agents fail silently when they skip data cleaning or state conclusions that contradict their own output. We hope BenchSage makes it practical to build reliable benchmarks on demand and identify where agents fall short as they move into new domains.
> [文本2]
> EvolvingResearch Benchmark: How Well Do Deep Research Agents Adapt to Evolving User Requirements?
> 
> Users working with deep research agents may revise their requirements as research progresses, yet most existing benchmarks evaluate single-turn tasks with fixed requirements, leaving adaptation to these changes insufficiently assessed. We introduce EvolvingResearch, a multi-turn benchmark that supports fair, turn-by-turn comparisons of deep research agents' ability to adapt to evolving user requirements across 4 scenarios motivated by real-world research needs. Building on DRACO tasks and their original rubrics, we structure task requirements and apply predefined update rules to construct 150 multi-turn research tasks spanning 543 annotated turns, covering (1) deepening, (2) requirement withdrawal, (3) direction switching, and (4) mixed scenarios. Each task pairs a predefined user-query sequence shared across agents with turn-specific criteria for evaluating each complete report along 3 dimensions: (1) continuing requirement satisfaction, (2) newly applicable requirement satisfaction, and (3) scope compliance. Experiments with 5 frontier models in a shared ReAct harness reveal incomplete and uneven adaptation. Model strengths vary across scenarios and evaluation dimensions, while scope compliance is a shared weakness, particularly in direction switching. Turn-level analyses further show that satisfaction of continuing requirements can decline as tasks change, and previously satisfied requirements may go unmet when users return to them. We make EvolvingResearch and its evaluation code available at https://github.com/zjukg/EvolvingResearch to support systematic analysis of adaptation failures that single-turn evaluation alone does not readily reveal.
> 
> ===== P2R36C008 =====
> [文本1]
> Do Video-LLMs Write Good Lecture Summaries? Measuring What They Keep of Speech and Screen
> 
> Video large language models (Video-LLMs) are often used to summarize long lectures, so that people can get the content without watching them and systems can index it for search and retrieval. Such a summary can pass on only what it keeps, yet current benchmarks do not show what a summary leaves out. We present AVLecSumm, in which 1,038 questions on 395 English and Korean lectures must be answered from a model's summary alone and are labeled by whether the answer was said, shown, or both. The summaries are notes with screenshots, text with a few video frames, written by two omni models that also take the audio and by three vision-only models. A summary has to leave things out, but we find that Video-LLMs make poor use of its limited length. With the video available, omni models answer 72.4% of the questions about what was only said, but only 34.1% from summaries written in a single pass, which is no better than cutting the transcript evenly to the same length. The same models keep considerably more in a summary of the same length when they first divide the lecture into parts and take notes on each part. What is shown is best kept by showing it again, and a few added frames improve every summary, especially on questions about charts and diagrams.
> [文本2]
> Seen2Known: Can MLLMs Articulate What Videos Convey Beyond the Pixels?
> 
> Multimodal large language models (MLLMs) now describe videos in fine detail, and visual captioning benchmarks assess whether these captions cover visible content completely and faithfully. Covering visible content, however, is only part of understanding a video, which also requires grasping what it conveys through world knowledge beyond the pixels. In many real-world scenes, without such knowledge, even a visually accurate caption cannot tell what is happening or why. To this end, we introduce Seen2Known, a knowledge-grounded video captioning benchmark of 671 knowledge-intensive videos across nine domains that tests whether captions identify and explain what is seen. Through necessity screening, verification against sources and video frames, and human review at every stage, we construct 4,654 reference knowledge keypoints spanning specific identities and contextual explanations, alongside 5,922 de-named visual keypoints. Our evaluation protocol, SENSE (Scene-grounded Evaluation of Necessary Subjects and Explanations), assesses reference knowledge coverage, accuracy, and identification specificity separately from coarse visual coverage on the same caption, while characterizing knowledge expressed beyond the reference scope. Under direct inference, leading proprietary models achieve 92.4-96.8% coarse visual recall, yet reference knowledge recall reaches at most 53.9%. Reasoning and external search improve coverage but leave substantial knowledge omissions. Seen2Known provides a testbed for advancing MLLMs from describing what is seen to articulating what a video conveys. Project page: https://github.com/yizzz927/Seen2known.
> 
> ===== P2R36C001 =====
> [文本1]
> Distinct Semantic IDs for Generative Retrieval via Collision Separation with Stage-Aware Quantized Residuals
> 
> Generative retrieval and recommendation models decode semantic IDs (SIDs), short code sequences produced by a residual-quantized autoencoder (RQ-VAE). An RQ-VAE can assign the same SID to several items, including items unseen during training. These collisions can substantially hurt retrieval, because even a correctly generated SID cannot identify the intended item. We propose Direct SID Collision Separation (DSCS), an RQ-VAE training objective that pushes apart the encodings of items sharing an SID. At high strength on the original path, DSCS reduces collisions but lowers reconstruction quality and retrieval on most catalogs. Where retrieval falls, the right SID is generated less often. One possible explanation is that the collision loss moves item encodings while the codebooks stay fixed between refits. We therefore propose Stage-Aware Quantized Residuals (SAQR), where each codebook learns by gradient from its own residual and so moves with the encodings. With SAQR, DSCS at low strength reduces collisions while preserving much of SAQR's reconstruction gain. Across five public datasets spanning four retrieval task types, DSCS+SAQR yields an average relative improvement of 20% in strict retrieval recall@10 over the original RQ-VAE.
> [文本2]
> N-best Verifier for Semantic-ID Generative Retrieval
> 
> Semantic-ID (SID) generative retrieval is trained by teacher-forced next-token prediction (NTP), yet serving returns ranked items after finite beam search and SID-to-item grounding, often with several relevant items per history. NTP therefore does not generally optimize the multi-positive item-ranking objective that serving ultimately requires. For a fixed candidate pool, the two objectives are equal only when there is only one positive candidate and each SID corresponds to exactly one candidate item---conditions broken by SID collisions and invalid or unretrieved routes. This paper presents the \emph{$N$-best Verifier} (NBV), a parameter-efficient, serving-aligned post-training method. A frozen generator produces its implemented $N$-best item pool; NBV then uses frozen history states, candidate SID embeddings, and sequence scores to increase the aggregate probability assigned to relevant in-pool items over the generator's own distractors. In the OpenOneRec experiments, only a 3.23--4.82M-parameter ranker---0.06--0.19\% of the corresponding generator---is trained; generation, search, and grounding remain fixed. Across four released OpenOneRec backbones, NBV improves Short Video Rec Recall@32 by 13.7--14.6\% and Pass@32 by 14.2--16.2\% over likelihood ranking on the identical pool, and substantially improves Ads Rec. A parameter-matched DIN adaptation retains most of these gains but trails NBV on 14 of 16 task--backbone--metric comparisons. This matched control isolates scoring architecture while holding frozen generator representations, pool-matched supervision, and parameter count fixed. On YaMBDa-5B, fixed and daily NBV improve mean R@100 by 7.35\% and 9.39\%, respectively, over RQ-NTP.

---

## 顾问答复

```json
[
  {
    "pid": "P2R36C005",
    "usable": true,
    "query": "DualGate与SourceKV在利用KV cache降低推理开销的机制上有何不同？",
    "answer": "DualGate通过选择性探测KV cache来提前终止推理：先由第一门监测冗余迹象，再由第二门用只读探针查询全注意力层的KV cache以判断停止是否仍能得到正确答案，只有两门同意才停止；SourceKV则通过离线校准选择源KV头和路由，使各KV头复用源头的token级索引，只有源头对完整历史评分，从而降低长上下文解码延迟。",
    "quote1": "a learned, read-only probe that queries the KV cache of full-attention layers",
    "quote2": "each KV head can reuse token indices from one of a few source KV heads",
    "note": ""
  },
  {
    "pid": "P2R36C004",
    "usable": true,
    "query": "BenchSage与EvolvingResearch在揭示智能体失败所依托的评测设置上有何不同？",
    "answer": "BenchSage通过四角色流水线在构建前审查计划，并以执行验证已完成任务，在Coding和Scientific Discovery的可执行智能体基准上考察求解模型；EvolvingResearch则依据预定义的需求更新规则构造多轮研究任务，沿持续需求满足、新增需求满足和范围合规三个维度逐轮评测深度研究智能体的适应情况。",
    "quote1": "a four-role pipeline where independent agents review the plan before construction",
    "quote2": "a multi-turn benchmark that supports fair, turn-by-turn comparisons",
    "note": ""
  },
  {
    "pid": "P2R36C008",
    "usable": true,
    "query": "AVLecSumm与Seen2Known在衡量视频模型对视频内容的覆盖时侧重的信息类型有何不同？",
    "answer": "AVLecSumm以仅凭摘要作答的问题考察摘要保留内容，并按答案属于口头说出的、屏幕显示的或两者兼有来标注，侧重语音与屏幕信息；Seen2Known通过SENSE把参考知识覆盖、准确性和识别特异性与粗粒度视觉覆盖分开评估，侧重像素之外的知识性内容。",
    "quote1": "labeled by whether the answer was said, shown, or both",
    "quote2": "reference knowledge coverage, accuracy, and identification specificity",
    "note": ""
  },
  {
    "pid": "P2R36C001",
    "usable": true,
    "query": "DSCS+SAQR与NBV在SID生成检索中干预的环节有何不同？",
    "answer": "DSCS+SAQR在RQ-VAE训练阶段把共享同一SID的物品编码推开，并让码本随各自残差学习，以减少SID碰撞并改善重建与召回；NBV则在生成后对冻结生成器产生的N-best候选池进行轻量后训练，利用历史状态、候选SID嵌入和序列分数提高相关候选的聚合概率，同时保持生成、搜索和接地不变。",
    "quote1": "an RQ-VAE training objective that pushes apart the encodings of items sharing an SID",
    "quote2": "increase the aggregate probability assigned to relevant in-pool items",
    "note": ""
  }
]
```
