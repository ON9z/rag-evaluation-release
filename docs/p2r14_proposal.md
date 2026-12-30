# P2R-14 提案草案：在旧 P2R-6B bank/old 330-doc corpus 上外部验证 fixed-pool cross-encoder reranking（external-bank exploratory validation；2026-12-27）

## 0. 触发证据（已发生、可复核）
- P2R-13（P2R-10 bank，same-bank 第 3 次探索）固定 `EN_RRF_B100` top100 池、`bge-reranker-base` 重排（英文 query_en + body text，512/batch32）：`all@5` base 6/24 → rerank 11/24（Δ+5，b=6/c=1/tie=17），all@10 16→18；LODO 全正但 effective clusters=6<10 → **exploratory_only**，不能称 reranker 有效/可泛化。必须换一个**独立 query bank/不同 doc-ID 语料**验证，否则只是同一 24 条的第三轮拟合。
- 候选外部验证集（已静态核）：旧 `p2r6b_bank.json`（24 clean HP queries / 48 units / 46 unique docs；2 shared docs `arxiv:2502.03373`/`arxiv:2504.03234`；2 个 shared acceptable chunks 630/590；**2 个 unit 有 2 个 acceptable chunks**（HP13-A、HP31-B）；A_doc≠B_doc 24/24）；旧 DB `rag_p2_arxiv_bge.db`（330 docs/1524 chunks；与 P2R-10 ext 255 docs doc-ID 0 overlap）。P2R-7/P2R-8 曾用该 bank 做 decomposition 诊断（非本轮 rerank/EN-language 问题）；翻译 `p2r7_queries_en.json` 已有（Hy4.1 审计：23/24 pass，HP03 fidelity_ok=false/修饰范围错位但 entities/no_added/no_expansion 通过；ITT 保留）。
- 文献（查资料，仅背景）：arXiv:2212.06121 “In Defense of Cross-Encoders for Zero-Shot Retrieval”（cross-encoder 早期 query-doc 交互与参数量对 out-of-domain 泛化重要；bm25+CE 强；不能直接外推本 bge-reranker-base）；arXiv:2403.10407 跨编码器/LLM rerank 比较（snippet 未核全文）。

## 1. 研究问题（同一 fixed protocol 的外部 bank 描述性检验）
- **唯一 primary**：`EN_RRF_rerank_B100 − EN_RRF_B100` on `all_required_units@5;B=100`（n=24）。在旧 P2R-6B bank 上，按与 P2R-13 相同的固定流程：MiniLM(256) 英文翻译 query dense top100 + 英文 BM25 top100 → RRF k60 top100（`EN_RRF_B100`）；固定 top100 池用 `bge-reranker-base`（英文 query_en + body text，max_length=512，batch32，tie `(-score,chunk_id)`）重排。**只做 EN 一条 primary，不做 ZH rerank**。
- **Secondary（描述性）**：`ZH_RRF_B100`（中文 query dense + 英文 BM25，重算并复现 P2R-7 corrected D_B100 的 top5/top10/top50 24/24；此臂不是 primary）；`EN_RRF_B100 − ZH_RRF_B100`（dense query language，与 P2R-12 同问题但在外部 bank；仅描述）；`EN_dense_B50`/`ZH_dense_B50` 单组件（可选描述）；BM25-only B100（描述性基线）。
- 本轮仅检验 P2R-13 fixed protocol 在另一 bank 的**方向/量级描述性表现**；不称确认、验证成功、泛化、独立复现；两 bank 不 pool、不合并检验；`external_bank_exploratory_validation`；`blind_to_trigger_evidence=false`；`design_origin=post_hoc_after_p2r13_result`；`researcher_df=unaccounted_post_hoc_design_selection`；`confirmatory_supported=0`。
- 不修改 `p2r6b_bank.json`、`p2r7_queries_en.json`、旧结果/定义；输出只写 `p2r14_*`；不临时重译、不换 reranker/模型/参数/候选深度/查询。

