你是 RAG 实验审稿人。P2 在 FinAgent fresh corpus 语义审计失败后（Full0/Partial25/65=38.5% >5%），按你建议 B 检查了本地非 FinAgent 外部/新领域 docs：扫描 Financial-API/.agents/_pandaai_skill_review/.pandadata_skill/kronos/pandaai_mining md，过滤 size/旧quote/alnum/唯一sha → clean 480 docs/84 dirs；parent dir cap3 选 148 docs/84 dirs，构建 `rag_p2_ext_bge.db`: **1897 chunks**，doc_id 与 v2_77/fresh 都 disjoint，old quote leak chunks 0；旧 P1/multi39 gold_answer 13gram any 仅 **1/159**（vs FinAgent fresh 24/120）；cross-old embedding max .8785（>.9 0）。
但 **within external cross-doc embedding >0.95 有 627 doc pairs 涉及94 docs**（大量 README/模板/技能文档重复，如 kronos README、Financial-API inspirations README、SKILL.zh-CN vs SKILL）；按 >0.95 连通分量：63 个 doc families（最大 component 30 docs），每 family 保留最多 chunks 仅 **1022 chunks**（若 >0.90 则 43 families/770 chunks）。
未做 semantic Full/Partial audit（旧答案 13gram 已很低但尚未 LLM semantic 审计）。请短答：
1) 这个外部本地 corpus 是否满足 P2 fresh doc-family 前提？63 families/1022 chunks 对 n≈240 valid/pair 可能不足（family cap4 max 126 pairs）；是否直接 No-Go？还是需要去重后做 semantic audit + power/family cap 再看？
2) 若 No-Go，下一步最小合规路径是 A) 构建公开网页/外部新领域 corpus（需更多独立 families）？B) 降低 P2 n（如 120/80）但标 underpowered/pilot？C) 停止 P2，写负结果/可行性报告并做 answer-level/Gate D 探索？请排序；
3) 哪些定义/统计条件需先冻结（doc family=组件而非目录；family cap/ICC/power；semantic Full/Partial阈值；role-swapped models）；可写/不可写。
短答。
