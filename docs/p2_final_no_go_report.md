# P2 confirmatory 最终 No-Go 与负结果/可行性报告（2026-12-24）

> 结论（按 `advisor_reply_rag_p2_power_final.md`）：**confirmatory P2 = 最终 No-Go**；C 路径收尾 = **Go**（负结果/可行性报告 + 定义/台账冻结）；Gate D/answer-level 仅 **探索性 Go（非确认性）** 或等待外部公共/新领域 corpus 资源后重新预注册。不把“当前本地 corpus 不可行”写成“效应不存在”。

## 1. 两个本地 corpus 审计回顾
### A. FinAgent fresh corpus（同 repo 新文档）
- 152 docs / 69 dirs / 3817 chunks；doc_id 与 v2_77 disjoint；old quote leak chunks=0；cross-old embedding max .891；无 >0.95 近重（仍有 18 chunks >.90 待 family）。
- 语义可答性 65 sample（29 个旧13gram阳性 +36 random阴性；DeepSeek same-family screening）：**Full 0/65、Partial 25/65=38.5%**（>5% 阈值）、阳性层 Partial 48.3%（>10%）→ **失败→停止 P2**；不能剔 97 docs（余 52 不足），不能改阈值。

### B. 本地非 FinAgent 新领域 corpus（Financial-API/.agents/kronos 等）
- 148 docs / 84 dirs / 1897 chunks；doc_id 与 v2_77/fresh disjoint；old quote leak0；旧答案 13gram 1/159；cross-old max .8785。
- 65 sample semantic audit：**Full 0/65、Partial 2/65=3.1%（≤5%）**、阳性层 0% → **语义阈值通过**（same-family screening；非独立 judge/无 human κ）。
- 但 within cross-doc embedding >0.95 有 627 doc pairs/94 docs；按 >0.95 连通分量仅 **63 doc families**（最大 component 30 docs），每 family 留最多 chunks 仅 **1022 chunks**；>0.90 为 43 families/770 chunks。
- family cap4 最多≈**126 pairs**（每 pair 用 2 families），远低于 n≈240/360/480；要 n≈240 需每 family 平均 7.6 次使用（cap8+），高复用破坏独立性。

## 2. Power 审计（exact McNemar simulation; P1 观测 p10=3/120=.025）
| n | p01=0 power | p01=.005 power |
|---:|---:|---:|
| 120 | .086 | — |
| 240 | **.559** | .283 |
| 360 | **.884** | .499 |
| 480 | **.983** | .666 |
- 目标 power≥.80：**无 loss 约需 n≥360；有 loss p01=.005 需 n>480 或预注册更大 MDE**。**n=240 不符合**（P1 观测效应下仅 .56）；此前“n≈240 为下限”订正为不足。
- 当前本地 corpus（63 families/1022 chunks/cap4 max126 pairs）远不能支撑 n=240/360/480 → confirmatory P2 No-Go 最终确认；语义审计通过只支持可行性，不补救 power。

## 3. 必须写入 final 的定义/充要条件条款
- **n 定义**：n 为独立 paired units 数；n=240 必须是 240 个独立配对样本，不是 240 chunks/126 pairs；家族聚类需 cluster-level n 或设计效应校正（ICC/design effect）。
- **family≠目录**：family 为语义/近重复单元（embedding >0.95 连通分量含传递闭包；>0.90 仅敏感性），须可审计规则/泄漏控制；目录、文件、chunk 均不等于 family。
- **13-gram**：只作词面近重复/噪声过滤启发式，不等于语义同 family；阈值/误报漏报/选 chunk 规则需冻结并报告。
- **semantic judge**：模型/版本/prompt/阈值/盲法/校准与人工抽检一致率须预注册；未验证不得作唯一排除依据。本报告的 same-family screening 仅作可行性，不是独立验证。
- **power 条款**：写明 simulation 参数/表/目标 power≥.80；不得事后改 MDE/效应量；不得用 n=240/126 pairs 冒充足够。
- **边界**：本结论仅确认“当前本地 corpus 下 confirmatory P2 不可行/No-Go”，不宣称 C/C_top10 效应不存在；探索性 result 不得升级确认性；role-swapped models（Hy4.1 author+DeepSeek decomp）非全新模型 family；P1 维持 frozen。

