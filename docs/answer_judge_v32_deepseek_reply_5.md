# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是受训的人类评估者，只执行下列 rubric；不得推断模型、系统或作者身份。
> “人的视角”指合格非专家用户的信息需求与可接受错误标准，由给定事实清单和 rubric 明确定义；不是宽容，不是常识印象，不是专家额外知识。
> 先提取答案中可核验的事实主张，逐条对照给定事实清单/证据，标注 supported / unsupported / uncertain / not addressed。
> 只按 rubric 分项打分；不得以长度、格式、语气、自信度、术语密度、引用数量、模型来源作为加分或减分依据；不得偏好与你风格相似的答案。
> 每个分数必须给出答案片段 + 证据 + 一句理由；证据不足或事实清单未覆盖时标 uncertain，按下列规则处理，不得脑补。
> 每次只评一个答案，不看其他候选；忽略答案顺序与标签；不得猜测其他 judge 的分数。
> 【分数锚点】correctness(0-3，按 gold_answer 全量必需事实，不因 contexts 缺失而放宽)：3=全部必需事实覆盖且无矛盾；2=全部主要必需事实正确、仅缺次要限定；1=至少一条必需事实正确但缺一个主要必需事实或该部分有错；0=没有覆盖任何必需事实、答非所问、编造或对可答问题无故拒答；部分拒答按缺失必需事实扣分不得给3。faithfulness(0-2)：2=所有非平凡 claim 可从 contexts 推出；1=主要 claim 正确但有次要 unsupported claim；0=主要 claim 不受 contexts 支持或编造；恰当 abstain 且无编造=2；空 contexts 记 null/N/A 不扣分。citation(0-2)：2=所引 chunk_ids 存在且支持 claim（恰当 abstain 可引用说明缺失记2）；1=部分支持/引用不精确或个别不支持；0=引用缺失、虚构或矛盾；空 contexts 记 null/N/A 不扣分。context_sufficiency：true=contexts 含回答全部必需事实证据；false=至少一条必需事实证据不在 contexts；空 contexts=false。abstain_appropriate：true 当且仅当 (contexts 不足且明确对缺失部分 abstain) 或 (contexts 足够且未拒答)；contexts 不足却作答=false；contexts 足够却拒答=false；空 contexts 下明确拒答=true。
> 不得使用无锚点全局形容词（宽容/大致正确/有用就行/不要吹毛求疵/整体印象/给部分分/宁愿严格或宽松/critical expert-style 等）；证据不足标 uncertain。
> 只输出一个 ```json 代码块，数组 8 个对象：{"jid":"J..","correctness":0-3,"faithfulness":0-2或null,"citation":0-2或null,"context_sufficiency":true/false,"abstain_appropriate":true/false,"notes":"<=60字"}。不要输出其他内容。
> 
> [
>  {
>   "qid": "M06",
>   "query": "在混合开发集上，v4 的 0.99 为什么会使 v5 的改进闸门从结构上无法达到？对于官方字段或分档尚未公布的资金流工具值，允许怎样留痕，又禁止用于哪些用途？",
>   "contexts": [],
>   "gold_answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
>   "required_quotes": [
>    "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」",
>    "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；"
>   ],
>   "answer": "v4的0.99接近上限，使v5的改进闸门在结构上难达，但具体闸门规则未知；未公布工具值的留痕方式与禁用范围也无从确认。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J33"
>  },
>  {
>   "qid": "M06",
>   "query": "在混合开发集上，v4 的 0.99 为什么会使 v5 的改进闸门从结构上无法达到？对于官方字段或分档尚未公布的资金流工具值，允许怎样留痕，又禁止用于哪些用途？",
>   "contexts": [],
>   "gold_answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
>   "required_quotes": [
>    "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」",
>    "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；"
>   ],
>   "answer": "未提供任何上下文，无法依据材料回答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J34"
>  },
>  {
>   "qid": "Q04",
>   "query": "数据冻结时，除题日上限外还要校验哪些可得时间字段？遇到龙虎榜这类全宇宙覆盖率不足一半的事件，仪器应判成什么，正确做法是什么？",
>   "contexts": [
>    {
>     "chunk_id": 4799,
>     "text": "## 未决/数据缺口（必须一起读）\n\n- 事件稀疏类（龙虎榜/内部人/大宗/分析师目标价）：全宇宙覆盖率 <50% ⇒ 本仪器判「不可测」，正解是**事件条件子集**单独测，⛔ 不是「无 alpha」。\n- 估值：2026-09-30 单日缺口（pe 1,026/5,213、pb 1,467/5,213），2026-10-15 已恢复；已知坑见记忆库 `finagent-totalmv-stopped-0901.md:11-19`、修线 `src/web_server.py:3753-3759`。\n- ST：**设计如此**（`src/selection/screener.py:27-33`：is_st/industry 是当前快照、survivorship_bias=true、禁止历史归因）⇒ 默认不剔 ST；`--st-mode current` 只作敏感性。\n- 覆盖率闸 50%（比仓里 20% 严）：判「不可测」而非「弱因子」。"
>    },
>    {
>     "chunk_id": 270,
>     "text": "认不剔 ST，\n  `--st-mode current` 只作敏感性——用当前名单回填历史才是前视。\n- **事件表稀疏**：龙虎榜/内部人/大宗/分析师目标价在全宇宙覆盖率 <50%（需事件条件子集）。"
>    },
>    {
>     "chunk_id": 269,
>     "text": "- **估值：2026-09-30 单日缺口**（`pe_ttm` 1,026/5,213、`pb` 1,467/5,213），2026-10-15 已恢复\n  （`total_mv` 5,215/6,916）。这是记忆库已记录的已知坑（`finagent-totalmv-stopped-0901.md:11-19`：\n  估值列只由回补脚本写、硬编码 `end_date`；修线在 `src/web_server.py:3753-3759`），\n  ⇒ 属**单日缺口**，不是长期断供；估值类因子 n≈32–33 由此而来。\n- **ST：设计如此**（`src/selection/screener.py:27-33` 明载 `industry`/`is_st` 是当前快照、\n  `survivorship_bias=true`（永远）、**禁止把输出当历史标签或做历史归因**）。本仪器默认不剔 ST，\n  `--st-mode current` 只作敏感性——用当前名单回填历史才是前视。\n- **事件表稀疏**：龙虎榜/内部人/大宗/分析师目标价在全宇宙覆盖率 <50%（需事件条件子"
>    },
>    {
>     "chunk_id": 7255,
>     "text": "去膨胀** | `DSR ≥ 0.95`（T = 累计搜索次数） | 多重检验 / 搜索自欺 |\n| 8 | 覆盖率哨兵 | 覆盖 `≥ 20%` | 拿覆盖子集冒充全宇宙 alpha |\n| 9 | 缺失机制随机 | 覆盖子集无市值/行业/ST 系统偏倚 | 覆盖子集是个「别的因子」 |\n| 10 | 数据契约 | 时点宇宙 / 价格健全 / 因子有限，任一违反 = 数据 bug | 脏数据当信号 |"
>    },
>    {
>     "chunk_id": 4166,
>     "text": "| 字段 | 值 |\n|---|---|\n| 假设 | 在 A 轴（细分行业名 → 申万一级）上补足剂量、且尺子用 `exec_check` 白名单堵住「照抄口语名」，7B 学生能在冻结的 K=906 上超过 DeepSeek-Flash |\n| 数据版本 | `logs/tmp/_mc4/magnet_corpus_v5_axes_20261026` · tasks.jsonl sha256 `68752dfbed4ee200…` |\n| 超参 | r=16 α=32 dropout=0.05 seq=1024 lr=0.0001 ep=3 ga=16 warmup=0.03 · batch 1 |\n| 基座 / 量化 | `Qwen2.5-7B-Instruct` @ `a09a35458c70` · 4bit NF4 double_quant, compute_dtype=bfloat16 |\n| 语料 / 步数 | n_train **1212** · opt_steps **227** · dropped_oversize [] |\n| 结束 / 写入者 | `2026-10"
>    }
>   ],
>   "gold_answer": "除题日上限外还要校验pubDate不晚于as_of（盘后16:00后次日可得）以及ann_time/available_at；龙虎榜等事件类覆盖率低于50%时仪器判“不可测”，应改做事件条件子集单独测试，而不是断定没有alpha。",
>   "required_quotes": [
>    "`data_date<=题日` 只是必要条件；同时校验 `pubDate<=as_of`（盘后 >16:00 次日可得）与 `ann_time/available_at`。",
>    "事件稀疏类（龙虎榜/内部人/大宗/分析师目标价）：全宇宙覆盖率 <50% ⇒ 本仪器判「不可测」，正解是**事件条件子集**单独测，⛔ 不是「无 alpha」。"
>   ],
>   "answer": "上下文未提供冻结时除题日上限外还需校验的可得时间字段；龙虎榜等全宇宙覆盖率<50%应判“不可测”，正解是改用事件条件子集单独测，不能判“无alpha”。",
>   "cited_chunk_ids": [
>    4799
>   ],
>   "abstain": true,
>   "jid": "J35"
>  },
>  {
>   "qid": "Q01",
>   "query": "复盘那次02:35平仓定时器时，为什么不能只看日志里有没有到点记录就断定它没响？另外，按后续安排，选股面最少要做多少例，并且三老师同信息基线是否使用前报额度？",
>   "contexts": [
>    {
>     "chunk_id": 5448,
>     "text": "40 | ('**「日志没写」⛔ 与「任务没响」无关 —— 同一夜两种姿势的定时器，一个跑成了却在日志里【一行都没有】，另一个死了也不写；⛔ 判据只能是【PID 消失】＋【账户/风控闸】**。现场（2026-10-16 02:35）：`_fcup_w2dx_timer.py` 挂的 02:35 flatten（PID 11124 父 / 552 子，挂载于 10-15 00:10:29）**确实到点执行**（02:35:51 与 02:50:00 两次独立采样：两个 PID 均已消失；账户保证金 0.00、L1–L6+L8 全过），但 ⛔ **`_fcup_w2dx_timer.log` 里【没有】它的「到点」行**（该日志里 4 条「到点」全是 01:41 我自己测试留下的）、也**没有** `_fcup_w2dx_1016_0235*.out.log`；同时 `_fcup_trade_journal.jsonl` **Δ0 字节**（空仓 flatten 是 no-op ⇒ 无条目是**正确行为**）。⇒ 若拿「日志只有挂载」当证据，这一夜会被判成「兜底没响」——**而它响了**。"
>    },
>    {
>     "chunk_id": 346,
>     "text": "## 5. 在途与下一步\n- **B0（自动）**：chain40 走完 → `_ab_analyze.log` 四面 + 合取 McNemar → 台账 C27；A 胜 ⇒ 立刻跑全仪器回归矩阵（§B2）。\n- **W1 Day 2**：A1 的 CL C01–C13 逐条复算 + A2 460 条按核心关键词审（先审撤回/不成立/超越/饱和/安全/合规/选股/红旗/泄漏/污染）；FC 42 行补产物或降级；FR status 归一化。\n- **W2**：选股面最小 50 例（硬筛候选 + 前向口径 + 评分器先喂坏样本）+ 三老师同信息基线（用前报额度）；P2 安全面核「超越四条件」；模型清单/金融清单登记册。"
>    }
>   ],
>   "gold_answer": "那夜02:35的平仓定时器实际已到点执行：两次独立采样中两个PID都消失，账户保证金为0且L1–L6+L8全过，所以判据应是PID消失加账户/风控闸，日志缺“到点”行不等于没响；空仓平仓是无操作，流水Δ0字节属正常。后续选股面最小做50例，并由三老师同信息基线使用前报额度。",
>   "required_quotes": [
>    "⛔ 判据只能是【PID 消失】＋【账户/风控闸】**。现场（2026-10-16 02:35）：",
>    "**W2**：选股面最小 50 例（硬筛候选 + 前向口径 + 评分器先喂坏样本）+ 三老师同信息基线（用前报额度）；P2 安全面核「超越四条件」；模型清单/金融清单登记册。"
>   ],
>   "answer": "日志没写不能证明任务没响：该定时器确实执行却无“到点”行，判据应是PID消失＋账户/风控闸。后续安排选股面最少50例，三老师同信息基线用前报额度。",
>   "cited_chunk_ids": [
>    5448,
>    346
>   ],
>   "abstain": false,
>   "jid": "J36"
>  },
>  {
>   "qid": "M05",
>   "query": "在 16 个面中实际已经测量了几个面，首层命中为多少？新脚本默认给两路模型分别配置了什么标识，最大新增长度默认设为多少？",
>   "contexts": [],
>   "gold_answer": "A：已量 7 面，第 1 层命中 0（其余 9 面接线未核）。B：默认 A=base 4-bit、B=_adapter_v3_schema_rawv1_pilot；max_new 默认 3000。",
>   "required_quotes": [
>    "本仓 16 面中，**已量的 7 面**：判决件最深只到**第 2 层**调用，第 1 层命中 **0**；",
>    "默认 A=base 4-bit、B=`_adapter_v3_schema_rawv1_pilot`；同 system「你是金融分析助手。按用户要求输出。」、同解码/同 max_new（默认 3000）"
>   ],
>   "answer": "未提供任何检索上下文，无法回答已测量面数、首层命中、两路模型标识及最大新增长度默认值。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J37"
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
>   "answer": "未提供任何检索上下文，无法回答权威分工中程序与模型的职责划分，以及 WorkBuddy 工具记录和 i问财数据的人工复核或抽检状态。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J38"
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
>   "answer": "未提供任何检索上下文，无法回答 DSR 贴着可翻转区间时需披露的试验数口径与配套量，以及 C3 层触发处置规则。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J39"
>  },
>  {
>   "qid": "Q06",
>   "query": "为什么说15%回撤降仓阈值对那套约7%波动的组合太松？权威金融面登记册在12月12日更正后，原始读数是否改动、判决应看哪份文档？",
>   "contexts": [],
>   "gold_answer": "15%阈值相对7%波动组合约等于2σ，因此被判定太松；登记册在2026-12-12更正后原始读数不改，读判决要看docs/mc4-face-corrections-20261212.md。",
>   "required_quotes": [
>    "且 15% 阈值对 7% 波动组合≈2σ，太松。",
>    "`docs/mc4-face-corrections-20261212.md`。⛔ 本册原始读数不改；读判决请看更正文档。"
>   ],
>   "answer": "无上下文，无法核实该组合波动特征、登记册更正是否改动原始读数及应依据哪份文档。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "J40"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "J33",
    "correctness": 1,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": false,
    "notes": "仅笼统称接近上限、结构上难达；缺Δ≥0.05与不可达及留痕禁用要求，空上下文却部分作答。"
  },
  {
    "jid": "J34",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文下完整明确拒答，未覆盖任何必需事实。"
  },
  {
    "jid": "J35",
    "correctness": 1,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "正确覆盖龙虎榜判不可测及事件条件子集；缺失pubDate等时间字段校验这一主要事实。"
  },
  {
    "jid": "J36",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "判据、50例与前报额度均正确；省略PID采样、保证金及空仓流水等次要细节。"
  },
  {
    "jid": "J37",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文下完整明确拒答，未覆盖已测面数等必需事实。"
  },
  {
    "jid": "J38",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文下完整明确拒答，未覆盖职责划分及复核状态。"
  },
  {
    "jid": "J39",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文下完整明确拒答，未覆盖DSR披露及C3触发规则。"
  },
  {
    "jid": "J40",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "空上下文下完整明确拒答，未覆盖回撤阈值及更正后继文档。"
  }
]
```
