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
