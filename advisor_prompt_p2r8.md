你是 RAG 实验审稿人。P2R-7 已在 P2R-6B 24 clean held-out bank 上跑完（探索性，非 confirmatory）：D_B50 all@5 11/24；D_B100 11/24；A2 decomp 12/24；A2_swap（交换 S1/S2）14/24；primary A2 vs D_B100 +1/24（3 gain: HP02/20/21, 2 loss: HP26/28, 19 tie）。decomp fidelity audit fail 2/24（HP07/HP17：原 query 是“结合两者发现/如何互补”的综合关系，分解器把它们改写成各自独立问题，遗漏 relation/complementary 维度）；translation fail 1/24（HP03），leakage 0；order_matches_mention 全 true；union_candidate_all@100=24/24。
失败模式：decomp prompt 只要求拆两侧对象，没有要求保留原 query 的**比较/互补/综合关系**；A2 固定给 S1 3槽/S2 2槽，order-swap 14/24 显著更高（但只敏感性）；bank 只有 24 条且 n=24 描述性；P2R-6B bank 与 final24 不重叠但旧 doc/topic 复用。

下一候选：
(1) **P2R-8 exploratory mechanism probe on same bank**：更新 comparison-side prompt v2（明确保留关系/互补/结合维度并在两子查询中保持可组合；仅修复 HP07/HP17 类，不按结果挑 query；预注册后重生成）；同时预注册对称/顺序无关 merge 候选（例如 union top5 via per-subquery RRF score/rank；或 pair top1+top1 后按 rank 交替无 3/2 bias）；在 same bank 上一次性跑，明确 post-hoc exploratory、不能称验证/不能替代 P2R-7 primary；下一步仍需新 held-out bank 验证。
(2) 先建**新 held-out bank**（剩余 154 unjudged 都触及 final24 docs，duplicate quote 风险高；或扩 corpus 新主题/新 docs 到更大候选池）再验证 prompt v2/merge；不在 P2R-6B bank 上继续试方法。
(3) 停止 decomposition 线，回到扩 corpus/构建更大 query bank，为 confirmatory P2 做准备。
问短答：哪一个是正确最小下一步？若做 (1)，prompt v2 最小修改是什么、merge 选什么才公平/不 post-hoc？是否需要先扩 corpus？停止线/不能说的话。请给可执行 prereg 条款。