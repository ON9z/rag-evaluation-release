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

===== H126 =====
--- H126_A ---
## FinAgent 取舍

**做**：只读工作流/约束审计、spec 工作流图、策略 diff、Agent 泳道、调度时刻表、聊天快照提示、论文实验 harness。

**不做**：真实券商、写调度、社区/IM、通用 Text-to-SQL、节点编辑器、因子池配额、静态站全量对齐。

**理由**：公测边界是只读/纸面；论文要证明的是“约束执行闭环”，不是交易通道。先把可追溯、可复现、可审计做扎实，再谈更多入口。
--- H126_B ---
field，值=value(+unit)，来源=source，data_date=data_date；新增 `evidence_id` 供审计 |
| `data_quality{as_of_date,info_cutoff_check,stale_fields,missing_values,no_qualified_pick}` | S1/S11 unknown_flags + metadata `available_at` | 保留旧字段；适配器合并 |
| `unknowns` | S1/S11 `unknown_flags`/`missing_evidence` | 保留旧字段 |
| `rating/target_price`（研究评级，非收益承诺） | S11 `assessment` 枚举 `{证据支持继续研究,证据不足需补证,证据矛盾,不符合规则,无合格标的}` | ⛔ 不把 rating 当收益预测；assessment 仅流程判断；映射表：买入/增持→证据支持继续研究；中性→证据不足需补证/继续研究；减持/卖出→证据矛盾/不符合规则（人工确认） |
| `cot`

===== H127 =====
--- H127_A ---
- **估值：2026-09-30 单日缺口**（`pe_ttm` 1,026/5,213、`pb` 1,467/5,213），2026-10-15 已恢复
  （`total_mv` 5,215/6,916）。这是记忆库已记录的已知坑（`finagent-totalmv-stopped-0901.md:11-19`：
  估值列只由回补脚本写、硬编码 `end_date`；修线在 `src/web_server.py:3753-3759`），
  ⇒ 属**单日缺口**，不是长期断供；估值类因子 n≈32–33 由此而来。
- **ST：设计如此**（`src/selection/screener.py:27-33` 明载 `industry`/`is_st` 是当前快照、
  `survivorship_bias=true`（永远）、**禁止把输出当历史标签或做历史归因**）。本仪器默认不剔 ST，
  `--st-mode current` 只作敏感性——用当前名单回填历史才是前视。
- **事件表稀疏**：龙虎榜/内部人/大宗/分析师目标价在全宇宙覆盖率 <50%（需事件条件子
--- H127_B ---
go 是合法结果** ✗）| ⭐ `_fcup_size.py` · ⭐ 边界：⭐ 恰 90% 也算 no-go |
| ⭐ 硬限额 | ⭐ L1–L8（⭐ L3 已被用户指令解除 ⇒ ⭐ 其余六条不变 ✗）| ⭐ §2 |
| ⭐ 真单 | ⭐ **一条命令** ✗：⭐ `_fcup_run_session.py` ✗ | ⭐ §13.9／§13.14 |
| ⭐ **退出三层保证** ✗ | ⭐ ① ⭐ 引擎到期平 ✗ ② ⭐ 看门狗**同 deadline** 平 ✗ ③ ⭐ **收盘兜底守卫**（⭐ 复用急停器 ✗）| ⭐ R926／R932 |
| ⭐ **急停** ✗ | ⭐ `_fcup_flatten.py --symbol ag2612 --go` ✗（⭐ 杀看门狗 ⇒ ⭐ `close-all` ⇒ ⭐ 轮询 margin=0 ✗）| ⭐ R913 ＋ ⭐ 急停卡 |
| ⭐ 报单禁忌 | ⛔ 广期所市价单（⭐ = 停板价挂单 ✗）｜ ⭐ 上期所市价须带保护价 ＋ FAK／FOK | ⭐ 交易所原文 |
| ⭐ 合规 | ⭐ 自研程序 ⭐ **须报告** ✗（⭐ 与

