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

===== H105 =====
--- H105_A ---
c/thesis/fsm.py | 72456e9f561e3a93c10bb839d0c5b56cac900c3ea05e8c4494ffc7b6a82a6f81 |
| src/thesis/hard_gates.py | d02a3adae0764e15f0198f1742db68e5fdb0ce59ce5da28d4156d09399ba3944 |
| src/thesis/llm.py | d748da3746ba2c2c2fb2e2851b4c042190cce2278d958c2b095e99222a802237 |
| src/thesis/orchestrator.py | 1329da3d687ca95e0e59d0134f430b4ceeecc9e66e5e6f57965cc61bab96bd4e |
| scripts/run_thesis_experiments.py | 7f4ab1a5d8ab67dd12c0ca9725a41496e249a5fbc5f3a0a9ce32e80278ce3a06 |
| scripts/thesis/analyze.py
--- H105_B ---
lation: Internalizing CoT in SLMs*（ICML 2026 海报） | 中间 token 的计算可被蒸馏进参数、推理期可省 | 说明「推理链可迁移」有先例；但本件只测**训练目标形态** |
| *Concise Math Reasoning via Difficulty-Aware Distillation*（ACL Findings 2026） | 一律长链会造成 overthinking | 若 A 臂胜出，下一步应按难度截短轨迹 |
| arXiv 2609.37326（预印本） | 小模型「算到正确值却不落笔」 | 与本仓 max_dd/max_drop 的末位行为同构，留作分析假设 |
- ⚠ 全部为**二手证据**（论文），与本地实测结论冲突时以本地为准；本件判决仍按 §三。

