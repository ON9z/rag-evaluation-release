# P2R-17C 报告：answer-layer 探索性诊断（协议修正执行版；P2R-10 bank；2026-12-28）

> 预注册 `p2r17c_prereg.md`；顾问 `advisor_reply_p2r17b.md`；设计修正依据 Worker30/31（`worker_p2r17b_design_audit.md`、`worker_p2r17b_stats_audit.md`）；前序 P2R-17/17B Stop 报告。结果：`p2r17c_preflight.json`、`p2r17c_manifest_pre.json`、`p2r17c_answers.json`、`p2r17c_judge_results.json`、`p2r17c_results.json`、`p2r17c_selfcheck.json`、`p2r17c_report_check.json`。
> **机器可读标签**：`design_label=answer_layer_exploratory_diagnostic_corrected_v2`；`blind_to_trigger_evidence=false`；`p2r13_result_visible=true`；`p2r15_result_visible=true`；`design_origin=post_hoc_after_p2r15_and_p2r17_stops`；`researcher_df=unaccounted_post_hoc_design_selection`；`inference_status=exploratory_only`；`confirmatory_supported=0`。

## 1. 协议修正与预检（全部在调用前完成）
- 修正 P2R-17/17B 缺陷：运行前落盘 `p2r17c_preflight.json`/`p2r17c_manifest_pre.json`（含 prompts/batches/judge design/protected/model hashes）后才调用生成；生成 prompt 指令头禁词扫描（`材料/passages/检索/系统提示/未提供` 均 0 命中），item keys 仅 `pid/question/ref`（NO_CONTEXT 仅 `pid/question`）；无 gold answer/quote 元数据注入（ORACLE/检索命中 acceptable chunk 自然含 quote，作为上下文，已披露）。
- **生成分批按实际 passages 冲突图**：每 arm 贪心 4 batches×6，组内无共享 chunk/doc（RERANK5 因实际共享 doc `arxiv:2601.10810` 采用不同划分；其余 arm 各 4×6；`p2r17c_gen_batches.json` 断言）。
- **Judge 设计**：5 arms×24=120 items；10 batches×12；每 batch 12 个不同 pid、每臂 2–3 条、无同题多臂同批；每 pid 在 5 batch 中遍历 5 arms；120 个 (pid,arm) 对全覆盖；batch 顺序与中性 jid 用 seed 20261251 随机；映射独立保存。运行前断言通过。
- **manifest_pre 修订记录**：`p2r17c_manifest_pre.json` 落盘后、任何 judge API 调用前，按预注册 seed 20261251 将 judge batches 内顺序与 jid 随机化（`p2r17c_manifest_pre_amendment.json` 记录；preflight 结构断言在随机化后重跑通过；无 judge 调用早于修订）。
- **生成/判分完整性**：5 arms 全部 24/24 答案（DeepSeek v4 flash，与 bank author 同模型）；答案文本暴露词扫描 5 臂均 **0/24**（无“无材料/材料/passages/检索”等；但仅称 arm-label blind，非真盲）；10/10 judge replies 页脚 `Hy4.1 flash`、每 batch 12 unique jid 顺序一致、8 字段 parse 完整；`--must-contain` 防陈旧剪贴板，无重复/缺失。protected hashes 前后一致。

## 2. 五臂结果（n=24；仅 exact counts；无 p/CI/bootstrap）

| arm | score=2 | score=1 | score=0 | mean score | both_sides | difference_correct | hallucinated_or_unsupported | refusal_or_empty |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NO_CONTEXT | 1 | 10 | 13 | 0.500 | 11/24 | 10/24 | 13/24 | 0/24 |
| BASE5 | 9 | 15 | 0 | 1.375 | 15/24 | 15/24 | 1/24 | 2/24 |
| RERANK5 | 13 | 11 | 0 | 1.542 | 19/24 | 20/24 | 0/24 | 2/24 |
| FUSE5 | **15** | 8 | 1 | 1.583 | 19/24 | 19/24 | 1/24 | 2/24 |
| ORACLE2 | **19** | 4 | 1 | 1.750 | 24/24 | 24/24 | 1/24 | 0/24 |

