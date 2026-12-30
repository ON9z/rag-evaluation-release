# P2R-32 预注册：跨研究定义充要条件审计与六 bank 证据综述（无新调用；post-hoc；2026-12-30）

> 依据 `advisor_reply_p2r32.md`、`worker_p2r32_design_audit.md`。**无新模型/检索调用；仅读取冻结结果。** **`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 范围与标签
- `design_label="cross_study_definition_necessity_sufficiency_audit"`；post-hoc；`blind_to_trigger_evidence=false`；`p2r13..31_result_visible=true`；`confirmatory_supported=0`。
- 六检索 bank（冻结 BASE/RERANK/FUSE 臂；不 pool）：P2R-13（n=24 旧DB，raw p2r13_rerank_raw/p2r11_gold）、P2R-16（n=8 旧DB，p2r16）、P2R-24（n=10 旧DB）、P2R-27（n=12 旧DB）、P2R-28（n=13 新DB P2R-28）、P2R-31（n=9 新DB P2R-31）。指标行取自 `p2r29_results.json`（P2R24/27/28）、`p2r30_results.json`（P2R13/16）、`p2r31_results.json`（P2R31）；title-only 判定用各自 DB 重算（N(text)==N(heading)）。
- 答案层三数据集（仅此三可映射到同 bank 的 coverage）：P2R-21 ↔ P2R-13 bank24（n=120=24 pid×5 臂；coverage 取 `p2r17_contexts[p][arm]['coverage_all5']`）；P2R-23C ↔ P2R-16（n=40=8 pid×5 臂；coverage 取 `p2r16_results.rows[arm][pid].all5` 或 ORACLE2=1）；P2R-25 ↔ P2R-24（n=50=10 pid×5 臂；coverage 取 `p2r24_results.rows[arm][pid].all5` 或 ORACLE2=1）；合计 42 个 pid，非独立。NO_CONTEXT 无 coverage（N/A，不入 2×2）；ORACLE2 为构造 cov=1（单列，不入主 2×2）。
- 主 judge：H1（P2R-21 `H1`、P2R-23C `H1a`、P2R-25 `H1a`，context-aware run1）；D1（`D1`/`D1a`）与其他 run 仅作敏感性。score=2 vs <2。

## 1. 检验项（exact counts；无 p/CI/bootstrap）
- **A. 逻辑/定义蕴含（六 bank 全部 rows×arms；自检）**：
  1) all@5=1 ⇒ doc_represented@5=1；2) all@5=1 ⇒ candidate_all@100=1；3) any@5=0 ⇒ all@5=0。对每条列 支持/反例 数与反例 pid/arm/bank；若反例>0 记 fails。
- **B. all@5 与 judge score2 的必要/充分（三答案层数据集分开；主 H1，BASE/RERANK/FUSE；ORACLE2/NO_CONTEXT 单列）**：对每个数据集×judge×arm 列 2×2：cov1&score2、cov1&score<2、cov0&score2、cov0&score<2（分母=有 coverage 的 item 数）；`cov1⇒score2` 反例=cov1&score<2；`cov0⇒score<2` 反例=cov0&score2；分别记 “所列单元无反例 / 有反例（列 pid）”；另外报 ORACLE2（cov=1 构造）score2/<2 与 NO_CONTEXT（N/A）score2 计数。
- **C. doc_represented@5 的 title-only 依赖（六 bank）**：用 top5_ids 与 DB 重算每行：docrep5（冻结）、docrep5_notitle（两 gold docs 各在 top5 中有非 title-only chunk）、docrep5 但 notitle=0（仅靠 title-only 满足）的 pid 数；按 bank×arm 汇总；另报 top5 title-only chunk 数。
- **D. 六 bank 冻结臂方向计数（描述；不推断）**：逐 bank 报 BASE/RERANK/FUSE all@5 与 all@10；分别统计 RERANK−BASE、FUSE−BASE、FUSE−RERANK 的 improved/tie/worse bank 计数（单位=bank，n=6；不合并 query）；列每 bank 符号。注：六 bank 非同质、部分同 DB/重叠、后见设计（P2R-24/27/28/31 为顺序探索），不称稳健/一致/支持。
- 不报 p/CI/bootstrap；不跨 bank 并池；不把 42 pid 当独立。

## 2. Stop / 措辞
- Stop：源 hash/行数/字段/映射不符；出现无法映射却硬算；无 coverage 误记 0；事后改分母/阈值/子集；任何新模型调用。
- 不能写：确认/验证/证明/复现/独立/外部/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/优于/有效/胜出/修复/稳健/支持；只写“所列单元无反例/有反例”“描述性方向计数”；标后见选择风险；`confirmatory_supported=0`。
