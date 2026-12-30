# P2R-17B Stop 报告：生成阶段违反预注册，停止且不进入 judge（2026-12-28）

> 预注册 `p2r17b_prereg.md`；顾问 `advisor_reply_p2r17b.md`；Worker30 `worker_p2r17b_design_audit.md`、Worker31 `worker_p2r17b_stats_audit.md`。**结论：Stop；已生成的 17B 生成 replies 标 `pre_protocol_invalid`，不进入 judge、不分析；`confirmatory_supported=0`。**

## 1. Stop 触发（硬事实）
- 预注册 §4 要求“运行前落盘 `p2r17b_manifest_pre.json` 并验证；预检通过后才运行”；实际在 manifest_pre/预检脚本未落盘前已开始 20 个生成 prompt 的 API 调用（NO_CONTEXT/BASE5/RERANK5 共 12 replies 已生成；Worker31 快照 9/54 条）。
- 预注册 §2 要求生成 prompt“不提及材料/passages/检索/系统提示/是否提供材料”，但实际 prompt 文本自带这些词（`passages`/`材料`/`检索`/`系统提示`/`未提供`），违反自身规则（Worker31 实测 20/20 prompt 含这些词）。
- 生成分批只按 gold A_doc/B_doc 验证 `doc_disjoint`，未按各臂实际 passages 的 doc/chunk 核对：RERANK5 batch1 的 HQ01/HQ06 共享 doc `arxiv:2601.10810`，batch2 的 HQ12/HQ14 共享 chunk 1201；BASE5 batch1 的 HQ04 passages 含 HQ06 的 quote2 chunk 224 ⇒ 跨条目污染未消除，`doc_disjoint:true` 为错谓词。
- 预注册写定引用 Worker30/31 审计（实际审计晚于 prereg/生成）；提案/预注册仍有 9 键 vs 8 键文案残留（Worker30）。
- 按预注册 Stop 精神（任一协议/预检失败即停），**立即 Stop**：已生成 replies 移至 `p2r17b_pre_protocol_invalid/`，不作为 P2R-17B 数据；不进入 judge；不补生成/不重跑。

## 2. 未产生的结果
- 无 answer-layer scores/transitions/coverage×score/任何结论；无 17B 判分。
- 这些缺陷是**流程/协议缺陷**，不构成对 answer-layer 科学问题的证据。

## 3. 若要继续（P2R-17C 新预注册的前置条件）
- 先落盘 manifest_pre、preflight 脚本与 QA、judge batch/jid 设计、report_check/selfcheck，全部通过后才可调用生成；审计先于运行。
- 生成 prompt 不出现“材料/passages/检索/系统提示/未提供”等词；NO_CONTEXT 用单独模板自然作答；生成分批按**每个 arm 实际 passages 的 doc/chunk** 冲突图贪心分批（每 batch 内无共享 doc/chunk），而非仅 gold docs。
- 答案文本暴露扫描只记录不作自动 Stop；盲法只称 arm-label blind。
- 判分按平衡不完全设计（每 batch 12 unique pid、每臂2–3、无同题多臂同批），wb 驱动加 expected-jid 防陈旧回复；每 batch 校验失败即 Stop。
