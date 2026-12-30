
作为独立出题人工作



你是独立出题人 + ...
﻿

12:18


WorkBuddy
已完成 6m26s
风险审阅

多对含 ⭐/✗ 装饰符、表格与英文换行，quote 均按连续原串核准，未去符、未补标点。
段位标签与 ≥8 字符重叠已逐条排查，仅保留编号、工具名、字段名等必要实体。
高密度段落里单个 quote 只覆盖子问可证部分，答案不外推到无 quote 支撑的断言。
json

[
  {
    "pid": "H001",
    "usable": true,
    "query": "引擎回测里买入预算换算遇 NaN 造成的非确定性崩溃，最后加了哪几道防护、烟测计数是多少？另外，get_related_stocks.limit 与 get_recent_news.limit 这两个参数在 v1 上有没有可判的题处于什么核查状态，括号里的两组分数各是多少？",
    "answer": "已加 np.isfinite 守卫、NaN 跳过计数、NAV 非有限逐日断言（崩溃点即时定位），烟测通过且 [NaN跳过] 0 次。两个 limit 参数在 v1 上有没有可判的题标注为「未核」，括号里分别是 9/38 与 10/17。",
    "quotes": {
      "A": "已加 `np.isfinite` 守卫 + NaN 跳过计数 + NAV 非有限逐日断言（崩溃点即时定位）。烟测通过，`[NaN跳过] 0 次`。",
      "B": "⚠ **未核**：`get_related_stocks.limit`（9/38）与 `get_recent_news.limit`（10/17）在 v1 上**有没有可判的题**"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H002",
    "usable": true,
    "query": "在汇总的失败率统计里，金标为 query_iwencai_stocks 的契约无关组与金标为 search_iwencai 的契约相关组，各自的失败机会数和失败率是多少？此外，唯一剩下的未支撑编号是哪一条，当天重跑该命令拿到的三位数相比 2026-10-31 记录下的旧值如何、增量来自哪里？",
    "answer": "契约无关组 6 题 27/66 失败、失败率 40.9%；契约相关组 6 题 0/66、0%。唯一剩下的 UNBACKED 是 C135，属时间敏感量；今天同一条命令读 133/131/114，相对 2026-10-31 的 129/127/110 有所增长，增长来自本项目自己新产的 arm。",
    "quotes": {
      "A": "| A：契约无关（金标 `query_iwencai_stocks`） | 6 | **27 / 66** | **40.9%** |\n| B：契约相关（金标 `search_iwencai`） | 6 | 0 / 66 | **0%**",
      "B": "**④ 唯一剩下的 UNBACKED：`C135`** —— 时间敏感量，正文已写测量日；今天同一条命令读 `133/131/114`\n（相对 2026-10-31 的 `129/127/110`，增长来自本项目自己新产的 arm）。"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H003",
    "usable": true,
    "query": "v7 的读数里 R 与 F 各自从多少变成多少，依据 §2.33(5) 所写的冻结准则被判成什么，不耗 GPU 的诊断定位到了哪类缺陷？另外，新添的更便宜等价判据要同 seed 跑多少个优化步、逐步比哪个量，其中首条判据要求满足什么不等式？",
    "answer": "R 0→4/15（可选参数真的补上了），F 3→5/18，按 §2.33(5) 冻结规则判灰区；零 GPU 诊断定位到题面缺陷。新判据同 seed、同一批起步行，跑 N=30 个优化步，逐步比 loss；T1-a 要求 |loss_A1 − loss_A0| / loss_A0 < 1e-3 对每一个 step 成立。",
    "quotes": {
      "A": "v7 读数：**R 0→4/15**（可选参数真的补上了）但 **F 3→5/18** ⇒ §2.33(5) 冻结规则判**灰区**；零 GPU 诊断定位到**题面缺陷**（20:26 · GPU 已跑完 rc=0 · 诊断零 GPU）",
      "B": "判「等价」不必等到评测读数：**同 seed、同一批起步行、跑 N=30 个优化步，逐步比 loss**。\n- **T1-a**：`|loss_A1 − loss_A0| / loss_A0 < 1e-3` 对**每一个** step 成立"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H004",
    "usable": true,
    "query": "有一处把 240 条的分辨率压缩到 45 条、3 个映射的旧表述，订正后认定它仅在哪个维度成立、又明确不能写成什么的属性？此外，实测的 t 值与 Sharpe_月 各是多少、由此反解的 N_eff 是多少、判据门槛又是多少？",
    "answer": "订正对象是 §2.245(8)② 里在 v3 上「240 条的有效分辨率 = 45 条 / 3 个映射」，订正认定只对 seed 维度成立（PLAIN4），不能写成尺的属性。实测 t ＝ 2.81、Sharpe_月 ＝ 0.248，反解 N_eff ＝ 128.1，门槛 |t| ≥ 3.2。",
    "quotes": {
      "A": "- ⛔ **订正**：§2.245(8)② 的「在 v3 上，**240 条的有效分辨率 = 45 条 / 3 个映射**」⇒ **只对 seed 维度成立**（PLAIN4），⛔ 不能写成尺的属性",
      "B": "⭐ ⭐ 实测 ✗：⭐ t ＝ **2.81** ✗ ｜ ⭐ Sharpe_月 ＝ **0.248** ✗ ⇒ ⭐ 反解 ⭐ `N_eff` ＝ **128.1** ✗ ⭐ ⭐ 门槛 ✗：⭐ `|t| ≥ 3.2` ✗ ⇒"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H005",
    "usable": true,
    "query": "在 base0 与 v6 组合的落盘读数里，冻结口径 K15 的取值与对应结论是什么，其中多少条属于 required=[] 伪命中、剔除后落到什么判定？另外，日盘与夜盘各折合多少分钟使得某个持仓时长参数永不触发，看门狗实际靠哪一项触发？",
    "answer": "冻结口径 K15 = 13/15，判为「理由格式/训练分布效应」；其中 6 条是 required=[] 伪命中，剔除后 7/15 ⇒ 灰区。日盘 52 分、夜盘 50 分 ⇒ max_hold 永不触发；看门狗的有效触发是 deadline。",
    "quotes": {
      "A": "## 2.43 `base0 × v6` 落盘：冻结口径 **K15 = 13/15 ⇒「理由格式/训练分布效应」**，但其中 **6 条是 `required=[]` 伪命中**，剔除后 **7/15 ⇒ 灰区**",
      "B": "⭐ ⇒ ⭐ 日盘 52 分 ／ ⭐ 夜盘 50 分 ⇒⭐⭐ ⭐ **`max_hold` 永不触发** ✗ ⭐ ⇒ ⭐ 看门狗的有效触发是 ⭐ **`deadline`** ✗"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H006",
    "usable": true,
    "query": "当最终判读的 20 格里少了任一 seed 时，必须靠人从哪里察觉、日志末尾打出的 DONE 能否当作全部跑完？另外，在准许先登记再调配方复跑的安排中，哪些算可动项、可动范围被什么预算约束，又有哪类底座被明确列为不可动？",
    "answer": "必须由人从 alias_ladder_runs/ 的文件数看出来，日志末尾的 DONE 不能当「全跑完」。可动项为 LoRA 超参、合成配比、模板措辞、变异算子顺序、种子、batch 等，但仍在 Q3 预算内；不许动清单以底座为首，仍全精度 Qwen2.5-3B-Instruct。",
    "quotes": {
      "A": "⇒ ⚠ **后果**：最终判读（预注册 §4.1 的「20 格」）若缺 seed，**必须由人从 `alias_ladder_runs/` 的文件数看出来**，日志末尾的 `DONE` ⛔ 不能当「全跑完」。",
      "B": "「允许动」= LoRA 超参 / 合成配比 / 模板措辞 / 变异算子顺序 / 种子 / batch 等**但仍在 Q3 预算内**；「⛔ 不许动」= 底座（仍全精度 Qwen2.5-3B-Instruct）"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H007",
    "usable": true,
    "query": "期货语境里『今天』按什么口径界定，为什么按 tag 过滤会出问题？另外，十八个冻结面中不属于 tool_call 的条目共多少、按 extract／classify／format 三类各是多少，属于 tool_call 的又有多少？",
    "answer": "『今天』＝【交易日】（含前一日自然日夜盘）；按 tag 过滤会整段漏掉夜盘往返。十八个冻结面中 10,636 条不是 tool_call（extract 8,976、classify 1,258、format 402），另有 1,953 条是 tool_call。",
    "quotes": {
      "A": "⭐ 期货的\"今天\"＝【**交易日** ✗】（⭐ 含【前一日自然日夜盘】✗）⇒ ⭐ 按 `tag` 过滤会**整段漏掉夜盘往返** ✗",
      "B": "repository 10,636 items are not `tool_call` (extract 8,976; classify 1,258; format 402) and 1,953 are."
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H008",
    "usable": true,
    "query": "在 deployment 面上，精度这个数字被算作哪一类读数，为什么 §4.6 里 deployment 仍留着缺口？另外，『变强且无退化』那次更新遵循什么定义原则，纠错清单里点名了哪些待纠项？",
    "answer": "在 deployment 上它是 precision reading（精度读数），不是 deployment 读数 —— 这正是 §4.6 里 deployment 仍留有缺口的原因。『变强且无退化』采用定义先行，把变强/无退化写成可检验操作定义、不写绝对或单调断言；纠错 D20+ 点名 json_parse_ok 口径、NLL 跨语料、PE/PB 候选、队列空窗、WorkBuddy v2d/10条、i问财 58 未清洗。",
    "quotes": {
      "A": "on deployment it is a precision reading, not a\ndeployment one — which is why deployment still carries a gap in §4.6.",
      "B": "定义先行（变强/无退化为可检验操作定义，不写绝对/单调断言）；纠错 D20+（json_parse_ok 口径、NLL 跨语料、PE/PB 候选、队列空窗、WorkBuddy v2d/10条、i问财 58 未清洗）；"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H009",
    "usable": true,
    "query": "判定『账户为平』是否具备实义时，按入场成交与自拒记录划分的三个分支各得出什么结论？另外，上下文/记忆这一维为何被标为共线、实际读数是多少、对应哪个编号？",
    "answer": "三分支为：有入场成交 ⇒ 有实义；有 EXEC_ABORT ⇒ 会话自拒、平凡；无入场成交 ⇒ 平凡通过、不作证据。上下文/记忆维因存在 seq 条目却与五个字段共变而被标 COLINEAR，读数为 0，编号 C07。",
    "quotes": {
      "A": "⭐ ⭐ 三分支 ✗：⭐ 有入场成交 ⇒ ✅ 有实义 ✗ ｜ ⭐ 有 `EXEC_ABORT` ⇒ ⚠️ 会话自拒 ⇒ ⭐ 平凡 ✗ ｜ ⭐ ⭐ 无入场成交 ⇒ ⚠️ **平凡通过、⛔ 不作证据** ✗ ✓",
      "B": "**COLINEAR**: a `seq` entry exists but co-varies with five fields; **0 readings** (`[C07]`) | `[C07]` |"
    },
    "query_type": "multi_evidence"
  },
  {
    "pid": "H010",
    "usable": true,
    "query": "用 glob 搜文件时漏给 path，它按哪个目录解析、报出什么结果、据此差点造成什么误判？另外，L0 臂四次运行的读数、均值与标准差分别是多少？",
    "answer": "按会话工作目录 D:\\Documents\\Downloads 解析（不是仓库），报 No files found，差点据此又写一个假缺口。L0 臂四次运行为 220、213、222、216，均值 217.75，标准差 4.03。",
    "quotes": {
      "A": "⭐ 它按**会话工作目录 `D:\\Documents\\Downloads`** 解析 ✗、⛔ **不是仓库** ✗ ⇒ ⭐ 报\"⭐ No files found ✗\" ⇒⭐⭐ ⭐ 我据此**差点又写一个假缺口** ✗ ✓",
      "B": "`L0` arm has\nfour runs on this corpus — 220, 213, 222, 216, mean 217.75, sd 4.03 — so a single-run difference"
    },
    "query_type": "multi_evidence"
  }
]







已消耗
41.04
均衡 (hy4)
12:24

复制

添加到对话

临时对话

﻿
今天帮你做些什么？@ 添加上下文，/调用技能与指令



允许完全访问





均衡


内容由 AI 生成，请核实重要信息






