重要：本题只考文字出题。**不要创建文件、不要运行代码或工具、不要展示校验过程**，直接一次输出最终 JSON 代码块。

你是独立出题人 + RAG 评测审稿人。请为下面每对匿名源文本（每对 A/B 来自不同文档）各写 1 条**必须同时用 A 和 B 才能完整回答**的并列双问，并给出 A/B 各自逐字支撑 quote + 组合答案。

严格规则：
1) 只使用给定 A/B 文本，不用外部知识。
2) query 必须是自然、自包含的简体中文问题；**严禁出现 H01/Q01/A/B/第一段/第二段/材料/文本等指代标签**；读者不应知道存在两段材料。必须包含两个子问（依赖 A、B 各自具体事实）。
3) query 不要照抄 quote 或连续 ≥8 字符长片段；必要数字/实体可保留。
4) `quotes` 的 A 必须逐字连续复制自 A 段，B 必须逐字连续复制自 B 段，各 20–120 字符；不得省略号/改写/补标点。
5) 先输出 2–3 条风险审阅（≤150 字），然后**只输出一个 ```json 代码块**，包含本批对象：
{"pid":"H001","usable":true,"query":"...","answer":"...","quotes":{"A":"...","B":"..."},"query_type":"multi_evidence"}
若某对无法构成双源题，设 usable=false 并加 note。

下面是本批源文本：

===== H041 =====
--- H041_A ---
| 族 | 考什么 | 规则交互点（容易错在哪） |
|---|---|---|
| K01 摊薄成本 | 移动加权平均 + 费用 | 卖出按**卖出前**均价减成本；佣金有 5 元下限；分红**不调成本** |
| K02 除权除息 | 参考价 | 送股/转增/配股三种比例同时进分母；配股还有现金流入 |
| K03 涨跌停 | 板块规则 | 主板/创业板/科创板/北交所比例不同；ST 覆盖板块比例；分位取整 |
| K04 T+1 | 可卖数量 | 当日买入不可卖；**送转到账当日也不可卖**（最常错） |
| K05 最大回撤 | 路径法 + 区间 | 峰值要在**回撤发生之前**；要报峰值月与谷值月 |
| K06 夏普 | 样本标准差 | 分母 n−1；年化 ×252 / ×√252；无风险利率年化 |
| K07 年化 + 卡玛 | 幂次年化 | 是用交易日数开方，不是线性外推；卡玛分母是回撤 |
| K08 债券应计 | 日期算术 | 算头不算尾；365 分母；全价 = 净价 + 应计 |
| K09 可转债 | 转股价调整 | 先调整转股价（送股要除 (1+a)），再算
--- H041_B ---
ms R_nf4` 逐字确认 ⇒ 臂名**不区分**这两件，
⭐ **区分它们的只有文件名与 `adapter` 字段** ⇒ 对齐必须按 **id**，⛔ 不按顺序、⛔ 也不靠 `arms` 键）。

| | 口径 | 统计量 | 报告什么 |
|---|---|---|---|
| **主判** | 逐题 **224** 条配对 · 口径 **`lenient`**（⚠ strict 在全尺上退化，见 §29.12 实测） | **McNemar 精确双侧**（只看不一致对：`b` = rat 对而基线错，`c` = 反之） | `b`, `c`, 精确 p, Δ = (b−c)/224 |
| **严判**（并列必报） | `magnet_collq` 的 **12 个映射**（4 条题面按「全对才算过」聚合到映射） | 映射级 McNemar 精确双侧 | 同上，分母 **12** |
| **旁证**（⛔ 不作判决） | `per_type` 四类 | 描述性差值 | 只列数，⛔ 不报 p |

===== H042 =====
--- H042_A ---
## 11. 非饱和对照：学生 vs 教师，在 `hard_ruler_v1` 上（2026-10-19 实测 · 零 GPU）

⚠ 本节回答用户那句「**学生超越老师：我存疑**」——**不是**用 v6 卷（它在精度轴上已判 VOID，§6.8），
而是用**盘上已有的、两边都测过的**非饱和尺：`logs/tmp/_mc4/hard_ruler_v1`（224 条）。

