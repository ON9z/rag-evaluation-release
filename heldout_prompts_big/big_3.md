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

===== H051 =====
--- H051_A ---
## 3. 场次 = 难度档（结构性，不是贴标签）

每族先生成 **36** 个参数化实例 ⇒ 按 `complexity`（= 运算步数 + 干扰项 + 取整敏感步）升序
⇒ A 取最易 12、B 取中间 12、C 取最难 12。

**可证伪断言（生成器里就跑）**：对**每个族**，`max(complexity|A) ≤ min(complexity|B)` 且
`max(complexity|B) ≤ min(complexity|C)`。任一族不成立 ⇒ 生成失败，⛔ 不出卷。
（双向夹逼：放松方向也红 —— 只断「C 比 A 难」会让「三档全一样」通过。）

⚠ `complexity` 是**绝对量**，各族步数不同 ⇒ 夹逼只能**族内**做，跨族比大小没有意义。

---
--- H051_B ---
。
理由不是「顾问说过」，而是：**一个恒返回 false 的开关，它的开与关在任何输入下都产不出读数**
—— 这正是「判据会不会恒真/恒假」那条规矩要拦的东西。保留它只会制造「我们试过了」的假象。

⚠ 连带：torch **2.10** 起才统一到 `PYTORCH_ALLOC_CONF`；本机 torch **2.6.0** ⇒ 只能用旧的
`PYTORCH_CUDA_ALLOC_CONF`。写错名字 = 静默无效。

===== H052 =====
--- H052_A ---
## 7. 诚实护栏（FinAgent 铁律，全部落实）

1. **幸存者偏差**：候选 universe 用 `stocks` 表（含退市股），`delist_date > asof` 才进，退市股在退市前**正常参与选股**（不是事后剔）。#13 已修，本回测必须复用。
2. **look-ahead**：选股用 `trade_date=asof` 月末快照 + `date<=asof` 价格/波动；**买卖都次日执行**（季度调仓次日、恐慌信号次日、换股次日）。`red_flag_guard` 的点内时间安全是 P1 必查项。
3. **成本诚实**：按笔精确（fee_calculator）+ 滑点 + 涨跌停硬断言 + churn 成本，缺一不可（#60 成本模型修正的教训）。
4. **不臆造**：打新不做逐只模拟（无数据），只做期望值建模并显式标 regime 依赖（乘数档）。
5. **反直觉检查**：若结果「太好」（超额 >10%/年），先怀疑 beta 暴露（红利低波在大盘涨时也涨）、打新 yield 口径、或 qfq 是否真全收益，而不是信。

---
--- H052_B ---
标注、**未核官方模型卡**，待核）；h=60 (2025-03-17) 移出 train；D1 语料重建：5 记录 → 70 样本（65 维块+5 weights），`_mc4_build_d1_v2.py --max-date 2024-06-30`，manifest rule_version `d1_build_v2.1_20261215_maxdate_2024-06-30`。
  2. **LAP 未校准前不得作否决闸**：本机实测 forced 臂 96% 答 down、unknown 臂 P(unknown)≈0.998–1.0 ⇒ 无动态范围；校准要求：人工平衡集、分臂混淆矩阵/阈值/灵敏度/特异度/校准曲线/跨提示稳定性、弃权复核、正负对照；校准前只报「仪器不可测」。
  3. **数值一致三层**：同源表格精确重算→1e-6；叙述近似→有效数字/相对误差；DB 交叉核验→声明容差（3–10%，复权/源差，details 人审）；⛔ 不跨层。
  4. **step 级 loss 等价条件**：与完整链 NLL 等价仅当每 step 条件于同一完整前缀、mask 一致

===== H053 =====
--- H053_A ---
`max_tool_calls=6` · `max_tokens=800` · 工具结果经
   > `src/agent/tool_result_boundary.wrap_tool_result` 加 nonce 边界）。
   > ⇒ 正确的句子是「**评测面**从没执行过工具」，⛔ 不是「仓里没有执行工具的代码」。
   > ⭐ 这条订正也**改了这一面的装置来源**：探针必须**复刻部署那条路**（见 §4），
   > ⛔ 不许自造一个「每轮吐 JSON」的文本协议 —— 自造协议会把 `output_format` 那一族失败
   > 从老师身上搬到我的装置上，两样分不开。
2. **为什么这条要紧**：10-23 审计把「老师在这套装置上的失败」逐条读完了 `why`，
   结论是**没有一条落在金融能力上**（题面契约 / 金标 bug / 壳 / 预算）。
   ⭐ 但那个结论的作用域**只到「单发选择」**。**多跳执行**这一格是**空白**，⛔ 不是「已判死」。
3. **本面的难度来源必须是「中间值不在题面里」**，⛔ 不是「少写一句话」。
   反例（
--- H053_B ---
- **动量/反转（7）**：`ret` / `rel_ret` / `sector_rel_ret` / `close_pos` 中性化后 **IC≈−0.04、净 t≤−1.8**；
  20 日动量在本样本是**反转**。`max_ret_20`（取低值）IC +0.059、但十分位净 t=−0.36（单调性不足）。
