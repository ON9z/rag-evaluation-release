# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P1 已按 `advisor_reply_rag_after_p1.md` 收尾（primary A3 vs A2 +2.5pp b3/c0 p=.25 CI含0；不显著/不确定；`sealed_b_p1_closure.md`）。按你 P2 建议（fresh source pairs、新 doc clusters、n≈240 valid、新 author/decomp 模型、C_top10 vs RR_top10 或 C_top5 vs RR_top5）做剩余池审计：
> - v2_77 corpus 7317 chunks；排除所有旧 annotated acceptable/quotes + heldout_sources + sealed_sources_b 源 chunks 后，**eligible chunks 仅剩 5464，但只剩 38 docs**；doc cap4 最多 63 pairs、cap6 最多 90 pairs（doc cap6=sum min(count,6)//2=90），无法达到 n≈240，甚至 120 也需高 doc 复用（>6/7）且 doc 独立性弱；剩余 docs 与 P1/fresh 48 docs? P1 used 55 docs; overlaps.
> - 文献（第二十一次检索）：grouped/document-level split 必须保持 doc families/来源隔离；新案例/新 doc 不同 claim；row shuffle/跨 doc 重用会把同源衍生题分到 train/test；RePLIQA 强调 unseen reference content；post-hoc 过滤不替代独立验证。
> - P1 剩余定义审计发现：author valid 120/140（14.3% invalid）；k=1 18/120 fallback; semantic audit 15/24（1/15 both_required false B029，9 missing）；union subquery top5 85.83/top10 90.0/top20-50 90.83；P1 primary null/frozen。
> 请简短回答：
> 1) 剩余池只有 38 docs / cap6 max 90 pairs，P2 n≈240 不可行；是否应明确 No-Go，要求新文档/corpus（document-level fresh）或外部数据，而不是在同77 docs里高复用凑 P2？如果只用剩余38 docs cap6 做 n=90 或跨P1+P2合并，是否违规/不可称 fresh/generalization？
> 2) 当前最合规的下一步是什么：A) 写 P2 Go/No-Go + corpus expansion prerequisites 并冻结 P1/P2-未执行；B) 用剩余90 pairs 做小规模 P2 pilot，明确同 corpus/高复用/非独立，仅估计 C_top10 vs RR_top10 可行性；C) 对现有多39/P1 做其他无新文档分析；D) 其他？
> 3) 若选 A，需在定义/台账写哪些硬条件（doc disjoint、n、模型、semantic audit、统计）？若选 B，n=90 的功效/claim ceiling/停止条件是什么？
> 4) 还有什么定义充要条件/主次问题（P1 primary null 后继续创新是否应换方向，例如 answer-level/Gate D or corpus expansion）？请一页短答，不要客套。

---

## 顾问答复

1) **是，P2-as-specified 应明确 No-Go。** 剩余 38 docs、cap6 最多 90 pairs，远低于 n≈240；按 cap6 且零损耗，240 pairs 至少需 80 docs，叠加 14.3% invalid、semantic audit 与 family 隔离缓冲，实际需约 100–120+ 新 docs。同 77 docs 内高复用不能称 fresh/doc-level independent；跨 P1+P2 合并是 post-hoc pooling，P1 primary 已 null/frozen，不能称 fresh/generalization，且属 protocol deviation。剩余 90 pairs 只能叫 **feasibility pilot**，不是 P2 confirmatory。文献要求 grouped/document-level split 保持 doc families/来源隔离、新案例/新 claim、row shuffle/跨 doc 重用禁止；RePLIQA 的 unseen reference content 也不满足。

2) **下一步选 A（主选）**：写 P2 Go/No-Go + corpus expansion prerequisites，冻结 P1 与 P2-未执行；同时启动新文档/corpus 或外部数据的 document-level fresh 审计。**B 仅可作资源受限时的 pilot**：明确同 corpus、高复用、非独立，仅估 C_top10 vs RR_top10 可行性与审计流程，不作效力/泛化 claim；不得称 P2/fresh。**C 仅 exploratory/secondary**，不能救 P1 primary。D 可加：若扩 corpus 不可行，转 answer-level/Gate D 探索或负结果/可行性报告。

3) **若选 A，台账硬条件**：  
- **Docs**：与 P1/fresh 48/heldout/sealed/旧 annotated acceptable+quotes 全 doc-disjoint；按 source family/URL/author/claim cluster 隔离；不接纳同源衍生题；pre-register doc-level split，禁止 row shuffle。  
- **n**：n≈240 **valid** 为下限，不是充分；cap4 需 ≥120 docs，cap6 需 ≥80 docs 零损耗，建议 ≥120 docs 缓冲；power 按 discordant pairs 预计算，≥80% 才 Go。  
- **Models**：新 author/decomp 模型与版本 hash 冻结；test 不看、不调参；primary 只选 **C_top10 vs RR_top10**（或预注册 top5，二选一），其余 sensitivity。  
- **Semantic audit**：预注册抽样/盲审比例；author valid、k=1 fallback、missing、both_required false 全台账；missing 不得静默丢弃；设 Go 阈值（如 semantic pass≥90% 且 lower CI 达标、invalid≤10–15%），B029 类失败计入。  
- **统计**：exact McNemar/按 doc family cluster bootstrap；预注册 alpha、CI、missing 处理、停止规则；P1 只可预注册 pooled secondary，不称 fresh。  

**若选 B**：n=90 对 +2.5pp 的 CI 通常 >±10pp，功效不足；claim ceiling 仅“流程可行/信号方向”，不得报显著性主结论。停止条件：doc cap/复用超限、semantic audit 不达标、discordant pairs 过少、CI 过宽、达到 90 即停，不扩样本救 p。

4) **P1 primary null 后继续同线 C_top10 vs RR_top10 属 rescue，不是创新确认。** 主次上只允许一个新 primary；其余全部 secondary/exploratory。无新文档则不做 confirmatory，改 answer-level/Gate D 探索或负结果/可行性论文；Gate D 若要 confirmatory 同样需独立新 docs。不要用 top20–50 或 union 指标翻案；P1 null/不确定结论保持冻结。