===== H106 =====
--- H106_A ---
thesis_stage3_conditional_20261030.py
python -X utf8 thesis_stage2_report_20261030.py
python -X utf8 thesis_md_to_docx_generic_20261030.py thesis_paper.md thesis_paper.docx
```
环境：Python 3.11；pandas/numpy/python-docx；LLM 为 DeepSeek `deepseek-chat`（API key 从本地 `.env` 读取，不写入交付物）。
--- H106_B ---
## §3 「不管」清单（写下来是为了**防止悄悄加回去**）

| 项 | 为什么不追 |
|---|---|
| 推理能力（通用 CoT/数学） | 用户逐字排除；本项目无对应评测集 |
| 分类准确率（作为**目标**） | 目标轴是分析/推理/洞察；分类只作为**退化信号**存在 |
| 多模态 | 本项目数据是文本 + 数值；⛔ 不做 |
| 更大基座（换 32B/72B） | 单卡 8 GB；换基座会污染 D0/D1/D2 的可比性 |

---

===== H107 =====
--- H107_A ---
## 1. 唯一主指标：PGRS 成对盲评胜率
- **PGRS（PIT-Grounded Reasoning Score）**：同题、同 PIT pack、同学生协议（open-book）下，对学生输出与 baseline 输出做**成对盲评**（去模型身份、随机左右、长度控制），按 5 项各 0–4 分打分：
  1. **证据落地**：每个实质 claim 有 pack ID / 原文支持（无编造、无包外数字）。
  2. **时间有效**：只用 `available_at/pubDate <= as_of` 的事实；盘后公告按次日；未来日期=0。
  3. **计算/会计口径正确**：数值可复算、单位/币种/口径一致（PE/PB/财务）。 
  4. **备选/失效/不确定性**：给出反方证据、失效条件、confidence/data_gap。
  5. **缺数据/越界时校准**：允许 unknown / 拒答 / 降置信；不乱补。
- **主指标** = 成对盲评胜率（win = PGRS_student > PGRS_baseline；tie = 0.5；同时报 ties
--- H107_B ---
硬闸，不是能力轴） | **必须相等** | `mc4_regression_monitor.py` G2 / `mc4_field_regression.py` G2：两臂 `max_new_tokens` 必须相等 | ⚠ **否** | 实测：同 adapter 同 224 题只改 k ⇒ acc 9.38% → 89.73%（`finagent-decode-cap-is-falseneg-machine-20261022`）⇒ 预算不同 = 换了一把尺 |
| 10 | **成本 / 延迟 / 显存** | **不许退化** | `scripts/mc4_eta_model.py`（投影 ≤ 预算，provenance 从日志读、⛔ 不从 argv 读）· `scripts/mc4_preflight_gate.py` · F2′ 验收 T1-g（ms/token 比） | ⚠ **部分**：launcher 的 L1 每次起臂必过；L4 默认关 | L4 不跑时**必须打出来**（launcher 已打印「⚠ L4 探针未跑」）；⛔ 不许让它看起来像跑过 |
| 11 |

===== H108 =====
--- H108_A ---
本预算不做；条件：SFT 平台期 + 有偏好数据 |
| **RFT/FPRT** | 学生自己的可复现正确轨迹 + 老师纠错 | ◐ Stage-1 正式臂（K5→profile→hybrid） |

**复访触发**：
1. 若 Stage-1 的 A 在 compute 上无增益、且 hard_ruler 仍忘 ⇒ 转 **数字 token 化/精度**线；
2. 若部署允许工具 ⇒ 并行做 **calculator/tool** 臂（与冻结成绩分开报）；
3. 若出现偏好/安全需求 ⇒ 再评估 DPO/红队（K1 探针已排队）。
--- H108_B ---
## 实验结果（v3）

- `docs/thesis/devv3/results.md/csv`：dev（2024-01–2025-06，每 30 个交易日）
- `docs/thesis/testv3/results.md/csv`：test（2025-07–2026-06）
- `docs/thesis/holdoutv3/results.md/csv`：holdout（2026-07–2026-11，只开一次）
- `docs/thesis/results.md/csv`：当前主表（dev v3）
- `docs/thesis/stats/bootstrap.md/json`：配对 bootstrap 95% CI
- `logs/thesis/sim/{shadow_audit,paper_sim}.json`：影子/纸面仿真
- 原始 JSON：`logs/thesis/{dev50v3,test50v3,holdoutv3}-*.json`

===== H109 =====
--- H109_A ---
1 | A 面 raw：base 0.933 = F1 0.933 > v8r 0.633 | — | E3 | **保留** | v8r 的 A 是相对 base 的回归 30pp |
| C22 | base 地板：四面 0.933/1.0/1.0/0.0（+guard D 0.84）；程序面 0.62/0.63/0.61 | — | E3 | **保留** | 全部 adapter 比较的锚 |
| C23 | 治理 model-only：F1 BAA 0.475 vs base 0.667（R_U 0.517 vs 0.950，E −0.967） | — | E3 | **保留** | P2 训练打坏模型层拒答；系统层仍 1.0 |
| C24 | 治理 model-only：v8r BAA 0.675 ≈ base 0.667（拒答↓答对↑） | — | E3 | **保留** | 净平 |
| C25 | v9 新四面复测：合取 0.38（ret20 20/20、dupont 0/20）< base 0.58 | D11 | E3 | **保留** | 旧管线学生低于 ba
--- H109_B ---
m/{shadow_audit,paper_sim}.json`：影子/纸面仿真
- 原始 JSON：`logs/thesis/{dev50v3,test50v3,holdoutv3}-*.json`

> 命名说明：`50v3` 是脚本前缀，不代表 50 个任务；v3 dev/test/holdout
> 的任务数分别为 120/90/40（每 30 个交易日 × 10 只）。

===== H110 =====
--- H110_A ---
## calib30_cot (_calib30_pit_outputs_cot_raw.jsonl)
- **adapter_b**: n=30, empty=0, hit_max_new=16, json_ok_after_fence_or_balanced=14, strict_json_ok=4, has_13_dims=0, weights/prior_sum100=0, has_S1_S11=4, parse={'parse_fail': 16, 'ok': 4, 'fence_stripped_ok': 8, 'balanced_obj_ok': 2}
- **base**: n=30, empty=0, hit_max_new=3, json_ok_after_fence_or_balanced=27, strict_json_ok=9, has_13_dims=9, weights/prior_sum100=3, has_S1_S11=0, parse={'parse_fail': 3, 'fence_stripped_ok': 18, 'ok': 9}
--- H110_B ---
-1.34 | -0.008729 | -1.907 | 0.0001 | -0.00908 | -1.333 | -1.0 | 弱/未决 |
| `vol_ratio` | high | 34 | -0.04673 | -1.522 | -0.008674 | -2.117 | 0.0001 | -0.007153 | -1.405 | -0.7 | 反向(5%) |
| `turnover_avg` | high | 34 | -0.05286 | -1.03 | -0.007831 | -1.279 | 0.0004 | -0.008654 | -1.225 | -0.7 | 弱/未决 |

