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

===== H011 =====
--- H011_A ---
at is not because the checks were wrong. Two returned `NOT_IDENTIFIABLE`, which
is a third outcome, distinct from both pass and fail: the configuration records contain no pair of
runs differing only in the capacity parameter and none differing only in `seq` (a control on
`epochs` yields one such pair, which is how we know the matcher is not vacuous), and the truncation
branch returns the same shape whether or not it truncated, so an upper-layer count cannot tell "was
cut" from "was not cut" — th
--- H011_B ---
⭐ 本窗修复**生效** ✓」✗ ⇒⭐⭐ ⭐ **新判据在真工具里工作** ✓ ⭐ ⭐ ③'' 基线对照 ✗：⭐ `bars` **214→214** ／ ⭐ **20261015→20261015** ✗ ⇒ ⛔ **行数未增加**（⭐ 正确 ✗）✓ ⭐ ⭐ ③ 账户闸 ✗：⭐ L2 ✅ ／ ⭐ L6 ✅ ／ ⭐ 闸结论 ✅ 全过 ✓ ⭐ ⭐ 判决 ✗：⭐ ⛔ **4 项未中** ✗ ｜ ⭐ `rc ＝ 2` ✗ ⇒⭐⭐ ⭐ **如实判红、⛔ 不假绿** ✓ ⭐⭐⭐ ⭐ 更重要的发现 ✗：**轮次推进速率实测** ✗（⭐ 决定本窗能做什么 ✗）✗： ⭐ ⭐ Round 100 ✗：⭐ 时钟 **13:52:22** ✗ ｜ ⭐ Round 105 ✗：⭐ 时钟 **13:52:39** ✗ ⭐ ⭐ ⇒ ⭐ **5 轮 ＝ 17 秒** ✗ ⇒⭐⭐ ⭐ **约 3.4 秒／轮** ✓ ⭐ ⭐ ⇒ ⭐ 距 14:58 需约 **66 分钟** ✗ ⇒ ⭐ 需 ⭐ **约 1,160 轮** ✗ ⭐ ⭐ ⇒⭐⭐ ⭐ 而本窗**只剩 151 轮**（⭐ 105／256 ✗）✗ ⇒ ⭐ **

