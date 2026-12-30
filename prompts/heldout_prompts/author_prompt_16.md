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

===== H151 =====
--- H151_A ---
## 七、⭐⭐⭐⭐⭐ 【否证外推审计 · 头号缺口 · 收官】（⭐ 2026-10-13 23:5x 加 ✗）

> ⭐ 审计原话（⭐ `futures-cup-NEGATION-EXTRAPOLATION-AUDIT-20261009.md` ✗）：
> ⭐ 头号缺口 = ⭐ "⭐ **E1／E3／E14／E22／E24 从未在正确窗口重测**" ✗
> ⭐ ＋ ⭐ 预注册 L279 自认：⭐ "⛔ **那些维度的信号【没有】实现**" ✗
> ⇒ ⭐ 本轮 ⭐ **把这四个（＋E34）全部实现并判决** ✓
--- H151_B ---
e`（做多小盘）IC −0.030、净 t −1.41 ⇒ 本样本小盘不占优。
- **资金流（5）**：`main_net_flow` IC −0.024（净 t −2.28）；`moneyflow_surge` ≈0。
- **事件（4）+ 分析师目标价**：龙虎榜/内部人/大宗/目标价**覆盖率 <50% ⇒ 不可测**；
  正解是事件条件子集，⛔ 不是「无 alpha」。
- **质量/成长（13）**：`roe` +0.026、`roa` +0.022、`revenue_growth` +0.013，均不显著。
- **PIT 财务（13）**：`fpit_sue` +0.018（净 t 0.85）、`fpit_sq_np_yoy` +0.022（净 t −0.04）；多数 ≈0。

===== H152 =====
--- H152_A ---
本预算不做；条件：SFT 平台期 + 有偏好数据 |
| **RFT/FPRT** | 学生自己的可复现正确轨迹 + 老师纠错 | ◐ Stage-1 正式臂（K5→profile→hybrid） |

**复访触发**：
1. 若 Stage-1 的 A 在 compute 上无增益、且 hard_ruler 仍忘 ⇒ 转 **数字 token 化/精度**线；
2. 若部署允许工具 ⇒ 并行做 **calculator/tool** 臂（与冻结成绩分开报）；
3. 若出现偏好/安全需求 ⇒ 再评估 DPO/红队（K1 探针已排队）。
--- H152_B ---
## 实验结果（v3）

- `docs/thesis/devv3/results.md/csv`：dev（2024-01–2025-06，每 30 个交易日）
- `docs/thesis/testv3/results.md/csv`：test（2025-07–2026-06）
- `docs/thesis/holdoutv3/results.md/csv`：holdout（2026-07–2026-11，只开一次）
- `docs/thesis/results.md/csv`：当前主表（dev v3）
- `docs/thesis/stats/bootstrap.md/json`：配对 bootstrap 95% CI
- `logs/thesis/sim/{shadow_audit,paper_sim}.json`：影子/纸面仿真
- 原始 JSON：`logs/thesis/{dev50v3,test50v3,holdoutv3}-*.json`

===== H153 =====
--- H153_A ---
1 | A 面 raw：base 0.933 = F1 0.933 > v8r 0.633 | — | E3 | **保留** | v8r 的 A 是相对 base 的回归 30pp |
| C22 | base 地板：四面 0.933/1.0/1.0/0.0（+guard D 0.84）；程序面 0.62/0.63/0.61 | — | E3 | **保留** | 全部 adapter 比较的锚 |
| C23 | 治理 model-only：F1 BAA 0.475 vs base 0.667（R_U 0.517 vs 0.950，E −0.967） | — | E3 | **保留** | P2 训练打坏模型层拒答；系统层仍 1.0 |
| C24 | 治理 model-only：v8r BAA 0.675 ≈ base 0.667（拒答↓答对↑） | — | E3 | **保留** | 净平 |
| C25 | v9 新四面复测：合取 0.38（ret20 20/20、dupont 0/20）< base 0.58 | D11 | E3 | **保留** | 旧管线学生低于 ba
--- H153_B ---
m/{shadow_audit,paper_sim}.json`：影子/纸面仿真
- 原始 JSON：`logs/thesis/{dev50v3,test50v3,holdoutv3}-*.json`

> 命名说明：`50v3` 是脚本前缀，不代表 50 个任务；v3 dev/test/holdout
> 的任务数分别为 120/90/40（每 30 个交易日 × 10 只）。

