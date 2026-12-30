# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。按你的外部公开 corpus restart 建议，构建了公开 arXiv 摘要 corpus 并审计：
> - 通过 DeepSeek search/content 18 topics 取 357 unique arXiv abs → 解析/去重后 **342 docs / 1583 chunks**（median 4-8 chunks/doc min2 max8；BGE-small GPU；old quote leak0）；doc_id 与 v2_77/FinAgent/ext 本地都不 overlap；来源公开 arXiv abs（license未逐篇审计）。
> - 旧答案泄漏：159 old gold_answer 13gram any **3/159**；旧 query 13gram?未单独算；cross-old embedding?未算（可补）。
> - Semantic 65 sample（29 13gram阳性+36阴性）LLM audit（DeepSeek same-family screening；64/65 parsed，missing B088）：**Full 0/64、Partial 0/64、Not 64/64**；即使 missing 算 worst-case full/partial 1/65=1.54%≤2%/≤5% 阈值 → 通过。
> - Family（embedding>.95 connected components）：**333 families**（largest component 2 docs; edges9），rep chunks1539，cap4 max pairs666；chunk-level dry-run source pair sampling (unique chunks, different docs, doc cap4): **676 pairs**；cap3 512 pairs；均 ≥ n_req360（目标 power≥.80，P1 p10=.025,p01=0 sim n360=.884）。
> - 尚未 author/P2；P2 model config：P1 author=DeepSeek, decomp=Hy4.1 flash(WorkBuddy); 若 P2 用相同配置则非新 model，但新 external corpus+新预注册；若用 Hy4.1 author+DeepSeek decomp则role-swapped（两family已在P1出现）；用户指定 WorkBuddy 模型 Hy4.1 flash（WorkBuddy authoring 360 pairs 很慢/格式风险）。
> 请短答：
> 1) 以你 restart 5 闸门：该 arXiv public corpus 是否满足 restart 前提（独立公开/许可/泄漏/family/pairs/power）？还需要补哪些审计（license、cross-old embedding、semantic missing B088、family ICC）才能 Go？
> 2) Model config：同P1模型配置（DeepSeek author+Hy4.1 flash decomp）在 new external corpus 上算新外部 confirmatory 还是只能 exploratory replication？若只能 exploratory，最小可称“新外部预注册复现”的条件？是否必须新 model family（可用 WorkBuddy Hy4.1 作为 author 与 DeepSeek decomp role-swap 是否够）？
> 3) 下一步：先冻结 arxiv corpus/审计 + 写 P2 新预注册（n360/C_top10 vs RR_top10 或 C_top5 vs RR_top5 二选一），还是直接 author（DeepSeek API 快 vs Hy4.1 UI慢）？请给 Go/No-Go、最小可行、停止条件与不能说的话。短答。

---

## 顾问答复

1) **结论：Conditional Go / 目前 No-Go。** 按 restart 5 闸门：  
- **独立公开源**：过（公开 arXiv abs；doc_id 不重叠；provenance 可查）。  
- **许可**：未闭合。license 未逐篇审计，只能称“arXiv 公开可访问摘要，遵守 arXiv terms”，不能说“逐篇许可已审计/可自由再分发”。需至少记录 arXiv ToS + 抽样/逐篇许可，不能清除的移除或仅保留摘要引用。  
- **泄漏**：暂过但未闭合。3/159=1.89% 旧 gold 13gram 阳性需人工判是否 boilerplate；semantic 64/64 Not 且 missing B088 的 worst-case 1/65=1.54% 可作敏感性通过，但应人工看 B088；必须补 **cross-old embedding**（doc/chunk/query nearest-sim 分位数 + top-hit 人工审）和旧 query 13gram（建议）。高相似/Full/Partial 需 quarantine/resample。  
- **family/pairs**：结构好（333 families，max2，edges9；676/512≥360），但 **family ICC/design effect 未算**，且需确认 pair 两文档来自不同 family；否则 cluster 校正或重采样。  
- **power**：n360、sim .884 暂过；待 ICC 敏感性（0/.05/.1/.2）确认 cluster 后仍≥.80。  
**Go 条件**：完成 license 处理 + cross-old embedding + B088 人工/最坏-case记录 + family ICC/跨family配对 + 冻结 corpus hash/seed/pair list。都过才 Go；否则 No-Go。

2) **Model config**：同 P1 配置（DeepSeek author + Hy4.1 flash decomp）放到新 external corpus，且**在 authoring/看 outcome 前**冻结并预注册，可称 **“新外部预注册复现”**，对 corpus/external validity 有 confirmatory 意味；但**不能称 independent model-family confirmation**，因为模型 family 与 P1 相同。未预注册则只能 exploratory replication。  
最小可称“新外部预注册复现”：corpus/audits 先冻结；P2 预注册 primary endpoint、n360、抽样/排除/分析固定；无 P1 泄漏；明确报告 model-family 非独立。  
**不必须新 model family** 才能叫外部复现；但若要称“新 model-family confirmatory/generalization”，必须有 P1 未出现的新 family。**WorkBuddy Hy4.1 author + DeepSeek decomp role-swap 不够**：两 family 都已在 P1 出现，只能算 role-swapped robustness/secondary replication，不是新 family。

3) **下一步：先不要直接 author。** No-Go to authoring；先冻结 arXiv corpus/审计 + 写 P2 预注册。二选一建议：**C_top10 vs RR_top10 作唯一 primary**（更稳、少稀疏/格式风险；top5 作预注册 secondary/exploratory），除非 P1 primary 是 top5 且复现必须同 endpoint，则 mirror P1；不要两个都当 primary。  
之后：同配置 primary 可先用 DeepSeek API author（快）并做 schema validator；Hy4.1 role-swap 只作 secondary，慢/格式风险高，不要先跑。  
**最小可行**：360 pairs（若 ICC 校正后不足则加 n）+ 一个 primary endpoint + 冻结 seed/hash/排除规则 + 分批 authoring/格式校验。  
**停止条件**：license 未清；cross-old 高泄漏/人工发现 Full/Partial；B088 发现泄漏；ICC 校正后 power<.80；pair 同 family/重叠未处理；authoring parse/missing >10% 或按条件 differential missing；预注册前看 outcome。  
**不能说的话**：不能说“license 已逐篇审计/可自由再分发”；“新 model-family confirmation”；“role-swap=新 family”；“semantic leak 真为 0”（B088缺失+同family screening）；“cross-old leak=0”（未算）；“family ICC=0”；“n360 无视ICC必 powered”；“restart 已完全通过”；未冻结预注册前不能说 confirmatory。
