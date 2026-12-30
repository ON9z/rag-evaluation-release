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

===== H131 =====
--- H131_A ---
## 臂（结构差异，不是只改 prompt 文案）

| arm | stages | validate | feedback | 说明 |
|---|---|---|---|---|
| quant_only | none | yes | no | 规则候选，不作 LLM；系统参照 |
| multi_agent | staged | yes | yes | 提取 LLM + 生成 LLM + 校验闸 + 最多 2 次反馈 |
| single_agent | single | yes | no | 单次 LLM + 自检提示，校验闸；不重试 |
| unconstrained | direct | no | no | 单次直接给单，无校验闸；违规只测量 |
| no_constraint | staged | no | no | 与 multi 同两级调用，去掉校验闸 |
| no_feedback | staged | yes | no | 与 multi 同两级调用 + 校验闸，不重试 |
| flat | flat | yes | no | 四角色压平为一次调用，无层次/无重试 |
--- H131_B ---
## 为什么要开源这个

1. **负面结果难发、更难见光**，但它们是防止别人（和自己）重造轮子的最有效护栏。
2. **验证标准比因子本身更值钱**：10 道闸门 + Deflated Sharpe + 动态成本 + 覆盖率哨兵，
   这套「防自欺机器」可以直接拿去审你自己的因子。
3. **诚实是 quant 唯一能长期持有的仓位**。这份仓库的立场是：把「我们试过、失败了」说清楚，
   比假装「我们找到了圣杯」更有长期价值。

===== H132 =====
--- H132_A ---
### 规格（⚠ 已按政策订正两处）
```
⭐ 腿数：⭐ 16 腿（横截面 z 分 ⇒ 多前 8 / 空后 8）
⭐ 信号：⭐ `−(close_d/open_d − 1)`（⚠ `open_d` = 21:00(d−1) 夜盘开盘）
⭐ 时序：⭐ **15:00（14:55—15:00）建仓** ⇒ ⭐ **次日 14:55—15:00 平仓**（⚠ **持 24h · 必须过夜**）
        ⛔ 不是 09:00 进场（⚠ 实测丢 33% 的边 · 穷举 S4 读法唯一与锚点对齐）
⭐ 手数：⭐ 每腿 1 手 · 总名义 ≤150 万元（= 30% NAV）
⭐ 品种池：⭐ 剔除成交额后 30%（⚠ 按该年之前的成交额中位 ⇒ 无前视）
⭐ 合约：⭐ **选【持有期内仍活跃】的合约**（⚠ 实测 `2610` 已换月死掉 ⇒ 用 `2701`）
```
--- H132_B ---
5, DSR>=0.95(去膨胀,T=61) |
| turnover_zscore | FAIL | 5/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), train/test同号, 置换p<0.05, DSR>=0.95(去膨胀,T=45) |
| fpit_nonop_dep | FAIL | 4/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), train/test同号, 子区间符号一致>=0.75, 置换p<0.05, DSR>=0.95(去膨胀,T=61) |
| holder_change | FAIL | 4/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), train/test同号, 子区间符号一致>=0.75, 置换p<0.05, DSR>=0.95(去膨胀,T=45) |
| ret_vol | FAIL | 1/5 | test超额>0且|t|>=2, test扣费仍正, 子区间符号一致>=0.75, 置换p<0.

===== H133 =====
--- H133_A ---
数
- **D16** 执行验证 ≠ 泛化（弱测试放过写死程序：v9 159/164 复测命中）
- **D17** 题面 5-gram 泄漏判据被同模板占满（不同股票 0.912 假阳）⇒ 改行三元组重叠
- **D24** venv 壳崩(0xC0000005)≠真进程死 ⇒ chain 误判并并发起下一 GPU 阶段（23:23 事故）；修=`_mc4_run_guard.py`+nightwatch marker/child-wait/gpu-wait
- **D18** 记号混用：C07「corrupt 66」是率 53/80=66% 却被写成计数（同列 clean 60/100、rebind 57/100 是计数）
--- H133_B ---
⭐ ✅ |
| **5** | 参数存在性闸 | ⭐ **7/7 通过**（⚠ 修掉闸自己加的 `--json`）| ⭐ ✅ |
| **6** | 平台预演 | ⭐ **`✓ 预演通过（尚未下单）`** · `availableFunds 5,000,000` | ⭐ ✅ |
| **7** | **消息发布 → 账户队列 → CTP** | ⭐ `stage=account_queue_completed` · `ctp_node` · `ctp_pid=1167` · `at_ctp_order_submit_started_ms` | ⭐ ✅ |
| **8** | ⛔ **CTP 柜台受理** | ⛔ **`order_rejected`：`缺少有效的柜台原始交易日，暂不能计入正式比赛`** · `order_count=0` | ⛔ **拒** |

