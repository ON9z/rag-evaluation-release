# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是出题人。下面每条给出两段互不相关的技术文档摘录（文本1、文本2）。请为每条写一个自然、自包含的简体中文问题，必须同时依赖两段摘录中的具体事实才能完整回答。
> 
> 规则：
> 1) 只依据给出的文本，不引入外部知识。
> 2) 问题是给不知道有这两段材料的人读的：不要出现条目编号、文本1/文本2、A/B、第一段/第二段、材料/原文等指代。
> 3) 问题可以是一个复合问句，也可以是自然的两个分句；不要为了凑格式而机械拆成两个独立子问。
> 4) quote1 必须逐字连续复制自文本1，quote2 必须逐字连续复制自文本2；可忽略空白与换行差异；复制后去除空白为 20–120 个 Unicode 字符；不得拼贴、改写或补标点（原文自带的省略号可以保留）。
> 5) 问题不要整段包含 quote；用自然语言重述，必要的数字、专有名词可以保留；与任一原文的连续重合尽量不超过 15 字符。
> 6) 若某条无法写出同时依赖两段文本的可核验问题，设 usable=false 并在 reason 说明。
> 7) 只输出一个 JSON 数组，不要输出任何解释、审阅、代码块之外文字或代码。每条对象：
> {"pid":"B001","usable":true,"query":"...","answer":"...","quote1":"...","quote2":"..."}
> 
> 
> 下面是本批源文本：
> 
> ===== B015 =====
> [文本1]
> 接触 key**。DeepSeek 已实测支持 CORS。其他端点需把 origin 加进
> `FINAGENT_LLM_CONNECT_SRC`，否则会被 CSP 拦截（页面提示改用运营者 key）。
> 
> 模型 key 说明：`/api/v1/builder/llm` 由服务端转发到模型服务商，
> 浏览器只拿到草稿 JSON；key 不写进响应、日志或 `/healthz`
> （启动诊断只报 `llm_key_present: true/false`）。删掉该变量并重启后，
> 接口返回 503，手动草稿工坊不受影响。
> [文本2]
> 特征（qfq 价格隔离）、PE/PB/finance_pit/资金流运行时硬校验失败即隔离报错、8GB吞吐/峰值先测、manifest补数据hash/split/seed/tokenizer/precision；首要动作：先冻结数据血缘/分组泄漏审计/盲测样本量核算，再训练。
> - **Freeze v1.3**：`_v2_freeze_1_3.json` supersedes v1.2（split_v2、D1、step_records、cot_raw、ds_clean/raw、eval prereg、pit map、contamination、compliance hashes + stats snapshot）。
> 
> ===== B016 =====
> [文本1]
> ```
> ⭐ §13.13 ✗ 结论措辞 ✗：⭐ 未过门槛 ⇒ ⭐「⭐ 未检出 ⭐」＋ ⭐ **必须同报 MDE** ✗
> ⭐ §13.15 ✗ 污染探针 ✗：⭐ 新数据源 ⇒ ⭐ 必配"⭐ 机理上符号必然 ⭐"的判据 ✗ ＋ ⭐ 时区／标签三问 ✓
> ⭐ §13.16 ✗ 测量自检 ✗：⭐ `std(信号)<1e-8`／⭐ `corr` 为 nan／⭐ 系数恰 0.000 ⇒ ⭐ **中止报「⭐ 尺子坏 ⭐」** ✗
> ⭐ §13.17 ✗ 常规预检两件 ✗：⭐ 引号预检器 ＋ ⭐ 研究脚本静态审计 ✓
> ⭐ §13.18 ✗ **闸的双向验证** ✗：⭐ 每道闸必须在【真／假】两态各验一次 ✗
> ⭐⭐ §13.19 ✗ **⛔ 别另写尺子** ✗（⭐ 本窗口**最贵的错** ✗）：⭐ 仓库已有正确实现 ⇒ ⭐ **跑那唯一一处** ✗、
>    ⛔ 不重新推导 ✗（⭐ 代价 ✗：⭐ 浪费一轮 ＋ ⭐ 差点让 ⭐ **t=−18** ⭐ 的伪影进台账 ✗）✓
> ⭐⭐ §13.20 ✗ **|t| > 5 ⇒ ⭐ 先当「⭐ 尺子坏 ⭐」** ✗：⭐ 本窗口 5 次警报 ✗（⭐ 前视 +9.24 ／ ⭐
> [文本2]
> ⚠ **判决链有三个中间态（⛔ 只看 ㊶ 会漏掉两次翻转）**：`㊷:3033` 把 ㊶ 的 3 行「未判」结案为维持 ⇒「**实测 6 · 半实测 6 · 收线 3 · 部分 1 · 外部 1 − 1 = 16**」；
> `㊸` 真的跑了 (B) 逐数对拍、**红了**（允许集合比预注册宽一个元素 · 分母未冻结）⇒ `:3089` 逐字「算术：实测 **6 → 3**（剩 `设计` · `量化/压缩` · `版本管理`）· 半实测 **6 → 9** ⇒ **3 + 9 + 3 + 1 + 1 − 1 = 16**」；
> `㊹` 当场修好（分母钉 31）并喂了 9 腿 + 7 变异 ⇒ `:3160` 逐字「算术回到 **6 + 6 + 3 + 1 + 1 − 1 = 16**」。
> ⇒ 全文件的面级合计行**只有 3 条**（`:3033` · `:3089` · `:3160`），**最后一条是 `:3160`**；此后各节改的是别的轴（凭证轴 `[计数]`、控制量轴、`§5` 严格 2/16），⛔ 不再改面级判决。
> ⭐ **指针（2026-10-30 追加，⛔ 不改上面任何字）**
> 
> ===== B017 =====
> [文本1]
> One caveat on shape **A**, because it is the row most easily misread. "The reading exists"
> is an existential claim, not an assertion of the number: what is on record for
> safety/guardrails is a *scope* count, and §4.4 declines to assert it as a reading. The face's
> *threshold* variable has no apparatus at all — that is what the census's `NOENTRY` line for
> this face records. The first axis asks the narrower question, *what is still missing on the
> ledger*, and that is why it and the second axis disa
> [文本2]
> ### I4 patch: stable decision ids at the two in-process call sites
> 
> `docs/patches/i4-proposal-decision-key.diff` carries exactly two hunks (one
> per file, one call site each):
> 
> ===== B018 =====
> [文本1]
> 13/s20261012_evalcf7.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_scale71_arm_7b\s20261012` |
> | `logs/tmp/_mc4/_fixture_h2sam/verdict/sam_guard13/s20261013_evalcf5.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_scale71_arm_7b\s20261013` |
> | `logs/tmp/_mc4/_fixture_h2sam/verdict/sam_guard13/s20261013_evalcf6.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_scale71_arm_7b\s20261013` |
> | `logs/tmp/_mc4/_fixture_h2sam/verdict/sam_guard13/s20261013_evalcf7.json` | `C:
> [文本2]
> 陷、⭐ 也能挖出真缺陷** ✗ ✓ |
> | 247 | ⭐⭐ 「⭐ **没数据** ✗」⛔ **≠** 「⭐ **测过为零** ✗」✗ —— ⭐ **档 C 的轴必须复核取数** ✗ | ⭐ 事实（⭐ 2026-10-16 23:2x 本窗 ✗ · ⭐ 一手联网 ✗ · ⭐ 用户已授权 ✗）✗： ⭐ ① ⭐ 三档表把「⭐ **汇率 USDCNY** ✗」记为 ⭐ **档 C** ✗、⭐ 理由 ⭐ **"⭐ 取数失败 ✗"** ✗（⭐ FRED 超时 ／ ⭐ 本地无 FX 表 ／ ⭐ EDB 权限失效 ✗）✗ ⭐ ② ⭐ 而 ⭐ `RESEARCH-R9-FOMC-INSTANT` L57 ⭐ **自己就点名了机理** ✗：「⭐ 汇率（USDCNY）→ ⭐ 贵金属／有色 ｜ ⭐ **计价货币渠道** ｜ ⚠️ 数据待查」✗ ⭐ ③ ⭐ 本窗实测**取得通** ✗：⭐ `ak.currency_boc_sina('美元', …)` ✗ ⇒ ⭐ **(3,193, 6)** ✗ ｜ ⭐ 含 `央行中间价` ✗ ｜ ⭐ **2015-01-29 → 2026-10-16** ✗ ｜ ⭐ 逐年
> 
> ===== B019 =====
> [文本1]
> ### `pretrade.check`：组织层确定性校验
> 
> `execution_trader` 在 `sizer.resolve_price(...)` **之后**、`size_order_with_reason`
> **之前**调用 `src/agent/pretrade.py::check(market_conn, symbol, side, price,
> trade_date) -> (ok, code, detail)`。不通过 ⇒ 写
> `ExecutionReport {success:false, reason:"pretrade:<code>", detail:"..."}`
> 并直接返回，**绝不调用** `gateway_adapter.submit_signal`。券商代码不改（直投
> 通路的校验由券商负责人另做）。
> 
> 判定顺序与码（`detail` 里带原值，便于复核）：
> [文本2]
> xists to report; the status tool will keep reporting it as in progress, and that reading is correct
> for this section's design.
> 
> ===== B020 =====
> [文本1]
> One pre-registered prediction also failed, and is recorded as failed. The definition file wrote,
> before the blind round: 「定义比谓词严 ⇒ 预期出现单向分歧：谓词只按触发词命中，不带 D1 的范围句」
> … 「预期盲标与谓词在 D1 上系统性分歧、且方向单一（谓词假阳）」
> (`OPERATIONAL-DEFINITIONS-zh-20261029.md:26`, verbatim; one sentence elided between the two spans).
> The observed direction is the opposite — the predicate returning `na` where the labeller sees the
> structure: 32 of the 41 D3 records (`[C68]`) and 24 of the 41 D1 records (`[C69]`) — and on the
> positive
> [文本2]
> 有 3 个「实测」面**（`量化/压缩` · `评测/课程` · `持续学习`），加 `设计` 的部分准入。⛔ 两列**不许相减**，也⛔ 不许把准入列的件填进本表第 3 列（那列是 A5 的读数）。
> 
> **训练日志与逐面日志**：`logs/tmp/_mc4/lifecycle_faces_20261030.log`（整表）·
> `logs/tmp/_mc4/lifecycle_faces_perface_20261030.log`（16 条 `--face` 逐条）。
> 
> ---
> 
> ===== B021 =====
> [文本1]
> t ＝ **2.81** ✗ ｜ ⭐ Sharpe_月 ＝ **0.248** ✗ ⇒ ⭐ 反解 ⭐ `N_eff` ＝ **128.1** ✗ ⭐ ⭐ 门槛 ✗：⭐ `|t| ≥ 3.2` ✗ ⇒ ⭐ 需 ⭐ `N_eff ≥ **166.1**` ✗ ⇒ ⭐ 缺口 **38 有效月 ≈ 3.2 年** ✗ ✓ ⭐ ⭐ 另一条路（⭐ Sharpe 路 ✗）✗：⭐ 保持 `N_eff=128` ✗ ⇒ ⭐ 需月频 Sharpe ≥ **0.2827** ✗ ⭐ ＝ ⭐ 年化 **0.979** ✗ ⇒ ⭐ 相对基线 0.860 ⭐ **需提升 13.9%** ✗ ⭐ 敏感度（⭐ 文件实测 ✗）✗：⭐ ＋12% ⇒ t **3.15** ⛔ ｜ ⭐ ＋14% ⇒ t **3.20** ✅ ⇒⭐⭐ ⭐ **临界极窄** ✗ ✓ | ⭐⭐ 为什么「⭐ 再开新维度 ✗」⛔ 不是答案（⭐ 三条 ✗）： ⭐ ① ⭐ 新维度 ⛔ **不改 `N_eff`** ✗ —— ⭐ `N_eff` 由**横截面【月数】**决定 ✗、 ⭐ ⛔ **不是品种数** ✗（⭐ 件里逐字 ✗：「⭐ 加 8 个品种 ⛔
> [文本2]
> What the subsection offers is a demonstration that the instrument can return a negative legibly:
> the criterion preceded the run, the forbidden phrasings were fixed while the outcome was still
> unknown, and no row was added, dropped or reweighted afterwards. An mtime, not a diff, is the
> evidence for that last clause.
> 
> ===== B022 =====
> [文本1]
> ## 6. 域枚举全景表（"等等" = 全域穷举）
> | 域 | 必查项 | 状态 |
> |---|---|---|
> | 1 目标/契约 | 输出契约(schema_version/枚举/排序/空名单)；无 alpha 成功标准=流程/合规/可解释/复现；主指标/δ/功效；非目标；停止条件 | 已入 §1/S0/§12 |
> | 2 信息协议 | open/closed-book；PIT 包版本；双时间戳(公告/入库/修订/statDate/pubDate)；老师知识截止；FinCAD 参数记忆；学生/老师协议一致 | 已入 §2 |
> | 3 老师 | 8 持有期×散户/专业；防作弊；自检(只信重算)；多老师一致/分歧表；老师错误类型 vs 模型快照 vs prompt 版本；API 非确定/缓存/幂等；额度/成本/限流；拒答/幻觉率 | 已有+补 |
> | 4 数据源/合规 | 许可/ToS；隐私/PII（日志脱敏）；MNPI；付费/额度；公告覆盖；数据卡 | manifest 已有；合规补 |
> | 5 金融域 | 交易日历；前/后/不复权+复权因子校验；停牌/复牌；ST/退市/幸存者偏差；
> [文本2]
> ### 8.2 ⛔ 勘误 D-1：「§1.4 引用的『§10 的 P10 诊断』**悬空**」
> 
> ⚠ **一手自核**（⛔ 非转述 §4 旧记录）：预注册**全文只有一处**含 `P10` —— `:56`，
> 逐字「…公告日未分盘前/盘后 ⇒ 全部靠 **§10 的 P10 诊断**」；而 §10 的**输出契约字段清单**
> （`:192-204`）**没有任何 P10 字段**（列出的只有 `benchmark_used` … `pit_audit_pass`）。
> ⇒ ⭐ **§1.4 给那条风险开的缓解措施，在契约里没有对应字段** ⇒ **引用悬空**。
> ⛔ **预注册原文未改一个字**（§13.4 禁事后改预注册；顾问 Q1 逐字：D-1 的源头落点在预注册**但不可碰**，
> 只能勘误留底）。⚠ 功能上最接近它的是第②项错位检查 **d（盘前/盘中/盘后分类）** —— 见 8.3。
> ⭐ **完成判据**（顾问 Q1）：预注册 hash 不变 ✓ ＋ 勘误块写明「§10 无 P10 · §1.4 悬空 · 原文未改」✓。
> 
> ===== B023 =====
> [文本1]
> （⑤ 逐品种：正 26／负 39 · 二项 p 0.9592） ｖｓ `logs/tmp/_fcup_slowcomp_robust.py`（③ 逐品种：正 44／负 24 · 二项 p 0.0103）') |  |
> | 152 | ('**预注册必须配一个「自己会拒绝」的验收器 —— 否则「等样本」迟早会变成「随手先看一眼」，而看一眼就污染了**。背景：本窗立了两份预注册（`H-SLOWBAND`／`H-MOM120`），检验段都定在 **2026-10-16 之后**（写定时不存在）。风险是：将来任何人（包括我）都会想「先跑一下看看」⇒ 一旦跑过，检验段就**不再是未见样本**。处方（本窗已落地）：`logs/tmp/_fcup_prereg_run.py --which slowband|mom120` —— ① ⭐ 检验段 < 60 日 ⇒ **rc=3**、⭐ 打印「⭐ **未判定** ✗」＋ ⭐ 一句「⭐ ⛔ 本次运行**不产生任何数** ⇒ 检验段保持干净 ✗」** 就退出 ⇒ ⭐ **连一个统计量都不给** ✗；② 尺子坏（std ≤ 0 ／ nan）⇒ **rc=4*
> [文本2]
> 判据成立（D1 43/96 vs D0 19/96 …）；对老师 51/96 落后 8 题`，D2 是同序列的下一臂；
> - D2 落地会**改写这一面的读法** ⇒ 现在填任何数都是在替 D2 预判。
> 
> ⚠ **一处编号歧义，我做了选择并写在这里**：本仓「D2」至少有两套编号 ——
> ① **训练臂** `D0/D1/D2/D3…`（`scripts/mc4_arm_index.py` / `r2_d2_20261029` 链）；
> ② **马拉松已知坏行** `D2/D12`（`_a5_knownbad.md:313`，它映射到 `评测/课程`）。
> 本表按 ① 理解，只把 `蒸馏` 标 PENDING-D2。
> 若指的是 ②，则 `评测/课程` 也要标 —— 那一行现在是 `RUNTIME-BLOCKED`（缺数据），不是 D2 引起的。
> 
> ---
> 
> ===== B024 =====
> [文本1]
> ### 4.2 三个「分数不等于能力」的读数（只报不判，每次重生成都要看）
> 
> 「换一批题」只保证了**不重复**，不保证**难**。一个模型即使完全不会算，也有两条免费通路能把分数推高；
> 第三条则检验「难度」这个旋钮是不是空转。它们不进判决，但必须被量出来，
> 否则「学生赢了」可能只是这三条里的一条走通了。
> 
> **① 常量作答基线**（`exam_v4_gate.py` 的 `check_quality`）
> 每个构念内取众数答案，全卷按众数作答能得多少分。实测 **31/384 = 0.081**，
> 最高的两个构念 `S3_table` 与 `S4_count` 各 **0.167**（众数分别是 `0` 和 `21`，各 8/48）。
> ⇒ 一个从不计算的模型在这些构念上能拿 1/6 的分；所以**这两个构念上的胜利必须配上「远超 0.167」**才说明会算。
> [文本2]
> 而其 `close-all timeout=120` **未动** ✗ ⇒⭐⭐ ⭐ **18 次重试预算不变** ⇒ ⭐ 安全余量**未被削弱** ✓ |
> | 193 | ⭐ 入场可用**两次挂单** ✗、⭐ 止损轮询 **5 秒** ✗ —— ⭐ 参数默认值决定这两件 ✗ | ⭐ 事实（⭐ 2026-10-16 逐行现读 ✗ · ⭐ 只读 ✗）✗： ⭐ ① ⭐ `_fcup_exec.py` L39 ⭐ `POLL = 5` ✗ ⇒ ⭐ 持仓期风控**每 5 秒**轮询一次报价 ✗ ⭐ ② ⭐ L143 ⭐ `--wait-s` default **90** ✗（⭐ 被动限价最多等 90 秒 ✗）✗ ⭐ ③ ⭐ L144 ⭐ `--reprice` default **1** ✗（⭐ 允许改价 1 次 ✗）✗ ⭐ ⇒ ⭐ L211 ⭐ `for attempt in range(a.reprice + 1):` ✗ ⇒⭐⭐ ⭐ **最多 2 次挂单** ✓ ⭐ ④ ⭐ 会话命令行**只给** ✗：`--symbol` ／ `--side` ／ `--volume` ／ `--sto
> 
> ===== B025 =====
> [文本1]
> （85,700 vs 85,700） |
> | ③ V2 重算 vs 落盘 `max_abs_diff` | **0.000e+00** ✓（7 个字段全 0） |
> | ③ V1 重算 vs 落盘 `max_abs_diff` | **0.000e+00** ✓ |
> | CSV 行数 | **18,190** = 5 ×（V2 `n_days` 1,785 + V1 `n_days` 1,853）✓ |
> [文本2]
> ## 13 ⛔ 不做的（预先声明）
> 
> 1. ⛔ **不改因子框架加载层**（`[①]` 明确不选「只改加载层」：污染全部因子 + PIT 前视 + 两套实现分叉）
>    ⇒ **只写独立事件研究脚本**。
> 2. ⛔ **不用 `stocks.is_st`**（死列，`[我]` 实测无一个 1）。
> 3. ⛔ **不删样本不报**：V1/V2/V3 三版必须都出现在输出里。
> 4. ⛔ **不在看到结果后改本文件**（要改 ⇒ 另开 `-r2` 并声明是否已看结果）。
> 5. ⛔ **不把「[②] 的 placebo 不 ≈ 0」当小事** —— 那是**停下**信号，不是「继续但注一笔」。
> 
> ---
> 
> ===== B026 =====
> [文本1]
> ### 29.6 边界
> 
> - ⛔ 本节**没有**改语料 / 判据 / 冻结件，⛔ 未开 GPU；`rat_r1` / `rat_v6` 两个 tag **尚未落盘**（目录不存在）。
> - ⚠ 29.1 的路径已按 `_eval_magnet_arm.py:99-100` **逐字核对**（`f"s{a.seed}_{a.tag}_{Path(a.arm).name}"`）：
>   `--seed 20261019 --arm …/arms_L0_rat --tag rat_r1` ⇒ `logs/tmp/_mc4/_raw/s20261019_rat_r1_arms_L0_rat/details_raw.jsonl`。
>   ⛔ 仍**未实跑**；跑后以实际落盘为准。已核：该 tag 的 `_ruler_runs/*rat*` 与 `_raw/*rat*` **都不存在** ⇒ 不会被 `:94` 静默 skip。
> [文本2]
> ys=1, end_date=<上一交易日>)` 并读
>    `days[0]["clean"]`。上一交易日由注入日历经 `is_trading_day` 回退求得；
>    窗口覆盖该日时按该日武装处理成交（`allow_live_fills`，与 21:10 gate 一致），
>    窗口未覆盖（例如今天才武装）则该日的成交仍算 unclean。
> 
> ===== B027 =====
> [文本1]
> ### 重放注意
> 
> 步骤编号按 `SYNC_STEPS` 的声明顺序顺移：`preopen` 由 8 步变 9 步、`decision`
> 由 5 步变 6 步。对**改动前已部分跑过**的历史日期做 `--date` 重放，会与既往
> append-only 规则下的历史日期一样出现编号错位 —— 按 agent 名查状态，不要写死
> `step_no`。
> [文本2]
> ` 解析 ✗：⭐ `C:/Users/<USER>\AppData\Local\Microsoft\WindowsApps\python.exe` ✗ ⭐ ⭐ 真身 ✗：⭐ `C:/Users/<USER>\AppData\Local\Python\pythoncore-3.14-64\python.exe` ✗ ⭐ ⭐ 版本 ✗：⭐ **3.14.6** ✗ ⇒⭐⭐ ⭐ ⛔ **不是桩解释器** ✗、⭐ 是**真解释器** ✓ ⭐ ② ⭐ 它的库 ✗：⭐ **numpy 2.5.0 ✅** ｜ ⭐ **pandas ❌ 无** ✗ ⭐ ⭐ Python311 ✗：⭐ numpy **2.4.6** ｜ ⭐ pandas **3.0.5** ✗ ✓ ⭐⭐ 两处**自我更正** ✗（⭐ 照实 ✗）✗： ⭐ ⭐ ① ⭐ 我此前称它"⭐ WindowsApps **桩** ✗" ✗ ⇒ ⛔ **不准确** ✗ ⇒ ⭐ 真因是 ⭐ **该环境没装 pandas** ✗ ✓ ⭐ ⭐ ② ⭐ 我上轮把 `_fcup_sigma_mad.py`（⭐ 仅 numpy ✗）列为"⭐ ⚠️ 存疑 ✗" ✗ ⇒
> 
> ===== B028 =====
> [文本1]
> ⚠ 两处**非等价**的取舍已写进工具 docstring：本变体**不做 winsorize**（PIT 的 1/99 会形成
>   「参数依赖参数」的链）、且参照系是**过去 12 个月同业**而非**本月同业** ⇒ ⛔ 不主张两者等价。
> [文本2]
> 11:29`** ✗ ✓ ⭐ ③ ⭐ 而缓存**止于 `2026-10-08`** ✗、⭐ 其 mtime ＝ **10-14 01:57:53** ✗ ⇒ ⭐ ⭐ 那次构建时分钟库**只到 10-08** ✗（⭐ 10-13／14 的分钟要等各日 16:30 入库 ✗）✗ ⭐ ⭐ 之后 **⛔ 无人再跑** ✗（⭐ 无定时器 ／ ⭐ 无计划任务 ✗）✗ ✓ ⭐ ④ ⭐ 且 ⭐ 夜盘段**最后可用日是 10-14** ✗ ⇒⭐⭐ ⭐ 重跑会推进到 **10-14** ✗（⭐ ⛔ 不是 10-15 ✗）✓ ⭐⭐ 结论 ✗：⭐ **缓存陈旧 ＝ 手动构建器没人重跑** ✗ ⇒ ⭐ ⛔ **不是坏了** ✗ ✓ ⭐ ⇒ ⭐ 且 ⭐ **重跑即会推进** ✗（⭐ 已用同库同口径试算确认 ✗）✗ ⇒ ⭐ 修复动作**明确且低风险** ✓ ⭐ 规矩 ✗：⭐ 见"⭐ 某产物陈旧 ✗" ⇒ ⭐ 先分三类 ✗： ⭐ ⭐ ① ⭐ 数据源没有（⭐ 查源 ✗）✗ ② ⭐ 数据源有但**产物没重建**（⭐ 查 mtime ／ ⭐ 查有无调度 ✗）✗ ⭐ ⭐ ③ ⭐ 产物重建了但口径错 ✗ ⇒⭐⭐ ⭐ 本件命中

---

## 顾问答复

[
  {
    "pid": "B015",
    "usable": true,
    "query": "在一个同时涉及模型接入和训练数据冻结的上线检查里，删掉模型 key 对应变量并重启后，接口与手动草稿工坊各是什么状态？另外 Freeze v1.3 应由哪个文件取代 v1.2，并包含哪些记录项？",
    "answer": "删除该变量并重启后，接口返回 503，手动草稿工坊不受影响。Freeze v1.3 由 `_v2_freeze_1_3.json` 取代 v1.2，包含 split_v2、D1、step_records、cot_raw、ds_clean/raw、eval prereg、pit map、contamination，以及 compliance hashes 和 stats snapshot。",
    "quote1": "删掉该变量并重启后，接口返回 503，手动草稿工坊不受影响。",
    "quote2": "**Freeze v1.3**：`_v2_freeze_1_3.json` supersedes v1.2"
  },
  {
    "pid": "B016",
    "usable": true,
    "query": "在一次统计复核里，若测得 |t| > 5，按既定规则应先把结果当作什么；同时要追认面级合计，全部记录中只有哪几条行号、最后一条是哪条，且其后回到的算式是什么？",
    "answer": "遇到 |t| > 5 时应先把结果视为“尺子坏”。面级合计记录只有 3 条，分别是 `:3033`、`:3089`、`:3160`，最后一条是 `:3160`；其后回到的算式为 6 + 6 + 3 + 1 + 1 − 1 = 16。",
    "quote1": "**|t| > 5 ⇒ ⭐ 先当「⭐ 尺子坏 ⭐」**",
    "quote2": "全文件的面级合计行**只有 3 条**（`:3033` · `:3089` · `:3160`），**最后一条是 `:3160`**"
  },
  {
    "pid": "B017",
    "usable": true,
    "query": "为什么不能把名为 A 的形态中“读数存在”直接当成某个数值写在案上，其阈值变量在普查中对应什么记录；同时 I4 稳定决策 ID 补丁包含几个 hunk、覆盖多少个进程内调用点？",
    "answer": "“读数存在”只是存在性断言，并不是对数值的断言；安全/护栏在案的是范围计数，§4.4 拒绝把它作为读数，而该面的阈值变量根本没有测量装置，普查用 `NOENTRY` 记录。第一轴只问台账上还缺什么。I4 稳定决策 ID 补丁的 diff 恰有两个 hunk，每个文件一个、每个调用点一个，对应两个进程内调用点。",
    "quote1": "what is on record for\nsafety/guardrails is a *scope* count, and §4.4 declines to assert it as a reading.",
    "quote2": "`docs/patches/i4-proposal-decision-key.diff` carries exactly two hunks (one\nper file, one call site each)"
  },
  {
    "pid": "B018",
    "usable": true,
    "query": "在复核 `sam_guard13` 的 `s20261013_evalcf6.json` 应落到哪个 Windows 目录时，也不能把档 C 的“没数据”等同于“测过为零”：对 USDCNY 重新取数后返回什么形态、含哪项、覆盖到哪段日期？",
    "answer": "`s20261013_evalcf6.json` 对应的 Windows 目录是 `C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_scale71_arm_7b\\s20261013`。档 C 的“没数据”不等于“测过为零”，该轴必须复核取数；USDCNY 被记为档 C 是因取数失败，但复测通过 `ak.currency_boc_sina('美元', …)` 能取得 `(3,193, 6)`，含央行中间价，覆盖 2015-01-29 至 2026-10-16。",
    "quote1": "`C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_scale71_arm_7b\\s20261013`",
    "quote2": "`ak.currency_boc_sina('美元', …)` ✗ ⇒ ⭐ **(3,193, 6)**"
  },
  {
    "pid": "B019",
    "usable": true,
    "query": "预交易校验不通过时，执行报告里的成功标志、原因前缀和 detail 应如何填，会不会继续调用网关提交信号；另外，若状态工具一直把某事项报告为进行中，而该章节设计本就如此，这个读数是否应当视为正确？",
    "answer": "预交易校验失败时，执行报告应写成 `success:false`、`reason:\"pretrade:<code>\"`、`detail:\"...\"`，然后立即返回，绝不调用 `gateway_adapter.submit_signal`。若状态工具持续把事项报告为进行中，而该章节设计本来就如此，那么这个读数应当视为正确。",
    "quote1": "`ExecutionReport {success:false, reason:\"pretrade:<code>\", detail:\"...\"}`",
    "quote2": "the status tool will keep reporting it as in progress, and that reading is correct\nfor this section's design."
  },
  {
    "pid": "B020",
    "usable": true,
    "query": "记录一次未通过的预注册检验时，实际观察到的方向与事先预测哪里相反、D3 与 D1 各有多少条记录表现为谓词给 `na` 而标注者看到了结构；生命周期表里哪些面算“实测”，两列为何不能相减，逐面日志在哪里？",
    "answer": "事先预计的是谓词与标注在 D1 上系统性单向分歧、且为谓词假阳；实际方向相反，是谓词返回 `na` 而标注者看到了结构，D3 有 32/41、D1 有 24/41。三个“实测”面是 `量化/压缩`、`评测/课程`、`持续学习`，另计 `设计` 的部分准入；两列不许相减，也不能把准入列件数填进第三列，因为第三列是 A5 的读数。逐面日志是 `logs/tmp/_mc4/lifecycle_faces_perface_20261030.log`，整表日志是 `logs/tmp/_mc4/lifecycle_faces_20261030.log`。",
    "quote1": "32 of the 41 D3 records (`[C68]`) and 24 of the 41 D1 records (`[C69]`)",
    "quote2": "有 3 个「实测」面**（`量化/压缩` · `评测/课程` · `持续学习`），加 `设计` 的部分准入。"
  },
  {
    "pid": "B021",
    "usable": true,
    "query": "若月度统计只有 t=2.81、月频 Sharpe=0.248，要过 |t|≥3.2 的线还差多少有效月或需把 Sharpe 提到多少，为什么增加品种数不能补缺口；要让一次负向结论仍可清楚复核，运行前后哪些做法必须做到，证明事后未改动用的是什么时间戳证据？",
    "answer": "当前 `N_eff` 反解约 128.1；要满足 |t| ≥ 3.2 需 `N_eff ≥ 166.1`，尚缺 38 个有效月，约 3.2 年。另一条路是保持 `N_eff=128`，此时月频 Sharpe 至少需 0.2827，即年化 0.979，较基线 0.860 提升 13.9%；增加品种数不能补缺口，因为 `N_eff` 由横截面月数决定，不是品种数。可审计地呈现负向结果还要求判据先于运行确定、禁用措辞在结果未知时固定、事后不得增删或重加权任何行；证明最后一点靠 mtime，而不是 diff。",
    "quote1": "`N_eff ≥ **166.1**` ✗ ⇒ ⭐ 缺口 **38 有效月 ≈ 3.2 年**",
    "quote2": "the criterion preceded the run, the forbidden phrasings were fixed while the outcome was still\nunknown"
  },
  {
    "pid": "B022",
    "usable": true,
    "query": "域枚举的金融域必查项里，交易日历之外还要覆盖哪些与复权、停牌和退市有关的内容；核对预注册中公告日未分盘前盘后的风险时，为何说所引用的 P10 诊断悬空，最接近的替代检查是什么，勘误时能否改预注册文字？",
    "answer": "金融域必查项包括交易日历、前/后/不复权及复权因子校验、停牌/复牌、ST/退市/幸存者偏差等。预注册只有一处提到 §10 的 P10 诊断，但 §10 输出契约字段清单没有任何 P10 字段，只列出 `benchmark_used` 等至 `pit_audit_pass` 的字段，所以该缓解措施在契约里没有对应字段、引用悬空；最接近的是盘前/盘中/盘后分类检查。预注册不能改字，只能勘误留底，并要求 hash 不变及勘误块说明 §10 无 P10、§1.4 悬空且预注册未改。",
    "quote1": "交易日历；前/后/不复权+复权因子校验；停牌/复牌；ST/退市/幸存者偏差",
    "quote2": "§10 的**输出契约字段清单**\n（`:192-204`）**没有任何 P10 字段**"
  },
  {
    "pid": "B023",
    "usable": true,
    "query": "检验段尚不足 60 日时运行预注册验收脚本会发生什么，是否给出统计量；另外面对仓库中 D2 的两套编号，该表按哪一套解释、只把哪个面标为 `PENDING-D2`，若按另一套又涉及哪个面且它当前为何不是由 D2 造成？",
    "answer": "检验段不足 60 日时，脚本返回 `rc=3`，打印“未判定”，并说明本次运行不产生任何数、检验段保持干净，然后退出，连一个统计量都不给。仓库中的 D2 按训练臂 `D0/D1/D2/D3…` 这套理解，只把 `蒸馏` 标为 `PENDING-D2`；若按马拉松已知坏行那套，则 `评测/课程` 也要标，但它目前是缺数据的 `RUNTIME-BLOCKED`，不是 D2 引起。",
    "quote1": "检验段 < 60 日 ⇒ **rc=3**、⭐ 打印「⭐ **未判定** ✗」",
    "quote2": "本表按 ① 理解，只把 `蒸馏` 标 PENDING-D2。"
  },
  {
    "pid": "B024",
    "usable": true,
    "query": "在评估模型是否真的会计算时，常量作答基线全卷能得多少分、`S3_table` 与 `S4_count` 的众数作答各能达到多少，因而这两个构念要超过什么水平才说明会算；在交易执行默认参数下，被动限价最多等多久、最多挂几次、持仓风控多久轮询一次，而 close-all 超时未改又说明重试余量怎样？",
    "answer": "常量众数作答全卷得 31/384 = 0.081；`S3_table` 与 `S4_count` 各可到 0.167，众数分别为 0 和 21、各为 8/48。一个完全不计算的模型在这些构念上能拿 1/6，因此达到这里的胜利必须远超 0.167 才说明会算。执行默认值下，被动限价最多等 90 秒；`reprice` 默认为 1，循环 `range(reprice+1)`，所以最多挂 2 次；持仓风控每 5 秒轮询报价。`close-all timeout=120` 未动，18 次重试预算不变，安全余量没有被削弱。",
    "quote1": "实测 **31/384 = 0.081**，\n最高的两个构念 `S3_table` 与 `S4_count` 各 **0.167**",
    "quote2": "`--wait-s` default **90** ✗（⭐ 被动限价最多等 90 秒 ✗）"
  },
  {
    "pid": "B025",
    "usable": true,
    "query": "核对 V1/V2 落盘结果时，重算与落盘的最大绝对差是多少、CSV 行数怎样由两个版本天数构成；事件研究为何不能只改因子加载层、V1/V2/V3 必须怎样出现，看到结果后若要改文件又有什么限制？",
    "answer": "V2 与 V1 重算对落盘的最大绝对差都是 0.000e+00，V2 的 7 个字段全为 0；CSV 共 18,190 行，等于 5×（V2 的 1,785 天 + V1 的 1,853 天）。事件研究不改因子框架加载层，因为会污染全部因子、带来 PIT 前视和两套实现分叉，因此只写独立事件研究脚本；V1/V2/V3 三版都必须出现在输出里，不得删样本不报；看到结果后若要改文件，需另开 `-r2` 并声明是否已经看过结果。",
    "quote1": "③ V2 重算 vs 落盘 `max_abs_diff` | **0.000e+00** ✓（7 个字段全 0）",
    "quote2": "污染全部因子 + PIT 前视 + 两套实现分叉）\n   ⇒ **只写独立事件研究脚本**。"
  },
  {
    "pid": "B026",
    "usable": true,
    "query": "准备以 seed 20261019、arm 为 `arms_L0_rat`、tag 为 `rat_r1` 运行之前，应预期原始明细落到哪里、相关目录是否已存在或会被静默跳过；同时读取上一交易日数据时，窗口覆盖或未覆盖该日对已武装状态和成交洁净判断分别怎样处理？",
    "answer": "应预期明细落到 `logs/tmp/_mc4/_raw/s20261019_rat_r1_arms_L0_rat/details_raw.jsonl`；`rat_r1` 与 `rat_v6` 目录尚未落盘，且 `_ruler_runs/*rat*` 和 `_raw/*rat*` 都不存在，所以不会被 `:94` 静默跳过，但尚未实跑，跑后以实际落盘为准。上一交易日由注入日历用 `is_trading_day` 回退求得，并读 `days[0][\"clean\"]`；窗口覆盖该日则按该日已武装处理成交，使用 `allow_live_fills`，与 21:10 gate 一致；窗口未覆盖，例如今天才武装，则该日成交仍算 unclean。",
    "quote1": "`logs/tmp/_mc4/_raw/s20261019_rat_r1_arms_L0_rat/details_raw.jsonl`",
    "quote2": "窗口覆盖该日时按该日武装处理成交（`allow_live_fills`，与 21:10 gate 一致），\n   窗口未覆盖（例如今天才武装）则该日的成交仍算 unclean。"
  },
  {
    "pid": "B027",
    "usable": true,
    "query": "用 `--date` 重放改动前已部分跑过的历史日期时，步骤编号应如何查才不会错位，`preopen` 与 `decision` 的步数各变成多少；另外判断 WindowsApps 下的 `python.exe` 是否可用时，它的真身和版本是什么、该环境为何不是缺解释器而是缺什么库，Python311 环境里的 numpy 与 pandas 版本又是什么？",
    "answer": "重放改动前已部分跑过的历史日期，编号会像既往 append-only 历史日期一样错位，因此应按 agent 名查状态，不能写死 `step_no`；此次 `preopen` 由 8 步变 9 步，`decision` 由 5 步变 6 步。WindowsApps 下的 `python.exe` 实际指向 Python 3.14.6，不是桩解释器；该环境有 numpy 2.5.0 但没有 pandas，所以先前称它为桩不准确。Python311 环境则是 numpy 2.4.6、pandas 3.0.5。",
    "quote1": "`preopen` 由 8 步变 9 步、`decision`\n由 5 步变 6 步。",
    "quote2": "它的库 ✗：⭐ **numpy 2.5.0 ✅** ｜ ⭐ **pandas ❌ 无**"
  },
  {
    "pid": "B028",
    "usable": true,
    "query": "确认分钟缓存只是无人重跑而非损坏、并准备重跑后，应预期日期推进到哪一天而不是哪一天；重跑前还要留意工具说明里哪两处不主张等价的取舍，分别涉及缩尾处理和同业参照窗口？",
    "answer": "这份分钟缓存不是坏了，而是手动构建器没人重跑：缓存止于 2026-10-08，构建时分钟库只到该日，且无定时器或计划任务；夜盘最后可用日是 10-14，所以重跑会推进到 10-14，而不会到 10-15，修复明确且低风险。工具说明中的两处非等价取舍是：不做 winsorize，因为 PIT 的 1/99 会形成“参数依赖参数”的链；参照系用过去 12 个月同业，而不是本月同业。",
    "quote1": "本变体**不做 winsorize**（PIT 的 1/99 会形成\n  「参数依赖参数」的链）、且参照系是**过去 12 个月同业**而非**本月同业**",
    "quote2": "且 ⭐ 夜盘段**最后可用日是 10-14** ✗ ⇒⭐⭐ ⭐ 重跑会推进到 **10-14** ✗（⭐ ⛔ 不是 10-15 ✗）"
  }
]