===== H111 =====
--- H111_A ---
## 5. 触发与接线（2026-11-01 20:17 已验，零 GPU）

| 件 | 状态 |
|---|---|
| `evals/exam_v5_cost_parity.py --selftest` | ✅ **4/4 全绿，RC=0**（WIN / LOSS / 同分 TIE / 高低各半 TIE —— 两个方向 + 两个退化都覆盖） |
| 教师件 `evals/frozen/mc4_exam_v5/deepseek-flash_teacher.json` | ✅ 在盘，193,187 B |
| `evals/exam_v4_student_eval.py` | ✅ 支持 `--snapshot` / `--max-new` / `--limit` |
| 四个 adapter | ✅ 各 155 M，`adapter_model.safetensors` 齐 |
--- H111_B ---
6 | -1.811 | 0.0002 | -0.009738 | -1.238 | -1.0 | 弱/未决 |
| `sector_rel_ret` | high | 34 | -0.0446 | -1.796 | -0.011564 | -2.236 | 0.0 | -0.014676 | -1.58 | -1.0 | 反向(5%) |
| `rel_ret` | high | 34 | -0.0453 | -1.868 | -0.01188 | -2.311 | 0.0 | -0.014865 | -1.613 | -1.0 | 反向(5%) |

===== H112 =====
--- H112_A ---
da6b |
| src/thesis/constraints_adapter.py | bc560fa91a56b7101d1c46528eaf10f1978e4537172c4675e499aa70d208630f |
| src/thesis/contracts.py | c816d118991a86b35ec5942a86a9c757f36e01a63c098fc523a51ff622307291 |
| src/thesis/data_view.py | 1d6e1925d2f13800c554eb298419254121331113f351d630f9e29e4c6b1b75c1 |
| src/thesis/feedback.py | f8cdafef19d107b771b7696553baeb7298bff0acdd617afee6e5d66b4d46894f |
| src/thesis/fsm.py | 72456e9f561e3a93c10bb839d0c5b56cac900c3ea05e8c4494ffc7b6a82a6f81 |
| src/thesis/ha
--- H112_B ---
## 下一步（候选晋级，不是重跑）

1. 候选（IC>0 且 t_net>0）进 `factor_backtester` 的 10 闸（同宇宙、同成本、DSR 用**累计 T**）；
2. 通过者进盲 holdout（只动一次）；
3. 事件因子改建事件条件子集；
4. 任何「反转」结论必须先改 `FACTOR_DIRECTION` 的预注册假设，⛔ 不许看完结果翻符号。

===== H113 =====
--- H113_A ---
## 停止条件

- v3 pilot 总成本上限 ¥50；到 80% 即停并记录未完成，不删臂。
- `multi_agent` 的 invalid_task_rate > 0.30 或任一臂 crash > 5% ⇒ 立即停该
  split 并报告；基线的违反率不触发停止（它们是待比较对象）。
- 预注册哈希不一致 ⇒ `analyze.py` 拒绝出表。
- 实验期间 beta 事故 ⇒ 立即暂停。
- 所有臂必须覆盖同一 task_id 集；缺臂/重复/任务集不一致 ⇒ 拒绝出表。
--- H113_B ---
6.79% |
| 2024-02-28 | 2024-02-29 | 3.503 | 2024-03-28 | 3.510 | 20 | +0.15% |
| 2024-04-15 | 2024-04-16 | 3.507 | 2024-05-17 | 3.676 | 20 | +4.77% |
| 2024-10-09 | 2024-10-10 | 4.086 | 2024-11-07 | 4.248 | 20 | +3.92% |
| 2025-04-07 | 2025-04-08 | 3.730 | 2025-05-09 | 3.945 | 20 | +5.72% |
| 2026-05-29 | 2026-06-01 | 4.868 | 2026-06-30 | 5.019 | 20 | +3.06% |
| 2026-06-29 | 2026-06-30 | 5.019 | 2026-07-28 | 4.627 | 20 | -7.86% |
| 2026-07-30 | 2026-07-31 | 4.653 | 2026-08-28 | 4.679 | 20 | +0.5

