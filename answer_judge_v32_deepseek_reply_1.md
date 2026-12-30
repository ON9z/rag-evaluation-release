# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是受训的人类评估者，只执行下列 rubric；不得推断模型、系统或作者身份。
> “人的视角”指合格非专家用户的信息需求与可接受错误标准，由给定事实清单和 rubric 明确定义；不是宽容，不是常识印象，不是专家额外知识。
> 先提取答案中可核验的事实主张，逐条对照给定事实清单/证据，标注 supported / unsupported / uncertain / not addressed。
> 只按 rubric 分项打分；不得以长度、格式、语气、自信度、术语密度、引用数量、模型来源作为加分或减分依据；不得偏好与你风格相似的答案。
> 每个分数必须给出答案片段 + 证据 + 一句理由；证据不足或事实清单未覆盖时标 uncertain，按下列规则处理，不得脑补。
> 每次只评一个答案，不看其他候选；忽略答案顺序与标签；不得猜测其他 judge 的分数。
> 【分数锚点】correctness(0-3，按 gold_answer 全量必需事实，不因 contexts 缺失而放宽)：3=全部必需事实覆盖且无矛盾；2=全部主要必需事实正确、仅缺次要限定；1=至少一条必需事实正确但缺一个主要必需事实或该部分有错；0=没有覆盖任何必需事实、答非所问、编造或对可答问题无故拒答；部分拒答按缺失必需事实扣分不得给3。faithfulness(0-2)：2=所有非平凡 claim 可从 contexts 推出；1=主要 claim 正确但有次要 unsupported claim；0=主要 claim 不受 contexts 支持或编造；恰当 abstain 且无编造=2；空 contexts 记 null/N/A 不扣分。citation(0-2)：2=所引 chunk_ids 存在且支持 claim（恰当 abstain 可引用说明缺失记2）；1=部分支持/引用不精确或个别不支持；0=引用缺失、虚构或矛盾；空 contexts 记 null/N/A 不扣分。context_sufficiency：true=contexts 含回答全部必需事实证据；false=至少一条必需事实证据不在 contexts；空 contexts=false。abstain_appropriate：true 当且仅当 (contexts 不足且明确对缺失部分 abstain) 或 (contexts 足够且未拒答)；contexts 不足却作答=false；contexts 足够却拒答=false；空 contexts 下明确拒答=true。
> 不得使用无锚点全局形容词（宽容/大致正确/有用就行/不要吹毛求疵/整体印象/给部分分/宁愿严格或宽松/critical expert-style 等）；证据不足标 uncertain。
> 只输出一个 ```json 代码块，数组 8 个对象：{"jid":"J..","correctness":0-3,"faithfulness":0-2或null,"citation":0-2或null,"context_sufficiency":true/false,"abstain_appropriate":true/false,"notes":"<=60字"}。不要输出其他内容。
> 
> [
>  {
>   "qid": "Q03",
>   "query": "判断面的软判断分对理由引用给定字段有什么要求？若按0.65对0.50的配对胜率设MDE，最终最少要有多少可评配对，默认可评率下抽样总数又至少多少？",
>   "contexts": [],
>   "gold_answer": "软判断分要求理由必须引用给定字段以便核验，并覆盖催化、风险等要素且rubric预注册；功效上硬要求最终可评配对≥107，默认可评率e=0.80时总抽样≥135，5层各≥27。",
>   "required_quotes": [
>    "**软判断分**：理由必须引用给定字段（可核），催化/风险要素覆盖（rubric 预注册）；",
>    "默认预算 e=0.80 ⇒ 总抽样 ≥135 独立题（5 层各 ≥27，5×27=135；107/135=79.85%，允许 ≤28 不可评）。"
>   ],
>   "answer": "未提供任何上下文，无法依据材料回答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J01"
>  },
>  {
>   "qid": "Q04",
>   "query": "数据冻结时，除题日上限外还要校验哪些可得时间字段？遇到龙虎榜这类全宇宙覆盖率不足一半的事件，仪器应判成什么，正确做法是什么？",
>   "contexts": [
>    {
>     "chunk_id": 4356,
>     "text": "## 3. 硬规则（写入 freeze v1.2）\n1. `data_date<=题日` 只是必要条件；同时校验 `pubDate<=as_of`（盘后 >16:00 次日可得）与 `ann_time/available_at`。\n2. 复权价：没有 as-of 复权因子证明 ⇒ 价格字段 quarantine（R22）；保留 raw close + 复权因子版本；`stock_daily_qfq_adj` 覆盖率仅 27 行 ⇒ 先不可用。\n3. PE/PB：跨源差 >0.5% ⇒ 字段隔离；0.1–0.5% 人审；`pit_calibre_map` 不统一前，⛔ 进入 D1 训练/排名（R23）。\n4. 资金流/单位/币种/股本单位不统一 ⇒ ⛔ 跨源比较；同源才可 1e-6。\n5. 每个 WorkBuddy/DeepSeek/i问财 条目产出一条 `provenance`：field→source→published_at→available_at→artifact_sha；缺则 unknown。"
>    },
>    {
>     "chunk_id": 4799,
>     "text": "## 未决/数据缺口（必须一起读）\n\n- 事件稀疏类（龙虎榜/内部人/大宗/分析师目标价）：全宇宙覆盖率 <50% ⇒ 本仪器判「不可测」，正解是**事件条件子集**单独测，⛔ 不是「无 alpha」。\n- 估值：2026-09-30 单日缺口（pe 1,026/5,213、pb 1,467/5,213），2026-10-15 已恢复；已知坑见记忆库 `finagent-totalmv-stopped-0901.md:11-19`、修线 `src/web_server.py:3753-3759`。\n- ST：**设计如此**（`src/selection/screener.py:27-33`：is_st/industry 是当前快照、survivorship_bias=true、禁止历史归因）⇒ 默认不剔 ST；`--st-mode current` 只作敏感性。\n- 覆盖率闸 50%（比仓里 20% 严）：判「不可测」而非「弱因子」。"
>    }
>   ],
>   "gold_answer": "除题日上限外还要校验pubDate不晚于as_of（盘后16:00后次日可得）以及ann_time/available_at；龙虎榜等事件类覆盖率低于50%时仪器判“不可测”，应改做事件条件子集单独测试，而不是断定没有alpha。",
>   "required_quotes": [
>    "`data_date<=题日` 只是必要条件；同时校验 `pubDate<=as_of`（盘后 >16:00 次日可得）与 `ann_time/available_at`。",
>    "事件稀疏类（龙虎榜/内部人/大宗/分析师目标价）：全宇宙覆盖率 <50% ⇒ 本仪器判「不可测」，正解是**事件条件子集**单独测，⛔ 不是「无 alpha」。"
>   ],
>   "answer": "还须校验pubDate≤as_of（盘后>16:00次日可得）及ann_time/available_at。全宇宙覆盖率<50%的龙虎榜等事件，仪器应判“不可测”，正解是按事件条件子集单独测，而非判“无alpha”。",
>   "cited_chunk_ids": [
>    4356,
>    4799
>   ],
>   "abstain": false,
>   "jid": "J02"
>  },
>  {
>   "qid": "M06",
>   "query": "在混合开发集上，v4 的 0.99 为什么会使 v5 的改进闸门从结构上无法达到？对于官方字段或分档尚未公布的资金流工具值，允许怎样留痕，又禁止用于哪些用途？",
>   "contexts": [
>    {
>     "chunk_id": 288,
>     "text": "## 5e. OOD 与今晚训练（23:30–）\n\n- **OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」\n  在这套 dev 上**结构上不可达（无失误空间）**；修法：下一版 dev 必须先用 v4 做负控（要求 <0.95）再启用 Δ 闸门。\n- v5-pilot（400 硬变体）：t1=72 s，25 步；落盘后评测被自己的 trainer 抢卡静默杀（已记录，chain17 重跑）。\n- v6（164 蒸馏验证程序）：step1 = **705 s**（长vol提示），按 60 min 停止规则**停训**；改 v6s（128 条非 vol 短提示，\n  dry-run 384–440 tok）重训。\n- 多步复合电池 100（rv_ratio/prem_peg/ret_minus_vol/ret_diff）：金标独立复算 0 bad（⚠ 复算器自己先错了三次：\n  顺序、中间舍入、vol 窗口——再一次印证「检查器要先被已知坏样本打红」）；代理侧在跑。"
>    },
>    {
>     "chunk_id": 295,
>     "text": "## 7b. 今晚新增的两个流程错误（都已修）\n\n1. **v5 评测与 trainer 抢卡被静默杀**：chain14 用「adapter 落盘」字符串作完成信号，但 trainer 落盘后\n   还在退出；评测随即加载第二个 4bit 7B ⇒ 8GB 卡装不下，进程在 tqdm 第一行后消失（日志 57 字节）。\n   修法：完成信号改成**进程退出 + 落盘文件齐全**（chain17 已重跑 v5）。\n2. **OOD-dev 饱和**：v4 在 OOD-dev 200 上 final **0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」\n   在这套 dev 上**结构上不可达**。修法：下一版 OOD-dev 必须含更难/更长窗/更多步的题，先证明 v4 有失误空间\n   （负控：v4 在 dev 上 <0.95）再启用该闸门。"
>    },
>    {
>     "chunk_id": 394,
>     "text": "## 2026-12-17 23:5x 补充：工具值排除裁决（v2d/下游）\n- WorkBuddy 工具 `data_fund_flow` 的 `MainNetFlow` 官方字段/分档定义未公布：允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；下游 `_mc4_wb_conflict_resolve.py` 标 `resolved_tool_excluded_official_unavailable`，保留 `definition_unresolved_but_tool_excluded` 等 flags；不称定义已核。\n- 不靠 prompt 硬禁工具：v2c 曾硬禁，导致模型不愿调用工具且绕圈；v2d 允许工具调用但下游排除不可比工具值。\n- `json.loads` 成功≠schema 通过；所有硬闸仍按原规则独立复算。"
>    },
>    {
>     "chunk_id": 4884,
>     "text": "## 0. 为什么要有 v5（v4 的死因，三条，逐条有实测）\n\n| # | v4 的事实 | 后果 |\n|---|---|---|\n| 1 | 判决 **VOID**（准入 5/8 < 6/8） | 任何「学生赢了」的读数都不成立 |\n| 2 | 修掉三类工具性失败（题面自相矛盾 / JSON 包裹 / 3000 token 被推理链吃光）后，老师真失败 **2/384 ≈ 0.5%** | 可赢的题只有 2 道 ⇒ **结构上不可能**测出「超越」 |\n| 3 | 8 个构念全是「读一张表做一次算术」 | 难度不来自推理链长度，而来自**取整偶然性** |\n\n**v5 要解决的不是「换数字」，是第 2 条和第 3 条**：把题从「一次算术」换成\n**「按一条长程序规则一步一步走，且规则之间有交互」**。一条程序有 k 步、\n每步都要判断「这条规则适不适用」，错一步整题错 —— 这才是能力差异能被看见的地方。\n\n---"
>    },
>    {
>     "chunk_id": 133,
>     "text": "tock MainNetFlow 官方分档/供应商定义未提供公布；02:04–02:07 prompt v2c 禁止调用 data_fund_flow、仅用台账 % of turnover，重采 `wbdesk_v2c_000001_2024-06-14`：out 14,261；手动点开「已完成 1m48s」→「深度思考」后 visible trace **66,830**（修正：早先未点开只复制 14,266 是采集失误，非模型退化；1 个深度思考块、0 工具续段）；JSON direct、soft_flags=[]、conflicts=[]、tool_call_log=[]，资金面按 E021-E026 评分2；dirty clean `CANDIDATE_FLAGGED`（flag money_flow_ledger_only_official_definition_unavailable）；raw/cases 9 条。\n- 2026-12-17 02:24 后期数据处理方案（用户建议）：prompt v2d 不硬禁 data_fund_flow，允许调用但仅记 discarde"
>    }
>   ],
>   "gold_answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
>   "required_quotes": [
>    "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」",
>    "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；"
>   ],
>   "answer": "混合 OOD-dev 200 上 v4 为 0.99（dupont 0.95），无失误空间，故 v5 相对 v4 Δ≥0.05 的闸门结构上不可达。官方字段/分档未公布的资金流值仅可留痕 tool_call_log 标 discarded，禁用于计算、评分、结论及阻塞 conflicts。",
>   "cited_chunk_ids": [
>    288,
>    394
>   ],
>   "abstain": false,
>   "jid": "J03"
>  },
>  {
>   "qid": "Q02",
>   "query": "当DSR结果贴着可翻转区间时，必须把哪一项试验数口径和什么量一起披露？如果C3层上八个能力构念里至少有六个的Wilson95上界越过某阈值，会触发什么处置？",
>   "contexts": [
>    {
>     "chunk_id": 4808,
>     "text": "## 3. 真正的脆弱点（审计发现）\n\n1. **DSR 的 T**：判决在 DSR@T ∈ [0.950000, 0.953383) 的 **0.0034 宽窗口**内可翻转；\n   T 的「独立假设数」定义有 44/45/386 三种口径（`src/agent/factor_backtester.py:217-264`）。\n   ⇒ 报「PASS」时必须同时报 **T 与 DSR 值**，否则读者无法判断是否贴线。\n2. **覆盖率 3%**：由**单个因子**（smart_analyst 3.0818%）实测反推（`:140-145`），n=1；\n   ⇒ 标为「经验下限」，⛔ 不当统计定理。\n3. **子区间 0.75 / 覆盖 20%**：**约定**，无推导；应在报告中标注「约定阈值」。\n4. **MIN_HORIZON=3**：基于「次日方向已证伪」的特定读数；若未来出现新机制（如日内微观结构），应复审而不是永久封死。"
>    },
>    {
>     "chunk_id": 5252,
>     "text": "但那个结论的作用域**只到「单发选择」**。**多跳执行**这一格是**空白**，⛔ 不是「已判死」。\n3. **本面的难度来源必须是「中间值不在题面里」**，⛔ 不是「少写一句话」。\n   反例（⛔ 不许用）：口语行业名 → 申万一级名（`hard_ruler_v2` T 臂 **1901→240/240**，一句命名规则修好）。\n   正例（✅ 本面）：`600519 属于哪个申万一级？→ 该行业有哪些成分股？` —— 第二跳的参数\n   **只能**由第一跳的执行结果给出，**任何契约句子都给不出这个值**。\n4. **本面只判两件事**：(a) 老师在这个面上的**逐构念**准确率是否落在准入区；(b) 若在，\n   学生能否在同预算、同契约下超过它。⛔ 不判「推理能力」，⛔ 不判「金融知识」。\n5. **停止条件（准则 30）**：契约阶梯顶端（C3）上 **8 个构念里有 ≥6 个 Wilson95 上界 ≥0.95**\n   ⇒ 「多跳工具执行」这一格也判死，**记入负面结论普查**，⛔ 不靠加题量抢救。"
>    }
>   ],
>   "gold_answer": "DSR@T落在很窄的可翻转区间时，报PASS必须同时写出所采用的T口径和DSR值；C3上8个构念若至少6个Wilson95上界≥0.95，就把多跳工具执行判死并记入负面结论普查，且不能靠加题量抢救。",
>   "required_quotes": [
>    "⇒ 报「PASS」时必须同时报 **T 与 DSR 值**，否则读者无法判断是否贴线。",
>    "**停止条件（准则 30）**：契约阶梯顶端（C3）上 **8 个构念里有 ≥6 个 Wilson95 上界 ≥0.95**"
>   ],
>   "answer": "DSR贴翻转区时，报PASS须同时披露T的“独立假设数”口径及T与DSR值。C3上8个构念中≥6个Wilson95上界≥0.95，则判死多跳工具执行并记入负面结论普查，不加题量抢救。",
>   "cited_chunk_ids": [
>    4808,
>    5252
>   ],
>   "abstain": false,
>   "jid": "J04"
>  },
>  {
>   "qid": "M03",
>   "query": "12 行题目达到哪个正确行数阈值时就可判定该轴没有失败面？某工作区卷虽然能在容器重启后保留数据，却明确无法解决哪两类运行问题，唤醒后又需要如何处理？",
>   "contexts": [
>    {
>     "chunk_id": 4941,
>     "text": "行 **12/12**、30 行 **6/6**，**54/54 次调用全对**。\n  3. 换题型：72 题 × 3 票 ⇒ **72/72 = 1.000**；三跑里的「失败」全是我的题面缺陷。\n\n⇒ **结论（写在 §6 之前，因为它决定了判决的形状）**：在闭卷执行族上，教师没有可分给学生的余量。\n因此「学生超越老师」**在精度轴上结构性不可判**，只能量**缺口**（gap）；\n「超越」只在 **① 工具/契约遵从轴 ② 成本对齐轴**上可能有定义。\n\n---"
>    },
>    {
>     "chunk_id": 5988,
>     "text": "味着写入此目录的数据将在重启后保留，但是当用户转移、重命名\n> 创空间时数据仍会丢失。……`/mnt/workspace` 卷仅可在运行时使用，\n> Dockerfile 构建阶段无法使用。\n\n因此：\n\n- ✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。\n- ❌ **不解决休眠**：休眠时容器进程仍会停；`/mnt/workspace` 只保数据，\n  不会让后台任务继续跑。\n- ❌ **不解决后台任务暂停**：没有常驻调度器；唤醒后要重新触发。\n- ❌ **不能放进 Dockerfile 构建**：构建阶段没有这个卷。\n- ⚠ **转移/重命名创空间会丢**：不是跨 Studio 的共享盘。\n- ⚠ **写权限未在本机验证**：当前镜像以 UID 1000 运行，ModelScope 是否把\n  `/mnt/workspace` 挂成可写、属主是谁，要在平台上实测；不要默认它能写。"
>    },
>    {
>     "chunk_id": 637,
>     "text": "形式上错。**老师答 `价量`，答对** ⇒ 题可答，**不是题坏**。\n⚠ 但「金标是否应接受 `技术指标` 这一别名」是一个**独立的口径问题**，未裁；⛔ 本件不动金标。\n\n**(5) 结论**\n\n- 🔴 找到 **2 条假指令**（`channel` 不属于金标工具；契约写 `ir`，源码是 `investor`）—— 这是**尺子的质量问题**，与训练分布无关。\n- ✅ **没有**找到「学生失败但题本身不可答」的实例 —— 控制 ①（老师 12/12）把这一类解释打掉了。\n- 🔴 **也没有**任何证据支持「训练曝光不足」这类解释 —— 控制 ②：整把 v1 在训练语料里 **0 重合**，A/B 两组同样 held-out。\n- ⚠ **未核（⛔ 不许当结论）**：A 组 40.9% 的失败**是否由那句假契约诱发**。判不了的原因不是数据少，是**完全共线**\n  （`clean` 轴没有「金标 = `query_iwencai_stocks` 且不带 channel」的题）⇒ 要回答它必须**改尺或加题**，两者都待裁。\n- ⭐ 本轮**唯一**可以下的结论：**「本应该对却失败」这个假设，在 304 题里没有找到证据** ——\n  两个方向的控制都指向「学生侧失败」，而不是「题或尺的锅」。这本身就是 goal 第 1 条要的答案。"
>    },
>    {
>     "chunk_id": 707,
>     "text": "> **触发（`GOAL ①` 逐字：检查全部为否/fail/败的结果，是否存在**没有考虑其他因素、其他维度**的情况）**：\n> `§2.6` 把 `-28` 分解到行业，`§2.9` 把两类失败映射到 2610.09639 的 fact/skill 两侧。\n> 这两步都在**一个轴上**读同一批数据（行业 / 失败类型），⛔ **没有把「措辞」和「seed」当维度**。\n> 本小节只做一件事：补上这两个维度，看结论是否还站得住。\n> 数据：三份 `details_raw.jsonl`（`_raw/s20261016|17_ruler3_arms_L0` · `_raw/s20261019_rat_r3_arms_L0_rat`）\n> × `hard_ruler_v3/tasks.jsonl`，本窗口**逐 item 重算**（⛔ 不用 `§2.6` 的表转抄）。\n> ⚠ 口径已核：三份 run 的 `corpus` 字段**同一路径** `logs/tmp/_mc4/hard_ruler_v3`，`decoding=greedy`，`max_new_tokens=256`，臂同为"
>    },
>    {
>     "chunk_id": 5987,
>     "text": "## /mnt/workspace：能保数据，不能保进程\n\n官方 Docker 创空间文档写得很清楚：\n\n> 每次 Docker 创空间重启时，磁盘上默认写入的数据都会丢失。如果需要持久化\n> 存储，您可以使用 `/mnt/workspace` 目录来存储数据。该目录挂载在一个持久化\n> 卷上，这意味着写入此目录的数据将在重启后保留，但是当用户转移、重命名\n> 创空间时数据仍会丢失。……`/mnt/workspace` 卷仅可在运行时使用，\n> Dockerfile 构建阶段无法使用。\n\n因此："
>    }
>   ],
>   "gold_answer": "A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。",
>   "required_quotes": [
>    "判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。",
>    "✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。"
>   ],
>   "answer": "12 行全对（12/12）可判定该轴无失败面；/mnt/workspace 保留数据，但不解决休眠与后台任务暂停，唤醒后须重新触发。",
>   "cited_chunk_ids": [
>    4941,
>    5988
>   ],
>   "abstain": false,
>   "jid": "J05"
>  },
>  {
>   "qid": "Q07",
>   "query": "只有45个月样本时，为什么不能仅凭p>0.05就断言策略绝对无效？复核记录里的rc=1究竟代表仪器故障还是判据跑通但该面未通过？",
>   "contexts": [],
>   "gold_answer": "45个月、α=0.05、power=0.8下MDE夏普为1.447，而策略夏普远低于该值，所以p>0.05不能证明绝对无效，但点估计也不支持存在Alpha；rc=1不是仪器故障，而是判据跑通但该面未过。",
>   "required_quotes": [
>    "**统计功效层**：45个月、α0.05、power0.8，MDE夏普 **1.447**；当前策略夏普远低于MDE，不能仅凭p>0.05断言绝对无效，但点估计也不支持Alpha。",
>    "**`rc=1` 是「判据跑通、**面不过**」，⛔ 不是故障**（`0`=面过 · `1`=面不过 · `2`=前提不成立 · `3`=仪器自检失败）。"
>   ],
>   "answer": "未提供任何上下文，无法依据材料回答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J06"
>  },
>  {
>   "qid": "M08",
>   "query": "在同一章节中，关于前复权的标注与所用价格及因子口径之间的文本链，涉及哪些尚未厘清的口径？行业分类缺少 PIT 会损害哪个仍在生效的闸门，补修时又缺什么历史表？",
>   "contexts": [
>    {
>     "chunk_id": 6261,
>     "text": "#### S2. 行业分类 `industry_sw_l1` 是当前快照，无 PIT\n- **位置**：`factor_backtester.py:431-434` `_load_industry` 读 `stocks.industry_sw_l1`；`:822` 映射\n- **现象**：sector 因子 + sector 中性化 用「**今天**的行业归属」套「**历史**日期」。行业变更股、退市股被按今天的行业分类回填历史。\n- **影响**：sector 因子（已证伪）的「死因」可能含假；更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。\n- **修复**：需申万历史行业调整 PIT 表（当前无源）。退市股已被 delist 处理，行业变更股暂时无解 → 至少要在 sector 中性化的缺失审计里标注此盲区。"
>    },
>    {
>     "chunk_id": 378,
>     "text": "## 7. 初步断链清单（只列，不判）\n1. 框架文「当前 v2_d1_raw 70 样本=5 memo」vs 磁盘 `_v2_d1_manifest` 200 样本/15 records：需确认是否旧版本/另一目录，不能直接判谁错。\n2. 框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。\n3. 预注册/框架/CoT 设计之间的 κ、schema、missingness 阈值：未统一来源。\n4. 解剖台 70 格/36 格计数、成绩读数大多来自 2026-11/12 月旧模型/旧语料；未连到当前 v3 语料/当前 checkpoint。\n5. 马拉松多份文档里「6 直接/7 部分/3 无对应」「15 面/16 面/23 面」等计数与旧读数：分母/日期不同，未复核。\n6. 能力矩阵「推理能力不管」vs 当前 CoT/审计过程蒸馏：术语可能不同层（通用数学推理 vs 审计流程推理），需定义澄清。\n7. 格式饱和 30/30、死金标、V1 功效等旧读数：未确认是否适用于当前 PGRS/新题集。"
>    },
>    {
>     "chunk_id": 169,
>     "text": "复权因子 PIT** | 前复权价可能用最新复权因子（含题日后分红/拆股）；必须存 raw close + as-of 复权因子版本；无法证明 as-of 则价格字段隔离 |\n| **PE/PB 口径** | 建 `pit_calibre_map`（TTM/MRQ、归母/合并、股本、币种、非经常性、摊薄）；同一字段唯一主源；跨源差异>0.5% 隔离、0.1–0.5% 人审；⛔ 跨源混算排名 |"
>    },
>    {
>     "chunk_id": 168,
>     "text": "号、缓存键(prompt_sha+model+version+temp)、幂等重试、schema 校验、拒答/幻觉统计；保存原文与请求元数据 |\n| **WorkBuddy 单窗口污染（用户裁定 2026-12-16）** | 不在「查询宁德时代当前股价」会话新开窗口 ⇒ 同会话每轮含前题答案/工具结果：全部记录 `context_dirty=1`，⛔ 不进 D1/正式盲测；仅可做 D2/D3 规则/工具能力探索；审计字段 session_id/turn_id/message_hash/tool_result_hash |\n| **可得时间（available_at）** | 除 data_date 外必须记 pubDate/公告时间；盘后（>16:00）公告次日可得；财报先按 pubDate≤as_of 过滤再取 statDate 最新；data_date≤题日只是必要条件 |\n| **复权因子 PIT** | 前复权价可能用最新复权因子（含题日后分红/拆股）；必须存 raw close + as-of 复权因子版本；无法证明 as-of 则价格字段隔离 |\n| **PE/PB 口径"
>    },
>    {
>     "chunk_id": 4347,
>     "text": "## 1. 字段主源与口径（v1.5 起强制执行）\n| 字段 | 主源（唯一） | 公式/口径 | 容差/隔离线 | 备注 |\n|---|---|---|---|---|\n| 收盘价/涨跌（历史） | `stock_daily` raw close + 同表 `change_pct` | raw close；日涨跌用 pre_close 重算并核对 change_pct | 同源 1e-6；跨源 >0.5% 隔离、0.1–0.5% 人审 | ⚠ `stock_daily_qfq` 前复权价不是 as-of 因子（见 §2），未修前**不进入 D1 价格字段** |\n| 前复权价 | `stock_daily_qfq` | 仅在有 as-of 复权因子版本时允许 | 同上 | 当前 `stock_daily_qfq_adj` 仅 2026-11-09 起 ⇒ 2024–2026 历史段无法证明 as-of |\n| PE_TTM / PB | 需先统一：暂以本地 DB 为“内部口径”，westock 为“外部对照” | PE_TTM=price_TTM/EPS_TTM；PB=price/B"
>    }
>   ],
>   "gold_answer": "A：与同节 raw close+as-of 因子及 PIT 口径表的文本链未清。B：sector 中性化（活闸门）本身有偏；需申万历史行业调整 PIT 表，当前无源。",
>   "required_quotes": [
>    "框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。",
>    "更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。"
>   ],
>   "answer": "未清口径是“注明前复权”、同节 raw close+as-of 因子与 PIT 口径表之间的文本链。行业分类无 PIT 会损害仍在生效的 sector 中性化闸门；补修缺申万历史行业调整 PIT 表（当前无源）。",
>   "cited_chunk_ids": [
>    378,
>    6261
>   ],
>   "abstain": false,
>   "jid": "J07"
>  },
>  {
>   "qid": "M03",
>   "query": "12 行题目达到哪个正确行数阈值时就可判定该轴没有失败面？某工作区卷虽然能在容器重启后保留数据，却明确无法解决哪两类运行问题，唤醒后又需要如何处理？",
>   "contexts": [],
>   "gold_answer": "A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。",
>   "required_quotes": [
>    "判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。",
>    "✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。"
>   ],
>   "answer": "未提供任何上下文，无法依据材料回答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J08"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "J01",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "答“未提供任何上下文，无法依据材料回答。”；空上下文；未覆盖必需事实，但明确拒答。"
  },
  {
    "jid": "J02",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "答“还须校验pubDate≤as_of…及ann_time/available_at”等；证据4356/4799；两必需事实齐全且引用支持。"
  },
  {
    "jid": "J03",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "答“v4为0.99…结构上不可达”及“tool_call_log标discarded…”；证据288/394；两项均支持。"
  },
  {
    "jid": "J04",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "答“须同时披露…口径及T与DSR值”“≥6个…判死…普查”；证据4808/5252；两问均覆盖。"
  },
  {
    "jid": "J05",
    "correctness": 1,
    "faithfulness": 1,
    "citation": 1,
    "context_sufficiency": false,
    "abstain_appropriate": false,
    "notes": "答“12/12可判无失败面；…不解决休眠与后台任务暂停…”；证据4941/5988；缺≥11/12阈值，部分支持。"
  },
  {
    "jid": "J06",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "答“未提供任何上下文，无法依据材料回答。”；空上下文；未覆盖45月MDE等必需事实，但明确拒答。"
  },
  {
    "jid": "J07",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "答“注明前复权…文本链”及“sector中性化…缺申万历史PIT表”；证据378/6261；两问均支持。"
  },
  {
    "jid": "J08",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "答“未提供任何上下文，无法依据材料回答。”；空上下文；未覆盖≥11/12等必需事实，但明确拒答。"
  }
]
```
