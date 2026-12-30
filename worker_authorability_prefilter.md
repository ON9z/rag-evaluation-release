# Worker 4：Authorability 预筛（冻结 prompt）+ 批格式 + 确定性抽样/闸门规则

- 日期：2026-12-25
- 范围：只做设计与规则建议；**未修改任何既有文件、未运行任何 judge/抽样**；只写本文件。
- 输入依据：`p2r2_pilot_report.md`、`p2r2_pilot_validation.json`、`p2r2_relation_results_all.json`、`p2r2_relation_sample.json`、`p2r2_relation_sample_expand.json`、`p2r2_pilot_pairs24.json`、`build_p2r2_author_prompts.py`（均已读）。

## 0. 关键发现（先给结论）

1. **P2R-2 失败根因与报告 §4 一致，且可用 24 条 pilot 量化**：24 条 relation-yes 中，author 合法弃题 3 条（PP02 框架+组件、PP06 表示对齐 vs 低资源语料、PP17 基准 vs 方法），独立语义审计再判 1 条 `both_required=false`（PP03 单文可答/另一篇背景）。
   - 以 "真正 authorable"（author usable 且 both_required）计：**20/24 = 83.3%**；只算 author 自报 usable：**21/24 = 87.5%**。
   - Relation judge 问的是"是否有具体可核验研究关联/可互补"，允许"框架+可插拔组件""基准可用来评测方法""同属 X 的机制互补"；author v4 问的是"能否单文本消融、单一问句、两篇承重"。**两者判据不同源**，relation=yes 不能推出 authorable。
2. **剩余池已核对**：relation-yes 137 条中，旧 pilot 的 24 个 `pair_id` **全部** ∈ yes（24/24），排除后 **113 条**（0 pair 重叠）；排序后 sha256 见 §2。113 条涉及 105 个不同 doc；**68/113 条至少有一篇 doc 出现在旧 24-pair pilot 的 48 个 doc 中**。
   - 新 24 的 doc-disjoint（新集合内部 48 doc 互异）容量充足：seed 20261230 贪心可得 44 对；300 次随机子集模拟中，只要 authorable 子集 ≥72 条，贪心得到 ≥24 对的概率为 1.000（最小容量 27）。
   - 但若要求"与旧 P2R-2 pilot 的 48 doc 也不重叠"，则只剩 45 条候选，贪心容量仅 26–30，且不可能达到 96 条 authorable —— **跨 pilot doc-disjoint 在 113 池上不可行**（详见 §4.3）。
3. **⚠ 容量闸算术风险（必须在新预注册里先决定）**：报告 §7.2 写"预审 yes 池 ≥96 才抽 24 doc-disjoint"。对 **113 条** 应用预筛时，即使预筛完美复现 pilot 的 authorable 率：
   - 按 20/24=83.3%：期望 |A| = 94.2，**P(|A| ≥ 96) = 0.378**；
   - 按 21/24=87.5%：期望 |A| = 98.9，P(|A| ≥ 96) = 0.833；
   - 按 75%：期望 84.8，P(|A| ≥ 96) = 0.007。
   而 113 条里从标题/关系理由肉眼可见若干 framework/toolkit/survey/benchmark 组合（如 Rankify+E²Rank、Survey of Long-Document Retrieval+方法、shared task overview+benchmark 等，**未实测、仅为规划性粗看**），真实 authorable 率可能落在 75–83%（甚至低于 83.3%）。**若把"|A|≥96"冻结在 113 池上，纯抽样噪声就有约 62%（按 83.3%）概率让 P2R-3 在抽样前 Stop。** 建议见 §4.2：在预注册中二选一并先写死，不要看到结果再改。
4. **预筛 prompt 设计的核心**：(a) 输入只给 `pair_id + 两篇标题 + 两篇摘要全文`，**不得给 relation judge 的 related/connection/reason**（避免锚定、逐条盖章）；(b) 强制内部"拟 Q → 拟 A → 标 F1/F2 → 单文本消融 → 维度咬合"五步；(c) 显式列出 6 类拒绝（重点覆盖 pilot 4 个失败原型）；(d) 严格 3 键 JSON 输出；(e) 保守但不过度：能在同一具体维度上咬合的方法+方法、基准+基准仍可 true。
5. **机制自证（建议）**：prompt 冻结（记录 sha256）后，先在旧 pilot 24 上做**只读回归**（不参与新 113 池、不据此改 prompt）：应把 PP02/PP06/PP17 判 false（3/3），PP03 最好也 false；同时报告它在 20 条已知 authorable 上的通过率（用于估计 113 上的期望 |A|）。**若 3 个已知 author-unusable 漏掉 ≥2 个，则该预筛机制未对齐，不应直接用于 113。** 如需根据旧 24 调 prompt，必须声明这是 tuning 并重新冻结/新算 hash，且旧 24 不能再当 held-out 校准。