===== H154 =====
--- H154_A ---
## calib30_cot (_calib30_pit_outputs_cot_raw.jsonl)
- **adapter_b**: n=30, empty=0, hit_max_new=16, json_ok_after_fence_or_balanced=14, strict_json_ok=4, has_13_dims=0, weights/prior_sum100=0, has_S1_S11=4, parse={'parse_fail': 16, 'ok': 4, 'fence_stripped_ok': 8, 'balanced_obj_ok': 2}
- **base**: n=30, empty=0, hit_max_new=3, json_ok_after_fence_or_balanced=27, strict_json_ok=9, has_13_dims=9, weights/prior_sum100=3, has_S1_S11=0, parse={'parse_fail': 3, 'fence_stripped_ok': 18, 'ok': 9}
--- H154_B ---
-1.34 | -0.008729 | -1.907 | 0.0001 | -0.00908 | -1.333 | -1.0 | 弱/未决 |
| `vol_ratio` | high | 34 | -0.04673 | -1.522 | -0.008674 | -2.117 | 0.0001 | -0.007153 | -1.405 | -0.7 | 反向(5%) |
| `turnover_avg` | high | 34 | -0.05286 | -1.03 | -0.007831 | -1.279 | 0.0004 | -0.008654 | -1.225 | -0.7 | 弱/未决 |

===== H155 =====
--- H155_A ---
## 5. 触发与接线（2026-11-01 20:17 已验，零 GPU）

| 件 | 状态 |
|---|---|
| `evals/exam_v5_cost_parity.py --selftest` | ✅ **4/4 全绿，RC=0**（WIN / LOSS / 同分 TIE / 高低各半 TIE —— 两个方向 + 两个退化都覆盖） |
| 教师件 `evals/frozen/mc4_exam_v5/deepseek-flash_teacher.json` | ✅ 在盘，193,187 B |
| `evals/exam_v4_student_eval.py` | ✅ 支持 `--snapshot` / `--max-new` / `--limit` |
| 四个 adapter | ✅ 各 155 M，`adapter_model.safetensors` 齐 |
--- H155_B ---
6 | -1.811 | 0.0002 | -0.009738 | -1.238 | -1.0 | 弱/未决 |
| `sector_rel_ret` | high | 34 | -0.0446 | -1.796 | -0.011564 | -2.236 | 0.0 | -0.014676 | -1.58 | -1.0 | 反向(5%) |
| `rel_ret` | high | 34 | -0.0453 | -1.868 | -0.01188 | -2.311 | 0.0 | -0.014865 | -1.613 | -1.0 | 反向(5%) |

===== H156 =====
--- H156_A ---
da6b |
| src/thesis/constraints_adapter.py | bc560fa91a56b7101d1c46528eaf10f1978e4537172c4675e499aa70d208630f |
| src/thesis/contracts.py | c816d118991a86b35ec5942a86a9c757f36e01a63c098fc523a51ff622307291 |
| src/thesis/data_view.py | 1d6e1925d2f13800c554eb298419254121331113f351d630f9e29e4c6b1b75c1 |
| src/thesis/feedback.py | f8cdafef19d107b771b7696553baeb7298bff0acdd617afee6e5d66b4d46894f |
| src/thesis/fsm.py | 72456e9f561e3a93c10bb839d0c5b56cac900c3ea05e8c4494ffc7b6a82a6f81 |
| src/thesis/ha
--- H156_B ---
## 下一步（候选晋级，不是重跑）

1. 候选（IC>0 且 t_net>0）进 `factor_backtester` 的 10 闸（同宇宙、同成本、DSR 用**累计 T**）；
2. 通过者进盲 holdout（只动一次）；
3. 事件因子改建事件条件子集；
4. 任何「反转」结论必须先改 `FACTOR_DIRECTION` 的预注册假设，⛔ 不许看完结果翻符号。

===== H157 =====
--- H157_A ---
## 停止条件

- v3 pilot 总成本上限 ¥50；到 80% 即停并记录未完成，不删臂。
- `multi_agent` 的 invalid_task_rate > 0.30 或任一臂 crash > 5% ⇒ 立即停该
  split 并报告；基线的违反率不触发停止（它们是待比较对象）。
- 预注册哈希不一致 ⇒ `analyze.py` 拒绝出表。
- 实验期间 beta 事故 ⇒ 立即暂停。
- 所有臂必须覆盖同一 task_id 集；缺臂/重复/任务集不一致 ⇒ 拒绝出表。
--- H157_B ---
6.79% |
| 2024-02-28 | 2024-02-29 | 3.503 | 2024-03-28 | 3.510 | 20 | +0.15% |
| 2024-04-15 | 2024-04-16 | 3.507 | 2024-05-17 | 3.676 | 20 | +4.77% |
| 2024-10-09 | 2024-10-10 | 4.086 | 2024-11-07 | 4.248 | 20 | +3.92% |
| 2025-04-07 | 2025-04-08 | 3.730 | 2025-05-09 | 3.945 | 20 | +5.72% |
| 2026-05-29 | 2026-06-01 | 4.868 | 2026-06-30 | 5.019 | 20 | +3.06% |
| 2026-06-29 | 2026-06-30 | 5.019 | 2026-07-28 | 4.627 | 20 | -7.86% |
| 2026-07-30 | 2026-07-31 | 4.653 | 2026-08-28 | 4.679 | 20 | +0.5

