你是 RAG 实验审稿人。请审下一个 chunk-matched distractor 臂的设计（承接你之前对 77→154 doc-count 臂的评价：chunk +16.3% 不是 chunk-matched）。

设计：
- 现有 77 篇（7317 chunks，`rag_expanded_bge_v2.db`）作为 base arm；新增 distractor 目标：新增 chunk ≈7317（chunk 池约翻倍至 14634/14669）。
- 候选文档：`finagent/docs/*.md` 顶层 1024 文件；排除现有顶层 60 篇；排除含任一 required quote（54 quotes，strip 空白子串）的文档；排除 <200 字符；排除单篇 >500 chunks 的超长文档（避免单篇独占 chunk 池；这是明确作者限制）。合格 951 篇/19005 chunks。
- 固定 seed 20261227 随机打乱，依次加入直到新增 chunks ≥7317：预计选 390 篇、+7352 chunks（总 14669；文档数 77→467）。旧 chunk 顺序/ID/text/embedding 逐字节保留，新 chunks 追加；同 chunker/embedding/BM25/RRF/mmarco 与 candidate depth=50。
- 评测同 77 vs chunk-matched paired：orig28、advisor12、paraphrase12、multi21；主指标 multi21 `all_required_units@5` 与 `required_unit_recall@5`，次指标 single hit@5；预注册 δ=10pp（若 paired 95% CI 完全落在 ±10pp 才可说“未发现超过10pp差异”；否则 inconclusive；不继续堆 corpus）。
- 仍为 synthetic/non-blind query、无 generator/answer accuracy；不把 77→467 说成无偏全量，不把 doc count 横比。

请回答：
1) ≤500 chunks/doc cap 是否可接受/应改？chunk-target 7317 是否合适？随机抽到 390 篇的文档数差异算不算混淆？
2) 必须新增/复查哪些不变量、candidate pool 报告、qrels 与旧 chunk id 验证？
3) δ=10pp 与 TOST/CI 判据是否合理？n=21/28 下预期功效如何？结果怎么写/禁止什么？
4) 定义/充要条件还有哪些问题（distractor-only、chunk-matched、等价 vs 无差异、paired Δ 等）？
