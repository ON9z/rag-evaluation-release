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
> ===== P2R28C002 =====
> [文本1]
> Learning to Drive from the Future, Planning Trajectories in One Forward Pass
> 
> World-action models (WAMs) enrich autonomous-driving policies with future-state supervision, yet it remains unclear which future representations best support action learning and whether their benefits require future rollout or iterative action generation. We introduce JEWAM, a Joint-Embedding World-Action Model for joint future-state and action learning, and use this framework to evaluate different visual representations. Comparisons of features from ViT, MAE, CroCo v2, DINOv3, and V-JEPA under a shared interface show that representation choice substantially affects planning. V-JEPA's predictive video features achieve the strongest planning results among the evaluated representations, motivating their adoption in the final model. We further show that future-state supervision improves action learning while its benefits are retained with single-pass, action-only inference. Direct full-horizon prediction outperforms the tested iterative variants at lower inference cost, supporting effective world-action learning without future rollout or iterative denoising at deployment. Using only front-view camera observations, JEWAM achieves 90.98 EPDMS on NAVSIM v2 NavTest and 39.8 on NavHard.
> [文本2]
> Trading Off Autonomy and Learning with Adaptive LLM Cascades
> 
> We present an adaptive system where two models, a large teacher and a small student, form a cascade in an online deployment scenario. As the queries stream in, a router decides whether the teacher model is needed for each query. We continually update the router and distill from the stronger, larger model to the smaller student, whenever the larger model is queried. This creates a non-stationary system, with both the router and the student constantly adapting. The process trades off the overall performance of the system and the autonomy of the small model, which reflects the privacy of the computation. We treat routing as a contextual bandit problem, and experiment with several non-stationary data stream distributions. Experiments demonstrate the effectiveness of our method, and show that competing incentives can be balanced to significantly advance the Pareto efficiency of LLM serving, even without access to the teacher's logits (i.e., with API models).
> 
> ===== P2R28C018 =====
> [文本1]
> SolidGeoGen: Advancing Multimodal Solid-Geometry and Spatial Reasoning through Verifiable Symbolic Generation
> 
> Solid geometry requires multimodal large language models (MLLMs) to jointly interpret 3D structures and perform mathematical and spatial reasoning, yet high-quality data with aligned diagrams and verifiable solutions remains scarce. Existing data-generation methods focus primarily on plane geometry, while solid-geometry problem generation remains limited in both diversity and reliability. We present SolidGeoGen, a symbolic framework for generating diverse solid-geometry problems with aligned diagrams, formal representations, and verifiable reasoning traces. This design ensures high-quality, internally consistent data for both training and evaluation. Building on SolidGeoGen, we construct S$^2$Bench, a Solid-Spatial Benchmark comprising 2,000 problems across ten solid-geometry and spatial-reasoning tasks. We further build S$^2$Train, a training corpus containing 10,000 examples. Leveraging S$^2$Train, we propose VISTA, a Visual-structure-Informed and Symbolic-Trace-Assisted training framework. Extensive evaluation highlights the difficulty of S$^2$Bench: all evaluated open-source MLLMs achieve below 30% average accuracy, while even the strongest proprietary model reaches only 67.2%. VISTA substantially improves accuracy on S$^2$Bench at both 9B and 27B scales, while achieving consistent gains on external benchmarks for multimodal math reasoning and spatial intelligence. These results demonstrate that symbolic generation can provide scalable and reliable supervision for advancing complex multimodal reasoning in MLLMs.
> [文本2]
> AcceleGrad#: Adaptive Geometry-Aware Acceleration
> 
> Modern neural-network optimizers occupy a three-way design space: online adaptivity, architecture-aware geometry, and acceleration. We introduce AcceleGrad#, an accelerated linear-coupling template that couples an adaptive anchor with a norm-induced sharp, mirror, or linear-minimization geometry branch. The scalar-anchor specialization recovers the accelerated $O(1/K^2)$ rate for smooth convex objectives, while the diagonal-AdaGrad clipped-LMO training variant admits local $μ$-Kurdyka-Lojasiewicz certificates: a generic conservative $O(K^{-1/4})$ rate and, in a SCION cross-entropy regime, a $O(K^{-1/3})$ last-iterate rate to a self-bounded mini-batch noise level. On image classification and language modeling, the training variant improves over Euclidean AcceleGrad and remains competitive with recent non-Euclidean optimizers. Using stochastic gradients directly in spectral oracles also reduces polar-computation time and optimizer overhead in practice.
> 
> ===== P2R28C012 =====
> [文本1]
> Measure the Cheap Classifier First: When Does a Mesh of Small Language Models Pay Off?
> 
> When is it worth passing a request from a cheap classifier to a larger language model? We study this in SLMesh, where a TF-IDF classifier answers when confident and a prompted, untuned 7B or 8B model answers otherwise. The tasks are banking intents, weakness classes for vulnerability reports (CVEs) and licence categories. With thousands of labels the classifier was enough. In a pre-specified evaluation the mesh failed to beat it in all three tasks (reward gain +0.0010, -0.0002 and 0); as the classifier was also the cheapest node, no mesh that ever escalated could meet our bar. An oracle choice of node would have helped, but the larger model repaired only 32% to 44% of the classifier's errors. A learned gate and a richer prompt, tried later on 800 development CVEs, did not change this. With 300 labels, a larger model did help accuracy. In an exploratory follow-up, a cheap encoder shortlists five labels and the 7B chooses: banking accuracy rose from 0.746 to 0.788, at the 7B's cost on every item. Plain retrieval did as well there (0.790), while on new CVEs a TF-IDF shortlist was best (0.622 against 0.579 and 0.533). Guarded retraining failed its test: most guard rows had trained the live model, and a post-hoc rerun with held-out rows still shipped two harmful versions. Added text forced 4.4% and 0.8% of requests to the strong node. We turn these results into checks to run before building a mesh, starting with a cheap classifier and plain retrieval.
> [文本2]
> Does Reasoning Improve Multilingual Factual Accuracy in LLMs? Evidence from Indic Languages
> 
> Large language models (LLMs) are often less accurate on factual questions outside English. We examine whether inference-time reasoning narrows this gap using IndicQuest-v2, a parallel benchmark of 3,471 questions in English and 19 Indic languages. We evaluate 18 models spanning open-weight and closed-source systems. Among closed-source models, Gemini 3.8 Flash achieves the highest Indic accuracy (85.0%), followed by GPT-6 Luna (77.7%); among open-weight models, NemoChonk Flash leads (75.9%), followed by Kimi K3 (75.4%). We rank languages by non-reasoning accuracy and identify three relative score tiers. In within-model comparisons, reasoning increases mean Indic accuracy by 15.7 percentage points, versus 6.4 points in English, and reduces the mean English-Indic gap from 18.7 to 9.4 points. Gains are largest in the lowest-scoring language tier. These results suggest that reasoning can improve multilingual factual accuracy disproportionately, while potentially creating an inference-compute tax for achieving comparable accuracy outside English.
> 
> ===== P2R28C011 =====
> [文本1]
> Aligning LLMs with Human Response Distributions via Energy Score Post-Training
> 
> Large language models (LLMs) are increasingly used as synthetic stand-ins for human populations in market research, survey simulation, and social experiments. However, these LLM-based digital twins cannot reproduce the variation seen in human responses when the same prompt is repeated; instead their responses are concentrated on a few answers. We propose Energy Score POst-Training (ESPOT) to fine-tune LLMs to match the distribution of human responses to open-ended questions. The energy score balances the fidelity to human responses with diversity of responses so that LLM responses don't collapse into a narrow range. Moreover, the energy score uses only human reviews and LLM-generated samples and requires neither density estimation nor a separately trained reward model. By aligning subsets of responses (e.g. rating vs review) separately, ESPOT allows plentiful incomplete records to be used together with scarce complete responses to fine-tune the LLM response. To demonstrate its effectiveness, we test ESPOT on the Goodreads book reviews dataset. Relative to supervised fine-tuning, ESPOT reduces the energy score between the distributions of LLM and human reviews by 11.2\% when training and evaluation use the same text encoder and by 7.7--8.4\% when they use different encoders. Additionally, when ratings are abundant but written reviews are scarce, using supervised fine-tuning alone on both the incomplete and complete data sets can push the LLM review distribution further from human review distribution, whereas ESPOT continues to improve alignment. ESPOT also reduces discrepancies in review length and sentiment by 5.1\% and 6.5\%, respectively, even though neither of these metrics are directly targeted while training. These results show that ESPOT training improves the faithfulness of a LLM digital twin to human responses.
> [文本2]
> Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment
> 
> Diffusion Large Language Models (dLLMs) have emerged as a promising non-autoregressive paradigm for text generation, offering parallel decoding and bidirectional context modeling. However, aligning dLLMs with reinforcement learning (RL) remains a significant challenge, as the marginal likelihood of sequences in masked diffusion is typically intractable, rendering standard policy gradient methods unstable or computationally prohibitive. In this work, we propose Diffusion-Gibbs Alignment (DGA), a novel variational framework that reformulates RL for dLLMs as a distribution matching problem. DGA bypasses the explicit computation of sequence log-probabilities by leveraging a learned energy function to model the relative quality of samples. The optimization is decoupled into two stages: (1) contrastive energy ranking to capture global reward structures, and (2) weighted diffusion alignment to update the policy using energy-informed weights. Empirically, DGA achieves the highest empty-cell accuracy on Sudoku and the best Pass@1 among the evaluated dLLM RL methods on Countdown, GSM8K, MATH500 (256 tokens) and MBPP. DGA also achieves shorter wall-clock training time than Diffu-GRPO and d-TreeRPO under the evaluated hardware configurations while using direct sampling at inference. DGA offers a novel variational perspective for dLLM alignment. Our code is available at https://github.com/waltstephen/DGA

---

## 顾问答复

```json
[
  {
    "pid": "P2R28C002",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别涉及驾驶世界动作模型与LLM自适应级联，只有宽泛AI主题重合，无可验证共同维度。"
  },
  {
    "pid": "P2R28C018",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇构建立体几何多模态数据与基准，另一篇提出几何感知优化器，仅共享“几何”字面主题。"
  },
  {
    "pid": "P2R28C012",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇考察廉价分类器与大模型分流是否划算，另一篇考察推理对多语言事实准确率的影响，无直接关系。"
  },
  {
    "pid": "P2R28C011",
    "usable": true,
    "query": "ESPOT与DGA在训练优化策略上有何主要差异？",
    "answer": "ESPOT用能量分数在训练中平衡对人类回答的保真度与回答多样性，且只需人类评论和LLM生成样本，不需密度估计或独立奖励模型；DGA则用学习到的能量函数绕过序列对数概率计算，并把优化拆成对比性能量排序和加权扩散对齐两个阶段。",
    "quote1": "The energy score balances the fidelity to human responses with diversity of responses",
    "quote2": "DGA bypasses the explicit computation of sequence log-probabilities",
    "note": ""
  }
]
```