---

## 1. 冻结的 authorability 预筛 prompt（HEAD，中文）

- 用途：对 `related=true` 的 pair 做**出题前**判断；不写题、不产出 query/answer/quote。
- 模型建议：与 relation judge 一致（`deepseek-v4-flash`）即可；它是 prefilter 不是 gate，且后续 author v4 + 独立语义审计仍各自把关。若要独立，也可换异家族模型，但须在 prereg 写明。
- 输入：`[TITLE1]/[TEXT1]/[TITLE2]/[TEXT2]`（摘要全文，不截断），**不传** `related/connection/reason/topic_batches/cos`。
- 输出：严格 JSON 数组，每项恰好 3 键 `{"pair_id","authorable","reason"}`；`authorable` 为 JSON bool；`reason` ≤50 汉字单行。
- 文本以下方**单独成行**的 START/END 标记之间为准（含末尾换行；代码中 `HEAD` 即这两行之间的全文）：

<<<PROMPT_HEAD_START>>>
你是多文档问答的出题可行性预审员。下面每条给出同一检索主题下经关联预筛的两篇论文标题与摘要（文本1、文本2）。你的任务不是判断两篇是否相关，而是判断：这两篇摘要能否支撑一道自然、单一的疑问句，且答案必须同时使用两篇摘要中各自的承重事实才能完整成立（称为 authorable）。只做预审，不写题；判断只依据两篇摘要，不引入外部知识，不假设摘要没有直接支持的关系。

【authorable=true 必须同时满足】
1) 具体共同对象：两篇针对同一具体任务、同一问题、同一评价对象或同一机制变量；不是仅同属一个大领域或宽泛主题，也不是只共享 LLM、RAG、CoT、多模态、低资源等通用词或通用缩写。
2) 可承重连接：两篇各至少有一条承重事实（方法机制、结论、条件、边界或对比结果），且两条事实在同一维度上形成直接比较、差异、条件依赖、互补或共同推断。
3) 单一问题可承载：能在心里拟出一个单一自然问句 Q（只问一件事、一个疑问焦点；不需要用“分别/各自/同时”拼成两个子问），并拟出核心答案 A；A 必须同时用到两篇的承重事实。
4) 单文本消融不成立：只读文本1不能完整回答 Q，只读文本2也不能完整回答 Q；从 A 中删去任一篇的承重事实，核心结论不再完整成立。
5) 不靠编造：对照维度或依赖关系有摘要原文直接依据；不得假设两篇用了相同数据、指标或基线，不得编造原文没有的因果或优劣。
6) 两个基准/数据集或两个方法只有在共享同一具体构造/评价维度时才可判 true（例如比较同一维度上的设计差异或结果）；仅仅“都构建了某类基准/都提出某类方法”不算。

【满足任一即 authorable=false（重点拒绝）】
A 框架+组件：一篇是流水线、平台、工具包或评估框架，另一篇只是可插入/可集成其中的组件、重排器或模块；“可以集成为一体比较”不等于两篇事实互相承重。
B 宽泛同主题：仅同属 RAG、多模态、LLM 评测、长文本、CoT、低资源语言等大主题，或只能得出“两篇都研究 X”“两者可互补”的空洞结论，指不出具体共同维度。
C 基准/数据集/综述+方法，无直接对照：一篇是 benchmark、数据集、shared task 综述或 survey，另一篇提出方法/模型，但摘要没有在同一对象上给出可直接比较的结论；只能说“前者可用来评测后者”，不算承重。
D 单文可答/另一篇只是背景：一篇已给出完整答案，另一篇只提供动机、背景、定义、场景、泛泛呼应或评价指标；即使另一篇能“补强”答案，删去后核心结论仍成立，判 false。
E 只能并列复述：要写清只能问“A 如何？B 如何？”或“A 与 B 各自做了什么”，无法在同一疑问焦点下对照或推断；或两篇分处不同任务、不同数据、不同指标，无法成立共同维度。
F 其他不可出题：两篇为同一文档、文本不完整、或连接需要外部知识才能说清。

