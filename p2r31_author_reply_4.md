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
> ===== P2R31C020 =====
> [文本1]
> Executable MCQ: Mining and Evaluating Computational Questions for LLM Agents
> 
> How much does access to scientific software improve an agent's answers, and how much can the agent infer from the options alone? We introduce Executable MCQ, a framework that uses the same program to compute a reference answer and generate alternatives. By executing a modified program, we can trace a wrong option to a specific implementation decision, such as switching a mesh diagonal. We supplement these values with model-written alternatives when needed. We evaluate agents on 376 questions across FEniCSx, QuantLib, and Backtrader. On first-tier FEniCSx and QuantLib questions, tool access raised four-choice accuracy by 69.9-74.3 percentage points for two models uninvolved in question selection. Given the original statements and tools, a second model family independently reproduced 340 of 345 checked FEniCSx and QuantLib answers. On Backtrader, it recovered 43 of 44 re-tested answers exactly within four attempts without tools, leading us to retire that pool. With the statements hidden, four models averaged 38.9% accuracy on first-tier numerical FEniCSx questions when the answer belonged to the closest pair of values and 11.0% otherwise. These results show why computational benchmarks should test answer reproducibility, unaided difficulty, and information in the options separately.
> [文本2]
> A Framework for Assessing Agentic Software Development Environments
> 
> Organizations that adopt coding agents face a stream of methods, playbooks, and tools, with no stable way to compare them or decide what to adopt and how. This article proposes a framework for assessing the environments in which software is developed with generative AI. Its dimensions are the four kinds of knowledge an environment must reify, derived from properties of language models that do not change with the next model. Each has maturity levels defined by the formality of its artifacts and by the tools that check them. A first application to selected methods and published cases, as of October 2026, finds none beyond level 2 on a scale from 0 to 3 that we define. A reference architecture, mapped to the products available today, shows what is missing: knowledge whose meaning can guide and check agents' execution, which matters as software becomes subject to product liability and cybersecurity regulation.
> 
> ===== P2R31C008 =====
> [文本1]
> Learning Where to Adapt: Sparse Delta Learning for Online Test-Time Adaptation
> 
> Modern learning systems are often trained in controlled or simulated environments but deployed under shifting real-world conditions, creating a persistent training--deployment gap. Online Test-Time Adaptation (OTTA) addresses this gap by updating models from unlabeled target data, yet existing methods mainly focus on how to adapt while largely fixing where updates occur. We introduce Sparse Delta Learning (SDL), which formulates OTTA as budgeted support learning over structured parameter groups. SDL separates support discovery from parameter adaptation. In the first stage, a dense functional update is coupled with a group-sparse structural variable, and Group Split-LBI traces an inverse-scale-space path to discover a data-dependent support under an explicit group budget. In the second stage, SDL initializes adaptation with the Stage-1 change inside the discovered support, applies the original TTA optimizer only within that support, and writes the refined update back to the persistent model. This formulation leaves the base adaptation objective unchanged and extends to fully connected, convolutional, and Transformer parameters through architecture-specific group definitions. On VisDA-C with DeiT-S/16 and SHOT, SDL improves final offline mean per-class accuracy by 14.29 percentage points over the strongest budget-matched sparse baseline while updating only 0.0213% of the model.
> [文本2]
> Learning Fermion-to-Qubit Mappings with Stochastic Invertible Circuits
> 
> The choice of fermion-to-qubit mapping can substantially affect the resources required to simulate a fermionic Hamiltonian on a quantum computer. We formulate mapping design as a discrete learning problem in which the encoding is tailored to the Hamiltonian and the connectivity of the target device. Starting from a reference encoding, we learn a probability distribution over finite-depth controlled-NOT (CNOT) circuits. Every sampled circuit defines an exact mapping and preserves the computational-basis representation of occupation-number states. Unbiased stochastic gradient estimation allows us to optimize non-differentiable mapping objectives, while bit-parallel propagation of Pauli operators enables efficient evaluation of large batches of candidate mappings. We benchmark the approach on two-dimensional Fermi-Hubbard systems with up to 1,250 fermionic modes and molecular Hamiltonians containing up to 183,029 Pauli terms. The learned mappings reduce mean Pauli weight by 1.6-9.5% across all investigated Hubbard lattice sizes and improve upon the best available reference mapping for six of seven molecules in each of two basis sets. Optimizing a connectivity-aware routing objective reduces compiled CNOT counts by 9.3-20.6% across the four Hubbard circuit benchmarks on grid and heavy-hex layouts. The corresponding changes in two-qubit depth depend on the hardware topology. These results demonstrate that gradient-based learning over exact discrete encodings can adapt fermion-to-qubit mappings to both Hamiltonian structure and downstream circuit requirements.
> 
> ===== P2R31C018 =====
> [文本1]
> AHA: Multi-agent Adversarial Hypothesis Audit for AI-Generated Text Detection
> 
> The rapid development of large language models (LLMs) has raised widespread concerns about their potential misuse, making reliable discrimination between AI-generated and human-written text a pressing challenge. Existing methods output only a classification label, lacking user-friendly explanations and failing to leverage the reasoning capabilities of LLMs. LLM-as-a-Judge approaches deliver promising results, but they suffer from unstable reasoning and inherent model biases. To address these limitations, we propose the Adversarial Hypothesis Audit (AHA) framework, which formulates AI-generated text detection as a hypothesis audit process. Through a structured audit pipeline comprising the Initial Judge, the Challenger, the Defender, and the Auditor, AHA can uncover and mitigate biases in the initial judgment, achieving robust detection with both reasoning and interpretability. Extensive experiments demonstrate that AHA achieves state-of-the-art performance, with an average relative improvement of 15.77% in accuracy across four benchmarks compared to the strongest prior baseline. We further conduct detailed analyses, including assessments of AHA's reasoning quality and error-correction capability. Empirically, AHA rectifies 46.94% of erroneous initial judgments while preserving 94.66% of correct predictions, verifying its dynamic error-correction capacity. Our code is available at https://github.com/kalinplus/AHA.
> [文本2]
> Validator Acceptance Alone Does Not Establish Behavioral Fidelity: Auditing Synthetic Benchmarks for LLM Agents
> 
> Synthetic benchmarks for tool-using LLM agents are usually filtered by a validator, and the share of accepted items is read as a sign of quality. We test whether accepted items reproduce the agent behavior (rate of unsafe actions) of a reference benchmark better than rejected ones. In a preregistered study, we assembled scenario pairs from 6,641 of 7,776 attempts by two generators with three prompting methods. We ran agents on all pairs and compared accepted and rejected ones with a new reference of 480 pairs (A5). For three validators, the matched differences in distance to the reference were +0.8 [-1.2, 2.7], -2.0 [-4.3, 0.4] and +0.3 [-1.3, 1.9] percentage points (pp) of RMSD: equivalent distances within the registered margin of 5 pp, not necessarily equivalent behavior. Two further agent models yielded the same verdicts. This holds for the registered weights and the matched pairs, which include only 46-68% of the rejected pairs. For the rest, larger differences are possible, and one validator loses equivalence under another weighting (exploratory). Without matching (post hoc), accepted items were about 3 pp closer under two validators; they also came more often from generator-prompt combinations closer to the reference. Explicit rules in the prompt raised acceptance by 12.6 to 26.6 pp over few-shot prompts, but changed the distance by only 1.1 pp. The results also depended on the reference (exploratory). An earlier reference with the same policies and tools lies 25.6 pp from A5; it reverses the sign of the estimated difference for one validator (two with the new agents) and changes the estimated effect of a safety prompt by 7.0 pp on average. Both references are simulated, and all semantic checks are LLM-based, without human validation. Acceptance alone is not evidence of behavioral fidelity, which should be reported relative to a specified reference. We provide an audit tool.
> 
> ===== P2R31C004 =====
> [文本1]
> Super-Mem: A Structure-Preserving Agent Memory Framework for Long-Term Large Language Model Agents
> 
> Long-term LLM agents should recover and combine evidence distributed across extended interaction histories. Existing memory systems reduce storage and retrieval costs by grouping and compressing interaction histories. However, these operations can weaken cross topic associations and fail to preserve temporal or entity connections, leaving multi-step queries with incomplete evidence chains. We propose Super-Mem, a structure-preserving framework for memory parsing, organization, and retrieval. Super-Mem first fuses overlapping text regions into coherent memory units. Then, it applies uncertainty-aware overlapping assignment to retain ambiguous memories in a limited number of related clusters, followed by constrained cluster integration that preserves essential contextual and evidential information. To quantify structural changes introduced by compression, we develop the Structural Fidelity Score, which compares cluster transition patterns before and after integration. During retrieval, Super-Mem adaptively retrieves complementary memories when the initial context is insufficient. Experiments on LoCoMo and LongMemEval-S demonstrate consistent improvements across multiple models. On LoCoMo, Super-Mem achieves the best overall BLEU under all evaluated models, outperforming the strongest baseline by up to 6.95 points. On LongMemEval-S, it achieves the highest accuracy under evaluated models, outperforming the strongest baseline by up to 7.60 percentage points. Ablation and perturbation analyses further identify relational organization as the primary contributor to these gains and reveal a consistent decline in answer quality as structural drift increases. These results demonstrate the effectiveness of structure preservation in building compact and reliable long-term agent memory.
> [文本2]
> MemVista: Domain-Adaptive User Memory Evolution for LLM Recommendation Agents
> 
> When a compact user memory discards useful history, improving the downstream recommendation policy cannot directly recover that evidence. We study whether memory facets, instructions about which historical distinctions to retain, are a useful target of recommendation learning. Which historical distinctions are worth preserving depends on the domain, even after matching profile token budget and the total size of banks of domain-specific facets. We introduce MemVista to learn memory facets automatically from recommendation errors. Facets configure evidence extraction and profile synthesis, while the recommendation prompt remains fixed and never receives them. Evaluation covers twelve domains and six backbones. With GLM, MemVista outperforms Facets from pooled errors by 4.4 percentage points and Shuffled facets with matched total storage by 5.8 points. Target-aware diagnosis improves over Adaptive facets w/o correctness by 10.7 percentage points and Adaptive facets w/o target by 9.0 points. Frozen facets also improve direct summarization and an existing hierarchical memory manager without further search. A blinded, length-controlled exchange with strong reference memories directly tests the value of the additional retained evidence. Together, these results establish the empirical value of supervised content selection beyond domain priors, memory architecture, and ranking-policy adaptation.

