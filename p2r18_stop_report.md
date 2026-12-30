# P2R-18 Stop 报告：ORACLE_DOCS 补充诊断在 judge batch2 超时缺失，按预注册 Stop（2026-12-28）

> 预注册 `p2r18_prereg.md`；顾问 `advisor_reply_p2r18.md`。**结论：Stop；不补判、不分析部分 judge 结果；`confirmatory_supported=0`。**

## 1. 执行与 Stop 触发
- 预检/ manifest_pre（`p2r18_preflight.json`、`p2r18_manifest_pre.json`）先于生成完成；ORACLE_DOCS 上下文为两篇 gold docs 全 chunks（8–11 chunks/3383–5168 chars）；按实际 doc 冲突分批 4×6；生成 24/24 answers（DeepSeek v4 flash，答案暴露词 flags 0/24）；同批盲评设计 4 batches×12（ORACLE2 重评 + ORACLE_DOCS，每臂 6、12 unique pid、无同题双臂同批；random jid seed 20261252）。
- WorkBuddy Hy4.1 judge 4 batches：
  - batch1 有效（296? 实际 2745 字符，含期望 jids，页脚 Hy4.1 flash）；
  - **batch2 超时/空回复**：保存文件仅 25 字符，无 jids（`p2r18_judge_reply_2.md`）；
  - batch3、batch4 有效（含期望 jids、页脚 Hy4.1 flash）。
- 预注册 §3 写明“任一 batch 缺失/重复/parse fail/页脚不符 → Stop，不补判、不继续、不分析部分结果”。batch2 缺失触发 Stop：**不重跑 batch2、不用部分批次分析、不补用其他 judge**。

## 2. 未产生的结果
- 无 ORACLE_DOCS score counts、无 ORACLE2 重评、无配对 transitions、无任何 answer-layer 结论；`p2r18_results` 不存在。
- P2R-17C 结果不受影响（独立预注册、完整 10/10 judge batches 已完成）；P2R-18 的 Stop 不作为 P2R-17C 或 answer-layer 科学问题的证据。

## 3. 操作瓶颈与下一步前置条件
- 本次 Stop 的直接原因是 WorkBuddy 批处理 judge 单批超时/空回复；预注册禁止补判，因此不能事后重跑。
- 若继续 ORACLE_DOCS 问题，需新预注册（P2R-18B）：在预注册中明确技术性缺失处置（例如每 batch 允许同 prompt 一次技术重试，但必须预声明；或改用稳定 API judge / 更小 batch / 每 item 单独调用与超时策略），且仍保持 arm 盲、随机 jid、同批两臂平衡、判分完整性校验；新预注册不得复用本轮部分 judge replies。
