# P2R-32 报告：跨研究定义充要条件审计与六 bank 证据综述（无新调用；post-hoc；2026-12-30）

> 标签：`cross_study_definition_necessity_sufficiency_audit`；`exploratory_only`；`post_hoc=true`；`confirmatory_supported=0`。
> 预注册 `p2r32_prereg.md`；顾问 `advisor_reply_p2r32.md`；运行前审计 `worker_p2r32_design_audit.md`、`worker_p2r32_stats_audit.md`。无新模型/检索调用；仅读冻结结果；无 p/CI/bootstrap。

## 1. 范围与映射
- 六检索 bank（冻结 BASE/RERANK/FUSE；不 pool）：P2R-13（n=24，旧 DB）、P2R-16（n=8，旧 DB）、P2R-24（n=10，旧 DB）、P2R-27（n=12，旧 DB）、P2R-28（n=13，新 DB）、P2R-31（n=9，新 DB）；合计 76 query-bank 观测（非独立；P2R-13/16/24/27 同旧 DB，P2R-13/16 共享 1 金标 doc/候选有交；P2R-24/27 同旧库；P2R-28/31 各自新 DB）。
- 答案层仅 3 个数据集可映射到同 bank 的 coverage：P2R-21 ↔ P2R-13（bank24，n=120=24 pid×5 臂）、P2R-23C ↔ P2R-16（n=40=8 pid×5 臂）、P2R-25 ↔ P2R-24（n=50=10 pid×5 臂）；合计 42 pid；P2R-27/28/31 无 judge 数据（NA）。主 judge=H1 run1（P2R-21 `H1`、P2R-23C `H1a`、P2R-25 `H1a`）；D1 run1 为敏感性。NO_CONTEXT 无 coverage（N/A）；ORACLE2 为构造 cov=1（单列）。
- 六 bank 是顺序 post-hoc 探索（P2R-24/27/28/31 等），非同质、不可当独立复现。

## 2. 结果（exact counts；无 p/CI/bootstrap）
### 2.1 定义蕴含（六 bank × 3 臂 = 228 行；仅码检）
| 蕴含 | 前提为真支持数 | 反例 |
|---|---|---|
| all@5=1 ⇒ doc_represented@5=1 | 80 | 0 |
| all@5=1 ⇒ candidate_all@100=1 | 80 | 0 |
| any@5=0 ⇒ all@5=0 | 27 | 0 |
三条均为定义/结构蕴含（AND⇒OR、top5⊂top100、unit→gold doc），无反例；不构成经验结论。六 bank 全部行 `violations=0`（另 any@5=1 ⇒ docrep@5 不是蕴含：任何单一 unit 覆盖只保证一个 gold doc 出现；本审计未将其列为主蕴含）。

### 2.2 all@5 与 judge score2 的 2×2（H1 run1；BASE/RERANK/FUSE 合并；cov=该臂 all@5）
| 数据集 ↔ bank | cov1&score2 | cov1&score<2 | cov0&score2 | cov0&score<2 | 反例 pid |
|---|---|---|---|---|---|
| P2R-21 ↔ P2R-13 (3×24) | 27 | 0 | 20 | 25 | cov0&score2：HQ01,HQ03,HQ04,HQ10,HQ18,HQ19,HQ20,HQ24,HQ26 等 |
| P2R-23C ↔ P2R-16 (3×8) | 9 | 3 | 5 | 7 | cov1&score<2：HQ36（三臂各1）；cov0&score2：HQ33,HQ34 |
| P2R-25 ↔ P2R-24 (3×10) | 8 | 0 | 6 | 16 | cov0&score2：P2R24C012,C013,C015 |
- 合计 H1（三 arm 合并）：cov1&score2 44、cov1&score<2 3、cov0&score2 31、cov0&score<2 48（共 126 行）。D1 run1：cov1&score2 47、cov1&score<2 0、cov0&score2 37、cov0&score<2 42（共 126 行）。
- 结论（仅所列单元）：`all@5=1 ⇒ score2` 有反例（H1 3/94 行，HQ36 三臂）；`all@5=0 ⇒ score<2` 有反例（H1 31/79 行；D1 37/79）→ all@5 在本样本中既非 score2 的充分条件、也非必要条件。
- ORACLE2（构造 cov=1，单列）：H1 cov1 score2/<2 = 21/3（P2R-21：HQ04,HQ14,HQ24）、7/1（P2R-23C：HQ38）、8/2（P2R-25：P2R24C010,C011）→ 合计 36/6；D1 为 20/4、7/1、8/2 → 合计 35/7。NO_CONTEXT（N/A）：H1 score2 0/0/1；D1 3/0/0。