- **波动（3）**：`idio_vol`（低波）IC +0.065、净 t=0.08（方向对，力度不够）；`ret_vol` IC −0.055。
- **流动（5）**：`turnover_avg`（取高）IC −0.053（低换手更好）；`amihud_illiq` 无信号。
- **估值（8）**：`pb` +0.023、`bm_lf` +0.029、`bm_ttm` +0.029，均 t<0；估值字段 2026-09 断供。
- **规模（1）**：`size`（做多小盘）IC −0.030、净 t −1.41 ⇒ 本样本小盘不占优。
- **资金流（5）**：`main_net_flow` IC −0.024（净 t −2.28）；`moneyflow

===== H054 =====
--- H054_A ---
```bash
py -3.11 -m scripts.run_thesis_experiments --arm multi_agent --date 2026-12-09 --limit 5
py -3.11 -m scripts.thesis.analyze --prefix dev50v3 --out-dir docs/thesis/devv3
py -3.11 -m scripts.thesis.analyze --prefix test50v3 --out-dir docs/thesis/testv3
py -3.11 -m scripts.thesis.analyze --prefix holdoutv3 --out-dir docs/thesis/holdoutv3
py -3.11 -m scripts.thesis.bootstrap_ci --prefix dev50v3
py -3.11 -m scripts.build_thesis_docx
py -3.11 -m pytest tests/thesis tests/test_beta_gateway.py -
--- H054_B ---
## 外部方法来源（2026-12-09 18:24，谷时检索；通道 `logs/tmp/_ds_search.py`；⛔ 二手不替代实测）
| 来源 | 用途 |
|---|---|
| nostalgebraist 2020「logit lens」 | A1 的仪器出处 |
| Heimersheim & Nanda 2024, *How to use and interpret activation patching*（arXiv 2404.15255） | A2 的地板/双向/同位置规范 |
| Zhang & Nanda 2024, *Towards Best Practices of Activation Patching*（arXiv 2309.16042, ICLR 2024） | A2 的指标与陷阱 |
| ACM Computing Surveys 2026, *Bridging the Black Box* | 干预式 vs 归因式的边界（支撑 §0 的「因果」要求） |
| TransformerLens / IRTK（JAX）实现参考 | 仅作实现比对，⛔ 不

===== H055 =====
--- H055_A ---
### 1.4 事件日 `[①]`
- 事件日 = `pub_date`（真实公告日，`[我]` 实测非空 179,330/211,842，2016-04-08→2026-08-31）。
- **入场锚 = `pub_date` 之后的第 1 个交易日**（假设盘后披露）。
- ⚠ `[①]` 点名的风险 + `[②]` 的裁定：**公告日未分盘前/盘后** ⇒ 全部靠 **§10 的 P10 诊断**，
  而 `[②]` 逐字：**这个诊断「不能区分盘前披露与提前泄露」**，
  最多只能说「**信息在公告日 0 收盘前已部分进入价格；`+1` 锚可能【低估】即时反应**」。
  ⛔ **不许**把它写成「证明了盘前披露」或「证明了泄露」。

---
--- H055_B ---
| 项 | 读数 | 怎么量的（可重跑） |
|---|---|---|
| 工具数 | **13** | `get_tool_registry().names()`（需 venv 3.11，见下注） |
| 现有装置是否执行工具 | **否** | `logs/tmp/_mc4/_probe_v9_contract_sweep_20261023.py:159-190`：请求体只有 `system`+`user` 两条消息，**无 `tools` 字段、无工具回喂**；产物 `rows[].raw` 就是模型吐的那段 JSON |
| 老师件的发现面 | 1787 份 ≥2KB json · 两形并扫 | `_teacher_failure_phenomenon_census_v2_20261101.py`（rc=0 · `_census_v2_clean_20261101.log`） |
| 冻结面最高准入构念 | **5/8**（`mc4_exam_v4`） | 同上 ④ |
| 全仓唯一 ≥6 | `probe_v4c` **7/8** | 同上；而它是 10-23 审计逐条判死

===== H056 =====
--- H056_A ---
**③ 再往上追一层：`_chain_four_arms.sh` 自己有没有执行者？**

```
grep -rnE "(bash|^sh |source )" logs/tmp/_mc4/*.sh scripts/* | grep _chain_four_arms
→ 只有它自己 `:34-36` 的三行「用法」注释
```

⇒ **零执行者**。它是**手动入口**：得有人敲 `bash logs/tmp/_mc4/_chain_four_arms.sh --go`。

