你是 RAG 实验审稿人。请严格审下面这个“先优化、再扩”的计划，不要泛夸。重点是：有没有错误、妄下断言、漏掉维度/因素/前因后果，以及知识不足的地方。

当前小实验：
- 语料 55 篇文档，3504 chunks（按 Markdown 标题 + 约 1000 字符切块）
- 向量：SQLite BLOB + paraphrase-multilingual-MiniLM-L12-v2（384 维），cosine top-50
- 稀疏：jieba + BM25，top-50
- 混合：RRF（k=60，等权 top-50）
- Rerank：cross-encoder/mmarco-mMiniLMv2-L12-H384-v1，CPU，hybrid top-50 重排
- 27/28 条手写查询，含 gold_doc 与 gold_keyword；指标 doc_hit@k、MRR@10、evidence@1/5（关键词 substring）、一个贪心抽取式 reader
- 结果：dense doc_hit@5 71.43% / MRR .5257 / evidence@5 39.29%；BM25 96.43% / .7646 / 78.57%；hybrid RRF 89.29% / .7438 / 71.43%；hybrid+rerank 96.43% / .7908 / 89.29%；rerank CPU 约 2s/query；extractive reader 35.71%。

已发现的疑点（请判断是否成立，还有哪些没发现）：
1. reranker tokenizer max_length=512；3504 chunks 中 706 个 >512 tokens（中位 295、p90 596、max 820）⇒ 长 chunk 的 rerank 结果被截断，之前 rerank 提升不干净。
2. gold_doc 只有一个；关键词不唯一（如 137 在 65 chunks/8 docs，230 38 chunks/8 docs）；关键词命中可能来自标题或别的文档；没有随机基线 / prevalence / bootstrap CI。
3. 28 条查询手写、和文档词面重叠；BM25 强可能只是这批问题偏词面匹配。
4. dense 弱可能是 MiniLM/无指令/长 chunk/截断，不宜归为“dense 路线弱”。
5. RRF 等权、固定 top-50，未调权重/深度，不能下“hybrid 不如 BM25”的结论。
6. toy extractive reader 35.71% 不能叫 answer accuracy 或“reader 是瓶颈”。
7. latency 是单查询 CPU，不含加载/索引构建/批处理，不能当生产延迟。
8. 55 篇精选语料不是全量 docs；chunking 按标题可能切断表格/行。

拟定优化计划：
- A0：28 条查询拆 dev 14/test 14；补 gold span/chunk id、关键词 prevalence、随机基线、bootstrap CI、错误归因；区分 doc/chunk/正文 evidence。
- A1：先修 reranker 截断（缩 chunk 到 <=384-512 tokens 或 max_length 对照）；复跑 rerank。
- A2：单变量消融：chunk 256/384/512 tokens 或 600/1000/1400 字；MiniLM vs bge-small/base-zh-v1.5（query 指令）；RRF 权重/深度；rerank 20/30/50；current mmarco vs bge-reranker-base（镜像可用才做）。
- A3：reader 只作 extractive 下限；不称 answer accuracy。
- B：dev/test 冻结后再扩到 100–300 查询、300–500 文档，加 LLM generator、引用、拒答、answer/citation accuracy。
- 停止条件：dev 上提升不超过 1 条且 CI 重叠就写“未分辨”。

请具体回答：
1) 上述检错里哪些判断可能仍然错/过度？有哪些我们没考虑的关键变量（比如 chunk overlap、query 改写、表格、embedding max tokens、rerank 输入构造、doc dedup、BM25 分词、测试集污染）？
2) 这套优化顺序和 dev/test 14/14 是否合理？样本太小该怎么处理才不假装有结论？
3) 哪些实验值得做，哪些是浪费？如果只能做 3 个，选哪 3 个？
4) 是否有把“检索指标”和“答案质量”混为一谈的地方？
5) 扩样阶段最小可行方案是什么？需要多少查询/文档才有意义？
