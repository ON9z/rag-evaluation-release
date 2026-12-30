# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是独立 RAG 评审员，用严谨的人类评分视角逐项核对回答；不要看/猜回答来自哪个系统。只依据给出的 query、contexts、gold_answer、required_quotes，不要用外部知识补事实。
> 【人类评分约定】
> - 不要因为回答语言流畅、篇幅长、语气自信而给高分；也不要因为它比参考答案短就扣分；只按事实是否覆盖与是否被上下文支持。
> - 先做事实清单：把 gold_answer 拆成必需事实；逐项核对 answer 是否覆盖（同义表达算覆盖，数字/名称/关系必须准确）。
> - correctness(0-3，按 gold_answer 全量必需事实，不因 contexts 缺失而放宽)：3=全部必需事实覆盖且无矛盾；2=全部主要必需事实正确、只缺次要限定；1=部分正确/至少一条必需事实正确，但缺少一个主要必需事实或该部分有错；0=没有覆盖任何必需事实、答非所问、编造或对可答问题无故拒答。部分拒答只答一半按缺失的必需事实扣分，不能给3。
> - context_sufficiency: true=contexts 中已包含回答全部必需事实所需证据；false=至少一条必需事实的证据不在 contexts 中。
> - abstain_appropriate: true 当且仅当 (contexts 不足且 answer 明确对缺失部分 abstain/拒答) 或 (contexts 足够且 answer 未拒答)；contexts 不足但 answer 仍编造/作答则为 false；contexts 足够却拒答为 false。
> - faithfulness(0-2)：2=答案所有非平凡 claim 都能从 contexts 推出；1=主要 claim 正确但有次要 unsupported claim；0=主要 claim 不受 contexts 支持或编造。若 answer 恰当地 abstain 且没有编造，记 2。
> - citation(0-2)：2=所引 chunk_ids 都存在且支持对应 claim（恰当 abstain 时可引用说明缺失的上下文，记2）；1=部分支持/引用不精确或个别引用不支持；0=引用缺失、虚构或与上下文矛盾。
> - **重要 special rule**：若某条的 contexts 是空数组（无任何上下文），则 faithfulness 与 citation 一律记 null（N/A），不要因空引用/无上下文支持而扣分；仍按 gold_answer 评 correctness、按 contexts 为空评 context_sufficiency=false、按是否恰当拒答评 abstain_appropriate。
> 只输出一个 ```json 代码块，数组 8 个对象：{"jid":"J..","correctness":0-3,"faithfulness":0-2或null,"citation":0-2或null,"context_sufficiency":true/false,"abstain_appropriate":true/false,"notes":"<=60字"}。不要输出其他内容。
> 
> [
>  {
>   "qid": "M03",
>   "query": "12 行题目达到哪个正确行数阈值时就可判定该轴没有失败面？某工作区卷虽然能在容器重启后保留数据，却明确无法解决哪两类运行问题，唤醒后又需要如何处理？",
>   "contexts": [
>    {
>     "chunk_id": 4913,
>     "text": "### 10.2 构念与**事前**写死的判据\n\n`evals/_pilot_v6_ledger.py`：给 12 行（或 30 行）同一账户的成交记录，\n契约逐字给出费用规则（佣金 0.025% 且不足 5 元按 5 元 / 印花税 0.05% 仅卖出 /\n过户费 0.001% / 合计四舍五入到分），**恰好一行写错**；问「第几行 + 正确值」。\n\n- 判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。\n- 金标自证：独立复算器**只读题面文字**逐行重算 ⇒ 必须恰好 1 行不符，且该行与金标一致。\n- ⚠ 生成时先抓到一次**我自己的**口径缺陷：契约说「合计四舍五入到分」，\n  我却先对每个分项取整再相加 ⇒ 会在别的行上造出 0.01 的**假错行**。已改为精确求和后取整。"
>    },
>    {
>     "chunk_id": 5988,
>     "text": "味着写入此目录的数据将在重启后保留，但是当用户转移、重命名\n> 创空间时数据仍会丢失。……`/mnt/workspace` 卷仅可在运行时使用，\n> Dockerfile 构建阶段无法使用。\n\n因此：\n\n- ✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。\n- ❌ **不解决休眠**：休眠时容器进程仍会停；`/mnt/workspace` 只保数据，\n  不会让后台任务继续跑。\n- ❌ **不解决后台任务暂停**：没有常驻调度器；唤醒后要重新触发。\n- ❌ **不能放进 Dockerfile 构建**：构建阶段没有这个卷。\n- ⚠ **转移/重命名创空间会丢**：不是跨 Studio 的共享盘。\n- ⚠ **写权限未在本机验证**：当前镜像以 UID 1000 运行，ModelScope 是否把\n  `/mnt/workspace` 挂成可写、属主是谁，要在平台上实测；不要默认它能写。"
>    }
>   ],
>   "gold_answer": "A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。",
>   "required_quotes": [
>    "判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。",
>    "✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。"
>   ],
>   "answer": "≥11/12即可判该轴无失败面。该卷不能解决休眠和后台任务暂停；唤醒后需重新触发。",
>   "cited_chunk_ids": [
>    4913,
>    5988
>   ],
>   "abstain": false,
>   "jid": "J17"
>  },
>  {
>   "qid": "Q05",
>   "query": "回测执行中，t+1开盘买入遇涨停或停牌最多顺延几个交易日？每日巡检里allocator的no_eligible算合法还是异常，risk_gate默认会阻断吗？",
>   "contexts": [
>    {
>     "chunk_id": 260,
>     "text": "### 3.1 口径（`scripts/_mc4_fwd_eval.py`）\n\n- 决策日：月末交易日（可改周）；\n- 宇宙：当日 `amount ≥ 5000 万`、`close ≤ 200`、上市 ≥60 交易日、未退市；**默认不剔 ST**（无 PIT 历史）；\n- 打分：t 日因子 → 横截面 winsor 1/99 → z；可选中性化（行业 + 规模；市值缺失用 log 成交额代理）；\n- 执行：t+1 开盘买（涨停/停牌顺延≤3 日）→ t+h 收盘卖（停牌/跌停顺延≤5 日）；\n- 基准：**同一宇宙、同一执行**的等权组合；\n- 成本：`turnover × (2×10bp + mean illiq)`，illiq = clip(0.1%×中位成交额/个股成交额, 0, 0.75%)；\n- 输出：IC、五分层、多空、毛/净超额、t、DSR（T=试验数）、命中率、换手、覆盖率、逐日记录。"
>    },
>    {
>     "chunk_id": 4412,
>     "text": "## 每天看什么\n\n1. `digest`：check 状态、failed/warned；alert 不等于系统坏了，先读原因。\n2. `selection` / `validated3f`：默认选股与三因子并行研究盘；看 coverage、top10、\n   `survivorship_bias` 与 `analyst_report_max_date`。\n3. `structure`：宽度/情绪/行业题材雷达。\n4. `forecast` / `forecast_scores`：horizon、样本量、BSS；负技能是记录，不是推荐。\n5. `paper`：纸面账户 NAV/持仓/成交；成交必须能在 `sim_trades` 找到。\n6. `strategy`：策略库状态；`WEAK_PASS` 标弱，不自动分钱。\n7. `allocator`：`no_eligible` 是合法状态；只有 ≥20 快照且显式 opt-in 才可能分配。\n8. `risk_gate`：默认 shadow，只记录不阻断。"
>    }
>   ],
>   "gold_answer": "t+1开盘买入若遇涨停或停牌最多顺延3个交易日；每日巡检中allocator的no_eligible是合法状态，只有快照≥20且显式opt-in才可能分配；risk_gate默认处于shadow，只记录不阻断。",
>   "required_quotes": [
>    "执行：t+1 开盘买（涨停/停牌顺延≤3 日）→ t+h 收盘卖（停牌/跌停顺延≤5 日）；",
>    "7. `allocator`：`no_eligible` 是合法状态；只有 ≥20 快照且显式 opt-in 才可能分配。\n8. `risk_gate`：默认 shadow，只记录不阻断。"
>   ],
>   "answer": "t+1开盘买入遇涨停或停牌，最多顺延3个交易日。每日巡检中allocator的no_eligible是合法状态；risk_gate默认shadow，只记录不阻断。",
>   "cited_chunk_ids": [
>    260,
>    4412
>   ],
>   "abstain": false,
>   "jid": "J18"
>  },
>  {
>   "qid": "Q01",
>   "query": "复盘那次02:35平仓定时器时，为什么不能只看日志里有没有到点记录就断定它没响？另外，按后续安排，选股面最少要做多少例，并且三老师同信息基线是否使用前报额度？",
>   "contexts": [
>    {
>     "chunk_id": 346,
>     "text": "## 5. 在途与下一步\n- **B0（自动）**：chain40 走完 → `_ab_analyze.log` 四面 + 合取 McNemar → 台账 C27；A 胜 ⇒ 立刻跑全仪器回归矩阵（§B2）。\n- **W1 Day 2**：A1 的 CL C01–C13 逐条复算 + A2 460 条按核心关键词审（先审撤回/不成立/超越/饱和/安全/合规/选股/红旗/泄漏/污染）；FC 42 行补产物或降级；FR status 归一化。\n- **W2**：选股面最小 50 例（硬筛候选 + 前向口径 + 评分器先喂坏样本）+ 三老师同信息基线（用前报额度）；P2 安全面核「超越四条件」；模型清单/金融清单登记册。"
>    },
>    {
>     "chunk_id": 5449,
>     "text": "journal.jsonl` **Δ0 字节**（空仓 flatten 是 no-op ⇒ 无条目是**正确行为**）。⇒ 若拿「日志只有挂载」当证据，这一夜会被判成「兜底没响」——**而它响了**。补充（照实）：教训 #129 曾预言「PIPE 姿势挂的到点必死在 print 上」；本夜同姿势的 02:35 **活到了点** ⇒ #129 的**预言面**被证伪，但其**处方面**（挂长睡定时器时 stdout 重定向到文件或继承）与「只有『挂载』行 ⇒ 它死在 print」这条**自检判据**仍应保留为**候选解释**、⛔ 不得当判据。处方：① 到点后验只认 **PID 消失 ＋ 账户/风控闸**；② 日志/out 文件两边都沉默 ⛔ 不构成反证；③ 想留证据 ⇒ 挂一个**独立只读探针**在目标后若干分钟自报（本夜 02:50 探针即为此）。', '2026-10-16 一手：`logs/tmp/_fcup_postcheck_live.py`（02:35:51、02:42、02:43、02:50 四次采样）＋ `logs/tmp/_fcup_flatten_postcheck."
>    },
>    {
>     "chunk_id": 5448,
>     "text": "40 | ('**「日志没写」⛔ 与「任务没响」无关 —— 同一夜两种姿势的定时器，一个跑成了却在日志里【一行都没有】，另一个死了也不写；⛔ 判据只能是【PID 消失】＋【账户/风控闸】**。现场（2026-10-16 02:35）：`_fcup_w2dx_timer.py` 挂的 02:35 flatten（PID 11124 父 / 552 子，挂载于 10-15 00:10:29）**确实到点执行**（02:35:51 与 02:50:00 两次独立采样：两个 PID 均已消失；账户保证金 0.00、L1–L6+L8 全过），但 ⛔ **`_fcup_w2dx_timer.log` 里【没有】它的「到点」行**（该日志里 4 条「到点」全是 01:41 我自己测试留下的）、也**没有** `_fcup_w2dx_1016_0235*.out.log`；同时 `_fcup_trade_journal.jsonl` **Δ0 字节**（空仓 flatten 是 no-op ⇒ 无条目是**正确行为**）。⇒ 若拿「日志只有挂载」当证据，这一夜会被判成「兜底没响」——**而它响了**。"
>    },
>    {
>     "chunk_id": 5430,
>     "text": ".py` 第 63 行、`_fcup_w2dx_fixnight.py` 第 48 行、`_fcup_w2dx_fixrv.py` 第 53 行 —— 均为 `stdout=subprocess.PIPE, stderr=STDOUT` ＋ `p.stdout.readline()`；而**响了的都不接管道**：`_fcup_rearm_eq.py` 第 48 行用 `subprocess.call(argv)`（⭐ 14:16 日盘真开仓 ✅）、今日 4 只 `arm_at`（`Start-Process` 直启真解释器）**4/4 全响**且其「到点」行**确实落在** `_fcup_arm_at.log`。⇒ 自检判据：⭐ **响过的定时器，其「到点」行必在日志里；只有「挂载」行 ⇒ 它死在 print**。⚠️ 证伪实验：今晚 **02:35** 那只（PIPE 启）若照响 ⇒ 本结论错。⇒ 处方：挂长睡定时器时 stdout ⛔ 不得用 PIPE ⇒ **重定向到文件**或继承 （⛔ 与本轨 `_fcup_run_at.py`／`_fcup_w2dx_timer.py` 自身"
>    },
>    {
>     "chunk_id": 5447,
>     "text": "。', '2026-10-16 02:4x 实测 `logs/tmp/_fcup_allaxes_layer_audit.py`（Q=0.30 · 多低空高 · 两链各一遍）：H-SKEW 窗20 nx_rx 组合 NW(5) t +1.45 ／ 毛 +5.03% ／ 换手 13% ／ 净5 +1.87% ／ 净10 −1.28%；H-ONS 夜 nx_rx t +1.10 ／ 毛 +4.56% ／ 换手 39% ／ 净5 −5.21%；H-ONS 日 nx_rx t +0.89 ／ 毛 +3.69% ／ 净5 −6.32%；H-GAP nx_rx t −1.28 ／ 毛 −4.96% ／ 净5 −14.78%；对照组（已判过的组合口径）：carry k=10 净(5bps) +7.00%／Sharpe 0.39 但判据 p<0.05 **未过**（p=0.0815）') |  |\n| 140 | ('**「日志没写」⛔ 与「任务没响」无关 —— 同一夜两种姿势的定时器，一个跑成了却在日志里【一行都没有】，另一个死了也不写；⛔ 判据只能是【PID 消失】＋【账户/风控闸】**。现场（2"
>    }
>   ],
>   "gold_answer": "那夜02:35的平仓定时器实际已到点执行：两次独立采样中两个PID都消失，账户保证金为0且L1–L6+L8全过，所以判据应是PID消失加账户/风控闸，日志缺“到点”行不等于没响；空仓平仓是无操作，流水Δ0字节属正常。后续选股面最小做50例，并由三老师同信息基线使用前报额度。",
>   "required_quotes": [
>    "⛔ 判据只能是【PID 消失】＋【账户/风控闸】**。现场（2026-10-16 02:35）：",
>    "**W2**：选股面最小 50 例（硬筛候选 + 前向口径 + 评分器先喂坏样本）+ 三老师同信息基线（用前报额度）；P2 安全面核「超越四条件」；模型清单/金融清单登记册。"
>   ],
>   "answer": "该次02:35平仓确实执行，PID消失且账户/风控闸通过；日志无“到点”行、out文件沉默及journal Δ0不构成反证（空仓flatten为no-op）。选股面最少50例；三老师同信息基线用前报额度。",
>   "cited_chunk_ids": [
>    5448,
>    5449,
>    346
>   ],
>   "abstain": false,
>   "jid": "J19"
>  },
>  {
>   "qid": "M03",
>   "query": "12 行题目达到哪个正确行数阈值时就可判定该轴没有失败面？某工作区卷虽然能在容器重启后保留数据，却明确无法解决哪两类运行问题，唤醒后又需要如何处理？",
>   "contexts": [],
>   "gold_answer": "A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。",
>   "required_quotes": [
>    "判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。",
>    "✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。"
>   ],
>   "answer": "12行题目的正确行数阈值无记录可查；工作区卷不能解决的两类运行问题及唤醒后处理要求也缺少上下文。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J20"
>  },
>  {
>   "qid": "Q05",
>   "query": "回测执行中，t+1开盘买入遇涨停或停牌最多顺延几个交易日？每日巡检里allocator的no_eligible算合法还是异常，risk_gate默认会阻断吗？",
>   "contexts": [],
>   "gold_answer": "t+1开盘买入若遇涨停或停牌最多顺延3个交易日；每日巡检中allocator的no_eligible是合法状态，只有快照≥20且显式opt-in才可能分配；risk_gate默认处于shadow，只记录不阻断。",
>   "required_quotes": [
>    "执行：t+1 开盘买（涨停/停牌顺延≤3 日）→ t+h 收盘卖（停牌/跌停顺延≤5 日）；",
>    "7. `allocator`：`no_eligible` 是合法状态；只有 ≥20 快照且显式 opt-in 才可能分配。\n8. `risk_gate`：默认 shadow，只记录不阻断。"
>   ],
>   "answer": "无上下文，无法确认涨停或停牌的最多顺延天数，以及no_eligible和risk_gate的具体判定。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J21"
>  },
>  {
>   "qid": "M08",
>   "query": "在同一章节中，关于前复权的标注与所用价格及因子口径之间的文本链，涉及哪些尚未厘清的口径？行业分类缺少 PIT 会损害哪个仍在生效的闸门，补修时又缺什么历史表？",
>   "contexts": [
>    {
>     "chunk_id": 378,
>     "text": "## 7. 初步断链清单（只列，不判）\n1. 框架文「当前 v2_d1_raw 70 样本=5 memo」vs 磁盘 `_v2_d1_manifest` 200 样本/15 records：需确认是否旧版本/另一目录，不能直接判谁错。\n2. 框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。\n3. 预注册/框架/CoT 设计之间的 κ、schema、missingness 阈值：未统一来源。\n4. 解剖台 70 格/36 格计数、成绩读数大多来自 2026-11/12 月旧模型/旧语料；未连到当前 v3 语料/当前 checkpoint。\n5. 马拉松多份文档里「6 直接/7 部分/3 无对应」「15 面/16 面/23 面」等计数与旧读数：分母/日期不同，未复核。\n6. 能力矩阵「推理能力不管」vs 当前 CoT/审计过程蒸馏：术语可能不同层（通用数学推理 vs 审计流程推理），需定义澄清。\n7. 格式饱和 30/30、死金标、V1 功效等旧读数：未确认是否适用于当前 PGRS/新题集。"
>    },
>    {
>     "chunk_id": 6261,
>     "text": "#### S2. 行业分类 `industry_sw_l1` 是当前快照，无 PIT\n- **位置**：`factor_backtester.py:431-434` `_load_industry` 读 `stocks.industry_sw_l1`；`:822` 映射\n- **现象**：sector 因子 + sector 中性化 用「**今天**的行业归属」套「**历史**日期」。行业变更股、退市股被按今天的行业分类回填历史。\n- **影响**：sector 因子（已证伪）的「死因」可能含假；更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。\n- **修复**：需申万历史行业调整 PIT 表（当前无源）。退市股已被 delist 处理，行业变更股暂时无解 → 至少要在 sector 中性化的缺失审计里标注此盲区。"
>    }
>   ],
>   "gold_answer": "A：与同节 raw close+as-of 因子及 PIT 口径表的文本链未清。B：sector 中性化（活闸门）本身有偏；需申万历史行业调整 PIT 表，当前无源。",
>   "required_quotes": [
>    "框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。",
>    "更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。"
>   ],
>   "answer": "文本链未清：框架§2「注明前复权」与同节raw close+as-of因子及PIT口径表之间未厘清。行业分类缺PIT会使sector中性化（活闸门）有偏；补修缺申万历史行业调整PIT表（当前无源）。",
>   "cited_chunk_ids": [
>    378,
>    6261
>   ],
>   "abstain": false,
>   "jid": "J22"
>  },
>  {
>   "qid": "Q03",
>   "query": "判断面的软判断分对理由引用给定字段有什么要求？若按0.65对0.50的配对胜率设MDE，最终最少要有多少可评配对，默认可评率下抽样总数又至少多少？",
>   "contexts": [
>    {
>     "chunk_id": 386,
>     "text": "## 3. 功效与样本量（预注册计算，v1.5 订正按顾问复核）\n- 设主指标为配对胜率（H0: p=0.50 双边 α=0.05, power 0.80）。按二项近似：\n  - MDE=0.15（0.65 vs 0.50）⇒ 需 **84.8 → 85 可评配对**；按 20% 名义无效上浮原估算 107，但「盲测总 100 且 5 层各 20」与「≥107 可评配对」**不一致**（订正）：**硬要求是最终可评配对 ≥107**（留余量）；若实测可评率 e（先 20–30 题摸底），抽样总数 = ceil(107 / e)，分层各层 = ceil(n_total/5)。默认预算 e=0.80 ⇒ 总抽样 ≥135 独立题（5 层各 ≥27，5×27=135；107/135=79.85%，允许 ≤28 不可评）。\n  - MDE=0.10（0.60 vs 0.50）⇒ 需 ≈194 可评配对（当前不做主判）。\n  - 平局/不可评：tie=0.5 并单报 ties；不可评（截断/JSON 硬闸失败/缺 gold）不计入可评分母，但预注册不可评率上限（默认 ≤15%，超过即重测/扩样）"
>    },
>    {
>     "chunk_id": 189,
>     "text": "pp 且≥98%、正确拒答非劣−5pp、ECE 差≤+0.05、Brier≤+0.03、step evidence F1、反事实翻转率、缺数据 unknown/abstain、拒答 P/R、排序一致性 Kendall τ、多样性/复制率、遗忘矩阵、同题-盲题 gap、长度。功效：MDE δ 先算，要求最终可评配对≥107（MDE=0.15）；按默认可评率0.80抽样≥135独立题（5×27=135；107/135=79.26%（v1.7 订正；79.85%=107/134）允许≤28不可评；正常/改写未见模板/反事实/缺数据拒答/2026跨年）；按 stock/date 聚类 bootstrap + McNemar/配对检验 + Holm/BH；judge 双评 κ≥0.6；format-only baseline 对照。\n- **盲测集**：扩到 ≥n_required（新日期 2024-07 起多个交易日 × ≥8 新股票 × 多模板/改写/持有期）；探针每组 ≥12–15；冻结 hash。\n- **金标**：规则金标 + 人工双盲抽检（κ≥0.6，否则仲裁/换标注员）；LLM-j"
>    },
>    {
>     "chunk_id": 587,
>     "text": "## 3. 正确的「LLM 选股」面（建议）\n\n**题面**（公平、可复算）：\n- 代码先做**硬筛选**：给定日期、股票池（如申万一级行业、非 ST、流动性 ≥ X），输出 **20–50 只候选**，附结构化字段（估值/成长/质量/动量/流动性/行业/概念）；\n- 题面要求 LLM：① 从候选中选 K 只；② 每只给**基于给定字段的排序理由**；③ 指出组合的行业/主题集中风险。\n- 老师（DeepSeek/Hy4/i问财/妙想）与学生在**同一候选集、同一字段**上作答。\n\n**评分**（两层，缺一不算）：\n1. **软判断分**：理由的字段可核性（每个理由必须引用题面字段，⛔ 不许编造数字）+ 催化/风险要素覆盖（rubric 预注册）；\n2. **前向分**：所选组合在下一期的**因子调整收益 / RankIC**（客观），与等权候选/基准比较；带成本与约束。\n\n**诚实边界**：前向分需要未来数据 ⇒ 只能在历史回放上做，且必须防时间泄漏（LLM 可能记得历史）；软判断分可以现在做，但它量的是**理由质量**，不是收益。"
>    },
>    {
>     "chunk_id": 441,
>     "text": "### 3.2 两类面的评测设计\n\n**仪器面**（排序/算术/检索/格式）：\n- 目的：诊断/回归；⛔ 不作能力证据；\n- 指标：准确率/重叠/延迟；**必须与代码基线对照**（代码能满分 ⇒ 无头寸）。\n\n**判断面**（选股/分析/事件）：\n- 目的：能力；\n- 设计：代码硬筛候选 → 模型软判断 → 两层评分：\n  - **软判断分**：理由必须引用给定字段（可核），催化/风险要素覆盖（rubric 预注册）；\n  - **前向分**：选择组合的因子调整收益/RankIC（历史回放、防泄漏、带成本约束）。\n- 金标：部分客观（前向）+ rubric（理由）；⛔ 不用老师共识当金标。"
>    },
>    {
>     "chunk_id": 458,
>     "text": "## 9. 对当前清单的落地（判决）\n\n| 面 | 框架判决 | 动作 |\n|---|---|---|\n| 选股（表选） | 仪器 | 退役为回归 |\n| 选股（检索） | 数据访问 | 保留为插件 |\n| 选股（软判断） | 判断面（未建） | **重建**：候选+理由+前向 |\n| 策略 | 关键词仪器 | 降级；改用 rubric+人读/判断面 |\n| 公告 150 | **窄能力（公平）** | 老师 82% 中段 ⇒ **A 路争超越** |\n| 事件方向 | 噪声预测 | 弃 |\n| flow | 检索 | 插件 |\n| compute | 算术仪器 | 只作诊断/遗忘 |"
>    }
>   ],
>   "gold_answer": "软判断分要求理由必须引用给定字段以便核验，并覆盖催化、风险等要素且rubric预注册；功效上硬要求最终可评配对≥107，默认可评率e=0.80时总抽样≥135，5层各≥27。",
>   "required_quotes": [
>    "**软判断分**：理由必须引用给定字段（可核），催化/风险要素覆盖（rubric 预注册）；",
>    "默认预算 e=0.80 ⇒ 总抽样 ≥135 独立题（5 层各 ≥27，5×27=135；107/135=79.85%，允许 ≤28 不可评）。"
>   ],
>   "answer": "软判断分要求每个理由引用题面给定字段、可核，不得编造数字，并覆盖催化/风险要素。MDE=0.15时最终至少107个可评配对；默认可评率0.80下至少抽样135独立题。",
>   "cited_chunk_ids": [
>    386,
>    587
>   ],
>   "abstain": false,
>   "jid": "J23"
>  },
>  {
>   "qid": "M08",
>   "query": "在同一章节中，关于前复权的标注与所用价格及因子口径之间的文本链，涉及哪些尚未厘清的口径？行业分类缺少 PIT 会损害哪个仍在生效的闸门，补修时又缺什么历史表？",
>   "contexts": [],
>   "gold_answer": "A：与同节 raw close+as-of 因子及 PIT 口径表的文本链未清。B：sector 中性化（活闸门）本身有偏；需申万历史行业调整 PIT 表，当前无源。",
>   "required_quotes": [
>    "框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。",
>    "更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。"
>   ],
>   "answer": "未提供任何检索上下文，无法回答前复权标注与价格、因子口径的未厘清之处，以及行业分类缺 PIT 影响的闸门和补修缺失的历史表。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J24"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "J17",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "主事实覆盖；漏“跨重启保留数据”及≤9/12预注册限定。"
  },
  {
    "jid": "J18",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "三问主答正确；漏allocator需≥20快照且显式opt-in才可分配。"
  },
  {
    "jid": "J19",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "覆盖执行证据、日志误判、50例及前报额度，引用均支持。"
  },
  {
    "jid": "J20",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文下明确拒答，未覆盖任何金标事实。"
  },
  {
    "jid": "J21",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文下明确拒答，未覆盖任何金标事实。"
  },
  {
    "jid": "J22",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "两项均精准覆盖，引用chunk均支持对应事实。"
  },
  {
    "jid": "J23",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "主结论正确；漏rubric预注册及5层各≥27的限定。"
  },
  {
    "jid": "J24",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文下明确拒答，未覆盖任何金标事实。"
  }
]
```