===== H134 =====
--- H134_A ---
| 原文要求 | 论文位置 | 系统/证据 | 状态 |
|---|---|---|---|
| (1) 梳理编排架构、任务分解、约束执行；结合 DES/FSM/反馈 | 第 3 章 3.3–3.6 | `src/thesis/fsm.py`（已接线 `orchestrator`）、`orchestrator.py` | 完成（v3 复核） |
| (2) 四角色：信息提取/候选生成/约束校验/反馈调度；层次协作 | 第 3.6、第 4.2 | `src/thesis/orchestrator.py`、`feedback.py` | 完成 |
| (3) 生成—校验—反馈—修正；A 股硬约束形式化 | 第 3.4–3.5、第 4.1 | `constraints_adapter.py`、`hard_gates.py`、`constraints.py` | 完成 |
| (4) 原型：任务分解/调度/约束执行/异常/日志审计 | 第 6.1–6.5 | `data_view.py`、`fsm.py`、`analyze.py`、影子/纸面仿真 | 完成 |
| (5) 对比：多 Agent
--- H134_B ---
## 5. 来源（2026-12-12 检索，DeepSeek tools）

- 多因子流程/IC/分层：`nesc.cn` 研报（因子测试方法）、`htsc.com.cn` 研报（IC/回归/分层）、`ricequant.com` 因子检验文档；
- 开源实现：`github.com/Parsnip77/Multi-factor-Model-for-Stock-Selection`、`github.com/yupoet/aurumq-rl`（A 股微观结构约束）；
- LLM 选股评测：`arxiv.org/html/2605.28359`（selection alpha vs 累计收益、blinded）；
- 分工判据：`github.com/zhulinsen/alphasift` `docs/design.md`（硬条件代码执行、LLM 软判断）。

===== H135 =====
--- H135_A ---
# 金融面全清单更正（2026-12-12）

> 用户点名：「不仅仅是选股，把之前金融领域和模型的清单找出来，对于所有的进行更正。」
> 判据：**仪器 ≠ 能力**。仪器 = 查表/检索/单列排序/算术/格式；能力 = 多约束信息下的判断（选谁、为什么、风险）。
> 「超越」四条件：同信息 · 只评内容 · eval 与训练零重叠 · 老师错误是语义错。缺一不算。

---
--- H135_B ---
## 六、外部检索（2026-12-09 17:59，静默窗后；通道 = `logs/tmp/_ds_search.py`）
| 来源 | 结论 | 对本件的含义 |
|---|---|---|
| Li et al. 2025, *Small Models Struggle to Learn from Strong Reasoners*（arXiv 2502.12143，CC-BY） | ≤3B 小模型**不**稳定从长 CoT 蒸馏受益，短而简单的链更好 | 本件学生是 **7B** ⇒ 不能直接照搬「短链更好」 |
| *MI-Distillation*（arXiv 2608.29623，预印本） | Short CoT 对 1.5B/3B 优；**7B 上 Long CoT 略胜** | 支持在 7B 上做**全剂量**教师轨迹臂（本件的目标） |
| *Masked Distillation: Internalizing CoT in SLMs*（ICML 2026 海报） | 中间 token 的计算可被蒸馏进参数、推理期可省 | 说明「推理链可迁移」有先例；但本件只测**

===== H136 =====
--- H136_A ---
### ⭐⭐ 五件套（⚠ 全部跑通 · 已提交）
| # | 脚本 | 作用 |
|---|---|---|
| **1** | `futures_cup_Aroute_spec.py` | 规格与清单 |
| **2** | `futures_cup_A_daily.py` | 日更管线（⚠ 自动取库中最新日）|
| **3** | `futures_cup_fix_contracts.py` | 合约月份修正（`2610`→`2701`）|
| **4** | `futures_cup_availability.py` | 参与率与滑点验证 |
| **5** | `futures_cup_A_bridge.py` | 下单桥（⚠ 逐笔打印 `order_gate` 命令 · ⛔ 不下单）|
| ⭐ 产物 | `logs/futures_cup_A_final_2026-09-30.json` | ⭐ **已验证的清单** |
--- H136_B ---
## CSV 导出

