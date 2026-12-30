# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立出题人 + RAG 评测审稿人。请为下面每对匿名源文本（每对 A/B 来自不同文档）各写 1 条**必须同时用 A 和 B 才能完整回答**的并列双问，并给出 A/B 各自逐字支撑 quote + 组合答案。
> 
> 严格规则：
> 1) 只使用给定 A/B 文本，不用外部知识。
> 2) query 必须是自然、自包含的简体中文问题；**严禁出现 H01/Q01/A/B/第一段/第二段/材料/文本等指代标签**；读者不应知道存在两段材料。必须包含两个子问（依赖 A、B 各自具体事实）。
> 3) query 不要照抄 quote 或连续 ≥8 字符长片段；必要数字/实体可保留。
> 4) `quotes` 的 A 必须逐字连续复制自 A 段，B 必须逐字连续复制自 B 段，各 20–120 字符；不得省略号/改写/补标点。
> 5) 先输出 2–3 条风险审阅（≤150 字），然后**只输出一个 ```json 代码块**，包含本批对象：
> {"pid":"H001","usable":true,"query":"...","answer":"...","quotes":{"A":"...","B":"..."},"query_type":"multi_evidence"}
> 若某对无法构成双源题，设 usable=false 并加 note。
> 
> 下面是本批源文本：
> 
> ===== H001 =====
> --- H001_A ---
> ### 15.5 引擎 NaN 崩溃修复（顺手）
> `allocation_backtester.py` panic/rebalance 买入 `int(budget/(px*LOT))` 遇 NaN 非确定性崩溃。已加 `np.isfinite` 守卫 + NaN 跳过计数 + NAV 非有限逐日断言（崩溃点即时定位）。烟测通过，`[NaN跳过] 0 次`。
> 
> ---
> --- H001_B ---
> ### (8) ⛔ 本节没做 / 未核
> 
> - ⛔ 未改任何语料 / 尺 / 训练 / 冻结件；⛔ 未建 (6) 的探针；
> - ⛔ 未把 (2) 的反例当成「v7 会失败」的预测 —— v7 是**题面加句**，与「语料支持率」不是同一条轴；
> - ⚠ **未核**：`get_related_stocks.limit`（9/38）与 `get_recent_news.limit`（10/17）在 v1 上**有没有可判的题**
>   —— 本节没有逐条数，⛔ 不许把「表里没出现」读成「v1 上不存在」；
> - ⚠ **未核**：v6 的 `query_market_data` 2/4 与 v1 的 3/13 是不是同一批模板（未逐字比）。
> 
> ===== H002 =====
> --- H002_A ---
> news, **ir**, announcement}`，而源码 docstring 写的是 **`investor`**（投资者关系） | 题面 vs `iwencai_query.py:26` |
> 
> ⇒ 12 道 clean 题带着这段契约。其中 **6 道的金标是 `search_iwencai`（契约相关）**，**6 道的金标是 `query_iwencai_stocks`（契约无关，且点名了竞争工具的参数）**。
> 
> **(2) 失败率（11 个 run 合计）**
> 
> | 组 | 题数 | 失败/机会 | 失败率 |
> |---|---:|---:|---:|
> | A：契约无关（金标 `query_iwencai_stocks`） | 6 | **27 / 66** | **40.9%** |
> | B：契约相关（金标 `search_iwencai`） | 6 | 0 / 66 | **0%** |
> | C：clean 无该契约（其余） | 42 | 6 / 462 | 1.3% |
> --- H002_B ---
> C146`（写 `args.out`）
> - **脚本非零退出 = 没跑**：`C152` `C153`（`evals/run.py` 缺参数 rc=2）⇒ 要真核必须**带参数跑一次评测**，本轮不做
> 
> **④ 唯一剩下的 UNBACKED：`C135`** —— 时间敏感量，正文已写测量日；今天同一条命令读 `133/131/114`
> （相对 2026-10-31 的 `129/127/110`，增长来自本项目自己新产的 arm）。已在 `source_cmd` 记下今天的读数与时刻。
> 
> ---
> 
> ===== H003 =====
> --- H003_A ---
> ## 2.42 v7 读数：**R 0→4/15**（可选参数真的补上了）但 **F 3→5/18** ⇒ §2.33(5) 冻结规则判**灰区**；零 GPU 诊断定位到**题面缺陷**（20:26 · GPU 已跑完 rc=0 · 诊断零 GPU）
> 
> > 入口逐字：`[v7chain 2026-10-19 20:23:41] END eval tag=v7 rc=0`
> > 判读件 `_v7_readout_20261019.py`（口径写在 `docs/...` §2.33(5)，**跑之前**）。
> --- H003_B ---
> ## §6.4 新增 Tier 1（比 E4 更便宜、也更灵敏的等价判据）
> 
> ⭐ 判「等价」不必等到评测读数：**同 seed、同一批起步行、跑 N=30 个优化步，逐步比 loss**。
> - **T1-a**：`|loss_A1 − loss_A0| / loss_A0 < 1e-3` 对**每一个** step 成立；
> - **T1-b**：差值**不随步数单调增长**（浮点非结合会产生噪声，⛔ 但不该有系统性漂移）；
> - **T1-c**：第 30 步的 **adapter 权重相对差** L2 < 1e-3。
> T1 全绿 ⇒ 两条路径在数值上等价，E4 只是复核；T1 任一红 ⇒ **A1 实现错了**，先修实现，⛔ 不拿 E4 替它。
> 
> ===== H004 =====
> --- H004_A ---
> - ⛔ **订正**：§2.245(8)② 的「在 v3 上，**240 条的有效分辨率 = 45 条 / 3 个映射**」⇒ **只对 seed 维度成立**（PLAIN4），⛔ 不能写成尺的属性；标题式写法「240 = 180 恒对…」必须带「**六份件上**」这个限定。
> - ✅ **不订正**：(a) 餐饮机制（base 回显 9/15 vs 训练件 0/15 → 逐字 `食品饮料`）；(b) **seed** 方差 100% 来自 玻璃+包装（PLAIN4 精确分解 sd 4.03→0.50→0）；(c) 簇级 p 三个数（`0.0352` / `4.0e-05` / `0.0094·0.0237`）—— 它们只用**配对的那两份文件**，与分组范围无关；(d)「极差 9 是**整簇**翻，⛔ 不是弥漫噪声」—— 在 **seed 维度**上仍然对。
> - ⚠ **新的读法**（⚠ 这条是**读法**，⛔ 不是新判决）：v3 对**不同臂/题面**是**有分辨力的**（16 簇全动），只是**每簇通常只动 1–2 题**；把它说成「只有 45 条有效」= 我按**种子维度**外推
> --- H004_B ---
> **不得**因此回头去改已冻结的 `PREREG-HOI.md`（⭐ 那是事后调参 ✗）✗ ⭐ ⇒ ⛔ **不得**在检验段跑长窗"⭐ 预演 ✗"（⭐ 看了就污染 ✗）✗ ⭐ ⇒ ⭐ 正解 ✗：⭐ 若要测长窗 ✗、⭐ **另立预注册** ✗（⭐ 与 `HMOM250` 同款处置 ✗）✗ ⭐ ⚠️ 且 ⭐ **本发现 ⛔ 不构成"⭐ OI 有边 ✗"** ✗ —— ⭐ OI 至今**零测试** ✗（⭐ 事前预注册、尚无数字 ✗）✓ |
> | 173 | ⭐ 瓶颈 ⛔ 不是「⭐ 还差哪个维度 ✗」—— ⭐ 是 ⭐ `N_eff` ⭐ 天花板 ✗（⭐ 加维度 ⛔ 不解决、⭐ 还会加重多重检验 ✗） ⭐ 一手算术（⭐ 全部出自本仓件 ✗ · ⭐ 我复算过 ✗）： ⭐ `t ⭐ ≈ ⭐ Sharpe_月 × √N_eff` ✗（⭐ `APPENDIX-W2HE` §140 ✗）✗ ⭐ ⭐ 实测 ✗：⭐ t ＝ **2.81** ✗ ｜ ⭐ Sharpe_月 ＝ **0.248** ✗ ⇒ ⭐ 反解 ⭐ `N_eff` ＝ **128.1** ✗ ⭐ ⭐ 门槛 ✗：⭐ `|t| ≥ 3.2` ✗ ⇒
> 
> ===== H005 =====
> --- H005_A ---
> ⭐ ⭐ ② ⭐ 上述"⭐ 看门狗走无仓分支退出 ✗"是**推断** ✗（⭐ journal ⛔ 无 `EXIT_NO_POS` 记录 ✗）✗ ⇒ ⭐ ⭐ 但 ⭐ 三件事实（⭐ 两笔 closeall 0 成交 ✗ · ⭐ 拒因持仓不足 ✗ · ⭐ 现无仓 ✗）**足以排除重复平仓** ✓ |
> | 231 | ⭐ 期货的"今天"＝【**交易日** ✗】（⭐ 含【前一日自然日夜盘】✗）⇒ ⭐ 按 `tag` 过滤会**整段漏掉夜盘往返** ✗ ⭐ 事实（⭐ 2026-10-16 20:2x 现跑 ✗ · ⭐ 全只读 ✗）： ⭐ ① ⭐ 交接件逐字写"⭐ 今日仅 **1 笔**平仓成交 ✗" ✗ ⇒ ⭐ 那是按 ⭐ `t10day` ⭐ 过滤的结果 ✗ ⭐ ② ⭐ 而平台 ⭐ `trades --date today` ⭐ 返回 **4 条** ✗（⭐ 2 开 ＋ ⭐ 2 平 ✗）✗： ⭐ ⭐ `10-15 22:25:22` 开 @13813 ⇒ ⭐ `22:59:59` 平 @13884 ✗（⭐ 该夜盘 tag ＝ ⭐ **`t8night`** ✗ · ⭐ journal 逐字可证
> --- H005_B ---
> **The faces that could judge capability admit nothing.** Across the eighteen frozen faces in this
> repository 10,636 items are not `tool_call` (extract 8,976; classify 1,258; format 402) and 1,953 are.
> The headline face tc1095 is 1,095 of 1,095 `tool_call`: it contains no knowledge, extraction or
> arithmetic item at all. Four faces carry a teacher reading — `mc4_exam_v3` 390 items, `v4` 384, `v5`
> 504, `abstain_v1` 120 — and the teacher's accuracy on them runs from 75.0% to 100.0%. Exactly one of
> t
> 
> ===== H006 =====
> --- H006_A ---
> gets
> opposite answers at the two precisions, which is why the second one cannot be used to certify the
> first. The precision question is the only number standing on three faces
> (quantization, hardware, deployment), and on deployment it is a precision reading, not a
> deployment one — which is why deployment still carries a gap in §4.6.
> --- H006_B ---
> /visible_trace)、防作弊/脏数据硬闸、训练器 D16/D08、timeout/队列规则、当前运行状态 |
> | v1.8 | 2026-12-17 23:5x | 用户要求再次更新框架+纠错+「变强且无退化」计划；一次思考→查资料→二次思考→问顾问→最终思考 | 见 §21：定义先行（变强/无退化为可检验操作定义，不写绝对/单调断言）；纠错 D20+（json_parse_ok 口径、NLL 跨语料、PE/PB 候选、队列空窗、WorkBuddy v2d/10条、i问财 58 未清洗）；D16/D17 前置闸；GPU/队列真实状态指针；模型迭代 pre-register/guardrail/stop_when |
> 
> ===== H007 =====
> --- H007_A ---
> 增 **③'''** ✗）✗： ⭐ ⭐ 判据 ✗：⭐ journal 出现 ⭐ `EXEC_ENTRY_FILLED` ✗ ⇒ ⭐ **真建过仓** ⇒ ⭐ 后续"⭐ 账户为平 ✗"**有实义** ✓ ⭐ ⭐ 三分支 ✗：⭐ 有入场成交 ⇒ ✅ 有实义 ✗ ｜ ⭐ 有 `EXEC_ABORT` ⇒ ⚠️ 会话自拒 ⇒ ⭐ 平凡 ✗ ｜ ⭐ ⭐ 无入场成交 ⇒ ⚠️ **平凡通过、⛔ 不作证据** ✗ ✓ ⭐ ⭐ 实测 ✗（⭐ `--force` ✗）✗：⭐ 现刻无入场成交 ✗ ⇒ ⭐ 打出 ⭐ ⭐ ⭐「⚠️ **无入场成交记录** ⇒ ⭐ 若会话本该建仓 ⇒ ⭐ 须查为何没成交 ⇒ ⭐ ⭐ '账户为平' **平凡通过、⛔ 不作证据**」✗ ⇒⭐⭐ ⭐ **判据生效** ✓ ⭐ ⚠️ 顺手修一处自身缺陷 ✗：⭐ 新段依赖 `TODAY_ISO` ✗、⭐ 而该件**只定义了 `TODAY`** ✗ ⇒ ⭐ ⭐ 补定义 ✗ ⇒ ⭐ 编译通过 ✓（⭐ 否则 14:58 一到就崩 ✗）✓ ⭐⭐ 规矩 ✗：⭐ 判"⭐ 某事已完成 ✗"（⭐ 已平 ／ ⭐ 已清 ／ ⭐ 已恢复 ✗）时 ✗ ⇒ ⭐ ⭐
> --- H007_B ---
> had landed) ⇒ the design is instantiated, the measurement is not | `[C100]` |
> | 8 | 上下文/记忆 context | working memory / interval length | `acc(ctx)` | **COLINEAR**: a `seq` entry exists but co-varies with five fields; **0 readings** (`[C07]`) | `[C07]` |
> | 9 | 量化/压缩 quantization | weight class | accuracy at fixed precision, same run | 7-arm ladder; same-artifact `M_bf16 167` vs `M_nf4 145` at N=203; ⚠ across-artifact pairs are **not** same-run evidence | `[C101]` |
> | 10 | 持续学习/抗遗忘 retention | det
> 
> ===== H008 =====
> --- H008_A ---
> （⭐ 照实 ✗）✗：⭐ 我用 `glob("logs/tmp/_fcup_w2he*")` **未给 `path`** ✗ ⇒ ⭐ 它按**会话工作目录 `D:\Documents\Downloads`** 解析 ✗、⛔ **不是仓库** ✗ ⇒ ⭐ 报"⭐ No files found ✗" ⇒⭐⭐ ⭐ 我据此**差点又写一个假缺口** ✗ ✓ ｜ ⭐ 规矩 ✗（⭐ 四条 ✗）✗： ⭐ ① ⭐ 判本线的"⭐ 缺口／未测 ✗"**之前** ✗ ⇒ ⭐ 必须读 ⭐ **`APPENDIX-W2HE` 的骨架** ✗（⭐ `^#{1,3} ` 一次列全 246 节 ✗）✗、⭐ 按节标题**定点读**那几节 ✗ ⭐ ② ⭐ ⛔ **不许用交接件／paste 的摘要当状态** ✗（⭐ 它们**必然**是过期快照 ✗ · ⭐ 与 #235／#239 合并 ✗）✗ ⭐ ③ ⭐ ⭐⭐ **`glob` 一律显式给 `path`＝仓库绝对路径** ✗ —— ⭐ 会话工作目录**不是**仓库 ✗ ⭐ ④ ⭐ "⭐ 文件不存在 ✗"型判断 ✗ ⇒ ⭐ 必须**两条独立路径**都确认 ✗（⭐ glob ＋
> --- H008_B ---
> The tie is also under-powered, and the paper says so here rather than only in §8. The `L0` arm has
> four runs on this corpus — 220, 213, 222, 216, mean 217.75, sd 4.03 — so a single-run difference
> carries a 95% half-width of `1.96 × sd × √2 = 11.2` items (`[C114]`). That is the
> *narrowest* member of the family: it is the normal approximation, which treats the sd as known,
> while these four runs give the sd three degrees of freedom, and `t₀.₉₇₅,₃ × sd × √2 = 18.1`. The
> paper therefore reports both
> 
> ===== H009 =====
> --- H009_A ---
> - 一次进程内循环：每轮 ≤ `--sweep-seconds`（默认 180；计划任务传 150），
>   从 `minute_coverage_daily.last_cursor` 续跑，轮间 pause
>   `--interround-seconds`（默认 5）。
> - 每轮向 stdout 打一行 JSON（`event=sweep`），结束时一行
>   `event=summary`；计划任务的 wrapper 把 stdout/stderr 追加到
>   `logs/agent_org/FinAgent_Org_MinuteCollect.log`。
> - **非交易日 / 09:25–11:35、12:55–15:05 之外 / 已过最后一个 `--until`**
>   ⇒ 直接退出 **0**，summary 里 `status=skipped` + `reason`
>   （`non_trading_day` / `outside_session` / `past_until`）。周末跑一次不是故障。
> - 宇宙库读不到 / 宇宙为空 ⇒ `status=error` + 退出码
> --- H009_B ---
> - **主判**：`ok = 最终答案对` ∧ `执行轨迹里每跳工具对`。
> - **分项**（只记不判）：`step_reach`（走到第几跳）、`arg_exact`（参数逐字相等）、
>   `tool_exact`、`answer_exact`、`turns`、`finish`、`truncation`。
> - **失败分类**（决定准入，见 §6）：`{1 选错工具, 2 参数值错, 3 没执行/没回喂, 4 壳/非解析, 5 答案错, 6 超预算}`。
>   ⭐ **分类必须由代码判**（读轨迹里的 tool/args 与金标逐跳比），⛔ 不许我事后手判。
> - **执行器**：`ToolRegistry.execute(name, args)`（仓里已有，`src/agent/tools/registry.py:58`
>   自带 `try/except` 与 JSON 化），⛔ 不另写执行层。
> - **协议 = 部署的协议（v0.2 新增，⛔ 不许自造）**：请求体必须与
>   `src/agent/llm_client.py:1032-1040` 同款 —— `{model, mes
> 
> ===== H010 =====
> --- H010_A ---
> | n_ok | 臂（末两段） | 分母 | 题集 sha | max_new | 结束时刻 | 文件 |
> |---:|---|---:|---|---:|---|---|
> | 293 | `（空）` | None | `<缺>` | None | None | `logs/tmp/_mc4/_cmp_v3exam_plain_20261020.json` |
> | 1 | `n1/s20261023` | 1 | `ea1a9e1b5373` | 4096 | 2026-10-26T13:23:33 | `logs/tmp/_mc4/_smoke_runs/s20261023_smoke3b_N1.json` |
> | 1 | `distill_v2_magnet_v2_arm_7b/s20261019` | 2 | `d1f6ef05a95b` | 4096 | 2026-10-26T19:05:42 | `logs/tmp/_mc4/_smoke_tc1095/s20261019_tc1095smoke_distill_v2_magnet_v2_arm_7b.json` |
> | 3
> --- H010_B ---
> ### ⑤ 三道闸（改完当场跑）
> 
> `check_claim_ids` **PASS**（EVIDENCE=85 · CLAIMS=160 · 逐字相同=85）·
> `check_citations` `rows=160 ids=160 duplicates=0` / `tags_distinct=160 dangling=0 cited=160 uncited=0` ·
> `section_status` `CSV 行=160 · verified=true 142 · 未被引用=0` · `_pointer_resync --check` 21 个指针锚文本全唯一。
> 
> ===== H011 =====
> --- H011_A ---
> | 边界 | 事实 | 后果 |
> |---|---|---|
> | **回测窗口** | `daily_basic_monthly` 只有 2018-01 起；红利选股依赖它（dv_ratio/total_mv） | 完整窗口 = **2018-02 ~ 2026-08（~8.5 年）**，非 10 年。2016 qfq 价格有、但股息/市值无 |
> | **打新不能逐只回测** | `new_share` 是 tushare 实时拉取（未来日历），无历史表；中签是随机事件 | 打新**按期望年化建模**（见 §3.3），非逐只模拟 |
> | **红利低波 = 防御 β** | 已证伪（Sharpe 0.62 vs 0.48，无 α） | 组合的「超额」主要来自打新/逆回购/恐慌三块**结构性红利**，不是选股 α |
> | **打新收益 regime 依赖** | 2020-21 每万市值 ~17%/年（历史极限），注册制收紧后趋降 | 用**近三年实际**做基准 + 乘数敏感度（0×/0.5×/1×/1.5×），弃用 17% 这种尾部幻觉上界（见 §3.3） |
> | **印花税时变** |
> --- H011_B ---
> net_v2_arm_7b/s20261019` | `magnet_corpus_v2` | 1212 | 227 | 20261019 | 3/16 | 2026-10-17T02:55:09 | `mc4_qlora_train.py:224-241）` |
> | 92 | `distill_v2_magnet_v3_arm_7b/s20261015` | `magnet_corpus_v3` | 1125 | 210 | 20261015 | 3/16 | 2026-10-17T14:56:22 | `mc4_qlora_train.py:224-241）` |
> | 93 | `_arms_7b/arms_L0/s20261015` | `arms_L0` | 1212 | 227 | 20261015 | 3/16 | 2026-10-17T20:51:47 | `mc4_qlora_train.py:224-241）` |
> | 94 | `_arms_7b/arms_L16/s20261015` | `arms_L16` | 1212 | 227 | 20261015 | 3
> 
> ===== H012 =====
> --- H012_A ---
> FACES (15；三值→`recomputed`=有证据 / `reprinted`=部分 / `no`=缺)
> | 面 | 状态 | 缺什么 |
> |---|---|---|
> | 设计 | 有证据 | — |
> | 蒸馏 | 有证据 | —（今日由 reprinted 转正；selftest 喂损坏训练器 ⇒ RED） |
> | 结构 | 部分 | `classify_context` 的 AST 逐字段 diff 未接到本面账行 |
> | 语料/数据构建 | 有证据 | `load_corpus` 里一个不按 id 合并的加载分支（没做） |
> | 对齐/RLHF | 有证据 | 偏好数据 + β/KL 训练分支（没做） |
> | 推理/解码 | 有证据 | ⚠ 两个判决件一红一绿（`rc=2 RED` vs `rc=0 OK`），不是缺对象 |
> | 评测/课程 | 有证据 | 13 个 `_ruler_runs/s{seed}_ruler1_arms_L{L}.json`（没做） |
> | 上下文/记忆 | 部分 | `--seq` 旗标；闸分母 19 vs 树里 129（做了没接） |
> |
> --- H012_B ---
> ## §15 步 9 / 闭行审计：**不可闭**（硬门未满足：Q3d = `not_computable`）（2026-10-04）
> 
> > 顾问 Q4 第 9 步。**只读审计**，⛔ 不改原脚本、⛔ 不重跑主口径、⛔ 不改判决、⛔ 不接任何钩子/测试。
> > ⚠ **关格归用户** —— 本节只出**判决与依据**，⛔ 不动账本任何一格。
> > 本节数字 = **2026-10-04 现场跑** `scripts/pead_check_closure.py`（rc=0）所得。
> 
> ===== H013 =====
> --- H013_A ---
> ### 4.3 防幻觉
> SignalAgent 输出 `expression`（如 `0.22*carry+0.24*rev1+...`）与 `weights`；解析器只允许因子名/数字/`+`/`*`，拒绝未知因子、负权重、权重和≤0、表达式-权重不一致；ReviewAgent 确定性检查冗余相关>0.9、单因子权重>0.6、因子数<3、训练IC正比例<0.4；数值由回测/风险引擎执行，LLM 不参与闸门判定。
> --- H013_B ---
> ### 15.10 ⭐ 死锁说明（**交用户**）—— 硬门 vs「世界性的缺料」
> 
> ⚠ 这条硬门是**顾问计划自己写的**（⛔ 不是用户裁的）。它的形状是：
> 
> > 「Q3d 输出 `not_computable` ⇒ **不许闭行**」
> 
> 而本轮测得：`not_computable` 的成因是**世界本身的性质**（测过的免费上游都不带时分），
> **⛔ 不是「我们没去取」**。⇒ 二者合起来意味着：**只要这条硬门不动、且免费面上确实没有时分，
> 这条审计就【结构上永远关不掉】**。
> 
> ===== H014 =====
> --- H014_A ---
> ## 构建 bundle
> 
> ```bash
> py -3.11 -m scripts.build_research_catalog
> py -3.11 -m scripts.beta_snapshot
> py -3.11 -m scripts.build_static_site
> py -3.11 -m scripts.build_docker_bundle
> ```
> 
> 输出 `dist/ms_docker/`：
> 
> ```text
> Dockerfile
> ms_deploy.json
> README.md
> .dockerignore
> app/
>   scripts/beta_gateway.py
>   src/research/public_api.py
>   panel/*.json
> ```
> 
> `ms_deploy.json`：
> --- H014_B ---
> ## 6. 2026-12-16 00:5x 框架 v1.5 纠错（计划已批准）
> - 顾问（DeepSeek research）+ 文献（ACL2025 Capture the Key 4.7% key steps；ACL2026 CoT compression；CoTCD；FinNLP2026/NBER w35247/FinCutBench PIT；ReasonFlux-PRM）复核：当前 D1 70 样本=5 条 memo 字段块=**D1-schema smoke**，不是 step级 CoT；有效独立组 n=5；DeepSeek 12 CoT 未入管线；split 未知日期默认 train 为 P0 泄漏；WorkBuddy 同窗口 18 题 context_dirty。
> - 已改 `docs/mc4-distill-training-framework-20261215.md` → v1.5（D1-schema/D1-CoT 分离、删除 short rationale≤256、WorkBuddy context_dirty、PIT available_at/复权/PE-PB
> 
> ===== H015 =====
> --- H015_A ---
> 规格 + 无对应/贡献/缺口 + 追加 |
> | `docs/research-marathon-llm-lifecycle-20261102.md` | 2026-11-02 | `b2b9b7abcfd315ecba327935c0233c8e2c346ceefbc102209527da51a283f615` | 形式化/否定结论审计/实验程序/三把尺 |
> | `docs/research/marathon-20261103/MARA-MARATHON-TO-ALGORITHM-20261105.md` | 2026-11-05 | `2c1367bc54c261faa131f8f9c72741472ea827e6293d82f6e9df711c70ffec91` | 数学转换手册 + 负迁移清单 + 顾问轮 |
> | `docs/research/marathon-20261103/` 其余 | 2026-11-03..05 | 305 份 md（含手稿/日志） | 需按标题与日期筛选，不能整目录当结论 |
> --- H015_B ---
> relabel a finished shadow sync). The summary then carries
>   `"live": true, "executed": true` (with `--notify`, the alert carries
>   `live`); a day the calendar skips reports `"live": true, "executed": false`.
>   `clean` is computed exactly as in shadow and no new event type is written.
>   Without `--live` the sidecar never reads the window: shadow output is
>   byte-identical whether a window is armed, expired or absent.
> * `--confirm-live` without `--live` is ignored with a warning on stderr; the
> 
> ===== H016 =====
> --- H016_A ---
> 的副作用**。
> 
> ⇒ **顾问第四轮 Q2 的前提「tc32/33/34 = 题面缺口 ⇒ 修好本地就过」，
> 对【云端】成立（三条全修、零损坏），对【本地】被证伪（三条仍红，且新弄坏 11 条）。**
> 
> **第五轮裁定**（全文 `docs/audit-20261008/deepseek-mc2-mc4-20261008.md`）：
> - **Q1 = (a) 回滚甲** —— v2 作废主判，`tools_hint()` 回 v1，**乙按 v1 基线跑**。本地基线 = **164**，云端 = **192**。
> - **Q2 = (a)** MC-2 **只改闸①**；BH(q=0.10) 明确记为**未做/零对象**；⛔ 不自建 sweep。
> - **Q3 = (c)** MC-1 落 `factor_library.FACTORS[*]` **代码**，⛔ 不动 DB/schema。
> --- H016_B ---
> 04 | `<缺>` | 256 | 2026-10-17T03:28:50 | `logs/tmp/_mc4/_negctl_alias_read3/_ruler_runs/s20261017_ruler2_distill_v2_magnet_v2_arm_7b.json` |
> | 290 | `distill_v2_magnet_v2_arm_7b/s20261017` | 304 | `<缺>` | 256 | 2026-10-17T03:28:50 | `logs/tmp/_mc4/_negctl_alias_read2/_ruler_runs/s20261017_ruler2_distill_v2_magnet_v2_arm_7b.json` |
> | 290 | `distill_v2_magnet_v2_arm_7b/s20261017` | 304 | `<缺>` | 256 | 2026-10-17T03:28:50 | `logs/tmp/_mc4/_negctl_alias_read/_ruler_runs/s20261017_ruler2_distill_v2_m
> 
> ===== H017 =====
> --- H017_A ---
> er-20261215.md` 同步。
> - **Split v2**：新增 `scripts/_mc4_split_manifest_v2.py`（--selftest PASS：unknown→quarantine、iw_fast→quarantine、wb context_dirty→quarantine、explicit blind→blind、坏样本跨 split 必红）；生成 `_v2_split_manifest_v2.json`（sha e9d6cb4644c0bf6d）：n=118；train 15/10组、dev 3/2组、blind 42/8组、quarantine 58（iw_fast 40 + workbuddy 18）；`bad_groups=[] bad_prompt_sha=[] assert_ok=true`。
> - **D1 builder v2.2**：`scripts/_mc4_build_d1_v2.py` 默认读 split v2，未知 id→skipped_unassigned（⛔默认 train），context_dirty/iw fast
> --- H017_B ---
> _v2_magnet_v3_arm_7b\s20261015` |
> | `logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261015_cf7_distill_v2_magnet_arm_7b.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_magnet_arm_7b\s20261015` |
> | `logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261015_cf7_distill_v2_magnet_v2_arm_7b.json` | `C:/Users/<USER>\finagent\logs\tmp\_mc4\distill_v2_magnet_v2_arm_7b\s20261015` |
> | `logs/tmp/_mc4/_fixt_full_l1_20261020/_ruler_runs/s20261015_cf7_distill_v2_magnet_v3_arm_7b.json` | `C:\Us
> 
> ===== H018 =====
> --- H018_A ---
> | 分支 | 喂的坏输入 | 结果 |
> |---|---|---|
> | `SKIPPED` | `ARTIFACTS` 指向 `scripts/definitely_absent_20261030.py` | 打印 `rc=SKIPPED (file not on disk)`，`SUMMARY … SKIPPED 1`，**rc=2** |
> | `UNDECIDABLE` | 真实产物（`four_arm_verdict.py` 缺 13 件） | 打印 `[UNDECIDABLE]` + 它自己的 `判不了` 行，**计入 2** |
> | `RED` | 真实产物（`mc4_decode_guard.py`） | 打印 `[RED]` + `⛔ FAIL …`，**rc 不进 SUMMARY 的 OK** |
> | 关键字失效 | `key` 改成 `NO_SUCH_MARKER_20261030` | 打印 `(no line matched …; last line: …)`，`key-miss 1`，**rc=2** |
> | 面名不存在 | `--face 不存在的面` | `
> --- H018_B ---
> ## 五日影子核验器（scorecard，P4）
> 
> O3 的 stop_when 是「五个交易日 × 每天五个 sync 全部 `clean`」。本核验器是
> **只读**的合成视图：把 sidecar 日志（`logs/agent_org/FinAgent_Org_<Task>.log`）
> 与控制库（`org_agenda`、`agent_events`、死信表）合成为每个 `(date, sync)` 一行，
> 再给出每日判决与 `clean_days=N/M`。
> 
> ```bash
> "$PY311" -X utf8 scripts/agent_org_shadow_report.py \
>   [--control-db PATH] [--log-dir PATH] [--days 5] [--end-date YYYY-MM-DD] [--json]
> ```
> 
> ===== H019 =====
> --- H019_A ---
> ### 12.3 试点（`evals/_pilot_v6_types.py` · 72 条）
> 
> | 子轴 | n | 测什么 | 为什么选它 |
> |---|---|---|---|
> | `T_classify_session` | 36 | 交易时段规则改成**单标签**三选一 | v5 里 classify = **0 条**，纯题型差异 |
> | `T_toolcall_must_call` | 12 | 从 13 个真实工具里选对 + 必填参数 | 工具表由 `run.tools_hint()` 现取 |
> | `T_toolcall_no_tool` | 24 | **该不该调工具**（含 12 条「听起来要数据、工具表里根本没有」） | v4 的 48 条全是「调哪个 + 参数契约陷阱」，**这一半从没测过** |
> --- H019_B ---
> | 冻结面最高准入构念 | **5/8**（`mc4_exam_v4`） | 同上 ④ |
> | 全仓唯一 ≥6 | `probe_v4c` **7/8** | 同上；而它是 10-23 审计逐条判死的那一把（§33.3） |
> | 现有「链式」面 | **只有闭卷复利** `D1_chain`（59/60） | `logs/tmp/_mc4/probe_v4d/tasks.jsonl`；`gold_tool=None` ⇒ **不是工具链** |
> 
> ===== H020 =====
> --- H020_A ---
> 大 1023 / 各不相同**
> （§8.4 用 2062 行实测）⇒ 大块池里躺着**几百种**互不相邻的尺寸。
> 这正是 `roundup_power2_divisions` 被设计出来要解决的形态。
> 
> - 写法：`PYTORCH_CUDA_ALLOC_CONF=roundup_power2_divisions:4,max_split_size_mb:128`
> - ⚠ 前置：**只在 `backend:native`（默认）下生效**，`cudaMallocAsync` 下被忽略 ⇒ 起跑日志须确认没有换 backend。
> - ⚠ 代价：取整**浪费显存**（最多 1/2^N 的过冲）⇒ 峰值会**略升**。N=4 时过冲 ≤6.25%，在 8 GB 上可接受；先试 **4**，不要一上来给 16。
> --- H020_B ---
> ## 2. 方法/机理/解剖/马拉松（深层证据候选）
> | 文件/组 | 日期 | sha256/规模 | 角色/备注 |
> |---|---|---|---|
> | `docs/anatomy-full-dimension-matrix-20261130.md` | 2026-11-30 | `13570fe91404d3ea0ec20860531ee3a26e37a5d9ec1aa99b75c30bedf2ad19f6` | 15 组 70 格覆盖清单；**自述不替代 36 格判决** |
> | `docs/anatomy-verdict-20261211.md` | 2026-12-11 | `d130dcc2c5a3e04fa2395c3b8658938b691916c2a4f5c9d7cf246ee7789d9c48` | 36/70 格计数与逐轴表；含 v4 撤回订正 |
> | `docs/anatomy-verdict-20261212.md` | 2026-12-12 | `5194e7a2c4afe6f0b6df6552083ab9d2d73d0b504735895504b23
> 
> ===== H021 =====
> --- H021_A ---
> ### 验证
> 
> ```powershell
> python -m pytest tests/test_pretrade.py tests/test_org_daily_sidecar.py `
>   tests/test_org_handlers.py tests/test_org_live_switch.py `
>   tests/test_end_to_end_shadow_day.py -q
> ```
> --- H021_B ---
> `conclusion(买入/不买入/无合格标的)` 或选股 `picks[]` 排序 + weights/prior/dims + data_quality + cot；**无 alpha 下成功标准 = 流程合规/可解释/排序质量/可复现/校准，不是收益** | 契约写进 freeze + 评测逐字段校验 |
> | 变强 | 预注册主指标在盲测（新日期+新股+改写题面）显著优于 base/v9（95% CI 排除 0） | 主指标 + CI + 配对检验 + 多重校正 |
> | 不退化 | 预注册非劣界 δ：回归指标 95% CI 下界 > −δ；δ 由功效分析/MDE 预先算出（⛔ 拍脑袋 2–3pp） | TOST/配对 bootstrap |
> | 超越老师 | 多指标非劣 + 至少一项显著优；无 alpha 不主张收益超越 | 三轴：行为门/规则金标/探索性 alpha |
> | 无 alpha | 现有仪器下**未检出**显著超额（CI 含 0）≠ 证明无能力 | 只写「未检出」 |
> | 模板坍缩 | 输出多样性/反事实敏感性下降、跨题复制率升高 | 熵、结构同构率、disti
> 
> ===== H022 =====
> --- H022_A ---
> ## 研究公测（只读、纸面）
> 
> 本机可用 Python 3.11（默认的 3.14 缺 `pytest/pandas/typer`）：
> 
> ```bash
> py -3.11 -m scripts.build_research_catalog
> py -3.11 -m scripts.beta_setup --label local --api-key-label local-read
> py -3.11 -m src.research.panel_server --host 127.0.0.1 --port 8899
> py -3.11 -m scripts.beta_gateway --host 127.0.0.1 --port 8900
> ```
> --- H022_B ---
> 的停手判据（「若第 2 步仍 >300 s 就先停下来报告」）
>   由我 `taskkill //PID 30532 //F` 停掉。⚠ 包装器报的 `exit code 0` **不是训练成功**。
> 
> **1. 先量「哪一段」（准则 01）—— 长度不是主因**
> 
> | 语料 | 行数 | 总长均值（7B tokenizer） | 监督 token 均值 | `peak_res` | **s/iter** |
> |---|---|---|---|---|---|
> | `arms_L0` | 1212 | 353 | 21 | 9746 MiB | **4.60** |
> | `arms_L0_rat` | 1212 | 642 | 143 | 11300 MiB | **50.66** |
> | ⭐ **受控对照**：`arms_L0` 的**题面**补长到 rat 逐行总长（监督段仍是裸 JSON） | 1212 | 642 | 21 | **11300 MiB** | **51.09** |
> 
> ===== H023 =====
> --- H023_A ---
> ## 2. 现有各面「实际量了什么」审计
> 
> | 面 | 声称 | 实际 | 判决 |
> |---|---|---|---|
> | `mc4_select_table_v1` | 选股 | 按单列排序输出前 10（DeepSeek 49/50、Hy4 6/6 满分） | ⛔ **仪器**：这是代码该做的事；老师满分 ⇒ 无头寸 |
> | `mc4_strategy_v1` | 策略判断 | 关键词覆盖（4 要素命中 ≥3 + 200 字） | ◐ 可被术语罗列刷分；需人读或 LLM-judge 校准 |
> | `mc4_announce_v1` | 公告阅读 | 同文事实覆盖 + 编造/复述 | ◐ 公平但窄 |
> | `mc4_event_dir_v1` | 预测 | 次日超额方向 | ◐ 客观但噪声；老师 13–21% 低于随机 |
> | flow | 分析 | 本地表检索 | ✅ 检索仪器 |
> | compute | 推理 | 算术执行 | ✅ 仪器 |
> --- H023_B ---
> | 已完 | 本节 section 字段下 0 行（引用的 id 记在别的 section 下） |
> | Appendix: reproduction | 3373 | 1 | 0 | 已完 | 本节 section 字段下 0 行（引用的 id 记在别的 section 下） |
> | Appendix B: ledger rows not asserted in the body | 5613 | 0 | 0 | 在写 | 正文 5613 字但文内 0 条 [Cnn]：数字没有落到证据行 |
> 
> ===== H024 =====
> --- H024_A ---
> 17.md`。
> - GPU 状态（00:36）：`v3_cot_pilot_train_rawv1_resume40` 于 00:35:34 DONE（最终日志 opt_step 46/45 lr=0，符合 D16 记录；`TRAIN_MANIFEST.json` 已落盘）；队列已自动启动 `v3_cot_dev_eval_pilot_rerun`（00:36:04）。
> --- H024_B ---
> 裁决+κ；LLM-judge 仅辅助（盲化/校准/交叉）；<15pp 作等效/非劣检验（CI）。
>   9. **DeepSeek 角色**：阶段一 CoT/流程/证据接地老师（PIT 包+审计+轴二），不用于结果/alpha 标签；「非 PIT」=参数记忆不可控（R16），非「不入训」；6→5 条训练记录用途见 `docs/mc4-teacher-roles-20261215.md`。
>   10. **两轨**：一条训练轨 + 一条独立评估/门控轨（同时间切分/hash，blind 不反馈训练，行为门只验收），交叉表见 `docs/mc4-teacher-roles-20261215.md`。
>   11. W0 recon 不再写「0 额度」；专家名以 UI 实见为准（`docs/mc4-workbuddy-teacher-20261215.md`）。
>   12. 财务日期措辞订正：先按 pubDate≤t 过滤再取 statDate 最新（禁把 statDate 当可得日）。
> 
> ===== H025 =====
> --- H025_A ---
> ### 2026-12-16 20:5x PIT-ledger 校准/盲测/多horizon候选池
> - 发现并修复（E0）：首版 PIT 校准/多horizon池把 ETF/基金代码（159795/159681/161728/512330等）当股票；已在 SQL 过滤 `market IN ('SH','SZ')` + `total_shares>0` + 名称排除ETF/基金/LOF 后重生成；当前三包 stock 代码均为A股前缀。
> - 新 PIT 校准包 `_calib30_pit_*`：30题5层×6；与旧135盲测 pair/stock/date/prompt_sha 全0重叠；30唯一 ledger hash；prompts_sha256 `7dfa1d2b...`；状态 DRAFT_PIT_LEDGER_PROMPTS_OUTPUTS_PENDING。
> - 新 PIT 盲测草案 `_v3_blind_prompts_ob_pit.jsonl`+manifest：135题5层×27，沿用旧题集身份但用 pit_ledger 重建 prompt；与PIT校准包 pair/st
> --- H025_B ---
> ## 主要指标
> 
> - `completion_rate`：`valid=True`（零违反）/任务数；所有臂同一定义。
> - `accepted_rate`：臂自身闸门接受/任务数（无约束臂可高于 completion）。
> - `accepted_invalid_rate`：被接受但零违反不成立的任务比例。
> - `violation_events_per_task`：violation 实例/任务（不是“违规任务比例”）。
> - `iterations_*`：均值/中位/触顶率。
> - `calls_per_task`、tokens、latency：系统成本。
> - 辅助：有效订单率、弃权率；收益类不作主指标。
> 
> ===== H026 =====
> --- H026_A ---
> 次调用，去掉闸门 |
> | no_feedback | staged | 是 | 否 | 两次调用 + 闸门，不重试 |
> | flat | flat | 是 | 否 | 四角色压平为一次调用，无层次 |
> 
> `single_agent` 与 `flat` 都是一次调用，差异只在角色框架（单 Agent 自检 vs 四角色平铺），因此这一对只隔离“角色分解”，不隔离调用图；论文在 5.7 明确这一点。所有臂都用同一个确定性校验器；`校验闸=否` 的臂仍记录 violation，`valid` 统一按“零违反”计算。
> --- H026_B ---
> ### 1.5 我的初步落点（⚠ 待步骤②③推翻或加固）
> 
> 1. **先训的是【工具契约层】**（顾问此前的方向）：让本地小模型稳定产出
>    **schema 合规的 JSON / 固定形状的候选代码**，⛔ 不训「判断力」。
>    理由：契约层是**可自动判对错**的（有 `llm_client` 里既有的 schema 校验器），
>    ⇒ 评价不需要人、不引入新的主观闸。
> 2. **语料 = 老师在同一批 prompt 上的回答**（§1.3）。
> 3. **评价 = 冻结集（⛔ 训前拍下、训时不看）+ 配对显著性**（McNemar），
>    ⚠ 且**必须与「同一个老师」比**，⛔ 不与「什么都不做」比（那会白送一个 +）。
> 4. **消费者先接线、后训练**：先在 `factor_generator` 的提议步接一条**可开关**的本地后端，
>    ⭐ 这样「训好了没有」是一个**可复跑**的比较（本地 vs 云端，同一批 prompt，配对）。

---

## 顾问答复

- 部分源文含星号、错位标记与截断，引用只截取连续可辨片段。
- 多数组对主题不相关，采用并列双问，每问各由一侧事实支撑。
- 已控制引用长度，未把残缺句或源外推断补入答案。

```json
[
  {
    "pid": "H001",
    "usable": true,
    "query": "回测引擎处理非有限数值时新增了哪些防护与逐日校验，烟测中的 NaN 跳过计数是多少？另外，get_related_stocks.limit 和 get_recent_news.limit 在 v1 上是否有可判题，目前核验进展如何？",
    "answer": "新增 np.isfinite 守卫、NaN 跳过计数和 NAV 非有限逐日断言，以便即时定位崩溃点；烟测通过，NaN 跳过为 0 次。后两个接口在 v1 上是否有可判题被列为未核，尚未逐条确认。",
    "quotes": {
      "A": "已加 `np.isfinite` 守卫 + NaN 跳过计数 + NAV 非有限逐日断言（崩溃点即时定位）。烟测通过，`[NaN跳过] 0 次`。",
      "B": "**未核**：`get_related_stocks.limit`（9/38）与 `get_recent_news.limit`（10/17）在 v1 上**有没有可判的题**"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H002",
    "usable": true,
    "query": "在 iwencai 工具契约评测里，金标为 query_iwencai_stocks 的契约无关组与金标为 search_iwencai 的契约相关组，各自的失败/机会数和失败率是多少？另外，唯一剩下的 UNBACKED 项是哪一项，今天同一条命令读出哪三个数？",
    "answer": "契约无关组为 27/66，失败率 40.9%；契约相关组为 0/66，失败率 0%。唯一剩下的 UNBACKED 项是 C135；今天同一条命令读出 133/131/114。",
    "quotes": {
      "A": "| A：契约无关（金标 `query_iwencai_stocks`） | 6 | **27 / 66** | **40.9%** |\n| B：契约相关（金标 `search_iwencai`） | 6 | 0 / 66 | **0%** |",
      "B": "**④ 唯一剩下的 UNBACKED：`C135`** —— 时间敏感量，正文已写测量日；今天同一条命令读 `133/131/114`"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H003",
    "usable": true,
    "query": "v7 评测中 R 与 F 的读数变化使其按冻结规则落入什么区间，零 GPU 诊断指向哪类问题？在判断两条实现路径数值等价时，逐步 loss 相对差的判定阈值是多少，并要求对所有哪些步成立？",
    "answer": "R 从 0 变为 4/15，F 从 3 变为 5/18，按冻结规则落入灰区；零 GPU 诊断定位到题面缺陷。等价判据要求逐步 loss 的相对差小于 1e-3，且对每一个 step 都成立。",
    "quotes": {
      "A": "**R 0→4/15**（可选参数真的补上了）但 **F 3→5/18** ⇒ §2.33(5) 冻结规则判**灰区**；零 GPU 诊断定位到**题面缺陷**",
      "B": "**T1-a**：`|loss_A1 − loss_A0| / loss_A0 < 1e-3` 对**每一个** step 成立；"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H004",
    "usable": true,
    "query": "对 v3 的‘240 条有效分辨率=45 条/3 个映射’这一表述做订正时，它只在哪个维度成立，必须补上什么范围限定？另外，根据实测 t 和月 Sharpe 反解出的 N_eff 是多少，对应的 |t| 门槛又是什么？",
    "answer": "该表述只对 seed 维度成立（PLAIN4），不能写成尺的属性，并必须补充“六份件上”的限定。实测 t 为 2.81、月 Sharpe 为 0.248，反解得 N_eff 为 128.1；门槛是 |t| ≥ 3.2。",
    "quotes": {
      "A": "**只对 seed 维度成立**（PLAIN4），⛔ 不能写成尺的属性；标题式写法「240 = 180 恒对…」必须带「**六份件上**」这个限定。",
      "B": "实测 ✗：⭐ t ＝ **2.81** ✗ ｜ ⭐ Sharpe_月 ＝ **0.248** ✗ ⇒ ⭐ 反解 ⭐ `N_eff` ＝ **128.1** ✗ ⭐ ⭐ 门槛 ✗：⭐ `|t| ≥ 3.2` ✗ ⇒"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H005",
    "usable": true,
    "query": "某次期货只读核对中，平台按当日日期查询成交会返回多少条，其中开仓和平仓各多少条？在十八个冻结评测面中，不属于 tool_call 的条目总数以及提取、分类、格式三类各有多少，另有 tool_call 条目多少？",
    "answer": "平台按当日日期查询返回 4 条，其中 2 条开仓、2 条平仓。十八个冻结面中不属于 tool_call 的共 10,636 条，其中提取 8,976、分类 1,258、格式 402；另有 tool_call 条目 1,953 条。",
    "quotes": {
      "A": "平台 ⭐ `trades --date today` ⭐ 返回 **4 条** ✗（⭐ 2 开 ＋ ⭐ 2 平 ✗）",
      "B": "10,636 items are not `tool_call` (extract 8,976; classify 1,258; format 402) and 1,953 are."
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H006",
    "usable": true,
    "query": "唯一同时落在量化、硬件和部署三个面上的问题是什么，为什么部署面仍被认为存在缺口？框架 v1.8 更新中为何强调定义先行，变强与无退化要采用什么形式而不写哪类断言？",
    "answer": "唯一同时落在三个面上的问题是精度问题；部署面上给出的是精度读数而非部署读数，所以部署面仍有缺口。框架 v1.8 强调先把变强与无退化写成可检验的操作定义，不写绝对或单调断言。",
    "quotes": {
      "A": "it is a precision reading, not a\ndeployment one — which is why deployment still carries a gap in §4.6.",
      "B": "定义先行（变强/无退化为可检验操作定义，不写绝对/单调断言）"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H007",
    "usable": true,
    "query": "若日志里没有入场成交记录，再判断账户为平时会得到什么结论，能否作为证据？在量化/压缩比较中，同一产物上的 bf16 与 nf4 读数分别是多少、N 为多少，跨产物配对为何不能当作同轮证据？",
    "answer": "没有入场成交时，“账户为平”属于平凡通过，不能作为证据。同一产物上 M_bf16 为 167、M_nf4 为 145，N=203；跨产物配对不是同一轮运行证据。",
    "quotes": {
      "A": "无入场成交 ⇒ ⚠️ **平凡通过、⛔ 不作证据**",
      "B": "same-artifact `M_bf16 167` vs `M_nf4 145` at N=203; ⚠ across-artifact pairs are **not** same-run evidence"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H008",
    "usable": true,
    "query": "执行 glob 查找仓库日志时，path 参数应怎样传入，为什么依赖会话工作目录会不可靠？L0 臂在这批语料上的四次结果、均值与标准差各是多少？",
    "answer": "glob 应显式传入仓库绝对路径作为 path；会话工作目录不是仓库，会使查找结果失真。L0 臂四次结果为 220、213、222、216，均值 217.75，标准差 4.03。",
    "quotes": {
      "A": "**`glob` 一律显式给 `path`＝仓库绝对路径** ✗ —— ⭐ 会话工作目录**不是**仓库 ✗",
      "B": "four runs on this corpus — 220, 213, 222, 216, mean 217.75, sd 4.03"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H009",
    "usable": true,
    "query": "分钟采集器在非交易日、交易时段之外或已过最后一个截止时间时，退出码和摘要状态是什么？评测主判 ok 必须同时满足哪两项条件？",
    "answer": "采集器会直接以退出码 0 结束，摘要中 status=skipped，并带有 non_trading_day、outside_session 或 past_until 等 reason。评测主判 ok 要求最终答案正确，且执行轨迹里每一跳工具都正确。",
    "quotes": {
      "A": "**非交易日 / 09:25–11:35、12:55–15:05 之外 / 已过最后一个 `--until`**\n  ⇒ 直接退出 **0**，summary 里 `status=skipped` + `reason`",
      "B": "**主判**：`ok = 最终答案对` ∧ `执行轨迹里每跳工具对`。"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H010",
    "usable": true,
    "query": "一份对比表中 n_ok 为 293 的那一行，臂名、分母、题集 sha、max_new、结束时刻和文件分别是什么？检查引用时 rows、ids、duplicates、tags_distinct、dangling、cited、uncited 各为多少？",
    "answer": "该行臂名为（空），分母 None，题集 sha 为 <缺>，max_new 和结束时刻均为 None，文件为 logs/tmp/_mc4/_cmp_v3exam_plain_20261020.json。引用检查为 rows=160、ids=160、duplicates=0、tags_distinct=160、dangling=0、cited=160、uncited=0。",
    "quotes": {
      "A": "| 293 | `（空）` | None | `<缺>` | None | None | `logs/tmp/_mc4/_cmp_v3exam_plain_20261020.json` |",
      "B": "`check_citations` `rows=160 ids=160 duplicates=0` / `tags_distinct=160 dangling=0 cited=160 uncited=0`"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H011",
    "usable": true,
    "query": "回测窗口因哪张月度基础表最早只有 2018-01 数据而实际覆盖哪段、约多少年？在训练臂清单中，distill_v2_magnet_v3_arm_7b/s20261015 这一行记录的语料、规模、另一计数、日期和比例各是什么？",
    "answer": "因为 daily_basic_monthly 只有 2018-01 起的数据，完整回测窗口为 2018-02 至 2026-08，约 8.5 年。该臂记录使用 magnet_corpus_v3，随后为 1125、210、20261015 和 3/16。",
    "quotes": {
      "A": "`daily_basic_monthly` 只有 2018-01 起；红利选股依赖它（dv_ratio/total_mv） | 完整窗口 = **2018-02 ~ 2026-08（~8.5 年）**，非 10 年。",
      "B": "`distill_v2_magnet_v3_arm_7b/s20261015` | `magnet_corpus_v3` | 1125 | 210 | 20261015 | 3/16"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H012",
    "usable": true,
    "query": "结构面为何只判为部分完成，具体哪项 AST 检查尚未接到该面账行？唯一一次只读闭行审计的日期、未满足的硬门状态和结论分别是什么？",
    "answer": "结构面被判部分完成，是因为 classify_context 的 AST 逐字段 diff 尚未接到该面账行。闭行审计日期为 2026-10-04，硬门 Q3d 为 not_computable，结论是不可闭。",
    "quotes": {
      "A": "| 结构 | 部分 | `classify_context` 的 AST 逐字段 diff 未接到本面账行 |",
      "B": "## §15 步 9 / 闭行审计：**不可闭**（硬门未满足：Q3d = `not_computable`）（2026-10-04）"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H013",
    "usable": true,
    "query": "表达式解析器允许哪些字符，并会拒绝哪些异常情况？测得 Q3d 的 not_computable 成因是什么，为什么不能归因于没有去取数据？",
    "answer": "解析器只允许因子名、数字、加号和乘号，拒绝未知因子、负权重、权重和≤0以及表达式与权重不一致。not_computable 的成因是世界本身的性质——测过的免费上游不带时分，并非没有抓取。",
    "quotes": {
      "A": "解析器只允许因子名/数字/`+`/`*`，拒绝未知因子、负权重、权重和≤0、表达式-权重不一致",
      "B": "本轮测得：`not_computable` 的成因是**世界本身的性质**（测过的免费上游都不带时分），\n**⛔ 不是「我们没去取」**。"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H014",
    "usable": true,
    "query": "构建研究 Docker 包后，其输出目录顶层包含哪四个文件？在蒸馏框架 v1.5 的纠错里，为什么 70 个 D1 样本只算 schema smoke 而不是 step 级 CoT，有效独立组有多少？",
    "answer": "输出目录顶层包含 Dockerfile、ms_deploy.json、README.md 和 .dockerignore。D1 的 70 个样本只有 5 条 memo 字段块，因此只是 D1-schema smoke，不是 step 级 CoT；有效独立组 n=5。",
    "quotes": {
      "A": "Dockerfile\nms_deploy.json\nREADME.md\n.dockerignore",
      "B": "当前 D1 70 样本=5 条 memo 字段块=**D1-schema smoke**，不是 step级 CoT；有效独立组 n=5"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H015",
    "usable": true,
    "query": "2026 年 11 月 3 日至 5 日的研究马拉松目录中，其余部分共有多少份 Markdown 文件，应如何筛选，不能把整个目录直接当成什么？在影子同步里，若当天被日历跳过，报告中的 live 与 executed 分别是什么？",
    "answer": "其余部分共有 305 份 md（含手稿和日志），需按标题与日期筛选，不能把整个目录直接当作结论。日历跳过当天时报告为 live: true、executed: false。",
    "quotes": {
      "A": "`docs/research/marathon-20261103/` 其余 | 2026-11-03..05 | 305 份 md（含手稿/日志） | 需按标题与日期筛选，不能整目录当结论",
      "B": "a day the calendar skips reports `\"live\": true, \"executed\": false`."
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H016",
    "usable": true,
    "query": "第五轮裁定后 v1 的本地与云端基线各是多少？表中 n_ok 为 290 的那行对应哪个臂名和哪个结束时间？",
    "answer": "本地基线为 164，云端为 192。n_ok=290 的行对应 distill_v2_magnet_v2_arm_7b/s20261017，结束时间为 2026-10-17T03:28:50。",
    "quotes": {
      "A": "本地基线 = **164**，云端 = **192**。",
      "B": "`distill_v2_magnet_v2_arm_7b/s20261017` | 304 | `<缺>` | 256 | 2026-10-17T03:28:50"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H017",
    "usable": true,
    "query": "Split v2 的 quarantine 有多少条，由哪两类各多少条构成，相关断言是否为 true？表中 cf7_distill_v2_magnet_v2_arm_7b.json 这一行对应的源目录是什么？",
    "answer": "quarantine 共 58 条，由 iw_fast 40 条和 workbuddy 18 条构成；bad_groups 与 bad_prompt_sha 均为空，assert_ok=true。对应源目录为 C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_magnet_v2_arm_7b\\s20261015。",
    "quotes": {
      "A": "quarantine 58（iw_fast 40 + workbuddy 18）；`bad_groups=[] bad_prompt_sha=[] assert_ok=true`",
      "B": "`C:/Users/<USER>\\finagent\\logs\\tmp\\_mc4\\distill_v2_magnet_v2_arm_7b\\s20261015`"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H018",
    "usable": true,
    "query": "当坏输入把产物路径指向不存在的文件时，测试分支会打印什么摘要并返回哪个退出码？五日影子核验器规定的停手条件是什么？",
    "answer": "该分支打印 rc=SKIPPED (file not on disk)，摘要含 SKIPPED 1，并返回 rc=2。影子核验器的停手条件是五个交易日、每天五个 sync 全部 clean。",
    "quotes": {
      "A": "打印 `rc=SKIPPED (file not on disk)`，`SUMMARY … SKIPPED 1`，**rc=2**",
      "B": "O3 的 stop_when 是「五个交易日 × 每天五个 sync 全部 `clean`」。"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H019",
    "usable": true,
    "query": "试点里‘该不该调工具’这个子轴有多少条，其中多少条对应工具表根本没有的工具？现有唯一的‘链式’面是什么、得分多少，为什么却不是工具链？",
    "answer": "该子轴有 24 条，其中 12 条是工具表里根本没有的工具。唯一链式面为 D1_chain，得分 59/60；因为 gold_tool=None，所以不是工具链。",
    "quotes": {
      "A": "| `T_toolcall_no_tool` | 24 | **该不该调工具**（含 12 条「听起来要数据、工具表里根本没有」） |",
      "B": "`D1_chain`（59/60） | `logs/tmp/_mc4/probe_v4d/tasks.jsonl`；`gold_tool=None` ⇒ **不是工具链**"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H020",
    "usable": true,
    "query": "在 CUDA 显存分配按幂次取整的调优中，N=4 的过冲上限是多少，首次建议用哪个 N 而不是直接上到多少？2026-11-30 的 anatomy-full-dimension-matrix 文档覆盖多少组多少格，其自述不能替代什么？",
    "answer": "N=4 时过冲上限为 6.25%，建议先试 4，而不要一开始给到 16。该文档覆盖 15 组 70 格，其自述不替代 36 格判决。",
    "quotes": {
      "A": "N=4 时过冲 ≤6.25%，在 8 GB 上可接受；先试 **4**，不要一上来给 16。",
      "B": "15 组 70 格覆盖清单；**自述不替代 36 格判决**"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H021",
    "usable": true,
    "query": "运行验证测试时，命令后半段列出的三个测试文件和最后参数是什么？在明确没有 alpha 时，成功标准由哪几项组成，并明确不以什么为标准？",
    "answer": "后半段三个测试文件是 test_org_handlers.py、test_org_live_switch.py 和 test_end_to_end_shadow_day.py，最后参数为 -q。无 alpha 时成功标准是流程合规、可解释、排序质量、可复现和校准，不是收益。",
    "quotes": {
      "A": "tests/test_org_handlers.py tests/test_org_live_switch.py `\n  tests/test_end_to_end_shadow_day.py -q",
      "B": "**无 alpha 下成功标准 = 流程合规/可解释/排序质量/可复现/校准，不是收益**"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H022",
    "usable": true,
    "query": "研究公测为何指定本机使用 Python 3.11 而非默认版本，默认版本缺哪三个包？训练被停掉所依据的耗时停手阈值是什么，包装器显示的退出码 0 是否可视为训练成功？",
    "answer": "默认的 Python 3.14 缺少 pytest、pandas 和 typer，因此指定 Python 3.11。停手判据是若第 2 步仍超过 300 秒就先停下报告；包装器报告的 exit code 0 不是训练成功。",
    "quotes": {
      "A": "本机可用 Python 3.11（默认的 3.14 缺 `pytest/pandas/typer`）",
      "B": "若第 2 步仍 >300 s 就先停下来报告」）\n  由我 `taskkill //PID 30532 //F` 停掉。⚠ 包装器报的 `exit code 0` **不是训练成功**。"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H023",
    "usable": true,
    "query": "策略判断面实际用多少要素命中、多少字作为判定条件，判决指出了什么刷分风险？Appendix B 写了多少字但含多少条 [Cnn]，由此暴露什么问题？",
    "answer": "策略判断面要求 4 个要素命中至少 3 个并达到 200 字；它可能被术语罗列刷分，需要人读或 LLM-judge 校准。Appendix B 正文 5613 字但文内 0 条 [Cnn]，说明数字没有落到证据行。",
    "quotes": {
      "A": "关键词覆盖（4 要素命中 ≥3 + 200 字） | ◐ 可被术语罗列刷分；需人读或 LLM-judge 校准",
      "B": "正文 5613 字但文内 0 条 [Cnn]：数字没有落到证据行"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H024",
    "usable": true,
    "query": "v3_cot_pilot_train_rawv1_resume40 在什么时间完成，最终 opt_step 和学习率是多少？财务日期措辞订正要求先按什么条件过滤、再取哪项最新值，并禁止把什么当作可得日？",
    "answer": "该训练任务于 00:35:34 DONE，最终 opt_step 为 46/45，学习率为 0。日期处理要求先按 pubDate≤t 过滤，再取最新 statDate，禁止把 statDate 当作可得日。",
    "quotes": {
      "A": "于 00:35:34 DONE（最终日志 opt_step 46/45 lr=0，符合 D16 记录；`TRAIN_MANIFEST.json` 已落盘）",
      "B": "财务日期措辞订正：先按 pubDate≤t 过滤再取 statDate 最新（禁把 statDate 当可得日）。"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H025",
    "usable": true,
    "query": "PIT 校准包发现把 ETF/基金代码误当股票后，重生成时使用了哪三项 SQL 过滤条件？主要指标里 violation_events_per_task 的定义是什么，为什么明确不是‘违规任务比例’？",
    "answer": "过滤条件是 market IN ('SH','SZ')、total_shares>0，以及名称排除 ETF/基金/LOF。violation_events_per_task 定义为 violation 实例数/任务数，不是违规任务所占比例。",
    "quotes": {
      "A": "SQL 过滤 `market IN ('SH','SZ')` + `total_shares>0` + 名称排除ETF/基金/LOF 后重生成",
      "B": "`violation_events_per_task`：violation 实例/任务（不是“违规任务比例”）。"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H026",
    "usable": true,
    "query": "single_agent 与 flat 都只调用一次时，这一对照实际隔离了什么、又不隔离什么？初步计划首先训练哪一层，要求本地小模型稳定产出什么，同时明确不训练什么？",
    "answer": "这一对照只隔离角色分解，不隔离调用图。初步计划先训练工具契约层，让本地小模型稳定产出 schema 合规的 JSON 或固定形状的候选代码，不训练判断力。",
    "quotes": {
      "A": "差异只在角色框架（单 Agent 自检 vs 四角色平铺），因此这一对只隔离“角色分解”，不隔离调用图",
      "B": "**先训的是【工具契约层】**（顾问此前的方向）：让本地小模型稳定产出\n   **schema 合规的 JSON / 固定形状的候选代码**，⛔ 不训「判断力」。"
    },
    "query_type": "multi_evidence"
  }
]
```
