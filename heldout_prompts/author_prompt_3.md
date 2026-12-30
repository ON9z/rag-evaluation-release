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

===== H021 =====
--- H021_A ---
er-20261215.md` 同步。
- **Split v2**：新增 `scripts/_mc4_split_manifest_v2.py`（--selftest PASS：unknown→quarantine、iw_fast→quarantine、wb context_dirty→quarantine、explicit blind→blind、坏样本跨 split 必红）；生成 `_v2_split_manifest_v2.json`（sha e9d6cb4644c0bf6d）：n=118；train 15/10组、dev 3/2组、blind 42/8组、quarantine 58（iw_fast 40 + workbuddy 18）；`bad_groups=[] bad_prompt_sha=[] assert_ok=true`。
- **D1 builder v2.2**：`scripts/_mc4_build_d1_v2.py` 默认读 split v2，未知 id→skipped_unassigned（⛔默认 train），context_dirty/iw fast
--- H021_B ---
_v2_magnet_v3_arm_7b\s20261015` |
| `logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261015_cf7_distill_v2_magnet_arm_7b.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_magnet_arm_7b\s20261015` |
| `logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261015_cf7_distill_v2_magnet_v2_arm_7b.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_magnet_v2_arm_7b\s20261015` |
| `logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261015_cf7_distill_v2_magnet_v3_arm_7b.json` | `C:\Us

===== H022 =====
--- H022_A ---
要 ~20 日才走完，MA10 在早期震荡回升时把仓洗掉。**P2 用 fixed_20。**

**额外发现（z 阈值敏感度，供 P4 深挖）**：恐慌信号价值集中在极端尾部。fixed_20 下：

| z 阈值 | n | 均 | 中位 | 胜率 | 累计 |
|---|---|---|---|---|---|
| >2.0（现 live 阈值） | 26 | +0.40% | -0.07% | 50% | +10.45% |
| >2.5 | 23 | +0.14% | -0.24% | 48% | +3.25% |
| >3.0 | 22 | +0.61% | -0.06% | 50% | +13.36% |
| >3.5 | 20 | +1.23% | +0.94% | 55% | +24.69% |

z>3.5 时中位转正、胜率 55%、最差 -5.57%，显著更干净。**但这是事后选阈值 + n=20 小样本，属 in-sample
优化，不可直接当结论**——留 P4 敏感度做 pre-registered 验证（z 档 + 分年分段 out-of-sample）。
--- H022_B ---
_runs/s20261019_student_rule_v3_arm-R_nf4.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\_arms_7b\arms_L0_rat\s20261019` |
| `logs/tmp/_mc4/_fixt_partial_l1_20261020/_ruler_runs/s20261019_v3exam_arms_L0.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\_arms_7b\arms_L0\s20261019` |
| `logs/tmp/_mc4/_fixt_partial_l1_20261020/_ruler_runs/s20261019_v3exam_arms_L0_rat.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\_arms_7b\arms_L0_rat\s20261019` |
| `logs/tmp/_mc4/_fixt_partial_l1_20261020/_ruler_runs/

===== H023 =====
--- H023_A ---
### ② 处置：换成它**本来携带**的那个窗口，⛔ 不编具体分钟

| 原写法 | 新写法 | 依据 |
|---|---|---|
| `HH:Mx` | `HH:M0–HH:M9` | 例：22 点、十分位 3、个位未量 ⇒ `22:30–22:39`。信息量**只有「十分钟位」** ⇒ 窗口就是全部 |
| `HH:Mx–HH:Nx` | `HH:M0–HH:N9` | 范围整体仍是一个窗口（⚠ 逐 token 替换会得到 `13:10–13:19–13:30–13:39` 这种三段式） |

⭐ **本件⛔ 一个具体时刻都没新写** —— 那正是占位符当初的问题。
⭐⭐ **给读者的一句话**：这三份件里凡是 `HH:M0–HH:M9`，是**十分钟窗**，⛔ **不是**测量到的时刻。
--- H023_B ---
fixt_partial_l1_20261020/_ruler_runs/s20261019_ruler_distill_v2_scale71_arm_7b_s15_18.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_scale71_arm_7b_s15_18\s20261019` |
| `logs/tmp/_mc4/_fixt_partial_l1_20261020/_ruler_runs/s20261019_student_rule_r2_arm-R_nf4.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\_arms_7b\arms_L0_rat\s20261019` |
| `logs/tmp/_mc4/_fixt_partial_l1_20261020/_ruler_runs/s20261019_student_rule_v3_arm-R_nf4.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\_arms_7b\ar

===== H024 =====
--- H024_A ---
| 分支 | 喂的坏输入 | 结果 |
|---|---|---|
| `SKIPPED` | `ARTIFACTS` 指向 `scripts/definitely_absent_20261030.py` | 打印 `rc=SKIPPED (file not on disk)`，`SUMMARY … SKIPPED 1`，**rc=2** |
| `UNDECIDABLE` | 真实产物（`four_arm_verdict.py` 缺 13 件） | 打印 `[UNDECIDABLE]` + 它自己的 `判不了` 行，**计入 2** |
| `RED` | 真实产物（`mc4_decode_guard.py`） | 打印 `[RED]` + `⛔ FAIL …`，**rc 不进 SUMMARY 的 OK** |
| 关键字失效 | `key` 改成 `NO_SUCH_MARKER_20261030` | 打印 `(no line matched …; last line: …)`，`key-miss 1`，**rc=2** |
| 面名不存在 | `--face 不存在的面` | `
--- H024_B ---
## 五日影子核验器（scorecard，P4）

