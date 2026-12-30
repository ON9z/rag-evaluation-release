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

===== H001 =====
--- H001_A ---
### 15.5 引擎 NaN 崩溃修复（顺手）
`allocation_backtester.py` panic/rebalance 买入 `int(budget/(px*LOT))` 遇 NaN 非确定性崩溃。已加 `np.isfinite` 守卫 + NaN 跳过计数 + NAV 非有限逐日断言（崩溃点即时定位）。烟测通过，`[NaN跳过] 0 次`。

---
--- H001_B ---
### (8) ⛔ 本节没做 / 未核

- ⛔ 未改任何语料 / 尺 / 训练 / 冻结件；⛔ 未建 (6) 的探针；
- ⛔ 未把 (2) 的反例当成「v7 会失败」的预测 —— v7 是**题面加句**，与「语料支持率」不是同一条轴；
- ⚠ **未核**：`get_related_stocks.limit`（9/38）与 `get_recent_news.limit`（10/17）在 v1 上**有没有可判的题**
  —— 本节没有逐条数，⛔ 不许把「表里没出现」读成「v1 上不存在」；
- ⚠ **未核**：v6 的 `query_market_data` 2/4 与 v1 的 3/13 是不是同一批模板（未逐字比）。

===== H002 =====
--- H002_A ---
news, **ir**, announcement}`，而源码 docstring 写的是 **`investor`**（投资者关系） | 题面 vs `iwencai_query.py:26` |

⇒ 12 道 clean 题带着这段契约。其中 **6 道的金标是 `search_iwencai`（契约相关）**，**6 道的金标是 `query_iwencai_stocks`（契约无关，且点名了竞争工具的参数）**。

**(2) 失败率（11 个 run 合计）**

| 组 | 题数 | 失败/机会 | 失败率 |
|---|---:|---:|---:|
| A：契约无关（金标 `query_iwencai_stocks`） | 6 | **27 / 66** | **40.9%** |
| B：契约相关（金标 `search_iwencai`） | 6 | 0 / 66 | **0%** |
| C：clean 无该契约（其余） | 42 | 6 / 462 | 1.3% |
--- H002_B ---
C146`（写 `args.out`）
- **脚本非零退出 = 没跑**：`C152` `C153`（`evals/run.py` 缺参数 rc=2）⇒ 要真核必须**带参数跑一次评测**，本轮不做

**④ 唯一剩下的 UNBACKED：`C135`** —— 时间敏感量，正文已写测量日；今天同一条命令读 `133/131/114`
（相对 2026-10-31 的 `129/127/110`，增长来自本项目自己新产的 arm）。已在 `source_cmd` 记下今天的读数与时刻。

---

===== H003 =====
--- H003_A ---
## 2.42 v7 读数：**R 0→4/15**（可选参数真的补上了）但 **F 3→5/18** ⇒ §2.33(5) 冻结规则判**灰区**；零 GPU 诊断定位到**题面缺陷**（20:26 · GPU 已跑完 rc=0 · 诊断零 GPU）

> 入口逐字：`[v7chain 2026-10-19 20:23:41] END eval tag=v7 rc=0`
> 判读件 `_v7_readout_20261019.py`（口径写在 `docs/...` §2.33(5)，**跑之前**）。
--- H003_B ---
## §6.4 新增 Tier 1（比 E4 更便宜、也更灵敏的等价判据）

⭐ 判「等价」不必等到评测读数：**同 seed、同一批起步行、跑 N=30 个优化步，逐步比 loss**。
- **T1-a**：`|loss_A1 − loss_A0| / loss_A0 < 1e-3` 对**每一个** step 成立；
- **T1-b**：差值**不随步数单调增长**（浮点非结合会产生噪声，⛔ 但不该有系统性漂移）；
- **T1-c**：第 30 步的 **adapter 权重相对差** L2 < 1e-3。
T1 全绿 ⇒ 两条路径在数值上等价，E4 只是复核；T1 任一红 ⇒ **A1 实现错了**，先修实现，⛔ 不拿 E4 替它。

