# P2R-34 报告：剔除 title-only chunks 重建 body-only 检索索引的配对消融（post-hoc；2026-12-30）

> 标签：`title_only_chunk_exclusion_retrieval_ablation`；`exploratory_only`；`post_hoc=true`；`blind_to_trigger_evidence=false`；`p2r29/30/32_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r34_prereg.md`；preflight/`p2r34_manifest_pre.json` 先行；顾问 `advisor_reply_p2r34.md`；运行前审计 `worker_p2r34_design_audit.md`、`worker_p2r34_stats_audit.md`。无 p/CI/bootstrap。

## 1. 设计
- 背景：P2R-32 发现 doc_represented@5 可由 title-only chunk（`N(text)==N(heading)`）单独满足（BASE 2/76、RERANK **5/76**［P2R-32 报告原写 3/76，已订正］、FUSE 3/76 行）；P2R-29/30/31 的“top-k 后过滤回填”在六 bank 上未降 all@5/10（审计指出属筛除后前移的机械结果，不作为证据）。本试验**重建 body-only 索引**：把 title-only chunks 从检索候选池剔除，dense/BM25/reranker 只对 body chunks 排序（BM25 在 body 语料上重算 IDF/avgdl；dense/BM25 文本约定仍 `heading+'\n'+text`；reranker body 输入不变）。
- 五 bank（均存冻结完整 top100 raw；P2R-31 缺完整 raw，不纳入）：P2R-13（n=24，旧 DB 1241 chunks：title 253/body 988）、P2R-16（n=8，旧 DB）、P2R-24（n=10，旧 DB）、P2R-27（n=12，旧 DB）、P2R-28（n=13，新 DB 760 chunks：title 141/body 619）；合计 67 query-bank 观测（旧 DB 4 bank 重叠、与 P2R-28 不同库，不独立/不 pool）。五 bank gold acceptable∩title-only=0（冻结 acceptable 原样使用；P2R-13 不用 acceptable_if_heading_included）。
- 臂：冻结 `BASE`/`RERANK`/`FUSE`；body-only `BASE_nf`（dense top100 over body + BM25_body RRF60）、`RERANK_nf`（同候选 body 输入）、`FUSE_nf`=RRF60(BASE_nf,RERANK_nf)。
- **正控（全 chunks 复现冻结；字段已核）**：BASE ID 列表全等；RERANK 排序全等 + 全 100 分数与冻结 `scores_aligned_to_base` 的 max|Δ|=**0.0**；FUSE top100 全等（P2R-13 无冻结 FUSE，比 rows top5/10）；全部通过。乱序 RERANK_nf 复测 max|Δ|：5.9e-7…2.68e-6，top5 无差异；token（query+doc 不截断）max 181/196/206/194/255（五 bank），>512=0。

