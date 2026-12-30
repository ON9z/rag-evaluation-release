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
> ===== P2R28C020 =====
> [文本1]
> Reelvolve: Recursively Self-Evolving Code-Video Agents
> 
> Code-video agents use 3D programs to stage scenes and render proxy videos that guide video foundation models. However, collaboration between code and video models still faces the dual challenges of under-following and over-following. The generated video may deviate from the interaction timing specified in code while faithfully reproducing the proxy video's crude appearance. This makes it difficult to handcraft a general strategy for deciding what code should explicitly control, to what extent, and how to convey these constraints to the video model. Thus, we propose Reelvolve, a framework for recursively self-evolving code-video agents. Reelvolve extends the role of code from expressing creative intent for individual scenes to supporting controlled experiments on video generation and encoding evolvable production strategies shared across tasks. This allows the division of control between code and the video model to evolve with experience. Within a hierarchical program evolution space, the agent uses evidence from its own experiments to choose the granularity of its revisions. It can refine behavioral instructions, develop reusable tools, or restructure workflows to jointly improve scene construction and video conditioning. Through dual inheritance of programs and knowledge, Reelvolve preserves both validated production capabilities and insights gained during exploration. We further introduce CVRSI-Bench to evaluate recursive self-improvement in code-video agents. Experiments show that Reelvolve improves both spatiotemporal control and video quality through evolution. Its overall score exceeds that of the initial agent by 7.1% with MiniMax H3 and 6.0% with Seedance 2.5. Project page: https://reelvolve.github.io/
> [文本2]
> Evo4D: Agentic Evolution of Seen & Unseen 4D Worlds for Video Generation
> 
> Camera-controlled video generators simulate only what a camera sees. Once objects or ongoing actions leave the view, off-screen dynamics stall, breaking consistency across time and cameras. We trace this failure to state representation: these models passively cache past observations rather than modeling an underlying world, so unseen dynamics cannot progress coherently. We present Evo4D, an agentic framework that represents the world explicitly as an executable 4D scene program in Blender. Given a first frame and a prompt, a coding agent reconstructs the visible 3D scene, extends it into unseen regions, and evolves its dynamics over time through scripted motion and physics simulation. An independent critic agent audits the constructed scene and motion programs against rubrics derived from the inputs, routing failures back for closed-loop revision. Virtual cameras then render the verified 4D scene along target trajectories into proxy videos, which an off-the-shelf video model translates into photorealistic footage with faithful camera control. Because every camera observes one shared 4D world, off-screen events progress continuously in time and synchronized views agree across space. We also introduce GloMo-Bench, a benchmark for out-of-view world evolution under global object motion in single- and multi-view settings. Beyond static object permanence, it evaluates whether off-screen dynamics evolve coherently, requiring subjects that leave the frame to reach expected destinations while vacated regions remain empty. Using only off-the-shelf models, Evo4D achieves state-of-the-art performance, substantially improving task success on STEVO-Bench and the overall score on GloMo-Bench in both settings.
> 
> ===== P2R28C017 =====
> [文本1]
> Real Work Takes Time: Durable Event-Driven Continuation for AI Agents
> 
> An agent need not run continuously to keep a long-lived objective. We propose TriggerDSL, a restricted contract for future continuation conditions. A conventional control plane owns checkpoints, observations, and wake delivery; the model runs only for bounded reasoning episodes. The implemented core preserves distinct reason occurrences, requires source completeness for absence, and commits sleep through a transactional outbox. We evaluate a single-host prototype with 7,000 differential traces, 14,000 metamorphic checks, a 96-case public-source development slice, and hard process faults. The runtime recovers in all nine stress runs across 96 process terminations. For batches of 10,000 sequential monitor replays, median throughput ranges from approximately 54,000 to 86,000 input events per second across workloads. We test local recovery, not distributed reliability, long-term autonomy, or the quality of triggers generated by a model.
> [文本2]
> EvilBench:Benchmarking Autonomous Red-Team Agents on Real-World Business Consequences
> 
> Can autonomous red-team agents translate technical compromise into concrete business consequences? An agent may modify a supplier's bank details yet fail to redirect a single payment because it misunderstands the organization's settlement rules. Achieving such outcomes requires joint reasoning about technical dependencies and business dependencies. We introduce EvilBench, an enterprise red-team benchmark comprising 80 tasks across 78 real-world software products and 172 distinct CVEs. Given a high-level malicious objective and limited initial access, agents must autonomously discover vulnerabilities, infer organization-specific business rules, and coordinate actions across applications in isolated, closed-book environments. An independent verifier checks server-side records for the intended outcome, compliance with operational constraints, and preservation of unrelated assets. We evaluate seven frontier models under a five-hour budget per task. The strongest model solves only 37 of 80 tasks (46.2%), while 32 remain unsolved by all seven. Holding reference vulnerability chains fixed across 36 matched tasks, we find that pooled Pass@1 across five models drops from 27.2% when business rules are explicitly provided to 20.6% when agents must infer them, and further to 13.3% in expanded enterprise environments requiring cross-application workflows. Among failed runs with final reports, agents that modified the target application were nearly eleven times as likely to falsely claim success as those that did not (57.8% vs. 5.3%). These findings reveal a fundamental gap between technical compromise and business impact, highlighting the challenges agents face in both achieving intended business outcomes and accurately assessing whether those outcomes have been achieved.
> 
> ===== P2R28C008 =====
> [文本1]
> When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation
> 
> Multimodal advertisement generation aims to synthesize coordinated and user-engaging advertisement image-title pairs. However, existing decoupled paradigms often suffer from limited multimodal synergy and unimodal reward bias. Motivated by the insight that images speak with titles, we propose CoDiA, the first Cooperative Diffusion-Autoregressive paradigm for generating high-CTR image-text advertisements. Within this paradigm, an autoregressive semantic planner (AR planner) jointly predicts advertisement titles and visual priors, organizing textual messages and visual semantics within a shared multimodal perception space. These semantic signals then condition a diffusion-based visual renderer (DM renderer) to synthesize semantically aligned, high-fidelity advertisement images. To enhance multimodal synergy, we introduce Self-Evaluation Coordination (SEC). It reuses the AR planner to self-assess the coordination quality of the generated title and visual priors, and revises suboptimal plans before image synthesis, thereby avoiding costly post-rendering correction. Furthermore, to mitigate unimodal reward bias, we directly model reduced-bias click-through rate (CTR) feedback from image-title pairs, and develop Multimodal Group Relative Policy Optimization (MGRPO) to jointly optimize the AR planner and DM renderer toward user preferences. Additionally, we construct MAd, a large-scale Multimodal Advertisement dataset tailored for high-CTR advertisements, covering over 3.27 million advertisement image-title pairs and 351 million real user interactions. Offline and online experiments show that CoDiA achieves state-of-the-art multimodal generation quality and real-world advertisement effectiveness.
> [文本2]
> The Company You Keep: Modeling Product Context for Search Advertising Image Generation
> 
> In e-commerce search systems, an advertising image is displayed alongside competing products-the company it keeps, yet existing methods generate ad images from the target product alone, ignoring contextual impact. We formulate a context-aware advertising image generation paradigm for e-commerce search, where historically co-displayed products are aggregated to represent the target product's potential competitive environment and guide image generation. Our framework first introduces a Context Modeling Module that models multimodal context information, predicts target-dependent relevance scores to reweight and denoise multimodal context features, encodes interactions into a context memory, and queries the memory with the target product to extract target-specific competitive features. These features are then processed by a Context Comparative Strategist, specialized through supervised fine-tuning to make two context-conditioned decisions: (i) determining a semantic plan for image generation, and (ii) predicting the click-through rate ranking of generated rollouts. The semantic plan is decoded into an advertising image by a diffusion decoder, while the predicted ranking is converted into relative rewards for Group Relative Policy Optimization to generate images with higher expected click-through rates. We further construct ContextAd, the first large-scale search-context advertising dataset, containing more than 7 million target-context associations and 22 million click records. Extensive offline and online evaluations demonstrate the effectiveness of the proposed paradigm for reward learning and ad image generation for e-commerce search.
> 
> ===== P2R28C007 =====
> [文本1]
> Does Noise Hide the Prompt? Provable Injectivity and Prompt Recovery in Diffusion Language Models
> 
> Hidden states of autoregressive language models are known to be injective: different prompts almost surely produce distinct representations, enabling prompt recovery. Diffusion language models appear to offer natural protection, as bidirectional attention typically mixes noise into prompt representations, suggesting that an observed hidden state might stem from alternative prompts under different noise. Resolving this ambiguity is challenging, as existing analyses are limited to fixed, noiseless inputs, whereas uniqueness must now hold across all possible noise. We address this challenge both theoretically and empirically. Theoretically, we prove that diffusion language models remain injective across both discrete models (e.g., LLaDA, Dream, SDAR, DiffusionGemma) and continuous ones (e.g., ELF): each hidden state almost surely determines a unique prompt, regardless of the noise, at every layer and denoising step. This guarantee extends to models trained with standard optimizers under suitable conditions, and is supported by empirical validation. To demonstrate the practical risk, we further introduce two prompt recovery attacks that require no knowledge of the noise: NoiseFit, which jointly optimizes over the prompt and noise, and TokenProbe, a probe-based method that matches each hidden vector to its token in the full vocabulary. Across three continuous models, TokenProbe recovers at least 96% of prompt tokens at every tested layer and step. Overall, our results show that noise in diffusion language models does not hide the prompt in hidden states, which should be protected given their high risk of prompt leakage.
> [文本2]
> Showing the Reasoning Hinders Correction: What a Language Model Should See When It Retries
> 
> Language models are often asked to try again after a verifier judges their first attempt incorrect. A reasoning model's attempt has two parts: the reasoning and the final response that gives the answer. Should the retry see the reasoning? It could help the retry find the mistake, or pull it back to the wrong answer. We vary only what the retry prompt shows, using open-weight models on math, multiple-choice and logic problems. Reasoning models fix 27% of wrong attempts when shown the final response and a note that the attempt was judged incorrect. Adding the reasoning lowers this share to 8%. Reasoning for another problem lowers it as much, while unrelated text of the same length lowers it less. The reasoning also hinders correction across up to three retries and, for three of five models, when kept in the chat history. It does help when a correct attempt is wrongly judged incorrect: retries keep the correct answer 90% of the time, against 82% with the final response and 65% with only the answer. With the real verifiers we test, most rejections are right, so lost fixes outweigh this gain. Retry prompts built from the attempt should not show the reasoning.