===== H004 =====
--- H004_A ---
- ⛔ **订正**：§2.245(8)② 的「在 v3 上，**240 条的有效分辨率 = 45 条 / 3 个映射**」⇒ **只对 seed 维度成立**（PLAIN4），⛔ 不能写成尺的属性；标题式写法「240 = 180 恒对…」必须带「**六份件上**」这个限定。
- ✅ **不订正**：(a) 餐饮机制（base 回显 9/15 vs 训练件 0/15 → 逐字 `食品饮料`）；(b) **seed** 方差 100% 来自 玻璃+包装（PLAIN4 精确分解 sd 4.03→0.50→0）；(c) 簇级 p 三个数（`0.0352` / `4.0e-05` / `0.0094·0.0237`）—— 它们只用**配对的那两份文件**，与分组范围无关；(d)「极差 9 是**整簇**翻，⛔ 不是弥漫噪声」—— 在 **seed 维度**上仍然对。
- ⚠ **新的读法**（⚠ 这条是**读法**，⛔ 不是新判决）：v3 对**不同臂/题面**是**有分辨力的**（16 簇全动），只是**每簇通常只动 1–2 题**；把它说成「只有 45 条有效」= 我按**种子维度**外推
--- H004_B ---
**不得**因此回头去改已冻结的 `PREREG-HOI.md`（⭐ 那是事后调参 ✗）✗ ⭐ ⇒ ⛔ **不得**在检验段跑长窗"⭐ 预演 ✗"（⭐ 看了就污染 ✗）✗ ⭐ ⇒ ⭐ 正解 ✗：⭐ 若要测长窗 ✗、⭐ **另立预注册** ✗（⭐ 与 `HMOM250` 同款处置 ✗）✗ ⭐ ⚠️ 且 ⭐ **本发现 ⛔ 不构成"⭐ OI 有边 ✗"** ✗ —— ⭐ OI 至今**零测试** ✗（⭐ 事前预注册、尚无数字 ✗）✓ |
| 173 | ⭐ 瓶颈 ⛔ 不是「⭐ 还差哪个维度 ✗」—— ⭐ 是 ⭐ `N_eff` ⭐ 天花板 ✗（⭐ 加维度 ⛔ 不解决、⭐ 还会加重多重检验 ✗） ⭐ 一手算术（⭐ 全部出自本仓件 ✗ · ⭐ 我复算过 ✗）： ⭐ `t ⭐ ≈ ⭐ Sharpe_月 × √N_eff` ✗（⭐ `APPENDIX-W2HE` §140 ✗）✗ ⭐ ⭐ 实测 ✗：⭐ t ＝ **2.81** ✗ ｜ ⭐ Sharpe_月 ＝ **0.248** ✗ ⇒ ⭐ 反解 ⭐ `N_eff` ＝ **128.1** ✗ ⭐ ⭐ 门槛 ✗：⭐ `|t| ≥ 3.2` ✗ ⇒

===== H005 =====
--- H005_A ---
## 2.43 `base0 × v6` 落盘：冻结口径 **K15 = 13/15 ⇒「理由格式/训练分布效应」**，但其中 **6 条是 `required=[]` 伪命中**，剔除后 **7/15 ⇒ 灰区**（20:30 · GPU 已跑完 rc=0 · 读数零 GPU）

> 入口逐字：`[v6base 2026-10-19 20:28:18] END eval tag=v6 rc=0` → `v6base chain done`
> 读数件 `logs/tmp/_mc4/_v6base_readout_20261019.py`（口径与分母**全部 import** 自
> `_v7_readout_20261019.py`，准则 32；`load_tasks/load_raw/score/out_args/gold_keys/tool_of` 无一处重写）。
> 规则：§2.37(3)（**写于本次评测之前**，本节 ⛔ 不改它）。
--- H005_B ---
op-pct` ／ ⭐ 到 `--deadline` ／ ⭐ 持仓超 `--max-hold-min` ✗ ⭐ ⭐ 动作 ＝ ⭐ `close-all` ✗ ⇒ ⭐ 两源确认（⭐ `margin == 0` ✗）⇒ ⭐ 不平就重试 ✗ ⭐ ⭐ 硬边界逐字 ✗：⭐「⭐ **只平仓、⛔ 绝不开仓** ✗」✗ ✓ ⭐ ② ⭐ 参数（⭐ 会话未传 ⇒ ⭐ 取默认 ✗）✗：⭐ `--guard-min` default **120** ✗（⭐ L66 ✗）✗ ⭐ ⇒ ⭐ 日盘 52 分 ／ ⭐ 夜盘 50 分 ⇒⭐⭐ ⭐ **`max_hold` 永不触发** ✗ ⭐ ⇒ ⭐ 看门狗的有效触发是 ⭐ **`deadline`** ✗（⭐ 会话传 `--deadline` ＝ `a.exit_by` ✗）✓ ⭐⭐ ③ ⭐ 为什么**不打架** ✗（⭐ 三条依据 ✗）✗： ⭐ ⭐ ⓐ ⭐ **触发判定在「⭐ 有仓 ✗」分支里** ✗ —— ⭐ L156 逐字 ✗： ⭐ 「⭐ 它⛔ **不会再触发平仓** ✗ —— ⭐ 触发逻辑在"⭐ 有仓 ✗"分支里 ✗」✗ ⭐ ⇒⭐⭐ ⭐ 引擎已平时 ✗、⭐ 看门

===== H006 =====
--- H006_A ---
=2880 × 30 s = 24 h`**（GPU 连续空闲门），且 `GATE_STREAK=10` ⇒ 需连续 5 分钟空闲才起。
⛔ 但**顺带看到一处不拦的 rc**（记录，⛔ 本节不改）：

