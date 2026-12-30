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

===== H171 =====
--- H171_A ---
json`、`llm_stability.json`、`statistical_tests.json`、`spa_results.json`、`oos_extension.json`、`architecture_comparison.json`、`tradability_bounds.json` | 第二阶段稳健性/归因/统计/可交易性 |
| `conditional_alpha.json` | 第三阶段条件Alpha与规则表（探索性，未独立验证） |
| `failure_cases.md` / `failure_cases.json` | 失败案例库（评审拒绝率0、方向翻转、Agent未优于规则、成本侵蚀等） |
| `methodology_flow.md` / `methodology_flow.png` | 方法论流程图与适用边界 |
| `selfcheck.md` | 三阶段逐项自检；含已完成/近似/无法完成 |
| `future_work.md` | 本研究不能回答的问题与未来工作 |
| `code/` | 全部可复现代码（数据/因子/7角色/回测/日频模拟/第二
--- H171_B ---
## 执行记录（2026-12-09 18:26）
- **A0 已改道**：已产物 raw 全被截到 400 ⇒ 用 `_s4001` 新字段 `raw_full` 重跑 **26 条**（dd/drop 各 8 错 + 5 对；`_a0_ids.json`）。
  ⚠ 原计划 30+10，实际可用错件池 16 条 ⇒ 记 26，⛔ 不改判据、⛔ 不凑数。
- 编排 `_post_int1803_b.sh` 已重写并重挂（18:26:03）：**A0 → A1 → A2 → trace A → A′**（原版只有两臂；旧 watcher 已停）。
- A1/A2 脚本已落盘并编译：`_a1_logit_lens_20261209.py` / `_a2_patching_20261209.py`。
  两件的族键已订正为 `dd`/`drop`（此前写成 `max_dd` 会命中 0 条 —— 同一把尺子写错的第 N 次，已在本行记下）。

===== H172 =====
--- H172_A ---
+h 收盘卖；涨停剔、跌停顺延 | 口径 | T+1 现实 | ✅ |
| 13 | 基准 | 全市场**等权**（非市值加权指数） | 口径 | 防大盘股偏差 | ✅ |
| 14 | 持有期下限 | MIN_HORIZON=3（禁次日方向） | 闸门 | 次日方向已证伪（事件面 4–6/30） | ◐ 基于特定证伪；新机制可复审 |
| 15 | 回撤熔断（kill switch） | 15% | **风控** | 运营保护 | ✅ 是触发器，不是验收闸 |
| 16 | 风险预算回撤阈值 | 10%（权益减半） | **风控** | 09-06 由 15% 收紧以便可触发 | ✅ 触发器 |
| 17 | 组合目标（多资产） | 年化 8–10% / 回撤 12–15% | **目标** | 现实的 long-only 目标 | ✅ 不是闸 |
| 18 | 赛事评分（期货杯） | 最大回撤率占 20% 权重、**零回撤满分** | **赛事规则** | 比赛章程 | ⛔ **不得当模型标准**：空仓 85.82 分 = 规则奖励不作为 |
--- H172_B ---
c/thesis/fsm.py | 72456e9f561e3a93c10bb839d0c5b56cac900c3ea05e8c4494ffc7b6a82a6f81 |
| src/thesis/hard_gates.py | a1644b6dcc6e93ad9329b07e779d3e8a5bef72b6a33d7d1acfdfd875675e11c8 |
| src/thesis/llm.py | 3cab422e2ef6c8059d8a1060f9df91b3df24eda21dfd181a4ef90ee17f89c3c1 |
| src/thesis/orchestrator.py | b92efd6e11e837a79b6cc2a71fbcf17090a85217c7cee789cc72e84e64333d22 |
