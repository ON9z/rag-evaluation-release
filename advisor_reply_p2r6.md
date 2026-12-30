# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2R-5 跨语言诊断结果（final24，探索性）：A xl_dense_minilm all@5 0/24、all@10 4/24、candidate@50 14/24；C en_bm25_heading all@5 2/24、all@10 8/24、candidate@50 18/24；D xl_rrf all@5 4/24、all@10 9/24、candidate@50 19/24；E rerank all@5 3/24、all@10 10/24、candidate@50 19/24。BM25 nonempty 24/24；candidate-covered 但 rank>5 的 units：D 21/48、E 22/48。候选覆盖已基本解决，top5 排序/截断是当前主瓶颈。P2R-5 固定翻译/四臂为 exploratory，无 pass 阈值。
> 
> 下一步两候选：
> (1) **P2R-6 query decomposition diagnostic（仍在 final24，探索性，新 prereg）**：用固定 Hy4.1 prompt 将每条 query 分解为 2 个覆盖两篇/两个方面的子查询（只传 query，不传 gold/docs/gold quotes；24 条一批）；固定翻译子查询（DeepSeek 同 prompt 规则）；固定 base 用 P2R-5 D（中文子查询→MiniLM dense top50；英文翻译子查询→BM25 heading top50；RRF k60）得到每子查询 top5；固定 merge：A2 round-robin（S1r1,S2r1,S1r2,S2r2,S1r3 去重，不足用 full-query D top5 补）或 A3 score-minmax forced top1（P1 规则）；与 P2R-5 D baseline 4/24 比较，报告 all@5/all@10/unit recall/candidate@50 逐条；不做 rerank/answer/新数据；声明 base 与 merge 的选择来自 P2R-4/5 与 P1，是 exploratory，不能选 best/确认。
> (2) 先用剩余 relation-yes 77 对（doc-disjoint max 31；若允许 doc reuse 可做 attempt 40，产出约24 clean）生成 **新 held-out query bank**（同 P2R-3 v4.1 author+Hy4.1 审计），再在 held-out 上验证 P2R-5 配置与 decomposition，避免继续在 final24 上试方法。
> 
> 问短答：
> 1) 哪一个是正确的最小下一步？是否应先做新 held-out 再 decomposition，还是 decomposition 在 final24 作为 exploratory 可接受？若先 held-out，doc reuse/attempt N 选多少、停止线是什么？
> 2) 若做 decomposition：base 选 D 是否太 post-hoc？merge 选 A2 还是 A3（P1 里 A3 null）？子查询数固定 2 还是允许 k=1..2（若 k=1 fallback）？如何防止子查询变成答案/泄漏（不能用 gold）？如何审计子查询质量/顺序配对？
> 3) 指标/停止线/不能说的话；尤其是不能把 final24 上的提升当验证/确认，不能选 best 后称成功。请给可执行 prereg 条款。

---

## 顾问答复

1) **先做新 held-out，再做 decomposition；不要把 final24 上的 decomposition 当验证。**
- 正确最小下一步：按 P2R-3 v4.1 author+Hy4.1 审计先建 query-level held-out bank；在触碰该 bank 的检索结果前，冻结 P2R-5 D、Hy4.1 分解 prompt、翻译 prompt、k、merge 与指标。之后对 held-out 一次性跑 D 与 decomposition。final24 上的 decomposition 只能在**所有选择已冻结后**作为纯 exploratory diagnostic，且不能反向改 prompt/merge/base。
- 选 **允许 doc reuse、attempt cap=40**：目标 24 条 audit clean，先到先停（24 clean 或 40 attempts，二者先到）。理由：系统不是训练式方法，query-level held-out 比 doc-disjoint 更关键；doc-disjoint 最多 31 对，审计后约不足 20，统计上更弱。必须排除与 final24 重复的 query/gold quote，记录文档重叠率，并做按 doc 聚类的敏感性报告；同文档不要无限集中。
- 停止线：到 24 clean 即停；到 40 attempts 即使不足 24 也停，用实际 N 报告，不得因结果好坏补样。若 40 后 <20 clean，只能作 feasibility/exploratory，不做“确认”或强结论；若发现污染、重复或审计规则失效，停止并按新 prereg 重来。生成审计规则须在运行前固定，不能看完检索结果再删 query。