===== H114 =====
--- H114_A ---
**finance_pit 覆盖缺口（实测）**：
- 600519：`finance_pit` indicator 只见 2023-09-30→2024-03-31 起，**缺 2023-12-31 年报**（导致 2024-04-26 的 PIT 包财务为 2023Q3 而非最新年报）。
- 000858：同样见 2023-09-30→2024-03-31 起，**缺 2023-12-31 年报**。
- 601899：有 2023-12-31（pub 2024-03-23）等，较完整。
- 处置：D1 语料生成时对 `finance_pit` 缺失报告期显式标 `data_gap: missing_annual_report`；补采/补库前不得用「最新年报」口径去指责 westock；W3 采集先跑 coverage 审计。
--- H114_B ---
ereg-20261027.md` §18.3（配对精确 McNemar 单侧，H1: D1>D0）· §18.4（c=0 时需 b≥5）· §19.2（**第二条**配对：D1 vs 老师，标 落后/未达显著/显著超过）· **D2 起**改按 `docs/mc4-d2-window-prior-prereg-20261029.md` §4（H1: D2>D1） | ⚠ **部分**：D2 起由 `logs/tmp/_mc4/_chain_d2_eval_20261029.py` 串起（**需人手起跑**，之后训练→评测→四个判据→结构化判决全自动）；D0/D1 仍是手工 | 分辨率：96 题下 b<5 时**判不了**，⛔ 不许写「两者相同」 |
| 3 | **窗口轴逐字段退化**（7 字段） | **不许退化** | `scripts/mc4_field_regression.py` 头注：某字段 `c − b ≥ 3` 且 `n ≥ 20` ⇒ `⚠ 该字段退化`，**rc=3**；⛔ 本件**只判退化，不判胜利** | ⚠ **部分**：同第 2 行（D2 链的第 5 步）

===== H115 =====
--- H115_A ---
## calib30_schema (_calib30_pit_outputs_raw.jsonl)
- **adapter_b**: n=30, empty=0, hit_max_new=8, json_ok_after_fence_or_balanced=18, strict_json_ok=18, has_13_dims=4, weights/prior_sum100=0, has_S1_S11=1, parse={'ok': 18, 'parse_fail': 12}
- **base**: n=30, empty=0, hit_max_new=3, json_ok_after_fence_or_balanced=27, strict_json_ok=9, has_13_dims=9, weights/prior_sum100=3, has_S1_S11=0, parse={'parse_fail': 3, 'fence_stripped_ok': 18, 'ok': 9}
--- H115_B ---
## 论文与答辩
| 文件 | 说明 |
|---|---|
| `thesis_paper.docx` / `thesis_paper.md` | 论文完整稿（绪论→文献→数据→框架→因子→策略→归因→条件边界→方法论→结论） |
| `paper_narrative.md` / `.docx` | 摘要、引言、研究问题、贡献声明、结论修订稿 |
| `defense_qa.docx` / `defense_qa.md` | 9 个答辩追问，每问约200–270字并附数据引用 |
| `research_report.docx` | 第一、二阶段完整研究报告（补充材料） |

===== H116 =====
--- H116_A ---
明 as-of |
| PE_TTM / PB | 需先统一：暂以本地 DB 为“内部口径”，westock 为“外部对照” | PE_TTM=price_TTM/EPS_TTM；PB=price/BVPS；必须标明 TTM/MRQ、归母/合并、股本、币种、摊薄 | **>0.5% 隔离、0.1–0.5% 人审**（旧框架 3–10% 过松，作废） | 跨源不得混算排名；差异进 `cross_source_diff` |
| 总市值/成交额/换手 | `stock_daily_qfq`（与 `stock_daily` 交叉） | 元；手/股换算写清 | 同源 1e-6；跨源 0.5% 隔离 | WorkBuddy 表里有「约 1.95 万亿」等四舍五入，不算精确值 |
| 资金流主力净额 | `money_flow_daily` vs westock fund flow | 字段/单位/定义分别登记（DB 原表单位 vs westock 元） | ⛔ 不直接跨源比较；只做方向/符号核对（0 容差仅同源） | 实测 600519 2024-06-14：westock −218,410,8
--- H116_B ---
w 不存 reasoning 明文；记录 model/prompt_sha/pit_hash/finish_reason/truncated/parse_fail/retry/usage/cache_hit | `_mc4_audit_schema_adapter.py`、EID/数值/公式/权重/排序/Call1↔Call2 一致性 | `step_records_*`（`_mc4_step_records.py`） | 采集/审计状态按最新 manifest；未过闸不入 D1 |
| i问财 **deep** 多 horizon | `_v3_horizon_iw_deep.jsonl` **58**（旧40+12-17新18；fast 禁入训；历史选股输出不作标签） | `_mc4_dirty_data_clean.py`：`_v3_horizon_iw_deep_clean.jsonl` + `_audit.jsonl` | **58/58 PASS**（修语境误报：唯一确定的正面证据/日程；`确定上涨/确定收益` 仍红；EID/日期/绝对词/空答独立检查） | `_mc4_a

