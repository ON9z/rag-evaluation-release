# P2R-34 预注册：剔除 title-only chunks 重建检索索引的配对消融（post-hoc；2026-12-30）

> 依据 `advisor_reply_p2r34.md`（及运行前专家/统计审计，见 worker_*.md）。**本 prereg + preflight/manifest_pre 先行。** 不改冻结 raw/gold/DB。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 背景/范围
- P2R-32 发现 doc_represented@5 可由 title-only chunk（`N(text)==N(heading)`）单独满足（六 bank BASE 2/76、RERANK 3/76、FUSE 3/76 行）；P2R-29/30/31 的“top-k 内剔 title-only 后回填”描述上从未降低六 bank BASE/RERANK/FUSE 的 all@5/10。本试验做**真正重建候选池**的干预：把 title-only chunks 从检索索引/候选池剔除（BM25 IDF 按 body 语料重算、dense/reranker 只对 body chunks 排序），比较冻结臂与 body-only 索引臂。
- 五 bank（均存冻结完整 top100 raw，用于全量正控；P2R-31 未存完整 top100，不纳入）：P2R-13（n=24，旧 DB）、P2R-16（n=8，旧 DB）、P2R-24（n=10，旧 DB）、P2R-27（n=12，旧 DB）、P2R-28（n=13，新 DB `rag_p2r28_corpus_bge.db`）。旧 DB 1241 chunks（title-only 253，body 988）；新 DB 760 chunks（title-only 141，body 619）。
- `design_label="title_only_chunk_exclusion_retrieval_ablation"`；post-hoc；`blind_to_trigger_evidence=false`；`p2r29/30/32_result_visible=true`；`confirmatory_supported=0`。

## 1. 数据/索引与臂
- title-only 定义：`N(text)==N(heading)`（N=NFKC→casefold→去空白）；断言五 bank 金标 `acceptable` chunks 均非 title-only；body chunks = 其余；每 DB body chunks≥100。
- 模型冻结：MiniLM snapshot `e8f8c2…`（max_seq_length/tokenizer 256；texts=`heading+'\n'+text`）；BM25 jieba k1=1.5 b=0.75（tokenize 同冻结脚本）；RRF k=60；BGE reranker-base（max512/batch32/sigmoid、body 输入）；device cuda、fp32；同一 tokenizer/模型 hash 校验。
- **正控（全 chunks 复现冻结；字段已核）**：BASE/RERANK/FUSE 仅 RERANK 存有 100 分数数组（`scores_aligned_to_base`），BASE/FUSE 无冻结分数。正控：①BASE/dense/BM25/FUSE ID 列表与冻结 raw 全等（p2r13_rerank_raw `base_top100`/`rerank_top100` + p2r12 dense/bm25 组件；p2r16/24/27/28 raw `BASE`/`RERANK`/`FUSE`）；②RERANK 全 100 分数 max|Δ|≤1e-4 且排序复现 `RERANK`；③P2R-13 无冻结 FUSE full-100，仅比 rows top5/10（由冻结 BASE/RERANK 重建）；其余 bank FUSE top100 全等；④重复/乱序 RERANK 分数 max|Δ|≤1e-4、top5 无差异。不满足 → Stop。
- **Body-only 臂（剔除 title-only chunks）**：
  - `BASE_nf`：dense（MiniLM 对 body chunks 的已算向量排序 top100）+ BM25（**在 body chunks 上重新拟合 IDF/avgdl**）→ RRF60 top100。
  - `RERANK_nf`：同 BASE_nf 的 body top100 候选，CrossEncoder body 输入 `(query_en, text)`，按 (-score,id) 排序。
  - `FUSE_nf`：RRF60(BASE_nf, RERANK_nf) top100。
  - 对照：冻结 `BASE`/`RERANK`/`FUSE`（含 title-only chunks 的原始索引）。
- query_en/gold 用各 bank 冻结文件原样（P2R-13: p2r13_rerank_raw + p2r11_gold_units；P2R-16: p2r16_retrieval_raw + p2r16_gold_units；P2R-24/27/28: 各自 raw/gold）。
- token：MiniLM texts max≤256；reranker query+doc token 不截断 max≤512；否则 Stop。乱序候选复测 RERANK_nf 分数 max|Δ|≤1e-4 且 top5 同；NaN → Stop。

## 2. 分析（exact counts；无 p/CI/bootstrap）
- **Primary**：五 bank 分别报 `BASE_nf vs BASE`、`RERANK_nf vs RERANK`、`FUSE_nf vs FUSE` 的 all_required_units@5（分母 n）；逐 query 2×2 转移 improved/same/worse 与 pids；bank 级（n=5 bank，单位=bank）improved/tie/worse 计数（分别 three pair）。
- **Secondary**：all@10、micro unit recall@5（2n）、any@5、doc_represented@5（nf 臂自动排除 title-only；冻结臂按原值另报 non-title 口径）、candidate_all@100（body 池上界，B=100）、逐 query 表、top5/top10 ids、候选池 body 数；冻结臂与 nf 臂的分差；五 bank 不 pool。
- **敏感性**：无（除每 bank 指标）；不事后调 k/阈值/tokenizer。
- 不报 p/CI/bootstrap；不跨 bank 合并/比差值；不把五 bank 当独立（旧 DB 4 bank 重叠、新 DB 1 bank）。

## 3. Stop / 措辞
- Stop：DB/raw/gold hash 不符；正控 top100 ID/分数/FUSE 不符；金标 acceptable 含 title-only；body chunks<100；token>512/NaN/OOM；乱序不稳；事后改口径/臂/分母。
- 不能写：修复/提升/改善/优于/确认/验证/证明/复现/独立/泛化/显著/p/CI/bootstrap/因果/机制/趋势/有效/可靠/稳定/胜出；只写描述性差异/转移计数；post-hoc 且五 bank 重叠；`confirmatory_supported=0`。