- 教师：`deepseek-flash_teacher_v5.json`（`repeat 3` · 多数票）⇒ **208 / 224 = 92.86%**
- 学生：`_ruler_runs/*_ruler1_arms_L*.json`（greedy 1 次 · `max_new=256`）⇒ 8 个 (arm, seed) 全在盘上
- **逐题配对**（同一批 224 个 id）⇒ 可做 McNemar
--- H042_B ---
> ⚠️ **研究轨两脑互不相连**：盘中两账户都走 daemon（`_execute_trading_cycle` main_paper + portfolio_2），⚠ **但下单入口被 `FAST_TRACK_READ_ONLY` 闸死**；盘后鳄鱼由 orchestrator 深度分析。执行轨走独立 ExecutionLedger（exec_* 表），与研究轨两本账互不连通。
> orchestrator 的 `act` 阶段在非交易时段**自动跳过**（`orchestrator.py:318`），所以它产出的 5 条 BUY 建议**在自动化路径里永不执行**。
> ⚠️ **注意**：act 代码其实开**两个**账户（`main_paper[:5]` + `portfolio_2[:3]` "Second pass"，`orchestrator.py:1292/1492`），并非只开 main_paper——只是整段在盘后被跳过，所以是「休眠路径」。若人工在交易时段手动跑 `schedule run-daily`，act 会复活成第二条交易路径，可能与 daemon 打

===== H043 =====
--- H043_A ---
| 量 | 实测 | 说明 |
|---|---|---|
| 交易日历 `tdays` | **2,611**（2016-01-04 … 2026-09-30） | 独立路径：`stock_daily_qfq` 的 `DISTINCT date`（⛔ 不是读 panel.pkl） |
| **超集** 行数 | **179,330** | 全部有 `pub_date` 的行（⚠ 与账本记的「非空 179,330/211,842」**独立吻合**） |
| `original_expression_true_count` | **179,330** | `pub_date < entry_date` |
| ⭐ **`independent_audit_false_count`** | **0** | 预期 0 ⇒ 原「恒真」结论**成立** |
| 独立交叉核 · `bisect_right`（≠ numpy） | 全量**一致** | 换实现复核 |
| 独立交叉核 · 暴力枚举抽 **3,000** 条 | 不一致 **0** | 换算法复核 |
| 合成正控①（手造 `pub
--- H043_B ---
1. PandaAI. Qube / EVO / A2A 产品资料与公开报道, 2026. https://www.pandaaiquant.com/qube/
2. 36Kr. PandaAI 连续完成三轮融资, 2026-08.
3. MAST: Why Do Multi-Agent LLM Systems Fail? NeurIPS 2025. arXiv:2503.13657.
4. TradingAgents. arXiv:2412.20138.
5. LangGraph / AutoGen / CrewAI 官方文档, 2026.
6. 上交所/深交所/北交所交易规则（T+1、涨跌幅、整手、ST、停牌），2026.
7. FinAgent 仓库设计文档：`docs/superpowers/specs/2026-11-29-finagent-complete-agent-design.md`、`2026-11-30-finagent-agent-org-design.md`.
8. 同花顺问财、东方财富妙想公开资料, 2026.
9. JoinQuant、RiceQuant、

===== H044 =====
--- H044_A ---
-12-17 01:20–01:33 v2b 重采 3 题（000001/300750/600036）：均 JSON direct、soft_flags=[]、估值用 E009/E010 评分、600036 财务单季度不再报冲突；money_flow 均按双强调输出 unresolved + 资金面 score=null（000001 -4.8838% vs +2.0%；300750 +1.3165% vs -2.0%）；价格 kline 冲突亦 unresolved；audit 3/3 PASS；仍因 money_flow unresolved 均隔离；raw/cases 8 条（3 CANDIDATE_FLAGGED + 5 QUARANTINE），冲突裁决 18 条（13 resolved-like/5 unresolved）。
- 2026-12-17 01:55 用户确认 westock MainNetFlow 官方分档/供应商定义未提供公布；02:04–02:07 prompt v2c 禁止调用 data_fund_flow、仅用台账 % of turnover，重采 `w
--- H044_B ---
/C24（治理 model-only） | 成立 | 保留 | `_gov_modelonly_f1/v8r.jsonl` 同一 scorer |
| C25/C26（v9 四面复测合取 0.38；扩种 173/180；语料 123 对） | 成立 | 保留 | `_prog_eval_v9.jsonl` / `_prog180_gate.jsonl` / `_corpus.log` |

