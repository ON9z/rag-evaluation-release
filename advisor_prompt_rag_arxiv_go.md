你是 RAG 实验审稿人。按你的外部公开 corpus restart 建议，构建了公开 arXiv 摘要 corpus 并审计：
- 通过 DeepSeek search/content 18 topics 取 357 unique arXiv abs → 解析/去重后 **342 docs / 1583 chunks**（median 4-8 chunks/doc min2 max8；BGE-small GPU；old quote leak0）；doc_id 与 v2_77/FinAgent/ext 本地都不 overlap；来源公开 arXiv abs（license未逐篇审计）。
- 旧答案泄漏：159 old gold_answer 13gram any **3/159**；旧 query 13gram?未单独算；cross-old embedding?未算（可补）。
- Semantic 65 sample（29 13gram阳性+36阴性）LLM audit（DeepSeek same-family screening；64/65 parsed，missing B088）：**Full 0/64、Partial 0/64、Not 64/64**；即使 missing 算 worst-case full/partial 1/65=1.54%≤2%/≤5% 阈值 → 通过。
- Family（embedding>.95 connected components）：**333 families**（largest component 2 docs; edges9），rep chunks1539，cap4 max pairs666；chunk-level dry-run source pair sampling (unique chunks, different docs, doc cap4): **676 pairs**；cap3 512 pairs；均 ≥ n_req360（目标 power≥.80，P1 p10=.025,p01=0 sim n360=.884）。
- 尚未 author/P2；P2 model config：P1 author=DeepSeek, decomp=Hy4.1 flash(WorkBuddy); 若 P2 用相同配置则非新 model，但新 external corpus+新预注册；若用 Hy4.1 author+DeepSeek decomp则role-swapped（两family已在P1出现）；用户指定 WorkBuddy 模型 Hy4.1 flash（WorkBuddy authoring 360 pairs 很慢/格式风险）。
请短答：
1) 以你 restart 5 闸门：该 arXiv public corpus 是否满足 restart 前提（独立公开/许可/泄漏/family/pairs/power）？还需要补哪些审计（license、cross-old embedding、semantic missing B088、family ICC）才能 Go？
2) Model config：同P1模型配置（DeepSeek author+Hy4.1 flash decomp）在 new external corpus 上算新外部 confirmatory 还是只能 exploratory replication？若只能 exploratory，最小可称“新外部预注册复现”的条件？是否必须新 model family（可用 WorkBuddy Hy4.1 作为 author 与 DeepSeek decomp role-swap 是否够）？
3) 下一步：先冻结 arxiv corpus/审计 + 写 P2 新预注册（n360/C_top10 vs RR_top10 或 C_top5 vs RR_top5 二选一），还是直接 author（DeepSeek API 快 vs Hy4.1 UI慢）？请给 Go/No-Go、最小可行、停止条件与不能说的话。短答。