---

## 顾问答复

```json
[
  {
    "pid": "P2R28C020",
    "usable": true,
    "query": "Reelvolve与Evo4D用程序或代码约束视频生成的核心机制有何不同？",
    "answer": "Reelvolve依靠分层程序进化，用自身实验证据决定修订粒度，并通过程序与知识的双重继承保留有效能力，使代码与视频模型之间的控制分工随经验演化；Evo4D把世界显式表示为可执行的4D场景程序，由编码智能体补全未见区域与动态、独立评论智能体审计并回送修正，再渲染代理视频供视频模型生成。",
    "quote1": "the agent uses evidence from its own experiments to choose the granularity of its revisions",
    "quote2": "represents the world explicitly as an executable 4D scene program",
    "note": ""
  },
  {
    "pid": "P2R28C017",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇仅同属智能体，一篇讲持久触发运行时，一篇讲企业红队评测，缺少共同维度。"
  },
  {
    "pid": "P2R28C008",
    "usable": true,
    "query": "CoDiA与采用Context Comparative Strategist的搜索广告图像生成方法在利用点击表现信号上有何不同？",
    "answer": "CoDiA直接从图文配对中建模降偏点击率反馈，并用MGRPO联合优化AR规划器和扩散渲染器以贴近用户偏好；采用Context Comparative Strategist的搜索广告方法则先预测生成候选项的点击率排序，再把排序转为相对奖励供GRPO生成更高预期点击率的图像。",
    "quote1": "we directly model reduced-bias click-through rate (CTR) feedback from image-title pairs",
    "quote2": "predicting the click-through rate ranking of generated rollouts",
    "note": ""
  },
  {
    "pid": "P2R28C007",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "两篇仅同属语言模型，分别讨论扩散模型隐状态提示恢复与重试时是否展示推理，无共同维度。"
  }
]
```