【内部自检（逐条在草稿中做，不输出草稿）】
- 拟 Q → 拟 A → 标出 F1（来自文本1的承重事实）与 F2（来自文本2的承重事实）。
- 单文本消融：text1-only 能否完整回答 Q？text2-only 能否完整回答 Q？删去 F1 或 F2 后 A 是否仍完整？任一为是 → false。
- 维度咬合：F1 与 F2 是否在同一维度上形成比较/差异/条件/互补/共同推断？若只是“流程阶段互补”“可以一起用”“都关于 X” → false。
- 问句形态：Q 是否被迫写成两个子问或两个并列陈述？是 → false。
- 校准：不要因为两篇分属不同子任务但共享同一具体评价维度就误判 false；只有上述 false 条件确实成立才判 false；证据不足或不确定时从严判 false。

【输出格式（严格）】
1) 只输出一个 ```json 代码块；代码块前后不得有任何文字、标题、解释、注释或第二个代码块。
2) 顶层必须是 JSON 数组；每个输入 `===== P2R2Cxxxx =====` 恰好一个对象，顺序与输入一致；pair_id 逐字复制输入标题，不得缺失、重复、增加或改写。
3) 每个对象必须恰好且只包含以下 3 个键，顺序固定：{"pair_id":"P2R2C0001","authorable":true,"reason":"..."}（pair_id 仅作格式示例，实际必须逐字复制输入标题）。
4) authorable 必须是 JSON 布尔值 true/false，不得输出字符串 "true"/"false"。
5) reason 为不超过 50 个汉字的单行字符串：true 时写“共同维度 + 两篇各自承重事实”；false 时以类别码开头（A 框架+组件 / B 宽泛主题 / C 基准或综述+方法无对照 / D 单文可答或背景 / E 只能并列 / F 其他），再写一句理由。不得含换行、制表符、英文双引号或反斜杠。
6) 不得有注释、尾随逗号、额外键、字段缺失、单对象包裹或 Markdown 表格。

下面是被审 pair：
<<<PROMPT_HEAD_END>>>

- `prompt_head_sha256`：`5516373c0a66da11d138a915b3d293e63160bb4f266505645dd7776f342d0fee`（对上面两标记之间、含末尾 `\n` 的 UTF-8 字节取 sha256；写入 build 脚本的 `HEAD` 即此字符串）。
- 与 author v4 的对齐点：单一疑问焦点、两篇承重、反背景/伪连接、禁止编造；区别是预筛只做可行性判断，不实际写 Q/A/quote，因此不涉及 quote 长度/LCS/反泄漏等生成期约束（那些仍由 author v4 + 验证器负责）。
- 与 relation judge 的差别：不再接受"可互补/可集成/同属某主题"作为 yes 理由；必须能通过虚拟 Q/A 与单文本消融。已把 pilot 的 4 个失败原型映射为：PP02→A，PP06→B/D（无共同评价维度），PP17→C+B，PP03→D。

---

## 2. 批格式（推荐）

- **batch size：B = 15**，与 relation judge 相同（480/480 解析记录）；113 条 → **8 批**（前 7 批 15 条，末批 8 条）。
- **顺序**：113 个 pair_id 按字典序升序排序后顺序切批（确定性，不随机）。排序后首尾：`P2R2C0013` … `P2R2C0994`；列表 sha256（对 `"\n".join(sorted_ids)` UTF-8 字节）：`dd1cf4c6090be4719d6cea558a931f55338688cc89ec1ee7d3a05804ea0a7cc4`。
- **单条布局**（与 `p2r2_build_relation_prompts.py` 完全同构，可直接复用其 parser 与行切分）：

```
===== P2R2C0013 =====
[TITLE1] <A_title>
[TEXT1]
<A_text>

[TITLE2] <B_title>
[TEXT2]
<B_text>
```

- 文件 = `HEAD` + 8 批各自的 `"\n".join(rows)`；建议输出到 `p2r2_authorability_prompts/p2r2_authorability_prompt_{1..8}.md`，meta 记录：`n_items=113, batch_size=15, n_batches=8, prompt_head_sha256, input_pair_ids_sha256, source_files=[p2r2_relation_sample.json, p2r2_relation_sample_expand.json], excluded_pilot24_sha256`。
- **不要放进 prompt 的字段**：`related`、`connection`、`reason`（relation judge 输出）、`topic_batches`、`cos`、`shared_acronyms`、`prefilter_sources`、旧 pilot 的 `pid`/author 结果/语义审计结果。防止锚定与泄漏。
- **解析校验（fail-closed）**：
  1. 每批回复只取一个 ```` ```json ```` 块；JSON 必须能 parse。
  2. 恰好 15（末批 8）个对象；`pair_id` 集合与该批输入集合**相等**（无缺失/重复/多余/改写）；顺序与输入一致。
  3. 每对象键恰好为 `{"pair_id","authorable","reason"}` 且顺序固定；`authorable` 严格 `bool`（`type(x) is bool`）；`reason` 为 `str`、长度 ≤50（按 Unicode 字符）、无 `\n`。
  4. 任一批解析失败/缺项 → 仅重发该批（或仅缺项）**一次**；仍缺 → 记 `missing` 并 **Stop**（不得把缺失默认为 false 后静默继续；relation judge 本次为 480/480、missing=0，这里没有理由接受缺失）。schema 违规率单独入账，不得与 authorable=false 混记。

