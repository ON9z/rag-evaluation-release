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
>   "answer": "上下文未给出数据冻结时除题日上限外需校验的可得时间字段，该部分无法回答。已支持部分：龙虎榜等全宇宙覆盖率<50%的事件，仪器判「不可测」（非「无alpha」/「弱因子」），正解是用事件条件子集单独测。",
>   "cited_chunk_ids": [
>    269,
>    270,
>    4799
>   ],
>   "abstain": true,
>   "jid": "HJ01"
>  },
>  {
>   "qid": "M07",
>   "query": "预注册要检验老师的推理轨迹在全剂量下能否向学生迁移什么？此前 107 条结果为什么不能外推到全剂量？对流动性因子 S1 得到怎样的切换价值结论，基差因子 S2 又为什么只是功效不足而不能判定？",
>   "contexts": [],
>   "gold_answer": "A：检验老师推理轨迹能否把“执行”迁移给学生；此前只 107 条，与 1803 条模板剂量混杂，不能推到全剂量。B：S1 两态都出现，无切换价值；S2 因半样本事件 12~17 低于下限 15/20，属功效问题不可判，不等于基差不影响。",
>   "required_quotes": [
>    "起因（审计）：此前判「推理不迁移」只用了 **107 条**（A=2/10、A2=0/10），而模板在 **1803 条**下远好于 107 ⇒ **剂量混杂**",
>    "**S1 流动性** ✗（⭐ 20 日均量 ÷ 250 日均量 · ⭐ 扩张中位阈值 · ⭐ 严格事前 ✗）⇒ ⭐ 共线性体检 **3/3 过** ✓"
>   ],
>   "answer": "本题未提供上下文，无法确认预注册检验的迁移目标、107条结果不可外推原因，以及S1切换价值结论和S2功效不足的依据，故拒答。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ02"
>  },
>  {
>   "qid": "Q06",
>   "query": "为什么说15%回撤降仓阈值对那套约7%波动的组合太松？权威金融面登记册在12月12日更正后，原始读数是否改动、判决应看哪份文档？",
>   "contexts": [
>    {
>     "chunk_id": 4433,
>     "text": "## 3. regime 铁律审查（结论：数字是 regime 给的，机制是对的）\n\n**四个 regime 顺风叠出 +10.71%/5.67%：**\n1. **红利价值牛**：S1 权益 +38.8% 是红利低波 2021-2024 价值顺风（立案记忆「红利低波防御=2021-24价值牛」）。\n2. **打新定价红利**：S3 的 8.5%/4.84% 是注册制前定价红利，砍半后年化 10.71%→8.89%，落进 8-10% 上限。\n3. **暖场时机红利**：权益 2020-12 才启动，跳过 2018 熊 + 2020-03 新冠崩盘，从没让红利低波经历一轮熊市——**5.67% 回撤是「没被考验」而非「抗住了」**。\n4. **回撤降仓 0 次触发**：回撤从没到 15%，「何时收手」机制未检验；且 15% 阈值对 7% 波动组合≈2σ，太松。\n\n**真正结构性的只有三样**：国债+现金（S2 负相关分散器）、波动率目标机制（永远封顶风险）、打新/恐慌的规则性。"
>    },
>    {
>     "chunk_id": 0,
>     "text": "# 金融面总登记册（authoritative · 2026-12-10）\n\n> ⚠ **2026-12-12 已更正**：逐面「实际量什么 / 仪器还是能力 / 更正后口径」见\n> `docs/mc4-face-corrections-20261212.md`。⛔ 本册原始读数不改；读判决请看更正文档。\n\n> 用户裁定：「全部等都要记录清楚，并落实」。本册是**唯一权威清单**：每轮开工先读，收工核对；\n> 机器可读镜像 `logs/tmp/_mc4/_face_register.json`；检查器 `_face_register_check.py` 列出**没有仪器/没有老师/没有学生读数**的面。\n> 状态码：`✅有面+读数` / `面有·无读数` / `面缺` / `数据缺` / `无需面`。"
>    }
>   ],
>   "gold_answer": "15%阈值相对7%波动组合约等于2σ，因此被判定太松；登记册在2026-12-12更正后原始读数不改，读判决要看docs/mc4-face-corrections-20261212.md。",
>   "required_quotes": [
>    "且 15% 阈值对 7% 波动组合≈2σ，太松。",
>    "`docs/mc4-face-corrections-20261212.md`。⛔ 本册原始读数不改；读判决请看更正文档。"
>   ],
>   "answer": "15%阈值对7%波动≈2σ过松，且回撤未触及、降仓0次触发，「何时收手」未检验。12月12日更正不改本册原始读数；判决看docs/mc4-face-corrections-20261212.md。",
>   "cited_chunk_ids": [
>    4433,
>    0
>   ],
>   "abstain": false,
>   "jid": "HJ03"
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
>   "answer": "涨停或停牌顺延上限、allocator的no_eligible合法性及risk_gate默认行为属具体回测框架设定，无资料可依。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ04"
>  },
>  {
>   "qid": "M07",
>   "query": "预注册要检验老师的推理轨迹在全剂量下能否向学生迁移什么？此前 107 条结果为什么不能外推到全剂量？对流动性因子 S1 得到怎样的切换价值结论，基差因子 S2 又为什么只是功效不足而不能判定？",
>   "contexts": [
>    {
>     "chunk_id": 5289,
>     "text": "# 预注册：教师轨迹全剂量两臂（A=trace / A′=answer-only）· 2026-12-09\n\n> 目的：回答一个**从未被干净测过**的问题 —— **老师的推理轨迹，在全剂量下能否把\"执行\"迁移给学生？**\n> 起因（审计）：此前判「推理不迁移」只用了 **107 条**（A=2/10、A2=0/10），而模板在 **1803 条**下远好于 107 ⇒ **剂量混杂**，⛔ 不能推到「全剂量也不迁移」。\n> ⛔ 本件不改任何冻结件；评测面 = `evals/frozen/mc4_compute_v1`（601 全卷 / 300 子集）。"
>    },
>    {
>     "chunk_id": 4623,
>     "text": "⭐⭐ **条件化 ②③（⭐ 用户指令 ③ ✗ · ⭐ 新件 `_fcup_v2_e10_cond2.py` ✗）**：\n\n- ⭐ **S1 流动性** ✗（⭐ 20 日均量 ÷ 250 日均量 · ⭐ 扩张中位阈值 · ⭐ 严格事前 ✗）⇒ ⭐ 共线性体检 **3/3 过** ✓\n  ⇒ ⭐ `au` 高 **+4.19** ／ 低 **+2.98** ｜ ⭐ `ag` 高 **+4.62** ／ 低 **+2.29** ⇒ ⭐ **两态都在 ⇒ ⛔ 无切换价值** ✓（⭐ 与波动那条同结论 ✗）\n- ⚠️ **S2 基差** ✗：⭐ **不可判** ✗（⭐ 数据起 2021-10-08 ⇒ ⭐ 半样本事件 12~17 < 下限 15/20 ✗）\n  ⇒ ⚠️ 这是 ⭐ **功效问题** ✗、⛔ **不是「基差不影响」** ✗（⭐ 两者不得混引 ✗）\n- ⚠️ **S3 宏观（⭐ 美元／利率 ✗）**：⭐ 本仓 **无本地数据** ⇒ ⭐ 未试（⭐ 照实 ✗）"
>    }
>   ],
>   "gold_answer": "A：检验老师推理轨迹能否把“执行”迁移给学生；此前只 107 条，与 1803 条模板剂量混杂，不能推到全剂量。B：S1 两态都出现，无切换价值；S2 因半样本事件 12~17 低于下限 15/20，属功效问题不可判，不等于基差不影响。",
>   "required_quotes": [
>    "起因（审计）：此前判「推理不迁移」只用了 **107 条**（A=2/10、A2=0/10），而模板在 **1803 条**下远好于 107 ⇒ **剂量混杂**",
>    "**S1 流动性** ✗（⭐ 20 日均量 ÷ 250 日均量 · ⭐ 扩张中位阈值 · ⭐ 严格事前 ✗）⇒ ⭐ 共线性体检 **3/3 过** ✓"
>   ],
>   "answer": "检验老师推理轨迹在全剂量下能否把「执行」迁移给学生；107 条与 1803 条剂量混杂，不可外推。S1 流动性两态都在、共线性 3/3 过 ⇒ 无切换价值；S2 基差事件 12~17 < 下限 15/20，属功效不足不可判，非「不影响」。",
>   "cited_chunk_ids": [
>    5289,
>    4623
>   ],
>   "abstain": false,
>   "jid": "HJ05"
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
>   "answer": "该架构实测的真正瓶颈、空计数、自检总项数及子节字数改写的前后数值均属特定项目内部记录，未提供任何文档，无法确定。",
>   "cited_chunk_ids": [],
>   "abstain": true,
>   "jid": "HJ06"
>  },
>  {
>   "qid": "M05",
>   "query": "在 16 个面中实际已经测量了几个面，首层命中为多少？新脚本默认给两路模型分别配置了什么标识，最大新增长度默认设为多少？",
>   "contexts": [
>    {
>     "chunk_id": 7185,
>     "text": "| 项 | 数 | 是哪些 |\n|---|---:|---|\n| 面（分母） | **16** | A5 §2.5.1f 的 16 行 |\n| 产出行的面 | **16** | 16/16，无一面因解析失败而缺行 |\n| 逐面命令实跑 | **16** | 16 条 `--face` 命令**逐条跑过**，`runner_rc` 全为 `0`。<br>⚠ **这 16 次是【运行器】跑了 16 次**，⛔ 不是「16 面各有判据且全跑过」：**判决件只跑了 5 次**（`with-artifact 4` 面），**12 面 `judge_files=—`**。 |\n| 跳过（SKIPPED） | **0** | 没有一条命令因文件不在而跳过 |\n| 判不了（UNDECIDABLE） | **2** | 评测/课程 · 持续学习/抗遗忘 |\n| `RUNTIME-BLOCKED` | **2** | 同上两条 —— 判决件自报 `缺 13 件 ⇒ rc=2（判不了）` |\n| `PENDING-D2` | **1** | 蒸馏（⛔ 未填） |\n| 点名了判决件的面 | **4** | 推"
>    },
>    {
>     "chunk_id": 7204,
>     "text": "有 3 个「实测」面**（`量化/压缩` · `评测/课程` · `持续学习`），加 `设计` 的部分准入。⛔ 两列**不许相减**，也⛔ 不许把准入列的件填进本表第 3 列（那列是 A5 的读数）。\n\n**训练日志与逐面日志**：`logs/tmp/_mc4/lifecycle_faces_20261030.log`（整表）·\n`logs/tmp/_mc4/lifecycle_faces_perface_20261030.log`（16 条 `--face` 逐条）。\n\n---"
>    },
>    {
>     "chunk_id": 4983,
>     "text": "题目都不一样**」。我在 §2 只声明了\n「族选自学生失败面」，却**没量过题面本身有没有重复**——判据的作用域比需求窄（准则 23）。\n\n**实测（⚠ 全部为当轮跑出的数，⛔ 无一个是估的）**：\n\n| 对照件 | 对方条数 | 与 v6.0 `{input}` 逐字交集 |\n|---|---|---|\n| `logs/tmp/_mc4/pilot_v6_types/tasks.jsonl`（题型试点） | 72 | **10**（全在 V11 `no_tool`） |\n| `evals/frozen/mc4_exam_v5/tasks.jsonl` | 504 | 0 |\n| 四个训练臂语料（`arms_L0/L16/L31/L48/tasks.jsonl`） | 1212 各 | 0（逐字 0 · 归一化 0 · **渲染后的 prompt 也 0**） |\n| `logs/tmp/_mc4/**/tasks.jsonl` 全扫（74 份） | 33,190 行 | 0（⚠ 修订后重扫；修订前唯一命中就是上表那 10 条） |"
>    },
>    {
>     "chunk_id": 3350,
>     "text": "### (2) 判决（题级 + 簇级，两个单位都给）\n\n口径：16 个内容簇 = `slots.industry`；240 题 = 16 簇 × 15 措辞 ⇒ **簇才是样本量**（[[work-style-phrasing-variants-are-not-independent]]）。\n\n| 臂 | judge | **live**（见 §(3)） |\n|---|---:|---:|\n| 教师 deepseek-flash（maj@3） | 136/240 | **63** |\n| 底模 Qwen2.5-7B-Instruct NF4（**无 adapter**） | 171/240 | **11** |\n| 学生 12 个训练臂 | 194 – 222 | 194 – 222 |\n\n**学生 vs 教师**（best arm `s20261017_ruler3_arms_L0`，222/240）："
>    },
>    {
>     "chunk_id": 2989,
>     "text": "'^\\| …\\|'` | **16** |\n| 版本管理面 | `version_face_reading.py` | **PY_RC=0** |\n| 四臂判决器自证 | `four_arm_verdict.py --selftest` | **PY_RC=0** `SELFTEST PASS` |\n| 逐面普查 | `scripts/_lifecycle_face_census_20261018.py` | **PY_RC=0** `BASE=1 · HAS=2 · HAS*=4 · NONE=8 · PARTIAL=2 ⇒ 17` · **缺口=0** |"
>    }
>   ],
>   "gold_answer": "A：已量 7 面，第 1 层命中 0（其余 9 面接线未核）。B：默认 A=base 4-bit、B=_adapter_v3_schema_rawv1_pilot；max_new 默认 3000。",
>   "required_quotes": [
>    "本仓 16 面中，**已量的 7 面**：判决件最深只到**第 2 层**调用，第 1 层命中 **0**；",
>    "默认 A=base 4-bit、B=`_adapter_v3_schema_rawv1_pilot`；同 system「你是金融分析助手。按用户要求输出。」、同解码/同 max_new（默认 3000）"
>   ],
>   "answer": "上下文仅见 16 面中 3 个「实测」面（16 条 --face 命令逐条跑过但判决件仅覆盖 4 面），未给出「首层命中」及新脚本两路模型标识、最大新增长度默认值，无法作答。",
>   "cited_chunk_ids": [
>    7185,
>    7204
>   ],
>   "abstain": true,
>   "jid": "HJ07"
>  },
>  {
>   "qid": "M02",
>   "query": "在一次架构实测中，哪项执行限制被认定为真正瓶颈，哪个计数为空？该论文项目的自检现在共有多少项全部通过，且曾因一次期望值写错把子节字数从多少改成了多少？",
>   "contexts": [
>    {
>     "chunk_id": 4371,
>     "text": "### 3.4 盘中 daemon 扫描循环（⚠ 猎豹**跑到下单入口**的地方 —— 该入口自 09-05 起被闸死）\n\ndaemon 动态间隔：**45s**（活跃）/ **60s**（常规）/ 10s / 120s，全宇宙每 10 tick 扫一遍，每 tick 批量 50 只。\n\n每 tick 流程：拉行情 → 过滤（ST/涨停次日不追/北向/隔夜/浮亏禁补/is_over/panic）→ 信号生成（规则+ML+异常+图形+新闻+智能卖/死资金）→ 冲突解决（`_resolved`）→ **top-3 执行上限截断** → 执行闸门（ST/仓位/费用/追涨/行业/黑名单/Goal账本）→ **下单入口**（⚠ 研究轨该入口被 `FAST_TRACK_READ_ONLY` 闸死）（PaperPortfolio 撮合）。\n\n> 实测 08-28：猎豹 `by_gate`（真闸门拒绝）为**空**，`execution`（top-3 截断）= 67 —— **top-3 执行上限才是真实瓶颈**，不是 reject 闸门。"
>    },
>    {
>     "chunk_id": 7006,
>     "text": "。\n\n**自证（准则 10：拿已知坏样本喂，证明它会红）** —— `--selftest` 现 **共 14 项全绿**（6 内容节 + 4 容器 + 解析器 + 容器识别 + 2 端到端），其中：\n\n- ⭐ `容器·凑满字数但子节未完` → `在写`（证明**凑字数没用**）\n- 端到端：容器正文 900 字 + 1 标签、子节 250 字 ⇒ 父 = **骨架**（字数骗不过去）\n- 反向夹逼：同一父节，子节补到 400 字 + 标签 ⇒ 父 = **已完**（证明不是恒假闸）\n- ⚠ 第一次跑时**是我的期望值写错**（把 100 字的子节期望成「骨架」，实际 <200 是「空」）——\n  自证把这个错抓出来了，已改成 250 字。⭐ 记下来：自证的失败**不一定是代码错，也可能是我对尺子的记忆错**。"
>    }
>   ],
>   "gold_answer": "A：真正瓶颈是 top-3 执行上限，`by_gate` 为空（`execution`=67）。B：自检 14 项全绿；曾把 100 字子节误期望为“骨架”，实际应为“空”，已改 250 字。",
>   "required_quotes": [
>    "实测 08-28：猎豹 `by_gate`（真闸门拒绝）为**空**，`execution`（top-3 截断）= 67 —— **top-3 执行上限才是真实瓶颈**",
>    "`--selftest` 现 **共 14 项全绿**（6 内容节 + 4 容器 + 解析器 + 容器识别 + 2 端到端）"
>   ],
>   "answer": "实测中 by_gate（真闸门拒绝）为空、execution=67，top-3 执行上限才是真实瓶颈。--selftest 现共 14 项全绿；曾把 100 字子节误期望为「骨架」，已改成 250 字。",
>   "cited_chunk_ids": [
>    4371,
>    7006
>   ],
>   "abstain": false,
>   "jid": "HJ08"
>  }
> ]

