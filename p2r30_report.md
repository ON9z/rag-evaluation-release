# P2R-30 报告：reranker 输入格式消融扩至 P2R-13(n=24) 与 P2R-16(n=8)（post-hoc；2026-12-30）

> 标签：`reranker_input_format_ablation_extension_n32`；`exploratory_only`；`post_hoc=true`；`blind_to_trigger_evidence=false`；`p2r29_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r30_prereg.md`；预检/`p2r30_manifest_pre.json` 先行；顾问 `advisor_reply_p2r30.md`；运行前审计 `worker_p2r30_design_audit.md`、`worker_p2r30_stats_audit.md`。无 p/CI/bootstrap；两 bank 分开报告。

## 1. 设计
- 把 P2R-29 的 reranker 输入配对消融（body-only vs heading+'\n'+body，固定 BASE top100 候选、同 bge-reranker-base max512/batch32/sigmoid）扩到其余两 bank：
  - **P2R-13**：旧 DB 1241 chunks，n=24（HQ01–HQ24）；raw `p2r13_rerank_raw.json`（base_top100/rerank_top100/scores_aligned_to_base/query_en）；gold `p2r11_gold_units.json`（冻结 `acceptable`，不用 acceptable_if_heading_included）；**无冻结 FUSE** → FUSE = RRF60(BASE,RERANK) 重建，FUSE_H = RRF60(BASE,RERANK_H)。
  - **P2R-16**：旧 DB，n=8（HQ32…）；raw `p2r16_retrieval_raw.json`（BASE/RERANK/FUSE/query_en）；gold `p2r16_gold_units.json`；FUSE 冻结；验证重建 RRF(BASE,RERANK) 与冻结 FUSE 8/8 一致。
- 臂：BASE（冻结）、RERANK（冻结 body-only）、**RERANK_H**、FUSE、**FUSE_H**。
- 正控/稳定性：body-only 重打分 100 候选与冻结 `scores_aligned_to_base` 的 max|Δ| = **0.0**（两 bank），完整排序 == 冻结 top100；乱序复测 max|Δ|：P2R-13 body 1.55e-6 / H 6.71e-7，P2R-16 body 2.68e-6 / H 7.45e-9；top5 均无差异；P2R-16 RRF 重建与冻结 FUSE 8/8 一致。
- token：query+doc 不截断 max：P2R-13 body 206 / H 225；P2R-16 body 196 / H 215；>512=0。
- title-only chunk：旧 DB 253/1241；金标 acceptable 均非 title-only（冻结 acceptable 原样使用）。
- 两 bank 同为旧 DB，候选有交（445）且共享 chunk 632；不独立/不双计/不并池。

## 2. 结果（exact counts；两 bank 分开；无 p/CI/bootstrap）
### 2.1 臂汇总（all/any/docrep/cand_all 分母 n；micro 2n；title@5/10 为 top5/10 中 title-only chunk 数）
| bank | 臂 | all@5 | all@10 | micro@5 | any@5 | docrep@5 | cand_all@100 | title@5/@10 |
|---|---|---|---|---|---|---|---|---|
| P2R-13 (n=24) | BASE | 6 | 16 | 54.17% | 20 | 18 | 24 | 20/28 |
| | RERANK | 11 | 18 | 68.75% | 22 | 23 | 24 | 13/31 |
| | **RERANK_H** | 11 | **21** | 72.92% | 24 | 22 | 24 | 9/31 |
| | FUSE | 10 | 18 | 68.75% | 23 | 22 | 24 | 17/32 |
| | FUSE_H | 11 | 20 | 70.83% | 23 | 22 | 24 | 12/28 |
| P2R-16 (n=8) | BASE | 3 | 6 | 50.00% | 5 | 6 | 8 | 2/8 |
| | RERANK | 5 | 7 | 81.25% | 8 | 8 | 8 | 3/7 |
| | **RERANK_H** | **6** | 7 | 87.50% | 8 | 8 | 8 | 1/9 |
| | FUSE | 4 | 8 | 75.00% | 8 | 8 | 8 | 3/8 |
| | FUSE_H | 5 | 7 | 81.25% | 8 | 8 | 8 | 0/10 |