---

## 3. 确定性抽样与闸门规则（建议写入 P2R-3 新预注册）

### 3.1 集合定义（先验证，再往下）
- `P_yes = {k : relation_results_all[k].related is True}` → |P_yes| = 137。
- `OLD24 = {x.pair_id for x in p2r2_pilot_pairs24.json}` → 已核对 24/24 ∈ P_yes。
- `R = P_yes \ OLD24` → |R| = **113**（pair 与 OLD24 重叠 = 0）；sha256 见 §2。
- 对 R 全量跑 §1 预筛 → `A = {k ∈ R : authorable == true}`；`N_A = |A|`。

### 3.2 闸门（按顺序，任一失败即 Stop；不补样、不替换、不事后降门槛）
1. **解析门**：113/113 完整、schema 全合规、`missing == 0`。否则 Stop/重试一次后 Stop。
2. **已知坏样本自证（建议，只读，不计入 113 池）**：冻结 prompt 后在旧 24 上跑一遍：要求 `PP02/PP06/PP17` 全部 `authorable=false`（3/3），且记录 `PP03` 与 20 条已知 authorable 的通过数。若 3 个已知 author-unusable 漏 ≥2 → Stop 并报告预筛未对齐（不得直接拿它筛 113 后当"预筛已生效"）。若据此修改 prompt → 视为 tuning：重算 hash、旧 24 不再作 held-out。
3. **容量门**：`N_A ≥ G`。`G` 必须在**看到预筛结果之前**在预注册写死；见 §4.2 的取值风险：
   - 若沿用报告 §7.2 的 `G = 96`：接受约 62%（按 pilot 83.3% 率）的 Stop 风险；建议同时准备好"扩 relation 池"的预案（从剩余 788 候选池按新 seed 再抽/再判，仍旧 prompt + 新 prereg），而不是事后降低 96。
   - 或在新预注册中改为 `G = 72`（= 3×24，留 ≥50% 余量）；113 条下即使真实率跌到 75%，P(|A|≥72)≈0.997。无论 G 取何值，**都必须同时过第 4 步的可抽样检**，否则 Stop。
   - ⚠ 不可把"关系 yes 池 137"里的旧 24 也算进 N_A 来凑 96 后又从 113 抽样：那会让"池容量 ≥96"与"可抽样池"不一致；若要用旧 24 凑池，必须在 prereg 明说并另行论证抽样池覆盖。
4. **可抽样检（doc-disjoint 24）**：下节贪心必须恰好产出 24 对；不足 24 → Stop（不重复抽、不换 seed、不人工挑选）。
5. **抽取后不再做任何"作者弃题就顺延下一对"的补样**：author usable/invalid、语义审计、Compare veto 按原 Gate 对固定 24 条判；失败就 Stop/记录，不补样。

### 3.3 抽样算法（固定 seed、固定顺序、可复算）
```
SEED   = 20261230        # 新 seed，须与新预注册一致；与旧 20261226/29/27/28 均不同
K      = 24
used   = set()
chosen = []
order  = sorted(A)                       # 字典序升序，canonical
random.Random(SEED).shuffle(order)       # Python Mersenne Twister，stdlib 稳定
for k in order:
    a, b = docA[k], docB[k]
    if a in used or b in used: continue
    chosen.append(k); used.add(a); used.add(b)
    if len(chosen) == K: break
if len(chosen) < K: STOP                 # fail-closed；不换 seed、不重抽
pid 按 chosen 接受顺序赋 PP01..PP24
```
- 产物：`p2r2_p3_pairs24.json`，每条含 `{pid, pair_id, A_doc, B_doc, accept_rank, authorable_reason, seed}` + `meta {N_A, G, SEED, input_pairs_sha256, prompt_head_sha256, chosen_docs_sha256, overlap_with_old24_docs}`。
- **doc-disjoint 定义为新 24 内部 48 个 doc 互异**（与 P2R-2 pilot 同口径）。**不要求**与旧 P2R-2 pilot 的 48 doc 互异：68/113 条触及旧 pilot doc，若排除则只剩 45 条、贪心容量 26–30 且与 96 容量门互斥；新 24 与旧 24 的 doc 重叠应**确定性计算并披露**（模拟期望约 14–15/48，范围约 8–22，仅为规划参考，实际以固定 seed 结果为准），口径同 P2R-2 对旧 P2R pilot 的披露方式。
- 建议保留 `A` 的完整列表（含 false 的 reason 与类别码分布）和 2×2 列联表 `prefilter(±) × author usable(±)`（在新 24 上），用于事后核验预筛精度/召回；不据此在 P2R-3 内调 prompt。

