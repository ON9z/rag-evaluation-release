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
> ===== P2R28C013 =====
> [文本1]
> Separating Deterministic and Probabilistic Tool Calls: Enforced Controls for Agentic Systems in Model-Risk-Regulated Environments
> 
> Agent frameworks let large language models (LLMs) write, select and execute code, so a probabilistic component performs work that regulated settings require to be reproducible and validated. Weproposeanarchitectureinwhichthemodelneverperformsregulateddeterministic work: it proposes a plan of registered tool identifiers and references to trusted fields, and code checks the plan and runs approved, hash-pinned tools. Calls are classed deterministic (D), external (E) or probabilistic (P); P outputs carry taint that the gateway refuses to pass into regulated arguments until a registered D validator clears it. In an exploratory 60-episode task evaluation, the proposed system matched ground truth in 17 of 20 episodes against 20 of 20 for each of two baselines, and all 17 of its decision records replayed without a model call. In a 128-episode change-control study with an independent monitor, approved content or tests were changed in 12 of 32 episodes with no control, 5 of 32 with instructions only and 0 of 64 with enforcement. In two model comparisons of 1,920 episodes each over twelve synthetic controls, instructions alone left 55 of 480 episodes with a forbidden change for two smaller models and 0 of 480 for two larger ones; enforcement blocked all 223 attempts. The comparisons supported the hypothesis that enforced controls prevent forbidden changes that instructions alone do not reliablyprevent: enforcementblockedeveryattempt, whichevermodelmadeit, whilecompliance with instructions was not consistent across models. We conclude that enforcement in code is warranted for regulated-industry use cases. The evidence comes from synthetic scenarios and does not show that enforcement outperforms instruction for every model.
> [文本2]
> Decorum: Rule Evolution in Multi-Agent Forums
> 
> Recent work has found that teams of LLM agents can far outperform single agents at a wide range of tasks, yet it remains unclear what is the optimal way to organize these teams of agents. Automated multi-agent system design aims to resolve such challenges by searching over possible organizational structures and agent personas, which define communication. However, current methods of defining possible configurations make the search space intractable and obscure the effects of any given design choice. To address these shortcomings, we propose Decorum, which evolves the rules by which agents communicate. We apply this method to search over forum-based topologies using a rulebook of enforceable runtime constraints. We show that on software engineering tasks as well as distributed algorithm solving tasks, Decorum with no evolution outperforms baseline multi-agent system topologies, and Decorum with rule evolution beats out performs using prompt-based evolution. These results suggest that enforceable rules are a tractable and interpretable space for designing how agents collaborate.
> 
> ===== P2R28C014 =====
> [文本1]
> GreenEdge: A Modular Platform for Environmental Data Collection and NDVI Edge Inferencing
> 
> The Normalized Difference Vegetation Index (NDVI) is widely used to assess vegetation density and health, often in combination with environmental parameters such as ambient temperature and air quality. However, developing scalable, ground-based NDVI sensing systems remains challenging due to the integration of multispectral cameras and visual AI pipelines on resource-constrained hardware. This paper presents GreenEdge, an open-source IoT platform for environmental data collection and on-device AI inference designed for edge deployment. GreenEdge supports both CPU- and NPU-based execution pipelines and provides hardware abstraction layers for integrating multispectral cameras and heterogeneous IoT sensors. We evaluate the system on low-cost computing hardware with and without NPU acceleration, comparing semantic segmentation models across different resolutions and deployment configurations. In 60-minute continuous stress tests, all evaluated CPU- and NPU-based single- and dual-camera configurations completed sustained operation without process failure. The NPU dual-camera configuration achieved the highest aggregate throughput of 9.79 FPS, while exposing increased latency and transient queue and memory pressure under the highest processing load. Target-domain evaluation further shows that improved vegetation localization corresponds to reduced spatial error in the derived NDVI representation. These results demonstrate the feasibility of real-time, ground-based vegetation segmentation and NDVI estimation on low-cost hardware while characterizing the computational and system-level trade-offs associated with multi-camera deployment.
> [文本2]
> The Hate Detection Suite: A Dataset, Classifiers, Prompts, and API for Antisemitism Detection Online
> 
> Detecting hate speech is necessary for understanding social attitudes and extremification, countering misinformation and terrorist content, and informing policy and model construction. Proper detection requires both datasets and classifiers. Datasets are needed to study observed subcategories and stereotypes online, as well as to train and benchmark tools that classify hate. Classifiers, which can produce labels related to hate speech based on input samples, are needed for large-scale analysis, science, and moderation. As hate speech is highly contextual, political, constantly evolving, and nuanced, both datasets and classifiers can quickly get outdated and face performance challenges. In this report, we introduce the classifier and dataset we've constructed to fill these gaps, starting with antisemitism. We found the largest limitations across antisemitism datasets to be limited context, missing modalities, limited platforms, and inconsistent definitions of antisemitism. To rectify this, we developed and released an annotation tool that allowed our social science team to build a diverse dataset addressing these problems. We release this dataset, spanning 7,892 posts across 19 platforms, including contextual and multimodal data. We then optimized prompts for generators and decision models and trained multiple classifiers, with our best classifier performing 20% better than frontier models at antisemitism classification at under 5% of the cost and 10% of the latency. We release all the optimized prompts and classifiers at https://hateapi.com, hosting the best-performing lightweight model as well for ease of use. By introducing the Hate Detection Suite, we hope to further work towards treating hate as a robust and nuanced category of harm, improving the speed and scale of studies around it.
> 
> ===== P2R28C015 =====
> [文本1]
> Can Image Models Animate on Cue? A Benchmark and Agentic Workflow for GIF Generation
> 
> Image models can now animate: they draw the frames of a motion on one sprite sheet, which is cut into frames and played as a GIF. Existing benchmarks, however, score single images, a few key states of a process, or continuous video, not whether such frames form the requested animation. We introduce GIFGen-Bench, to our knowledge the first benchmark built specifically for GIF generation with image models. Its 205 cases start from a text prompt, a still image, or an existing GIF, and its 19 dimensions cover motion control and temporal quality, storyboard and frame structure, reference adherence and fidelity, and long sequences. We evaluate 16 image models and find that good frames do not ensure controlled motion: nine of the 11 proprietary models score above 80 on cross-frame consistency, but none exceeds 68.9 on loop continuity. Long sequences hurt motion more than consistency, and open-weight models lag most in planning and motion. We therefore propose GIFGen, an agentic workflow that plans the action of every frame, cuts the sheet at the detected joins between its cells, and reviews and repairs the resulting GIF, without modifying the image model. GIFGen raises the overall score of all ten models we apply it to, by 8.1 points on average and by 11.4 points for the open-weight ones.
> [文本2]
> Correct, but All the Same: Reward-Tuned Image Models Lose Variety They Don't Have to Lose
> 
> Text-to-image users ask for grids of options that are both correct and different. Reward tuning raises accuracy, yet correct images collapse: eight boats from a tuned model are all correct, only two distinct. Accuracy and pass@$k$ miss this loss. Yet for flat correctness rewards under marginal image KL, the optimum preserves base variety among correct images (online GRPO decays effective KL weight toward zero near accuracy 1; no-KL takes a normative $β{\to}0$ reference; preference rewards grade correct images and reference base variety). A model's equal-accuracy shortfall is its \emph{variety debt}. Across 12 public models, 5/12 lose distinct correct images at $k{=}8$ (4/12 Holm; 6/12 at $k{\le}16$) vs.\ 0/12 pass@8 after Holm, and debt reaches 39\%. We introduce \portfolio, a training-free calibration protocol over an architecture-adapted menu ($|\mathcal{J}|{=}15\text{--}23$, or compact 7--8) at 1$\times$ compute. On accuracy-only targets across six models, \portfolio gains 9--76\% over tuned (93\% no-KL debt repaid, beating 8$\times$ best-of-$N$), matching the best reference; under ${\ge}75\%$ preference retention, single rewrites fail the floor and \portfolio's mixes significantly beat every feasible single setting ($+1.25$ FLUX PickScore, $+0.26\text{--}0.29$ SDXL DPO). \ifdefined\isarxiv Code: https://github.com/IemProg/MOSAIC
> 
> ===== P2R28C009 =====
> [文本1]
> CodeVFX: Programmable Proxies for Controllable and Editable Visual Effects
> 
> Visual effects (VFX) integrate synthetic events into filmed or generated scenes. However, existing video generation methods lack fine-grained controllability and editability, often requiring repeated sampling without guaranteeing satisfactory results. We introduce CodeVFX, a novel framework that unifies fine-grained control and multi-round editing of visual effects through programmable proxies. Our key insight is to encode an effect's timing, placement, and appearance in an executable program that both guides diffusion rendering and preserves creative decisions across revisions. To teach the renderer to translate simplified animations into detailed effects, we reconstruct executable Three.js scenes from finished VFX shots and pair their rendered RGB proxies with the original videos. We use the resulting VFXProxy40K dataset of approximately 40K temporally aligned pairs to adapt MiniMax-H3 to follow proxy dynamics while synthesizing fine visual detail. For new shots, a coding agent programs the effect from a first frame and a text instruction. To help the agent encode cues that the renderer can reliably reproduce, we introduce Inference Harness Evolution. It uses feedback from a small set of rendered development shots to refine the agent's reusable programming guidelines once before inference. The rendered proxy serves as both a preview for the artist and a visual condition for diffusion rendering. Artists can iteratively refine the generated shot through natural language feedback. At each round, the agent modifies the parts of the existing program that govern the requested change and updates the prompt to preserve earlier requirements that still apply. The revised proxy and prompt then guide the next rendering of the shot.
> [文本2]
> Code2Pref: Visual Code as an Interface for Constructing Multimodal Preference
> 
> Reward models are essential for evaluating and aligning visual generative models, and their reliability is largely determined by the preference data used to train them. Human preference datasets are costly to collect and typically rely on post-hoc comparisons of sampled images, which provide limited supervision on specific failure modes. Meanwhile, recent methods that extract rubrics or synthesize negatives through natural language offer no direct check in the visual space. To address these limitations, we introduce Code2Pref, which uses visual code as an interface for constructing multimodal preference data. Building on SVG programs that render directly into images while exposing visual attributes as editable structure, Code2Pref derives executable constraints from a prompt, generates preference pairs through controlled edits of a program or constraint-based ranking of independent samples, and screens the pairs through code and visual checks. The code-level differences further supervise the reward model's reasoning during training. Experiments show that code-constructed preferences transfer to general visual domains: (1) as an evaluator, Code2Pref improves the overall accuracy of two VLM backbones across five preference benchmarks, outperforming counterparts trained on human preference data and matching or surpassing leading open-source generative reward models; and (2) as an RL reward, it consistently improves a diffusion model in text-to-image generation.