| 位置 | 现状 |
|---|---|
| `_chain_alias_ladder.sh` `② … eval rc=$?` | **只打印，不判** ⇒ 某个 seed 的评测失败会让链继续跑下一个 seed，最后仍打 `DONE` |
| `_chain_alias_ladder.sh` `③ … 读数 rc=$?` | **同上** ⇒ 读数件失败也不停 |

⇒ ⚠ **后果**：最终判读（预注册 §4.1 的「20 格」）若缺 seed，**必须由人从 `alias_ladder_runs/` 的文件数看出来**，日志末尾的 `DONE` ⛔ 不能当「全跑完」。
⚠ 若真出现，正确做法是**看那个 seed 的 json 是否在盘 + 重跑该 seed**，⛔ 不是把缺的格从分母里剔掉（那会让判据恒假）。
--- H006_B ---
*；每条过 schema validator；17 标签分层 × 每标签 40–80，总数 ≤1200 |
| Q5 | **(b) 允许一次预注册的配方修正后重跑**。「允许动」= LoRA 超参 / 合成配比 / 模板措辞 / 变异算子顺序 / 种子 / batch 等**但仍在 Q3 预算内**；「⛔ 不许动」= 底座（仍全精度 Qwen2.5-3B-Instruct）· 适配器类型（仍 LoRA，⛔ 不得改 QLoRA/全参/小底座）· 训练目标面（只格式/契约，不碰语义）· 数据源边界 · 判据 · 尺/隐藏集协议/stop_when 上限。**修正须一次性预注册，修正后无论结果如何永久停** |

===== H007 =====
--- H007_A ---
⭐ ⭐ ② ⭐ 上述"⭐ 看门狗走无仓分支退出 ✗"是**推断** ✗（⭐ journal ⛔ 无 `EXIT_NO_POS` 记录 ✗）✗ ⇒ ⭐ ⭐ 但 ⭐ 三件事实（⭐ 两笔 closeall 0 成交 ✗ · ⭐ 拒因持仓不足 ✗ · ⭐ 现无仓 ✗）**足以排除重复平仓** ✓ |
| 231 | ⭐ 期货的"今天"＝【**交易日** ✗】（⭐ 含【前一日自然日夜盘】✗）⇒ ⭐ 按 `tag` 过滤会**整段漏掉夜盘往返** ✗ ⭐ 事实（⭐ 2026-10-16 20:2x 现跑 ✗ · ⭐ 全只读 ✗）： ⭐ ① ⭐ 交接件逐字写"⭐ 今日仅 **1 笔**平仓成交 ✗" ✗ ⇒ ⭐ 那是按 ⭐ `t10day` ⭐ 过滤的结果 ✗ ⭐ ② ⭐ 而平台 ⭐ `trades --date today` ⭐ 返回 **4 条** ✗（⭐ 2 开 ＋ ⭐ 2 平 ✗）✗： ⭐ ⭐ `10-15 22:25:22` 开 @13813 ⇒ ⭐ `22:59:59` 平 @13884 ✗（⭐ 该夜盘 tag ＝ ⭐ **`t8night`** ✗ · ⭐ journal 逐字可证
--- H007_B ---
**The faces that could judge capability admit nothing.** Across the eighteen frozen faces in this
repository 10,636 items are not `tool_call` (extract 8,976; classify 1,258; format 402) and 1,953 are.
The headline face tc1095 is 1,095 of 1,095 `tool_call`: it contains no knowledge, extraction or
arithmetic item at all. Four faces carry a teacher reading — `mc4_exam_v3` 390 items, `v4` 384, `v5`
504, `abstain_v1` 120 — and the teacher's accuracy on them runs from 75.0% to 100.0%. Exactly one of
t

===== H008 =====
--- H008_A ---
gets
opposite answers at the two precisions, which is why the second one cannot be used to certify the
first. The precision question is the only number standing on three faces
(quantization, hardware, deployment), and on deployment it is a precision reading, not a
deployment one — which is why deployment still carries a gap in §4.6.
--- H008_B ---
/visible_trace)、防作弊/脏数据硬闸、训练器 D16/D08、timeout/队列规则、当前运行状态 |
| v1.8 | 2026-12-17 23:5x | 用户要求再次更新框架+纠错+「变强且无退化」计划；一次思考→查资料→二次思考→问顾问→最终思考 | 见 §21：定义先行（变强/无退化为可检验操作定义，不写绝对/单调断言）；纠错 D20+（json_parse_ok 口径、NLL 跨语料、PE/PB 候选、队列空窗、WorkBuddy v2d/10条、i问财 58 未清洗）；D16/D17 前置闸；GPU/队列真实状态指针；模型迭代 pre-register/guardrail/stop_when |