## 4. 可写 / 不可写
**可写**：负结果/可行性报告；corpus 审计数字（family 去重数、disjoint/leak、semantic Full/Partial、power 表）；方法学教训（n 定义、family 定义、power 复核、post-hoc约束）；P2 当前 No-Go/为什么；Gate D/answer-level 仅探索性结论。
**不可写**：P2 confirmatory pass/powered；n=240 为充足/下限；126 pairs=n240；外部 corpus 满足 fresh family 前提；63 families 足够；语义审计通过就 P2 Go；降 n 仍 confirmatory；目录=family；13gram 是纯 noise/或直接定论；same-family judge 当独立验证；剔除文档/改阈值后过关；P1 结果显著/趋势/确认；C 泛化/优于 RR 已确认。

## 5. 最小最终产出与下一步
- **C 收尾 Go**：冻结 `p2_final_no_go_report.md`、`p1/p2` 台账、所有定义/统计条款；保留负结果。
- **若资源到来**：A 路径——构建公开网页/外部新领域 corpus，目标 **≥120 independent families**（cap≤2–4）并先重算 power（无loss n≥360 需≥180 families cap2 或≥90 families cap4? 需预注册 cap/ICC）；重跑同 doc-family/old-answer semantic/power 审计；全过才允许 P2 预注册与 author。
- **探索性路径**：Gate D/answer-level 仅探索性 Go，需标注无独立 docs/human κ；不能替代 confirmatory P2。

## 6. 追记：全量 480 外部本地 docs 的 family 阈值敏感性与最终确认（2026-12-24）
- 为确认“不是 cap3 选样太少”，将 clean 非 FinAgent 外部 docs 从 148 扩到**全部 480 docs/84 dirs**，构建 `rag_p2_ext_all_bge.db`: **5120 chunks**，old quote leak chunks 0；估计 cross-old `.0?`（旧 quote leak0；未重算 semantic；无需，因 family 不足）。
- Doc-family 敏感性（embedding cosine > 阈值连通分量；代表 chunks=每 family 取最大 chunk doc）：
| 阈值 | families | 最大 component docs | rep chunks | cap4 max pairs | cap2 pairs |
|---:|---:|---:|---:|---:|---:|
| 0.90 | 57 | 361 | 913 | 114 | 57 |
| 0.93 | 79 | 353 | 1242 | 158 | 79 |
| 0.95 | 95 | 342 | 1485 | 190 | 95 |
| 0.97 | 128 | 276 | 1712 | 256 | 128 |
| 0.98 | 149 | 253 | 1834 | 298 | 149 |
| 0.99 | 172 | 228 | 2122 | **344** | 172 |
- 即使最松阈值 0.99：**172 families / cap4 max 344 pairs < 无 loss power 所需 n≥360**；且最大 component 仍 228 docs（>0.95 时 342 docs）说明本地外部语料大量模板/README/技能文档近重复、family 高度耦合；cap2 only 172 pairs。**全量 480 docs 仍不满足 confirmatory P2 的 family/power 要求** → 最终 **No-Go 确认**；无需再做 semantic audit/author（语义不会增加独立样本）。
- 顾问 `advisor_reply_rag_ext480.md` 确认：family=embedding>.95 连通分量作为保守泄漏控制合理（作为语义 family 过宽）；阈值敏感性已做（0.90–0.99）；仍 <360 → 写最终 No-Go + 外部公开 corpus prerequisite 并停止；若未来外部公开 corpus 能拆出 ≥180 families 且 cap4 pairs≥360 再转去重/语义审计。
- 下一步：**停止 confirmatory P2**；向用户/未来工作交付最终负结果、可行性报告与外部公开 corpus 资源门槛（≥180 independent families，cap≤4；先重算 power≥.80、doc-family/旧结论语义审计全过再预注册）。当前不 author/不补样/不降 n。
