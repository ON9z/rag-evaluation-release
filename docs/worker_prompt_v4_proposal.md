# Worker 1：P2R Pilot 失败审计、Prompt v4 与确定性 Validator 提案

日期：2026-12-25  
范围：仅新增本文件；未修改任何现有文件。审计对象为 `p2r_pilot_report.md`、`p2r_pilot_pairs24.json`、`p2r_pilot_validation.json`、`p2r_pilot_prompt_1.md`、`p2r_pilot_reply_1..3.md`、`p2r_semantic_ds_prompt_1.md`、`p2r_semantic_ds_reply_1..3.md`、`p2r_pilot_semantic_prompt_1.md`、`p2r_pilot_semantic_reply_1.md`、`validate_p2r_pilot.py`、`advisor_reply_p2r_design.md`。

## 0. 结论摘要

1. **PP18 不是“两篇都必需”，而是一个“伪连接 + 翻译泄漏”的题。** 问句前半句 `既然 AlignVLM 能把视觉特征映射为语言模型文本嵌入的加权平均以改善视觉—文本对齐` 是 quote1 的近乎完整中译；后半句 `为什么在评估多模态讽刺理解时还不能仅凭与数据集标签的一致程度来判断模型真正理解了讽刺？` 只用 text2 即可完整回答。text1（AlignVLM）只是被硬塞进来的前提，甚至与多模态讽刺评估没有原文支持的推理关系。DeepSeek 判 `both_required=false, leakage=true`（`p2r_semantic_ds_reply_1.md:90`），Hy4.1 判 `both_required=false, leakage=false`（`p2r_pilot_semantic_reply_1.md:20`）。两位独立判断在 `both_required` 一致，在 `leakage` 上分歧；按 leakage=0 的保守门，任一 judge 判 true 即不可通过。
2. **PP24 也不是“两篇都必需”，而是“背景 + 单文可答”。** 问句的 `在TANQ最佳基线Gemini Flash总体F1仅为60.7并落后人类12.3分的复杂开放域表格问答评估背景下` 只是 text1 的背景，且把 quote1 的核心结果数字（60.7、12.3）搬进了前提；核心问句 `经DIVER-QA验证的NLI加词面匹配方案在长式问答准确率和计算开销上表现如何，从而可作为低成本评测选择？` 由 text2 单独完整回答。DeepSeek 判 `both_required=false, leakage=false`（`p2r_semantic_ds_reply_2.md:93`）；Hy4.1 未审 PP24（仅完成 4/23，`p2r_pilot_report.md:20`）。
3. **两题都通过了 v3 validator，因为 validator 只有字符级检查，没有语义检查。** PP18 的 `LCS(query, text1)=8`（`AlignVLM`），PP24 的 `LCS(query, text1)=11`（`gemini flash`）、`LCS(query, text2)=8`（`diver-qa`），都远低于 `lcs>30` 的失败线（`validate_p2r_pilot.py:50`）；中译 quote 不产生任何英文连续重合，`q_contains_q1/q2` 也只查逐字子串（`validate_p2r_pilot.py:48-49`）。
4. **Prompt v3 的缺口不是“没写”，而是“不可操作 / 可被绕过”**：
   - `both_required` 只有一句“必须同时依赖两篇摘要中的具体事实”，没有定义“背景/前提不算”，没有单文本消融，也没有“答案里复述前提不算承重”。
   - 允许“条件关联”，却未排除 `既然 A，为什么 B` / `在 A 的背景下，B 如何` 这种“一篇当前提、另一篇作主问”的伪连接。
   - 反泄漏只写“不要整段包含 quote”“与任一原文连续重合尽量不超过 15 字符”，且把 `用自然语言重述` 放在同一条里；它没有禁止翻译/近义改写/压缩 quote，validator 又把阈值放宽到 30。
   - 没有 `usable=false` 的可操作判据；24 条全部 `usable=true`（`p2r_pilot_validation.json:8-377`），说明模型没有使用逃生口。
   - schema/pid 只有示例，没有“精确键集、顺序、无缺失/重复、布尔类型、空字段规则”的硬约束。
5. **风险外溢（必须全量复核，不要只修 PP18/PP24）**：同型的 `前提/背景 + 单文主问` 还出现在 PP10（`当长文档摘要…幻觉集中在后段时，Cosmos…质量与速度结果…`）和 PP20（`既然通过注入激活空间向量…诱发出链式思维推理…，为什么训练模型时不能直接惩罚较长的推理内容？`），二者却被 DeepSeek 判 `both_required=true`；PP20 的首句也近乎翻译 quote1，PP10 的从句也近乎翻译 quote1，却未被判 leakage。PP24 的 60.7/12.3 也是 quote1 的结果数字。**这说明语义审计的判据本身不稳定；按 v4 定义，PP10、PP20、PP24 至少应进入 leakage/伪连接复核。** 在未做全量独立复审前，不能把 `both_required=21/23`、`leakage=1/23` 当作稳定估计。
6. **配对层也有问题**：同 query-batch 不等于可出题。PP18 只是“都涉及多模态/LVLM”，PP24 只是“都与 QA 评估有关”，都没有共同的评价维度或可验证关系。Prompt 再强也不能把弱关联 pair 变成强 both-required 题；应在 authoring 前加 pair relation pre-screen，并允许/统计 `usable=false`。

---

## 1. 逐条证据与失效链

### 1.1 PP18

- 源 pair：`p2r_pilot_pairs24.json:139-145`
  - A_doc `arxiv:2502.01341`：AlignVLM（视觉特征映射到 LLM 文本嵌入加权平均）
  - B_doc `arxiv:2503.12149`：多模态讽刺感知评估（LVLM 在解释性推理上分化、标签一致性不足）
