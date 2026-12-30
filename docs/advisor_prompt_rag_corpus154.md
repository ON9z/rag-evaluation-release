你是 RAG 实验审稿人。我们准备执行顾问之前排序的 A：distractor-only corpus 扩样 77→154 篇，请审设计/口径并给停止条件。

设计：
- 现有 77 篇（`rag_expanded_bge_v2.db`，7317 chunks，500 名义字符、MIN_CHARS=10、跳过纯标题、overlap=100），保留原顺序与 chunk id。
- 新增 77 篇 distractor：从 `finagent/docs/*.md` 顶层文件中排除现有 60 篇、排除含任一 required quote（`evidence_units.jsonl` 54 个 quote，whitespace-strip 子串）的文档、排除 >50KB 的文档（避免单篇超长文档独占 chunk 池），固定 seed 20261226 随机抽 77 篇；预计新增 1192 chunks（+16.3%），新 77 篇中位 15 chunks/篇。**注意**：这是 quote-filtered + 50KB-capped random sample，文档数翻倍但 chunk 数只 +16%；不是 length-matched，且不是无偏全量语料代表。
- 同 chunker/embedding(BGE-small)/BM25/RRF/mmarco rerank；只做 paired 77 vs 154 比较（同 query、同 qrels；现有 gold chunk id 不变需程序验证）。
- 评测集：orig28、advisor12 single、paraphrase12、multi21 AND（共 73 queries）；主指标 multi21 的 `all_required_units@5` 与 `required_unit_recall@5`，同时报 single/paraphrase hit@5 与 doc_first_occ_hit@5；不报 answer accuracy；不做 corpus-level raw 横比结论。

请回答：
1) 这个 50KB cap / quote filter / 77 docs 设计是否可接受？chunk +16% 是否足以做 distractor 检验？是否应改用含长文档/更大 chunk 增量，或明确标“doc-count doubled, chunk +16%”即可？
2) 必须验证哪些不变量（gold chunk id、chunk 文本、BM25 统计、candidate pool）才算同 qrels？
3) 结果如何表述才不妄下断言？给出禁止说法与停止条件（例如 paired Δ CI 宽/无 rank flips）。
4) 哪些定义/充要条件仍有问题（如 corpus snapshot、distractor-only 过滤、paired Δ、qrels 有效性）？