===== H045 =====
--- H045_A ---
| factor | verdict | gates passed | failed gates |
|---|---|---|---|
| amihud_illiq | FAIL | 8/10 | test动态成本后净超额显著为正(net_t>=2), DSR>=0.95(去膨胀,T=45) |
| gap | FAIL | 7/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), DSR>=0.95(去膨胀,T=45) |
| idio_skewness | FAIL | 7/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), DSR>=0.95(去膨胀,T=45) |
| moneyflow_surge | FAIL | 7/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), DSR>=0.95(去膨胀,T=45) |
| composite | FAIL | 7/11 | test超额>0且|t|>=2, test动态成本后净超额显著为正
--- H045_B ---
1. **回撤阈值 15%→10%**：`risk_budget.py DD_THRESHOLD=0.10`，回测仍 0 次触发（最大回撤 5.82%<10%），但机制已上膛，前向熊市可触发。
2. **暖场时机盲区 → 压力近似**：`daily_basic_monthly` 最早 2018-01 + `MIN_HISTORY=3` → 篮子最早 2020-12 成形，红利低波从未在回测里经历熊市（数据墙，非代码可修）。用 000922 真实路径近似：**2018 熊 -29.66% / 2020-03 新冠 -13.40%**。~46% 权益 × -30% ≈ 粗 -15%，但逆波动率自动降杠杆 + 10% 回撤降仓两道刹车：慢熊压到 ~9-12%、快崩 ~-6%。→ 真实熊回撤约为回测 5.82% 的 1.5-2×，仍远低于沪深300 45.6%。
3. **接线执行轨 + 首次建仓时序**：`run_dividend_rebalance`→`run_allocation_rebalance` 接活权重（Track A 第 3 步）；`rebalance_plan` 加 `or

===== H046 =====
--- H046_A ---
## val30_schema (_val30_pit_outputs_raw.jsonl)
- **adapter_b**: n=30, empty=0, hit_max_new=11, json_ok_after_fence_or_balanced=17, strict_json_ok=17, has_13_dims=3, weights/prior_sum100=0, has_S1_S11=0, parse={'parse_fail': 13, 'ok': 17}
- **base**: n=30, empty=0, hit_max_new=3, json_ok_after_fence_or_balanced=27, strict_json_ok=13, has_13_dims=9, weights/prior_sum100=3, has_S1_S11=3, parse={'ok': 13, 'parse_fail': 3, 'fence_stripped_ok': 11, 'balanced_obj_ok': 3}
--- H046_B ---
不改判」⇒ **判决件 = 4 面 / 4 次**，运行器多跑的那 1 次是**可比性（量具）闸**。

**`RUNTIME-BLOCKED` 的逐条理由**（判据件自己的输出，⛔ 不是我的推测）：

1. **评测/课程** —— `docs/marathon/four_arm_verdict.py` 缺 13 份 `s{seed}_ruler1_arms_L{L}.json` 产物。
   ⛔ 不是代码坏了：同一件 `--selftest` 本次实跑 **rc=0**（`SELFTEST PASS —— 4 条该绿的绿 …`）。
   ⇒ **缺的是数据，不是判决器**。
2. **持续学习/抗遗忘** —— A5 那一格点名的判决件与上一条是**同一件**（`four_arm_verdict.py`），阻塞完全相同。

===== H047 =====
--- H047_A ---
**异议票的正文与被系统性丢弃**。
⇒ 「模型给了不同答案」与「答案对但被判错（我的量具）」这两件事，
**在没有探针的情况下从盘上无法区分**（准则 8/25 的实例：判不了 ≠ 判成「没有」）。

**探针（原装对象 · 12 次调用 · 2026-10-19 04:51）**：`logs/tmp/_mc4/_probe_dissent.py`
—— 复用 `build_prompt` / `ask`（`temperature=0.0`）/ `parse_json_reply` / `SCORERS`，
⛔ 不自建 prompt、⛔ 不改教师件；对这两条各打 **6 票**、逐票记 raw/ok/why/finish
（落 `logs/tmp/_mc4/_probe_dissent.json`）。

| 条 | 本次 6 票 | 旧件（v3）3 票 |
|---|---|---|
| `ex6_V10_B_03` | `TTTTTT` | `TTF` |
| `ex6_V12_A_01` | `TTTTTT` | `TTF` |
--- H047_B ---
## 8 ⭐ 残项勘误（⚠ 2026-10-04 追加 —— ⛔ 上文任何数、任何措辞一个字未动）

> ⚠ **触发**：用户 2026-10-04 授权「遇到本要由我裁的：裁决/设计类/冻结等问题 ⇒ 先分析 ⇒ 外部顾问 ⇒ 决策最优 ⇒ **执行到底**」。
> ⚠ **顾问**：`docs/audit-staleness-20260925/deepseek-pead-residual-20261004.md`（Q1–Q5 逐条已答）。
> ⭐ **本轮口径（顾问定，逐字）**：「修完」= **结果报告勘误 + 只读复核**，⛔ **不是源头整改**
> （顾问原话：「若要求『源头整改并让主口径采用』，则 D-2/D-6 等会**等价 `-r2`**，机制冻结下**不可做**」）。
> ⛔ **三条不许动**：预注册 · 分析脚本 · 主结果 JSON（判决字段）。本节改动**只**发生在**本报告**，且**只追加**。

===== H048 =====
--- H048_A ---
```
⭐ 本线【没有任何】经得起诚实 N 的发现 ✗：
⭐ N = **39 个族级检验** ✗ ｜ ⭐ Bonferroni／Sidak 后幸存 = **0** ✗
⭐ 观测最小 p（⭐ E10 ✗）= 0.0072 ✗ ｖｓ ⭐ 噪声预期最小 p = **0.0021** ✗ ⇒ ⭐ **我们最好的成绩比噪声还差** ✗
⭐⭐ **但"⭐ 纯噪声 ⭐"也不准确（⭐ R916 元审计 ✗）** ✗：⭐ 20 个**单检验**的 p 值 ⭐ **不像均匀** ✗
   （⭐ KS D=0.380 ✗ · ⭐ p=0.004 ✗）✗ ｜ ⭐ p<0.05 = **4** ｖｓ ⭐ 预期 1.0 ✗
   ⇒ ⭐ 且 ⭐ **3／4 落在 carry／期限结构族** ✗（⭐ 即文献最强调的那族 ✗）✗
   ⇒⭐⭐ **措辞只能是** ✗：⭐ 「⭐ **样本内无可辨之边** ⭐」＋ ⭐ 「⭐ **有弱效应迹象但不足以确认** ⭐」
      ⛔ 不说「⭐ 纯噪声 ⭐」✗、⭐ ⛔ 不说「⭐ 有边 ⭐」✓ ｜ ⚠️ ⭐ 且该审计**混杂检验类型 ＋ ⭐ 含相关重测** ✗ ⇒ ⭐ 指示性