### 2.2 配对臂间转移（all@5；improved/same/worse）
- P2R-13（n=24）：BASE→RERANK 6/17/1（升 HQ06,09,10,14,18,19；降 HQ03）；BASE→RERANK_H 7/15/2（升 HQ01,06,10,15,16,18,19；降 HQ03,21）；**RERANK→RERANK_H 3/18/3**（升 HQ01,15,16；降 HQ09,14,21）；BASE→FUSE 5/18/1；BASE→FUSE_H 5/19/0；RERANK_H→FUSE_H 3/18/3；RERANK→FUSE 1/21/2。
- P2R-16（n=8）：BASE→RERANK 3/4/1（升 HQ32,34,39；降 HQ40）；BASE→RERANK_H 3/5/0（升 HQ32,34,39）；**RERANK→RERANK_H 1/7/0**（升 HQ40）；BASE→FUSE 2/5/1；BASE→FUSE_H 2/6/0；RERANK_H→FUSE_H 0/7/1（降 HQ32）；RERANK→FUSE 0/7/1（降 HQ34）。

### 2.3 候选级配对（同 query 同候选）
- P2R-13（2400 对）：Δscore（H−body）中位 −1.48e-5，p95 +0.0495，范围 [−0.735,+0.993]，正/负/零 = 768/1632/0；Δrank 中位 +1，p95 +30，范围 [−96,+71]，正/负/零 = 1243/1042/115；top5 进出 45/45，top10 进出 64/64。
- P2R-16（800 对）：Δscore 中位 −1.22e-6，p95 +0.0070，范围 [−0.670,+0.762]，正/负/零 = 273/527/0；Δrank 中位 +1，p95 +32，范围 [−95,+73]，正/负/零 = 407/352/41；top5 进出 10/10，top10 进出 23/23。

### 2.4 敏感性（剔除 title-only chunk 后 all@5/all@10）
- P2R-13：BASE 8/17、RERANK 12/18、RERANK_H 14/21、FUSE 11/19、FUSE_H 11/22。
- P2R-16：BASE 3/6、RERANK 5/7、RERANK_H 6/7、FUSE 4/8、FUSE_H 5/8。

### 2.5 五 bank 并列汇总（RERANK → RERANK_H；不 pool）
| bank | n | all@5 RERANK→H | all@10 RERANK→H |
|---|---|---|---|
| P2R-13 | 24 | 11→11（3 升/3 降） | 18→21 |
| P2R-16 | 8 | 5→6（1 升/0 降） | 7→7 |
| P2R-24 | 10 | 3→3（1 升/1 降） | 5→7 |
| P2R-27 | 12 | 4→8（4 升/0 降） | 8→10 |
| P2R-28 | 13 | 2→4（2 升/0 降） | 6→9 |

## 3. 解释与边界
- 在 P2R-13（n=24，最大 bank）上，heading+body reranker 相对 body-only reranker 的 all@5 为 11→11（3 升/3 降），all@10 18→21（+3），micro 68.75→72.92%，any 22→24；primary all@5 无计数差。P2R-16（n=8）all@5 5→6（HQ40），all@10 持平 7→7。即 P2R-29 在 P2R-27/P2R-28 上观察到的 all@5 方向在此两 bank 不同：一个持平、一个小幅 +1；all@10 在两 bank 均为 0 或 +3。
- 五 bank 并列（不 pool）：all@5 的 RERANK_H−RERANK 计数差为 0,+1,0,+4,+2；all@10 为 +3,0,+2,+2,+3。所有差异均为描述性配对计数；n=8–24、post-hoc、无 p/CI/bootstrap；bank 间同旧 DB/共享 chunk 632/候选交 445（P2R-13/16），P2R-24/27 同旧 DB，P2R-28 新 DB，均不可并池/不可当独立复现。
- FUSE_H 在 P2R-13 all@5 11 vs FUSE 10（+1），在 P2R-16 5 vs 4（+1），但 all@10 P2R-13 20 vs 18（+2）、P2R-16 7 vs 8（−1）；FUSE 由 P2R-13 重建（非冻结）需注意。
- 该诊断只回答“reranker 输入加标题是否改变排序”的描述性差异；输入同时改变标题语义/长度/重复，不能归为修复/因果；P2R-28 的 RERANK 下滑不能归因单一因素；不称验证/确认/独立/外部/泛化/accuracy/提升/修复；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：验证/确认/证明/复现/独立/外部/held-out/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/改善/优于/有效/可靠/稳定/上线/胜出/修复/排序；P2R-28 掉队=漏 heading；标题语义有效；FUSE_H 更优；`confirmatory_supported=0`。