资源：`factors`、`strategies`、`experiments`、`selection`、`forecast`、
`paper_trades`（必须带 `account=`）。响应带
`Content-Disposition: attachment`、`X-Row-Count`；字符串单元格做公式注入
防护，数值（含负数）不改写。

```bash

===== H137 =====
--- H137_A ---
## 7. A2/A3 分诊（机械，未判真伪）
- A2 460 条：月份 10 月 372 / 12 月 83 / 11 月 5；**正文里带产物路径的只有 3 条** ⇒ 其余 457 条必须回读所在文档的上下文找证据（不能凭卡面判）。
  A2 最大来源：`mc4-experiment-ledger-20261028-eta-correction.md` 148 · `mc4-exam-v6-design-20261019.md` 33 · `mc4-fprt-84-prereg-20261202.md` 29 · `mc4-surpass-teacher-caliber-20261019.md` 25 · `mc4-alias-ladder-interim-20261021.md` 22。
- A3 1193 条：10 月 1012 / 11 月 103 / 12 月 67；带产物路径 40。
- B 1589 条：10 月 1319；带产物 18。C 1007 条：11 月 517 / 10 月 204。
- ⇒ Day 2 的顺序：先审 A2 的 10 月核心块（exper
--- H137_B ---
| 组 | 因子 | 结果 |
|---|---|---|
| **量价/技术** | ret, rel_ret, turnover_avg, turnover_zscore, vol_ratio, close_pos, ret_vol, gap | 全死 |
| **估值** | pe_ttm, pb, ps_ttm, pcf_ncf | 全死（`ps`/`pcf` 数据仅 1 年，更早证伪） |
| **基本面** | roe, roa, net_margin, revenue_growth, profit_growth, debt_to_asset | 全死（多数 test 超额为负） |
| **研报/分析师** | analyst_rating, analyst_upside, rating_upgrade, smart_analyst | `analyst_upside` 伪 PASS（已塌），余全死 |
| **资金流/席位** | dt_inst_net, insider_net, main_net_flow, super_large_flow, moneyflow_s

===== H138 =====
--- H138_A ---
ograms\Python\Python311\python.exe -X utf8 logs/tmp/_fcup_prereg_run.py --which slowband|mom120` ✗
   ⇒⭐⭐ ⭐ ⛔ **期间不得预演**（⭐ 看了就污染 ✗）✗、⭐ 验收器会**自己拒绝** ✗ ✓
⭐ ⑤ ⭐ **交易窗** ✗：⭐ 今日 **14:05–14:57 ／ 22:10–23:00** ⇒ ⭐ 只盯盘（⭐ 夜间盘走**降级 σ** ✗）✗
⭐ ⑥ ⭐ **09:08 探针** ✗（⭐ PID 4756 ✗）✗ ⇒ ⭐ 判据 ✗：⭐ `23776(0905)` 应消失、
   ⭐ `23240(1405)`／`24272(1457)` 应仍在 ✗（⭐ ⛔ 不看日志有无条目 ✗）✗
```
--- H138_B ---
### ⭐ 自动复盘（⭐ 12:00 起 ✗ · ⭐ 生成 12:24:34 ✗）

```
⭐ 12:14:31 ｜ ⭐ ROUNDTRIP_LOG
⭐ 12:15:06 ｜ ⭐ SESSION_START
⭐ 12:15:06 ｜ ⭐ WATCHDOG_START
⭐ 12:15:22 ｜ ⭐ SESSION_ABORT
⭐ 12:23:20 ｜ ⭐ ROUNDTRIP_LOG
⭐ 12:23:22 ｜ ⭐ ROUNDTRIP_LOG
⭐ 12:23:24 ｜ ⭐ ROUNDTRIP_LOG
⭐ 12:23:45 ｜ ⭐ ROUNDTRIP_LOG
⭐ 12:23:47 ｜ ⭐ ROUNDTRIP_LOG
⭐ 12:24:14 ｜ ⭐ ROUNDTRIP_LOG
⭐ 12:24:16 ｜ ⭐ ROUNDTRIP_LOG
⭐ 终态 ✗：⭐ margin 0 ｜ ⭐ 委托 20 ｜ ⭐ 成交 7 ｜ ⭐ 权益 5000746.27
```

===== H139 =====
--- H139_A ---
预测-量能 | 未建 | — | 面缺 | 建面时用前向金标 + 防泄漏 |
| 2.7 | 选股 | 面有 | ① 单指标排序前10（新表选面）② 检索式 screener | **① 排序仪器 ② 数据访问** | **都不是选股能力**；正确面 = 代码硬筛候选 + LLM 软判断（选择+理由+集中风险）+ 前向 RankIC/因子调整收益 |
| 2.8 | 分析-个股指标 | 面有 | 表内算术 | **仪器** | 不作能力 |
| 2.9 | 因子评价 | 面有 | IC/spread 算术 | **仪器** | 不作能力 |
| 2.10 | 交易执行 | 面有 | 规则计算（费用/T+1/涨跌停） | **仪器** | 不作能力 |
| 2.11 | 日历/风险 | 面有 | 规则/日历 | **仪器** | 不作能力 |
| 2.12 | 组合优化 | 面有 | 公式代入（4 位小数） | **末位陷阱** | 老师 28.33% = 「公式对、末位打不准」⇒ ⛔ 不作超越 |
| 2.13 | 回测方法论 | 面有 | 规则检查 | **仪器** | 不作能力
--- H139_B ---
```
⭐ ① ⭐ **六项 (a)~(f)** ✗：⭐ σ 口径 ｜ ⭐ 5 表接下游 ｜ ⭐ 金融期货子线 ｜ ⭐ 修每日任务（⭐ 属 A 股轨 ✗）✗ ｜
   ⭐ 回填 m120 ｜ ⭐ 是否预注册 RV 波动目标 ⇒ ⭐ 用户已裁「⭐ (a)~(f) 先都搁置 ✗」✗