---

## 4. 容量与风险算术（已复算，非转述）

### 4.1 pilot 基线（来自 `p2r2_pilot_validation.json` + report §3）
| 口径 | 分子/分母 | 率 | 备注 |
|---|---|---|---|
| author 自报 usable | 21/24 | 87.5% | 含 3 个确定性伪影 invalid（PP07/20/23）与 PP03 |
| author usable ∧ both_required | 20/24 | 83.3% | PP03 被独立语义审计判单文可答；若预筛按设计生效，这是最相关的"真 authorable"基线 |
| 确定性 valid 内 both_required | 17/18 | 94.4% | 仅作参考；分母已剔除 3 个伪影 + 3 个 unusable 中的 valid |

### 4.2 113 池上 |A| 的二项分布（用 Python 精确求和复算）
| 真实率假设 | E[|A|] | P(≥72) | P(≥80) | P(≥90) | P(≥96) |
|---|---|---|---|---|---|
| 83.3% (20/24) | 94.2 | 1.000 | 1.000 | 0.879 | **0.378** |
| 87.5% (21/24) | 98.9 | 1.000 | 1.000 | 0.994 | 0.833 |
| 75.0% | 84.8 | 0.997 | 0.872 | 0.151 | 0.007 |

结论：`G=96` 对 113 条是一个**紧到会被抽样噪声击穿**的门槛；`G=72` 则稳健且与"能抽出 24 对"的实质要求匹配（见 §4.3）。注：这是把 pilot rate 外推到 113 池的**推断**（未对 113 实测）；113 条中框架/工具包/综述/基准型组合从标题看偏多，真实率更可能 ≤83%。

### 4.3 doc-disjoint 容量模拟（300 次随机子集 × 随机 seed；Python 复算）
| authorable 子集大小 m | 贪心容量 min / 中位 | P(容量 ≥24) | 与旧 pilot 48 doc 重叠均值（新 24 的 48 doc 中） |
|---|---|---|---|
| 72 | 27 / 34 | 1.000 | ~14.5（8–19） |
| 80 | 28 / 36 | 1.000 | ~14.4（9–20） |
| 90 | 33 / 38 | 1.000 | ~14.5（9–20） |
| 96 | 34 / 39 | 1.000 | ~14.5（10–19） |
| 113（全池） | 38 / 42 | 1.000 | ~14.7（9–22） |

固定 `SEED=20261230` 对全 113 池：贪心容量 44。剔除旧 pilot doc 的 45 条候选：贪心容量 26–30（中位 29），若再要求 authorable，几乎必然不足 24。

---

## 5. 边界与不能声称的事
- 本预筛是 **LLM judge 的 prefilter**，不是 ground truth；它只能降低 pair 级不可出题率，**不保证** author v4 的 usable ≥22、invalid ≤2，也不替代独立语义审计与 Compare veto（PP03 型"单文可答"仍可能在 author 端漏出，需 Compare 保留硬 veto）。
- 本预筛**不能修**报告 §4 的确定性验证器伪影（quote 20–120 与 chunk 500/overlap 100 的矛盾、LCS 未遮蔽专名 `ThinkWhenYouNeed`）；那需要另立新预注册（quote raw ≤100 或 N≤80、proper-name masking、known-bad 回归 PP07/PP23/PP20/PP03）。
- 未运行：本文件中的 113 池统计（数量、doc 数、重叠、容量模拟、二项概率）均由上述 JSON 复算；**预筛在 113 或旧 24 上均未实际调用模型**，任何"预期通过率"均为外推，不是实测。
- 不修改既有文件；本设计需在新 prereg 中登记 `prompt_head_sha256`、`SEED`、`G`、批数与 `input_pair_ids_sha256` 后，再运行。
