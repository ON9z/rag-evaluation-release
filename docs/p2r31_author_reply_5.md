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
> ===== P2R31C017 =====
> [文本1]
> Scale-aware Identifiers for Generative Recommendation
> 
> Generative recommendation predicts the next item by autoregressively generating its semantic identifier (SID), making SID construction critical to recommendation performance. Existing hierarchical SID methods commonly use residual quantization (RQ), where each level selects a codeword and directly subtracts it from the residual. This update ignores the projection magnitude along the selected codeword and can produce non-orthogonal, non-minimum-norm residuals, leading to redundant decomposition across levels. Therefore, we propose Scale-aware Residual Quantization (SRQ), which computes projection magnitudes and subtracts the selected codeword with its corresponding scale, yielding an orthogonal, minimum-norm residual. To use the continuous magnitudes for autoregressive generation, we discretize them into quantile-based magnitude tokens. Together with codeword tokens, they form Scale-aware Identifiers for Generative Recommendation (SIGER). Moreover, SIGER can be integrated into two-stage training, unified tokenizer-recommender training, and LLM-based post-training. Analysis shows that SIGER improves residual orthogonality and codebook utilization, reducing SID collision from $5.26\%$ to $2.99\%$ with codeword tokens alone and to $0.04\%$ with $128$ magnitude bins. These identifier-level improvements translate into stronger recommendation performance: SIGER improves two-stage baselines by up to $9.6\%$ Recall@5 and $9.9\%$ NDCG@5, improves over unified baselines by up to $2.4\%$ NDCG@5 on Beauty and $8.0\%$ Recall@10 on Pet, and achieves the best performance on Office in the LLM-based setting. Further ablations on 2-level and code-only variants show that SIGER encodes semantic information more compactly and demonstrate the effectiveness of scale-aware decomposition.
> [文本2]
> GeoAct: Queryable Geometric Representations for Autonomous Driving
> 
> Driving stacks need scene geometry that is metric at inference time and that downstream modules can read without re-running a reconstruction. We present GeoAct, a calibration-aware encoder that turns multi-camera image histories into one shared geometric memory. The memory is read in two ways: densely, by a DPT-style head predicting per-pixel metric depth and point maps, and sparsely, by a point query asking where the surface seen at a pixel and time lies at a requested time. The encoder has about 100M parameters and is trained from projected LiDAR and monocular pseudo-labels, without distilling a large 3D model. On the NAVSIM/OpenScene test split it reaches 0.1093 AbsRel with no test-time scale alignment, more accurate than GeoX even with a per-scene oracle scale. Behind a frozen encoder, a trained adapter and DrivoR-based planner reach 91.78 PDMS, above a frozen GeoX memory under the same planner budget (90.83). Controlled continuations from one checkpoint reveal a trade-off: dropping dense supervision improves observed-motion prediction and degrades current-frame geometry. Under our frozen-transfer protocol, these two variants show no detectable planning difference.
> 
> ===== P2R31C015 =====
> [文本1]
> SPECTRA: Structured Pointer Evidence Compilation over Trajectories for Long-Horizon Agentic Memory
> 
> Long-horizon agents accumulate massive state-action trajectories, yet flat retrieval severs state structure and transition causality while coding agents incur high latency. Meanwhile, rewriting logs into prose via a compact controller introduces structural omission and false premise refutation. We therefore propose SPECTRA, a long-horizon agentic memory framework that reformulates memory retrieval from lossy prose summarization into structured pointer evidence compilation. SPECTRA pairs an offline three-layer structural and state-diff store with a budget-conditioned navigator aligned via leakage-free multi-teacher consensus and prefix-aligned step preference optimization, compiling verbatim trajectory spans online under a completeness-constrained premise gate. Experiments across three long-horizon agentic memory benchmarks demonstrate that SPECTRA consistently surpasses retrieval, abstractive, graph, and summary-controller memories while cutting matched-stack query latency by over 5 times.
> [文本2]
> Stability of human review allocation under shared Wasserstein uncertainty
> 
> In classification workflows that combine artificial intelligence (AI) with human review, a team must allocate a fixed number of reviews using benefit estimates drawn from selectively recorded judgments. How far can the underlying error distributions change before a different review list becomes preferable? For finite outcome spaces and matroid-base constraints, we derive the largest shared Wasserstein radius at which a nominal list remains optimal for every admissible distribution. This radius is the least transportation cost of bringing two exchangeable cases to equal benefit. We characterize when costs extrapolated from small benefit changes give the exact threshold. Once the cheapest probability transfers are exhausted, a different case can be the first to challenge the nominal choice. The exchange structure also limits a regret relaxation to two fractional benchmark choices at any vertex. For uniformly bounded benefit ranges, the resulting additive error bound is independent of batch size. We use the bound in a compact allocation model and calibrate the radius from selective responses with known observation probabilities. In a single-quota study, the compact model solves the relaxed objective to tolerance within 60 seconds on 120 of 200 instances, compared with 60 for scenario generation. Across 450 settings from three recorded-response tasks, the nominal list has positive worst-case regret at every tested radius. The compact model retains that list in 428 settings, illustrating the distinction between losing an optimality guarantee and benefiting from reallocation.
> 
> ===== P2R31C013 =====
> [文本1]
> GridOPA: A Large Language Model Agent for Cyber-Physical Power System Operations
> 
> The rising penetration of converter-interfaced renewables and deepening cyber-physical coupling make power system operations increasingly complex and costly. Recent advances in large language models (LLMs) offer promising opportunities to automate these operational workflows. However, existing LLM tools mainly act as passive generators or translators of static and predefined models, rather than enabling LLMs to actively and autonomously operate power grids. In this paper, we develop PyCPSim, an open-source cyber-physical power system simulation platform that couples continuous electromagnetic-transient dynamics with a three-layer asynchronous information layer for multirate co-simulation. Building on PyCPSim, we propose GridOPA, an LLM agent for autonomous cyber-physical power system operations. Given an engineer's objectives, constraints, and permitted actions, GridOPA constructs or selects a study case, autonomously explores candidate electrical and control modifications in simulation, and verifies whether power-flow, modal-damping, and time-domain stability requirements are satisfied. Benchmarks against MATLAB/Simulink confirm the physical-layer accuracy of PyCPSim, while a hybrid islanded case verifies its closed-loop station secondary control. On a 21-task benchmark across five LLM kernels, GridOPA with Qwen3.8-27B passes 60 of 63 trials over three rounds, compared with 47 for Claude Code under the same model and tools, while cutting per-round LLM calls and input tokens by over 98%. Ablation studies further confirm the effectiveness of its core mechanisms.
> [文本2]
> A-GRC: Active Geometric Risk Control for GUI Agent Grounding
> 
> Multimodal intelligence is shifting from passive perception toward autonomous control of live software interfaces, where graphical user interface (GUI) grounding serves as a safety-critical execution layer. However, frozen Vision-Language Models (VLMs) remain prone to silent localization failures on dense interfaces, while existing training-free scaling methods prioritize acquiring magnified views without verifying local visual evidence. We propose Active Geometric Risk Control (A-GRC), a training-free, calibration-free black-box framework for trustworthy, budget-aware GUI grounding. A-GRC turns complementary spatial-equivariance cropping and counterfactual local erasure into active visual evidence verification probes that expose erroneous priors as measurable geometric violations, aggregated via a non-compensatory Noisy-OR risk score to drive a single-parameter global Lagrangian controller. Across 3,388 ScreenSpot-Pro and MMBench-GUI L2-Advanced instances with Qwen3.5-9B, A-GRC raises ScreenSpot-Pro accuracy by 9.55 pp over Direct, achieves 71.81% pooled accuracy versus 71.55% for BAMI, and cuts visual-token usage by 42.4% and 45.4% on the two benchmarks. Zero-tuning transfer to DeepSeek-V4.1-Flash further improves ScreenSpot-Pro accuracy by 23.66 pp with comparable accuracy to BAMI (57.75% vs. 58.25%, p = 0.580) using 42.3% fewer visual API calls, confirming robust cross-backbone evidence verification.
> 
> ===== P2R31C002 =====
> [文本1]
> Which Object Comes First? How Vision-Language Models Follow Action Order in Robot Instructions
> 
> When an instruction puts two actions in order, vision-language models (VLMs) often mark the wrong object in a photograph. For 73 photographs we write 584 instructions such as "Select the middle bear before selecting the right bear" and ask which object to select first and which second. Five VLMs with 2B to 32B parameters get both objects right for only 13.77% of the instructions on average, and the 32B model for only 23.97%. For both questions they tend to mark the object that follows "select". Existing work tests the order of actions with text alone or assigns reading and acting to different components, so it does not show why a single VLM fails. We find that misreading explains only part of the failure. Even for instructions that the models read correctly from text alone, they get both objects right for only 21.46% when the photograph is added. We therefore let the same model first copy the description of the object and then look for it. Without further training, this raises the share with both objects correct from 13.77% to 48.73%, and every model improves. Reading first also helps in cluttered robot-arm scenes, where accuracy rises from 7.83% to 15.41%.
> [文本2]
> The Same Action in Every Country: Measuring Cultural Etiquette in Language Model Planners for Humanoid Robots
> 
> Language models increasingly plan the actions of robots, including humanoids that work in homes. There, the polite action depends on the country: a gift is usually opened in front of the giver in Germany and put aside in China. We test whether the country changes the action that a model selects for a robot. We collect 142 documented country-norm pairs in five families of etiquette and evaluate seven open-weight models with 7 to 8 billion parameters. We introduce country sensitivity, which measures how well a model's preference ranks countries with a documented norm above other countries (0.5 is chance). It is 0.69 on average when models are asked about a custom, but 0.41 when they select the next action. In 92% of the scenes, a model selects the same action for all 75 countries. Naming the country first in the prompt raises country sensitivity from 0.46 to 0.56 for the one wording tested, but the action still rarely changes. Stating the norm in the prompt raises the share of norm-consistent actions from 54.4% to 92.1%. Evaluations of robot planners should therefore vary the country and report whether the action changes.

