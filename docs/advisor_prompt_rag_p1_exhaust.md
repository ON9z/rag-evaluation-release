你是 RAG 实验审稿人。P1 已按 `advisor_reply_rag_after_p1.md` 收尾（primary A3 vs A2 +2.5pp b3/c0 p=.25 CI含0；不显著/不确定；`sealed_b_p1_closure.md`）。按你 P2 建议（fresh source pairs、新 doc clusters、n≈240 valid、新 author/decomp 模型、C_top10 vs RR_top10 或 C_top5 vs RR_top5）做剩余池审计：
- v2_77 corpus 7317 chunks；排除所有旧 annotated acceptable/quotes + heldout_sources + sealed_sources_b 源 chunks 后，**eligible chunks 仅剩 5464，但只剩 38 docs**；doc cap4 最多 63 pairs、cap6 最多 90 pairs（doc cap6=sum min(count,6)//2=90），无法达到 n≈240，甚至 120 也需高 doc 复用（>6/7）且 doc 独立性弱；剩余 docs 与 P1/fresh 48 docs? P1 used 55 docs; overlaps.
- 文献（第二十一次检索）：grouped/document-level split 必须保持 doc families/来源隔离；新案例/新 doc 不同 claim；row shuffle/跨 doc 重用会把同源衍生题分到 train/test；RePLIQA 强调 unseen reference content；post-hoc 过滤不替代独立验证。
- P1 剩余定义审计发现：author valid 120/140（14.3% invalid）；k=1 18/120 fallback; semantic audit 15/24（1/15 both_required false B029，9 missing）；union subquery top5 85.83/top10 90.0/top20-50 90.83；P1 primary null/frozen。
请简短回答：
1) 剩余池只有 38 docs / cap6 max 90 pairs，P2 n≈240 不可行；是否应明确 No-Go，要求新文档/corpus（document-level fresh）或外部数据，而不是在同77 docs里高复用凑 P2？如果只用剩余38 docs cap6 做 n=90 或跨P1+P2合并，是否违规/不可称 fresh/generalization？
2) 当前最合规的下一步是什么：A) 写 P2 Go/No-Go + corpus expansion prerequisites 并冻结 P1/P2-未执行；B) 用剩余90 pairs 做小规模 P2 pilot，明确同 corpus/高复用/非独立，仅估计 C_top10 vs RR_top10 可行性；C) 对现有多39/P1 做其他无新文档分析；D) 其他？
3) 若选 A，需在定义/台账写哪些硬条件（doc disjoint、n、模型、semantic audit、统计）？若选 B，n=90 的功效/claim ceiling/停止条件是什么？
4) 还有什么定义充要条件/主次问题（P1 primary null 后继续创新是否应换方向，例如 answer-level/Gate D or corpus expansion）？请一页短答，不要客套。