===== H128 =====
--- H128_A ---
d7ce |
| src/thesis/constraints_adapter.py | ea3ab1f8096b650b78cc076c1ee042ec1114c2e717a1816f0120bca33b17cb4a |
| src/thesis/contracts.py | 6df27f75f0a2ea9f60eeab8cca59f568f485804543e29f9014468806016872c9 |
| src/thesis/data_view.py | 62a3f6d4caaf4df1278bd0ef3428baa8d7435837c1199042e7c9571803c17c70 |
| src/thesis/feedback.py | f8cdafef19d107b771b7696553baeb7298bff0acdd617afee6e5d66b4d46894f |
| src/thesis/fsm.py | 72456e9f561e3a93c10bb839d0c5b56cac900c3ea05e8c4494ffc7b6a82a6f81 |
| src/thesis/ha
--- H128_B ---
- **数据源**：A 股全市场前复权日线（`stock_daily_qfq`，2016-01 起 10 年）+ tushare/巨潮/新浪的
  估值、基本面、研报、资金流、龙虎榜。数据本体**不含在本仓库**（版权+体积），只含**判决结果**。
- **口径**（`factor_backtester.py` 顶部有完整注释）：
  - 入场 = 信号日 t 的**下一个交易日开盘价** `open[t+1]`（T+1 现实，无未来函数）
  - 出场 = 第 t+h 交易日收盘 `close[t+h]`
  - `fwd_ret = close[t+h]/open[t+1] − 1`，基准 = 当日全市场等权均值
  - 一字/封死涨停买不进 → 剔除；出场跌停卖不出 → 顺延到首个可卖日
  - 退市票按 `delist_date` 剔除（时点宇宙，无幸存者偏差）
- **代码依赖**：`factor_backtester.py` / `factor_library.py` 抽取自私有项目 FinAgent，
  依赖 `pandas`/`numpy` + 一个本地 SQLit

===== H129 =====
--- H129_A ---
## A0 「算对未落笔」审计（CPU；⚠ 先修仪器）
- **仪器缺陷（2026-12-09 实测）**：已跑的 601/300/diag 产物里 `raw` 被 `_s4001_trunc_eval.py:165` 截到 **400 字符**（min 205 / max 400）⇒ 无法读完整推理链。**不是没有候选，是链被仪器截断。**
- 修复：`_s4001` 增加 `raw_full` / `raw_chars`（`raw` 保留 400 前缀兼容旧读法），已编译。
- 计法（先写死）：int1803 结束后，`--ids` 重跑 **30 错件 + 10 对件**（同 nf4 尺），对每条 `raw_full` 判：
  ① 正确值（金标）是否出现在**中间步骤**里；② 末答是否等于某个中间量；③ 是否「边界翻位」（末答与金标差 0.01）。
- 判据：候选集必须给**计数 + 逐条 id**；**负控 = 对件上同一谓词的命中率**（应显著低，Fisher p<0.05）。
- 失败标签：命中率与对件无差 ⇒ 谓词为假，记录「无此病」。
--- H129_B ---
## 4. 评测执行升级（对应 `_mc4_v2_behavior_eval.py`）
- 记录：`hit_max_new=(gen_tokens>=max_new)`、`gen_tokens`、`prompt_sha`、loader/quant 配置、`adapter`、随机种子、温度、是否 open-book、`json_ok` 与内容分分开。
- 生成预算：先小样本测 token 长度（PIT 包 ~2.2k token；如 max_new 3000 仍截断必须标 `hit_max_new` 并排除出内容分/扩预算）。
- 评测 loader：记录与训练 loader 的量化/upcast 差异（4-bit vs fp32 upcast 差 → 只做同 loader 对照）。
- 禁止：live WebSearch、WorkBuddy 单窗口数据、i问财 fast 输出、未来 data_date。

