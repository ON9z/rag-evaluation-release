# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2 arXiv authoring 失败触发 No-Go（valid470/invalid90，unusable77主导）。根因诊断（不是随机噪声）：
> 1) 源 pair 随机跨主题配对（同 query-batch 仅 0/39 invalid、21/521 valid；大多跨 tema）；模型 note 明确“二者没有自然共同问题/只能机械并列”。
> 2) 源 chunk 是500字切块，许多是残片（“nd simple baseline models.”/“licly available...”），无主语/句尾，无法出题。
> 3) 预注册没有要求对**新 author query** 做 natural/both_required 语义审计（只做了旧答案泄漏审计）；我们遗漏了，valid470中含可能的机械并列表述。
> 4) Prompt 示例 pid B001 与源 AR pid 不一致造成模型输出 pid混淆（已按 quote 重新映射，但暴露 prompt版本bug）；且未先做20-30 pairs pilot 就直接560。
> 文献（本轮检索）：4XRAG（EMNLP 2025 findings）：跨文档问题必须 topically related，否则 artificial；先生成每篇摘要QA再找连接；避免“两个独立问题用and连接”；multi-doc QA生成需多文档联合不可单文档回答的过滤/专家核验；另一 multi-doc 生成指南要求 one sentence/not more than one question/必须综合全部 sources。
> 拟修正 P2R（新预注册，不复用失败P2的数据/不以P2补样）：
> - 源 docs：同 arxiv 330 docs（public metadata CC0）；同 topic/query-batch 内配对，且用**完整 abstract 全文**作为文本1/2（不是随机 chunk残片）；文档 family 不同；确保 pair 两篇 topically related（同主题/检索查询子集）；pairs 重新采样 seed 新，cap4。
> - Prompt v3：给 full abstract 两篇；要求生成**单一自然问题**（一个问句，不是两个问题用“并/另外/and”并列；不得写成 two-part subquestions），必须同时依赖两篇摘要具体事实；quote1/quote2 逐字20-120；pid示例用 batch 真实/通用且 validator 按 quote匹配；先以20-30 pairs pilot 测 invalid率（目标≤10%）+ 独立 semantic audit（natural, both_required, leakage; Hy4.1 flash 异家族）通过才扩到560候选→480valid（或 pilot 后重算 power n）。
> - Primary保持 C_top10 vs RR_top10 或 mirror top5（需新预注册重新选一）；新文献支持生成更自然单问而非显式双子问，需注意这会改变 P1/P2 任务分布，可能 decomposition 优势不同；在 prereg 声明 distribution shift。
> 问短答：
> 1) 根因诊断与文献是否支持？P2R 用 full abstracts + same-topic pairs + one natural question 是否正确，还是应保留“两个并列子问”避免任务变更？
> 2) 新 P2R 应如何预注册（n/候选/pilot/semantic审计阈值；旧P2结果如何隔离；是否允许复用330 docs但新 pairs；是否可以叫新外部复现/confirmatory条件）。 
> 3) 最小下一步：先做 24-pair pilot（同topic/full abstract/prompt v3 + semantic独立审）并报 attrition/naturalness；通过才扩展；请给停止线与不能说的话。

---

## 顾问答复

**1) 诊断与文献是否支持**
- **支持方向，但不要说“已证明”。** 跨主题随机配对、500字残片、无自然共同问题、pid混淆，均与失败现象和4XRAG/多文档QA指南一致；但现有计数是观察性证据，需对invalid/unusable小样本人工复核。**valid470不能视为干净**，可能含机械并列。
- **full abstracts + same-topic pairs + 不同doc family + one natural question，作为新构念P2R是正确的**：文献支持topically related、不可由单文档回答、避免“两个独立问题用and连接”、单一自然问句、综合全部sources。
- **但会改变P1/P2任务分布。** 若你的主假设依赖“显式双部分问题→decomposition优势”，不能直接继承；应二选一：①把P2R预注册为新构念，声明distribution shift，不与P2合并比较；②另设显式two-part臂作次要对照，但仍须审计natural/both_required，不能保留机械并列子问。**不要为了任务兼容而保留“两个并列子问”作为主条件。**

**2) 新P2R预注册要点**
- **隔离旧P2**：旧P2数据/结果归档，不pooling、不补样、不复用P2 pairs；P2只作失败与设计依据，**不用于主效应量/功率估计**。可复用330篇arXiv文档（CC0），但须新seed、新pairs、无P2 pair重叠，并披露文档级重叠。
- **命名**：可叫“新预注册confirmatory item-sampling/internal replication”；**不能叫external replication**，除非换独立语料/标注者/模型/机构。
- **主终点先锁一个**：C_top10 vs RR_top10 **或** mirror top5，二者只能一个primary；分析按topic/doc cluster或置换处理同doc多pair非独立。声明P2R是自然单问构念。
- **n/候选**：目标480 valid；候选数按pilot attrition计算 `ceil(480/(1-p_attrition))`，560仅在attrition≤14%时足够。功率按预先指定的MDE/不一致率计算，**不用pilot性能结果重算**；若需改n，扩展前修订预注册。
- **Prompt v3/validator冻结**：pid用batch真实或通用示例；quote逐字20–120并按quote映射pid；禁止two-part/and并列；必须both_required。
- **semantic审计**：独立异家族模型（Hy4.1 flash，版本冻结、盲法）审natural/both_required/leakage；全候选审计+人工/expert抽查裁决。Pilot门槛建议：24候选，combined pass≥22/24，natural≥22/24，both_required≥22/24，leakage=0；任何严重pid/quote错配、单文档可答、two-part题即停。**24-pair只能当gate，不能证明≤10%；报精确CI。**

**3) 最小下一步与停止线**
先做**24个候选pair pilot**（不是24 valid）：同topic/query-batch、full abstract、不同family、新seed、Prompt v3，跑validator+独立semantic审计。报告：生成数、gen invalid、validator fail、semantic fail（natural/both_required/leakage）、最终usable、自然度1–5分布、Clopper-Pearson/Wilson CI。
- **Go**：usable≥22/24，invalid≤2/24，natural≥22/24，both_required≥22/24，leakage=0，无严重失败。
- **Stop**：usable<22/24；任一leakage；任一维度≥3/24失败；pid/quote错配；同doc family；单摘要可答；two-part/and并列；topic关系无法核验。停后改prompt/配对，新seed重跑pilot；**失败pilot不pool、不扩到560**。
- 通过后按预注册分块扩展，全候选审计；任一批invalid>10%或严重失败即停；不得补样救480。
- **不能说**：P2失败是随机噪声；valid470干净；P2R是外部复现；P2R证明同一decomposition效应；自然单问与P2等价；24-pair证明invalid≤10%；full abstract/同topic保证both_required；LLM审计=专家核验；480 valid已保证；可事后切换primary或合并P2。