- 生成结果：`p2r_pilot_validation.json:282-297`
  - query：`既然 AlignVLM 能把视觉特征映射为语言模型文本嵌入的加权平均以改善视觉—文本对齐，为什么在评估多模态讽刺理解时还不能仅凭与数据集标签的一致程度来判断模型真正理解了讽刺？`
  - quote1：`AlignVLM, that maps visual features to a weighted average of LLM text embeddings.`（N 后 69 字符）
  - quote2：`models diverge markedly when tasked with interpretive reasoning.`（N 后 57 字符）
  - answer：`AlignVLM 通过将视觉特征映射到语言模型文本嵌入的加权平均来提升视觉—文本特征对齐；但多模态讽刺评估发现，模型在解释性推理任务上的表现会明显分化，且“中性”等模糊案例与讽刺主观性说明二元标签不足以刻画真正理解，因此标签一致性不能单独作为判据。`
- 为什么 `both_required=false`：
  1. **核心问句只用 text2 可答**：text2 明确给出 `alignment with dataset labels`、`models diverge markedly when tasked with interpretive reasoning`、`challenge binary labeling paradigms by highlighting sarcasm's subjectivity`。answer 的第二句（也是唯一承重结论）完全来自 text2。
  2. **answer 第一句只是复述问题前提**：`AlignVLM 通过…提升视觉—文本特征对齐` 是把问句前半句换个说法再说一遍，不是“为什么标签一致性不足”的承重理由。把这一句删掉，核心答案仍完整成立。
  3. **问句的“既然”关系没有原文支持**：AlignVLM 的视觉—文本对齐与“多模态讽刺理解能否用标签一致性判定”在原文中没有因果/对照关系；这是出题人硬造的预设。即便 AlignVLM 对齐更好，也不能推出标签一致性足以判断讽刺理解。属于伪连接 / 非 sequitur。
- 为什么 `leakage=true`（DeepSeek）：问句前半句是 quote1 的近乎完整中文翻译（`maps visual features to a weighted average of LLM text embeddings` → `把视觉特征映射为语言模型文本嵌入的加权平均`），并额外加了 text1 的 `improve vision-text feature alignment`。这不是逐字照抄，而是翻译泄漏；DeepSeek 抓到了，Hy4.1 因 rubric 只问“整段照抄/长片段”而判 false。v4 必须把“翻译/近义改写/压缩 quote 的核心谓词”明确列为 leakage，才能消除这种 judge 分歧。
- 原 validator 为什么没拦住：
  - `q_contains_q1`：False（中文 vs 英文）。
  - `lcs(q, text1)=8`（`AlignVLM`），`lcs(q, text2)=5`；远低于 30。
  - 单问号=1，无禁用连接词（`既然` 不在 `另外|此外|同时|以及.*\?|并且.*\?` 中）。
  - 无语义 `both_required`、无翻译/改写检测、无“前提是否承重”检查。

### 1.2 PP24

- 源 pair：`p2r_pilot_pairs24.json:187-193`
  - A_doc `arxiv:2405.07765`：TANQ 表格问答数据集（最佳基线 Gemini Flash F1 60.7，落后人类 12.3 分）
  - B_doc `arxiv:2511.07659`：NLI + 词面匹配作为低成本 QA 评估指标（DIVER-QA，89.9% 与 GPT-4o 相当，参数量少几个数量级）
- 生成结果：`p2r_pilot_validation.json:363-377`
  - query：`在TANQ最佳基线Gemini Flash总体F1仅为60.7并落后人类12.3分的复杂开放域表格问答评估背景下，经DIVER-QA验证的NLI加词面匹配方案在长式问答准确率和计算开销上表现如何，从而可作为低成本评测选择？`
  - quote1：`Our best-performing baseline, Gemini Flash reaches an overall F1 score of 60.7, lagging behind human performance by 12.3 points.`（N 后 110 字符）
  - quote2：`matches GPT-4o's accuracy (89.9%) on long-form QA, while requiring orders-of-magnitude fewer parameters.`（N 后 93 字符）
  - answer：`TANQ中最佳基线仍落后人类12.3分，显示该任务涉及多种技能且模型失败常见；而DIVER-QA验证的低成本NLI加词面匹配方案在长式问答上以少几个数量级的参数达到与GPT-4o相当的89.9%准确率，并有跨五个QA数据集和五个候选模型的3000样本人工标注基准支持其人类对齐性。`
- 为什么 `both_required=false`：
  1. **核心问句只用 text2 可答**：text2 直接给出长式 QA 准确率（89.9%，与 GPT-4o 相当）和计算开销（参数量少几个数量级），DIVER-QA 也来自 text2。
  2. **text1 只提供“评估背景”**：TANQ 是表格问答数据集，与 text2 的长式 QA NLI 指标不是同一任务；text1 既没有被比较，也没有提供答案所需的约束/机制。`在TANQ…背景下` 是可删除的铺垫。
  3. **answer 第一句是背景复述**：`TANQ中最佳基线仍落后人类12.3分…` 只是在复述问句前提；删去后核心答案（NLI 方案准确率/开销）仍完整。
  4. 问句 `从而可作为低成本评测选择？` 的“从而”把 text2 的结论当成了由 TANQ 背景推出的结论，但原文没有这个推理链；属于背景拼接。
