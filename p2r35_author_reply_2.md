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
> ===== P2R35C005 =====
> [文本1]
> Internalizing Dense Recommendation Knowledge for Generative Recommendation via Progressive Transfer
> 
> Generative recommendation (GR) has emerged as a promising paradigm for end-to-end item retrieval, directly generating semantic identifiers (SIDs) of target items from user interaction histories. Recent studies have highlighted the value of dense recommendation (DR) knowledge for improving performance in GR. However, existing approaches primarily exploit DR knowledge for SID learning or auxiliary dense retrieval, leaving its potential for training the generative model itself underexplored. We propose DEGET, a progressive Dense-to-Generative Transfer framework that integrates DR knowledge of dense matching into GR's native encoder-decoder architecture. DEGET first jointly optimizes the semantic projector and encoder through full-catalog dense matching, enabling them to capture user preference knowledge from DR. The learned projector is then used to quantize items into SIDs. With the entire encoder and dense item representations frozen, which preserve user preference knowledge learned from the full catalog, DEGET trains the decoder to express this dense knowledge through SID generation, thereby grounding the shared SID embeddings in DR knowledge. These SID embeddings are subsequently combined with the frozen item representations for SID-based history encoding, and joint encoder-decoder adaptation internalizes the transferred knowledge within GR. Extensive experiments on real-world datasets demonstrate substantial improvements over strong recommendation baselines. By preserving baseline SID tokenizers and applying DEGET's progressive transfer strategy, existing GR methods also achieve consistent performance gains. Our code is available at https://github.com/yxhuang-Jade/DEGET.
> [文本2]
> Assessing Implicit Gender and Racial Biases Towards Professions in Large Language Models: An Empirical Investigation
> 
> This study introduces a novel evaluation framework, distinct from prior methods that mostly use prompts in structured scenarios, to uncover implicit gender stereotypes and name-based racial associations exhibited by large language models (LLMs) when portraying professions. Our approach leverages free-form storytelling: we prompt LLMs to generate characters across various occupations, then infer gender from protagonist names and estimate name-based racial associations using established demographic-inference procedures. Because race cannot be reliably inferred from names at the individual level, the racial categories we report are probabilistic name-demographic associations in the U.S. context. Across 11 prominent LLMs, we find a consistent overrepresentation of female protagonists in most occupations. Complementary within-family ablations on OLMo 3 and Llama 3.2 pretraining/post-training checkpoints indicate that post-training alignment is a plausible contributor to this shift, although pretraining data, prompt framing, and broader societal feedback loops may also play a role. Despite this, when ranking occupations from most female-associated to most male-associated based on the models' output, the resulting order still closely aligns with human stereotypes. In addition, we find that generated protagonist names are predominantly associated with white, non-Hispanic demographic cues across most professions, and the per-occupation ordering implied by these name-based cues correlates only weakly with U.S. labor statistics. These findings highlight the importance of mitigation measures that go beyond surface-level demographic rebalancing for both gender representation and name-based racial cues.
> 
> ===== P2R35C018 =====
> [文本1]
> Active Rule Discovery for Data Agents via Equality Queries
> 
> Data agents can generate several programs to compute a business metric, yet the programs may agree even when they all misinterpret the same rule. We ask how an agent can detect and learn from these errors when a reconciliation service keeps report totals confidential and reveals only whether they match. Our agent swaps values between records to construct pairs of tables for which every program predicts a tie. If the service reports unequal totals, the agent uses the hidden difference as a reference and learns the relative effects of swaps and single-field edits by testing which combinations cancel. Across three backbones on tasks adapted from FDABench2 and BIRD-Interact Lite, our agent improves the blind pass rate (all 96 comparisons correct) over Cubes with resampling by 0.75 to 4.40 percentage points overall and by 34.22 to 52.38 points when all five initial programs fail. For additive rules with bounded integer effects up to scale, these ratios predict ties on equal-sized tables of tested field combinations, even when a direct query is too large.
> [文本2]
> D$^2$Guide: Completion-Aware Agent-Relative Guidance for Cooperative Multi-Robot Search for Multiple Directional Transmitters
> 
> Cooperative search for directional transmitters is difficult because narrow beams and urban obstacles make received signal strength (RSS) measurements informative only in scattered regions. Transmitters continue to emit after discovery, so aggregate radio maps can draw agents back to sources they have already found. We propose D$^2$Guide, a framework that guides each agent toward likely locations of the remaining transmitters. A pretrained SymNet model estimates a shared localization belief from the team's RSS measurements. When an agent confirms a transmitter, the team suppresses predictions near the confirmation position. Each agent projects the remaining belief onto a Direction-Distance Disk (D$^2$), where angle encodes bearing and radius encodes distance. Soft weights emphasize each location for the agents closest to it. A shared reinforcement learning policy selects actions from these agent-specific observations. In urban simulations with four agents and oracle proximity confirmation, D$^2$Guide achieves 87.72% success across three training seeds, compared with 72.45% for proximal policy optimization (PPO) with the same training budget and the exact aggregate radio map. Mean episode length falls from 200.57 to 137.33 steps. In a matched comparison using one training seed, a uniformly weighted disk improves success and shortens searches relative to a resized belief map. Across three seeds, policies trained with soft weights save 12.47 steps on average over those trained with uniform weights, with no consistent gain in four-agent success. Suppression reduces revisits but can mask nearby unresolved sources.
> 
> ===== P2R35C013 =====
> [文本1]
> You Cannot Distill What You Cannot See: Fast Pre-LLM Visual Token Routing for Multimodal LLMs
> 
> Visual token pruning reduces prefill cost in multimodal large language models yet often impairs fine-grained reading. Our controlled diagnostics identify the loss of visual evidence during pruning as a major bottleneck. In output-level on-policy distillation, full-view supervision improves reading accuracy over same-view supervision but increases object hallucinations when the student's pruned input is held fixed. We introduce ForeRoute, a lightweight pre-LLM router that shifts full-view supervision upstream to visual token selection. With the backbone frozen, we train the router offline by distilling middle-layer attention from questions and reference answers, eliminating the need for online rollouts. At inference, given only the image and question, the router fuses predicted relevance with visual saliency for parallel top-K selection and local merging. Across three MLLMs at 35% retention, ForeRoute retains 96.5%-98.8% of unpruned VQA performance, outperforming other pre-LLM pruners on average and data-matched output distillation on reading tasks. On a single RTX 4090, median compression time remains below 12.9 ms on benchmark inputs, and ForeRoute achieves up to a 3.54x speedup in time to first token at 20% retention. Source code will be released.
> [文本2]
> SERAM: Self-Evolving Runtime Anomaly Detection for LLM Agents
> 
> LLM agents execute interdependent steps, allowing local errors to propagate through subsequent actions. Runtime detectors must identify such errors from the observed trajectory prefix. Changing tasks, tools, and policies can introduce new failure patterns, while feedback on detection errors arrives only later and cannot be used by a static detector. We study adaptation from delayed feedback under three deployment requirements: uninterrupted detection, validated updates, and budgeted LLM inference, which caps the fraction of steps analyzed by the LLM. We propose SERAM, a self-evolving runtime detector that keeps its LLM frozen and couples an editable behavior graph with lightweight retrieval and scoring models. The graph encodes agent behaviors, transitions, and anomaly rules; the lightweight models handle most steps and escalate uncertain cases to LLM analysis within the budget. Given delayed labels, SERAM groups errors by retrieved behavior nodes, revises their rules or adds nodes, and retrains the lightweight models to incorporate the revised knowledge. Updates are prepared asynchronously and deployed only after passing predefined validation checks on held-out feedback. We evaluate under a streaming protocol that releases labels in batches so that updates affect only subsequent predictions, on StreamAD, a new benchmark with step-level labels and measured step timings. Across the full test stream, self-evolution improves average precision (AP) by 10.25% over the frozen counterpart. Self-evolution also reduces mean detection latency by 33% relative to the frozen counterpart. Overall, SERAM improves AP by 62% over the strongest baseline and is the only evaluated LLM-based detector whose mean latency is below the agents' mean step time. Code is available at https://github.com/ChengAoShen/SERAM.
> 
> ===== P2R35C006 =====
> [文本1]
> Variance Reduction in LLM Evaluation via Unbiased Adaptive Allocation
> 
> Evaluating large language models (LLMs) involves both response stochasticity and high repeated-sampling costs, making variance reduction under a fixed budget a practical challenge. A common approach is Neyman allocation and its variants, which assign more samples to high-variance items. However, these methods rely on initial exploratory sampling to estimate per-item variances, which is often inaccurate under tight budgets; meanwhile, maintaining unbiasedness under conventional weighting schemes easily leads to uneven within-item weights. To address these issues, we propose Multi-Model Neyman Allocation (MMNA), an IRT-based three-stage Neyman allocation method. By jointly modeling items and models, MMNA improves variance estimation accuracy and introduces a dynamic weighting strategy that mitigates within-item weight imbalance while strictly preserving unbiasedness. Across multiple models and benchmarks under a tight budget of $8$ samples per item, MMNA reduces mean squared error (MSE) on average by over $10\%$ compared to the strongest baseline and by about $20\%$ compared to uniform sampling in both warm-start and cold-start settings.
> [文本2]
> Variational Bayesian Inference with Multi-Aspect Neural Guidance for Speech Dereverberation
> 
> Reverberation is a major factor that degrades speech quality, intelligibility, and downstream automatic speech recognition (ASR) performance in indoor speech communication and indoor human-machine interaction systems. For speech dereverberation, this paper proposes VING, a variational Bayesian inference (VBI) approach with multi-aspect neural guidance. Specifically, a probabilistic signal model is formulated under the convolutive transfer function (CTF) approximation, and the clean speech signal is estimated in a maximum a posteriori (MAP) manner. Unlike existing methods, such as VINP, that mainly use a neural speech prior to guide VBI, VING employs a multi-task network to provide both the neural speech prior and a neural initialization for VBI. Such initialization brings the inference process closer to the target speech from the start, reducing the difficulty of solving the probabilistic signal model, improving performance, and accelerating convergence. Particularly, a reverberation-aware CTF-length adjustment strategy is proposed to allocate computational resources according to the reverberation level, ensuring sufficient modeling capacity for highly reverberant conditions while avoiding unnecessary computational cost. Experimental results demonstrate that the proposed method achieves superior overall speech quality, intelligibility, and ASR performance, outperforming existing methods in terms of PESQ, ESTOI, and WER.

---

## 顾问答复

```json
[
  {
    "pid": "P2R35C005",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "生成式推荐与LLM职业偏见评估仅同属AI领域，无共享问题或可验证关系"
  },
  {
    "pid": "P2R35C018",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "数据代理规则发现与多机器人定向发射源搜索无共同维度，无法共同作答"
  },
  {
    "pid": "P2R35C013",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "多模态LLM视觉令牌路由与LLM代理运行时异常检测无直接对照或互补"
  },
  {
    "pid": "P2R35C006",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "LLM评估方差缩减与语音去混响方法无共同问题或可验证关系"
  }
]
```
