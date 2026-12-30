你是 RAG 实验审稿人。请严格审查一个针对 multi-evidence top-5 完整性的创新方法设计，找定义/充要条件/对照/功效/过拟合问题。不要客套。

背景（2026-12-24，77 篇私有文档、multi39 39 条 advisor-authored synthetic 并列双源 query，78 required quote units；非人类盲测）：
- 现有最强 baseline：BGE-reranker-base 在 RRF top-50 重排取 top5，`all_required_units@5`=71.79%，`required_unit_recall@5`=84.62%；same top50 候选 `all_required_units@50`=82.05%。mmarco rerank all@5=5.13%（top50 同 82.05）。BM25 all@5=64.10、RRF=28.21、dense=2.56。
- qcover 启发式（top50 内按 query token 覆盖+rank 贪心选5）已证为 post-hoc：BGE 71.79→74.36（1/39，不显著），mmarco 5.13→25.64（仍远低于 BGE）。
- 新假设：问题在于**单条复合 query 的稠密/rerank 表示被两个子问题混合**；把每条 query 拆成原子子问题（只给 query，不给 doc/gold），每个子查询独立跑同一 BGE+BM25/RRF/rerank top50→top5，再把子查询 top-5 按某种合并规则（如 round-robin 或 RRF-like 跨子查询）选 5 个作为原 query 上下文。文献：TRACE-RAG/DID/TREC RAG 2025 用 query decomposition 处理多 aspect；但也有生物医学消融称无约束分解引入无关子问题、性能降15.5。
- 计划：WorkBuddy MiniMax-M4（独立于 query 作者/生成器 DeepSeek）对 multi39 每条 query 生成原子子问题（不调数量？允许1-3个，必须无外部知识）；再对子问题跑同一 corpus/pipeline（BGE embedding+BM25+RRF+BGE rerank），记录每个子查询 top50/rerank top5；测试固定合并策略（不调超参：每个子查询 top1/2 轮询 + 剩余按跨子查询 RRF rank 补；另报不合并的 per-subquery oracle/coverage）；在 multi39 上与 baseline BGE top5 配对比较；并测 single24/para24（若分解器返回单子问题应等价 baseline，或单证据伤害检查）。
- 重要：每个子查询独立 top50 会让候选预算翻倍（vs baseline top50），所以必须报候选池大小/预算不等价、oracle/subquery ceiling、以及是否用同一总候选预算对照。

请回答：
1) 该设计是否合理创新/是否被分解器偏差或预算不对称污染？需要哪些预注册/对照（同总候选预算？子查询数量控制？分解器固定？）。
2) 定义与充要条件：多证据 all_required_units@5 在此方法下怎么定义；合并规则如何避免 selection bias；哪些必要/充分条件被混淆（子查询是否必须对应 gold unit？token coverage vs semantic unit）？
3) 应报哪些指标/基线：baseline BGE top5、BGE top5 on 2x budget random? oracle@5 from union top50、subquery oracle、per-subquery recall、abstain/可答？是否需要在 single/para 上做非劣？
4) 给出优先级与停止条件：值得做吗？最小可行实验与不能说的话。
