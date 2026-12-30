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
> 2) 顶层必须是 JSON 数组；每个输入 `===== P2R28Cxxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
> 3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：{"pid":"P2R28C001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
> 4) pid 必须逐字复制输入标题中的 `P2R28Cxxx`，不得输出 B001、AR001 或编号。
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
> ===== P2R28C019 =====
> [文本1]
> Decision Models in Web Crawling: A Case Study on Low-Resource Languages
> 
> Decision models, also called System 1 models, return a calibrated probability for a typed question about a text, and they are increasingly used for zero-shot classification and ranking. A focused crawler faces such a question for every link it finds: does this link lead to a page that we want? We study where and why general decision models help a focused crawler for low-resource languages, and what a cheap link scorer misses. Web texts in these languages sit on a few small sites, mostly among pages in larger languages (on the Lezgian sites in our study, 7,347 of 54,351 pages are in Lezgian), and no data exist to train a link scorer. On GlotCrawl-60, our new web snapshots of sites in 60 languages, all crawlers replay the same crawl from the same seed URLs with the same request budget. On 40 test languages, the commercial decision model Jev finds 1.38 times as many target-language pages as a breadth-first (BFS) crawler and the open-weights Perplexity Decider 1.34 times, but a small zero-shot scorer that learns from its own fetches comes close with 1.33 times. A link-level analysis shows where the decision models gain: they rank links much better when the link address carries no code of the language and the link text is not in the language, where the cheap scorer has no direct signal. Most of their lead in harvest is a head start in the first tenth of the crawl, before the cheap scorer has learned from its fetches; after that, both find new pages at about the same rate. In the replay, each extra page that Jev finds costs about $0.002 in model fees. On a live crawl of five languages, the BFS crawler and the learning scorer reach 0.85 times the pages that the replay predicts (geometric mean), and the gain of the learning scorer over BFS is as large as in the replay (2.17 against 2.22 times), but on one language the order of the two crawlers reverses.
> [文本2]
> Weaving the Web at Scale: A Data Probing Study on Document Relations for Long-Context and Beyond
> 
> Documents can be connected by authored references, such as hyperlinks and citations, or by shared content. Both kinds of connection have been used to build training sequences, but most studies examine them separately, leaving their relative value at scale unclear. We construct WebGraph from 593M quality-filtered, deduplicated web documents and their 8.7B in-corpus hyperlink occurrences, then compare it with a dense retrieval graph over the same document collection. An LLM judge with an overlap-aware rubric finds that most hyperlinks are semantic, yet only half of linked pairs offer genuinely complementary context. The rest add little or nothing. Retrieval neighbors are relevant but often near-duplicates, with 37% of top-3 pairs judged to have high overlap. To separate relevance from added information at corpus scale, we train an edge scorer on the judge's labels, reducing the share of high-overlap retrieval pairs to 14%. Our 128K annealing experiments suggest that mixing the two relation types gives the broadest gains. With path ordering, the mixed graph beats the best single-source result on each of the three 128K measures (RAG, ICL, and RULER) by 1.2 to 4.7 points. Across the two orderings we test, the mixed graph raises MMLU by 5.5 to 7.1 points over the unstitched baseline, compared with at most 2.4 points for either source alone.
> 
> ===== P2R28C005 =====
> [文本1]
> Enhancing Learned Relevance Eviction with Temporal Optimization and Semantic Decision Models
> 
> Long-horizon agents must decide which records to retain under a fixed storage budget before future queries are known. We extend Learned Relevance Eviction (LRE) by neutralizing its fitted log-length term, reallocating the token budget through temporal record exchanges, and using semantic decision scores from partial session views to adjust local rankings. At 20% WordPiece capacity on SubtleMemory, Length + Temporal LRE preserves 87 complete evidence sets of 1,522 versus 55 for Adapted Original LRE (+58.18% relative). Exploratory broad Jev fusion ($α=0.75$) preserves 85 (+54.55% against the same baseline). At the prespecified weight ($α=0.50$), broad Jev increases complete sets returned by bounded hybrid retrieval from 32 to 57 of 1,522 (+78.13%) and short-evidence preservation from 31 to 88 of 599 sessions (+183.87%) relative to Length-Neutralized LRE. Shortest-First and Observable Length Control preserve more complete sets than either extension on SubtleMemory, and the matched Jev-Gemini comparison remains inconclusive. Rankings vary by dataset. On the previously exposed LoCoMo development histories, length neutralization alone raises history-macro complete retention from 34.05% to 39.14% (+5.09 percentage points). These results characterize annotated evidence retention and retrieval accessibility. Downstream answer accuracy remains unmeasured.
> [文本2]
> Millisecond Retrieval, Second-Scale Answers: Measuring and Reducing Latency in Hybrid Document-Tabular RAG
> 
> We measure where the response time of a hybrid retrieval-augmented generation (RAG) system goes, and reduce it. Moqtarineen, whose name means coupled or linked together in Arabic, is a high-performance Rust engine that routes each question to vector retrieval, to SQL analytics behind a pluggable backend, or to both, followed by a cross-check of the document's claim against the data. On a geoscience corpus, retrieval takes 7.33 ms on average and a complete answer 880 to 1,076 ms. Under 1% of latency is retrieval, and the rest is sequential language-model round trips, each adding 403 ms (95% interval 362-449). A local lexical router that abstains when evidence is weak decides 8 of 13 questions without a model call, which lowers mean latency by 18.2% (396 ms per removed call in a paired test) with no observed change in accuracy. Running independent calls concurrently lowers median latency by 16 to 26% on cross-checks and from 1,064 to 718 ms on model-routed analytics questions, the latter at 17% more tokens when the local router runs first. On 159 held-out questions written without access to the system, the router's precision is 86% (73-94) for its first version and 100% (90-100) for its second. Under identical conditions, a document-only RAG answers none of 20 analytics requests, while the hybrid system answers all 20 at 2.2 times the median latency. Its median latency is also 8.5% lower than that of a model-routed hybrid of the same accuracy.
> 
> ===== P2R28C016 =====
> [文本1]
> LEND: Ultra-Long-Context Speculative Decoding Needs Only One Reader
> 
> In speculative decoding, a small drafter predicts several tokens ahead, and the target model checks them in one pass. On long inputs, attending to the whole input needs long-context training and a growing KV cache, while a sliding window drops the text before it. We find that the target, which has already read the whole input, can read for the drafter with one group of its attention heads: from 4K to 1M tokens, this group attends mostly to the sentence that holds the answer while the target writes it. From this finding, we build LEND (learn near, borrow far), in which draft layers attend to the latest tokens and borrow the far context through frozen copies of these heads, which read the target's KV cache. LEND leaves the training of parallel drafters such as DFlash and DSpark unchanged: trained only with inputs of up to 4K tokens, they handle up to 1M tokens, over 200 times longer, with this one group as their only reader and a KV cache of fixed size. With Qwen3.5-4B, LendSpark (DSpark on LEND) averages 4.91 tokens accepted per step over 20 long-input sets from 32K to 1M tokens, against 1.87 for DSpark and 3.73 with long-context training; at about 1M, it still gets 3.97-4.31, against 1.18-1.62 for DSpark. In SGLang, it decodes 3.1-3.4x as fast as the target alone from 32K to 1M. Our code is available at https://github.com/TUDa-HWAI/LEND.
> [文本2]
> DSparse: Long-Context KV Retrieval for Parallel Speculative Decoding
> 
> Parallel speculative drafters condition on target hidden states to propose multiple tokens in a single forward pass. As sequences grow longer, caching and attending to the full history of hidden states becomes increasingly expensive. Restricting the drafter to a local window bounds both costs but can exclude earlier passages that recur later in generation. We show that a small subset of target attention heads preferentially attends to positions whose subsequent tokens match the upcoming continuation. This signal is available before drafting begins. Building on this observation, we introduce DSparse, a parallel speculative drafter that augments local hidden-state conditioning with sparse retrieval from the target model's existing key-value (KV) cache. Four attention heads selected offline locate contiguous KV spans. DSparse aligns the rotary positions of the retrieved keys with the upcoming draft slots, allowing each draft layer to attend jointly to its local context and at most 32 retrieved entries per round. Across three target models, DSparse improves greedy mean acceptance length over DFlash 2 by 14.9%-21.2% and single-request decode speedup by 11.5%-19.2%, averaged over six long-context and agentic benchmarks. Our analysis on Qwen3.5-9B shows that accuracy improves most when matching continuations occur exclusively beyond the local window.
> 
> ===== P2R28C010 =====
> [文本1]
> Auditing RAG and Agent-Memory Evaluations with Measured Error Rates
> 
> The accuracy reported for a retrieval-augmented generation or agent-memory system can mislead when its questions are answerable without retrieval, when its judge or answer key grades incorrectly, or when the comparison gives competing systems different token budgets. ProvGauge is an open-source audit that tests for each of these on a team's own questions, corpus, and logs: Regime measures accuracy without documents, Grader Audit compares a panel of judges and checks the answer key, and Lift compares the system with flat retrieval at equal tokens. We measured each diagnostic's error rates on cases with known answers. For planted differences from -10 to +15 points, when Lift declared one system more accurate, it was the correct one; with 200 questions it detected a 10-point gain in 97% to 100% of replicates, and falsely found equivalence in 0.5%. The answer-key auditor flagged all 30 keys with planted errors, but half or more of its flags on real keys were false, so a person must review them. An audit of Mem0 on 400 LoCoMo questions shows how much these choices matter. At equal evidence tokens, Mem0's memories were 14 to 16 points more accurate than flat retrieval; once the baselines also received the tokens that Mem0 spent building its memory, flat retrieval was 6 to 7 points more accurate. With every question removed whose key our review or an independent audit of LoCoMo found wrong, flat retrieval still led by 5.2 points, short of significance under the majority grades. A strict judge, applied to every system alike, cut Mem0's lead by about half, and on the first 120 questions it left the comparison unresolved. Who grades can change the size of a reported difference, and which tokens count can reverse its direction. ProvGauge reports these effects with measured error rates, so a team can judge whether the added complexity of a retrieval or memory architecture improves accuracy.
> [文本2]
> Auditing Confounds in Medical Classifiers with Calibrated Iterative Falsification Tests
> 
> Clinical classifiers built on frozen encoders are usually judged by an aggregate AUC, although a high AUC may come from acquisition source, patient identity, or recorded clinical variables that will not hold at a new hospital. However, existing shortcut tests examine one named cue and do not report their own error rates. We propose an iterative falsification audit for frozen-feature classifiers in which each verdict selects the next test. The audit combines a confound-stratified test that ablates shortcut and residual directions under random-direction and retrained-head controls, decision rules that assign a follow-up test to each outcome, and a planted-marker calibration that estimates the false-flag rate and power. When the marker was unrelated to the label, the calibration flagged 0 of 20 splits per encoder. The planted marker was detected in at least 80% of splits for two of three encoders at prevalence 0.7 to 0.9, with lower sensitivity for TorchXRayVision. A full audit that adds a retrained-head criterion flagged the marker in all 50 repetitions per encoder from prevalence 0.8 and raised no flag in 200 repetitions at no association. We applied the audit to three public-data disease settings. In tuberculosis (TB) radiographs, acquisition source was perfectly aligned with the label in training, and a classifier trained on Belarus TB cases and RSNA normals achieved AUCs of 0.455 to 0.542 on source-matched Shenzhen and Montgomery data, while multilayer perceptron probes still decoded source after linear erasure (AUC 0.942 to 0.998). In glioma, ablating WHO grade collapsed predictions to a single class, and grade-excluded refits achieved discordant AUCs of 0.563 to 0.812. In malaria, replacing estimated parasite pixels did not eliminate predictive performance (patient-grouped AUC 0.952 to 0.977), and uninfected cells retained patient infection status information (AUC 0.948 to 0.953).

---

## 顾问答复

```json
[
  {
    "pid": "P2R28C019",
    "usable": true,
    "query": "聚焦爬虫中的通用决策模型与WebGraph中基于LLM的链接判别在筛选有价值网页链接时有何不同？",
    "answer": "通用决策模型在链接地址不含语言代码且链接文本不是目标语言时，对链接的排序提升最明显，弥补了廉价评分器没有直接信号的情形；WebGraph的LLM判别发现多数超链接具有语义相关性，却只有约一半提供真正互补的语境，并通过边评分器压低检索邻居中的高重叠。前者依靠在语言线索缺失时仍能判断链接指向目标语言页面，后者重在区分语义相关与额外信息价值。",
    "quote1": "rank links much better when the link address carries no code of the language",
    "quote2": "only half of linked pairs offer genuinely complementary context",
    "note": ""
  },
  {
    "pid": "P2R28C005",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别涉及长期记忆保留和混合文档-表格RAG时延，仅有宽泛RAG主题重合，无共同评价维度或可验证互补关系。"
  },
  {
    "pid": "P2R28C016",
    "usable": true,
    "query": "在长上下文并行投机解码中，LEND与DSparse利用目标模型KV缓存的机制有何差异？",
    "answer": "LEND让草稿层关注最近词元，并通过目标模型注意力头的冻结副本读取其KV缓存中的远距离上下文；DSparse则用离线选择的四个目标模型注意力头定位连续的KV片段，并将检索到的键的旋转位置与即将生成的草稿位置对齐，使草稿层同时关注局部上下文和有限检索项。两者都借用目标模型注意力头补足局部草稿器，但LEND以冻结副本充当远端读者，DSparse采用按轮稀疏检索并显式对齐位置。",
    "quote1": "borrow the far context through frozen copies of these heads",
    "quote2": "Four attention heads selected offline locate contiguous KV spans",
    "note": ""
  },
  {
    "pid": "P2R28C010",
    "usable": true,
    "query": "ProvGauge与医学分类器的迭代证伪审计在建立审计结论可信度时分别依靠哪些机制？",
    "answer": "ProvGauge在已知答案的案例上测量各诊断的错误率，包括Lift在植入差异下判断系统优劣及误判等价的情况，以及答案键审计对植入错误和真实键的标记；医学分类器的迭代证伪审计则组合混淆分层消融、随机方向与重训头控制、按判定结果选择下一测试的规则，并以植入标记校准来估计误报率和检出能力。前者以已知答案和植入差异直接考核多项诊断，后者把校准标记嵌入逐轮证伪流程并控制捷径与残差方向。",
    "quote1": "We measured each diagnostic's error rates on cases with known answers.",
    "quote2": "a planted-marker calibration that estimates the false-flag rate and power",
    "note": ""
  }
]
```