2) **若做 decomposition 的冻结选择**
- **Base D：在 final24 上比较是 post-hoc/winner-conditioned；只能叫诊断，不能叫验证。** 在 fresh held-out 上，D 必须作为事先锁定 baseline，不能再从 A/C/D/E 中按 held-out 结果换 base。也不要在看到 decomposition 后改 RRF k、top50、翻译规则。
- **Merge 选 A2 作 primary，A3 不启用为决策臂。** A2 不依赖跨子查询分数校准，且保留两方面贡献；P1 的 A3 已 null，且 forced top1 风险更高。若为完整报告预注册 A3，也只能作 secondary diagnostic，不能在 A2 差、A3 好时改称 A3 成功。
- **子查询数：主分析固定 k=2。** 不允许按检索结果选择 k=1/2。只有预先定义的“原 query 本身只有一个不可分信息需求/技术生成失败”才允许 k=1 fallback；fallback 时建议直接使用 full-query D top5（保守、与 baseline 同处理），保留在 ITT 分母，并另报 k=2 per-protocol 与 fallback 数。
- **防答案/泄漏：** 分解器只接收原始 query 与固定 prompt，不接收 gold/docs/gold quotes、旧检索结果或 P2R 指标；禁止补新实体、数字、关系或结论，禁止把未知答案具体化，禁止输出陈述式答案/引用；子查询必须保持“查询/信息需求”形式。24 条一批可以，但每条独立、结构化输出，固定温度/种子与重试规则；不得按检索分数重写。
- **审计/配对：** 检索前用固定 rubric 审计：①保留原 query 全部约束、无新增事实；②两条子查询互补且覆盖两个 clause/aspect；③非近重复；④非答案式/非泄漏；⑤翻译保真。作者+固定 LLM 双审，分歧按预定义裁决，审计者不看 all@5。S1/S2 顺序必须按原 query clause/mention 顺序；无自然顺序时用事先封存的 hash/随机种子分配，绝不能按“哪条检索更强”排序。因为 A2 是 3 槽给 S1、2 槽给 S2，顺序会影响 top5；应把顺序分配固定并报告少量顺序交换敏感性，但不能据此选优。

3) **指标、停止线与措辞**
- 主终点预注册为 **all@5**；次终点 **all@10、unit recall@5/@10**；**candidate@50** 作为覆盖守恒/guardrail，必须同时报告。逐条给 24 条的 paired delta（decomp−D）、失败/fallback、审计通过率、BM25 nonempty；给 exact/bootstrap 区间并明确 n 很小、非确证性。不得只报 aggregate 或只报提升项。
- 运行停止线：冻结后每臂只跑一次；不得在 held-out 上迭代 prompt/merge/k/rerank/answer。技术性停止可预定义为：clear answer/gold leakage、审计不可用或无法成对超过预先阈值（如 >4/24）即停，报告 feasibility failure，不能当场修 prompt 后继续。任何事后 bug fix 必须版本化并说明是否看过结果。
- 不能说的话：final24 上任何提升都只能说“exploratory diagnostic signal”，不能说验证、确认、成功、有效、显著、泛化、解决 top5 瓶颈、pass；“选了 A2/A3 中赢家所以成功”禁止。即使 fresh held-out 正向，也只能说“在一个 ≤24 条的小型内外部 exploratory bank 上有待复现信号”，不能作 confirmatory claim；要确认需另建更大样本并按 confirmatory 设计预注册。

**可直接写进 P2R-6 prereg 的条款骨架：** 目的=诊断 decomposition 在冻结 D 上是否改变 top5/10；数据=fresh P2R-3 v4.1 bank，query-level disjoint，doc reuse allowed，target 24 clean/attempt cap 40；冻结=D 全配置、Hy4.1 分解与翻译 prompt、k=2、A2、fallback 规则、S1/S2 顺序规则、审计 rubric；arms=D baseline、A2 primary、可选 A3 secondary；终点=all@5 primary，all@10/unit recall secondary，candidate@50 guardrail，逐条 paired；分析=ITT 全分母+fallback 报告+k=2 per-protocol 敏感性，不做亚组挑优；停止=一轮锁定运行、不得补样/调参；报告=所有指标、审计失败和文档重叠；结论标签=exploratory only，禁止确认性措辞。