===== H158 =====
--- H158_A ---
# FinAgent Factor Falsification

> A股（中国股市）横截面 alpha 因子的**证伪记录**：28 个候选因子，在最严的 10 道闸门验证标准下，
> 逐个判生死。结论先行——**0 个因子通过诚实验证。**

这不是一份「我们找到了 alpha」的报告，而是一份「我们证伪了 27 条走不通的路」的报告。
负面结果本身是对交易最值钱的东西：它替你划掉了那些你迟早会去踩的坑。

---
--- H158_B ---
## 1. 字段主源与口径（v1.5 起强制执行）
| 字段 | 主源（唯一） | 公式/口径 | 容差/隔离线 | 备注 |
|---|---|---|---|---|
| 收盘价/涨跌（历史） | `stock_daily` raw close + 同表 `change_pct` | raw close；日涨跌用 pre_close 重算并核对 change_pct | 同源 1e-6；跨源 >0.5% 隔离、0.1–0.5% 人审 | ⚠ `stock_daily_qfq` 前复权价不是 as-of 因子（见 §2），未修前**不进入 D1 价格字段** |
| 前复权价 | `stock_daily_qfq` | 仅在有 as-of 复权因子版本时允许 | 同上 | 当前 `stock_daily_qfq_adj` 仅 2026-11-09 起 ⇒ 2024–2026 历史段无法证明 as-of |
| PE_TTM / PB | 需先统一：暂以本地 DB 为“内部口径”，westock 为“外部对照” | PE_TTM=price_TTM/EPS_TTM；PB=price/B

===== H159 =====
--- H159_A ---
**finance_pit 覆盖缺口（实测）**：
- 600519：`finance_pit` indicator 只见 2023-09-30→2024-03-31 起，**缺 2023-12-31 年报**（导致 2024-04-26 的 PIT 包财务为 2023Q3 而非最新年报）。
- 000858：同样见 2023-09-30→2024-03-31 起，**缺 2023-12-31 年报**。
- 601899：有 2023-12-31（pub 2024-03-23）等，较完整。
- 处置：D1 语料生成时对 `finance_pit` 缺失报告期显式标 `data_gap: missing_annual_report`；补采/补库前不得用「最新年报」口径去指责 westock；W3 采集先跑 coverage 审计。
--- H159_B ---
ereg-20261027.md` §18.3（配对精确 McNemar 单侧，H1: D1>D0）· §18.4（c=0 时需 b≥5）· §19.2（**第二条**配对：D1 vs 老师，标 落后/未达显著/显著超过）· **D2 起**改按 `docs/mc4-d2-window-prior-prereg-20261029.md` §4（H1: D2>D1） | ⚠ **部分**：D2 起由 `logs/tmp/_mc4/_chain_d2_eval_20261029.py` 串起（**需人手起跑**，之后训练→评测→四个判据→结构化判决全自动）；D0/D1 仍是手工 | 分辨率：96 题下 b<5 时**判不了**，⛔ 不许写「两者相同」 |
| 3 | **窗口轴逐字段退化**（7 字段） | **不许退化** | `scripts/mc4_field_regression.py` 头注：某字段 `c − b ≥ 3` 且 `n ≥ 20` ⇒ `⚠ 该字段退化`，**rc=3**；⛔ 本件**只判退化，不判胜利** | ⚠ **部分**：同第 2 行（D2 链的第 5 步）

===== H160 =====
--- H160_A ---
## calib30_schema (_calib30_pit_outputs_raw.jsonl)
- **adapter_b**: n=30, empty=0, hit_max_new=8, json_ok_after_fence_or_balanced=18, strict_json_ok=18, has_13_dims=4, weights/prior_sum100=0, has_S1_S11=1, parse={'ok': 18, 'parse_fail': 12}
- **base**: n=30, empty=0, hit_max_new=3, json_ok_after_fence_or_balanced=27, strict_json_ok=9, has_13_dims=9, weights/prior_sum100=3, has_S1_S11=0, parse={'parse_fail': 3, 'fence_stripped_ok': 18, 'ok': 9}
--- H160_B ---
## 论文与答辩
| 文件 | 说明 |
|---|---|
| `thesis_paper.docx` / `thesis_paper.md` | 论文完整稿（绪论→文献→数据→框架→因子→策略→归因→条件边界→方法论→结论） |
| `paper_narrative.md` / `.docx` | 摘要、引言、研究问题、贡献声明、结论修订稿 |
| `defense_qa.docx` / `defense_qa.md` | 9 个答辩追问，每问约200–270字并附数据引用 |
| `research_report.docx` | 第一、二阶段完整研究报告（补充材料） |
