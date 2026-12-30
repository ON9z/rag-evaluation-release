你是 RAG 实验审稿人。请审下面这个 round-2 计划，指出错误、被 3 个 miss 牵着走的风险、公平性问题、遗漏因素。

当前：
- 500 字 chunk + BGE-small-zh-v1.5 + BM25 top50 + RRF top50 + mmarco rerank top50（CPU）。
- 28 原始查询：hybrid+rerank doc_hit@5 96.43%、chunk_hit@5 85.71%、evidence@5 89.29%、MRR 0.820。
- 28 改写查询（同事实）：doc_hit@5 96.43%、evidence@5 89.29%、MRR 0.841。
- 3 个稳定 miss（原始查询）：q02（gold doc rank 2，但 top5 选错 section）、q16（gold chunk 在 BM25 rank 10 / dense rank 12，rerank 后没进 top5）、q28（gold doc rank 5，但 top5 是 thesis 的 chunks，不是 benchmark 目标 chunk）。
- 当前 reranker = `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`；计划只换成 `BAAI/bge-reranker-base`，其余固定（同一批候选 top50、同一 chunk、同一 queries），先看 28 原始，再看 28 改写。
- 决策规则：若两组都不优则停止；小幅且 CI 重叠写未分辨；明显改善才冻结；下一步不再在 28 条上调参，转向扩样。

请回答：
1) 这个 R1 是不是被 3 个 miss 牵着走？BGE vs mmarco 是否公平（语言、参数、max_length、训练数据）？
2) 还漏了什么关键因素会让这个比较无效？（候选 ID 是否相同、token 截断、query 前缀、模型加载/延迟、rerank score 分布、chunk 长度、标题/表格等）
3) 如果只能做这一个 reranker 实验，是否值得？还是应该直接扩样？如果要做，怎么设计才算干净？
4) 决策规则有什么问题？小幅提升、CI 重叠、两组都优/一优一平该怎么办？
5) 失败归因里 q02/q16/q28 这种“gold doc 进 top5 但 chunk 不对”的情况，应该怎么归类、下一步该改 chunk 还是 reranker？