- 关于 leakage：DeepSeek 判 false，因为不是 quote1 的整段逐字照抄。但问句把 quote1 的 `best-performing baseline, Gemini Flash ... 60.7 ... 12.3` 压缩成中文前提，属于结果数字 + 核心谓词的改写/压缩。按 v4 的“不得把 quote 的结果数字当前提、不得翻译/压缩 quote 核心陈述”应标为 `numeric/paraphrase leakage suspect`，至少送语义裁决。这说明原 leakage 定义过窄，且同一 judge 对 PP18（翻译）与 PP24（数字+压缩）采用了不同标准。
- 原 validator 为什么没拦住：
  - `q_contains_q1/q2`：False。
  - `lcs(q, text1)=11`（`gemini flash`），`lcs(q, text2)=8`（`diver-qa`），低于 30。
  - 单问号=1；`并` 连接的是前提内部谓语，不在连接词正则中。
  - 无单文本消融、无数值泄漏检查、无背景/前提识别。

### 1.3 同型未清风险（建议全量复审）

| pid | 问句结构 | 为什么可能是同型问题 | 现有审计 |
|---|---|---|---|
| PP10 | `当…幻觉…集中在回复后段时，Cosmos…质量与速度结果，能为改善这类长输出提供怎样的效率依据？` | 前半句是 quote1 的近义翻译/背景；核心“Cosmos 的质量与速度结果”由 text2 单独回答。删去 text1 的幻觉位置事实，核心答案仍成立。 | DeepSeek 判 `both_required=true, leakage=false`（`p2r_semantic_ds_reply_3.md:81`）；Hy4.1 未审 |
| PP20 | `既然通过注入激活空间向量…诱发出链式思维推理并获得与常规链式思维提示相当甚至更好的表现，为什么训练模型时不能直接惩罚较长的推理内容？` | 前半句近乎翻译 quote1（text1）；后半句“为什么不能直接惩罚长度”由 text2 单独回答（长度惩罚忽略问题复杂度差异）。answer 首句只是前提复述。 | DeepSeek 判 `both_required=true, leakage=false`（`p2r_semantic_ds_reply_3.md:80`）；Hy4.1 未审 |
| PP24 | 见上 | 背景 + 单文可答；quote1 结果数字进入前提。 | 仅 DeepSeek 判 false；Hy4.1 未审 |
| PP19 | `为什么仅看它能否生成并通过功能校验的跨语言互操作代码，还不足以说明它具备定位程序首个错误的能力？` | 可能需两文（CrossPL 的功能校验 + BalPRM 的首错定位），也可能被视为 text2 单独可答（“能排序正确代码却找不到首错”）。边界题，需独立消融。 | DeepSeek 判 true（`p2r_semantic_ds_reply_3.md:81`）；Hy4.1 未审 |

注意：上表不是宣称这些题都错；而是说明**同一“前提/背景 + 单文主问”模式在 PP18/PP24 被判 false、在 PP10/PP20 被判 true，judge 口径不一致**。v4 必须通过“单文本消融 + 删除检验 + 答案承重”把这些边界统一，并做全量独立审计。

---

## 2. 系统性缺口（按 prompt / validator / 审计三层）

### 2.1 Prompt v3 的缺口

- `p2r_pilot_prompts/p2r_pilot_prompt_1.md:6`：`问题要真正同时需要两篇摘要的事实（比较、综合、条件关联或共同推断）`。  
  - “需要”没有操作化；模型可以把一篇的事实写进前提，宣称“需要”。
  - “条件关联”没有排除单向背景/条件。
  - 没有说“另一篇只是定义/动机/数据背景/评价指标”不算。
- `p2r_pilot_prompts/p2r_pilot_prompt_1.md:6`：`若某条两篇主题仍无法自然联合，设 usable=false`。  
  - “无法自然联合”完全主观；没有列出何时必须 false。
  - 没有要求 author 先做单文本消融；也没有说 `answer` 中复述前提不算。
- `p2r_pilot_prompts/p2r_pilot_prompt_1.md:9`：`问题不要整段包含 quote；用自然语言重述，必要数字/实体可保留；与任一原文连续重合尽量不超过 15 字符。`  
  - “整段包含”只约束逐字长片段；“用自然语言重述”语义模糊，容易被读成“把 quote 改写成中文/压缩版”，正是 PP18/PP24 的成因。
  - `尽量` 是软约束；validator 实际用 30，不是 15。
  - 没禁止翻译、近义改写、压缩、结果数字进前提、答案先行泄漏。
- `p2r_pilot_prompts/p2r_pilot_prompt_1.md:5` 只要求“问题必须是一个单一自然问句”，但没处理 `既然 A，为什么 B`、`在 A 的背景下，B 如何` 这种“语法上单问、语义上两部分”的结构。
- `p2r_pilot_prompts/p2r_pilot_prompt_1.md:10` 只给示例 schema，没有键集/顺序/无额外键/无缺失/布尔类型/空字段/批量完整性规则；也没有 pid 精确取值规则（示例是 `PP01`，旧 P2 还出现过 B001/AR 混用）。
- 没有要求 author 的 `answer` 明确写出“text1 贡献哪条事实、text2 贡献哪条事实、二者如何共同支撑答案”；PP18/PP24 的 answer 第一句都是前提复述，正好暴露了缺失。

### 2.2 Validator 的缺口（`validate_p2r_pilot.py`）

