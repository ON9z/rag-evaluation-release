# P2R-12 提案草案：查询语言（中文 vs 翻译英文）对 dense/RRF 检索的影响 + 交叉编码器 rerank（P2R-10 frozen bank，same-bank exploratory follow-up；2026-12-27）

## 0. 触发证据（已发生、可复核）
- P2R-11（`p2r11_report.md`）在 P2R-10 frozen bank（24 queries/48 units/43 docs/13 topics）上：ZH dense（中文原 query）+ EN BM25 → RRF B=100 的 `all_required_units@5` = **5/24**；candidate_all@100 = **24/24**；A2_standard = 7/24；A2 union candidate = 23/24（HQ26 miss）。⇒ 候选覆盖率与 top5 覆盖之间存在大落差（5 vs 24），ranking/fusion 是主要瓶颈，而非候选缺失（HQ26 除外）。
- 旧面板 pilot（仅用于假设生成，不是 P2R-10 bank 结果；`p2r12_pilot_old_final24_dense_lang.json`）：P2R-5 final24 旧 DB 上用同 MiniLM（max_seq=256）仅换 dense 查询语言：ZH dense all@5 0/24、all@10 4/24、candidate@50 14/24、any@5 11/24；**EN translated dense all@5 1/24、all@10 6/24、candidate@50 17/24、any@5 17/24**。方向提示英文 query dense 更好，但仅 24 条旧 pilot，不能外推；P2R-12 在 P2R-10 bank 上作同 bank 探索性检验。
- 文献（查资料）：ACL 2025 Ammann et al. question decomposition（decomp→subquery retrieval→merge/rerank）；arXiv:2608.12820（2026）比较 Query Translation vs Cross-Lingual Embeddings，报告多语言 embedding 在低资源 CLIR 强；arXiv:2305.03950 跨语言 dense 需在 relevance 与 language alignment 同时训练；Ragas 区分 retrieval context 与 generation/faithfulness。均不能直接外推本 MiniLM/中文→英文设置。

## 1. 研究问题（单一 primary，不择优）
- **P1（唯一 primary）**：`EN_RRF_B100` vs `ZH_RRF_B100`（= P2R-11 D_B100 重新计算并逐位复核），`all_required_units@5;B=100`（n=24）。唯一改变变量：dense 编码是中文原 query 还是已审计的英文翻译 query；两臂共享同一英文 BM25 列表（同一 query_en 文本）、同一 MiniLM 模型/256 配置、同一 RRF k=60 与 top100 预算（dense100+BM25 100=200 raw）。
- **Secondary components**：`EN_dense_B50` vs `ZH_dense_B50` 单组件；`EN_RRF_B50` operational。
- **Secondary rerank arm**：`EN_RRF_rerank_B100`：对 EN_RRF_B100 top100 用本地 `models/bge-reranker-base`（CrossEncoder，CUDA，max_length=512，batch32，输入英文 query + chunk `text`，tie `(-score,chunk_id)`，同 P2R-5 E 配置）重排，报 top5/top10/top50；只作 secondary pipeline，不替代 primary。运行前实测 reranker token 截断；若截断 >0 则标 `truncation_affected` 且不解释该臂，primary 不受影响。
- 不做：A2/分解、BM25 参数、RRF 权重/深度网格、BGE-M3、其他 reranker、answer generation、换 bank。全部 secondary 都报告，不选 best。

## 2. 数据/资产（frozen，不修改）
- `p2r10_bank.json` sha `310ee0b0…`；`p2r11_gold_units.json`（48/48 acceptable，Python3.14 Unicode16 body text）；`p2r11_queries_en.json`（full 翻译，已由 Hy4.1 审计 24/24 pass，audit_leak 0；sha 固定）；`rag_p2_arxiv_ext_bge_b.db` sha `eb31ae65…`（255 docs/1241 chunks）；MiniLM snapshot `e8f8c211…` max_seq 256、tokenizer 256 断言；`models/bge-reranker-base` 本地。
- **Same-bank 披露**：本设计是在看到 P2R-11 结果后对同一 P2R-10 bank 提的 follow-up；标 `same_bank_exploratory_followup`；不能称独立验证/确认性；P2R-11 与 P2R-12 构成同一 bank 的多重探索，需并列报告、无 p 值。
- 预检：gold 48/48；ZH_RRF_B100 重算与 `p2r11_retrieval_raw.json` 的 D_B100 top5/top10/top50 24/24 逐位一致（否则 Stop）；EN 与 ZH 的 BM25 top100 列表逐 query 相同（断言）；Reranker 离线加载做 1 条 smoke；token 长度/截断统计；MiniLM 256 断言；`ZH_dense`/`EN_dense` 用同 emb 矩阵。

## 3. 指标/统计（同 P2R-11 冻结口径；exploratory_only）
- primary：`all_required_units@5;B=100`；secondary：all@10、unit recall micro/macro@5、any@5、doc_represented@5、candidate_all@100、candidate_unit_recall、doc_coverage@B=100、unit_first_ranks（top100 内首次；None 报）、top5_unique_docs/repeat_slot_rate/gold_acceptable_slots。
- 配对：2×2 a,b,c,d/tie、Δ、b/c 逐 query；`mcnemar_p: null`（不计算/不解读）；query bootstrap 标 unclustered_display；doc two-way pigeonhole/node/topic cluster bootstrap 均 post-hoc sensitivity（B=5000、fixed seed）；LODO doc 43/topic 13 范围/变号；discordant unique docs/components、effective_clusters<10 → exploratory_only；全部 shared/near-dup/nearest-old 分层与排除敏感性、逐 topic 表、shared-chunk 4 对、HQ10/HQ21 分别/同时排除。
- 不做任何推断性检验/确认性结论；`confirmatory_supported=0`。

## 4. 停止线/不能说的话
- Stop：gold/units 不一致；ZH_RRF 复算不匹配；BM25/EN 共享列表不一致；MiniLM 256 断言失败；reranker 加载失败（可只停 rerank、primary 继续？预注册：reranker 离线/加载失败则停 rerank 臂并报，primary 仍跑）；prompt/模型/hash 漂移；实现偏离未记录；任何结果驱动的事后改 query 翻译/阈值/臂。
- 不能说：确认性/独立验证/显著/非劣/趋势/SOTA/可外推 255 docs 或 1738；不能把英文 dense 的旧 pilot 当 P2R-10 结果；不能把 same-bank follow-up 说成独立；不能把 all@5 当 answer accuracy；不能选 best；`confirmatory_supported=0`。
