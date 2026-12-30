# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-23

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 出题审稿人。上一轮 8 条 multi-evidence 问题的 `query` 里出现了 `P01_A`/`P02_B` 等匿名段标签，这在真实检索场景里不存在，属于**非自然/泄漏标记**，必须重写。
> 
> 请把下面 8 条 `query` 改写成自然、自包含的简体中文问题：
> - 不出现 P01/P02…、A/B、P01_A、第一段/第二段、材料等指代；
> - 仍必须同时依赖两个事实（保留原 query 的两个子问信息），不能丢失答案所需信息；
> - 不要照抄 quote 或连续 ≥8 字符长片段；不要改变 answer/quotes；
> - 只输出一个 ```json 代码块，8 个对象，字段：pid, query（仅重写此字段）, answer, quotes, query_type。
> 
> 原 8 条如下（供改写与保真）：
> 
> - P01: query='按 P01 的两段材料，聚合单位与判据单位不一致时报告只能给什么、还要并列哪两个分母；补跑四项稳健性对照后，原判决和新增缺陷各是什么？'; answer='A：只能输出候选集而非计数，并同时给题面 n 与事实 n。B：冻结判决“不足”维持，新增口径缺陷 D-6。'; quotes=[{"label": "A", "doc_id": "finagent/docs/mc4-exam-v6-design-20261019.md", "quote": "**再写「判据匹配的单位」**；两者**必须相等**，不等 ⇒ 输出的只能是**候选集，不是计数**；", "source_chunk_id_0based": 5030, "acceptable_chunks": [5030]}, {"label": "B", "doc_id": "finagent/docs/pead-robust-20261002.md", "quote": "四项在预注册里**声明过、但结果文件 §6 记着「未跑」**的稳健性对照，本次**全部跑完**。", "source_chunk_id_0based": 5782, "acceptable_chunks": [5782]}]
> - P02: query='P02_A 的实测把哪项执行限制认定为真正瓶颈、哪个计数为空；P02_B 的自检现在共有多少项全绿，并因一次期望值写错把子节字数从多少改到多少？'; answer='A：真正瓶颈是 top-3 执行上限，`by_gate` 为空（`execution`=67）。B：自检 14 项全绿；曾把 100 字子节误期望为“骨架”，实际应为“空”，已改 250 字。'; quotes=[{"label": "A", "doc_id": "finagent/docs/ARCHITECTURE.md", "quote": "实测 08-28：猎豹 `by_gate`（真闸门拒绝）为**空**，`execution`（top-3 截断）= 67 —— **top-3 执行上限才是真实瓶颈**", "source_chunk_id_0based": 4371, "acceptable_chunks": [4371]}, {"label": "B", "doc_id": "finagent/docs/llm-lifecycle-paper-20261029/PAPER-STATUS-20261031.md", "quote": "`--selftest` 现 **共 14 项全绿**（6 内容节 + 4 容器 + 解析器 + 容器识别 + 2 端到端）", "source_chunk_id_0based": 7006, "acceptable_chunks": [7005, 7006]}]
> - P03: query='P03_A 的 12 行题达到哪一正确行数阈值就判定该轴无失败面；P03_B 说该工作区卷能跨容器重启保数据，却明确不能解决哪两类运行问题？'; answer='A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。'; quotes=[{"label": "A", "doc_id": "finagent/docs/mc4-exam-v5-design-20261019.md", "quote": "判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。", "source_chunk_id_0based": 4913, "acceptable_chunks": [4913]}, {"label": "B", "doc_id": "finagent/docs/modelscope-docker.md", "quote": "✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。", "source_chunk_id_0based": 5988, "acceptable_chunks": [5988]}]
> - P04: query='P04_A 的权威分工把哪些可验证逻辑交给程序、哪些软判断留给模型；B 段中那组 10 条工具记录与 58 条数据当前分别处于什么复核/抽检状态？'; answer='A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。'; quotes=[{"label": "A", "doc_id": "finagent/docs/mc4-selection-definition-audit-20261212.md", "quote": "**硬条件必须由代码执行**（估值、流动性、涨跌幅、技术指标阈值", "source_chunk_id_0based": 585, "acceptable_chunks": [585]}, {"label": "B", "doc_id": "finagent/docs/mc4-data-pipeline-sources-20261217.md", "quote": "WorkBuddy 10 条：均 CANDIDATE_FLAGGED 待人工复核；flags 保留；未签字不训练。", "source_chunk_id_0based": 39, "acceptable_chunks": [39]}]
> - P05: query='P05_A 在 16 面里实际已量几面、第 1 层命中多少；P05_B 新脚本默认的两路模型标识和最大新生成长度各是什么？'; answer='A：已量 7 面，第 1 层命中 0（其余 9 面接线未核）。B：默认 A=base 4-bit、B=_adapter_v3_schema_rawv1_pilot；max_new 默认 3000。'; quotes=[{"label": "A", "doc_id": "finagent/docs/llm-lifecycle-paper-20261029/LIFECYCLE-FACES.md", "quote": "本仓 16 面中，**已量的 7 面**：判决件最深只到**第 2 层**调用，第 1 层命中 **0**；", "source_chunk_id_0based": 7155, "acceptable_chunks": [7154, 7155]}, {"label": "B", "doc_id": "finagent/docs/mc4-distill-e2e-20261215.md", "quote": "默认 A=base 4-bit、B=`_adapter_v3_schema_rawv1_pilot`；同 system「你是金融分析助手。按用户要求输出。」、同解码/同 max_new（默认 3000）", "source_chunk_id_0based": 116, "acceptable_chunks": [116]}]
> - P06: query='P06_A 那套混合开发集上 v4 的 0.99 为何让 v5 的改进闸门结构上达不到；P06_B 对那项官方字段/分档未公布的资金流工具值允许怎样留痕、又禁止用于哪些用途？'; answer='A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。'; quotes=[{"label": "A", "doc_id": "finagent/docs/mc4-surpass-round-20261213.md", "quote": "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」", "source_chunk_id_0based": 288, "acceptable_chunks": [288]}, {"label": "B", "doc_id": "finagent/docs/mc4-anti-cheat-dirty-data-v1-20261216.md", "quote": "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；", "source_chunk_id_0based": 394, "acceptable_chunks": [394]}]
> - P07: query='P07_A 的预注册要检验老师的推理轨迹在全剂量下能否迁移什么，且此前 107 条结果因何不能外推；P07_B 对 S1 流动性得出何种切换价值结论，S2 基差为何只是功效不足而不可判？'; answer='A：检验老师推理轨迹能否把“执行”迁移给学生；此前只 107 条，与 1803 条模板剂量混杂，不能推到全剂量。B：S1 两态都出现，无切换价值；S2 因半样本事件 12~17 低于下限 15/20，属功效问题不可判，不等于基差不影响。'; quotes=[{"label": "A", "doc_id": "finagent/docs/mc4-trace-arm-prereg-20261209.md", "quote": "起因（审计）：此前判「推理不迁移」只用了 **107 条**（A=2/10、A2=0/10），而模板在 **1803 条**下远好于 107 ⇒ **剂量混杂**", "source_chunk_id_0based": 5289, "acceptable_chunks": [5289]}, {"label": "B", "doc_id": "finagent/docs/futures-cup-RESULT-SUMMARY-20261013.md", "quote": "**S1 流动性** ✗（⭐ 20 日均量 ÷ 250 日均量 · ⭐ 扩张中位阈值 · ⭐ 严格事前 ✗）⇒ ⭐ 共线性体检 **3/3 过** ✓", "source_chunk_id_0based": 4623, "acceptable_chunks": [4623]}]
> - P08: query='P08_A 第 2 条断链里，前复权说法与哪类价格/因子口径未清；P08_B 的行业分类缺 PIT 会伤害哪个活闸门，补修又缺什么历史表？'; answer='A：与同节 raw close+as-of 因子及 PIT 口径表的文本链未清。B：sector 中性化（活闸门）本身有偏；需申万历史行业调整 PIT 表，当前无源。'; quotes=[{"label": "A", "doc_id": "finagent/docs/mc4-master-index-20261216.md", "quote": "框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。", "source_chunk_id_0based": 378, "acceptable_chunks": [378]}, {"label": "B", "doc_id": "finagent/docs/factor-lifecycle-audit.md", "quote": "更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。", "source_chunk_id_0based": 6261, "acceptable_chunks": [6261]}]

---

## 顾问答复

```json
[
  {
    "pid": "P01",
    "query": "当聚合时采用的单位与判据所依据的单位不一致时，报告只能给出什么、还必须并列哪两个分母？在补跑四项此前已声明却未执行的稳健性对照后，原判决和新增的口径缺陷分别是什么？",
    "answer": "A：只能输出候选集而非计数，并同时给题面 n 与事实 n。B：冻结判决“不足”维持，新增口径缺陷 D-6。",
    "quotes": [
      {
        "label": "A",
        "doc_id": "finagent/docs/mc4-exam-v6-design-20261019.md",
        "quote": "**再写「判据匹配的单位」**；两者**必须相等**，不等 ⇒ 输出的只能是**候选集，不是计数**；",
        "source_chunk_id_0based": 5030,
        "acceptable_chunks": [5030]
      },
      {
        "label": "B",
        "doc_id": "finagent/docs/pead-robust-20261002.md",
        "quote": "四项在预注册里**声明过、但结果文件 §6 记着「未跑」**的稳健性对照，本次**全部跑完**。",
        "source_chunk_id_0based": 5782,
        "acceptable_chunks": [5782]
      }
    ],
    "query_type": "multi-evidence"
  },
  {
    "pid": "P02",
    "query": "在一次架构实测中，哪项执行限制被认定为真正瓶颈，哪个计数为空？该论文项目的自检现在共有多少项全部通过，且曾因一次期望值写错把子节字数从多少改成了多少？",
    "answer": "A：真正瓶颈是 top-3 执行上限，`by_gate` 为空（`execution`=67）。B：自检 14 项全绿；曾把 100 字子节误期望为“骨架”，实际应为“空”，已改 250 字。",
    "quotes": [
      {
        "label": "A",
        "doc_id": "finagent/docs/ARCHITECTURE.md",
        "quote": "实测 08-28：猎豹 `by_gate`（真闸门拒绝）为**空**，`execution`（top-3 截断）= 67 —— **top-3 执行上限才是真实瓶颈**",
        "source_chunk_id_0based": 4371,
        "acceptable_chunks": [4371]
      },
      {
        "label": "B",
        "doc_id": "finagent/docs/llm-lifecycle-paper-20261029/PAPER-STATUS-20261031.md",
        "quote": "`--selftest` 现 **共 14 项全绿**（6 内容节 + 4 容器 + 解析器 + 容器识别 + 2 端到端）",
        "source_chunk_id_0based": 7006,
        "acceptable_chunks": [7005, 7006]
      }
    ],
    "query_type": "multi-evidence"
  },
  {
    "pid": "P03",
    "query": "12 行题目达到哪个正确行数阈值时就可判定该轴没有失败面？某工作区卷虽然能在容器重启后保留数据，却明确无法解决哪两类运行问题，唤醒后又需要如何处理？",
    "answer": "A：≥11/12 判该轴无失败面（≤9/12 才值得预注册 v6）。B：能跨容器重启保数据，但不解决休眠时进程停止和后台任务暂停，唤醒后需重新触发。",
    "quotes": [
      {
        "label": "A",
        "doc_id": "finagent/docs/mc4-exam-v5-design-20261019.md",
        "quote": "判据（写在脚本头，⛔ 跑完没改）：`≥11/12` ⇒ 该轴**无失败面**，就地收线；`≤9/12` ⇒ 值得预注册 v6。",
        "source_chunk_id_0based": 4913,
        "acceptable_chunks": [4913]
      },
      {
        "label": "B",
        "doc_id": "finagent/docs/modelscope-docker.md",
        "quote": "✅ **重启后数据还在**：放 `/mnt/workspace` 可以跨容器重启保留。",
        "source_chunk_id_0based": 5988,
        "acceptable_chunks": [5988]
      }
    ],
    "query_type": "multi-evidence"
  },
  {
    "pid": "P04",
    "query": "在权威分工中，哪些可验证逻辑应交给程序执行，哪些软判断留给模型？WorkBuddy 的 10 条工具记录与 i问财 58 条数据目前分别处于什么人工复核或抽检状态？",
    "answer": "A：估值、流动性、涨跌幅、技术指标阈值等硬条件由代码执行，LLM 只做新闻语义、相对排序、行业标签、催化、风险摘要等软判断。B：WorkBuddy 10 条待人工复核、未签字不训练；i问财 58 条 clean/audit 58/58，数值/口径/人工抽检仍 pending。",
    "quotes": [
      {
        "label": "A",
        "doc_id": "finagent/docs/mc4-selection-definition-audit-20261212.md",
        "quote": "**硬条件必须由代码执行**（估值、流动性、涨跌幅、技术指标阈值",
        "source_chunk_id_0based": 585,
        "acceptable_chunks": [585]
      },
      {
        "label": "B",
        "doc_id": "finagent/docs/mc4-data-pipeline-sources-20261217.md",
        "quote": "WorkBuddy 10 条：均 CANDIDATE_FLAGGED 待人工复核；flags 保留；未签字不训练。",
        "source_chunk_id_0based": 39,
        "acceptable_chunks": [39]
      }
    ],
    "query_type": "multi-evidence"
  },
  {
    "pid": "P05",
    "query": "在 16 个面中实际已经测量了几个面，首层命中为多少？新脚本默认给两路模型分别配置了什么标识，最大新增长度默认设为多少？",
    "answer": "A：已量 7 面，第 1 层命中 0（其余 9 面接线未核）。B：默认 A=base 4-bit、B=_adapter_v3_schema_rawv1_pilot；max_new 默认 3000。",
    "quotes": [
      {
        "label": "A",
        "doc_id": "finagent/docs/llm-lifecycle-paper-20261029/LIFECYCLE-FACES.md",
        "quote": "本仓 16 面中，**已量的 7 面**：判决件最深只到**第 2 层**调用，第 1 层命中 **0**；",
        "source_chunk_id_0based": 7155,
        "acceptable_chunks": [7154, 7155]
      },
      {
        "label": "B",
        "doc_id": "finagent/docs/mc4-distill-e2e-20261215.md",
        "quote": "默认 A=base 4-bit、B=`_adapter_v3_schema_rawv1_pilot`；同 system「你是金融分析助手。按用户要求输出。」、同解码/同 max_new（默认 3000）",
        "source_chunk_id_0based": 116,
        "acceptable_chunks": [116]
      }
    ],
    "query_type": "multi-evidence"
  },
  {
    "pid": "P06",
    "query": "在混合开发集上，v4 的 0.99 为什么会使 v5 的改进闸门从结构上无法达到？对于官方字段或分档尚未公布的资金流工具值，允许怎样留痕，又禁止用于哪些用途？",
    "answer": "A：v4 final 0.99 已无失误空间，使预注册的 v5 相对 v4 Δ≥0.05 结构上不可达。B：允许追溯调用但只能写入 tool_call_log 标 discarded，不得用于计算/评分/结论/阻塞 conflicts，下游标记排除。",
    "quotes": [
      {
        "label": "A",
        "doc_id": "finagent/docs/mc4-surpass-round-20261213.md",
        "quote": "**OOD-dev 200（混合 horizon/窗口/量级）：v4 final 0.99**（dupont 0.95）⇒ 预注册的「v5 相对 v4 Δ≥0.05」",
        "source_chunk_id_0based": 288,
        "acceptable_chunks": [288]
      },
      {
        "label": "B",
        "doc_id": "finagent/docs/mc4-anti-cheat-dirty-data-v1-20261216.md",
        "quote": "允许为追溯调用，但只能写入 `tool_call_log` 标 `discarded`、不得用于计算/评分/结论/阻塞 conflicts；",
        "source_chunk_id_0based": 394,
        "acceptable_chunks": [394]
      }
    ],
    "query_type": "multi-evidence"
  },
  {
    "pid": "P07",
    "query": "预注册要检验老师的推理轨迹在全剂量下能否向学生迁移什么？此前 107 条结果为什么不能外推到全剂量？对流动性因子 S1 得到怎样的切换价值结论，基差因子 S2 又为什么只是功效不足而不能判定？",
    "answer": "A：检验老师推理轨迹能否把“执行”迁移给学生；此前只 107 条，与 1803 条模板剂量混杂，不能推到全剂量。B：S1 两态都出现，无切换价值；S2 因半样本事件 12~17 低于下限 15/20，属功效问题不可判，不等于基差不影响。",
    "quotes": [
      {
        "label": "A",
        "doc_id": "finagent/docs/mc4-trace-arm-prereg-20261209.md",
        "quote": "起因（审计）：此前判「推理不迁移」只用了 **107 条**（A=2/10、A2=0/10），而模板在 **1803 条**下远好于 107 ⇒ **剂量混杂**",
        "source_chunk_id_0based": 5289,
        "acceptable_chunks": [5289]
      },
      {
        "label": "B",
        "doc_id": "finagent/docs/futures-cup-RESULT-SUMMARY-20261013.md",
        "quote": "**S1 流动性** ✗（⭐ 20 日均量 ÷ 250 日均量 · ⭐ 扩张中位阈值 · ⭐ 严格事前 ✗）⇒ ⭐ 共线性体检 **3/3 过** ✓",
        "source_chunk_id_0based": 4623,
        "acceptable_chunks": [4623]
      }
    ],
    "query_type": "multi-evidence"
  },
  {
    "pid": "P08",
    "query": "在同一章节中，关于前复权的标注与所用价格及因子口径之间的文本链，涉及哪些尚未厘清的口径？行业分类缺少 PIT 会损害哪个仍在生效的闸门，补修时又缺什么历史表？",
    "answer": "A：与同节 raw close+as-of 因子及 PIT 口径表的文本链未清。B：sector 中性化（活闸门）本身有偏；需申万历史行业调整 PIT 表，当前无源。",
    "quotes": [
      {
        "label": "A",
        "doc_id": "finagent/docs/mc4-master-index-20261216.md",
        "quote": "框架 §2「注明前复权」vs 同节 raw close+as-of 因子 vs PIT 口径表：文本链未清。",
        "source_chunk_id_0based": 378,
        "acceptable_chunks": [378]
      },
      {
        "label": "B",
        "doc_id": "finagent/docs/factor-lifecycle-audit.md",
        "quote": "更严重的是 **sector 中性化（活闸门）本身有偏**——银行偏大盘/医药偏小盘，若历史行业归属错了，Frisch-Waugh-Lovell 的残差也错。",
        "source_chunk_id_0based": 6261,
        "acceptable_chunks": [6261]
      }
    ],
    "query_type": "multi-evidence"
  }
]
```
