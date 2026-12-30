# P2R-31 报告：新快照前瞻检验 heading+body reranker（primary all@10；2026-12-30）

> 标签：`new_snapshot_heading_reranker_prospective_check`；`exploratory_only`；`post_hoc_hypothesis_on_new_snapshot`；`blind_to_trigger_evidence=false`；`p2r29/30_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r31_prereg.md`；各阶段 preflight/manifest_pre 先行；顾问 `advisor_reply_p2r31.md`；运行前审计 `worker_p2r31_design_audit.md`、`worker_p2r31_stats_audit.md`。n=9 eligible；无 p/CI/bootstrap。

## 1. 设计
- 假设来源（post-hoc）：P2R-29/30 五 bank 上 RERANK_H（heading+body）−RERANK（body-only）的 all@10 差 +3,0,+2,+2,+3（全非负），all@5 差 0,+1,0,+4,+2（混合）；本试验在**新快照新 docs** 上检验 all@10（primary）及 all@5（secondary）；时间前瞻≠确认。
- 抓取：5 类 cs.CL/cs.LG/cs.CV/cs.AI/cs.IR 各 start=40 与 80 两页 max40=400 raw（10 请求 HTTP 200、原始 XML 冻结于 `p2r31_raw/`）；每页恰 40 条，同类两页无重复 id；published 2026-12-21…28。
- 去重/截取：旧池 1099 ids/1101 titles/1099 fps（ext DB 255 ∪ p2r9_ext_docs 364 ∪ arxiv_public_docs 330 ∪ P2R-28 150）；400 raw→missing 0→fetch 内重复 49→旧池 id 29（title/fp 0）→322→冻盐 `p2r31-20261230` 哈希截 150（截 172；各类目 cs.IR 38/cs.CV 38/cs.CL 33/cs.LG 21/cs.AI 20）；与旧池零 id/title/摘要指纹交。
- 新 DB：`rag_p2r31_corpus_bge.db`（只含新 docs；旧 DB 不动）；P2R-9B 同代码（500/10/100），150 docs→**744 chunks**；bge-small-zh-v1.5 max512 normalize；DB sha `39b8bb4a…`。
- 配对：新 DB 内 bge 均值归一化余弦降序不重叠贪心 20 对（cos 0.834–0.883；40 docs）；`p2r31_pairs20.json`（sha `423a8382…`）。
- 作者：DeepSeek v4 flash API 5 批×4（seed 20261262；P2R-10 规则；pid P2R31Cxxx）；5/5 首次通过。
- 确定性 gate：usable 9/20（unusable 11：C003,C007,C008,C010,C011,C014,C015,C017,C018,C019,C020）；deterministic pass 9/9（excluded 0）。
- clean audit：DeepSeek v4 flash（同作者家族，非独立；模板不含“独立”）；2 批 9/9 PASS；技术失败 0。
- 资格：9 条 clean queries 的 18 units quote 在其 doc chunk body 中 N 匹配均 ≥1（0 命中 0；multi units 1：C002-A[537,538]）；eligible n=9（≥8）。
- 翻译：DeepSeek 9/9；QA 无 CJK/实体子串无缺/无新数字；无回译（限制）。
- 检索（新 DB）：MiniLM e8f8c2… max256；BM25 jieba k1=1.5 b=0.75；BASE top100；CrossEncoder bge-reranker-base max512 batch32 sigmoid；RERANK body-only、RERANK_H heading+body；FUSE=RRF60(BASE,RERANK)、FUSE_H=RRF60(BASE,RERANK_H)；token max body 237/H 248（>512=0）；乱序复测 max|Δ| body 9.54e-7/H 6.40e-10，top5 无差异；**正控**：P2R-28 首 query body 重打分 top5 == 冻结 RERANK top5（通过）。

## 2. 结果（exact counts；n=9，units=18；无 p/CI/bootstrap）
### 2.1 各臂汇总（all/any/docrep/cand_all 分母 n=9；micro 18 units；title@5/10 为 title-only chunk 数）
| 臂 | all@5 | all@10 | micro@5 | any@5 | docrep@5 | cand_all@100 | title@5/@10 |
|---|---|---|---|---|---|---|---|
| BASE | 5 | 7 | 77.78% | 9 | 6 | 9 | 3/11 |
| RERANK | 5 | 9 | 66.67% | 7 | 9 | 9 | 9/13 |
| **RERANK_H** | 6 | 9 | 83.33% | 9 | 8 | 9 | 3/10 |
| FUSE | 5 | 8 | 77.78% | 9 | 8 | 9 | 6/12 |
| FUSE_H | 6 | 7 | 83.33% | 9 | 8 | 9 | 2/12 |
### 2.2 Primary：all@10 RERANK → RERANK_H
- **improved 0 / same 9 / worse 0**（9→9；pids 全同）；即本新快照上 primary all@10 未观察到计数差。
### 2.3 Secondary：all@5 及其它配对
- RERANK → RERANK_H：**improved 2（C002,C006）/ same 6 / worse 1（C005）**（5→6）；BASE→RERANK 3/3/3（升 C001,C005,C013；降 C002,C006,C009）；BASE→RERANK_H 2/6/1（升 C001,C013；降 C009）；BASE→FUSE 2/5/2；BASE→FUSE_H 2/6/1；RERANK_H→FUSE_H 0/9/0；RERANK→FUSE 1/7/1。
- all@10 其它：BASE→RERANK 2/7/0（C004,C005）；BASE→RERANK_H 2/7/0（C004,C005）；RERANK→RERANK_H 0/9/0；BASE→FUSE 1/8/0（C004）；BASE→FUSE_H 0/9/0；RERANK_H→FUSE_H 0/7/2（降 C004,C005）；RERANK→FUSE 0/8/1（C005）。
### 2.4 候选级配对（900 对）与敏感性
- Δscore（H−body）：中位 −2.83e-6，p95 +0.000383，范围 [−0.628,+0.902]，正/负/零 = 230/669/1；Δrank 中位 0，p95 +38，范围 [−79,+86]，正/负/零 = 435/429/36；top5 进出 16/16，top10 进出 27/27。
- 剔除 title-only chunk 后 all@5/all@10：BASE 5/7、RERANK 5/9、RERANK_H 6/9、FUSE 6/8、FUSE_H 6/8。

## 3. 解释与边界
- 在新快照（150 新 docs/744 chunks；40 docs→20 对→9 eligible）上，primary all@10 的 RERANK_H vs RERANK 为 9→9（0 升/9 同/0 降）；未观察到 P2R-29/30 五 bank 上 all@10 的非负差方向。secondary all@5 为 5→6（2 升/1 降）。六 bank 并列（不 pool）all@10 RERANK→RERANK_H 差：P2R-13 +3、P2R-16 0、P2R-24 +2、P2R-27 +2、P2R-28 +3、P2R-31 0（n=24/8/10/12/13/9）。
- 新快照为 5 类 start=40/80 两页、盐哈希截 150、非随机/非代表；DeepSeek 兼作者/审计/翻译（同族）；无 human/第三家族；无回译；n=9（单条 11.1pp）；新 DB 744 chunks 与旧 DB/P2R-28 不同；与旧 bank/P2R-24..30 仅并列不 pool/比差值；不称确认/验证/独立/泛化/accuracy/因果/提升/修复；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：确认/验证/证明/复现/独立/外部/held-out/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/改善/优于/有效/可靠/稳定/上线/胜出/修复/排序/稳健/支持；前瞻≠确认；`confirmatory_supported=0`。
