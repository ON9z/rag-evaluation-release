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