O3 的 stop_when 是「五个交易日 × 每天五个 sync 全部 `clean`」。本核验器是
**只读**的合成视图：把 sidecar 日志（`logs/agent_org/FinAgent_Org_<Task>.log`）
与控制库（`org_agenda`、`agent_events`、死信表）合成为每个 `(date, sync)` 一行，
再给出每日判决与 `clean_days=N/M`。

```bash
"$PY311" -X utf8 scripts/agent_org_shadow_report.py \
  [--control-db PATH] [--log-dir PATH] [--days 5] [--end-date YYYY-MM-DD] [--json]
```

===== H025 =====
--- H025_A ---
### 12.3 试点（`evals/_pilot_v6_types.py` · 72 条）

| 子轴 | n | 测什么 | 为什么选它 |
|---|---|---|---|
| `T_classify_session` | 36 | 交易时段规则改成**单标签**三选一 | v5 里 classify = **0 条**，纯题型差异 |
| `T_toolcall_must_call` | 12 | 从 13 个真实工具里选对 + 必填参数 | 工具表由 `run.tools_hint()` 现取 |
| `T_toolcall_no_tool` | 24 | **该不该调工具**（含 12 条「听起来要数据、工具表里根本没有」） | v4 的 48 条全是「调哪个 + 参数契约陷阱」，**这一半从没测过** |
--- H025_B ---
| 冻结面最高准入构念 | **5/8**（`mc4_exam_v4`） | 同上 ④ |
| 全仓唯一 ≥6 | `probe_v4c` **7/8** | 同上；而它是 10-23 审计逐条判死的那一把（§33.3） |
| 现有「链式」面 | **只有闭卷复利** `D1_chain`（59/60） | `logs/tmp/_mc4/probe_v4d/tasks.jsonl`；`gold_tool=None` ⇒ **不是工具链** |

===== H026 =====
--- H026_A ---
大 1023 / 各不相同**
（§8.4 用 2062 行实测）⇒ 大块池里躺着**几百种**互不相邻的尺寸。
这正是 `roundup_power2_divisions` 被设计出来要解决的形态。

- 写法：`PYTORCH_CUDA_ALLOC_CONF=roundup_power2_divisions:4,max_split_size_mb:128`
- ⚠ 前置：**只在 `backend:native`（默认）下生效**，`cudaMallocAsync` 下被忽略 ⇒ 起跑日志须确认没有换 backend。
- ⚠ 代价：取整**浪费显存**（最多 1/2^N 的过冲）⇒ 峰值会**略升**。N=4 时过冲 ≤6.25%，在 8 GB 上可接受；先试 **4**，不要一上来给 16。
--- H026_B ---
## 2. 方法/机理/解剖/马拉松（深层证据候选）
| 文件/组 | 日期 | sha256/规模 | 角色/备注 |
|---|---|---|---|
| `docs/anatomy-full-dimension-matrix-20261130.md` | 2026-11-30 | `13570fe91404d3ea0ec20860531ee3a26e37a5d9ec1aa99b75c30bedf2ad19f6` | 15 组 70 格覆盖清单；**自述不替代 36 格判决** |
| `docs/anatomy-verdict-20261211.md` | 2026-12-11 | `d130dcc2c5a3e04fa2395c3b8658938b691916c2a4f5c9d7cf246ee7789d9c48` | 36/70 格计数与逐轴表；含 v4 撤回订正 |
| `docs/anatomy-verdict-20261212.md` | 2026-12-12 | `5194e7a2c4afe6f0b6df6552083ab9d2d73d0b504735895504b23

===== H027 =====
--- H027_A ---
### 验证

```powershell
python -m pytest tests/test_pretrade.py tests/test_org_daily_sidecar.py `
  tests/test_org_handlers.py tests/test_org_live_switch.py `
  tests/test_end_to_end_shadow_day.py -q
