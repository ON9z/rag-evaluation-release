# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2 外部本地 corpus 语义审计通过（Full0/65, Partial2=3.1%≤5%）但 family 去重仅63 families/1022 chunks/cap4 max126 pairs < n240，确认性 P2 No-Go（`advisor_reply_rag_ext_corpus.md`）。现补充 power 审计（exact McNemar simulation，p10=3/120=.025, p01=0 来自 P1 观测）：
> - n=120 power .086; n=240 .559; n=360 .884; n=480 .983。
> - 若 loss p01=.005：n=240 .283; n=360 .499; n=480 .666。
> 因此你之前“n≈240 为下限”在 P1 观测效应下实际功效仅 .56，未达 .80（除非真有更大效应或零损失；n≈330–360 才≥.80 无 loss；有 loss 需>480 或更大效应）。
> 请短答：
> 1) 是否确认 P2 需改 power 目标（e.g. n≥360 无loss/ n>480 with loss 或预注册 MDE 更大）? 当前本地 docs（63 families/1022 chunks）更不可能支撑 → confirmatory P2 No-Go 是否最终确认？
> 2) 在我们停止 confirmatory P2（C 路径）后，最小 final 产出：负结果/可行性报告 + 定义/台账冻结 + 可写/不可写清单；下一步是否转向 answer-level/Gate D 探索或等待外部公共/corpus 资源？请给最终 Go/No-Go 和不可做的事项。
> 3) 是否还有定义充要条件错误需要现在修（例如 n=240=240独立样本、family=目录、13-gram/noise、semantic same-family judge、power 数值）？请列必须写入 final 的条款。
> 短答。

---

## 顾问答复

1) **确认。** P2 必须改 power 目标：P1 观测效应下 n=240 仅 .559，未达 .80；无 loss 需约 n≥360（.884），loss p01=.005 需 n>480（n=480 仅 .666）或预注册更大 MDE。当前本地 corpus 仅 63 families/1022 chunks/cap4/max126 pairs，远不能支撑 n=240/360/480。**confirmatory P2 No-Go 最终确认**；语义审计 Full0/65、Partial2=3.1%≤5% 只支持可行性，不补救 power。外部资源到来时须重新预注册并重算 power，不得沿用本次作确认性证据。

2) **C 路径最小 final 产出：** 负结果/可行性报告（含 corpus 审计、family 去重、power 表、No-Go 理由）+ 定义/台账冻结（family、chunk、cap4、pair 规则、judge/排除规则、分析计划）+ 可写/不可写清单。**最终 Go/No-Go：** confirmatory P2 = **No-Go**；C 路径收尾 = **Go**；Gate D/answer-level = **仅探索性 Go（非确认性）**，或等待外部公共/corpus 资源后再开确认性 P2。**不可做：** 不得称 P2 powered、不得称 n=240 为下限、不得把 126 pairs 当 n=240、不得把探索性 Gate D 写成确认性结论、不得事后改 MDE/效应量、不得把目录当 family、不得用未验证 semantic judge 直接排除、不得把语义审计通过写成样本量充足。

3) **必须写入 final 的条款：**
- **n 定义：** n 为独立 paired units 数；n=240 必须是 240 个独立配对样本，不是 240 chunks，也不是 63 families 内 126 pairs；家族聚类需 cluster-level n 或设计效应校正。
- **family≠目录：** family 是语义/近重复单元，须有可审计规则与 leakage 控制；目录、文件、chunk 均不等于 family。
- **13-gram/noise：** 13-gram 仅作词面近重复/噪声过滤启发式，不等于语义同 family；阈值、误报/漏报、cap4 选 chunk 规则须冻结并报告。
- **semantic same-family judge：** 模型/版本/prompt/阈值/盲法/校准与人工抽检一致率须预注册；未验证不得作为唯一排除依据。
- **power 条款：** 写明 exact McNemar simulation，p10=3/120=.025、p01=0（P1 观测）；n=120 .086、240 .559、360 .884、480 .983；p01=.005 时 240 .283、360 .499、480 .666；目标 power≥.80；无 loss 约 n≥360，有 loss .005 需 n>480 或预注册更大 MDE；n=240 不满足。
- **边界条款：** 本结论仅确认“当前本地 corpus 下 confirmatory P2 不可行/No-Go”，不宣称效应不存在；探索性结果不得升级为确认性。
