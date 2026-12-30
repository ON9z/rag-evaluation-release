你是 RAG 实验审稿人。请短答（中文分点，≤700 字）。

背景：P2R-15（两 frozen bank 24q，post-hoc）F1 FUSE−BASE all@5：P2R10 +4（10 vs6）、P2R6B +5（11 vs6）；F2 FUSE−RERANK all@10：P2R6B +6（20 vs14）、P2R10 0（18 vs18）；两 bank 均已被多轮复用。现拟 P2R-16：用 P2R-10 未入 bank 的 8 条 clean 查询（HQ32,33,34,35,36,38,39,40；16 units/16 docs/no shared docs/chunks；HQ35-A、HQ40-A 各 2 acceptable；1 doc 与 P2R-10 bank 重叠；6 topics）作 **held-out 查询检查点 n=8**；新翻译 8 条（DeepSeek 零 entity 示例模板；Hy4.1 审计 1 batch；任一 critical/非 critical fail → Stop）；冻结流程 BASE=EN_RRF_B100、RERANK=bge-reranker-base top100、FUSE=RRF k60(BASE,RERANK)；唯一 primary `FUSE−BASE all@5`，secondary `FUSE−RERANK all@5/all@10`、`FUSE−BASE all@10`；n=8，无 p、无推断、无 topic 推断、逐条 exact counts、`heldout_query_checkpoint_n8`、blind=false、confirmatory_supported=0；不做新 bank/无 ZH/无 BM25-only。

请短答：
Q1) 该 n=8 未入 bank clean 查询作 held-out 检查点是否可冻结？如何披露同 corpus/同 author/1 doc overlap/已见语义审计/极小 n？是否值得做还是会被 n=8 噪声误导？
Q2) 翻译审计阈值（8 条“任一 fail → Stop”）是否合理？preflight/统计最小必报（16 units、multi-acceptable、permutation、token、重复、tie、无 p、无 topic）？
Q3) 结论上限/不能说的话；是否应只报逐条 exact 而不报 bootstrap？
Q4) Stop 线与实现陷阱。