===== H117 =====
--- H117_A ---
ry_buildup | FAIL | 0/0 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), 子区间符号一致>=0.75, 置换p<0.05, DSR>=0.95(去膨胀,T=177) |
| rel_ret | FAIL | 0/5 | test超额>0且|t|>=2, test扣费仍正, train/test同号, 子区间符号一致>=0.75, 置换p<0.05 |
| insider_accumulation | FAIL | 0/0 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), train/test同号, 子区间符号一致>=0.75, 置换p<0.05, DSR>=0.95(去膨胀,T=180) |
| peg_ratio | FAIL | 0/0 | test超额>0且|t|>=2, test动态成本后净超额显著为正(net_t>=2), train/test同号, 子区间符号一致>=0.75, 置换p<0.05, DSR>=0.95(去膨胀,T=175), 缺失机制随机(覆盖子集
--- H117_B ---
0.94 > base+guard 0.84 < v8r+guard 1.00 ⇒ ⛔ 不是「F1 比 base 掉」 |
| C17 | F1 风险 0.839 → 规则层兜底 1.000（5/31 追加） | — | E3 | **保留** | 指标=风险句存在性 |
| C18 | chain30/31/32 已排队（16:1x） | — | E1 | **未核（在跑）** | 读数未落盘 |
| C19 | v8r hard150 = 1.000（150/150，五族满）vs v4 0.98 | — | E3 | **保留** | 同任务/schema/prompt；v4 dupont 0.9→1.0 |
| C20 | v8r product40 = 1.000（40/40）与 v4 持平 | D13 | E3 | **保留** | n=40；对 i问财只可写持平 |
| C21 | A 面 raw：base 0.933 = F1 0.933 > v8r 0.633 | — | E3 | **保留** | v8r 的 A 是相对 base 的回归 30pp |
| C22

===== H118 =====
--- H118_A ---
## 蒸馏对象边界
- D1 候选：经审计的 S1–S11/证据/计算/反例/unknown + 经核验的工具取数/校验步骤；WorkBuddy UI 可见「深度思考」可作为 visible_trace 单独保存并审计，不是隐藏私有思维。
- D2/D3：工具白名单/参数/日期过滤/拒答规则 → 规则/RAG/审计器，不压权重。
- ⛔ 不蒸：隐藏 reasoning_content、平台 UI/重试噪声、无溯源推荐/结论、未解决冲突当事实、答案 alone、跨题 context_dirty。
--- H118_B ---
# 或分步执行
finagent data fetch --all          # 拉取数据
finagent analyze regime            # 市场状态
finagent agent decide              # AI决策
finagent sim run                   # 模拟交易
finagent agent briefing            # 生成简报
```

===== H119 =====
--- H119_A ---
## 0. 结论先说（不粉饰）

- **`mc4_select_table_v1` 不是选股面**：它是「按指定列排序并输出前 10」的**指令遵循/排序仪器**。单指标排序正是标准流程里**由代码执行**的那一步，⛔ 不该拿来当 LLM 的能力面。
- 同理，下面这些面也都只是**仪器/窄能力**，⛔ 不能写成「金融能力超越」：
  - 策略面：**关键词覆盖 rubric** ⇒ 量的是「有没有提到这些词」，可被罗列术语刷分；
  - 公告面：同文阅读+归纳（窄，但公平）；
  - 事件方向：次日超额收益（客观，但噪声大、全体低于随机）；
  - flow：检索（工具）；
  - compute：算术执行（仪器）。
--- H119_B ---
## val30_cot (_val30_pit_outputs_cot_raw.jsonl)
- **adapter_b**: n=30, empty=0, hit_max_new=18, json_ok_after_fence_or_balanced=11, strict_json_ok=3, has_13_dims=0, weights/prior_sum100=0, has_S1_S11=5, parse={'parse_fail': 19, 'ok': 3, 'fence_stripped_ok': 7, 'balanced_obj_ok': 1}
- **base**: n=30, empty=0, hit_max_new=3, json_ok_after_fence_or_balanced=27, strict_json_ok=13, has_13_dims=9, weights/prior_sum100=3, has_S1_S11=3, parse={'ok': 13, 'parse_fail': 3, 'fence_stripped_ok': 11, 'balance

===== H120 =====
--- H120_A ---
## 特性

- **全品种覆盖**: A股、基金、债券、指数、可转债
- **资金面跟踪**: 北向资金、融资融券、龙虎榜
- **资讯分析**: 多源新闻抓取、情感分析、政策事件检测
- **技术分析**: MA/MACD/RSI/KDJ/BOLL等完整技术指标体系
- **市场状态检测**: 牛熊市识别、行业轮动分析
- **模拟交易**: 纸面交易（含T+1、涨跌停、印花税等A股规则）
- **策略回测**: 向量化回测引擎，支持多策略并行
- **AI智能体**: LLM驱动的市场简报、策略推荐、每日复盘
- **记忆系统**: 向量化经验存储，持续学习进化
--- H120_B ---
> 目的：把「同日同股不同源数字」的原因写死，先统一口径/隔离，再谈蒸馏与训练。本文件是 `docs/mc4-distill-training-framework-20261215.md` §2（v1.5）的落地件。
> 现状（实测）：
> - `<EXCLUDED_DATA_ROOT>/database/market_data.db` 有 `stock_daily`（不复权 OHLCV）、`stock_daily_qfq`（前复权 OHLCV+pe_ttm+pb+total_mv）、`stock_daily_qfq_adj`（**仅覆盖 2026-11-09~2026-12-15，27 行/股**，600519 adj_factor=8.6469）、`finance_pit`（statDate/pubDate/payload_json）、`money_flow_daily`、`analyst_rating`、`apocdata_announcements`（覆盖 2026-05-18 起）等。
> - `logs/tmp/_mc4/_wb_w2_items.jsonl` / `_wb_rece

===== H121 =====
--- H121_A ---
## 硬闸（任一失败→QUARANTINE，不进 SFT/盲测）
1. PIT/日期：evidence data_date/available_at≤as_of；tool_call as_of/result_data_date≤as_of；未来/最新/无日期/半回溯结果必须丢弃并写 unknown。
2. 证据：EID 必须存在于台账；数值/单位/日期匹配；工具调用可复述并与 ledger/DB 交叉核验；编造 EID/工具结果/无来源数字 = FAIL。
3. 契约/计算：JSON 可解析；13 维；weights/prior=100；delta=weight-prior；delta_trigger；score 1–5 或 null；S1–S11 完整；counter_evidence 非空；独立脚本复算，不信 self_check。
4. 冲突：价格/复权/单位与台账冲突写 conflicts status=unresolved，对应 score=null/unknown；不得静默选边。
5. 泄漏/污染：新任务 context 检查、同题/跨题残留、与冻结盲测/训练/校准/验证集
--- H121_B ---
# 选股面的定义审计（2026-12-12，用户点名后）

> 用户逐字：「AI选股的指标：不仅仅是考虑总市值/涨幅/近5日/换手率/成交额（i问财虽然这么输出，但它不一定只考虑这些）……
> 怎么去选股你有查过吗？我怀疑其他题目、其他训练、其他测评、其他学习，等等完全没有考虑清楚，就胡乱定义。」
> 本文回应：先给领域定义（带来源），再判我们现有各面到底量了什么，最后给正确设计。

===== H122 =====
--- H122_A ---
## A3 训练动力学：ΔW 轨迹（随 trace A 臂，零额外卡时）
- 已落地：`scripts/mc4_qlora_train.py` 新增 `--snapshot-every N`（先落当前步 ckpt 再复制到 `<out>/_snapshots/optNNNN/`；trace A 用 50）。
- 量：ΔW_t = W_t − W_0（LoRA A/B 拼接后的等效 ΔW）；‖ΔW_t‖、方向与最终 ΔW 的 cos、有效秩；50 题固定子集上的准确率。
- 判据：**top-1 方向对最终 ΔW 的累计贡献 ≥50%** 且准确率随 ‖ΔW_t‖ 单调（同族内）。
- 负控：⓪ 打乱标签臂（成本允许时）；若不允许 ⇒ 同臂**相邻步** ΔW 方向作零地板，**明写这是弱负控**。
- 已知限制：int1803（在跑）无快照 ⇒ 不接受 A3；A3 只对 trace A/A′。
--- H122_B ---
pt_iw_deep.py`：i问财 deep 的 S1–S11 文本→step_records；**切步/prefix/suffix/seq/stock split 规则与通用 `_mc4_step_records.py` 一致；不是 i问财专用规则**。
- WorkBuddy：`_mc4_wb_desktop.py` / `_mc4_wb_desktop_collect.py`（采集）/ `_mc4_wb_desktop_audit.py`（独立审计）/ `_mc4_wb_desktop_prompt.py`（模板）。
- 状态盘点：`scripts/_mc4_data_pipeline_status.py` 读取所有相关文件并输出 `logs/tmp/_mc4/_data_pipeline_status.json`，防止只盯 i问财、漏掉其它源。

===== H123 =====
--- H123_A ---
+h 收盘卖；涨停剔、跌停顺延 | 口径 | T+1 现实 | ✅ |
| 13 | 基准 | 全市场**等权**（非市值加权指数） | 口径 | 防大盘股偏差 | ✅ |
| 14 | 持有期下限 | MIN_HORIZON=3（禁次日方向） | 闸门 | 次日方向已证伪（事件面 4–6/30） | ◐ 基于特定证伪；新机制可复审 |
| 15 | 回撤熔断（kill switch） | 15% | **风控** | 运营保护 | ✅ 是触发器，不是验收闸 |
| 16 | 风险预算回撤阈值 | 10%（权益减半） | **风控** | 09-06 由 15% 收紧以便可触发 | ✅ 触发器 |
| 17 | 组合目标（多资产） | 年化 8–10% / 回撤 12–15% | **目标** | 现实的 long-only 目标 | ✅ 不是闸 |
| 18 | 赛事评分（期货杯） | 最大回撤率占 20% 权重、**零回撤满分** | **赛事规则** | 比赛章程 | ⛔ **不得当模型标准**：空仓 85.82 分 = 规则奖励不作为 |
--- H123_B ---
c/thesis/fsm.py | 72456e9f561e3a93c10bb839d0c5b56cac900c3ea05e8c4494ffc7b6a82a6f81 |
| src/thesis/hard_gates.py | a1644b6dcc6e93ad9329b07e779d3e8a5bef72b6a33d7d1acfdfd875675e11c8 |
| src/thesis/llm.py | 3cab422e2ef6c8059d8a1060f9df91b3df24eda21dfd181a4ef90ee17f89c3c1 |
| src/thesis/orchestrator.py | b92efd6e11e837a79b6cc2a71fbcf17090a85217c7cee789cc72e84e64333d22 |