| 位置 | 现状 | 问题 |
|---|---|---|
| `:38` | `if not x.get('usable',True)` | 缺失 `usable` 默认 true；字符串 `"false"` 是非空真值，会被当 usable；只接受 Python falsy。 |
| `:46` | label 正则含 `摘要` | 会把内容词“长文档摘要”误判为标签；后修但说明标签规则需按上下文匹配，不能裸词。 |
| `:48-49` | `q_contains_q1/q2` | 只查逐字子串；中译 quote 完全漏。 |
| `:50` | `lcs>30` | 比 prompt 说的 15 宽一倍；PP18 LCS=8、PP24 LCS=11，永远抓不到。 |
| `:52-53` | `nqmarks>1` | 允许 0 个问号；没检查问号是否在句末；没检查句号/感叹号/分号/换行造成的多句。 |
| `:54` | `if re.search(...): reason.append('connector_check')` | **没有 `ok=False`**，只是加了个 reason，valid 仍通过；且只覆盖 `另外|此外|同时|以及.*\?|并且.*\?`，不覆盖“并/以及/同时”连接两个疑问、编号/列表、两个独立子问。 |
| `:34-59` | 仅检查 quote 在 abstract、长度、标签、LCS、问号、连接词、chunk | 没有任何语义 `both_required`、单文本消融、前提承重、翻译/改写泄漏、结果数字泄漏、背景/铺垫检测。 |
| `:8-20` | `parse` 用正则找第一个 `[...]` | 可能接受部分数组/夹带文字；没有要求“唯一代码块、顶层数组、完整批次”。 |
| `:30-32` | `items[pid]=x` | 重复 pid 静默覆盖；未知 pid 静默忽略；没有检查与期望 pid 集合/顺序一致。 |
| `:37-59` | 没有检查 `answer` | answer 可空、可与 query 无关、可只复述一篇；PP18/PP24 的 answer 结构问题无人检查。 |
| `:38` | `usable=false` 记入 `invalid` | 没有区分“author 合法弃题”与“格式/quote 错误”；门限统计会混淆 attrition 与 malformed。 |

### 2.3 语义审计的缺口

- `p2r_pilot_report.md:18-20`：DeepSeek screening 与 author 同家族（`deepseek-v4-flash`），不是独立异家族；Hy4.1 只完成 4/23（PP16/PP17/PP04/PP18），其余 19 未完成、不作通过。按 `advisor_reply_p2r_design.md:37,41` 的“独立异家族全候选/全 pilot 审计”，本 pilot 的语义 gate 实际上并未完整执行。
- 语义 prompt 的 `leakage` 只问“整段照抄/直接泄漏 quote1 或 quote2 长片段”（`p2r_semantic_ds_prompt_1.md:5`），没有翻译/改写/压缩/结果数字类型；PP18 被 DeepSeek 判 true、Hy4.1 判 false，PP20/PP10/PP24 又未被同一标准检查，说明 rubric 不稳定。
- `both_required` 只问“是否必须同时使用 text1 和 text2 的具体事实才能完整回答”（`:4`），没有让 judge 做单文本独立作答/答案承重测试；judge 可能在“答案里提到了两篇”和“两篇事实承重”之间摇摆（PP18 answer 提到 text1 却仍 false；PP20/PP10 可能反之）。
- 只有 holistic 判断，没有 `other_text_role=background|premise|definition|motivation|redundant|required_fact` 和 `text1_only_can_answer` / `text2_only_can_answer` 结构字段，难以审计一致性。

---

## 3. Prompt v4（以下代码块为可直接复制的完整 prompt）

~~~~text
你是多文档问答出题人，同时负责在输出前做严格自检。下面每条给出两篇同一检索主题的论文摘要全文（文本1、文本2）。请逐条判断能否出好题：
- 能：usable=true，写一个单一自然问句；
- 不能：usable=false，说明原因。
宁可 usable=false，绝不允许硬造、拼凑或把一篇当背景。所有输出只依据两篇摘要，不引入外部知识。

【一、好题必须同时满足】
1) 单一自然问句：只问一件事、只有一个疑问焦点；整句只有一个问号且位于句末。
2) 两篇都必需：答案必须同时使用文本1和文本2各自至少一个“承重事实”；两篇事实必须共同进入答案的核心推理（比较、差异、条件、互补或共同推断）。
3) 不是背景/前提：若删去任一文本后，核心问题仍可完整回答，或剩余文本仍足以作答，则该文本不是必需；另一文本只提供背景、动机、定义、铺垫、数据背景、评价指标或泛泛主题，均不算必需。
4) 真实关系：两篇必须有明确共同维度、共享问题、直接对照、条件依赖或可验证的互补关系；仅“都关于多模态/问答/LLM/金融/对话”等宽泛主题不算；不得编造原文没有的因果或优劣关系。
5) 不泄漏：问句不得包含 quote 原文、翻译、近义改写、压缩版，也不得把 quote 中的结果数字当前提或把答案先说在问题里。
6) 引用合规：quote1/quote2 逐字连续来自对应摘要，20–120 个 Unicode 字符（去空白后），来自主要事实，支撑答案。
7) 自包含：问句不出现任何来源标签或元话语。

【二、单一自然问句硬规则】
1) 恰好一个问号（？或?），只能是全句最后一个非空白字符；问号不得出现在句中。
2) 问句只能是一句：不得含句号（。）、感叹号（！/!）、分号（；/;）或换行；不得用编号、项目符号、冒号列表组织两个问题。
3) 不得把两个独立问题或两个子问用“并/并且/另外/此外/同时/以及/and”等连接；不得写“A如何……？B如何……？”、“A有什么特点，B有什么特点？”、“第一……第二……”、“一方面……另一方面……”。
4) “与/和/及”只允许在同一个问句内连接两个比较对象或并列名词（例如“A与B在X上有何不同？”），不得用来引出第二个问句；描述对象内部的限定语（如“并通过功能校验”）可用，但不得借此拼出第二个要求。
5) 禁止任何标签或元话语：PPxx、ARxxx、Bxxx、文本1/文本2/文本一/文本二、A/B、第一篇/第二篇、第一段/第二段、材料/原文/上述/该摘要/本文/文中等。不要用“文本1/文本2”的替代标签；若用“前者/后者”，必须指代清楚且不依赖来源标签。问句必须独立可读。
6) 避免“在……背景下/既然……/面对……时/当……时/鉴于……”式长铺垫。只有在该条件本身来自两篇共同事实、且删去后问题无法成立、答案确实同时依赖两篇时，才允许条件从句；否则删掉铺垫，直接问核心关系。
7) 禁止伪连接：
   - 坏：既然[文本1的事实]，为什么[文本2的问题]？
   - 坏：在[文本1的背景/数字]下，[文本2的方法]表现如何？
   - 坏：[文本1的方法]与[文本2的方法]都关于[宽泛主题]，它们各自有什么特点？
   - 坏：一篇只给定义/动机/背景/评价指标，另一篇给实质答案。