--- H048_B ---
> ⭐ **权威仍是** `docs/anchor/NOW.md` → `LATEST` → 那块 `handoff/NNNNNN.md`。本件是**给下一窗的一页式现状**。
> ⛔ 本件 ⛔ 不改策略、⛔ 不下单、⛔ 不写生产库、⛔ 不改任何判据／判决。
> ⭐ 完整细节见 `docs/futures-cup-AUDIT-ROLLJUMP-20261016.md`（**十八节**）＋ `docs/futures-cup-LESSONS.md`（**166 条**）。
> ⭐ **四份预注册**（⭐ 检验段都在未来 ✗）✗：`PREREG-HSLOWBAND` ／ `PREREG-HMOM120` ／
> `PREREG-HMOM250` ／ **`PREREG-HOI`**（⭐ 事前预注册、尚无任何数字 ✗）✗
> ⭐ 验收器 ✗：`C:/Users/<USER>\AppData\Local\Programs\Python\Python311\python.exe -X utf8 logs/tmp/_fcup_prereg_run.py --which slowband|mom120

===== H049 =====
--- H049_A ---
### 21.1 操作定义（不得写成绝对/单调断言）
- **变强（仅限该协议/题集/域）**：固定 open-book 条件、prompt/解码/预算/模型与 tokenizer；在冻结主指标（PGRS 成对盲评，ITT135 固定分母）上，相对冻结基线（base 与上一轮冻结模型；必要时教师参照）的配对效应达到预注册 MDE，且 95% 聚类 bootstrap CI 下界>0、精确检验经多重校正显著，并在独立盲集/验证集复现；同时全部硬护栏过线。**不再写「不断变强/全局变强/全面超越」**；当前仅 pilot 级拟合信号，不构成能力结论。
- **无退化（非劣）**：硬约束=0 PIT 违规/0 编造 EID/工具日期/拒答双面底线；预注册护栏（阶段 schema≥98%、正确拒答非劣 δ、ECE/Brier 差、compute/会计口径、反事实/unknown、抗遗忘/回放、成本/时延）以配对非劣检验（TOST/CI 下界超 −δ）；δ/分母/脚本每轮 pre-register 冻结；任一越界⇒停/回滚。
- **迭代（stop_when，非 done_when）**：每轮一
--- H049_B ---
### 15.11 三条声明（同 §9.3/§10.3/§11.5/§12.5/§13.7/§14.9 口径）

1. **未改原脚本** —— `scripts/pead_event_study.py` = `fcff5b89e6a50e9f` **前后全等**。
2. **未重跑主口径** —— `docs/pead-result-20261002.json` = `219810d39b92f923` **未动**；
   预注册 = `5697f712c460ea4e` **未动**。⚠ `rerun_main = false`。
3. **不改判决** —— 判决 = **「不足」维持**；`changed_decision = false`；`new_params = []`。
   ⛔ 且**未动账本任何一格**（关格归用户）。

===== H050 =====
--- H050_A ---
## 2. 盲测与分层（防被刷分）
- **时间切分**：train ≤2024-06-30；dev 2024-07-01~2025-06-30；blind ≥2025-07-01（含 2026 跨年，如 2026-04-15/2026-09-15/2026-12-14）。同一 stock-date/memo/session/prompt_sha 不跨 split（split v2 已断言）。
- **股票/模板**：blind 用未见 ticker/行业组合、未见模板/字段顺序/单位（亿元/万元/%）/中英改写；不得使用 WorkBuddy 单窗口 `context_dirty` 数据作盲测或训练。
- **五层各 ≥27（共 ≥135 独立 question-date；可评配对≥107，允许至多 28 题不可评=20.7%）**：
  1. 正常分析题（open-book PIT）。
  2. 改写/未见模板（含单位/字段顺序变化）。
  3. 反事实（翻转一条关键证据/改权重/改会计口径，正确答案必须变化）。
  4. 缺数据/拒答（删关键证据、问 as-of 后事实、pack
--- H050_B ---
1. ⭐ **3 道 S7 题逐字复用 v3 原题**：`ex4_s7_A_03`=`xv3_s6_0012`、
   `ex4_s7_B_09`=`xv3_s4_0020`、`ex4_s7_B_17`=`xv3_s6_0009` —— 只是在句尾挂了一个冲突子句。
   修法：换措辞 + **生成期语料复用守卫**（`_gen_exam_v4.py` 的 `corpus_reuse`），
   它对**全部 384 条**终检，不只在 S7 重抽时拦。
2. ⭐ **48 道题原样复用我自己的探针题**（S7 19 + S8 29，其中 40 条覆盖率 = 1.000）。
   探针不进判据层的污染分母（它是**量具**），但新考卷**再考一遍已知老师会做的题**不产生信息，
   还会把构念推向饱和 ⇒ 生成期守卫**也吃探针**。
3. ⭐ **判据本身写错了**：第一版闸门用「与语料 12-gram 池有**任何**交集 ⇒ 红」，
   实测判红 60 条 —— 其中 48 条是 S2 共用财报术语「归属于上市公司股东的净利润」（覆盖率 **0.0198**）。
   ⇒ 改