---

## 顾问答复

```json
[
  {
    "pid": "P2R31C017",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别涉及推荐标识符量化与自动驾驶几何表征，仅有宽泛表征主题，缺乏共同评价问题或可验证关系"
  },
  {
    "pid": "P2R31C015",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇分别研究智能体长时记忆检索与人机复核分配，研究对象和评价维度均无交集"
  },
  {
    "pid": "P2R31C013",
    "usable": true,
    "query": "GridOPA与A-GRC各自要核验的关键问题有什么不同？",
    "answer": "GridOPA在探索候选电气与控制修改后，核验潮流、模态阻尼和时域稳定等电力系统运行要求是否满足；A-GRC则通过主动视觉证据探针暴露错误先验，并将其转化为可测量的几何违背，以识别冻结视觉语言模型的静默定位失效。两者分别针对运行稳定约束和视觉定位证据可靠性。",
    "quote1": "verifies whether power-flow, modal-damping, and time-domain stability requirements",
    "quote2": "expose erroneous priors as measurable geometric violations",
    "note": ""
  },
  {
    "pid": "P2R31C002",
    "usable": true,
    "query": "视觉语言模型处理机器人顺序取物指令与语言模型规划需区分国家的人形机器人礼仪动作时，各自会呈现怎样的选择倾向？",
    "answer": "视觉语言模型在含先后顺序的机器人取物指令中倾向标记紧随“select”的对象，而不是按指令顺序稳定区分两个目标；语言模型在人形机器人礼仪规划中则有92%的场景对全部75个国家选择同一动作，表现出忽视国家差异的默认倾向。",
    "quote1": "they tend to mark the object that follows \"select\"",
    "quote2": "In 92% of the scenes, a model selects the same action for all 75 countries",
    "note": ""
  }
]
```