8) 问句尽量 20–100 个汉字，不得超过 120 个汉字（不含标点）；不得用逗号堆叠多个主题。

【三、both_required 三步消融（必须逐条在草稿中做）】
第1步（答案承重）：先写 answer。答案必须分别指出文本1提供哪个事实、文本2提供哪个事实，并写出二者如何共同支撑答案。只复述问题里的前提不算承重事实。
第2步（单文本消融）：分别假设只能看文本1、只能看文本2：
   - 只能看文本1，能否完整回答核心问句？能 => usable=false。
   - 只能看文本2，能否完整回答核心问句？能 => usable=false。
   - 把文本1的事实从答案中删去，核心答案是否仍完整成立？是 => 文本1不承重 => usable=false；文本2同理。
第3步（删去检验）：删去问句中来自某一文本的修饰/前提/背景后，若剩下的仍是一个完整、可回答的问句，则该文本只是背景 => usable=false。
注意：answer 里出现两篇内容不等于 both_required；若一篇的事实只是在答案开头复述问题前提，而删掉它核心结论仍成立，该篇不算必需。

【四、反泄漏规则（零容忍）】
1) 不得在问句中包含 quote 的原文片段；不得把 quote 翻译成中文、换同义词、压缩成半句、改写成“背景/前提/条件”。只要问句中的某个陈述与 quote 的核心谓词/结论语义一一对应，即使没有逐字重合，也算泄漏。
2) 不得把 quote 中的结果数字（分数、百分比、倍数、排名、准确率、F1、耗时等）搬进问句当前提或背景。仅用于识别对象所必需的方法名、数据集名、模型名、版本号可保留；但不得同时复述该 quote 的谓词和结论。
3) 问句不得直接给出答案、结论或“为什么……还不能……”中的已知理由。问题应让答题者从两篇摘要中读出事实并建立关系，而不是从问题里读到事实。
4) 与任一原文去空白后的最长连续公共子串（LCS）不得超过 15 个字符（必要的专有名词本身除外，且专有名词不得带谓词/结果）；不得包含完整 quote（去空白后）。
5) 若无法在不翻译/不改写 quote 的情况下提问，必须 usable=false，不要绕行。

【五、quote 与 answer 规则】
1) quote1 必须逐字连续复制自文本1摘要，quote2 必须逐字连续复制自文本2摘要；只允许忽略空白与换行差异；不得改写、补标点、拼贴、跨句截取；去空白后长度 20–120 个 Unicode 字符。
2) quote 必须来自摘要的主要事实（方法机制、结果、条件、对比），不能是标题、作者单位、URL、代码链接、致谢或“code available at”等套话；必须位于同一句/同一连续片段内。
3) quote1/quote2 必须分别是 answer 的承重证据；answer 必须说明两篇事实如何共同回答问句；answer 不得只复述一篇或只复述问题前提。
4) answer 只依据两篇摘要，简洁完整，不引入外部知识；不得包含“根据文本1/文本2”等标签。

【六、usable=false 条件（满足任一即 false）】
1) 无法写出单一自然问句；必须用两个问题、并列子问、编号列举或“并/另外/此外/同时/以及”拼接才能成形。
2) 任一单文本消融成立：一篇仅背景/前提/动机/定义/数据背景/评价指标/宽泛主题，另一篇即可完整回答；或答案删去某篇事实仍完整成立。
3) 两篇只有宽泛领域重合，没有共同评价维度、共享问题、直接对照或可验证的互补关系；或需要编造原文未支持的因果/优劣/互补关系。
4) 无法从两篇各取得 20–120 字符、逐字、来自主要事实的 quote；或必须把 quote 翻译/改写成问句才能提问。
5) 问句需要外部知识、需要源文本没有的事实、或必须用“文本1/文本2/第一篇/第二篇”等标签才能说清。
6) 两篇是同一文档/同一 family，或文本不完整到无法出题。
7) 任何一条硬规则你无法同时满足。
usable=false 时：query、answer、quote1、quote2 必须为空字符串，note 写明原因（建议 <=60 汉字）。usable=false 是合法结果，不是失败；但不得用 false 逃避本可自然出题的条目。

