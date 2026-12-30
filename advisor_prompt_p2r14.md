你是 RAG 实验审稿人。请短答（中文分点，≤800 字）。

背景：P2R-13 在 P2R-10 bank（24 queries/48 units/43 docs）上固定 `EN_RRF_B100` top100 池、`bge-reranker-base`（英文 query_en+body text，max_length512，batch32，tie (-score,chunk_id)）重排：all@5 6/24→11/24（Δ+5，b=6/c=1/tie=17），all@10 16→18，candidate 恒等 24/24；但 same-bank 第3次探索、effective clusters=6<10、LODO 全正仅描述，不能称 reranker 有效。拟 P2R-14 作为**外部 bank 探索性检验**：用旧 `p2r6b_bank.json`（24 clean HP queries/48 units/46 docs/2 shared docs/2 shared acceptable chunks/2 个 multi-acceptable units HP13-A、HP31-B）+ 旧 DB `rag_p2_arxiv_bge.db`（330 docs/1524 chunks；与 P2R-10 doc-ID 0 overlap），完全同 P2R-13 固定流程，唯一 primary `EN_RRF_rerank_B100 − EN_RRF_B100` all@5;B=100；secondary ZH_RRF_B100（重算复现 P2R-7 corrected D_B100 top5/10/50 24/24，仅描述）、EN_RRF_B100−ZH_RRF_B100（dense 语言，仅描述）、BM25-only 描述；翻译复用 `p2r7_queries_en.json`（Hy4.1 审计 23/24 pass；HP03 fidelity_ok=false 修饰范围错位，ITT+exclude_HP03 敏感性）；无 topic 映射（不报 topic bootstrap）；无 ZH rerank；所有 same-bank/P2R-13 触发结果可见（blind=false）；两 bank 不 pool/不合并显著性；无 p/confirmatory；不重译/不换模型/参数。

请短答：
Q1) 该外部 bank 设计能否作为 external-bank exploratory validation 冻结？旧 bank 曾用于 P2R-7/P2R-8 decomposition，是否仍可作本轮 rerank/EN 语言问题的外部检验？需如何披露（同作者/模型家族、topic、翻译 HP03）？
Q2) 唯一 primary + 描述 secondary 是否干净？是否应删去 ZH_RRF/EN_RRF 对比以最小多重性？multi-acceptable units（HP13-A/HP31-B）与 shared chunks/docs 的口径/敏感性有无陷阱？
Q3) 预检/复现/负控与统计必须项（旧 DB 1524 chunks、0-based、P2R-7 D_B100 top50 复现、reranker 截断、permutation、重复、LODO 46 docs、无 topic）请补全。
Q4) Stop 线/放行边界：能否说“与 P2R-10 方向一致”？哪些话仍禁止？请只给可执行修改。