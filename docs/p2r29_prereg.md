# P2R-29 预注册：reranker 输入 heading+body vs body-only 的冻结候选配对消融（post-hoc；2026-12-30）

> 依据 `advisor_reply_p2r29.md`、`worker_p2r29_design_audit.md`、`worker_p2r29_stats_audit.md`。**本 prereg + preflight/manifest_pre 先行。** 不改冻结 raw/gold/DB。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 背景/披露
- 发现定义不一致：P2R-16/24/27/28 检索栈中 dense(MiniLM)与 BM25 输入为 heading+'\n'+text（含标题），CrossEncoder reranker 输入为 `(query_en, chunk text)` 仅正文（`eval_p2r16_heldout.py:82` 的 `ce.predict([(q, chunks[c]['text'])...])`）；bge-reranker README 说明 reranker 输入为 question + document。P2R-28 新语料 n=13 上 RERANK all@10 6/13 低于 BASE 11/13、FUSE 10/13；title-only chunks 占 RERANK top10 17/130（12/13 queries）。
- `design_label="reranker_input_format_paired_ablation"`；post-hoc；`blind_to_trigger_evidence=false`；`p2r24/27/28_result_visible=true`；`confirmatory_supported=0`。

## 1. 数据与臂
- 三 bank 分开报告（不并池）：P2R-24（旧 DB `rag_p2_arxiv_ext_bge_b.db`，n=10，gold `p2r24_gold_units.json`，raw `p2r24_retrieval_raw.json`）；P2R-27（同旧 DB，n=12，`p2r27_*`）；P2R-28（新 DB `rag_p2r28_corpus_bge.db`，n=13，`p2r28_*`）。
- 固定候选：BASE 的 top100 列表（raw[p]['BASE']；断言 100 unique、id 范围合法）；query_en 取 raw[p]['query_en'] 并逐条与查询文件核对。
- 模型/环境：`models/bge-reranker-base`（config sha `289adf7a…`、safetensors `ced967c4…`、tokenizer `9eb652ac…`）；Python 3.11、transformers/st/torch 冻结记录；device cuda、dtype float32、batch_size 32、max_length 512、默认 Sigmoid；同 ce 同序预测。
- 臂：
  - BASE：冻结 raw[p]['BASE']（dense+BM25 RRF）。
  - RERANK：冻结 raw[p]['RERANK']（body-only 历史结果；作正控对照）。
  - RERANK_H：对同一 top100 候选，输入 `(query_en, heading+'\n'+text)`（heading 空则仅 text），按 `(-score, chunk_id)` 排序取 top100；正控：body-only 重打分排序的 top5 必须与 raw RERANK top5 相同（重复/顺序稳定性另测：shuffled 候选的分数 max|Δ|≤1e-4 且 top5 同）。
  - FUSE：冻结 raw[p]['FUSE']（历史 body-only FUSE）。
  - FUSE_H：`rrf([BASE, RERANK_H], k=60, depth=100)`（与冻结脚本同 RRF：score=Σ1/(k+rank)，rank 从 1；按 (-score, chunk_id) 排序）。
- token/截断：对每对 query+candidate 计算 body-only 与 heading+body 的 token 总数（tokenizer 不截断），报 min/median/p95/max、>512 数量、截断侧；任一方 >512 → Stop（预检/运行都查）。
- title-only chunk 定义：`N(text)==N(heading)`（旧 253/1241，新 141/760；金标 acceptable 全非 title-only）；分层报告各臂 top5/top10 中 title-only chunk 数量与涉及 query 数；另报 body 以 heading 开头的情况（防重复）。另算“剔除 title-only 后取前 5/10”的敏感性（描述）。

## 2. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary**：三 bank 各自的 all_required_units@5（分母 n）与 all@10（报同一表）；
- **Secondary**：micro unit recall@5（2n）、any@5、doc_represented@5、candidate_all@100（B/N）、逐 query 表、top5/top10 id 列表。
- **配对对比**：五臂间（BASE/RERANK/RERANK_H/FUSE/FUSE_H）查询级 all@5 improved/same/worse（0→1 改、1→0 差、同）；重点对 BASE→RERANK（冻结）、BASE→RERANK_H、RERANK→RERANK_H、BASE→FUSE_H、RERANK_H→FUSE_H；另报 micro unit 翻转（unit 分子）。
- **候选级配对**（同 query 同候选 id 对齐）：Δscore=s_H−s_body、Δrank=r_H−r_body（rank 1–100，正=降），报分数差分布（中位/p95/min/max）、rank 正/零/负计数、top5/top10 进出集合与逆序数；候选对按 query 聚类非独立，仅描述。
- **敏感性**：剔除 title-only chunk 后的 all@5/all@10（各臂）；cos/标题重复分层（body 以 heading 开头）只报计数与分数差；不事后调 k/阈值。
- 不报 p/CI/bootstrap/显著性；不跨 bank 并池/比差值；不把候选对当独立样本量。

## 3. Stop / 措辞
- 执行 Stop：源 hash/模型 hash/query/候选不符；BASE 非 100 unique；正控 top5 不符；重复/乱序分数 >1e-4；token>512；NaN/非有限；输出缺失；事后改口径/加臂。
- 不能写：验证/确认/证明/复现/独立/外部/held-out/泛化；accuracy/准确率/正确率；显著/p/CI/bootstrap；因果/机制/趋势/提升/改善/优于/有效/可靠/稳定/上线/胜出/修复/排序；P2R-28 掉队=漏 heading；标题语义有效；FUSE_H 更优；新库=独立验证；`confirmatory_supported=0`。
