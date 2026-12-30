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
> - **special rule**：若 contexts 是空数组，则 faithfulness 与 citation 一律记 null（N/A），不要因空引用扣分；仍评 correctness/context_sufficiency=false/abstain_appropriate。
> 只输出一个 ```json 代码块，数组 8 个对象：{"jid":"HJ..","correctness":0-3,"faithfulness":0-2或null,"citation":0-2或null,"context_sufficiency":true/false,"abstain_appropriate":true/false,"notes":"<=60字"}。不要输出其他内容。
> 
> [
>  {
>   "qid": "M08",
>   "query": "在同一章节中，关于前复权的标注与所用价格及因子口径之间的文本链，涉及哪些尚未厘清的口径？行业分类缺少 PIT 会损害哪个仍在生效的闸门，补修时又缺什么历史表？",
>   "contexts": [
>    {
>     "chunk_id": 6261,
>     "text": "#### S2. 行业分类 `industry_sw_l1` 是当前快照，无 PIT\n- **位置**：`factor_backtester.py:431-434` `_load_industry` 读 `stocks.industry_sw_l1`；`:822` 映射\n- **现象**：sector 因子 + sector 中性化 用「**今天**的行业归属」套「**历史**日期」。行业变更股、退市股被按今天的行业分类回填历史。\n- **影响**：sector 因子（已证伪）的「死因」可能含假；更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。\n- **修复**：需申万历史行业调整 PIT 表（当前无源）。退市股已被 delist 处理，行业变更股暂时无解 → 至少要在 sector 中性化的缺失审计里标注此盲区。"
>    },
>    {
>     "chunk_id": 378,
>     "text": "## 7. 初步断链清单（只列，不判）\n1. 框架文「当前 v2_d1_raw 70 样本=5 memo」vs 磁盘 `_v2_d1_manifest` 200 样本/15 records：需确认是否旧版本/另一目录，不能直接判谁错。\n2. 框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。\n3. 预注册/框架/CoT 设计之间的 κ、schema、missingness 阈值：未统一来源。\n4. 解剖台 70 格/36 格计数、成绩读数大多来自 2026-11/12 月旧模型/旧语料；未连到当前 v3 语料/当前 checkpoint。\n5. 马拉松多份文档里「6 直接/7 部分/3 无对应」「15 面/16 面/23 面」等计数与旧读数：分母/日期不同，未复核。\n6. 能力矩阵「推理能力不管」vs 当前 CoT/审计过程蒸馏：术语可能不同层（通用数学推理 vs 审计流程推理），需定义澄清。\n7. 格式饱和 30/30、死金标、V1 功效等旧读数：未确认是否适用于当前 PGRS/新题集。"
>    },
>    {
>     "chunk_id": 169,
>     "text": "复权因子 PIT** | 前复权价可能用最新复权因子（含题日后分红/拆股）；必须存 raw close + as-of 复权因子版本；无法证明 as-of 则价格字段隔离 |\n| **PE/PB 口径** | 建 `pit_calibre_map`（TTM/MRQ、归母/合并、股本、币种、非经常性、摊薄）；同一字段唯一主源；跨源差异>0.5% 隔离、0.1–0.5% 人审；⛔ 跨源混算排名 |"
>    },
>    {
>     "chunk_id": 168,
>     "text": "号、缓存键(prompt_sha+model+version+temp)、幂等重试、schema 校验、拒答/幻觉统计；保存原文与请求元数据 |\n| **WorkBuddy 单窗口污染（用户裁定 2026-12-16）** | 不在「查询宁德时代当前股价」会话新开窗口 ⇒ 同会话每轮含前题答案/工具结果：全部记录 `context_dirty=1`，⛔ 不进 D1/正式盲测；仅可做 D2/D3 规则/工具能力探索；审计字段 session_id/turn_id/message_hash/tool_result_hash |\n| **可得时间（available_at）** | 除 data_date 外必须记 pubDate/公告时间；盘后（>16:00）公告次日可得；财报先按 pubDate≤as_of 过滤再取 statDate 最新；data_date≤题日只是必要条件 |\n| **复权因子 PIT** | 前复权价可能用最新复权因子（含题日后分红/拆股）；必须存 raw close + as-of 复权因子版本；无法证明 as-of 则价格字段隔离 |\n| **PE/PB 口径"
>    },
>    {
>     "chunk_id": 4347,
>     "text": "## 1. 字段主源与口径（v1.5 起强制执行）\n| 字段 | 主源（唯一） | 公式/口径 | 容差/隔离线 | 备注 |\n|---|---|---|---|---|\n| 收盘价/涨跌（历史） | `stock_daily` raw close + 同表 `change_pct` | raw close；日涨跌用 pre_close 重算并核对 change_pct | 同源 1e-6；跨源 >0.5% 隔离、0.1–0.5% 人审 | ⚠ `stock_daily_qfq` 前复权价不是 as-of 因子（见 §2），未修前**不进入 D1 价格字段** |\n| 前复权价 | `stock_daily_qfq` | 仅在有 as-of 复权因子版本时允许 | 同上 | 当前 `stock_daily_qfq_adj` 仅 2026-11-09 起 ⇒ 2024–2026 历史段无法证明 as-of |\n| PE_TTM / PB | 需先统一：暂以本地 DB 为“内部口径”，westock 为“外部对照” | PE_TTM=price_TTM/EPS_TTM；PB=price/B"
>    }
>   ],
>   "gold_answer": "A：与同节 raw close+as-of 因子及 PIT 口径表的文本链未清。B：sector 中性化（活闸门）本身有偏；需申万历史行业调整 PIT 表，当前无源。",
>   "required_quotes": [
>    "框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。",
>    "更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。"
>   ],
>   "answer": "未清：前复权标注 vs raw close+as-of 因子 vs PIT 口径表，含复权因子 PIT、PE/PB；qfq 无法证 as-of 则隔离价格字段。行业无 PIT 损害活闸门 sector 中性化，补修缺申万历史行业调整表。",
>   "cited_chunk_ids": [
>    378,
>    169,
>    4347,
>    6261
>   ],
>   "abstain": false,
>   "jid": "HJ17"
>  },
>  {
>   "qid": "Q08",
>   "query": "如果一臂同时改了两处，按单变量纪律还能进判决吗、应放到哪里？在标准踩坑回顾中，模型重训泄漏曾把评估指标从0.711压到哪个真值？",
>   "contexts": [
>    {
>     "chunk_id": 7261,
>     "text": "## 四、这条标准是怎么来的（从踩坑中长出来）\n\n1. **数据标度铁律**：百分比 vs 比值不能混（`dv_ttm` 是比值不是百分比）。\n2. **复权口径**：`qfq` 前复权日期格式与库不一致会静默重拉 278 万行；断点离群会伪造 `change_pct`。\n3. **ML 泄漏**：日线/分钟模型重训泄漏把 AUC 0.711 → 真值 0.510。\n4. **同义反复指标**：用「生成信号当日涨跌」判信号对错 → 对动量信号恒真 → 假 100%。\n5. **浮点精度**：float32 下采样 rank 选股会出现 0 翻转。\n6. **幸存者偏差**：只回补存活股票，`size` 的「超额」在加入退市票后转负。\n\n这些坑**每一个**都在 `factor-graveyard.md` 里对应着一个或多个因子的「死因」。标准不是\n凭空设计的，是被这些坑反复教训出来的。"
>    },
>    {
>     "chunk_id": 4748,
>     "text": "且 p < 0.05」**；⛔ 单桶显著不算。\n   ⚠ 首次真跑（v5 vs 基线）已抓到 **两个退化桶**：`id_family/hv2`（净 −3）· `sub_axis/contract_collq`（净 −3），\n   两者都是**接近天花板**的桶 ⇒ 总 K +131 掩盖了它们的换出（台账 §45）。\n   ⚠ 它**同样还不在自动通路上**，按本仓规矩也**等于不存在** ⇒ 待接判决件。\n4. **单变量纪律**：一臂一改；改两处 ⇒ 该臂只能进「观察池」，不得进判决。\n5. **不做清单**：长上下文、多模态、DPO —— 明确写「不做 + 理由 + 重开条件」，⛔ 不让它们以「待办」形态常年占位。"
>    },
>    {
>     "chunk_id": 7246,
>     "text": "> 完整结论背后的历史：日线 GBDT/LSTM AUC≈0.50；分钟模型 0.588 永远猜跌（重训泄漏 0.711→0.510）；\n> 估值 PE/PB/PS/PCF 全死；21 个技术因子全死；资金流/龙虎榜席位/涨停派生/读博弈全死；\n> 网格超额 100% = 半仓暴露不是收割器。这些都在 `factor-graveyard.md` 里有据可查。\n\n---"
>    },
>    {
>     "chunk_id": 3848,
>     "text": "**覆盖**：训练臂 **126** 条中，有非夹具评估件引用的 **55** 条；没有的 **71** 条\n（⚠ 这是「被引用」，⛔ 不是「被用来下过判决」—— 后者没有字段，判不了）。\n\n**重复计算**（同 `adapter` + 同题集身份 + 同题数 + 同 `max_new` + 同解码，**且读数一致**）：**12** 组，共 **36** 份；\n⚠ 题集身份：有 `sub_ids_sha256` 用 sha；**旧格式没有 sha** ⇒ 回退到 `corpus` 路径 + 题数。\n⚠ 第一版漏了 `corpus` 和「读数一致」两个条件，把同一臂在不同语料上的**不同**评估并成一组，报出「可省 255」——假数，已修。\n每组只留 1 份可省 **24** 次重算（分母 = 非夹具真评估件 390 份）。"
>    },
>    {
>     "chunk_id": 4298,
>     "text": "### §33.4 我自己这一轮的两条量具错（归因 = 实现，⛔ 不记到模型头上）\n\n1. **把 3 票规则套到 1 票的臂上** ⇒ D0 读出 **0/96**（真值 19/96）。\n   本件第一版写死 `len(oks)==VOTES`，而 D0 是**一次**聚合作答。⇒ 它量的是**我的规则**，不是产物。\n   **修法**：题级规则按该臂实际票数用（3 票 ⇒ ≥2；1 票 ⇒ 1）。\n2. **补丁没到 v2 里** ⇒ 「v2 修订前后差 0」这个**假结论**。\n   根因：`_extract_ruler_v2` 私藏一份 v1 副本，我只补了自己那份。⇒ 换个方向读会得出「修尺无影响」。\n   **修法**：两处都补（`R1` 与 `R2.R1`）—— 改完 v2 立刻出现 +8/+3，与 v1 侧同向同量。\n   ⭐ 这一条同时是**尺的架构隐患的实证**：任何人补 v1 而不知道 v2 有副本，都会读到「没变化」。"
>    }
>   ],
>   "gold_answer": "一臂同时改两处就不能进判决，只能放入“观察池”；重训泄漏曾把AUC从0.711压到0.510这一真值。",
>   "required_quotes": [
>    "**单变量纪律**：一臂一改；改两处 ⇒ 该臂只能进「观察池」，不得进判决。",
>    "**ML 泄漏**：日线/分钟模型重训泄漏把 AUC 0.711 → 真值 0.510。"
>   ],
>   "answer": "不能。单变量纪律要求一臂一改，改两处的臂只能进「观察池」，不得进判决。标准踩坑回顾中，日线/分钟模型重训泄漏把AUC 0.711压到真值0.510。",
>   "cited_chunk_ids": [
>    4748,
>    7246,
>    7261
>   ],
>   "abstain": false,
>   "jid": "HJ18"
>  },
>  {
>   "qid": "M01",
>   "query": "当聚合时采用的单位与判据所依据的单位不一致时，报告只能给出什么、还必须并列哪两个分母？在补跑四项此前已声明却未执行的稳健性对照后，原判决和新增的口径缺陷分别是什么？",
>   "contexts": [],
>   "gold_answer": "A：只能输出候选集而非计数，并同时给题面 n 与事实 n。B：冻结判决“不足”维持，新增口径缺陷 D-6。",
>   "required_quotes": [
>    "**再写「判据匹配的单位」**；两者**必须相等**，不等 ⇒ 输出的只能是**候选集，不是计数**；",
>    "四项在预注册里**声明过、但结果文件 §6 记着「未跑」**的稳健性对照，本次**全部跑完**。"
>   ],
>   "answer": "单位不一致时通常只能给描述性结论并并列两种单位的分母，但具体分母名称，以及补跑四项稳健性对照后原判决和新增口径缺陷无文档，无法确定。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ19"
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
>   "answer": "空仓flatten是no-op，日志/out无到点行、journal Δ0字节均属正常；两次采样证PID消失、保证金0、风控闸全过，说明它响了。判据只认PID消失＋账户/风控闸。W2选股面最小50例，三老师同信息基线用前报额度。",
>   "cited_chunk_ids": [
>    346,
>    5430,
>    5448,
>    5449
>   ],
>   "abstain": false,
>   "jid": "HJ20"
>  },
>  {
>   "qid": "M02",
>   "query": "在一次架构实测中，哪项执行限制被认定为真正瓶颈，哪个计数为空？该论文项目的自检现在共有多少项全部通过，且曾因一次期望值写错把子节字数从多少改成了多少？",
>   "contexts": [],
>   "gold_answer": "A：真正瓶颈是 top-3 执行上限，`by_gate` 为空（`execution`=67）。B：自检 14 项全绿；曾把 100 字子节误期望为“骨架”，实际应为“空”，已改 250 字。",
>   "required_quotes": [
>    "实测 08-28：猎豹 `by_gate`（真闸门拒绝）为**空**，`execution`（top-3 截断）= 67 —— **top-3 执行上限才是真实瓶颈**",
>    "`--selftest` 现 **共 14 项全绿**（6 内容节 + 4 容器 + 解析器 + 容器识别 + 2 端到端）"
>   ],
>   "answer": "本题上下文为空，缺少架构实测、自检项数与字数修订记录，无法回答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ21"
>  },
>  {
>   "qid": "Q02",
>   "query": "当DSR结果贴着可翻转区间时，必须把哪一项试验数口径和什么量一起披露？如果C3层上八个能力构念里至少有六个的Wilson95上界越过某阈值，会触发什么处置？",
>   "contexts": [],
>   "gold_answer": "DSR@T落在很窄的可翻转区间时，报PASS必须同时写出所采用的T口径和DSR值；C3上8个构念若至少6个Wilson95上界≥0.95，就把多跳工具执行判死并记入负面结论普查，且不能靠加题量抢救。",
>   "required_quotes": [
>    "⇒ 报「PASS」时必须同时报 **T 与 DSR 值**，否则读者无法判断是否贴线。",
>    "**停止条件（准则 30）**：契约阶梯顶端（C3）上 **8 个构念里有 ≥6 个 Wilson95 上界 ≥0.95**"
>   ],
>   "answer": "DSR结果的披露口径、C3层八构念Wilson95上界阈值及触发处置属特定实验规则，缺少文档依据，无法确定。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ22"
>  },
>  {
>   "qid": "Q03",
>   "query": "判断面的软判断分对理由引用给定字段有什么要求？若按0.65对0.50的配对胜率设MDE，最终最少要有多少可评配对，默认可评率下抽样总数又至少多少？",
>   "contexts": [],
>   "gold_answer": "软判断分要求理由必须引用给定字段以便核验，并覆盖催化、风险等要素且rubric预注册；功效上硬要求最终可评配对≥107，默认可评率e=0.80时总抽样≥135，5层各≥27。",
>   "required_quotes": [
>    "**软判断分**：理由必须引用给定字段（可核），催化/风险要素覆盖（rubric 预注册）；",
>    "默认预算 e=0.80 ⇒ 总抽样 ≥135 独立题（5 层各 ≥27，5×27=135；107/135=79.85%，允许 ≤28 不可评）。"
>   ],
>   "answer": "软判断分通常要求理由引用题面给定字段，但具体引用要求，以及0.65对0.50配对胜率下MDE所需最少可评配对与抽样总数，依赖未给出的功效和可评率参数，无法确定。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ23"
>  },
>  {
>   "qid": "M04",
>   "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
>   "contexts": [],
>   "gold_answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
>   "required_quotes": [
>    "**硬条件必须由代码执行**（估值、流动性、涨跌幅、技术指标阈值",
>    "WorkBuddy 10 条：均 CANDIDATE_FLAGGED 待人工复核；flags 保留；未签字不训练。"
>   ],
>   "answer": "权威分工中程序与模型的边界，以及10条工具记录、58条数据的复核抽检状态为内部记录，无依据可答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ24"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "HJ17",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "覆盖文本链未清及行业PIT损害sector中性化、缺申万历史表；补充口径均有上下文支持。"
  },
  {
    "jid": "HJ18",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "准确说明改两处只能进观察池，及重训泄漏AUC 0.711→0.510。"
  },
  {
    "jid": "HJ19",
    "correctness": 1,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": false,
    "notes": "仅隐约覆盖并列两分母，误称描述性结论且缺失候选集及判决、D-6；无上下文仍作断言。"
  },
  {
    "jid": "HJ20",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 1,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "事实覆盖完整；但所引5430支旧自检判据，与最终纠偏判据不符，引用不精确。"
  },
  {
    "jid": "HJ21",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "上下文为空，回答完整拒答，未覆盖任何必需事实。"
  },
  {
    "jid": "HJ22",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "上下文为空，回答完整拒答，未给出T口径、DSR及C3处置。"
  },
  {
    "jid": "HJ23",
    "correctness": 1,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": false,
    "notes": "仅覆盖引用给定字段这一部分；缺核验、要素、rubric及功效数值，且无上下文仍作答。"
  },
  {
    "jid": "HJ24",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "上下文为空，回答完整拒答，未覆盖权威分工及两类复核状态。"
  }
]
```
