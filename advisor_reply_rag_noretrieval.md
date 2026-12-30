# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请审查一个针对 v3.1 缺失「no-retrieval 消融」的小规模诊断设计，严格但简短。
> 
> 背景：现有 answer pilot（`answer_pilot_report.md`/`answer_pilot_q_report.md`）有 16 条 multi queries（M01–M08, Q01–Q08）仅两臂：oracle required chunks 与 BGE retrieved top5（生成器 DeepSeek deepseek-v4-flash，`answer_prompt_oracle/retrieved`；已有 LLM judge v2 结果但不含 no-retrieval）。v3.1 §9 指出 RAG 操作定义要求同生成器下 no-retrieval 与 oracle-retrieval 消融才能谈「检索敏感/检索增益」；文献 Auditing RAG Necessity (EMNLP 2026) 报告无文档时 78% flagged queries 仍 correct，RAG Utilization Study (Zenodo) 显示无检索参数知识可高但加 context 可能破坏；因此必须测无检索基线。
> 
> 拟议诊断（不改已有 arms；全部新结果标 exploratory / LLM-only diagnostic）：
> - 新臂 N1 `no_retrieval_parametric`：同 16 条 query，不给任何 contexts；prompt 允许模型用自身知识回答，不确定可 abstain；要求 same JSON schema（id, answer <=120字, cited_chunk_ids 必须空数组, abstain bool）。生成器 DeepSeek deepseek-v4-flash（与旧 arms 同 provider/model）。
> - 新臂 N2 `no_retrieval_strict_empty`（sanity）：沿用旧 RAG generator prompt 文字但 contexts=[]，按规则应 abstain；检验 instruction-following 与 N1 差异。
> - 评估：机械：abstain rate、invalid citations、answer 长度、非空率；LLM judge：用修订版 `answer_eval_rubric.md` §6 v2 rubric 对 16 条 × 4 臂（oracle/retrieved/N1/N2）盲化随机顺序评 correctness(0-3)、faithfulness(0-2)、citation(0-2)、context_sufficiency、abstain_appropriate；judge 用 DeepSeek deepseek-v4-flash API（与生成器同 family → 标 self-family LLM-only diagnostic；无 human κ；可能再补一个独立 family LLM judge 若可用）。已有 oracle/retrieved 旧 judge 分数仅作参考，主表重新统一盲评以同 rubric/同 judge 可比。
> - 关注：no-retrieval correctness vs oracle/retrieved（配对配对差；n=16；descriptive mean + paired bootstrap CI；按 query 配对，doc reuse 报告）；若 N1 已高（接近 oracle），说明 parametric recall 泄漏/生成不依赖证据；若 N1 低而 oracle 高，支持 evidence sensitivity；若 retrieved<N1，提示 context distraction 风险；N2 若未全 abstain 则是 instruction-following 诊断。
> - 不做：不把 n=16 报显著/确认/answer accuracy；不改旧结果；不添加新 query；不外推 human。
> 
> 请回答：
> 1) N1 prompt 这样写是否合适？是否必须同 prompt 仅 context 空才公平，还是双变体 N1/N2 都要？如何避免 prompt 泄漏 gold/答案？cited_chunk_ids 空数组规则会不会让 judge 误判 citation？是否应从 citation 评分剔除 N1/N2？
> 2) judge blind 设计：M/Q 16条×4臂=64条如何分配 batch/随机、需不需要给 judge contexts（N1 无 contexts）？同 generator judge self-family 风险如何标注；n=16 doc clustering/配对差该报什么、不能说什么？
> 3) 最小可执行修正/停止条件；若 N1 高或 N2 全 abstain 如何解释；是否值得做？
> 请短而严格。

---

## 顾问答复

1) **N1 prompt 可用，但必须中性化；N1/N2 都要。**  
- N1 是 no-retrieval **parametric baseline**；N2 是“同 RAG prompt、仅 contexts=[]”的严格 instruction-following sanity。只有 N2 是纯 context 消融；N1 与 oracle/retrieved 的 prompt 权限不同（允许 parametric），所以 N1–oracle 差值不能叫纯“检索消融”，只能叫“无上下文 param baseline vs 检索臂”。两者都保留，结论靠三角互证。  
- 固定同 generator、同解码参数、同 JSON schema、同 query 文本。N1 只写：“无上下文；可凭自身知识回答；不确定可 abstain”，不要出现 oracle/retrieved/RAG、gold、required chunk、检索分数、M/Q 组别 ID、旧答案、few-shot 答案。query ID 匿名化。  
- `cited_chunk_ids=[]` 作为 schema 规则可以，但 **judge 必须对 N1/N2 将 citation 与 faithfulness 标为 N/A**，不得因空引用扣分；citation 汇总只纳入 oracle/retrieved，N1/N2 只报机械 invalid citations。否则会误判。N2 若非 abstain 且给引用，机械判 invalid。

2) **Judge 盲化与统计口径。**  
- 64 条匿名化，固定 seed 随机顺序；建议一条一 call；若 batch，≤8 条且同 batch 不放同一 query，臂顺序随机。隐藏 arm 名。retrieval 臂给 contexts+chunk ids；N1/N2 给 “NO CONTEXTS”。judge 需被明确告知无上下文臂 citation/faithfulness=N/A。注意：有无 contexts 本身暴露臂类型，只能做到 arm-label blind，不能完全 blind，报告此限制。  
- 同 family judge 标为 **“self-family LLM-only exploratory”；无 human κ，可能有 self-preference/position bias**。已有旧 judge 分数不混入主表。若可加独立 family judge，全 64 条重跑，报 raw agreement/disagreements；否则不得作确认性结论。  
- n=16：报逐 query 配对差（N1−oracle、N1−retrieved、retrieved−N1）、abstain rate、mean/median、按 query 的 paired bootstrap interval；若文档复用，报复用矩阵并做按 doc cluster 的 bootstrap/sensitivity。**不能报 p 值/显著性/确认/answer accuracy/外推 human/总体检索增益**；只能说描述性方向。

3) **最小修正与停止条件。**  
- 最小可执行：N1+N2 都跑；prompt 去泄漏；固定解码；匿名+固定 seed；rubric 加 N1/N2 citation/faithfulness=N/A；按 query 配对、按 doc cluster 报；独立 judge 可选但强烈建议。  
- 硬停止：prompt 含 gold/ID/臂信息；judge 未盲或对 N1/N2 罚空引用；retrieval 臂缺 contexts 无法评 faithfulness/citation；分析计划报显著/accuracy。软停止：N2 未全 abstain → 记为 instruction-following 失败，不能把 N1/N2 差异当干净检索效应；N1 接近 oracle → 只能说这些 query 的 RAG necessity 弱/可能 parametric recall 或 query 过易，需查泄漏与记忆，不能直接断言“泄漏”或 evidence sensitivity；N1 低而 oracle 高 → 描述性支持 evidence sensitivity，但仍受 prompt 与 n=16 限制；retrieved<N1 → context distraction 风险，需结合 faithfulness/citation。N2 全 abstain 只证明 strict prompt 被遵守，不证明 N1 是检索效应。  
- **值得做**：作为 64 条 exploratory diagnostic 值得，成本低；但只能产出方向性诊断，不能替代确认性 no-retrieval 实验。