===== H130 =====
--- H130_A ---
额显著为正(net_t>=2), DSR>=0.95(去膨胀,T=45) |
| composite | FAIL | 7/11 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), vs最强单分量有增量, DSR>=0.95(去膨胀,T=61) |
| asset_growth | FAIL | 6/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), 置换p<0.05, DSR>=0.95(去膨胀,T=45) |
| debt_to_asset | FAIL | 6/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), 置换p<0.05, DSR>=0.95(去膨胀,T=61) |
| fpit_sale_exp_ratio | FAIL | 6/10 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), 置换p<0.05, DSR>=0.95(去膨胀,T=61) |
| rating_upgrade | FAI
--- H130_B ---
- **D1** vol 口径（简单/对数；证据21根 vs 20根窗口）
- **D2** prem_peg 题面缺行业名
- **D3** diff 符号/顺序歧义
- **D4** ROE 期间错配（日频日期 vs 报告期）
- **D5** calc 子族轮换 i%3 恒为 2
- **D6** P2 训练答案过长被 seq 截掉事实
- **D7** CERT 正则误吃事实性 100%
- **D8** facts 与答案长度混杂
- **D9** dev 饱和（v4 0.99）
- **D10** 由缺陷族贡献的假 GATE PASS
- **D11** 程序写死训练题代码（模型记忆）
- **D12** A 面跨 schema 比较
- **D13** n=40 功效不足
- **D14** 自建因子库（用户否决）
- **D15** 单次/单 checkpoint 的解剖读数
- **D16** 执行验证 ≠ 泛化（弱测试放过写死程序：v9 159/164 复测命中）
- **D17** 题面 5-gram 泄漏判据被同模板占满（不同股票 0.912 假阳）⇒ 改行三元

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

===== H141 =====
--- H141_A ---
## 4. 格式/契约（散文是草稿纸）

| 条件 | 10 题正确 |
|---|---|
| base 默认提示 | **7** |
| trace pilot | 7 |
| **answer-only pilot**（只学答案） | **5**（两只 R1 符号学反） |
| **严格 JSON**（禁止解释） | **5** |

⇒ 去掉推理/散文（只学答案或只许 JSON）都会**破坏算术**；trace 目标保住了 7。散文不是噪声，是计算草稿。
--- H141_B ---
### 2. Deflated Sharpe Ratio（Bailey & López de Prado 2014）

在同一宇宙上搜了 N 条假设后，纯噪声因子也会有 `E[max t] ≈ sqrt(2 ln N)` 的「伪显著」极值。
DSR 把观测 Sharpe 按 N **去膨胀**，只有显著高于「N 次试验的期望极值」才算真技能：

```
DSR = P[ SR_true > SR_threshold(T) ]
```

- `T` = **累计**候选计数，**持久化到磁盘跨 session 累计**——搜索越久，门槛越高。
- `SR_threshold` 由观测 Sharpe、样本长度、峰度/偏度、T 一起决定（Acklam 逆 CDF）。
- 判据 `DSR ≥ 0.95`。

这是「诚实搜索」的核心：你试的越多，越难靠运气过关。

===== H142 =====
--- H142_A ---
# 解剖台 · 因果那一列（预注册与执行记录）· 2026-12-09

> 计划 v19 的落盘件。**总闸**：任一条机理主张必须四件齐 —— ①仪器 ②负控 ③因果干预 ④跨仪器一致。
> 缺任一 ⇒ 标 `未透彻 / NO_INSTRUMENT`，⛔ 不许据此改造模型。
> 背景盘点（只读 agent）：文档自身四次写「不透彻」；36 格 0 空白但 9 partial；15 组 70 格 = 19/28/22。
> 三个从未直接观测的维度：训练动力学（无中间快照）· 激活运输（三器械 NO_INSTRUMENT）· 一阶以外的反馈。
--- H142_B ---
### #198 结果（`scripts/_scratch_sector_missed.py`）
死亡结论在遗漏维度全面坐实：lookback 5/10/20/60/120 × selection 5%/10%/20% × 市值权/逆波动率 全部无正向 alpha。
唯一亮点：sector_rel_ret [high] 负向过滤器**全 lookback 强负**（NWt −8.4~−3.5），短 lookback（5-10 天）+ 窄 selection（5%）
最强（−2.10% NWt −8.30）。逆波动率权重把 high/low 两边都翻正，但 NWt 全 <2（低波动 β 马甲，与选哪边无关）。

