你是 RAG 实验审稿人。P1 新 item 检索测试已按预注册跑完（`sealed_b_p1_report.md`）：n=120（140 sources→120 valid；DeepSeek service-level author；Hy4.1 flash decomp k {1:18,2:102}；GPU B50）；A0 baseline 70.83%、A2 decomp+RR 83.33%、A3 decomp+C score_minmax **85.83%**（=union top5 oracle 85.83%；union top50 oracle 90.83%）。唯一 primary A3 vs A2：**+2.50pp，b=3/c=0，exact McNemar p=.25（describe），query CI[0,5.83]，pigeonhole doc-cluster CI[0,8.33]，LODO 1.75–2.65pp，独立不一致簇3<10** → 不显著/不确定，不称趋势/确认。Secondary A3 vs A0 +15pp（b19/c1, p4e-5 描述, doc cluster CI[4.90,27.91]）；A2 vs A0 +12.5pp（b17/c2,p=.000729,CI[3.01,24.55]）。doc reuse 55 unique/43 reused/max7；语义审计抽样 24 仅完成 15（14/15 both_required true；1 false B029；9 未完成）；k=2 子集 102：A0 70.59/A2 85.29/A3 88.24（A3-A2+2.95pp,3/102）；excl B029 几乎不变。
新观察：union subquery top-k oracle：top5 85.83%、top10 90.0%、top20 90.83%；A3 已到 union top5 oracle（merge loss 0）；若用 top10 每子查询候选（同 rerank top50 内，无需新增检索模型调用，但需保存 top10 分数）oracle 可到 90%。但这是看 P1 结果后提出的，若在 P1 上调则违反你的 stop rule。
文献检索提示：post-hoc selection-aware coverage gap 结构存在；"wins only after post-hoc exclusion does not win"；修订 gate 不可追溯确认；需要 fresh independent sample。

请回答（短）：
1) P1 是否应按预注册收尾为“primary 不显著/不确定、secondary 观察、A3 达 merge oracle”并停止？是否应撤回任何“C 泛化”措辞？
2) 下一步最高信息量且不违规：A) 在 P1 上补 semantic audit/sensitivity 后冻结收尾；B) 预注册新 fresh 样本 P2（新 source pairs+新 author/decomp）检验 C vs RR 或 C_top10 vs C_top5/RR；C) 其他（answer-level/multi39 扩题/人工）？若选 B，最小 n/模型/预算/主对比/停止条件；若选 A，是否需要在 P1 上计算 top10 假设仅作 hypothesis-generating（不报结论）？
3) C_top10（每子查询取 top10 而非 top5，score_minmax 同规则）是否值得作为 P2 预注册单一方法？它与 top5 同 rerank top50 计算但多候选，预算解释是否公平？还是必须先有 fresh 样本？若在 P1 上仅做 posthoc oracle 分析是否算违规？
4) 你怎么看 P1 语义审计 1/15 both_required false 与 20/140 author invalid（unusable7/label6/len/mismatch）？对定义充要条件/发布 claim 的硬限制。
5) 下一步一页 Go/No-Go 和不能说的话。