⭐ ② ⭐ **RV 根因 ⓐ／ⓑ** ✗：⭐ timeout=1800 砍在 --minutes 75 上 ⇒ ⭐ ⓐ --minutes ≤30 ／ ⭐ ⓑ 独立进程 ✗
⭐ ③ ⭐ **H-SKEW 两条合法路径** ✗：⭐ 独立复核 ／ ⭐ 成本与可交易性检验 ✗
⭐ ④ ⭐ **两份新预注册** ✗（⭐ HSLOWBAND ／ HMOM120 ✗）✗：⭐ 检验段 ＝ ⭐ **2026-10-16 之后** ✗ ⇒
   ⭐ 到 ≥60 日跑 `C:/Users/<USER>\AppData\Local\Programs\Python\Python311\python.exe -X utf8 logs/tmp/_fcup_prereg_run.py --which slowband|mom120` ✗

===== H140 =====
--- H140_A ---
## 2. 已验证的跨源差异（实测，2026-12-16）
| 股票/日期 | 字段 | 本地 DB（口径） | westock（口径） | 差异 | 处置 |
|---|---|---|---|---|---|
| 600519 2024-04-26 | close | `stock_daily` 1709.43（raw）；`stock_daily_qfq` 1553.50（前复权） | 1575.09（westock 前复权？） | westock 与两者均不同；raw/qfq 因子≈0.9088；westock/raw≈0.9215 | ❗ 先隔离价格字段；查 westock 复权基准日/因子；不得直接用于 D1 |
| 600519 2024-06-14 | close | raw 1555.00；qfq 1413.16 | 1420.66 | 同上（不同复权基准） | 同上 |
| 600519 2024-04-26 | PE_TTM / PB | 28.7336 / 9.9569（qfq 表） | 27.53 / 8.96 | −4.2% / −10.0% | >0.5%
--- H140_B ---
## 二、⭐⭐⭐⭐⭐ 目标三项的交付状态

| 项 | 状态 | 证据 |
|---|---|---|
| **(a) 核对 `daily open` 的真实钟点** | ⭐⭐ **✅ 完成** | ⚠ `futures_daily.open` = **前夜 21:00 夜盘开盘**（⚠ 13 样本分钟比对 **H1 命中 12 / H2 命中 0**；⭐ 独立佐证 `open_oi(t) = close_oi(t−1)`）⇒ ⭐ **全部口径已重做** |
| **(b) 集中度 / 显著性检验** | ⭐⭐ **✅ 完成** | ⚠ **结构量**：持仓量占比 **≤0.0081%** · 峰值保证金 **5.37 / 10.73 / 16.10% NAV** ⇒ ⭐ **秩相关 0.903**（⚠ 与被检机制同构的检验）⇒ ⭐ **三路径交叉验证** |
| **(c) 后端恢复后 1 手试单验通道** | ⭐⭐⭐ **✅ 执行完成** | ⭐ **七环节全通到 CTP 柜台**（⚠ 见 §四）⇒ ⛔ **柜台以数据条件拒单**（⚠ 平台侧）|

---