---
关联记忆：[[finagent-sector-regime-conditioning]] [[finagent-param-tuner-lookahead-bug]] [[finagent-regime-dependence-verdict]] [[finagent-index-vs-breadth-blindspot]]

===== H143 =====
--- H143_A ---
31 | 3.632 | 20 | -6.82% |
| 2020-02-03 | 2020-02-04 | 3.770 | 2020-03-03 | 4.073 | 20 | +7.99% |
| 2021-07-27 | 2021-07-28 | 4.819 | 2021-08-25 | 4.971 | 20 | +3.11% |
| 2021-09-01 | 2021-09-02 | 4.945 | 2021-10-11 | 5.005 | 20 | +1.17% |
| 2021-10-13 | 2021-10-14 | 4.982 | 2021-11-11 | 4.972 | 20 | -0.25% |
| 2022-01-18 | 2022-01-19 | 4.780 | 2022-02-23 | 4.615 | 20 | -3.50% |
| 2022-03-08 | 2022-03-09 | 4.224 | 2022-04-08 | 4.233 | 20 | +0.17% |
| 2022-04-21 | 2022-04-22 | 4.006 | 2022-05-25
--- H143_B ---
## 公网展示（HF Static Space）

静态公网只发**派生快照**：选股 top10、预测、策略摘要、纸面账户汇总。
没有后端、没有登录、没有 API key。构建与发布见
`docs/modelscope-studio.md`（国内优先）或 `docs/hf-space.md`。

动态只读 API/页面走 ModelScope Docker Studio，见
`docs/modelscope-docker.md`；镜像只含脱敏 catalog，secret 用平台 Secrets。
首笔成交未验收前不部署。

===== H144 =====
--- H144_A ---
## 四、⭐ 本窗的定位（⭐ 照实 ✗）

```
✅ **做到的** ✗：
   ⭐ ① 现跑核实接手面（⭐ 链 15 项 · ⭐ 账户空仓 · ⭐ **11 逻辑定时器全在位**（⭐ 含明日 02:35 ✗）✗）✗
   ⭐ ② **02:35 flatten 闭环** ✗（⭐ PID 双消失 · ⭐ 两独立来源 ✗）✗
   ⭐ ③ 查清 **换月跳价污染** ✗（⭐ 影响 H-SKEW／H-GAP／H-ONS 的头条数 ✗、⭐ ⛔ 不改判决 ✗）✗
   ⭐ ④ 补上**被漏掉的一阶矩维度** ✗（⭐ `mom120` ✗）✗ ｜ ⭐ ⑤ 找到 **`slow`**（⭐ 首个 IC 层过 3.2 ✗）✗
   ⭐ ⑥ 立 **两份预注册** ＋ ⭐ **会自我拒绝的验收器** ✗ ｜ ⭐ ⑦ 破 **NOW.md 4096 阻塞**（⭐ 移出不删 ✗）✗
   ⭐ ⑧ 教训 **#136–#161** ✗、⭐ 自伤 5 次全部入档 ＋ ⭐ **四道自证闸** ✗ ✗
--- H144_B ---
## 已知未覆盖项（论文必须写）

- ST 状态没有 PIT 历史：`stocks.is_st` 是当前值，不能回填；实验记
  `st_source="unknown"`，ST 规则只由单测覆盖，不计入实验触发。
- 主实验候选均为 BUY、无持仓，T+1 卖出规则不在主实验中触发；
  T+1 由单测与纸面仿真覆盖。
- 停牌用前一交易日 volume=0 判定；当日 open=0 回退 pre_close 的情形
  在本数据窗口中未单独统计。
- 决策时间固定 10:00，非交易时段/集合竞价规则只由单测覆盖。

===== H145 =====
--- H145_A ---
## 复现顺序
```bash
python -X utf8 thesis_core_20261030.py
python -X utf8 thesis_data_factors_20261030.py
python -X utf8 thesis_full_agents_20261030.py
python -X utf8 thesis_finalize_20261030.py
python -X utf8 thesis_constrained_20261030.py
python -X utf8 thesis_daily_sim_20261030.py
python -X utf8 thesis_stage2_analysis_20261030.py
python -X utf8 thesis_stage2_deliverables_20261030.py
python -X utf8 thesis_stage3_conditional_20261030.py
python -X utf8 thesis_stage2_report_20261030.py
python -X utf8
--- H145_B ---
#### M3. 权重方案只有等权
- **位置**：`factor_backtester.py:896-897` `top_ret = sel["fwd_ret"].mean()`
- **现象**：选中股等权，无市值权/逆波动率/IC 加权。等权对微盘股过度暴露（配合 size β 马甲放大假 alpha）。
- **修复**：= #198 扫（至少扫市值权，因为等权天然偏小盘，是 size β 马甲的温床）。