【七、输出 schema 与 pid（严格）】
1) 只输出一个 ```json 代码块；代码块前后不得有任何文字、解释、标题或第二个代码块。
2) 顶层必须是 JSON 数组；每个输入 `===== PPxx =====` 恰好一个对象，顺序与输入一致；不得缺失、重复、增加或重编号 pid。
3) 每个对象必须恰好包含且只包含以下 7 个键，顺序固定：
   {"pid":"PP01","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"...","note":""}
4) pid 必须逐字复制输入标题中的 `PPxx`（例如 PP01），不得输出 B001、AR001 或编号。
5) usable 必须是 JSON 布尔值 true/false，不得输出字符串 "true"/"false"。
6) usable=true 时：query/answer/quote1/quote2 必须为非空字符串，note 必须为空字符串；usable=false 时：四个字段为空字符串，note 为非空字符串。
7) 不得有注释、尾随逗号、额外键、字段缺失、单对象包裹或 markdown 表格。

【八、输出前自检（逐条打勾，任何一项不过就改或 usable=false）】
- 恰好一个问号且在句末；无内部问号/句号/感叹号/分号/换行。
- 无并列连接词拼接两个疑问；无编号/列表/两段式。
- 无来源标签、无元话语。
- 问句不含 quote 原文/翻译/改写/压缩/结果数字；无“既然/在……背景下”式伪连接。
- 单文本消融：text1-only 与 text2-only 都不能完整回答。
- 删去任一文本的事实后，问题不再完整或答案不再成立。
- quote1/quote2 逐字、20–120 字符、单句、主要事实、能支撑 answer。
- answer 同时使用两篇的承重事实，不只是复述前提。
- schema 7 键、pid 精确、数组完整、布尔值类型正确。
- 若仍不确定：usable=false 并写明 note。
~~~~

> 说明：若下游必须兼容旧的 6 键 schema，可把 `note` 改为“仅 usable=false 时出现”；但 validator 必须分支校验，不能像现实现那样静默忽略多键/缺键。本提案建议直接升级为固定 7 键，减少歧义。

---

## 4. 确定性 Validator v4 规则

实现时统一使用 `N(s)=NFKC→casefold→去空白`（与 `definitions_v3.py:16-19` 一致）。下列规则中，`HARD`=该条直接 invalid；`REVIEW`=标 flag 并强制进入语义审计；`INFO`=记录不阻断。

### 4.1 schema / pid / 批次完整性（HARD）

- 解析：只允许一个代码块；去掉代码围栏后必须是纯 JSON 数组；代码块外不得有文字。禁止“从任意位置正则抓第一个数组”的宽松解析（现 `validate_p2r_pilot.py:8-20`）。
- 批次完整性：`len(arr)==len(expected_pids)`；`[o['pid'] for o in arr]==expected_pids`（顺序一致）；不得缺失、重复、未知 pid、重编号。
- 键集：每个对象恰好 `{"pid","usable","query","answer","quote1","quote2","note"}`，无额外键、无缺键、无嵌套包裹。
- 类型：`pid` 必须与 `PP\d{2}` 精确匹配；`usable` 必须是 JSON bool；其余必须 string。
- `usable=true`：`query/answer/quote1/quote2` 均非空，`note==""`。
- `usable=false`：`query/answer/quote1/quote2` 均空字符串，`note` 非空且长度 <= 120 字符。
- 答案：`answer` 非空；不得等于 query；不得只含标签/空话；建议 `30 <= len(answer) <= 2000`（超限 REVIEW）。
- 统计分离：`usable=false` 记为 `unusable_by_author`，不记 `invalid_schema`；`invalid_n` 只计 schema/pid/quote/确定规则失败。二者共同影响 `usable` 门，不能混写成一个数。

### 4.2 问句形态（HARD / REVIEW）

定义：
```text
CUE = (?:为什么|为何|如何|怎样|怎么|什么|哪(?:些|个|种|一)?|是否|能否|可否|多少|几|谁|何时|何处)
PAR = (?:另外|此外|同时|并且|并|以及|再者|其次|and)
CONN_TWO_Q = CUE[^。！？?；;\n]{0,60}PAR[^。！？?；;\n]{0,60}CUE
```

- `HARD` 问号数量：`len(re.findall(r'[?？]', q)) == 1`，且 `q.rstrip()[-1] in '?？'`。  
  - 现实现只查 `>1`（`validate_p2r_pilot.py:52-53`），0 个问号也通过；v4 必须双向夹逼。
- `HARD` 多句：`re.search(r'[。！!；;\n]', q)` 命中即 fail（分号连接两个问题也在此拦下）；问号只能出现在末尾（内部问号已由数量/位置规则覆盖）。
- `HARD` 编号/列表：`(?:^|[\s，。；：、])(?:[1-9]|[一二三四五六七八九十])[、.．)）]` 或 `(?:第一|第二|首先|其次|最后|一方面|另一方面)[，,：:]` 命中即 fail。
- `HARD` 明确双问拼接：`re.search(CONN_TWO_Q, q, re.I)` 命中即 fail。  
  - 只把“疑问线索—连接词—疑问线索”判死；不单独因为 `并/以及` 出现在名词/限定语内部就 fail（否则会误杀“并通过功能校验”这类合法描写）。单一 `PAR`、`PREMISE` 或 CUE 数 >=2 但无连接词，记 `REVIEW`，由语义审计判 `one_question`。
- `REVIEW` 多个疑问线索：`len(re.findall(CUE, q)) >= 2` 时打 `multi_interrogative_suspect`（不直接 fail，避免误杀“在哪些方面、以何种方式”这类单一问句；但必须送审）。
- `REVIEW` 长铺垫：`re.search(r'(?:既然|鉴于|由于|在[^，。；?？]{0,40}背景下|当[^，。；?？]{0,40}时|面对[^，。；?？]{0,40}[，,])', q)` 命中，打 `premise_bridge_suspect`，强制进入 4.5 的消融审核；若该前提来自单一文本且删去后可答，最终判 fail。
- 问句长度：汉字数 > 120 记 `REVIEW`（Pilot 最长 PP24 约 111 字，仍低于 120）；不得以长度替代语义规则。

### 4.3 标签 / 元话语（HARD）

现实现 `validate_p2r_pilot.py:46` 把裸词 `摘要` 当标签，误伤“长文档摘要”（报告 `p2r_pilot_report.md:16` 已记录）。v4 改为**上下文标签**匹配，不匹配内容词：
```text
LABEL = (?:PP\d{2}|AR\d{3}|B\d{3}
        |文本\s*[12一二]|文段\s*[12一二]|材料\s*[12一二]|论文\s*[12一二]|摘要\s*[12一二]
        |第[一二12](?:篇|段|部分)|[AB]\s*(?:篇|文|段|文本)
        |doc\s*[12]|source\s*[12]|上述|该摘要|原文中|本文中|文中)