```
--- H027_B ---
`conclusion(买入/不买入/无合格标的)` 或选股 `picks[]` 排序 + weights/prior/dims + data_quality + cot；**无 alpha 下成功标准 = 流程合规/可解释/排序质量/可复现/校准，不是收益** | 契约写进 freeze + 评测逐字段校验 |
| 变强 | 预注册主指标在盲测（新日期+新股+改写题面）显著优于 base/v9（95% CI 排除 0） | 主指标 + CI + 配对检验 + 多重校正 |
| 不退化 | 预注册非劣界 δ：回归指标 95% CI 下界 > −δ；δ 由功效分析/MDE 预先算出（⛔ 拍脑袋 2–3pp） | TOST/配对 bootstrap |
| 超越老师 | 多指标非劣 + 至少一项显著优；无 alpha 不主张收益超越 | 三轴：行为门/规则金标/探索性 alpha |
| 无 alpha | 现有仪器下**未检出**显著超额（CI 含 0）≠ 证明无能力 | 只写「未检出」 |
| 模板坍缩 | 输出多样性/反事实敏感性下降、跨题复制率升高 | 熵、结构同构率、disti

===== H028 =====
--- H028_A ---
占优）下 WIN 才算 WIN；单票口径（0.9036）只作敏感性读数。
⛔ 两个口径各报一个 WIN 再挑好看的那个 = 事后挑口径。
⚠ 若将来把学生改成采样解码 ⇒ **必须同样跑 3 票**。

**票级异常**：判决器另外报 `报错票` 与 `截断票` 的绝对数与比率（老师、学生各一）。
理由：**「报错」和「答错」在 `ok` 里是同一个值**。若某个构念的报错集中在限流/超时/5xx，
它会被读成能力差；而准入判据（「老师不是全对」）恰好**更容易**放这种坏构念进主判决 —— 两个错叠在一起。
实测两向：合成件里 `0/1152` 时保持静默；注入 12 条（36 票 = 3.1%）时打出 ⚠。
⇒ 报错率 ≥ 2% 时**先看逐题 `raw` 再下判决**，⛔ 不直接读 Δ。
--- H028_B ---
**的 callable（`Wave1Handlers(now_fn=...)` →
  `execution_trader` → `live_price`/`check`/gateway），⛔ 不是 run 开始时
  捕获的常量。不给 `now`/`now_fn` ⇒ 用**墙钟**（`decision_ledger.utc_now`），
  **不跳过**年龄规则。侧车生产即墙钟；`--now` 只钉窗口。

===== H029 =====
--- H029_A ---
## 研究公测（只读、纸面）

本机可用 Python 3.11（默认的 3.14 缺 `pytest/pandas/typer`）：

```bash
py -3.11 -m scripts.build_research_catalog
py -3.11 -m scripts.beta_setup --label local --api-key-label local-read
py -3.11 -m src.research.panel_server --host 127.0.0.1 --port 8899
py -3.11 -m scripts.beta_gateway --host 127.0.0.1 --port 8900
```
--- H029_B ---
的停手判据（「若第 2 步仍 >300 s 就先停下来报告」）
  由我 `taskkill //PID 30532 //F` 停掉。⚠ 包装器报的 `exit code 0` **不是训练成功**。

**1. 先量「哪一段」（准则 01）—— 长度不是主因**

| 语料 | 行数 | 总长均值（7B tokenizer） | 监督 token 均值 | `peak_res` | **s/iter** |
|---|---|---|---|---|---|
| `arms_L0` | 1212 | 353 | 21 | 9746 MiB | **4.60** |
| `arms_L0_rat` | 1212 | 642 | 143 | 11300 MiB | **50.66** |
| ⭐ **受控对照**：`arms_L0` 的**题面**补长到 rat 逐行总长（监督段仍是裸 JSON） | 1212 | 642 | 21 | **11300 MiB** | **51.09** |

===== H030 =====
--- H030_A ---
## 2. 现有各面「实际量了什么」审计

| 面 | 声称 | 实际 | 判决 |
|---|---|---|---|
| `mc4_select_table_v1` | 选股 | 按单列排序输出前 10（DeepSeek 49/50、Hy4 6/6 满分） | ⛔ **仪器**：这是代码该做的事；老师满分 ⇒ 无头寸 |
| `mc4_strategy_v1` | 策略判断 | 关键词覆盖（4 要素命中 ≥3 + 200 字） | ◐ 可被术语罗列刷分；需人读或 LLM-judge 校准 |
| `mc4_announce_v1` | 公告阅读 | 同文事实覆盖 + 编造/复述 | ◐ 公平但窄 |
| `mc4_event_dir_v1` | 预测 | 次日超额方向 | ◐ 客观但噪声；老师 13–21% 低于随机 |
| flow | 分析 | 本地表检索 | ✅ 检索仪器 |
| compute | 推理 | 算术执行 | ✅ 仪器 |
--- H030_B ---
| 已完 | 本节 section 字段下 0 行（引用的 id 记在别的 section 下） |
| Appendix: reproduction | 3373 | 1 | 0 | 已完 | 本节 section 字段下 0 行（引用的 id 记在别的 section 下） |
| Appendix B: ledger rows not asserted in the body | 5613 | 0 | 0 | 在写 | 正文 5613 字但文内 0 条 [Cnn]：数字没有落到证据行 |
