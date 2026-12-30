# P2R-37 报告：body-only 索引检验扩至 P2R-31 新快照 bank（n=9；post-hoc；2026-12-30）

> 标签：`bodyonly_index_extension_p2r31`；`exploratory_only`；`post_hoc=true`；`blind_to_trigger_evidence=false`；`p2r34_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r37_prereg.md` 先行；preflight/`p2r37_manifest_pre.json` 于运行后补录（源哈希核对未变）；顾问 `advisor_reply_p2r37.md`；运行前审计 `worker_p2r37_design_audit.md`、`worker_p2r37_stats_audit.md`。无 p/CI/bootstrap。

## 1. 设计
- 对象：P2R-31 新快照 bank（n=9，18 units；DB `rag_p2r31_corpus_bge.db` 744 chunks：title-only 139/body 605；MiniLM token max 230≤256；金标 acceptable∩title-only=0）。P2R-31 因未存 full-100 raw/分数被 P2R-34 排除；本试验把同一两索引对照扩到该 bank（无新作者/judge）。
- 模型/配置：MiniLM e8f8c2… max256（texts=`heading+'\n'+text`）；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512/batch32/sigmoid、body 输入；cuda/fp32。
- 索引：**full**（全部 744 chunks）：BASE/RERANK/FUSE；**body-only nf**（剔 title-only 139 chunks；dense over 605 body；BM25 在 body 语料重算 IDF/avgdl）：BASE_nf/RERANK_nf/FUSE_nf。
- 正控（有限）：从零重建的 full 三臂 top5/top10 IDs 必须逐 query 逐条等于冻结 `p2r31_results.json` rows 的对应臂；全部通过（9 query×3 臂 top5+top10）。**说明：仅 top5/10 逐条相同，未存 full-100 raw/分数，不是重建等价/复现。**
- 不变量：nf 臂 title_top5=0（top10 亦 0）；reranker token max 237（>512=0）；乱序 rerank 复测 max|Δ|=1.61e-6、top5 无差异；候选 100 unique；gold acceptable∩title-only=0。

## 2. 结果（exact counts；n=9，units=18；无 p/CI/bootstrap）
| 臂 | all@5 | all@10 | micro@5 | any@5 | docrep@5 | cand_all@100 | title@5 |
|---|---|---|---|---|---|---|---|
| BASE | 5 | 7 | 77.78% | 9 | 6 | 9 | 3 |
| BASE_nf | 6 | 7 | 83.33% | 9 | 7 | 9 | 0 |
| RERANK | 5 | 9 | 66.67% | 7 | 9 | 9 | 9 |
| RERANK_nf | 4 | 9 | 66.67% | 8 | 8 | 9 | 0 |
| FUSE | 5 | 8 | 77.78% | 9 | 8 | 9 | 6 |
| FUSE_nf | 6 | 8 | 83.33% | 9 | 9 | 9 | 0 |
- 配对转移（full→nf；all@5 improved/same/worse + pids）：BASE→BASE_nf 1/8/0（C013）；RERANK→RERANK_nf 0/8/1（C005 降）；FUSE→FUSE_nf 1/8/0（C002）。all@10 三对均 0/9/0（无变化）。
- 与 P2R-34 五 bank 并列（不 pool；bank 级，n=6 bank）：
  - BASE_nf − BASE all@5：P2R-13 +2、P2R-16 +1、P2R-24 +1、P2R-27 0、P2R-28 +1、**P2R-31 +1**（5 升/1 平/0 降）；all@10：+1,0,0,+1,+1,0（3/3/0）。
  - RERANK_nf − RERANK all@5：+1,0,+1,+2,0,**−1**（3 升/2 平/1 降，P2R-31 C005 降）；all@10：0,0,0,0,0,0（0/6/0）。
  - FUSE_nf − FUSE all@5：+1,0,−1,0,+1,+1（3 升/2 平/1 降）；all@10：+1,0,0,0,0,0（1/5/0）。

## 3. 解释与边界
- 在 P2R-31 新快照 bank（n=9）上：BASE_nf all@5 +1（C013）、all@10 持平；RERANK_nf all@5 −1（C005 降）、all@10 持平；FUSE_nf all@5 +1（C002）、all@10 持平。RERANK_nf 的 −1 是六 bank 中首次出现（此前 P2R-34 五 bank 为 3 升/2 平/0 降）；因此“body-only 索引对 RERANK arm 不降”在纳入第六 bank 后不再成立（描述性计数 3/2/1）。
- 六 bank 中 BASE_nf all@5 5 升/1 平/0 降；FUSE_nf 3/2/1；RERANK_nf 3/2/1；全为 post-hoc、bank 非同质（旧 DB 4 同库 + 新 DB 2）、n 小（8–24）、无 p/CI/bootstrap；不能称修复/提升/验证/确认/泛化/复现/稳健；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写：修复/提升/改善/优于/证明/验证/确认/泛化/复现/等价/独立/外部/显著/p/CI/bootstrap/因果/机制/趋势/有效/可靠/稳定/胜出/准确率/accuracy/支持/一致；只报描述性差异/转移计数；`confirmatory_supported=0`。
