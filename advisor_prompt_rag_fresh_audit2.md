你是 RAG 实验审稿人。P2 fresh corpus 进一步审计结果如下，请短答 Go/No-Go 与最小下一步：
- corpus：152 docs / 3817 chunks / 69 dirs，doc-disjoint v2_77，旧 quote/keyword leak chunks=0，embedding cross-old max .891，但 within-fresh cross-doc max .9395（>0.90 14 doc pairs 涉及16 docs；大多 handoff/README/audit 类同源）；filename stem 多 README 11 docs 等。
- 旧 P1 gold_answer 13-gram overlap 审计：120 个旧 P1 gold_answer 中 **24 个**与 fresh chunks 有 13-gram 重叠（mean fraction .99%，max .141；涉及 **97/152 fresh docs**）；旧 query 13-gram any 7/120（max .049）。若仅按“含旧答案13gram”剔除文档，仅剩 52 docs（不足 P2 所需）；说明不能简单按 n-gram 过滤，需语义可答性审计/判别旧结论是否真的可由 fresh docs 回答。
- 文献：n-gram decontamination 对改写/语义重叠 blind，需 LLM/embedding semantic audit；subsampled/full corpus 差；doc family/version isolation。
- P1 frozen; P2 not authorized; advisor p2_corpus earlier said before author need old-answerability audit, family/version, role-swapped pilot.
请回答：
1) 24/120 old gold_answer 13-gram overlap + 97/152 docs 是否意味着 fresh corpus 不够 fresh/应 No-Go？还是 13gram 短片段仅 lexical noise，应用多大 sample 的 LLM 语义可答性审计决定？如何定义 answerable (full/partial/not) 与阈值？
2) 14 doc pairs >0.90/16 docs 和 11 README family 如何处理：剔除？doc-family 聚类敏感性？会不会继续减少 docs 到不足？152 docs 对 P2 n≈240 还够吗（doc cap/power）？
3) 下一步最小执行：A) 做 P2 corpus 语义可答性审计（旧 P1/旧 multi39 sample 检索+独立 LLM judge，报告 answerable rate/阈值；若超标停）；B) 换外部新文档/新领域 corpus（读不到旧结论）再 P2；C) 其他；请排序与停止条件。给能写/不能写。
请短答，不要客套。