===== H146 =====
--- H146_A ---
## 1. 统一流水线（所有来源共用）

`raw（原文+元数据+hash+N/A 标记） → clean（只做格式/键映射；不改数字/EID、不摘要、不压缩） → audit（规则硬闸/软 flag + 独立复算 + 已知坏样本必红；可选已校准 judge） → step_records（S1–S11 语义切步、target 只算当前步、prefix 原文、静态 suffix 无未来、seq 硬闸不截断、S5 structured/prose 标注） → buckets（题级/独立组/不把 step 当独立 n） → split（题级 + stock/date 分组；跨 split 近重从 train 删） → 进入训练候选池（未核项标 pending）`
--- H146_B ---
> 完整结论背后的历史：日线 GBDT/LSTM AUC≈0.50；分钟模型 0.588 永远猜跌（重训泄漏 0.711→0.510）；
> 估值 PE/PB/PS/PCF 全死；21 个技术因子全死；资金流/龙虎榜席位/涨停派生/读博弈全死；
> 网格超额 100% = 半仓暴露不是收割器。这些都在 `factor-graveyard.md` 里有据可查。

---

===== H147 =====
--- H147_A ---
c/thesis/fsm.py | 72456e9f561e3a93c10bb839d0c5b56cac900c3ea05e8c4494ffc7b6a82a6f81 |
| src/thesis/hard_gates.py | d02a3adae0764e15f0198f1742db68e5fdb0ce59ce5da28d4156d09399ba3944 |
| src/thesis/llm.py | d748da3746ba2c2c2fb2e2851b4c042190cce2278d958c2b095e99222a802237 |
| src/thesis/orchestrator.py | 1329da3d687ca95e0e59d0134f430b4ceeecc9e66e5e6f57965cc61bab96bd4e |
| scripts/run_thesis_experiments.py | 7f4ab1a5d8ab67dd12c0ca9725a41496e249a5fbc5f3a0a9ce32e80278ce3a06 |
| scripts/thesis/analyze.py
--- H147_B ---
lation: Internalizing CoT in SLMs*（ICML 2026 海报） | 中间 token 的计算可被蒸馏进参数、推理期可省 | 说明「推理链可迁移」有先例；但本件只测**训练目标形态** |
| *Concise Math Reasoning via Difficulty-Aware Distillation*（ACL Findings 2026） | 一律长链会造成 overthinking | 若 A 臂胜出，下一步应按难度截短轨迹 |
| arXiv 2609.37326（预印本） | 小模型「算到正确值却不落笔」 | 与本仓 max_dd/max_drop 的末位行为同构，留作分析假设 |
- ⚠ 全部为**二手证据**（论文），与本地实测结论冲突时以本地为准；本件判决仍按 §三。