**④ 有没有别的东西在定时跑它们？**（⛔ 上一版这个问题我答错过，见下）
--- H056_B ---
sonl` 12、`_v3_refusal_pool.jsonl` 40 | 同流水线清洗/标注原因 | 污染负例不进拒答训练；负池/拒答双面评测；类型见 CoT v2 §3 12 类负例 | 按正式配比 4%/4%/2%（最小30/30/15）候选 | **候选**；未校准 judge 不单独生成负例 |
| PIT 台账 / 盲测 / 校准 / 独立验证 / 多 horizon 池 | `_v3_blind_prompts_ob_pit.jsonl` 135、`_calib30_pit_prompts.jsonl` 30、`_val30_pit_prompts.jsonl` 30、`_v3_horizon_pool_pit_v2.jsonl` 60 | 只评测/采集题集，不入训 | PIT gate、stock/date/pair/prompt_sha 零重叠；`_v3_freeze_pit_20261217.json` active | calib30/val30 输出已生成；blind135 schema 输出 270 条已生成（preflight 57→72 strict j

===== H057 =====
--- H057_A ---
| # | 构念 | 依赖形状 | 真·中间值 | 先验难度来自 |
|---|---|---|---|---|
| T1 | `c_sym2ind` | 代码 → 行业（1 跳） | 行业名 | ⚠ **对照构念**（单跳，预期接近满分；⛔ 用它当靶子） |
| T2 | `c_ind2members` | 行业名 → 成分股（1 跳） | 成分列表 | ⚠ **对照构念**（同上） |
| T3 | `c_chain2_ind` | 代码 → 行业 → 成分（**2 跳**） | 第 1 跳的行业名 | 第 2 跳的参数**只能**由第 1 跳给出 |
| T4 | `c_chain2_quote` | 代码 → 行业 → 该行业某只成分的行情（2 跳） | 行业 → 成分 → 代码 | 两跳都是**开放式**（结果不唯一 ⇒ 必须按契约的选股规则收敛） |
| T5 | `c_port_pnl` | 组合持仓 → 逐只行情 → 加权盈亏（**3 跳 + 聚合**） | 持仓清单 + 每只现价 | 聚合 + 逐只调用，**任一只漏了答案就错** |
| T6 | `c_ind_di
--- H057_B ---
⚠ 一条**当场抓到的量具错**（写在这里因为它是这个 runner 的第一版）：
最初我把「输出里出现 `判不了`」直接判成 `UNDECIDABLE`，于是 `version_face_reading.py`（`rc=0`，它整体判得很清楚）
因为**逐条比较**里那句「此 n 下结构上够不着显著（=判不了，⛔ 不等于没差别）」被误判成整件判不了。
⇒ 改成 **`rc != 0` 且** 输出含 `判不了`。教训：**关键词命中 ≠ 整件判决**，
量具的主通道必须是件自己的 `rc`，词只是副证。

---

===== H058 =====
--- H058_A ---
### 9.2 失败案例库
`failure_cases.md` 至少包含：REV-001/002（评审拒绝率0%、简化版剔除mom12）、FAC-001（4/8方向翻转）、AGT-001（Agent未优于IC top3/等权）、COST-001（成本侵蚀/30bp盈亏平衡）、APR-001（近似影响）、RAND-001（随机权重52分位）、OOS-001（45月功效/滚动69月）。每个案例绑定当时日志/JSON，不做事后挑选。
--- H058_B ---
| **0** |
| 计划任务（`schtasks /query`） | **293** 行 | **0**（唯一的 grep 命中是 `La57Cleanup` 里的子串 `a5`，假阳性） |

> ⚠ **一条我差点写成结论的假阴性**：我第一次查钩子时，用一段 python 解 `settings.json` 的 `hooks` 键，
> 它**什么都没打**，而 SessionStart 明明在跑 ⇒ 那是**我的量具坏了**，⛔ 不是「没有钩子」。
> 同一次 `schtasks //query` 直接报「无效参数 `//query`」—— 而我把那句的 `wc -l = 0` 读成了「0 个计划任务」。
> ⇒ [[work-style-failed-may-be-my-instrument]] / [[work-style-name-level-census-is-not-object-level]]：
> **一条失败的查询，⛔ 不是一条「没有」的结论。** 两处都换通路重查后才是上面的 6 / 293。

===== H059 =====
--- H059_A ---
许用包内数据 + 审计包外数字/未来日期 + 教师 LAP/闭卷探针 |
| **DeepSeek 定位** | **非 PIT 老师**：PIT 包只约束输入不约束参数记忆 ⇒ 只作辅助/对照，不得称「PIT 干净标签」；训练主力优先 i问财 deep（需审 CoT 未来引用）或其他可验证 PIT 源，如实标注限制（R16） |
| PIT 包 | 严格 ≤date：行情/估值（raw close 默认；as-of 复权因子证明前 qfq 禁用/unknown；见 §20）、5/20 日收益、60 日高低、资金流 5 日、评级 90 日、finance_pit（pubDate≤date，区分 statDate/修订）、指数、公告覆盖（2026-05-18 起，前此 unknown）；包版本 hash 冻结 |
| 老师 API 非确定 | temp0、锁模型快照/版本、prompt 版本号、缓存键(prompt_sha+model+version+temp)、幂等重试、schema 校验、拒答/幻觉统计；保存原文与请求元数据 |
| **WorkBuddy 单窗口污染（用户裁定 20
--- H059_B ---
| ⭐ 维度 | ⭐ 首次实现 | ⭐ 信号 / 目标 | ⭐ 判决 | ⭐ 与本线旧"关闭" |
|---|---|---|---|---|
| ⭐ **E1**（⭐ OI/资金流 ✗）| ⭐ ✅ | ⭐ `open_oi` 变化 → ⭐ 夜盘段收益 | ⭐ ⛔ **未过**（⭐ 2.943 ｖｓ 4.066 ✗）| ⭐ ✅ **一致** |
| ⭐ **E3**（⭐ 日内动量 ✗）| ⭐ ✅ | ⭐ 前夜收益 → ⭐ 日盘收益÷√RV | ⭐ ⛔ **未过**（⭐ 2.914 ｖｓ 3.901 ✗）| ⭐ ✅ **一致** |
| ⭐ **E14**（⭐ 会员持仓 ✗）| ⭐ ✅ | ⭐ 前 5 名净持仓变化 → ⭐ 夜盘段收益 | ⭐ ⛔ **未过**（⭐ 2.278 ｖｓ 4.367 ✗）| ⭐ ✅ **一致** |
| ⭐ **E22**（⭐ 窄窗扫描 ✗）| ⭐ ✅ 由 30 分钟窗族覆盖 | ⭐ — | ⭐ ✅ E10 过（⭐ 流动品种 ✗）| ⭐ — |
| ⭐ **E24**（⭐ 产业链 lead-lag ✗）| ⭐ ✅（⭐ **加真滞后** ✗）| ⭐ 上游当夜 →

