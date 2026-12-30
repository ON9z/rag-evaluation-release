# P2R-17 Stop 报告：answer-layer 探索性诊断在 judge 阶段触发预注册 Stop（2026-12-28）

> 预注册 `p2r17_prereg.md`；顾问 `advisor_reply_p2r17.md`；Worker28 `worker_p2r17_design_audit.md`；Worker29 `worker_p2r17_stats_audit.md`。**结论：Stop；未产生任何 answer-layer 分数/转移/coverage×score 分析，无 answer 层 claims；`confirmatory_supported=0`。**

## 1. Stop 触发（硬事实）
- 预注册 §2 写明：“120 unique jid、每 arm 24 条；所有 reply 页脚 Hy4.1、JSON parse、字段齐全；任一缺失/parse fail/incomplete → Stop（不补判）。”
- 实际执行：生成 5 arms×24=120 条答案（DeepSeek；JSON 24/24 per arm）；judge 只跑了 batches 1–5（WorkBuddy Hy4.1 flash，页脚均 `Hy4.1 flash`）。检查发现 **batch2 回复与 batch1 字节完全相同（sha256 `67e8dc02d750…`，均 J001–J012）**；**J013–J024 缺失**；已隔离为 `p2r17_judge_reply_2_DUPLICATE_INVALID.md`。
- 按预注册 Stop 线：**立即 Stop，不补判、不重跑 batch2、不继续 batches 6–10、不分析部分 judge 结果**。batch 2 缺失触发 Stop；后续 batches 6–10 未运行。`p2r17_answers.json`（生成答案）仅作原始日志保留，**未做任何 score/transition/2×2/coverage 统计**。

## 2. 运行后独立审计发现的额外协议缺陷（Worker28/29；即使补齐 batch2 也不能按本 prereg 解释）
1. **文本盲化失效**：NO_CONTEXT 24/24 答案含“无材料/无材料回答”等字样；judge reply1 的 J001/J010 reason 直接写“无材料编造/无材料臆测” ⇒ judge 可辨认无上下文臂；预注册“blind”不成立。
2. **judge 批次混合同一 query 的多个臂**：120 items 随机打乱后按连续 12 个分批，导致多数 batch 出现重复 pid 且臂分布不均（Worker28：10/10 batch 有重复 pid；部分 batch 单臂占 6/12，部分 0/12）。judge 在同一批内可看到同一 query 的多个候选答案，跨臂比较/污染风险，破坏独立判分假设。
3. **ORACLE2 与 top5 不等量**：ORACLE2 为 2 chunks（均值约 1155 字符）vs BASE/RERANK/FUSE5 5 chunks（均值 2293–2536 字符，中位比 0.45–0.52）；只能作 oracle 可用性参照，不能作严格等量/上界比较；报告必须披露字符/长度差。
4. **prereg 字面矛盾**：prereg 写“生成 prompt 不得含 quote1/quote2”，但 ORACLE2 的上下文本身就是 acceptable chunk（含 quote），且 BASE/RERANK/FUSE5 检索到 acceptable chunk 时也合法含 quote；该 Stop 规则字面不可满足；实际 builder 扫描的是无 gold answer/元数据，不等于“无 quote”。需改写为“prompt 仅由 query+检索 chunk 文本构成；不得注入 gold_answer/quote 字段或元数据”。
5. **提案/预注册臂数不一致**：`p2r17_proposal.md` 仍写 4 arms/96 answers/8 batches；实际 prereg/运行采用 5 arms（加 RERANK5）/120 answers/10 batches；报告已以 prereg 为准并披露。
6. **生成 batch 内跨条目文档/quote 暴露**：2×12 生成 batch 内存在 shared doc/同 quote（如 HQ17/HQ26 共享 chunk 562；其他共享 doc 条目），同一 batch 内条目可能互相提供线索；本轮未隔离，作为风险披露。
7. **审计时序**：Worker28/29 在 prereg/生成/部分 judge 之后返回；prereg 引用其为依据属事后补记，非审计先行；无运行前 manifest/QA/selfcheck；HQ18 FUSE 第5/6名在冻结 tie 下 346 vs 348，改 tie 可令 FUSE all@5 10→11（P2R-15 已披露 tie 敏感性；P2R-17 使用冻结 tie）。
8. **NO_CONTEXT/ORACLE 等 prompt 规则**：生成器被要求不提及材料，但 NO_CONTEXT 回答违反；需改 prompt/做文本规范化，或接受并显式标非盲；judge rubric 需加“不看长度/语气/自信/来源”的 D3 约束与 refusal_or_empty 子字段（当前 score=0 混装 wrong/refusal/empty）。

## 3. 未产生的分析与结论
- 未统计任何 arm 的 score 2/1/0、mean、both_sides/difference_correct/hallucinated、配对 transitions、coverage×score 2×2；未比较 NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2 的答案质量。
- 因此不能对以下任何问题给答案：all@5 是否充分/必要、检索/FUSE/rerank 是否提升回答、ORACLE2 是否上界、RAG 端到端是否有效；全部标 `not_computed_by_design_stop`。
- `confirmatory_supported=0`；不翻案旧结果。

## 4. 若要继续 answer-layer（需新预注册 P2R-17B；本预注册不重开）
- 判分批次必须：每 batch 每个 pid 至多出现一次、臂平衡（如每 batch 12 项 = 每臂 2–3 项、来自 12 个不同 query），arm 盲映射分离并随机化；judge 不看其他臂/同题其他答案。
- 生成：NO_CONTEXT 等 prompt 明确禁止“无材料/材料/passages”措辞；或做盲化文本规范化并审计；ORACLE2 长度差披露，另设等 chunk 数 oracle（如 2 gold + 3 随机/非 gold 或 5 gold 重复）作对照，避免 2 vs 5 长度混淆。
- 运行前落盘 manifest/protected hash/QA/selfcheck；judge 每 batch 校验 pid 唯一、jid 唯一、页脚模型、parse/schema 完整；任一失败 Stop 不补。
- 新预注册需重新冻结查询/臂/rubric/批切分/judge/生成模型；不得把本轮部分 judge 回复当结果。