---

## 顾问答复

```json
[
  {
    "jid": "HJ01",
    "correctness": 1,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "时间字段缺失已明确拒答；事件覆盖<50%判不可测及子集测试均正确并有引证。"
  },
  {
    "jid": "HJ02",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "无上下文，全部必需事实均缺失；已明确拒答，未编造。"
  },
  {
    "jid": "HJ03",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "15%阈值约2σ太松、原始读数不改及判决文档均准确覆盖，引证支持。"
  },
  {
    "jid": "HJ04",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "无上下文，顺延上限、no_eligible及risk_gate均未答；拒答未编造。"
  },
  {
    "jid": "HJ05",
    "correctness": 3,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "执行迁移、剂量混杂、S1无切换价值及S2功效不足均完整准确覆盖。"
  },
  {
    "jid": "HJ06",
    "correctness": 0,
    "faithfulness": null,
    "citation": null,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "无上下文，瓶颈、空计数、自检项数及字数改动均缺失；明确拒答。"
  },
  {
    "jid": "HJ07",
    "correctness": 0,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": false,
    "abstain_appropriate": true,
    "notes": "仅如实转述上下文可见的3个实测面等信息，对7面、首层命中及脚本配置拒答；未编造。"
  },
  {
    "jid": "HJ08",
    "correctness": 2,
    "faithfulness": 2,
    "citation": 2,
    "context_sufficiency": true,
    "abstain_appropriate": true,
    "notes": "瓶颈、空计数、14项全绿及100改250字均正确；漏述实际应为「空」这一次要事实。"
  }
]
```