===== H060 =====
--- H060_A ---
1/81 失败 = 工具选择；免费内容测试 11/12 | 一手 | **撤回「真超越」**；改记契约遵从 + 别名表注入 |
| **选股表选面** | DeepSeek 49/50、Hy4 6/6（满分） | 一手 | 单列排序 = **代码该做的事** ⇒ 仪器，非选股 |
| **结果消费** | 10/10（显式 count + 计数提示）；无提示 8/10；152 条让模型数 ⇒ 答 54 | 一手 | G2/解码：协议成立，但**依赖显式 count**；模型不会数长列表 |
| **空回复伪影** | DeepSeek 选股 22% → 修 token 预算后 98% | 一手 | 方法学：老师读数先查空回复（空 ≠ 错） |
| **后缀评分 bug** | 妙想 0 重叠 → 归一化后 31 ok/50 | 一手 | 方法学：评分器必须先喂已知样本自证 |
| **flow 检索** | 训练 2026-11、评测 2024-08 零重叠；SFT 0/60；单位混用 302/900 | 一手 | 检索任务 ⇒ 工具/插件；SFT 无用 |
| **portfolio
--- H060_B ---
09475  VERSION_ONE_SIDED  版本等价性（同精度）` |
| 16 | 硬件/拓扑 | **部分**（精度半 ✅ / 拓扑半收线）（㉝·16 · ㉟：10 个对象词在 `src scripts evals` 全 0）｜`partial` · 有 · 有 · — | `python -X utf8 docs/llm-lifecycle-paper-20261029/run_lifecycle_faces.py --face 硬件/拓扑` | `rc=0` · `⛔ 硬件/拓扑  partial  有  有  —` |

===== H061 =====
--- H061_A ---
### 7.3 统计严谨性
- FDR：12个检验，原始p<0.05为0，BH q≤0.10为0；
- 1000次block bootstrap：传统/单LLM/完整7角色年化95%CI分别跨0；
- 手工White Reality Check：p=0.044（单LLM vs 传统），但FDR后不显著、涨跌停后失效；
- 随机权重200组：完整7角色年化/夏普位于第52.5%/52.0%分位（`statistical_tests.json`、`spa_results.json`）。
--- H061_B ---
#### L2. 多日动量窗口跨越送转断点仍污染
- **位置**：`factor_backtester.py:287-288` 注释自认
- **现象**：`|ret|>30%` 断点只堵「单日 close 收益」；ret_5d/20d 等多日动量窗口若跨越断点仍会污染。当前活因子不读 close 收益所以没爆，但 `sector_ret`/`sector_rel_ret` 读 close 收益会受影响（其证伪结论可能含此噪声）。
- **修复**：断点行应在「连续 close 分段」上切断多日动量，而非仅置单日 NaN。

---

===== H062 =====
--- H062_A ---
### 7.2 LLM稳定性
温度0.2重复5次：样本外年化 1.61%/0.19%/-0.24%/0.96%/3.48%，夏普 0.086/0.012/-0.015/0.066/0.215；权重余弦 0.868–0.986。温度0.7重复3次：年化 3.45%/7.21%/1.81%，夏普 0.244/0.469/0.117。候选拒绝率 **0%**；单次LLM结果不能作为稳定性证据（`llm_stability.json`）。
--- H062_B ---
## 9. 最终决策点（已定，用户可再改）

| 决策 | 定案 |
|---|---|
| 打新基准 + 敏感度 | 近三年市场分列（沪8.5%/深4.84%）做基准；乘数档 0×/0.5×/1×/1.5×（弃 17%） |
| 窗口起点 | 2018-02（含熊市试金石，8.5 年） |
| 恐慌退出 | 参数化：fixed_20（基线）vs trail_ma10（用户提议），P1 对比后定 |
| 成本 | 复用 fee_calculator 精确笔计 + 印花税分段 + 新增滑点（个股0.1%/ETF0.02%）+ 涨跌停硬断言 |
| 硬触发 | 复用 `hard_trigger_scan`（5 绝对阈值，显式列出）；另跑「仅季度全量」对照 |
| 打新联动 | 按当日盯市市值浮动（随底仓回撤下降），ETF 不计入 |
| 孵化账户 | 2% 封顶、单独成表、不计主 NAV；准入=factor_researcher A1-A5 存活候选（非已证伪死因子）；提拔=风险调整+统计显著（非 30%/年目标） |

---

===== H063 =====
--- H063_A ---
### 5.2 v4 的两级判决

**主判决 —— 以「构念面」为推断单位的配对差值检验**
1. 每个构念面 `c` 先算一个数：`Δ_c = mean_{i ∈ c}(ok_student(i) − ok_teacher(i))`
   （48 题：A 卷 24 + B 卷 24，**同一构念的两卷合并**成一个 cluster）。
2. 对 8 个 `Δ_c` 做**单样本双侧 t 检验**（df=7，α=0.05）。
   `WIN ⇔ mean(Δ_c) > 0 且 p < 0.05`；`LOSS ⇔ mean(Δ_c) < 0 且 p < 0.05`；否则 `TIE`。
3. ⭐ **推断单位必须是构念面，⛔ 不是题**：同一构念内 48 题同模板、强相关，按题做检验会**反保守**
   （这正是 v3 用 session 级符号检验的理由；v4 保留这个理由，只把「取胜门槛」换成 t 检验）。
--- H063_B ---
| 项 | 数 | 是哪些 |
|---|---:|---|
| 面（分母） | **16** | A5 §2.5.1f 的 16 行 |
| 产出行的面 | **16** | 16/16，无一面因解析失败而缺行 |
| 逐面命令实跑 | **16** | 16 条 `--face` 命令**逐条跑过**，`runner_rc` 全为 `0`。<br>⚠ **这 16 次是【运行器】跑了 16 次**，⛔ 不是「16 面各有判据且全跑过」：**判决件只跑了 5 次**（`with-artifact 4` 面），**12 面 `judge_files=—`**。 |
| 跳过（SKIPPED） | **0** | 没有一条命令因文件不在而跳过 |
| 判不了（UNDECIDABLE） | **2** | 评测/课程 · 持续学习/抗遗忘 |
| `RUNTIME-BLOCKED` | **2** | 同上两条 —— 判决件自报 `缺 13 件 ⇒ rc=2（判不了）` |
| `PENDING-D2` | **1** | 蒸馏（⛔ 未填） |
| 点名了判决件的面 | **4** | 推

===== H064 =====
--- H064_A ---
## /mnt/workspace：能保数据，不能保进程

官方 Docker 创空间文档写得很清楚：

> 每次 Docker 创空间重启时，磁盘上默认写入的数据都会丢失。如果需要持久化
> 存储，您可以使用 `/mnt/workspace` 目录来存储数据。该目录挂载在一个持久化
> 卷上，这意味着写入此目录的数据将在重启后保留，但是当用户转移、重命名
> 创空间时数据仍会丢失。……`/mnt/workspace` 卷仅可在运行时使用，
> Dockerfile 构建阶段无法使用。

因此：
--- H064_B ---
cs/llm-lifecycle-marathon-20261028.md` | 2026-10-28 | 未在本轮哈希表 | 马拉松→LLM 首版 16 面 |
| `docs/research/lifecycle-marathon-formalization-20261031.md` | 2026-10-31 | `ac6250ce230068f79614c46efdd5afdc5c6d21c2d01ec670f47a0e63b5d8be91` | 16 行机制映射 + 迁移判据 + P0–P4 候选 |
| `docs/research/marathon-lifecycle-spec-20261101.md` | 2026-11-01 | `caa369698aa2b1a2225dccd0bef5ca74c87d48f62aca2a767ee747e1eaef54ad` | 15 域规格 + 无对应/贡献/缺口 + 追加 |
| `docs/research-marathon-llm-lifecycle-20261102.md` | 2026-11-02 | `b2b9b7abc

===== H065 =====
--- H065_A ---
= violation 实例/任务（不是“违规任务比例”）；
- 迭代步数均值/中位/触顶率；
- `calls_per_task`、tokens、时延；
- 辅助：有效订单率、弃权率、风险调整损失。

> **实验版本说明**：v1 因 `load_tasks` 使用当日 close/全天 amount/全天 volume 而带有前视偏差，已作废。v2 未按预注册窗口，只作探索性记录。v3 还修了一个仪器缺陷：`LLMClient.chat_structured` 把结构化结果放在 `parsed`，旧 harness 读的是 `data`，导致所有 LLM 臂实际使用回退候选；修复后 v3 才真正读取模型输出。修复前的 v3-preliminary 数字不引用。`docs/thesis/freeze-v3.md` 记录最终冻结哈希。
--- H065_B ---
### 5.2 方向性发现
- carry 验证集为负、样本外为正，方向不稳定；不能直接套用境外商品“高carry稳定正收益”。
- 短周期（1–3月）更接近反转而非持续动量；`mom12_1` 弱正但不显著。
- 高波动样本外显著预测低收益（`vol12` Test RankIC -0.109），且分组单调；与部分境外先验相反。
- 库存/持仓/流动性方向不稳定；8个因子中4个验证→测试异号（carry、mom3_1、rev1、inv_z）。

===== H066 =====
--- H066_A ---
## 错误

`400 bad_request/bad_pagination/bad_version/bad_horizon/bad_account`、
`401 unauthorized_*`、`403 unauthorized_scope`、`404 not_found/*_missing`、
`409 spec_unavailable`、`429 rate_limited`、`503 catalog_missing`。
错误响应不回显内部异常或绝对路径。
--- H066_B ---
## 产物

- 论文：`docs/thesis/FinAgent_thesis.docx` / `.md`
- 结果：`docs/thesis/devv3/`、`testv3/`、`holdoutv3/`；
  影子/纸面：`logs/thesis/sim/{shadow_audit,paper_sim}.json`
- 预注册：`docs/thesis/prereg.md`、`freeze-v3.md`
- 代码：`src/thesis/`、`scripts/run_thesis_experiments.py`、`scripts/thesis/analyze.py`

===== H067 =====
--- H067_A ---
*同一次运行的证据） | C101 `M_bf16 167 / M_nf4 145 / n 203` |
| 10 | 持续学习/抗遗忘 | §2.2 行10、§4.5 | reprinted | **有** | 另外 5 个 seed 的 `four_arm_verdict.py` 读数 + `#4b` 的复现剂量入口 | **做了没接**（1/6 seed ⇒ 只记方向；2026-11-01 起有判据件，⛔ 不在自动通路上） | `four_arm_verdict.py` `rc=2 [UNDECIDABLE]`（同上）· ⭐ 2026-11-01 新增 `_agentB_antiforget_20261101.py` `rc=1`（`ANTI_FORGETTING_VIOLATED`：`v5→v6` 毛损失 23 题 / 率 0.02266 > 最坏单对地板 0.01379 / `p=0.0161`；`v3→v5` 是刀刃 0.01382 vs 0.01379 ⇒ 不显著）· ⛔ 不在自动通路上 |
| 11 | 多模态 | §2.2 行11、§4.4 | **recompute
--- H067_B ---
### 11.4 对 P2 引擎的直接结论

1. **红利底仓 sleeve**：有效窗口 = 2020-12 起；预热期（2018-02~2020-11）= 100% 现金逆回购。
2. **恐慌 sleeve**：退出用 **fixed_20**；入场阈值暂留 z>2（live 一致），z 收紧问题进 P4 敏感度。
3. **打新 / 逆回购 sleeve**：不受预热期影响，可全程 2018-02 起。
4. **成本**：恐慌 sleeve 全程计 ETF 佣金 + 滑点（无印花/过户），个股 sleeve 用 fee_calculator + 印花税时变分段。

---

===== H068 =====
--- H068_A ---
### 1.1 六要件

| # | 要件 | 本仓落地 | 缺了会怎样 |
|---|---|---|---|
| 1 | 数据版本 | `stock_daily_qfq`，含退市者，PIT 宇宙 | 幸存者偏差 |
| 2 | 信号协议 | t 收盘算分；只用 ≤t 的信息 | 前视（未来函数） |
| 3 | 组合规则 | Top 10% 等权（可换） | 结果不可复现 |
| 4 | 执行规则 | t+1 开盘买；涨停/停牌顺延≤3 日；t+h 收盘卖；跌停/停牌顺延≤5 日；动态成本 | 纸面收益 |
| 5 | 结果观测 | 前向 h 日收益，同一宇宙等权为基准 | 无金标 |
| 6 | 判据 | 预注册：IC / 分层 / 净超额 / t / DSR | 事后挑口径 |

**测试集** = 一串决策日（walk-forward）+ **一个永不动用的最终 holdout**。
holdout 必须：预注册判据、只动一次、盲法封存；否则它不是 holdout，是第二个训练集。
--- H068_B ---
料 12-gram 池有**任何**交集 ⇒ 红」，
   实测判红 60 条 —— 其中 48 条是 S2 共用财报术语「归属于上市公司股东的净利润」（覆盖率 **0.0198**）。
   ⇒ 改为**反向 containment**（语料里某一道题被本题覆盖了多少）。分离带实测：
   同一道题 **1.000** / 只换一个槽位值 **0.818** / 共享术语 **0.130**。
   判决线 = **0.90**；0.60–0.90 **只报不判**（`near_reuse`）。

===== H069 =====
--- H069_A ---
## 10 输出契约（JSON，`[①]` 要求字段齐全）

```
benchmark_used · cap_percentile_median · placebo_ar_m20_m1
event_count · events_after_dedup · dedup_rule
null_holding_days_ratio
restatement_suspect_n · restatement_suspect_ratio
dirty_dropped_n (按 §8 分规则)
ar_by_horizon : { "+1":…, "+5":…, "+20":…, "+60":… } × { V1, V2, V3 }
naive_t · calendar_t_NW_active · calendar_t_NW_allcal
cluster_t_yrmoind · bootstrap_ci_pubmonth
pit_audit_pass
```

⭐ `[①]` 逐字：**这组字段齐全 + 脚本预注册 ⇒ 「PEAD 重测本身」就算做完**（⛔ 不要求显著）。

---
--- H069_B ---
### 2.1 商品期货因子
商品期货的动量、carry/展期、库存与持仓因子在境外市场有大量证据（Jegadeesh & Titman, 1993; Fama & French, 1993; Gorton & Rouwenhorst, 2006; Hong & Yogo, 2012）。但中国商品期货在交割制度、投资者结构、涨跌停与保证金制度上不同，因子方向不能直接外推。本文把“方向是否稳定”作为独立检验对象，而不是默认沿用境外先验。

===== H070 =====
--- H070_A ---
# MC-4 评测预注册（v1.5，2026-12-16，先写尺子再训练）

> 依据：框架 v1.5 §8 + 顾问（DeepSeek research 2026-12-16）+ 文献：ACL2025 *Capture the Key in Reasoning*（关键步骤约 4.7%）；ACL2026 CoT compression；CoTCD；FinNLP2026 / NBER w35247 / FinCutBench 2026（PIT / 参数前视）；ReasonFlux-PRM 2026。
> 本预注册在训练/盲测之前冻结（写入 `_v2_freeze_1_2.json`）；任何改动须新版本号 + 修订历史，⛔ 静默改口径。
--- H070_B ---
```
⭐ 砖 37 ⭐ **"⭐ 超时必须 ≥ ⭐ 它包住的那一段 ⭐"** ✗：⭐ 日盘单持 **52 分钟** ✗
   ⇒ ⭐ 而外层 `timeout=900`（⭐ 15 分 ✗）＋ ⭐ 内层 `timeout=1800`（⭐ 30 分 ✗）**都短于它** ✗
   ⇒⭐⭐ ⭐ 结果 ⭐ **14:20 引擎被杀** ✗ ⇒ ⭐ 教训 ✗：⭐ timeout 要按"⭐ 被包住的【最长】时长 ⭐"设 ✗、
      ⭐ 不是按"⭐ 我以为它多快 ⭐"✗（⭐ 速查 `grep timeout=` ✗）
⭐ 砖 38 ⭐ **"⭐ 独立进程 = ⭐ 真实的最后一道 ⭐"** ✗：⭐ 引擎死了 ✗、⭐ 编排器死了 ✗
   ⇒⭐⭐ ⭐ 而 ⭐ **看门狗照常在 14:57:08 按 `deadline` 平仓** ✓（⭐ 14:57:28 `WATCHDOG_CLOSED` ✗）
   ⇒ ⭐ 分层设计**首次在真实故障下被验证** ✓ —— ⭐ 若全在一个进程里 ⇒ ⭐ 今天就是裸奔 ✗
⭐ 砖 39 ⭐ **"⭐ 事毕即退 ⭐"** ✗：⭐ 看门狗**平成功却不退出** ✗

===== H071 =====
--- H071_A ---
## 1. 定义/契约/框架（候选规范层）
| 文件 | 日期/版本 | sha256（前 64 位显示） | 角色/依赖 |
|---|---|---|---|
| `docs/mc4-distill-training-framework-20261215.md` | v1.0–v1.6，2026-12-16 02:21 | `b46f1a1ce3c068a4d11d09baefe41bc6fb87de2035861cb7ed834631f27a0a85` | 执行框架主文档（待核）；引用 §1–§19；依赖全部下游规范 |
| `docs/mc4-deepseek-cot-distill-v2-20261216.md` | v2，02:20 | `5571d055c2879054167a6d961e65f03d369cd6f11303bbcb3cb581beea8a025d` | CoT v2 设计；引框架 v1.5/v1.6、advisor notes、文献 |
| `docs/mc4-eval-preregistration-20261216.md` | v1.5，02:20
--- H071_B ---
## 2. A1 结构审计（124 条，机械可查部分）

| 族 | 条数 | 发现 |
|---|---|---|
| FR 面登记册 | 44 | **status 用了 19 种字符串**（no_face 8 / ok 7 / data_missing 5 / pending 4 / partial 3 / face_teacher_saturated 3 / face_teacher_mid 2 + 10 种单例）⇒ 不可计数、不可比；**未归一化** |
| FC 面更正表 | 42 | **0 行引用产物路径** ⇒ 按 trace 判据全部「无法判定（缺产物）」；需补产物或降级为观点 |
| RT 复测登记册 | 12 | 7 行有产物路径；5 行无（含「不适用」的 RT12） |
| CL 结论台账 | 26 | 24 条产物在盘；C11/C12 如上；今天已复算并更新的：C14–C26（见 `docs/mc4-conclusion-ledger-20261214.md`） |

===== H072 =====
--- H072_A ---
解/调度/约束执行/异常/日志审计 | 第 6.1–6.5 | `data_view.py`、`fsm.py`、`analyze.py`、影子/纸面仿真 | 完成 |
| (5) 对比：多 Agent vs 单 Agent vs 无约束；四项指标 | 第 5.3–5.5 | v3 dev/test/holdout 三表（120/90/40 任务/臂） | 完成（稀疏 pilot；单 Agent 在 test/holdout 与 multi 同为 1.000） |
| (6) 消融：去约束/去反馈/去层次 | 第 5.7 | `no_constraint`/`no_feedback`/`flat`；`stages` 区分调用图 | 完成（`flat` vs `single` 只隔离角色框架；增益主要来自反馈修复） |
| (7) 设计原则与可迁移性 | 第 7 章 | FSM/反馈控制/系统边界 | 完成 |
--- H072_B ---
## §1 两个臂（只差一件事）

| | A0 = 现路径 | A1 = 长度分桶 |
|---|---|---|
| 每步行数 | 16 | 16（**不变**） |
| 样本集合 | 同一份 2062 行 | **完全相同**（集合相等） |
| `seq` / `grad_accum` / `lr` 表 / seed | 1024 / 16 / 现表 / 20261019 | **完全相同** |
| 行序 | 文件序（无 shuffle） | ⛔ **同样不动**（见 §6.3：排序会改变每步的 16 行 ⇒ 不再是等价改动） |
| 唯一变量 | — | **一个前向里塞几行**（batch=1 → k） |

⚠ A1 **不做 packing**（不把多条塞进一个 1024 窗口）；打包会改 `attention_mask` 语义，是另一个更大的变量，本轮不碰。

===== H073 =====
--- H073_A ---
| 时间 | 动作 | 完成判据（可证伪） |
|---|---|---|
| 10-28 今天 | 预检闸建成并双向自证 | rc 在 0/2 两侧各出现过一次（✅ 已出现） |
| 10-28 晚 | 基线数据观测：`content IS NULL` 是否从 327 下降 | SQL 计数 + `max_fetched_at` 前进 |
| 10-29 D1 出数 | 链自动评 1587 窗 → D1 vs D0 配对；守护跑 D1 vs 老师 | `_arm_verdict` 出格（A/B/C/D） |
| 10-29 | F2′ 等价性（T1-e/f）→ 若成立，量 P1 | 中块 ms/token 是否回到 ~9 |
| 10-30 | 3B 筛查臂基线（K 层 + ms/token） | 两数落地，无论好坏 |
| 11-01 | 能力矩阵 + 两把回归尺**各接各的判决件**（K 层→`mc4_regression_monitor.py`；窗口→`mc4_field_regression.py`） | 两份文件存在 **且被各自的判决件读取**（⛔ 「能跑」不算，⛔ 也不
--- H073_B ---
### 3.5 反馈控制视角

把候选订单与 A 股约束视为被控对象，violation 为误差信号：

- 传感器/比较器 = 约束校验 Agent；
- 控制器 = 反馈调度 Agent（把 violation 转为修正提示/确定性修复）；
- 执行器 = 候选生成 Agent（LLM 或规则）；
- 饱和 = 迭代上限 K；稳态误差 = 最终 violations；振荡 = 同一 violation 连续重复。

系统不追求“最优控制”，而追求**有界稳定**：在 K 轮内收敛到 0 违规，或明确失败；用收敛步数、触顶率、重复违规率衡量，而不是只看最终收益。

![图 3-3 反馈控制回路](figures/control_loop.png)

===== H074 =====
--- H074_A ---
_schema_dev_eval_base.json` | n=66；tokens=20133；mean_nll=1.264432 |
| `logs/tmp/_mc4/_v3_schema_dev_eval_pilot.json` | n=66；tokens=20133；mean_nll=0.747767（adapter `_adapter_v3_schema_rawv1_pilot`） |
| `logs/tmp/_mc4/_train_v3_cot_pilot.log`（13:37） | 367 rows / 45 opt steps；stepend 6 loss=1.3309；在途 |
| `logs/tmp/_mc4/_gpu_queue_state.json` | done 含 `v3_schema_*` 等；attempts 含 `v3_cot_pilot_train_rawv1=1`（进行中） |
--- H074_B ---
e.py` ／ `_fcup_band_w30all.py` |
| ⭐ 标定（⭐ 对原始阳性对照 ✗）| ⭐ `logs/tmp/_fcup_v2_calib.py` |
| ⭐ 30 分钟窗族（⭐ E10 ✗）／ NFP 版 | ⭐ `logs/tmp/_fcup_v2_w30.py` ／ `_fcup_v2_w30nfp.py` |
| ⭐ 正式报告（⭐ 9 节 ✗）| ⭐ `logs/tmp/_fcup_v2_main_RESULT.md` |

===== H075 =====
--- H075_A ---
```bash
PYV=C:/Users/<USER>/venvs/train-qlora/Scripts/python.exe    # 3.11.9（3.14.6 缺 structlog）
python -X utf8 evals/_gen_probe_v4b.py && python -X utf8 evals/_gen_probe_v4c.py
python -X utf8 evals/_gen_probe_v4d.py && python -X utf8 evals/_gen_probe_v4e.py
$PYV -X utf8 evals/_probe_v4_selftest.py logs/tmp/_mc4/probe_v4c/tasks.jsonl     # 双向自检
$PYV -X utf8 docs/audit-20261014/mc4-ruler-run.py --dir logs/tmp/_mc4/probe_v4e \
     --model deepseek-flash --tag teacher --repeat 3 --max-tokens 6000
$
--- H075_B ---
ifecycle_faces.py --face 结构` | `rc=0` · `⛔ 结构  none  无  无  —` |
| 4 | 部署 | **半实测**（⚠ 2026-10-30 订正：§复核㊶ `:2928` 逐字「\| 3 \| 部署 \| **实测** \| **半实测** \| **(A)(B)(C)** \|」，㊶§三·4 逐字「落盘件那一格填的是一**节**，不是一个**件**」；§14 `:4113` 逐字「`部署` 的 (A) **仍是 ✗**（读数有、牙没有）」；读数本身未变：14 × 162 MB，全树无 merge 权重，⚠ 理由被 §复核51 换过两次）｜`none` · 无 · 无 · — | `python -X utf8 docs/llm-lifecycle-paper-20261029/run_lifecycle_faces.py --face 部署` | `rc=0` · `⛔ 部署  none  无  无  —` |
| 5 | 语料/数据构建 | **半实测**（⚠ 2026-10-30 订正：§复核㊶ `:2929` 逐字「\| 4
