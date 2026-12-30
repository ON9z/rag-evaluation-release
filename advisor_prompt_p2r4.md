你是 RAG 实验审稿人。P2R-3 预注册过滤管线已 Go：36 attempt → 29 deterministic valid → Hy4.1 29/29 审完 → 24 clean（final 24，Wilson yield 50.3–79.8%）；非 confirmatory；P2R-2 Stop 不翻案。现在拟做下一步 **P2R-4 检索 pilot**（探索性，非确认；不在 final24 上调参）：
- 数据：`p2r3_final24.json`（24 条 clean query，48 required units；每条 2 个 quote 分别对应 A_doc/B_doc，validation 有 acc1/acc2 0-based chunk IDs）；语料 `rag_p2_arxiv_bge.db`（330 docs/1524 chunks，英文 arXiv 摘要；query 为中文；同 P2/P2R 语料）。
- 冻结检索基线（同 P1）：BGE-small-zh-v1.5 + query instruction `为这个句子生成表示以用于检索相关文章：`；BM25(jieba,k1=1.5,b=0.75)；RRF k=60；BGE-reranker-base；GPU cuda；B=50 candidate → top5/top10；Dense/BM25/RRF/Hybrid+Rerank 四臂同候选深度/文本。仅跑一次，不调阈值/权重/rerank 模型。
- 指标（definitions_v3 canonical）：主描述性 `all_required_units@5;B=50`（两 unit 都进入 top5 即 1）；secondary：unit_recall_micro@5/macro@5、any_unit@5、doc_represented@5、candidate_all_units@50、candidate_any_unit@50、candidate_unit_recall@50；报告 exact 24-query mean / 逐条细节，不当 confirmatory；n=24 不跑显著性/不外推。
- 不使用 `usable`/semantic clean 重选样本；不补样；final24 是由于过滤产生，明确声明是 **post-filter feasibility bank**，不是总体 query 分布代表，也不是原始 P2R-3 构念效度的独立验证。
拟问：
1) 这个 P2R-4 检索 pilot 是否是 P2R-3 之后正确的最小下一步？还是应先扩 corpus/扩到 560 再检索？考虑到 330-doc 池已无法扩 560、最终24 clean 只是过滤后 bank。
2) 检索配置应沿用 P1 BGE-small-zh-v1.5+BGE-reranker-base 吗？BM25 用 jieba 在中文 query vs 英文摘要可能几乎无效（会引入偏置）；是否应加一个跨语言/单词法 baseline 或只报告 BM25 为 frozen baseline 而不据此推断？是否应该只跑 BGE reranker，不比较 mmarco（避免调参/网格）？
3) 指标定义有无充要条件问题：all_required_units@5 只说明 top5 覆盖 quote-anchor chunks，不是 answer correctness/semantic sufficiency；`doc_represented@5` 非充分；quote 在 chunks 内可能 acc 多 chunk；要不要报告 candidate@50 定位 candidate vs ranking loss？要不要报告 exact CI（Clopper-Pearson/Wilson）或只报描述性 24 条？
4) 是否应做 decomp 子查询 A3？我们尚未给 final24 生成 decomp（需要额外 Hy4.1 WorkBuddy 24 queries；成本较高），先做基线检索 pilot 是否合理？若做，必须新预注册避免在24上选择。
5) 请给停止线/不能说的话。问短答。