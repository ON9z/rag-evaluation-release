你是 RAG 实验审稿人。P2 外部本地 corpus 语义审计通过（Full0/65, Partial2=3.1%≤5%）但 family 去重仅63 families/1022 chunks/cap4 max126 pairs < n240，确认性 P2 No-Go（`advisor_reply_rag_ext_corpus.md`）。现补充 power 审计（exact McNemar simulation，p10=3/120=.025, p01=0 来自 P1 观测）：
- n=120 power .086; n=240 .559; n=360 .884; n=480 .983。
- 若 loss p01=.005：n=240 .283; n=360 .499; n=480 .666。
因此你之前“n≈240 为下限”在 P1 观测效应下实际功效仅 .56，未达 .80（除非真有更大效应或零损失；n≈330–360 才≥.80 无 loss；有 loss 需>480 或更大效应）。
请短答：
1) 是否确认 P2 需改 power 目标（e.g. n≥360 无loss/ n>480 with loss 或预注册 MDE 更大）? 当前本地 docs（63 families/1022 chunks）更不可能支撑 → confirmatory P2 No-Go 是否最终确认？
2) 在我们停止 confirmatory P2（C 路径）后，最小 final 产出：负结果/可行性报告 + 定义/台账冻结 + 可写/不可写清单；下一步是否转向 answer-level/Gate D 探索或等待外部公共/corpus 资源？请给最终 Go/No-Go 和不可做的事项。
3) 是否还有定义充要条件错误需要现在修（例如 n=240=240独立样本、family=目录、13-gram/noise、semantic same-family judge、power 数值）？请列必须写入 final 的条款。
短答。