## 2. 结果（exact counts；五 bank 分开；无 p/CI/bootstrap）
### 2.1 各臂汇总（all/any/docrep/cand_all 分母 n；micro 2n；title@5 为 top5 中 title-only chunk 数）
| bank | 臂 | all@5 | all@10 | micro@5 | any@5 | docrep@5 | cand_all@100 | title@5 |
|---|---|---|---|---|---|---|---|---|
| P2R-13 (n=24) | BASE | 6 | 16 | 54.17% | 20 | 18 | 24 | 20 |
| | BASE_nf | 8 | 17 | 60.42% | 21 | 20 | 24 | 0 |
| | RERANK | 11 | 18 | 68.75% | 22 | 23 | 24 | 13 |
| | RERANK_nf | 12 | 18 | 70.83% | 22 | 21 | 24 | 0 |
| | FUSE | 10 | 18 | 68.75% | 23 | 22 | 24 | 17 |
| | FUSE_nf | 11 | 19 | 72.92% | 24 | 20 | 24 | 0 |
| P2R-16 (n=8) | BASE | 3 | 6 | 50.00% | 5 | 6 | 8 | 2 |
| | BASE_nf | 4 | 6 | 62.50% | 6 | 8 | 8 | 0 |
| | RERANK | 5 | 7 | 81.25% | 8 | 8 | 8 | 3 |
| | RERANK_nf | 5 | 7 | 81.25% | 8 | 7 | 8 | 0 |
| | FUSE | 4 | 8 | 75.00% | 8 | 8 | 8 | 3 |
| | FUSE_nf | 4 | 8 | 75.00% | 8 | 8 | 8 | 0 |
| P2R-24 (n=10) | BASE | 1 | 5 | 45.00% | 8 | 5 | 9 | 5 |
| | BASE_nf | 2 | 5 | 55.00% | 9 | 7 | 9 | 0 |
| | RERANK | 3 | 5 | 60.00% | 9 | 8 | 9 | 5 |
| | RERANK_nf | 4 | 5 | 65.00% | 9 | 8 | 9 | 0 |
| | FUSE | 4 | 6 | 60.00% | 8 | 9 | 9 | 4 |
| | FUSE_nf | 3 | 6 | 60.00% | 9 | 9 | 9 | 0 |
| P2R-27 (n=12) | BASE | 3 | 7 | 58.33% | 11 | 9 | 11 | 6 |
| | BASE_nf | 3 | 8 | 58.33% | 11 | 9 | 11 | 0 |
| | RERANK | 4 | 8 | 58.33% | 10 | 11 | 11 | 7 |
| | RERANK_nf | 6 | 8 | 66.67% | 10 | 11 | 11 | 0 |
| | FUSE | 3 | 7 | 58.33% | 11 | 11 | 11 | 7 |
| | FUSE_nf | 3 | 7 | 58.33% | 11 | 10 | 11 | 0 |
| P2R-28 (n=13) | BASE | 3 | 11 | 53.85% | 11 | 11 | 13 | 7 |
| | BASE_nf | 4 | 12 | 61.54% | 12 | 11 | 13 | 0 |
| | RERANK | 2 | 6 | 50.00% | 11 | 13 | 13 | 11 |
| | RERANK_nf | 2 | 6 | 53.85% | 12 | 12 | 13 | 0 |
| | FUSE | 3 | 10 | 53.85% | 11 | 13 | 13 | 10 |
| | FUSE_nf | 4 | 10 | 61.54% | 12 | 13 | 13 | 0 |
### 2.2 配对转移（冻结 → body-only；all@5 / all@10 improved/same/worse + pids）
- P2R-13：BASE→BASE_nf all5 2/22/0（HQ06,HQ09）、all10 1/23/0（HQ07）；RERANK→RERANK_nf all5 1/23/0（HQ02）、all10 0/24/0；FUSE→FUSE_nf all5 1/23/0（HQ18）、all10 1/23/0（HQ07）。
- P2R-16：BASE→BASE_nf all5 1/7/0（HQ39）、all10 0/8/0；RERANK→RERANK_nf 0/8/0；FUSE→FUSE_nf 0/8/0。
- P2R-24：BASE→BASE_nf all5 1/9/0（P2R24C014）、all10 0/10/0；RERANK→RERANK_nf all5 1/9/0（P2R24C015）、all10 0/10/0；FUSE→FUSE_nf all5 0/9/1（P2R24C004 降）、all10 0/10/0。
- P2R-27：BASE→BASE_nf all5 0/12/0、all10 1/11/0（P2R27C020）；RERANK→RERANK_nf all5 2/10/0（P2R27C009,P2R27C016）、all10 0/12/0；FUSE→FUSE_nf 0/12/0。
- P2R-28：BASE→BASE_nf all5 1/12/0（P2R28C020）、all10 1/12/0（P2R28C019）；RERANK→RERANK_nf 0/13/0；FUSE→FUSE_nf all5 1/12/0（P2R28C020）、all10 0/13/0。
### 2.3 bank 级方向计数（n=5 bank；单位=bank；不推断）
| 对比 | all@5 升/平/降（各 bank 差） | all@10 升/平/降（各 bank 差） |
|---|---|---|
| BASE_nf − BASE | 4 / 1 / 0（+2,+1,+1,0,+1） | 3 / 2 / 0（+1,0,0,+1,+1） |
| RERANK_nf − RERANK | 3 / 2 / 0（+1,0,+1,+2,0） | 0 / 5 / 0（全 0） |
| FUSE_nf − FUSE | 2 / 2 / 1（+1,0,−1,0,+1） | 1 / 4 / 0（+1,0,0,0,0） |

## 3. 解释与边界
- 将 title-only chunks 从索引移除（body-only 候选池重建；BM25 IDF 重算）后：BASE_nf 相对 BASE 的 all@5 在五 bank 上 4 升/1 平/0 降（逐 query 2/22/0、1/7/0、1/9/0、0/12/0、1/12/0），all@10 3/2/0；RERANK_nf 相对 RERANK all@5 3/2/0、all@10 全平；FUSE_nf 相对 FUSE all@5 2/2/1（P2R24C004 降 1），all@10 1/4/0。
- 正控全部通过（BASE ID 全等、RERANK 排序全等+分数 maxdiff 0.0、FUSE 全等或 top5/10 一致、乱序稳定、token≤255）；title-only chunk 在 nf 臂 top5 计数恒 0；docrep@5 在 nf 臂自动为 non-title 口径（如 RERANK P2R13 23→21、P2R28 13→12）。
- 该干预只改变候选池成员（剔除 title chunks；BM25 重算 IDF/avgdl；dense/reranker 文本约定不变）；五 bank 重叠/同旧 DB、post-hoc、n=8–24、无 p/CI/bootstrap；不能称修复/提升/验证/泛化/因果/稳健；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写：修复/提升/改善/优于/证明/验证/确认/泛化/复现/独立/显著/p/CI/bootstrap/因果/机制/趋势/有效/可靠/稳定/胜出/准确率/accuracy/支持/一致；只报描述性差异与转移计数；`confirmatory_supported=0`。
