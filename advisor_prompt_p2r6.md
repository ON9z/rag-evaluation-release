你是 RAG 实验审稿人。P2R-5 跨语言诊断结果（final24，探索性）：A xl_dense_minilm all@5 0/24、all@10 4/24、candidate@50 14/24；C en_bm25_heading all@5 2/24、all@10 8/24、candidate@50 18/24；D xl_rrf all@5 4/24、all@10 9/24、candidate@50 19/24；E rerank all@5 3/24、all@10 10/24、candidate@50 19/24。BM25 nonempty 24/24；candidate-covered 但 rank>5 的 units：D 21/48、E 22/48。候选覆盖已基本解决，top5 排序/截断是当前主瓶颈。P2R-5 固定翻译/四臂为 exploratory，无 pass 阈值。

下一步两候选：
(1) **P2R-6 query decomposition diagnostic（仍在 final24，探索性，新 prereg）**：用固定 Hy4.1 prompt 将每条 query 分解为 2 个覆盖两篇/两个方面的子查询（只传 query，不传 gold/docs/gold quotes；24 条一批）；固定翻译子查询（DeepSeek 同 prompt 规则）；固定 base 用 P2R-5 D（中文子查询→MiniLM dense top50；英文翻译子查询→BM25 heading top50；RRF k60）得到每子查询 top5；固定 merge：A2 round-robin（S1r1,S2r1,S1r2,S2r2,S1r3 去重，不足用 full-query D top5 补）或 A3 score-minmax forced top1（P1 规则）；与 P2R-5 D baseline 4/24 比较，报告 all@5/all@10/unit recall/candidate@50 逐条；不做 rerank/answer/新数据；声明 base 与 merge 的选择来自 P2R-4/5 与 P1，是 exploratory，不能选 best/确认。
(2) 先用剩余 relation-yes 77 对（doc-disjoint max 31；若允许 doc reuse 可做 attempt 40，产出约24 clean）生成 **新 held-out query bank**（同 P2R-3 v4.1 author+Hy4.1 审计），再在 held-out 上验证 P2R-5 配置与 decomposition，避免继续在 final24 上试方法。

问短答：
1) 哪一个是正确的最小下一步？是否应先做新 held-out 再 decomposition，还是 decomposition 在 final24 作为 exploratory 可接受？若先 held-out，doc reuse/attempt N 选多少、停止线是什么？
2) 若做 decomposition：base 选 D 是否太 post-hoc？merge 选 A2 还是 A3（P1 里 A3 null）？子查询数固定 2 还是允许 k=1..2（若 k=1 fallback）？如何防止子查询变成答案/泄漏（不能用 gold）？如何审计子查询质量/顺序配对？
3) 指标/停止线/不能说的话；尤其是不能把 final24 上的提升当验证/确认，不能选 best 后称成功。请给可执行 prereg 条款。