## 2. 数据/预检（fail-closed）
- 资产：`p2r6b_bank.json` sha 入 manifest；`p2r7_queries_en.json`、`rag_p2_arxiv_bge.db` sha `96d6a115…`、`p2r7_retrieval_results_corrected.json`、`definitions_v3.py`；MiniLM snapshot `e8f8c211…`（256/256）；`models/bge-reranker-base` 同前 hash/revision。
- **Gold**：Python 3.14 `definitions_v3.N` + old DB body text 重算 48 units 的 acceptable 集合（允许多元素集合；HP13-A/HP31-B 应各 2）；与 bank `acc1/acc2` 48/48 逐集合一致；0 空；1-based 负控 0/48；A_doc≠B_doc 24/24。
- **检索复现**：旧 DB MiniLM 新编码 + BM25 重算；ZH_RRF_B100 top5/top10/top50 与 P2R-7 corrected D_B100 24/24；BM25 重算与 raw/旧结果一致（若可核）；EN 与 ZH BM25 列表逐位相同（同一 query_en）；EN_dense != ZH_dense ≥1 query；EN_RRF != ZH_RRF ≥1 query；MiniLM 256 断言、old chunks token 长度 >256=0（记录）；`ZH_RRF_B50`? 可只算 B100（本轮 primary 池）；BM25/EN/ZH 候选实际长度记录。
- **Rerank 预检**：候选 `EN_RRF_B100` 24×100 unique/0-based/ID∈[0,1523]；tokenizer 对全部 24×100 `(query_en, body text)` pairs `truncation=False` 计 token（含 special tokens）；报 n_pairs/max/med/p95/n_gt512/unique chunks>512；**n_gt512>0 → Stop**；合成 >512 负控 >512；rerank 输出必须是原 top100 的 permutation（24/24）；candidate_all@100/candidate recall/doc_coverage@100 恒等；重复评分（pass1 原序 + pass2 排序输入换序，全部 pairs）报 max|Δ|/NaN/top5 稳定，阈值 1e-4；常数分数 tie 负控（逆序+错误 key 必红）；OOM/hash 不符/离线加载失败 → Stop；protected 文件 hash 前后不变。
- **Reranker 模型/配置**：同 P2R-13：`models/bge-reranker-base`（revision/config/model/tokenizer hash 冻结），CrossEncoder CUDA fp32 离线，Sigmoid，`max_seq_length=512`、batch32、input `(query_en, body text)`、tie `(-score,chunk_id)`；记录库版本/device。
- **翻译审计披露**：复用 `p2r7_queries_en.json`（P2R-7 翻译 audit：23/24 pass；HP03 fidelity_ok=false “修饰范围错位”，entities/no_added/no_expansion 通过）；ITT 保留；增加 `exclude_HP03` 敏感性；不得改译/重译。

## 3. 指标/统计（definitions v3 / stats v3.1；exploratory_only）
- Primary：`all_required_units@5;B=100`（EN_RRF_rerank_B100 vs EN_RRF_B100）。
- Secondary：all@10、unit recall micro/macro@5（m=2 全 24，micro=macro）、any@5、doc_represented@5、candidate_all@100（恒等断言）、candidate_unit_recall、doc_coverage@100（恒等）、`unit_first_rank@top50/@top100`、top5_unique_docs、repeat_slot_rate、gold_acceptable_slots、non_gold_doc_slots、top5 churn/rank changes、reranker 分数范围/并列/activation 记录。
- 依赖：n=24 queries、48 units（嵌套）、46 unique docs/48 slots、2 shared docs（各 2 queries）、2 shared acceptable chunks（630/590，各覆盖 2 units）、2 个 multi-acceptable units（HP13-A/HP31-B）、无 topic 映射（`topic_cluster_unavailable`）；query-level connected components（按共享 doc；如 22）与 doc components。
- 统计：2×2 a,b,c,d/b/c queries/tie/Δ；`mcnemar_p=null`；query bootstrap B=5000 seed=20261241 `unclustered_display`；doc two-way pigeonhole（support 46 docs；W_A/W_B 各 46 次 iid 有放回；ΣW_A W_B d / ΣW_A W_B；禁固定 /24；报 zero_weight/denom/CI/frac_positive）；node single-weight（46 docs）；LODO doc 46 范围/n_rem/sign_flip/hit_zero；无 topic cluster（不伪报）；discordant unique docs/doc components、effective clusters=doc components，<10 → exploratory_only；全部 contrast 全报、不择优、无 p。
- 敏感性（post-hoc）：排除 shared-doc queries（2 docs → n=20?）；排除 shared-chunk queries；leave-one-shared-doc-out 2；leave-one-shared-chunk-pair-out 2；drop HP13（multi-acceptable A）与 HP31（multi-acceptable B）；drop HP03（translation fail）；全部 arm all5/all10 及 primary contrast 报出；不替代 primary。
- 同 P2R-13 不能说的话：不称 confirmatory/独立验证/泛化/外部验证成功/r eranker 有效/提升/优于/显著/证明；不 pool 两 bank；不把 all@5 当 answer accuracy；不把 48 units 当独立 n；`confirmatory_supported=0`。

## 4. Stop 线
- 任一预检失败（gold/复现/候选池/permutation/截断>0/重复不稳定/模型 hash/离线/OOM/protected 改变）；任何事后改 reranker/参数/查询/翻译/候选深度/阈值/臂/primary；日志不完整/未记录偏离；报告扫描失败。
