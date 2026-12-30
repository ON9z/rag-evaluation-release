# P2R-29 报告：reranker 输入 heading+body vs body-only 的冻结候选配对消融（post-hoc；2026-12-30）

> 标签：`reranker_input_format_paired_ablation`；`exploratory_only`；`post_hoc=true`；`blind_to_trigger_evidence=false`；`p2r24/27/28_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r29_prereg.md`；预检/`p2r29_manifest_pre.json` 先行；顾问 `advisor_reply_p2r29.md`；运行前审计 `worker_p2r29_design_audit.md`、`worker_p2r29_stats_audit.md`。无 p/CI/bootstrap；三 bank 分开报告。

## 1. 定义缺陷与设计
- 发现的不一致：冻结检索栈（P2R-16/24/27/28 同一 `eval_p2r16_heldout.py`）中，dense(MiniLM) 与 BM25 的文档输入为 `heading+'\n'+text`（含标题），但 CrossEncoder reranker 输入为 `(query_en, chunk text)` **仅正文**（`ce.predict([(q,chunks[c]['text'])...])`；bge-reranker README 说明 reranker 输入 question+document）。P2R-28 新语料上 RERANK all@10 6/13 低于 BASE 11/13、FUSE 10/13；title-only chunks 占 RERANK top10 17/130（12/13 queries）。
- 三 bank（不并池）：P2R-24（旧 DB 1241 chunks，n=10）；P2R-27（旧 DB，n=12）；P2R-28（新 DB 760 chunks，n=13）。固定候选 = 各 query 的 BASE top100（100 unique）；query_en 与 raw 一致；模型 `models/bge-reranker-base`（config `289adf7a…`/safetensors `ced967c4…`/tokenizer `9eb652ac…`）；Python 3.11、fp32、cuda、batch32、max512、默认 Sigmoid；同 ce 同序。
- 臂：BASE（冻结）、RERANK（冻结 body-only）、**RERANK_H**（同候选，输入 heading+'\n'+text，按 (-score,id) 排序）、FUSE（冻结 body-only）、**FUSE_H**（RRF k60(BASE,RERANK_H)）。
- 正控/稳定性：body-only 重打分 top5 与冻结 RERANK top5 全部一致；候选乱序复测 max|Δ|：body 1.97e-6/1.19e-6/8.64e-7，H 1.17e-7/1.43e-6/3.09e-7（三 bank），top5 均无差异；token 总数（query+doc，不截断）：body max 181/194/241，H max 206/216/253，>512=0。
- title-only chunk 定义 N(text)==N(heading)：旧 253/1241，新 141/760；金标 acceptable 全非 title-only。

## 2. 结果（exact counts；三 bank 分开；无 p/CI/bootstrap）
### 2.1 臂汇总（all/any/docrep/cand_all 分母 n；micro 2n；title5/10 为 top5/10 中 title-only chunk 数）
| bank | 臂 | all@5 | all@10 | micro@5 | any@5 | docrep@5 | cand_all@100 | title@5/@10 |
|---|---|---|---|---|---|---|---|---|
| P2R-24 (n=10) | BASE | 1 | 5 | 45.00% | 8 | 5 | 9 | 5/10 |
| | RERANK | 3 | 5 | 60.00% | 9 | 8 | 9 | 5/9 |
| | **RERANK_H** | 3 | **7** | 60.00% | 9 | 8 | 9 | 2/7 |
| | FUSE | 4 | 6 | 60.00% | 8 | 9 | 9 | 4/11 |
| | FUSE_H | 3 | 6 | 60.00% | 9 | 8 | 9 | 4/10 |
| P2R-27 (n=12) | BASE | 3 | 7 | 58.33% | 11 | 9 | 11 | 6/12 |
| | RERANK | 4 | 8 | 58.33% | 10 | 11 | 11 | 7/15 |
| | **RERANK_H** | **8** | **10** | **75.00%** | 10 | 12 | 11 | 3/15 |
| | FUSE | 3 | 7 | 58.33% | 11 | 11 | 11 | 7/14 |
| | FUSE_H | 3 | 9 | 58.33% | 11 | 10 | 11 | 5/14 |
| P2R-28 (n=13) | BASE | 3 | 11 | 53.85% | 11 | 11 | 13 | 7/16 |
| | RERANK | 2 | 6 | 50.00% | 11 | 13 | 13 | 11/17 |
| | **RERANK_H** | **4** | **9** | **61.54%** | 12 | 11 | 13 | 6/16 |
| | FUSE | 3 | 10 | 53.85% | 11 | 13 | 13 | 10/17 |
| | FUSE_H | 2 | 10 | 57.69% | 13 | 11 | 13 | 5/15 |

