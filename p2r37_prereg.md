# P2R-37 预注册：body-only 索引检验扩至 P2R-31 新快照 bank（n=9；post-hoc；2026-12-30）

> 依据 `advisor_reply_p2r37.md`（及运行前审计，见 worker_*.md）。**本 prereg + preflight/manifest_pre 先行。** 不改冻结 DB/gold/rows。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 背景/范围
- P2R-34 已在五 bank（P2R-13/16/24/27/28，n=67）上发现剔除 title-only chunks 重建 body-only 索引后 BASE all@5 4升/1平/0降、RERANK 3/2/0、FUSE 2/2/1；P2R-31 bank（n=9，新快照，DB `rag_p2r31_corpus_bge.db` 744 chunks：title-only 139、body 605；MiniLM token max 230≤256）因未存 full-100 raw 被排除。本试验把同一两索引对照扩到 P2R-31（无新作者/judge 调用）。
- `design_label="bodyonly_index_extension_p2r31"`；post-hoc；`blind_to_trigger_evidence=false`；`p2r34_result_visible=true`；`confirmatory_supported=0`。

## 1. 数据/索引/臂
- P2R-31 冻结：queries_en `p2r31_queries_en.json`；gold `p2r31_gold_units.json`（n=9，units 18；gold acceptable∩title-only 断言 0）；DB 744 chunks（title 139/body 605）；冻结 `p2r31_results.json` rows 的 BASE/RERANK/FUSE top5_ids/top10_ids 仅作**有限正控**（未存 full-100 raw/分数）。
- 模型冻结：MiniLM snapshot `e8f8c2…` max256（texts=heading+'\n'+text）；BM25 jieba k1=1.5 b=0.75；RRF k60；bge-reranker-base max512/batch32/sigmoid body 输入；cuda/fp32；token：MiniLM≤256（本库 max 230 已核，assert）、reranker query+doc≤512（assert）；候选 100 unique。
- full 索引（从零重建）：BASE（dense top100 + BM25_full top100 → RRF60）、RERANK（body 输入）、FUSE=RRF60(BASE,RERANK)。**有限正控**：三臂 top5_ids 与 top10_ids 须逐 query 等于冻结 `p2r31_results.json` rows 对应臂；任一不符 → Stop；说明：仅 top5/10 一致，不称 full 索引/候选池等价或复现。
- body-only 索引 nf：剔 title-only（`N(text)==N(heading)`）chunks；dense top100 over body；BM25 在 body 语料重算 IDF/avgdl；BASE_nf/RERANK_nf/FUSE_nf 同理。
- 稳定性：reranker 候选乱序复测 max|Δ|≤1e-4 且 top5 同；nf title_top5 总数=0；NaN/缺候选/非100 → Stop。

## 2. 分析（exact counts；无 p/CI/bootstrap）
- **Primary**：all@5 `BASE_nf vs BASE`、`RERANK_nf vs RERANK`（n=9；逐 query 2×2 转移 improved/same/worse + pids）。
- **Secondary**：`FUSE_nf vs FUSE`；all@10、micro（2n）、any、docrep、candidate_all@100、title_top5；逐 query 表；与 P2R-34 五 bank 仅并列（不 pool/不合并 n/不比差值）；bank 级方向描述（本单位=bank）。
- 不报 p/CI/bootstrap；post-hoc；n=9 单条 11.1pp；不称确认/验证/泛化/前瞻/复现。

## 3. Stop / 措辞
- Stop：DB/gold/queries/rows hash 不符；金标 acceptable 含 title-only；full 三臂 top5/top10 IDs 任一与冻结 rows 不符；MiniLM token>256/reranker>512；NaN/候选非100；乱序不稳；nf title_top5≠0；事后改口径/分母。
- 不能写：修复/提升/改善/优于/证明/验证/确认/泛化/复现/独立/外部/显著/p/CI/bootstrap/因果/机制/趋势/有效/可靠/稳定/胜出/准确率/accuracy/支持/一致；只报描述差异/转移计数；`confirmatory_supported=0`。
