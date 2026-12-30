# P1 收尾与定义审计（2026-12-24；按顾问 `advisor_reply_rag_after_p1.md`）

> 结论：**P1 按预注册冻结收尾**。唯一 primary **A3 vs A2：+2.50pp，b=3/c=0，exact McNemar p=.25（descriptive_unclustered），query CI[0.00,5.83]，pigeonhole doc-cluster CI[0.00,8.33]，node CI[0.00,8.33]，LODO 1.75–2.65pp，独立不一致簇 3<10 → 不显著/不确定**。**撤回任何“C 泛化/确认/稳健/优于 RR/趋势/接近显著”措辞**；保留为待检验假设。
> Secondary 仅观察：A3 vs A0 +15.00pp（19/1，p=4.0e-5 descriptive，pigeonhole CI[4.90,27.91]）；A2 vs A0 +12.50pp（17/2，p=.000729 descriptive，CI[3.01,24.55]）。这些是“多查询分解+merge vs 单 query baseline”复合对比，不能归因为 C 单独效应。A3 达到 union top5 oracle 85.83%（merge loss 0）仅限 P1 内、union top5 候选池、描述性；不等于 C 有效/可泛化。

## 定义/充要条件与数据质量审计（P1）
- Author：140 源 → **120 valid / 20 invalid（14.3% attrition）**；invalid 分类：unusable 7、label 6、len2 3、quote1_mismatch 2、len1 1、quote2_mismatch 1（`sealed_b_author_validation.json`）；invalid 为准入拒绝，非检索后排除；selected N=120 固定随机 seed；不得把 20 invalid 说成“排除后获胜”。
- Decomp：120/120、missing 0、invalid 0；**k 分布 {1:18, 2:102}**；k=1 按预注册回退 baseline（A2/A3 与 A0 相同）；k=2 子集 n=102：A0 70.59%、A2 85.29%、A3 88.24%（A3−A2 +2.95pp，3/102，仍无显著/CI 含0）；整体 primary 的 +2.50pp 是 ITT 结果，包含 18 条 k=1 fallback。
- 语义审计：固定 24 样本，仅完成 **15/24**（9 missing=37.5% 未完成，按 worst-case 不得当完整审计）；审计结果 natural 15/15、leakage 0/15、**both_required true 14/15（93.3%，95% CI 约[68.1,99.8]）、false 1/15（B029=6.7%，CI 约[0.2,31.9]）**。**不能写“both_required 已作为充要条件普遍成立/语义有效”**；硬限制：发布 claim 仅限“valid author + completed audit subset”，且写未完成率与 false；B029 仅敏感性分析，不能排除后声称获胜。
- 敏感性：excl B029（n=119）：A0 70.59/A2 83.19/A3 85.71，A3−A2 +2.52pp，几乎不变；不改变结论。
- Doc 依赖：55 unique docs、43 docs reused≥2（max 7）、12 单用；主推断只给 doc-cluster 敏感性；exact McNemar 仅描述性；query bootstrap 仅未聚类展示。
- 预算/候选：A3 score_minmax 与 A2 都用子查询 rerank top5（同 222 子查询/B50）；A3 1020 top5 分数重算 0 order mismatch。P1 union top-k oracle 诊断：top5 85.83%、top10 90.00%、top20 90.83%、top50 90.83%——**后验观察，仅 hypothesis-generating，未在 P1 上跑 C_top10，不报 p/CI/确认**。

## 下一步 P2 前置（仅草案，不执行）
按顾问：P1 不再确认性调参/补跑；若继续，预注册 **fresh P2**：新 source pairs（新 doc clusters 抽样）、新 author 模型（不与 P1 author 同 family 优先）、新 decomp 模型、固定 retrieval/rerank；n≈240 valid（约备 280 sources，invalid>15% 补足）；唯一 primary 二选一：C_top10 vs RR_top10（同 top10 候选池）或 C_top5 vs RR_top5；top10 注意“同 rerank top50 模型调用、不同候选/存储预算”（不是完全同预算）；单次分析无 interim optional stopping；成功需 exact McNemar p<.05 + doc-cluster CI 排除0 + LODO 稳定 + 语义审计预注册 gate 通过；否则冻结不确定。P1 本体不再变动。

## 不能说的话
- 不能说 C 显著/确认/泛化/优于 RR/有趋势/接近显著；不能说 secondary 证明 C 有效；不能说 top10 无成本到 90%；不能说排除 B029 后有效；不能说 both_required 是已证充要条件；不能把 A3 达 top5 oracle 当方法已泛化。
