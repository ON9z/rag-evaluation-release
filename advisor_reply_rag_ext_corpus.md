# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2 在 FinAgent fresh corpus 语义审计失败后（Full0/Partial25/65=38.5% >5%），按你建议 B 检查了本地非 FinAgent 外部/新领域 docs：扫描 Financial-API/.agents/_pandaai_skill_review/.pandadata_skill/kronos/pandaai_mining md，过滤 size/旧quote/alnum/唯一sha → clean 480 docs/84 dirs；parent dir cap3 选 148 docs/84 dirs，构建 `rag_p2_ext_bge.db`: **1897 chunks**，doc_id 与 v2_77/fresh 都 disjoint，old quote leak chunks 0；旧 P1/multi39 gold_answer 13gram any 仅 **1/159**（vs FinAgent fresh 24/120）；cross-old embedding max .8785（>.9 0）。
> 但 **within external cross-doc embedding >0.95 有 627 doc pairs 涉及94 docs**（大量 README/模板/技能文档重复，如 kronos README、Financial-API inspirations README、SKILL.zh-CN vs SKILL）；按 >0.95 连通分量：63 个 doc families（最大 component 30 docs），每 family 保留最多 chunks 仅 **1022 chunks**（若 >0.90 则 43 families/770 chunks）。
> 未做 semantic Full/Partial audit（旧答案 13gram 已很低但尚未 LLM semantic 审计）。请短答：
> 1) 这个外部本地 corpus 是否满足 P2 fresh doc-family 前提？63 families/1022 chunks 对 n≈240 valid/pair 可能不足（family cap4 max 126 pairs）；是否直接 No-Go？还是需要去重后做 semantic audit + power/family cap 再看？
> 2) 若 No-Go，下一步最小合规路径是 A) 构建公开网页/外部新领域 corpus（需更多独立 families）？B) 降低 P2 n（如 120/80）但标 underpowered/pilot？C) 停止 P2，写负结果/可行性报告并做 answer-level/Gate D 探索？请排序；
> 3) 哪些定义/统计条件需先冻结（doc family=组件而非目录；family cap/ICC/power；semantic Full/Partial阈值；role-swapped models）；可写/不可写。
> 短答。

---

## 顾问答复

1) **当前不能认定满足 P2 fresh doc-family 前提；对 confirmatory P2 按现状 No-Go。**  
>0.95 连通分量把 94 docs 压成 63 families、最大 component 30 docs；每 family 限量后仅 1022 chunks。若 family cap4，最多 126 对，低于 n≈240 且 pair 非独立，有效样本不足。旧答案 13gram 1/159、cross-old max .8785 只说明旧泄漏低，不等于 family-fresh。  
**正确动作不是直接全停，而是：先按预注册 >0.95 component 去重/选代表 → 做 LLM semantic Full/Partial 审计（沿用 fresh ≤5% 失败线）→ 按 family ICC/design effect 做 power。** 审计失败或 power 不足才正式 No-Go；不能拿 1897/1022 直接宣称 fresh。

2) **排序：C > A > B。**  
1. **C（最合规最小）**：停 confirmatory P2，写负结果/可行性报告；P2 降为 pilot/探索；做 answer-level/Gate D。  
2. **A**：若必须继续 confirmatory P2，只能建公开网页/外部新领域、更多独立 families，并重冻 family cap 与 power。  
3. **B**：n=120/80 只能标 **underpowered/pilot**，不能作 P2 confirmatory；放最后。若组织硬要求继续 confirmatory，则只能 A，B 不救 confirmatory。

3) **先冻结定义/统计条件：**
- **doc family = embedding >0.95 连通分量（含传递闭包），不是目录**；>0.90 只作敏感性，不换主定义；代表/保留 chunks 规则、去重图版本先定。
- **family cap、ICC/design effect、有效 pairs、alpha/power/MDE**；cap4≤126 pairs 不得称 confirmatory；不得事后降 n 救 power。
- **semantic audit**：Full/Partial 判定、prompt/裁判/抽样/分母、失败阈值（照搬 fresh 的 ≤5% 失败线；Full/Partial 分开报）；审计前不调参。
- **role-swapped models**：固定模型/版本、主/换角色对称、同题同检索、双向都报、不一致裁决预先定；禁止事后选优。
- **可写**：方法学、family 去重数、disjoint/leak、power feasibility、negative result、underpowered pilot、Gate D 探索。  
- **不可写**：外部 corpus 满足 fresh family 前提、P2 confirmatory pass、63 families 足够、未审计 semantic pass、降 n 仍 confirmatory、family=目录或事后改阈值。
