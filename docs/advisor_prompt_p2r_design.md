你是 RAG 实验审稿人。P2 arXiv authoring 失败触发 No-Go（valid470/invalid90，unusable77主导）。根因诊断（不是随机噪声）：
1) 源 pair 随机跨主题配对（同 query-batch 仅 0/39 invalid、21/521 valid；大多跨 tema）；模型 note 明确“二者没有自然共同问题/只能机械并列”。
2) 源 chunk 是500字切块，许多是残片（“nd simple baseline models.”/“licly available...”），无主语/句尾，无法出题。
3) 预注册没有要求对**新 author query** 做 natural/both_required 语义审计（只做了旧答案泄漏审计）；我们遗漏了，valid470中含可能的机械并列表述。
4) Prompt 示例 pid B001 与源 AR pid 不一致造成模型输出 pid混淆（已按 quote 重新映射，但暴露 prompt版本bug）；且未先做20-30 pairs pilot 就直接560。
文献（本轮检索）：4XRAG（EMNLP 2025 findings）：跨文档问题必须 topically related，否则 artificial；先生成每篇摘要QA再找连接；避免“两个独立问题用and连接”；multi-doc QA生成需多文档联合不可单文档回答的过滤/专家核验；另一 multi-doc 生成指南要求 one sentence/not more than one question/必须综合全部 sources。
拟修正 P2R（新预注册，不复用失败P2的数据/不以P2补样）：
- 源 docs：同 arxiv 330 docs（public metadata CC0）；同 topic/query-batch 内配对，且用**完整 abstract 全文**作为文本1/2（不是随机 chunk残片）；文档 family 不同；确保 pair 两篇 topically related（同主题/检索查询子集）；pairs 重新采样 seed 新，cap4。
- Prompt v3：给 full abstract 两篇；要求生成**单一自然问题**（一个问句，不是两个问题用“并/另外/and”并列；不得写成 two-part subquestions），必须同时依赖两篇摘要具体事实；quote1/quote2 逐字20-120；pid示例用 batch 真实/通用且 validator 按 quote匹配；先以20-30 pairs pilot 测 invalid率（目标≤10%）+ 独立 semantic audit（natural, both_required, leakage; Hy4.1 flash 异家族）通过才扩到560候选→480valid（或 pilot 后重算 power n）。
- Primary保持 C_top10 vs RR_top10 或 mirror top5（需新预注册重新选一）；新文献支持生成更自然单问而非显式双子问，需注意这会改变 P1/P2 任务分布，可能 decomposition 优势不同；在 prereg 声明 distribution shift。
问短答：
1) 根因诊断与文献是否支持？P2R 用 full abstracts + same-topic pairs + one natural question 是否正确，还是应保留“两个并列子问”避免任务变更？
2) 新 P2R 应如何预注册（n/候选/pilot/semantic审计阈值；旧P2结果如何隔离；是否允许复用330 docs但新 pairs；是否可以叫新外部复现/confirmatory条件）。 
3) 最小下一步：先做 24-pair pilot（同topic/full abstract/prompt v3 + semantic独立审）并报 attrition/naturalness；通过才扩展；请给停止线与不能说的话。
