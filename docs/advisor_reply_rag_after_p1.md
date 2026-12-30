# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P1 新 item 检索测试已按预注册跑完（`sealed_b_p1_report.md`）：n=120（140 sources→120 valid；DeepSeek service-level author；Hy4.1 flash decomp k {1:18,2:102}；GPU B50）；A0 baseline 70.83%、A2 decomp+RR 83.33%、A3 decomp+C score_minmax **85.83%**（=union top5 oracle 85.83%；union top50 oracle 90.83%）。唯一 primary A3 vs A2：**+2.50pp，b=3/c=0，exact McNemar p=.25（describe），query CI[0,5.83]，pigeonhole doc-cluster CI[0,8.33]，LODO 1.75–2.65pp，独立不一致簇3<10** → 不显著/不确定，不称趋势/确认。Secondary A3 vs A0 +15pp（b19/c1, p4e-5 描述, doc cluster CI[4.90,27.91]）；A2 vs A0 +12.5pp（b17/c2,p=.000729,CI[3.01,24.55]）。doc reuse 55 unique/43 reused/max7；语义审计抽样 24 仅完成 15（14/15 both_required true；1 false B029；9 未完成）；k=2 子集 102：A0 70.59/A2 85.29/A3 88.24（A3-A2+2.95pp,3/102）；excl B029 几乎不变。
> 新观察：union subquery top-k oracle：top5 85.83%、top10 90.0%、top20 90.83%；A3 已到 union top5 oracle（merge loss 0）；若用 top10 每子查询候选（同 rerank top50 内，无需新增检索模型调用，但需保存 top10 分数）oracle 可到 90%。但这是看 P1 结果后提出的，若在 P1 上调则违反你的 stop rule。
> 文献检索提示：post-hoc selection-aware coverage gap 结构存在；"wins only after post-hoc exclusion does not win"；修订 gate 不可追溯确认；需要 fresh independent sample。
> 
> 请回答（短）：
> 1) P1 是否应按预注册收尾为“primary 不显著/不确定、secondary 观察、A3 达 merge oracle”并停止？是否应撤回任何“C 泛化”措辞？
> 2) 下一步最高信息量且不违规：A) 在 P1 上补 semantic audit/sensitivity 后冻结收尾；B) 预注册新 fresh 样本 P2（新 source pairs+新 author/decomp）检验 C vs RR 或 C_top10 vs C_top5/RR；C) 其他（answer-level/multi39 扩题/人工）？若选 B，最小 n/模型/预算/主对比/停止条件；若选 A，是否需要在 P1 上计算 top10 假设仅作 hypothesis-generating（不报结论）？
> 3) C_top10（每子查询取 top10 而非 top5，score_minmax 同规则）是否值得作为 P2 预注册单一方法？它与 top5 同 rerank top50 计算但多候选，预算解释是否公平？还是必须先有 fresh 样本？若在 P1 上仅做 posthoc oracle 分析是否算违规？
> 4) 你怎么看 P1 语义审计 1/15 both_required false 与 20/140 author invalid（unusable7/label6/len/mismatch）？对定义充要条件/发布 claim 的硬限制。
> 5) 下一步一页 Go/No-Go 和不能说的话。

---

## 顾问答复

1) **是，P1 按预注册冻结收尾并停止。**  
- Primary：A3 vs A2 **+2.50pp，exact McNemar p=.25，query/doc-cluster CI 含 0，LODO 1.75–2.65pp，独立不一致簇 3<10** → 只能写“**不显著/不确定**”，不能写“趋势/边际/接近显著/确认”。  
- Secondary A3/A2 vs A0 仅作**探索性观察**，不能升格为确认证据。  
- “A3 达 union top5 oracle（merge loss=0）”可保留，但必须限定为：**P1 内、union top5 候选池、描述性**，不等于 C 有效或可泛化。  
- **应撤回任何“C 泛化/确认/稳健/优于 RR”措辞**；可保留为“待检验假设”。P1 不再做确认性调参/补跑。

2) **选 B，最高信息量且合规；A 只是收尾动作，不是下一步主实验。**  
先完成/标注 P1 语义审计为 limitation（不改 P1 结论），然后预注册 **fresh P2**：新 source pairs、新 doc clusters、新 author 模型、新 decomp 模型，固定 retrieval/rerank；预注册 k 分布与 doc-cluster 单位。  
- **最小 n**：约 **240 valid**（按 P1 失效 14% 约备 280 sources；失效超 15% 补足 240）。不要用 P1 的 3 个 discordant 直接外推功效；若预期 discordant<4%，应加到 ≥300。  
- **单一主对比**：建议 **C_top10 vs RR_top10（同 top10 候选池）**；若坚持检验原 C 打分器，则用 C_top5 vs RR_top5，只能二选一。  
- **预算**：约 **2×P1 单 source 检索/重排/分解成本（B50×2）**；top10 不新增检索/重排模型调用，但需保存 top10 分数并增加合并/存储；另加审计人工。  
- **停止条件**：n 到后一次分析，无 interim optional stopping；成功=双侧 exact McNemar p<.05 **且** doc-cluster CI 排除 0 **且** LODO 方向稳定 **且** 语义审计预设 gate 通过；否则冻结为“不确定”，不写趋势、不做事后排除、不换 k。

3) **C_top10 可作为 P2 的单一预注册方法，但必须先有 fresh 样本。**  
它和 top5 共用 rerank top50 时，**模型调用预算可称相同；候选/合并/存储预算不同（约 2×候选）**。因此不能写“完全同预算”，只能写“同 top50 rerank 模型调用、不同候选预算”；主对比最好用 **RR_top10 做候选匹配**，否则明确是预算扩展对比。  
在 P1 上仅做 **posthoc oracle 分析**可放探索附录/假设生成，不给 p/CI/确认结论；若在 P1 上实际跑 C_top10 并当证据报告，**算违规**。

4) **语义审计和 author invalid 是硬限制。**  
20/140 invalid=**14.3% attrition**（unusable7/label6/len/mismatch）；9/24 未完成=**37.5% missing**；1/15 false=**6.7%，95%CI 约[0.2%,31.9%]**；14/15≈93.3%，CI 约[68.1%,99.8%]。因此不能写“both_required 为充要条件/普遍成立”，也不能写“语义有效”。硬限制：报告 attrition 与排除规则；若 20 例是事后排除，更不能称稳健；B029 只能敏感性分析，不能“排除后获胜”；发布 claim 仅限“valid author + completed audit subset”，并写 limitation。若要作充要条件 claim，须先预定义操作化定义、抽样/双标注/裁决并完成审计；否则改写为“在已完成审计子集中多数满足”。

5) **一页 Go/No-Go**
- **Go**：冻结 P1；P2 fresh 预注册；单一主对比 C_top10 vs RR_top10（或 C_top5 vs RR_top5，二选一）；n≈240 valid；B50×2；审计 gate 预设；一次分析。  
- **No-Go**：P1 再确认性调参；P1 top10 posthoc 当结论；排除 B029 报胜；secondary 升 primary；未完成审计仍称充要/泛化；doc 重随意复不聚类。  
- **不能说的话**：“C 显著/确认/泛化”“A3 优于 A2/有趋势”“top10 无需成本即可到 90%”“排除 B029 后有效”“both_required 是充要条件”“secondary 显著证明 C 有效”。