### 2.3 doc_represented@5 与 title-only chunk（六 bank 重算）
| bank | BASE docrep / notitle / 仅 title-only 满足 | RERANK docrep / notitle / 仅 title-only | FUSE docrep / notitle / 仅 title-only |
|---|---|---|---|
| P2R-13 (24) | 18 / 18 / 0 | 23 / 21 / 2 | 22 / 20 / 2 |
| P2R-16 (8) | 6 / 6 / 0 | 8 / 7 / 1 | 8 / 8 / 0 |
| P2R-24 (10) | 5 / 4 / 1 | 8 / 8 / 0 | 9 / 9 / 0 |
| P2R-27 (12) | 9 / 8 / 1 | 11 / 11 / 0 | 11 / 10 / 1 |
| P2R-28 (13) | 11 / 11 / 0 | 13 / 12 / 1 | 13 / 13 / 0 |
| P2R-31 (9) | 6 / 6 / 0 | 9 / 8 / 1 | 8 / 8 / 0 |
- 说明：doc_represented@5 可由 title-only chunk 单独满足（BASE 2/76、RERANK 5/76、FUSE 3/76 行）；剔除 title-only 后 docrep 下降（如 RERANK P2R-13 23→21）；title-only chunk 不是任何 gold acceptable chunk。

### 2.4 六 bank 冻结臂方向（bank 为单位，n=6；不 pool；描述）
| 对比 | all@5 improved/tie/worse（bank 数） | all@10 improved/tie/worse |
|---|---|---|
| RERANK − BASE | 4 / 1 / 1（差 +5,+2,+2,+1,−1,0） | 4 / 1 / 1（+2,+1,0,+1,−5,+2） |
| FUSE − BASE | 3 / 3 / 0（+4,+1,+3,0,0,0） | 4 / 1 / 1（+2,+2,+1,0,−1,+1） |
| FUSE − RERANK | 2 / 1 / 3（−1,−1,+1,−1,+1,0） | 3 / 1 / 2（0,+1,+1,−1,+4,−1） |
- 六 bank 非随机/非同质/顺序探索后得：FUSE 相对 BASE 在 all@5 上 3 升 3 平 0 降、all@10 上 4 升 1 平 1 降；RERANK 相对 BASE 4 升 1 平 1 降；FUSE 相对 RERANK all@5 2 升 1 平 3 降。仅是描述性 bank 计数，不是稳健性/一致性证据；P2R-13 的 FUSE 为 P2R-30 重建。

## 3. 综合：survives / fails 与后见风险
- **survives（定义/结构层面）**：all@5⇒docrep@5、all@5⇒cand_all@100、any5=0⇒all5=0 无反例（定义恒真）；all@5 是 quote-anchor 覆盖而非 score2 的必要/充分条件（本审计反例 3 与 31 行 H1；ORACLE2 6/42 score2<2）。
- **fails/未确立**：(a) all@5 既不必要也不充分于 LLM judge score2；(b) docrep 可被 title-only chunk 满足，作为“文档被检索到”的指标口径不严；(c) six-bank 方向不一致：RERANK/FUSE vs BASE 多为正但各有 1 降，FUSE vs RERANK 混合；(d) P2R-29/30 的 all@10 RERANK_H 方向在 P2R-31 新快照上为 0；(e) 所有 bank/答案层 n≤24、同族作者/评判、后见选择、非独立；无确认性结论。
- **后见/选择风险**：六 bank 与三答案数据集来自同一研究线的顺序探索（每轮看前轮结果再决定下一轮），且 P2R-24/27/28/31 等为 post-hoc；bank 级方向计数不能替代预注册多快照试验。
- **下一步建议**：停止在 ≤24 条小 bank 上追加或挑选指标；若要继续，只做预注册的多快照大规模研究（固定指标/臂/分母，独立 author/gate/judge 家族 + human 锚），并预先写清失败/停止条件；否则以本报告作为探索性限制总结收束。

## 4. 不能说的话
- 不能写：确认/验证/证明/复现/独立/外部/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/改善/优于/有效/可靠/稳定/胜出/修复/稳健/支持/一致；必要/充分（仅可写本样本反例）；`confirmatory_supported=0`。