---

## 顾问答复

```json
[
  {
    "pid": "P2R28C013",
    "usable": true,
    "query": "D/E/P工具调用分类架构与Decorum在相对仅靠指令或提示的控制方式上有何共同比较结论？",
    "answer": "两者都表明代码级强制或可执行规则比仅靠指令或提示更可靠：D/E/P工具调用分类架构的强制执行拦截了全部223次尝试，而仅靠指令时遵从情况随模型而不一致；Decorum的规则演化也优于基于提示的演化。",
    "quote1": "enforcement blocked all 223 attempts.",
    "quote2": "Decorum with rule evolution beats out performs using prompt-based evolution.",
    "note": ""
  },
  {
    "pid": "P2R28C014",
    "usable": true,
    "query": "GreenEdge与Hate Detection Suite在运行表现与计算资源代价的关系上有何不同？",
    "answer": "GreenEdge追求多摄与NPU加速带来的吞吐，NPU双摄达到最高9.79 FPS，但最高负载下延迟、队列和内存压力上升，呈现运行表现与资源代价的取舍；Hate Detection Suite的最佳分类器在反犹主义分类上比前沿模型高20%，同时成本低于其5%、延迟为其10%，表现为运行表现提升并伴随更低资源代价。",
    "quote1": "exposing increased latency and transient queue and memory pressure",
    "quote2": "20% better than frontier models at antisemitism classification at under 5% of the cost",
    "note": ""
  },
  {
    "pid": "P2R28C015",
    "usable": true,
    "query": "GIFGen-Bench的评测结果与variety debt所刻画的情况，在图像生成评价指标与关键质量属性的关系上有何共同发现？",
    "answer": "GIFGen-Bench发现跨帧一致性和帧质量好并不保证受控运动，长序列对运动的损害大于一致性；variety debt则显示准确率和pass@k会漏掉正确图像多样性的流失。二者共同说明常规或单一指标不能覆盖生成质量的其他关键维度。",
    "quote1": "good frames do not ensure controlled motion",
    "quote2": "Accuracy and pass@$k$ miss this loss.",
    "note": ""
  },
  {
    "pid": "P2R28C009",
    "usable": true,
    "query": "CodeVFX与Code2Pref在把可执行程序表示用于生成流程时所服务的目标上有何不同？",
    "answer": "CodeVFX把特效时序、位置和外观编码为可执行Three.js程序，以渲染代理指导扩散生成并在多轮编辑中保留既有创作决定，目标是可控且可编辑的视觉特效生成；Code2Pref则利用可编辑的SVG程序从提示推导约束，通过受控编辑或约束排序生成并筛选偏好对，为奖励模型提供训练信号，目标是构造多模态偏好数据。",
    "quote1": "encode an effect's timing, placement, and appearance in an executable program",
    "quote2": "generates preference pairs through controlled edits of a program",
    "note": ""
  }
]
```