---

## 顾问答复

```json
[
  {
    "pid": "P2R31C020",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇评测计算问答工具效应，一篇评估软件开发环境成熟度，缺乏共同评价维度。"
  },
  {
    "pid": "P2R31C008",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇研究在线测试时参数适应，一篇学习费米子到量子比特映射，主题无实质关联。"
  },
  {
    "pid": "P2R31C018",
    "usable": false,
    "query": "",
    "answer": "",
    "quote1": "",
    "quote2": "",
    "note": "一篇提出AI文本检测审计框架，一篇检验代理基准验证器接受率，仅共享宽泛审计主题。"
  },
  {
    "pid": "P2R31C004",
    "usable": true,
    "query": "Super-Mem与MemVista在确定记忆保留内容时分别采用什么机制？",
    "answer": "两者都面对压缩记忆可能丢掉有用历史证据的问题。Super-Mem先融合重叠文本形成记忆单元，以不确定性感知的重叠分配把有歧义记忆保留在少量相关簇中，并通过受限簇整合保存上下文与证据，检索不足时再自适应补充；MemVista则把应保留哪些历史区分作为记忆分面，从推荐错误中学习这些分面，用其配置证据抽取与画像合成，而推荐提示不接收分面。",
    "quote1": "Super-Mem first fuses overlapping text regions into coherent memory units.",
    "quote2": "We introduce MemVista to learn memory facets automatically from recommendation errors.",
    "note": ""
  }
]
```
