# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P1/P2 已按你多轮审查冻结：P1 primary null/uncertain；P2 confirmatory 最终 No-Go（FinAgent fresh semantic Partial38.5%>5%；本地外部全量480 docs family 57–172、cap4 max114–344 pairs < power所需 n≥360；power sim n240 .559/n360 .884/n480 .983）。我们准备写最终 RAG 研究综合报告并停止本地 confirmatory 尝试；不再用本地文档调参/凑数。请短答最终报告必须包含/不得遗漏的定义充要条件、负结果边界、以及下一步如果外部公开 corpus 资源到位应具备的最小 restart 前提；不要客套。

---

## 顾问答复

**1. 必须写死的定义/判定式**
- **P1**：按冻结口径复述 primary estimand、contrast、分母、缺失/排除规则与判定规则；“null/uncertain”只是该冻结规则下的结论状态。未做 equivalence margin 时，不得写成“无效应”“等价”或“RAG无效”。
- **P2 confirmatory No-Go 的充要表述**：`No-Go ⇔ confirmatory test未完成 ∧ 在eligible local external corpus上按冻结family口径与cap4可达到的最大pair数 < n_req`。`n_req`由预注册目标power与power simulation定义；当前口径为 **n≥360 pairs**。No-Go 是“冻结协议下无法完成有足够power的confirmatory检验”，不是confirmatory阴性结果。
- **FinAgent fresh semantic Partial 38.5%>5%**：必须给出分子/分母、指标定义、CI/不确定性、多重性与选择规则；只能写成 **partial/探索性信号**，不得写成confirmatory阳性，不得用来推翻No-Go或恢复本地confirmatory。
- **资源与power数字不得省略**：local external full **480 docs**、冻结family口径下 **57–172 families**、**cap4 max 114–344 pairs < n≥360**；480 docs不等于独立样本量，报告必须写有效单位是pair/family并报告聚类处理。Power sim 必须带假设、alpha、单双侧、目标power，列出 **n240=.559、n360=.884、n480=.983**。
- **停止规则**：本地confirmatory已关闭；不得再用本地文档调参、凑数、合并多个本地corpus、放宽cap4、改family单位、事后改endpoint或反复peek以跨过n≥360。

**2. 负结果边界**
- 可写：P1为冻结primary口径下 null/uncertain；P2为冻结协议+现有本地外部corpus+cap4+power门槛下 No-Go；FinAgent Partial 38.5%>5%为partial信号；本地全量资源不足power。
- 不可写：RAG整体无效/失败；无效应或等价；FinAgent Partial证明confirmatory成功；480 docs“够用”；No-Go是科学阴性结论；结果可外推到所有公开corpus、模型或检索器；partial信号可补偿本地power不足。

**3. 外部公开corpus到位后的最小restart闸门（全部满足才启动）**
1. **独立外部公开corpus**：可实际取得、许可合规、未参与既往调参/设计；完成泄漏审计并冻结family/cluster映射。
2. **数量与power先验达标**：不读结局的dry-run计数证明在冻结cap4下可达到的eligible pairs **≥n_req** 且cluster数足够；当前 **n≥360仅为此前simulation下的floor**，外部ICC/缺失/聚类不同须重新预注册simulation。目标power须先定；若目标80%，当前sim下n360=.884；若目标90%，不得用n360冒充达标，须重算n。
3. **新预注册与锁版**：新confirmatory协议、endpoint、alpha/多重性、排除、停止规则、模型/prompt/retriever版本、分析代码全部锁定；不得使用本地数据。
4. **独立held-out/前瞻锁定与盲法**：结局锁仓后再分析，禁止adaptive n、peek或事后改口径。
5. **Go/No-Go闸门**：资源、独立性、pair/cluster数或power任一不达即不restart；达标的restart属于**新的外部confirmatory验证**，不得写成原P2的继续或补数。
