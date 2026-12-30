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
> ===== P2R35C015 =====
> [文本1]
> Q-Dual: Decoupled Fast-Slow Visual Reinforcement Learning for Image Quality Assessment
> 
> In recent years, blind image quality assessment (BIQA) based on multimodal large language models (MLLMs) has attracted increasing attention. However, existing MLLM-based BIQA paradigms face a trade-off between visual perception and explicit reasoning: forcing explicit reasoning before scoring can induce verbal overshadowing on natural images, whereas direct scoring lacks degradation grounding for out-of-distribution distortions. To address this problem, we propose \textbf{Q-Dual}, a decoupled fast-slow reinforcement learning framework for BIQA. Specifically, a fast pathway directly predicts a holistic quality score, while a slow pathway diagnoses the distortion type and severity, describes the visual evidence, and then gives its own score. The two pathways share the same vision-language backbone but are optimized independently, so that explicit reasoning can strengthen visual perception without interfering with intuitive scoring. Experimental results on five benchmarks show that, by fine-tuning less than 3\% of the parameters, Q-Dual achieves performance comparable to fully fine-tuned MLLM-based methods.
> [文本2]
> Drift, Computation, and Prediction: Toward an Optimization Foundation for Continual Learning
> 
> Continual learning must choose which observations to retain and how much optimization to perform as their distribution changes. We study both choices in noisy regression with a drifting coefficient and an idealized optimizer: exact ball-proximal calls, whose radius is a step size times the gradient norm. With changing feature covariance and irregular arrivals, a window of recent batches attains the minimax prediction error up to conditioning factors. For isotropic regression we prove bounds that match up to constants when the weights, call counts, and step sizes ignore the labels. The optimal error is a statistical term, set by data age and noise, plus a delay term, set by the step-size bound and the call budget. At a fixed step size, the window needed to attain it depends on whether calls may be skipped. With smaller steps the current batch alone suffices. Below an explicit threshold window further calls can raise the error. Without a step-size bound, one exact call removes the delay. This separates statistical limits from restrictions on the optimizer. Experiments with a small neural network and on rotating MNIST show the same effect of the window outside these assumptions. We count calls, not their computational cost.
> 
> ===== P2R35C020 =====
> [文本1]
> DesignX: Coding and Generation for Recommendation-Based Visual Design
> 
> Despite recent advances in AI visual generation, professional design still faces two challenges: enabling non-experts to create professional-quality designs and converting raster images into unified, editable representations of raster images, vector graphics, and text. To address these challenges, we present \textbf{DesignX}, a recommendation-based visual design agent that enables both professional design creation and raster image decomposition. For the visual design agent, we construct a large-scale template library covering diverse visual design categories and develop three specialized skills: a cataloging skill for organizing and continuously expanding the template library, a coarse-to-fine retrieval skill for efficiently identifying relevant templates, and a generation skill that adapts templates according to user requirements. We also introduce a preference memory that makes recommendations more personalized with each interaction. Beyond raster-only generation, we introduce a raster image decomposition framework consisting of a vision-language model (VLM), an RGBA-based diffusion transformer (DiT), and a text-attribute predictor. Specifically, we design a structured decomposition protocol that enables the VLM to parse visual design into six editable elements with positions and descriptions while directly generating code for simple vector primitives. The RGBA-based DiT extracts individual layers from VLM descriptions and completes occluded regions, while the text-attribute predictor jointly predicts typography attributes through a multi-head Transformer architecture. Furthermore, we introduce synthetic collage data augmentation to improve model robustness. Finally, we establish a comprehensive visual design benchmark spanning diverse categories to facilitate future research.
> [文本2]
> Universal designs: Optimal algorithms for online D-optimal design of experiments
> 
> We study the fully adversarial online D-optimal experimental design problem. In each round, the learner reallocates the experimental budget over $n$ experiments before observing the $r$-dimensional information vectors, and suffers the negative log-determinant of the resulting information matrix. The competition is against the best fixed allocation in hindsight over $T$ rounds. When $r=1$, we recover classical online portfolio selection, with sharp regret bound $O((n-1)\log T)$. In general, Minkowski's determinant inequality gives regret $O(r(n-1)\log T)$ for a tempered Gibbsian predictor generalizing Cover's Universal Portfolios. This can be substantially improved near saturation ($n-r$ small): we find an algorithm with regret $O(\min\{r,n-r\}(n-r)\log(nT))$ for $1\le r\le n$, and show tightness up to a factor subpolynomial in $\min\{r,n-r\}$. In particular, for $r=n-1$ the $(n-1)^2$ factor reduces to $1$. We also prove a matching excess risk guarantee for regularized empirical risk minimization in the i.i.d. setting, bypassing online-to-batch conversion. These improvements rely on several observations. First, in the complementary regime $n/2<r<n$, we strengthen $1/r$-mixability of the log-determinant loss to $1/(n-r)$-mixability, by replacing the posterior mean with a certain minimax predictor. Verifying complementary mixability reduces to a sharp inequality for random projectors of a given rank. Its generalization to arbitrary positive-semidefinite matrices extends the sharp lower bound on total variation distance via means and variances, proved by Nishiyama (arXiv:2212.05820, 2022); it also gives a stochastic improvement of the sharp Hadamard-product inequality due to Vybíral (Adv. Math., 2020) and Khare (Proc. Amer. Math. Soc., 2021). Improvement of $n-1$ to $n-r$ is due to a variance reduction technique, emulating the matching improvement in the i.i.d. setting.
> 
> ===== P2R35C011 =====
> [文本1]
> Injecting Flashback-Style Spatio-Temporal Signals into Self-Attention for POI Recommendation
> 
> Sequential Point-of-Interest (POI) recommendation requires modeling not only sequential dependencies but also spatial and temporal signals. Attention-based sequential recommenders such as SASRec capture long-range dependencies in parallel, but standard self-attention ignores the time gaps, periodic patterns, and geographic distances that are essential in POI recommendation. Flashback-style spatio-temporal modulation has been shown to be effective in RNN-based models, but directly transferring it to self-attention is non-trivial because the inner-product score can be negative and causal masking is required. We propose STARec, whose core module, SpatioTemporal Attention (STAttention), modulates the standard attention score with a temporal term combining periodicity and temporal decay and a spatial term modeling distance decay. STAttention applies softmax normalization and an additive causal mask, preserving parallel computation while injecting spatio-temporal signals only at the score-computation step. Experiments on Gowalla and Foursquare show that the benefit of spatio-temporal modulation is conditional rather than universal. Attention-based models occupy the top two positions on both datasets. STARec achieves the best HR\(^+\)@10 and NDCG\(^+\)@10 on Gowalla, while SASRec remains stronger on Foursquare and STARec is second. We further use a distance-aware negative sampling protocol that selects the 1,000 locations closest to the user's last location, making evaluation more spatially realistic and challenging than random sampling. Our analysis suggests that lower training loss does not guarantee better test performance and that the temporal term can be redundant or slightly harmful on sparse data, whereas the spatial term is the main contributor. These results indicate that spatio-temporal signals should be injected selectively and validated under dataset-specific conditions.
> [文本2]
> What Must Survive Compression? Observable Equivalence and Raster Repair for Exact Local Feature Replay
> 
> Can a lossy image archive retain enough evidence to rerun a feature extractor whose scoring rule is chosen after encoding? For a declared family of scorers over fixed coarse proposals with bounded local rescoring, the central object is the set of sites that could ever be selected. We prove that two images are indistinguishable for the entire family if and only if they share this possible-winner set and identical raw patches there. This observable-equivalence theorem turns a possible-optimality test into a precise archival target and a conditional counting bound. We also give a finite raster repair that writes the required observations into an ordinary image. Since quantization can promote new competitors even when original candidate patches are intact, encoder and decoder alternate between rerunning the detector and restoring the source reads of newly competitive sites; termination does not require the spurious set to shrink monotonically. On 950 held views exact replay is achieved below lossless JPEG XL at the primary operating point; coding efficiency is a separate profile-dependent question, with a sparse-residual baseline beating that primary stream while the separate PYR1 profile retains an 8.80% advantage. Downstream experiments establish repeatability of decisions and match sets, not a general accuracy or localization gain. Unrestricted future detectors can require almost every source pixel.
> 
> ===== P2R35C008 =====
> [文本1]
> Sentence Filtering for Adaptive Retrieval-Augmented Generation in Multi-Hop Question Answering
> 
> Adaptive Retrieval-Augmented Generation (RAG) systems such as Self-aware Knowledge Retrieval (SeaKR) typically retrieve passages iteratively based on the Large Language Model (LLM)'s internal uncertainty, but use the full retrieved passages as external context without filtering irrelevant content which can reduce answer generation quality. In this work, we examine how sentence-level filtering methods applied to retrieved passages affect answer generation in uncertainty-based adaptive RAG for multi-hop question answering. We compare two filtering approaches: within-passage sentence filtering (WPSF), which filters sentences within each retrieved passage independently and passes all filtered passages to the LLM, and cross-passage sentence filtering (CPSF), which selects the most relevant sentences globally across all retrieved passages and passes a single fused passage to the LLM. Preliminary results on the HotpotQA and 2WikiMultiHopQA multi-hop question answering datasets show that WPSF is significantly more effective than CPSF, yet neither differs significantly from the unfiltered baseline (SeaKR). A qualitative analysis indicates that the results depend largely on how filtering is integrated into SeaKR: the filtered text is not kept for later reasoning steps, which leads to repeated searches and early stops, and CPSF, by selecting a fixed number of sentences across all passages, can leave out the sentence needed for the answer.
> [文本2]
> Consensus-Anchored Expansion for Noise-Resilient Re-ranking
> 
> Dense retrievers bridge vocabulary gaps but suffer from semantic drift, ranking topically similar passages that are not actually relevant to the query. Sparse retrievers like BM25 are generally less prone to such false positives but miss paraphrases. We observe that these failure modes are complementary, with relevant passages concentrated in regions where both retrievers score highly, while single-retriever confidence proves unreliable. Building on this insight, we propose AgreRank, a re-ranking method that leverages sparse-dense consensus for query expansion. AgreRank identifies anchor documents where both retrievers agree, expands the query through these verified anchors, and applies geometric gating to suppress drift from the original intent. On TREC Deep Learning 2021 and 2022, AgreRank improves over Dense+CE by 3.4-5.7% and over RRF+CE by 3.7-5.6% with the same retrieval and reranking models, achieving nDCG@10 of 0.706 and 0.627 with a lightweight 33M-parameter cross-encoder. These gains require no additional parameters or training, demonstrating that more effective use of retrieval signals offers a practical alternative to model scaling. This extended version adds a statistical analysis of sparse and dense agreement. We express consensus seeding as a joint upper-tail event of the empirical copula of the two retrievers and show that its enrichment for relevance factors into two likelihood ratios and a ratio of class-conditional dependences. We prove that selecting the candidate pool with one retriever attenuates the evidence that retriever carries within the pool, which accounts for the weaker enrichment observed on TREC than on a diagnostic corpus. We also bound the enrichment under the non-random missingness of TREC relevance judgments, and we relate the expansion and fusion steps to contaminated-mean estimation, von Mises-Fisher shrinkage and forecast combination.

---

## 顾问答复

```json
[
  {"pid":"P2R35C015","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"两篇分别研究视觉质量评估与持续学习优化，没有共享问题或可对照的实质维度"},
  {"pid":"P2R35C020","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"两篇仅“设计”词面重合，分别研究视觉设计与在线实验设计，无真实关联"},
  {"pid":"P2R35C011","usable":false,"query":"","answer":"","quote1":"","quote2":"","note":"两篇分别研究POI序列推荐与有损图像特征重放，无共同问题或对照维度"},
  {"pid":"P2R35C008","usable":true,"query":"WPSF相对未过滤SeaKR与AgreRank相对Dense+CE的性能变化有何差异？","answer":"在HotpotQA与2WikiMultiHopQA上，WPSF相对未过滤SeaKR未产生显著差异；AgreRank在TREC Deep Learning 2021和2022上相对Dense+CE提升3.4-5.7%。","quote1":"yet neither differs significantly from the unfiltered baseline (SeaKR)","quote2":"AgreRank improves over Dense+CE by 3.4-5.7%","note":""}
]
```