===== H012 =====
--- H012_A ---
| # | 材料 | 一手核到哪一步 | 说了什么 |
|---|---|---|---|
| **L1** | **Octopus**（arXiv:2404.01549） | ✅ **摘要原文**（curl 200 逐字读） | 对 **2B/3B/7B** 用 curated API 文档集微调，**「significantly enhancing the accuracy of API function calls」**，并提出 **conditional masking** 保格式；自称在其 benchmark 上**优于 GPT-4** |
| **L2** | `canbingol/qwen2.5-3B-Instruct-conversational-tool-call`（HF） | ⚠ **未核**（HF 被墙；数字来自 search 综合） | 称：**底座 = Qwen2.5-3B-Instruct**（⭐ **与本仓同模型族**），训于 APIGen-MT-5k；`irrelevance detection` 72.08 → **81.25（+9.17）**，`mu
--- H012_B ---
Both artifacts declare the same base arm and the same teacher. The comparison is paired: on tc1095,
25 items only the base gets right, 329 only the teacher, exact McNemar p = 8.5×10⁻⁶⁹ (`[C79]`).
That p treats items as independent; tc1095 records two clustering variables of its own and the
ordering survives both — by `skeleton_id` 29 clusters to 2 (sign p = 4.6×10⁻⁷), over the 687 items
with an industry slot 24 to 7 (p = 3.3×10⁻³) (`[C83]`).

===== H013 =====
--- H013_A ---
- 一次进程内循环：每轮 ≤ `--sweep-seconds`（默认 180；计划任务传 150），
  从 `minute_coverage_daily.last_cursor` 续跑，轮间 pause
  `--interround-seconds`（默认 5）。
- 每轮向 stdout 打一行 JSON（`event=sweep`），结束时一行
  `event=summary`；计划任务的 wrapper 把 stdout/stderr 追加到
  `logs/agent_org/FinAgent_Org_MinuteCollect.log`。
- **非交易日 / 09:25–11:35、12:55–15:05 之外 / 已过最后一个 `--until`**
  ⇒ 直接退出 **0**，summary 里 `status=skipped` + `reason`
  （`non_trading_day` / `outside_session` / `past_until`）。周末跑一次不是故障。
- 宇宙库读不到 / 宇宙为空 ⇒ `status=error` + 退出码
--- H013_B ---
- **主判**：`ok = 最终答案对` ∧ `执行轨迹里每跳工具对`。
- **分项**（只记不判）：`step_reach`（走到第几跳）、`arg_exact`（参数逐字相等）、
  `tool_exact`、`answer_exact`、`turns`、`finish`、`truncation`。
- **失败分类**（决定准入，见 §6）：`{1 选错工具, 2 参数值错, 3 没执行/没回喂, 4 壳/非解析, 5 答案错, 6 超预算}`。
  ⭐ **分类必须由代码判**（读轨迹里的 tool/args 与金标逐跳比），⛔ 不许我事后手判。
- **执行器**：`ToolRegistry.execute(name, args)`（仓里已有，`src/agent/tools/registry.py:58`
  自带 `try/except` 与 JSON 化），⛔ 不另写执行层。
- **协议 = 部署的协议（v0.2 新增，⛔ 不许自造）**：请求体必须与
  `src/agent/llm_client.py:1032-1040` 同款 —— `{model, mes

===== H014 =====
--- H014_A ---
| n_ok | 臂（末两段） | 分母 | 题集 sha | max_new | 结束时刻 | 文件 |
|---:|---|---:|---|---:|---|---|
| 293 | `（空）` | None | `<缺>` | None | None | `logs/tmp/_mc4/_cmp_v3exam_plain_20261020.json` |
| 1 | `n1/s20261023` | 1 | `ea1a9e1b5373` | 4096 | 2026-10-26T13:23:33 | `logs/tmp/_mc4/_smoke_runs/s20261023_smoke3b_N1.json` |
| 1 | `distill_v2_magnet_v2_arm_7b/s20261019` | 2 | `d1f6ef05a95b` | 4096 | 2026-10-26T19:05:42 | `logs/tmp/_mc4/_smoke_tc1095/s20261019_tc1095smoke_distill_v2_magnet_v2_arm_7b.json` |
| 3
--- H014_B ---
### ⑤ 三道闸（改完当场跑）

`check_claim_ids` **PASS**（EVIDENCE=85 · CLAIMS=160 · 逐字相同=85）·
`check_citations` `rows=160 ids=160 duplicates=0` / `tags_distinct=160 dangling=0 cited=160 uncited=0` ·
`section_status` `CSV 行=160 · verified=true 142 · 未被引用=0` · `_pointer_resync --check` 21 个指针锚文本全唯一。

===== H015 =====
--- H015_A ---
| 边界 | 事实 | 后果 |
|---|---|---|
| **回测窗口** | `daily_basic_monthly` 只有 2018-01 起；红利选股依赖它（dv_ratio/total_mv） | 完整窗口 = **2018-02 ~ 2026-08（~8.5 年）**，非 10 年。2016 qfq 价格有、但股息/市值无 |
| **打新不能逐只回测** | `new_share` 是 tushare 实时拉取（未来日历），无历史表；中签是随机事件 | 打新**按期望年化建模**（见 §3.3），非逐只模拟 |
| **红利低波 = 防御 β** | 已证伪（Sharpe 0.62 vs 0.48，无 α） | 组合的「超额」主要来自打新/逆回购/恐慌三块**结构性红利**，不是选股 α |
| **打新收益 regime 依赖** | 2020-21 每万市值 ~17%/年（历史极限），注册制收紧后趋降 | 用**近三年实际**做基准 + 乘数敏感度（0×/0.5×/1×/1.5×），弃用 17% 这种尾部幻觉上界（见 §3.3） |
| **印花税时变** |
--- H015_B ---
net_v2_arm_7b/s20261019` | `magnet_corpus_v2` | 1212 | 227 | 20261019 | 3/16 | 2026-10-17T02:55:09 | `mc4_qlora_train.py:224-241）` |
| 92 | `distill_v2_magnet_v3_arm_7b/s20261015` | `magnet_corpus_v3` | 1125 | 210 | 20261015 | 3/16 | 2026-10-17T14:56:22 | `mc4_qlora_train.py:224-241）` |
| 93 | `_arms_7b/arms_L0/s20261015` | `arms_L0` | 1212 | 227 | 20261015 | 3/16 | 2026-10-17T20:51:47 | `mc4_qlora_train.py:224-241）` |
| 94 | `_arms_7b/arms_L16/s20261015` | `arms_L16` | 1212 | 227 | 20261015 | 3

===== H016 =====
--- H016_A ---
FACES (15；三值→`recomputed`=有证据 / `reprinted`=部分 / `no`=缺)
| 面 | 状态 | 缺什么 |
|---|---|---|
| 设计 | 有证据 | — |
| 蒸馏 | 有证据 | —（今日由 reprinted 转正；selftest 喂损坏训练器 ⇒ RED） |
| 结构 | 部分 | `classify_context` 的 AST 逐字段 diff 未接到本面账行 |
| 语料/数据构建 | 有证据 | `load_corpus` 里一个不按 id 合并的加载分支（没做） |
| 对齐/RLHF | 有证据 | 偏好数据 + β/KL 训练分支（没做） |
| 推理/解码 | 有证据 | ⚠ 两个判决件一红一绿（`rc=2 RED` vs `rc=0 OK`），不是缺对象 |
| 评测/课程 | 有证据 | 13 个 `_ruler_runs/s{seed}_ruler1_arms_L{L}.json`（没做） |
| 上下文/记忆 | 部分 | `--seq` 旗标；闸分母 19 vs 树里 129（做了没接） |
|
--- H016_B ---
## §15 步 9 / 闭行审计：**不可闭**（硬门未满足：Q3d = `not_computable`）（2026-10-04）

> 顾问 Q4 第 9 步。**只读审计**，⛔ 不改原脚本、⛔ 不重跑主口径、⛔ 不改判决、⛔ 不接任何钩子/测试。
> ⚠ **关格归用户** —— 本节只出**判决与依据**，⛔ 不动账本任何一格。
> 本节数字 = **2026-10-04 现场跑** `scripts/pead_check_closure.py`（rc=0）所得。

===== H017 =====
--- H017_A ---
### 4.3 防幻觉
SignalAgent 输出 `expression`（如 `0.22*carry+0.24*rev1+...`）与 `weights`；解析器只允许因子名/数字/`+`/`*`，拒绝未知因子、负权重、权重和≤0、表达式-权重不一致；ReviewAgent 确定性检查冗余相关>0.9、单因子权重>0.6、因子数<3、训练IC正比例<0.4；数值由回测/风险引擎执行，LLM 不参与闸门判定。
--- H017_B ---
### 15.10 ⭐ 死锁说明（**交用户**）—— 硬门 vs「世界性的缺料」

⚠ 这条硬门是**顾问计划自己写的**（⛔ 不是用户裁的）。它的形状是：

> 「Q3d 输出 `not_computable` ⇒ **不许闭行**」

而本轮测得：`not_computable` 的成因是**世界本身的性质**（测过的免费上游都不带时分），
**⛔ 不是「我们没去取」**。⇒ 二者合起来意味着：**只要这条硬门不动、且免费面上确实没有时分，
这条审计就【结构上永远关不掉】**。

===== H018 =====
--- H018_A ---
## 构建 bundle

```bash
py -3.11 -m scripts.build_research_catalog
py -3.11 -m scripts.beta_snapshot
py -3.11 -m scripts.build_static_site
py -3.11 -m scripts.build_docker_bundle
```

输出 `dist/ms_docker/`：

```text
Dockerfile
ms_deploy.json
README.md
.dockerignore
app/
  scripts/beta_gateway.py
  src/research/public_api.py
  panel/*.json
```

`ms_deploy.json`：
--- H018_B ---
## 6. 2026-12-16 00:5x 框架 v1.5 纠错（计划已批准）
- 顾问（DeepSeek research）+ 文献（ACL2025 Capture the Key 4.7% key steps；ACL2026 CoT compression；CoTCD；FinNLP2026/NBER w35247/FinCutBench PIT；ReasonFlux-PRM）复核：当前 D1 70 样本=5 条 memo 字段块=**D1-schema smoke**，不是 step级 CoT；有效独立组 n=5；DeepSeek 12 CoT 未入管线；split 未知日期默认 train 为 P0 泄漏；WorkBuddy 同窗口 18 题 context_dirty。
- 已改 `docs/mc4-distill-training-framework-20261215.md` → v1.5（D1-schema/D1-CoT 分离、删除 short rationale≤256、WorkBuddy context_dirty、PIT available_at/复权/PE-PB

===== H019 =====
--- H019_A ---
规格 + 无对应/贡献/缺口 + 追加 |
| `docs/research-marathon-llm-lifecycle-20261102.md` | 2026-11-02 | `b2b9b7abcfd315ecba327935c0233c8e2c346ceefbc102209527da51a283f615` | 形式化/否定结论审计/实验程序/三把尺 |
| `docs/research/marathon-20261103/MARA-MARATHON-TO-ALGORITHM-20261105.md` | 2026-11-05 | `2c1367bc54c261faa131f8f9c72741472ea827e6293d82f6e9df711c70ffec91` | 数学转换手册 + 负迁移清单 + 顾问轮 |
| `docs/research/marathon-20261103/` 其余 | 2026-11-03..05 | 305 份 md（含手稿/日志） | 需按标题与日期筛选，不能整目录当结论 |
--- H019_B ---
relabel a finished shadow sync). The summary then carries
  `"live": true, "executed": true` (with `--notify`, the alert carries
  `live`); a day the calendar skips reports `"live": true, "executed": false`.
  `clean` is computed exactly as in shadow and no new event type is written.
  Without `--live` the sidecar never reads the window: shadow output is
  byte-identical whether a window is armed, expired or absent.
* `--confirm-live` without `--live` is ignored with a warning on stderr; the

===== H020 =====
--- H020_A ---
的副作用**。

⇒ **顾问第四轮 Q2 的前提「tc32/33/34 = 题面缺口 ⇒ 修好本地就过」，
对【云端】成立（三条全修、零损坏），对【本地】被证伪（三条仍红，且新弄坏 11 条）。**

**第五轮裁定**（全文 `docs/audit-20261008/deepseek-mc2-mc4-20261008.md`）：
- **Q1 = (a) 回滚甲** —— v2 作废主判，`tools_hint()` 回 v1，**乙按 v1 基线跑**。本地基线 = **164**，云端 = **192**。
- **Q2 = (a)** MC-2 **只改闸①**；BH(q=0.10) 明确记为**未做/零对象**；⛔ 不自建 sweep。
- **Q3 = (c)** MC-1 落 `factor_library.FACTORS[*]` **代码**，⛔ 不动 DB/schema。
--- H020_B ---
04 | `<缺>` | 256 | 2026-10-17T03:28:50 | `logs/tmp/_mc4/_negctl_alias_read3/_ruler_runs/s20261017_ruler2_distill_v2_magnet_v2_arm_7b.json` |
| 290 | `distill_v2_magnet_v2_arm_7b/s20261017` | 304 | `<缺>` | 256 | 2026-10-17T03:28:50 | `logs/tmp/_mc4/_negctl_alias_read2/_ruler_runs/s20261017_ruler2_distill_v2_magnet_v2_arm_7b.json` |
| 290 | `distill_v2_magnet_v2_arm_7b/s20261017` | 304 | `<缺>` | 256 | 2026-10-17T03:28:50 | `logs/tmp/_mc4/_negctl_alias_read/_ruler_runs/s20261017_ruler2_distill_v2_m
