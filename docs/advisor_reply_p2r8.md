# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2R-7 已在 P2R-6B 24 clean held-out bank 上跑完（探索性，非 confirmatory）：D_B50 all@5 11/24；D_B100 11/24；A2 decomp 12/24；A2_swap（交换 S1/S2）14/24；primary A2 vs D_B100 +1/24（3 gain: HP02/20/21, 2 loss: HP26/28, 19 tie）。decomp fidelity audit fail 2/24（HP07/HP17：原 query 是“结合两者发现/如何互补”的综合关系，分解器把它们改写成各自独立问题，遗漏 relation/complementary 维度）；translation fail 1/24（HP03），leakage 0；order_matches_mention 全 true；union_candidate_all@100=24/24。
> 失败模式：decomp prompt 只要求拆两侧对象，没有要求保留原 query 的**比较/互补/综合关系**；A2 固定给 S1 3槽/S2 2槽，order-swap 14/24 显著更高（但只敏感性）；bank 只有 24 条且 n=24 描述性；P2R-6B bank 与 final24 不重叠但旧 doc/topic 复用。
> 
> 下一候选：
> (1) **P2R-8 exploratory mechanism probe on same bank**：更新 comparison-side prompt v2（明确保留关系/互补/结合维度并在两子查询中保持可组合；仅修复 HP07/HP17 类，不按结果挑 query；预注册后重生成）；同时预注册对称/顺序无关 merge 候选（例如 union top5 via per-subquery RRF score/rank；或 pair top1+top1 后按 rank 交替无 3/2 bias）；在 same bank 上一次性跑，明确 post-hoc exploratory、不能称验证/不能替代 P2R-7 primary；下一步仍需新 held-out bank 验证。
> (2) 先建**新 held-out bank**（剩余 154 unjudged 都触及 final24 docs，duplicate quote 风险高；或扩 corpus 新主题/新 docs 到更大候选池）再验证 prompt v2/merge；不在 P2R-6B bank 上继续试方法。
> (3) 停止 decomposition 线，回到扩 corpus/构建更大 query bank，为 confirmatory P2 做准备。
> 问短答：哪一个是正确最小下一步？若做 (1)，prompt v2 最小修改是什么、merge 选什么才公平/不 post-hoc？是否需要先扩 corpus？停止线/不能说的话。请给可执行 prereg 条款。

---

## 顾问答复

**结论：选 (1)，但只作一次性、冻结的机制探针，不称验证；先不扩 corpus。** 若当前目标是拿 confirmatory 证据，则必须选 (2)；(3) 暂过早。A2_swap 14/24 只是顺序敏感性描述，不能当主结果；同一 bank 再跑只能归因机制，不能补强 P2R-7。

### Prompt v2 最小修改
只改分解提示，不换模型、retriever、候选深度、few-shot/解码参数：
> 先识别原 query 的关系类型（比较/互补/结合/综合）及共同比较轴或互补轴；保留原两侧对象的同时，两子查询均须携带该轴/指向及其可组合约束；不得改写为互不相关的独立问题。输出 `relation_type, axis, S1, S2`。

不得把 HP07/17 或任何 bank query 写进 prompt/示例；这是通用关系保留规则。HP03 翻译问题不同时修、不剔除，主报仍按 24/24。

### Merge 选择
预登记**唯一主 merge：对称 RRF**，不要看到结果再选。
- 对每个子查询，用与 P2R-7 相同的候选深度；在并集上  
  `score(d)=Σ_i 1/(60+rank_i(d))`，缺失 rank 记 0；取 top5；
- 平局按 `min(rank_i)`、再按稳定 `doc_id`；
- 对 S1/S2 交换严格对称；同候选、同深度，只改融合，不调权重或 k。
“top1+top1 后交替”在 5 槽下仍有奇偶/末槽偏置，不选。RRF 的交换不变性是构造性质，不是实证发现。

### 可执行登记条款
1. **定位**：P2R-8=same-bank exploratory mechanism probe；不是 held-out、不是 confirmatory、不能替代 P2R-7 primary。
2. **冻结**：corpus、24 queries、gold、retriever、embedding、top-k/深度、LLM/seed/temp、prompt v1/v2 hash、RRF k=60 全部先冻结；只跑一次。
3. **条件**：预列 `prompt {v1,v2} × order {原序,swap} × merge {3/2 quota, RRF}`；主关注固定为 v2+RRF；其余为机制/敏感性。
4. **审计**：盲于条件按固定 rubric 审全部 24 条 relation fidelity、translation、leakage；报告全部 query 的 gain/loss，不只 net；HP03 单列但不排除。
5. **共同机制终点**：v2 的 relation-omission failure=0 且无新增失败；RRF 下 24/24 交换后最终列表/分数一致。
6. **推进/停止线**：只有机制终点全过，且 v2+RRF all@5 不低于 A2 v1 原序 12/24、并高于 D_B100 11/24，才允许建新 held-out；否则停止 decomposition 推广。不得在同一 bank 再改 prompt/merge 迭代。
7. **下一验证**：新 bank 必须预先建好、与 final24（并尽量与 P2R-6B 旧 topic/docs/quotes）文档和释义去重，样本量按 pre-registered power；剩余 154 条因都触及 final24 docs 不自动算 clean。确认前通常需扩 corpus 到新主题/新 docs；做 P2R-8 本身不需要先扩。

### 停止线/不能说的话
- 不能说“P2R-8 验证/证实了 v2 或 RRF”“消除了顺序偏置的一般问题”“14/24 显著”“可替代 P2R-7”“24/24 union candidate 证明方法有效”（那只是覆盖上限）。
- 不能按 HP07/17 或结果挑 query/merge 后报最好；不能再在本 bank 调参。
- n=24 只能报计数和逐 query 差异；p 值/CI 也只能描述性。若机制终点或停止线失败，停止 decomposition 线并转 (3)。