- 同 k=5 的三臂：BASE5 9 个 score=2 → RERANK5 13 → FUSE5 15；ORACLE2（2 chunks，非等量）19/24；NO_CONTEXT 1/24（13 个 score=0/hallucinated 13）。
- **配对 transitions（exact，n=24）**
  - NO_CONTEXT→BASE5：mean Δ+0.875；improved 18 / same 6 / worse 0；0→1:10、0→2:3、1→1:5、1→2:5、2→2:1。
  - BASE5→RERANK5：mean Δ+0.167；improved 6 / same 16 / worse 2；1→2:6、2→1:2、2→2:7、1→1:9。
  - BASE5→FUSE5：mean Δ+0.208；improved 8 / same 13 / worse 3；1→0:1、1→1:6、1→2:8、2→1:2、2→2:7。
  - RERANK5→FUSE5：mean Δ+0.042；improved 4 / same 17 / worse 3；1→0:1、1→1:6、1→2:4、2→1:2、2→2:11。
  - BASE5→ORACLE2：mean Δ+0.375；improved 12 / same 10 / worse 2；1→2:12、2→0:1、2→1:1。
  - FUSE5→ORACLE2：mean Δ+0.167；improved 7 / same 13 / worse 4；0→2:1、1→0:1、1→1:1、1→2:6、2→1:3、2→2:12。

## 3. all_required_units@5 coverage × judge score=2（exact 2×2；仅本样本描述）
| arm | cov=1 & score2 | cov=1 & score<2 | cov=0 & score2 | cov=0 & score<2 | 说明 |
|---|---:|---:|---:|---:|---|
| BASE5 | 5 | 1 | 4 | 14 | cov1 不全 score2：HQ25；cov0 但 score2：HQ01,HQ20,HQ24,HQ26 |
| RERANK5 | 9 | 2 | 4 | 9 | cov1 不全：HQ06,HQ19；cov0 但 score2：HQ01,HQ04,HQ24,HQ26 |
| FUSE5 | 8 | 2 | 7 | 7 | cov1 不全：HQ14,HQ21；cov0 但 score2：HQ01,HQ03,HQ04,HQ10,HQ18,HQ24,HQ26 |
| ORACLE2 | 19 | 5 | 0 | 0 | 24/24 coverage=1 by construction；仍 5/24 score<2（HQ04,HQ06,HQ14,HQ20,HQ24），其中 HQ20 score=0 |
- 仅描述本样本模式：`all@5=1` 不是 score=2 的充分条件（各臂均有 all@5=1 但 judge score<2）；`all@5=0` 也可 score=2（检索片段未含 quote 锚点但模型仍答对）；n=24、单 LLM judge、gold 为 LLM 作者答案、ORACLE2 仅 2 chunks；**不得写“必要/充分/不必要/不充分”的一般结论**，更不得据此称 answer accuracy 或 RAG 端到端有效。
- ORACLE2 仍 5/24 score<2 说明 quote-anchor coverage 不等于答案层充分性（也可能是 reader/judge/gold-answer 口径差异；不能只归因于 retrieval 或 oracle 策略；ORACLE2 2 chunks vs top5 5 chunks 不等量、字符长度差已披露，仅上界参照、非部署）。

## 4. 边界与不能说
- 生成器与 bank author 同为 DeepSeek v4 flash；gold_answer 为 LLM 作者答案非 human gold；judge 仅 Hy4.1 单一模型（与 bank clean gate 同家族；非第三独立、非 human）；判分仅 `LLM-judge rubric score`（arm-label blind，非真盲）；n=24、无 p/CI/bootstrap/显著性；无人类校准；不称 answer accuracy、RAG 端到端成功、reranker/FUSE 提升 answer accuracy（仅可照录 exact counts/transitions）；不称 all@5 必要/充分；不称 ORACLE2 可部署/同预算上界或差异归因 oracle 策略；不称 best；`confirmatory_supported=0`。
- 与 retrieval 结果只并列，不合并；旧 P2R-17/17B Stop 不翻案。