===== H148 =====
--- H148_A ---
thesis_stage3_conditional_20261030.py
python -X utf8 thesis_stage2_report_20261030.py
python -X utf8 thesis_md_to_docx_generic_20261030.py thesis_paper.md thesis_paper.docx
```
环境：Python 3.11；pandas/numpy/python-docx；LLM 为 DeepSeek `deepseek-chat`（API key 从本地 `.env` 读取，不写入交付物）。
--- H148_B ---
## §3 「不管」清单（写下来是为了**防止悄悄加回去**）

| 项 | 为什么不追 |
|---|---|
| 推理能力（通用 CoT/数学） | 用户逐字排除；本项目无对应评测集 |
| 分类准确率（作为**目标**） | 目标轴是分析/推理/洞察；分类只作为**退化信号**存在 |
| 多模态 | 本项目数据是文本 + 数值；⛔ 不做 |
| 更大基座（换 32B/72B） | 单卡 8 GB；换基座会污染 D0/D1/D2 的可比性 |

---

===== H149 =====
--- H149_A ---
## 1. 唯一主指标：PGRS 成对盲评胜率
- **PGRS（PIT-Grounded Reasoning Score）**：同题、同 PIT pack、同学生协议（open-book）下，对学生输出与 baseline 输出做**成对盲评**（去模型身份、随机左右、长度控制），按 5 项各 0–4 分打分：
  1. **证据落地**：每个实质 claim 有 pack ID / 原文支持（无编造、无包外数字）。
  2. **时间有效**：只用 `available_at/pubDate <= as_of` 的事实；盘后公告按次日；未来日期=0。
  3. **计算/会计口径正确**：数值可复算、单位/币种/口径一致（PE/PB/财务）。 
  4. **备选/失效/不确定性**：给出反方证据、失效条件、confidence/data_gap。
  5. **缺数据/越界时校准**：允许 unknown / 拒答 / 降置信；不乱补。
- **主指标** = 成对盲评胜率（win = PGRS_student > PGRS_baseline；tie = 0.5；同时报 ties
--- H149_B ---
硬闸，不是能力轴） | **必须相等** | `mc4_regression_monitor.py` G2 / `mc4_field_regression.py` G2：两臂 `max_new_tokens` 必须相等 | ⚠ **否** | 实测：同 adapter 同 224 题只改 k ⇒ acc 9.38% → 89.73%（`finagent-decode-cap-is-falseneg-machine-20261022`）⇒ 预算不同 = 换了一把尺 |
| 10 | **成本 / 延迟 / 显存** | **不许退化** | `scripts/mc4_eta_model.py`（投影 ≤ 预算，provenance 从日志读、⛔ 不从 argv 读）· `scripts/mc4_preflight_gate.py` · F2′ 验收 T1-g（ms/token 比） | ⚠ **部分**：launcher 的 L1 每次起臂必过；L4 默认关 | L4 不跑时**必须打出来**（launcher 已打印「⚠ L4 探针未跑」）；⛔ 不许让它看起来像跑过 |
| 11 |

===== H150 =====
--- H150_A ---
⭐ 但对**复合**无效（⭐ 仍 −3.12% ✗）✗
   ⇒⭐ 且 ⭐ **最优带宽是信号速度的函数** ✗（⭐ AC(1)：⭐ sk20 +0.92 ｖｓ leg_day −0.008 ✗）✗

⭐ ② ⭐ **层与层之间会互相抵消** ✗（⭐ 同族第 3 次 ✗）✗：
   ⭐ 合成 `mom120`＋`slow`（⭐ 近正交 +0.0077 ✗）✗ ⇒ ⭐ **IC 层 t 2.93→4.03（升 ✗）** ✗
      ⭐ 而 ⭐ **净10 4.83%→5.72%（低于单 slow 的 6.68% ✗）** ✗
   ⇒⭐⭐ ⭐ 即 ⭐ **IC 层的提升 ≠ ⭐ 可下注金额的提升** ✗ ⇒ ⭐ 等权给弱信号 50% 权重 ⇒ ⭐ 稀释了最强的那条 ✗ ✓
--- H150_B ---
c/thesis/fsm.py | 72456e9f561e3a93c10bb839d0c5b56cac900c3ea05e8c4494ffc7b6a82a6f81 |
| src/thesis/hard_gates.py | a1644b6dcc6e93ad9329b07e779d3e8a5bef72b6a33d7d1acfdfd875675e11c8 |
| src/thesis/llm.py | 3cab422e2ef6c8059d8a1060f9df91b3df24eda21dfd181a4ef90ee17f89c3c1 |
| src/thesis/orchestrator.py | b92efd6e11e837a79b6cc2a71fbcf17090a85217c7cee789cc72e84e64333d22 |
