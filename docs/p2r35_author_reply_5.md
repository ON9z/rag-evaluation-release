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
> ===== P2R35C004 =====
> [文本1]
> Advances in Visual Document Retrieval: Architectures, Benchmarks, and Challenges
> 
> Visually rich documents, such as annual reports or scientific papers, encode meaning not only in text, but also in layout, tables, and figures, whose information is not completely extracted with OCR (Optical Character Recognition) inclusive pipelines. Traditional retrieval pipelines that depend on OCR, layout detection, and text chunking are inherently lossy, discarding or distorting exactly the visual evidence that users need. This book chapter discusses the emerging field of Visual Document Retrieval (VDR), which bypasses OCR entirely by embedding document page images directly through vision-language models. We trace the progression from text embeddings through layout-aware models (LayoutLM), contrastive vision-language alignment (CLIP), OCR-free document understanding (Donut), and few-shot multimodal reasoning (Flamingo). We then present a detailed analysis of three architectural approaches that define the current design space. Multi-vector late interaction (ColPali and derivatives) retains per-patch embeddings for fine-grained matching. Dense single-vector embedding (DSE family) compresses each page into a single vector, and unified dual-mode retrieval (jina-embeddings-v4) supports both from a single model. We compare these models on the different benchmarks. We identify persistent challenges, including limited sub-page grounding, multilingual degradation, and a significant gap between visual and textual reranking effectiveness. We conclude by surveying six research frontiers likely to shape the next generation of visual document retrieval.
> [文本2]
> When Visual Facts Do Not Compose: Diagnosing and Repairing Evidence Use in Vision-Language Models
> 
> Vision-language models (VLMs) can correctly recognize individual visual facts yet fail to compose them into a correct answer. To investigate this gap, we introduce SideBind, a controlled diagnostic task that preserves natural multi-object scenes while restricting question dependencies. Substantial compositional failures persist even when the required facts are independently reported correctly, and we observe a similar gap in GQA-Sub reasoning chains. More strikingly, when sufficient textual facts are provided, adding the consistent original image reduces Qwen3.5-4B accuracy by 25.3 percentage points on a SideBind diagnostic cohort; most induced errors return the non-target object's true color. From these diagnostics, we derive an evidence-path design principle: separate evidence acquisition from use, explicitly resolve the target, and constrain the evidence delivered to the answer. Object-Centric Repair is a training-free realization of this principle, testing whether changing the evidence path alleviates the diagnosed failures. It improves composition across six visual backbones on SideBind, recovers most diagnosed failures, and transfers to adapted PACO and MultihopSpatial tasks. By linking behavioral diagnosis to design and validation, our study highlights selective evidence use as a direction for reliable and diagnosable visual reasoning.
> 
> ===== P2R35C002 =====
> [文本1]
> Ask Once, Answer Many: Rethinking Shared Memory for Multi-User Agents Across Organizational Silos
> 
> Workplace agents serving multiple users at once must gather evidence from colleagues' private silos under scarce attention budgets. We argue that shared memory here is decided upstream, at acquisition time. Asking narrowly for one user discards records needed by peers. Asking broadly and forwarding raw replies leaks peer records. We propose Verified Joint Inquiry (VJI), which asks wide and delivers narrow. A joint LLM planner issues one shared query per turn for several users, pooling replies in Shared Receipt Memory (L1). A deterministic, fail-closed relational router derives each user's Task-Scoped Working Memory (L2), attaching an audited certificate of declared-demand equivalence with zero raw fallback. Across all 47 eligible development-disjoint PeopleJoin-QA organizations at one query per turn, VJI beats batch individual planning by +9.31 pp (p=0.0006). This gain replicates across runs, payload fees, and a second model family. It narrows when three queries fit per turn or budgets relax, and reverses on wide-table multi-query schemas. On identical shared receipts, verified routing cuts cataloged exposure by 75.7% over raw forwarding and nearly halves tasks with same-table peer-row exposure left by column projection. It raises adversarial safe-accuracy on cataloged (+8.85 pp) and open-semantic (+16.81 pp) audits, with zero false deliveries across 5,575 empirical and 25,007 admitted fuzzing certificates (62,500 pairs, 40.01% acceptance). Against narrower single-task acquisition, pooling more L1 cells trades higher residual open-semantic disclosure for accuracy.
> [文本2]
> IMPRINT: Rethinking Retrieval for Long-Term Conversational Agent Memory
> 
> Long-term memory systems for conversational agents differ in how they organize memory but share one retrieval primitive: dense embeddings ranked by cosine similarity. We argue that this primitive, not the memory structure, is the bottleneck, because personal recall hinges on rare user-specific identifiers whose exact identity mean pooling averages away. We reframe recall as imprint-following, where each rare token is a trace pointing back to its source session, and instantiate it in IMPRINT, whose single Token Profile Table serves as an IDF-weighted inverted index and drives an online consolidation pool, with no retrieval training, no LLM calls at indexing, and no GPU at query time. We prove that rarity-weighted exact matching keeps a separation margin independent of the retrieval-unit length, whereas the dense margin decays as $L^{-1/2}$; the same result explains why session-level sparse retrieval was dismissed by prior work. On LoCoMo (27 sessions) and LongMemEval (500 sessions), IMPRINT beats the strongest prior memory system by up to +15.8 Recall@3 and +3.9 QA-F1, outperforms dense retrieval under an identical pipeline, and produces the best answers on LoCoMo.
> 
> ===== P2R35C003 =====
> [文本1]
> Large-scale Unified Integration and Structural Archive of Solid-State Electrolyte Databases Enabled by Retrieval-Augmented Generation (RAG)
> 
> The development of solid-state electrolytes (SSEs) is increasingly driven by data-centric screening and machine-learning approaches, yet the experimental conductivity record remains difficult to reuse at scale because it is fragmented and often not machine-linkable to a specific crystal structure. Generalist databases such as the Materials Project (MP) provide curated structures and computed descriptors, but typically lack experimentally measured ionic conductivities. Conversely, specialist SSE datasets curate conductivity measurements but frequently provide only coarse or inconsistent structural descriptors (e.g. family labels, space group), leaving it ambiguous which polymorph a reported conductivity pertains to. We address this bottleneck by harmonizing three open experimental SSE conductivity datasets against MP, creating a merged corpus in which each retained conductivity measurement is linked to a unique MP identifier and annotated with a tiered, transparent confidence label. The resulting dataset comprises 3106 measurements mapped onto 303 distinct MP entries. Of these, 554 entries fall into high-confidence tiers (T1-T3), while a broader set of lower-confidence matches (T4) is retained to preserve chemical coverage. A statistical analysis shows that the structure-assigned subset is dominated by oxide and sulfide families central to contemporary SSE research, reproduces expected conductivity trends across structural families, and quantifies key limitations. Finally, we demonstrate a retrieval-augmented query interface combining semantic search with deterministic ranking to explore the conductivity landscape in a numerically grounded manner. Overall, we deliver a reusable, structure-anchored SSE conductivity dataset and a generalizable blueprint for converting experimentally reported properties into interoperable, machine-readable links to large-scale materials repositories.
> [文本2]
> Large-Scale Circulation Precursor Pathways for the Prediction of the U.S. Springtime Mesoscale Convective Systems in a Data-Driven Model
> 
> Springtime mesoscale convective systems (MCSs) bring heavy rainfall and damaging winds to the central and eastern United States, yet their timing and location remain difficult to predict several days in advance. This study examines large-scale circulation precursors of MCSs and their dynamical origins. A two-stage data-driven model forecasts atmospheric evolution from seven days of reanalysis and maps predicted fields to MCS activity corridors. The daily corridor hit rate exceeds the adopted 50% benchmark through day 4 (54.8%), the longest lead evaluated. Input masking shows that circulation history adds predictive information beyond the initial state, highlighting the potential roles of trends, phase evolution, and persistence. Clustering circulation histories for successful day-4 forecasts reveals two distinct pathways that converge on a western trough and eastern ridge (WTER) over North America. In the maintenance pathway, synoptic eddy vorticity forcing helps sustain an existing WTER pattern favorable for MCS initiation. In the propagation pathway, downstream wave energy dispersion followed by enhanced local baroclinic conversion helps establish a similar pattern several days after initialization. These pathways are linked to transitions between high- and low-frequency eddy regimes over the North Pacific. Misses and false alarms show contrasting changes in moisture convergence and local ascent near the event time. Relative to reanalysis, forecasts underestimate the intensification of quasi-geostrophic ascent in misses and its decay at false-alarm locations. These findings clarify the sources and limitations of medium-range MCS predictability and provide a transferable forecast-centered framework for studying other high-impact mesoscale phenomena.
> 
> ===== P2R35C001 =====
> [文本1]
> A Framework for Skill Gap Detection and Training Recommendation Using Large Language Models and Reasoning
> 
> In a labor market shaped by automation and digital transformation, lifelong learning is essential for employability and workforce resilience. However, two major challenges limit effective upskilling and reskilling: identifying the competencies required for evolving occupations and selecting training opportunities aligned with individual learning needs. Job advertisements, resumes, and course descriptions often contain implicit, ambiguous, or inconsistent references to skills, making competency matching difficult at scale. To address this problem, we propose a hybrid artificial intelligence framework for personalized learning recommendation in workforce development applications. The proposed method combines generative artificial intelligence with symbolic reasoning in two stages. First, large language models enrich job and training documents with concepts from the European Skills, Competences, Qualifications and Occupations classification. To improve semantic consistency and interoperability, we introduce a graph-based disambiguation method that aligns generated annotations with standardized taxonomy concepts. Second, we develop a logic-based recommendation engine that identifies pedagogically relevant training opportunities according to learners existing competencies and targeted career paths. The framework follows the search-as-learning paradigm and integrates labor-market relevance criteria into the recommendation process. The approach is evaluated on real-world datasets using a manually annotated corpus and expert assessment from human resource specialists. Results demonstrate that the proposed hybrid artificial intelligence approach improves the accuracy and relevance of competency extraction and training recommendation, supporting scalable lifelong learning and intelligent workforce transition management.
> [文本2]
> PhysAdapt: A Framework for Physiologically Adaptive Language Models
> 
> Large language models (LLMs) can communicate with remarkable sophistication, yet have limited direct access to how their communication is experienced. Advances in physiological sensing, representation learning and human preference learning offer an opportunity to make them more sensitive to individuals. The challenge is not simply to infer a user's mental state, but to learn how to respond in light of that state and the user's goals. We propose PhysAdapt, a conceptual and computational framework using learned physiological representations, or mental tokens, to inform responses and derive additional supervision from reactions. At its core are two complementary reward models: React learns from ratings to estimate feedback after exposure; Anticipate predicts the same evaluations before exposure, using explicit and React-inferred feedback. Together they support adaptive response selection and policy optimization, with the possibility of continual learning from interaction. We outline experiments to evaluate the contributions of these mechanisms. Ultimately, PhysAdapt offers a path toward a more situated form of human--AI alignment, in which language models learn to adapt not only to what users communicate in words, but also to how they experience the interaction.

---

## 顾问答复

```json
[
  {
    "pid": "P2R35C004",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别研究视觉文档检索与视觉事实组合，仅有视觉语言模型这一宽泛交集，无法形成共同承重关系。"
  },
  {
    "pid": "P2R35C002",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别关注多用户共享检索的隐私与覆盖权衡和长时对话记忆的稀有标识召回，缺少共同评价维度。"
  },
  {
    "pid": "P2R35C003",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别研究固态电解质数据库检索和中尺度对流系统预测，主题无关且无共享问题或互补关系。"
  },
  {
    "pid": "P2R35C001",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别研究技能培训推荐与生理自适应语言模型，个人化交集过宽且不存在直接对照或互补关系。"
  }
]
```