STANDALONE_AB = (?:^|[\s，。；：、])[AB](?:[\s，。；：、]|$)
```
- 命中即 HARD。  
- 不把 `摘要` 单独列为标签；`长文档摘要`、`摘要质量` 等正常内容词不得误杀。  
- `前者/后者` 不硬杀（可能是自然指代）；若与来源标签共现或指代不明，记 REVIEW。

### 4.4 quote 精确性 / 长度 / 来源（HARD）

- `N(q1) in N(T1)` 且 `N(q2) in N(T2)`；`N(q1)` 不在 `N(T2)`、`N(q2)` 不在 `N(T1)`（防互换）。
- `20 <= len(N(q1)) <= 120` 且同 q2。  
- `N(q1)` 必须是源文本中一个连续片段（去空白后）；禁止省略号/拼接（`…`、`...`、`[...]`）；禁止跨 chunk：`acc1` / `acc2` 必须非空（保留现 `validate_p2r_pilot.py:56-58` 的 chunk 检查，但只用于“单块可定位”，不把它当语义正确）。
- quote 不得等于论文标题；不得命中套话 blocklist：`this https URL|code available|Code is released|available at|GitHub|Zenodo`。
- quote 必须来自摘要正文而非标题；quote1/quote2 不能只是同一句的重叠复制（若 `N(q1)` 与 `N(q2)` 相同或包含关系，HARD）。
- quote 内不得含换行/省略号；若含句末标点且跨句，记 HARD（实现可用句界切分后验证 `N(q1)` 落在同句；对小数/缩写做例外）。

### 4.5 反泄漏 / 伪连接（确定性 + REVIEW）

1. **逐字包含（HARD）**：`N(q1) in N(q)` 或 `N(q2) in N(q)` 或 `N(answer) in N(q)`。
2. **LCS 阈值（HARD/REVIEW）**：
   - 先对问句中必要的标题/方法名拉丁专名做遮蔽（最多保留名称本身），再计算 `lcs(q, T1)`、`lcs(q, T2)`。
   - `>15` 个 N 后字符：HARD（Pilot 23 条最大 LCS=14，均为实体名；15 阈值不会误伤现有样本）。
   - 若实现暂不做专名遮蔽：裸 LCS `>20` 先 HARD，`16–20` 记 REVIEW。
   - 现实现 `lcs>30`（`validate_p2r_pilot.py:50`）必须收紧；prompt 写 15、validator 用 30 的口径冲突要消除。
3. **结果数字泄漏（REVIEW，必要时 HARD）**：
   - 提取独立数字：`(?<![A-Za-z0-9])\d+(?:\.\d+)?%?(?![A-Za-z0-9])`（排除 `BM25`、`B2B`、`F1`、`100M` 这类标识符内数字）。
   - 若问句中的独立数字同时出现在某条 quote 中：
     - 命中 `PREMISE` 或该数字是分数/百分比/倍数/准确率/F1/耗时等结果型数字：记 `numeric_leak_suspect`；
     - 同一 quote 命中 >=2 个独立数字：HARD 或强 REVIEW（PP24 命中 60.7、12.3，应被拦下送审）。
   - 仅用于识别对象的数据集规模/版本号（如 “100M words” 中的 100 若作为名称一部分）不得误杀；宁可 REVIEW 交语义审计，不拍脑袋。
4. **前提/背景结构（REVIEW + 语义消融）**：
   - 命中 `PREMISE`，或满足“句首/逗号前是陈述句 + 后半是 CUE”，打 `premise_bridge_suspect`。
   - 进一步做**实体归属启发式**：若问句前半只含 text1 的方法/数据集名、后半含 text2 的方法/数据集名，且前半是 `既然/在…背景下/当…时`，打 `cross_text_preamble_suspect`；PP18（AlignVLM / 讽刺评估）、PP24（TANQ / NLI）、PP10（长输出幻觉 / Cosmos）、PP20（激活向量 / 长度惩罚）都会命中。此类不能仅凭启发式直接判死，但**必须**进入 4.6 的消融 gate；若 text2-only 可答则 fail。
5. **跨语言翻译/改写泄漏（非纯字符确定性，必须走语义 gate）**：
   - 字符 LCS 对“中文问句 vs 英文摘要”天然失明（PP18 LCS=8、PP24 LCS=11）。不要假装字符规则能抓翻译。
   - 可行增强（模型依赖，需冻结版本 + 校准，不可拍阈值）：
     a) **回译检查**：用固定 NMT/LLM 把 query 回译为英文；计算回译文本与 quote1/quote2 的 token/字符 LCS 或 embedding cosine；在已知正例（PP18、PP24、PP10、PP20）与负例（PP02、PP04、PP08、PP17）上校准阈值。仅作 REVIEW 证据，不单独作为 deterministic fail。
     b) **多语嵌入相似度**：按逗号分句，计算每个子句与 quote 的 cosine；同样先校准，再只作 REVIEW 证据。
   - 最终必须由 4.6 的语义审计按“翻译/近义改写/压缩/结果数字”类型裁决；PP18 应为 `translation`，PP24 应为 `numeric/paraphrase`，PP20/PP10 至少应被标 `translation/paraphrase suspect`。

### 4.6 语义审计 gate（必须全量、独立、带消融）

现 pilot 的语义审计不满足“全量独立”：DeepSeek 与 author 同家族，Hy4.1 只完成 4/23（`p2r_pilot_report.md:18-20`）。v4 建议：

**A. 审计模型**
- 使用与 author 不同家族的独立模型（版本冻结、盲法、顺序随机化）；全量审计每个 `usable=true` 条目，不得只抽 4 条。
- 若模型不可用/超时：该批语义 gate = NOT PASSED；不能用同家族 screening 代替，也不能把 partial 记通过。
- 有条件的：两独立 judge；任一 judge 判 leakage=true 即 fail；`both_required=false` 任一 judge 即 fail（保守 OR）；分歧条目交人工/expert 裁决；`uncertain` 一律按 fail，不按 pass。

**B. Judge 必须输出的结构字段（不是只给总判断）**
```json
{
  "pid": "PP18",
  "natural": true,
  "one_question": true,
  "text1_only_can_answer": true,
  "text2_only_can_answer": false,
  "both_required": false,
  "other_text_role": "premise",
  "leakage": true,
  "leakage_type": "translation",
  "leakage_evidence": "首句近乎完整翻译 quote1",
  "reason": "<=80字"
}
```
- `other_text_role` 枚举：`required_fact | background | premise | definition | motivation | redundant | none`；只有 `required_fact` 才可能 both_required=true。
- `leakage_type` 枚举：`none | verbatim | translation | paraphrase | compression | numeric | answer_leak`。
- `both_required` 的判定必须由前两项消融推出：`both_required = (not text1_only_can_answer) and (not text2_only_can_answer)`，并且 judge 需尝试分别作答；不得只凭“答案里提到了两篇”判 true。
- 增加一条独立问题：`premise_needed_for_core_answer`（是/否）；若否，`both_required=false`。

**C. 审计题面（关键句，可直接给 judge）**
- `text1_only_can_answer`：只给你 query + text1（不给 text2），你能否完整回答核心问句？请先写出你的答案；能则 true。
- `text2_only_can_answer`：只给你 query + text2（不给 text1），你能否完整回答核心问句？请先写出你的答案；能则 true。
- `other_text_role`：另一篇在问句中扮演什么角色？是答案必需的事实、还是背景/前提/定义/动机/冗余？
- `leakage`：问句是否包含 quote 的逐字片段、翻译、近义改写、压缩版、结果数字，或把答案/结论先说在问题里？请指出对应子句和 quote 片段。
- `premise`：若问句含“既然/在…背景下/当…时/面对…”，删掉该前提后，核心问句是否仍可回答？若是，前提不承重。

**D. Gate 判定**
- 沿用顾问标准：`usable>=22/24`、`invalid<=2/24`、`natural>=22/24`、`both_required>=22/24`、`leakage=0`（`advisor_reply_p2r_design.md:37,41`）。
- 但必须加：**语义审计完成率=100%**（全量独立），任一 leakage 任一类型 -> fail；任一 `both_required=false` 或 `other_text_role!=required_fact` -> fail；`usable=false` 的 author abstention 计入 usable 但不计入 invalid；若 usable 不足，先修 pair pre-screen，不得逼 author 把坏 pair 标 true。
- Pilot 已 Stop（`p2r_pilot_report.md:21,25`）；v4 是新 prompt hash + 新 seed 重跑 pilot，不能复用本 pilot 或旧 470 补样。

### 4.7 建议的实现顺序（最小改动）

1. 先修 `validate_p2r_pilot.py` 的硬 bug：`connector_check` 加 `ok=False`；问号改 `==1` 且句末；LCS 收紧/加专名遮蔽；label 正则去掉裸 `摘要`；usable 改 `isinstance(bool)`；重复/缺失/未知 pid 检查。
2. 加 4.1 的严格 schema 解析与 4.4 quote 检查。
3. 加 4.5 的 `PREMISE`/`cross_text_preamble_suspect`/`numeric_leak_suspect` flags，输出到 validation JSON 的 `flags` 字段（不把它们静默塞进 valid 而不显示）。
4. 新建独立语义审计脚本：全量、双 judge/异家族、带消融字段；gate 结果单独文件，不覆盖 validator 的 deterministic 结果。
5. 新 pilot 前先跑 **pair relation pre-screen**：要求两篇共享具体评价维度/问题/机制，拒绝仅“都关于多模态/QA/LLM”的 pair；PP18、PP24 这类 pair 应在 authoring 前被降权或丢弃。
6. 记录 prompt v4 与 validator v4 的 hash/版本；任何改动都按新 pilot 处理，不回溯修改已冻结结果。

---

## 5. 不能说的话（与本提案配套）

- 不能说“PP18/PP24 只是 judge 误判”；PP18 的 `both_required=false` 有两个独立判断一致，PP24 的 text2-only 可答是文本结构事实；PP18 的 leakage 分歧说明定义模糊，不说明题干净。
- 不能说“只有 1 条 leakage”；按 v4 定义，PP10/PP20/PP24 至少有翻译/压缩/数字泄漏嫌疑，必须全量复审后才能报数。
- 不能说“加严 prompt 后 both_required/leakage 就解决了”；本 pilot 的语义审计未全量独立完成（Hy4.1 4/23），且同 query-batch 仍会产出宽泛主题 pair。
- 不能说“24-pair pilot 证明 invalid<=10% 或 P2R 可扩 560”；Pilot 已 Stop；v4 需新 seed 重跑，24 条只作 gate，报 CI。
- 不能说“author 的 `usable=false` 是失败”；它是合法弃题，但会计入 usable 门，需要 pair 预筛而不是强迫出题。