### 2.2 配对臂间转移（all@5；improved/same/worse；n=该 bank）
- P2R-24：BASE→RERANK 2/8/0（升 C010,C016）；BASE→RERANK_H 2/8/0（升 C014,C016）；RERANK→RERANK_H 1/8/1（升 C014，降 C010）；BASE→FUSE 3/7/0；BASE→FUSE_H 2/8/0；RERANK_H→FUSE_H 0/10/0；RERANK→FUSE 1/9/0。
- P2R-27：BASE→RERANK 1/11/0（升 C004）；**BASE→RERANK_H 5/7/0**（升 C001,C004,C005,C009,C016）；**RERANK→RERANK_H 4/8/0**（升 C001,C005,C009,C016）；BASE→FUSE 0/12/0；BASE→FUSE_H 0/12/0；RERANK_H→FUSE_H 0/7/5（降 C001,C004,C005,C009,C016）；RERANK→FUSE 0/11/1（降 C004）。
- P2R-28：BASE→RERANK 1/10/2（升 C016；降 C006,C015）；BASE→RERANK_H 3/8/2（升 C011,C013,C016；降 C006,C015）；RERANK→RERANK_H 2/11/0（升 C011,C013）；BASE→FUSE 2/9/2；BASE→FUSE_H 1/10/2；RERANK_H→FUSE_H 0/11/2（降 C011,C016）；RERANK→FUSE 1/12/0（升 C013）。

### 2.3 候选级配对（同 query 同候选；每 bank n×100 对）
- P2R-24（1000 对）：Δscore（H−body）中位 −1.3e-5，p95 +0.0217，范围 [−0.497, +0.771]，正/负/零 = 297/703/0；Δrank（H−body，正=降）中位 +1，p95 +29，范围 [−93,+81]，正/负/零 = 507/452/41；top5 进出 15/15，top10 进出 24/24。
- P2R-27（1200 对）：Δscore 中位 −4.2e-6，p95 +0.0504，范围 [−0.840,+0.891]，正/负/零 = 414/786/0；Δrank 中位 +1，p95 +33.05，范围 [−90,+91]，正/负/零 = 617/536/47；top5 进出 18/18，top10 进出 40/40。
- P2R-28（1300 对）：Δscore 中位 −7.7e-7，p95 +0.0358，范围 [−0.792,+0.956]，正/负/零 = 360/940/0；Δrank 中位 +1，p95 +39.05，范围 [−90,+81]，正/负/零 = 663/606/31；top5 进出 23/23，top10 进出 41/41。
- 注入 heading 后 title-only chunk 在 top5/10 数下降（如 P2R-24 RERANK 5/9→RERANK_H 2/7；P2R-27 7/15→3/15；P2R-28 11/17→6/16）。

### 2.4 敏感性（仅描述）
- 剔除 title-only chunk 后取前 5/10（all@5/all@10）：
  - P2R-24：BASE 2/5、RERANK 4/5、RERANK_H 4/7、FUSE 4/6、FUSE_H 3/6。
  - P2R-27：BASE 3/8、RERANK 6/8、RERANK_H 9/11、FUSE 3/7、FUSE_H 5/10。
  - P2R-28：BASE 4/12、RERANK 2/6、RERANK_H 5/9、FUSE 4/10、FUSE_H 2/10。
- 候选对按 query 聚类（非独立）；tokens/截断均 0；三 bank 不可并池/不可当独立样本（P2R-24/27 同旧库 1241 chunks 存在重叠，P2R-28 新库 760 chunks 不同索引空间）。

## 3. 解释与边界
- 仅把 reranker 输入从正文改为 heading+正文（同候选/同模型/同超参）后，RERANK_H 相对冻结 RERANK 的 all@5：P2R-24 3→3（1 升 1 降）、P2R-27 4→8（4 升 0 降）、P2R-28 2→4（2 升 0 降）；all@10：5→7、8→10、6→9。即该输入格式差异在三个 bank 上与排序变化同向，其中 P2R-27/P2R-28 的 all@5 变化大于 P2R-24；但这是 post-hoc 诊断，不能归为“修复”或因果（输入同时改变标题语义/长度/重复），也不能外推。
- 与 P2R-28 的观察一致：body-only RERANK 的 top10 含较多 title-only chunks（17/130），注入 heading 后 title-only chunk 仍存在（16/130），但 RERANK_H all@10 6→9（仍低于 BASE 11/FUSE 10），说明标题输入差异只解释了部分差异。
- FUSE_H 并未在 all@5 上覆盖 FUSE（P2R-24 3 vs 4、P2R-27 3 vs 3、P2R-28 2 vs 3）；P2R-27 FUSE_H all@10 9 vs FUSE 7，但 RERANK_H 单独已 10。融合与输入格式的交互未分离。
- 三 bank 为 n=10/12/13、post-hoc、候选按 query 聚类非独立、无 p/CI/bootstrap；不能写验证/泛化/accuracy/因果/提升/修复；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：验证/确认/证明/复现/独立/外部/held-out/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/改善/优于/有效/可靠/稳定/上线/胜出/修复/排序；P2R-28 掉队=漏 heading；标题语义有效；FUSE_H 更优；新库=独立验证；`confirmatory_supported=0`。
