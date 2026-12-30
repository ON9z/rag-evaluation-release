你是 RAG 实验审稿人。请审下面这个“扩样 pilot”结果和下一步建议，重点找定义错误、逻辑跳跃、错误归因和知识不足。

已完成：
- 原 55 篇/3504 chunks 的 500 字重切 + BGE-small 等实验；现有定义审计 definitions_audit.md / definitions_spec.md，明确 doc_hit 不是 recall、keyword_in_top5 不是 accuracy、单 gold/keyword 不是充要条件、28+28 改写非独立样本。
- 扩到 77 篇 / 7251 chunks，新增 22 篇文档和 22 条来自新文档的手写查询（非盲测）；同一配置 500 字 chunk + BGE-small + BM25 top50 + RRF(k=60) + mmarco rerank。
结果：
A) 旧 28 条在 77 篇上：dense doc5 67.86/keyword5 67.86；BM25 85.71/75.0；hybrid RRF 89.29/71.43；hybrid+rerank 92.86/89.29，chunk5 82.14、MRR .801。旧 55 篇同 28 条 hybrid+rerank：96.43/89.29、chunk5 85.71、MRR .820。
B) 22 条新文档查询：dense 90.91/54.55；BM25 95.45/68.18；hybrid RRF 90.91/72.73；hybrid+rerank 95.45/86.36，chunk5 77.27、MRR .749。
结论草稿：增加 22 篇后旧 28 条略降但同量级；新 22 条上 hybrid+rerank keyword 更高；仍为 pilot，下一步扩到 100-300 查询/300-500 文档 + LLM generator。

请回答：1) 这个扩样结果能说明什么、不能说明什么？2) 有无统计/标签/选择偏差问题（例如新查询来自新文档、新旧查询难度不同、文档 distractors）？3) 下一步是继续扩样、先补 LLM answer eval，还是先修标签/切块？给一个排序和停止条件。4) 还有哪些定义/充要条件没写清或可能错？