===== H009 =====
--- H009_A ---
增 **③'''** ✗）✗： ⭐ ⭐ 判据 ✗：⭐ journal 出现 ⭐ `EXEC_ENTRY_FILLED` ✗ ⇒ ⭐ **真建过仓** ⇒ ⭐ 后续"⭐ 账户为平 ✗"**有实义** ✓ ⭐ ⭐ 三分支 ✗：⭐ 有入场成交 ⇒ ✅ 有实义 ✗ ｜ ⭐ 有 `EXEC_ABORT` ⇒ ⚠️ 会话自拒 ⇒ ⭐ 平凡 ✗ ｜ ⭐ ⭐ 无入场成交 ⇒ ⚠️ **平凡通过、⛔ 不作证据** ✗ ✓ ⭐ ⭐ 实测 ✗（⭐ `--force` ✗）✗：⭐ 现刻无入场成交 ✗ ⇒ ⭐ 打出 ⭐ ⭐ ⭐「⚠️ **无入场成交记录** ⇒ ⭐ 若会话本该建仓 ⇒ ⭐ 须查为何没成交 ⇒ ⭐ ⭐ '账户为平' **平凡通过、⛔ 不作证据**」✗ ⇒⭐⭐ ⭐ **判据生效** ✓ ⭐ ⚠️ 顺手修一处自身缺陷 ✗：⭐ 新段依赖 `TODAY_ISO` ✗、⭐ 而该件**只定义了 `TODAY`** ✗ ⇒ ⭐ ⭐ 补定义 ✗ ⇒ ⭐ 编译通过 ✓（⭐ 否则 14:58 一到就崩 ✗）✓ ⭐⭐ 规矩 ✗：⭐ 判"⭐ 某事已完成 ✗"（⭐ 已平 ／ ⭐ 已清 ／ ⭐ 已恢复 ✗）时 ✗ ⇒ ⭐ ⭐
--- H009_B ---
had landed) ⇒ the design is instantiated, the measurement is not | `[C100]` |
| 8 | 上下文/记忆 context | working memory / interval length | `acc(ctx)` | **COLINEAR**: a `seq` entry exists but co-varies with five fields; **0 readings** (`[C07]`) | `[C07]` |
| 9 | 量化/压缩 quantization | weight class | accuracy at fixed precision, same run | 7-arm ladder; same-artifact `M_bf16 167` vs `M_nf4 145` at N=203; ⚠ across-artifact pairs are **not** same-run evidence | `[C101]` |
| 10 | 持续学习/抗遗忘 retention | det

===== H010 =====
--- H010_A ---
（⭐ 照实 ✗）✗：⭐ 我用 `glob("logs/tmp/_fcup_w2he*")` **未给 `path`** ✗ ⇒ ⭐ 它按**会话工作目录 `D:\Documents\Downloads`** 解析 ✗、⛔ **不是仓库** ✗ ⇒ ⭐ 报"⭐ No files found ✗" ⇒⭐⭐ ⭐ 我据此**差点又写一个假缺口** ✗ ✓ ｜ ⭐ 规矩 ✗（⭐ 四条 ✗）✗： ⭐ ① ⭐ 判本线的"⭐ 缺口／未测 ✗"**之前** ✗ ⇒ ⭐ 必须读 ⭐ **`APPENDIX-W2HE` 的骨架** ✗（⭐ `^#{1,3} ` 一次列全 246 节 ✗）✗、⭐ 按节标题**定点读**那几节 ✗ ⭐ ② ⭐ ⛔ **不许用交接件／paste 的摘要当状态** ✗（⭐ 它们**必然**是过期快照 ✗ · ⭐ 与 #235／#239 合并 ✗）✗ ⭐ ③ ⭐ ⭐⭐ **`glob` 一律显式给 `path`＝仓库绝对路径** ✗ —— ⭐ 会话工作目录**不是**仓库 ✗ ⭐ ④ ⭐ "⭐ 文件不存在 ✗"型判断 ✗ ⇒ ⭐ 必须**两条独立路径**都确认 ✗（⭐ glob ＋
--- H010_B ---
The tie is also under-powered, and the paper says so here rather than only in §8. The `L0` arm has
four runs on this corpus — 220, 213, 222, 216, mean 217.75, sd 4.03 — so a single-run difference
carries a 95% half-width of `1.96 × sd × √2 = 11.2` items (`[C114]`). That is the
*narrowest* member of the family: it is the normal approximation, which treats the sd as known,
while these four runs give the sd three degrees of freedom, and `t₀.₉₇₅,₃ × sd × √2 = 18.1`. The
paper therefore reports both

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
