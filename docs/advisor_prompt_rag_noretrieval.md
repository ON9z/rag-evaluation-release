你是 RAG 实验审稿人。请审查一个针对 v3.1 缺失「no-retrieval 消融」的小规模诊断设计，严格但简短。

背景：现有 answer pilot（`answer_pilot_report.md`/`answer_pilot_q_report.md`）有 16 条 multi queries（M01–M08, Q01–Q08）仅两臂：oracle required chunks 与 BGE retrieved top5（生成器 DeepSeek deepseek-v4-flash，`answer_prompt_oracle/retrieved`；已有 LLM judge v2 结果但不含 no-retrieval）。v3.1 §9 指出 RAG 操作定义要求同生成器下 no-retrieval 与 oracle-retrieval 消融才能谈「检索敏感/检索增益」；文献 Auditing RAG Necessity (EMNLP 2026) 报告无文档时 78% flagged queries 仍 correct，RAG Utilization Study (Zenodo) 显示无检索参数知识可高但加 context 可能破坏；因此必须测无检索基线。

拟议诊断（不改已有 arms；全部新结果标 exploratory / LLM-only diagnostic）：
- 新臂 N1 `no_retrieval_parametric`：同 16 条 query，不给任何 contexts；prompt 允许模型用自身知识回答，不确定可 abstain；要求 same JSON schema（id, answer <=120字, cited_chunk_ids 必须空数组, abstain bool）。生成器 DeepSeek deepseek-v4-flash（与旧 arms 同 provider/model）。
- 新臂 N2 `no_retrieval_strict_empty`（sanity）：沿用旧 RAG generator prompt 文字但 contexts=[]，按规则应 abstain；检验 instruction-following 与 N1 差异。
- 评估：机械：abstain rate、invalid citations、answer 长度、非空率；LLM judge：用修订版 `answer_eval_rubric.md` §6 v2 rubric 对 16 条 × 4 臂（oracle/retrieved/N1/N2）盲化随机顺序评 correctness(0-3)、faithfulness(0-2)、citation(0-2)、context_sufficiency、abstain_appropriate；judge 用 DeepSeek deepseek-v4-flash API（与生成器同 family → 标 self-family LLM-only diagnostic；无 human κ；可能再补一个独立 family LLM judge 若可用）。已有 oracle/retrieved 旧 judge 分数仅作参考，主表重新统一盲评以同 rubric/同 judge 可比。
- 关注：no-retrieval correctness vs oracle/retrieved（配对配对差；n=16；descriptive mean + paired bootstrap CI；按 query 配对，doc reuse 报告）；若 N1 已高（接近 oracle），说明 parametric recall 泄漏/生成不依赖证据；若 N1 低而 oracle 高，支持 evidence sensitivity；若 retrieved<N1，提示 context distraction 风险；N2 若未全 abstain 则是 instruction-following 诊断。
- 不做：不把 n=16 报显著/确认/answer accuracy；不改旧结果；不添加新 query；不外推 human。

请回答：
1) N1 prompt 这样写是否合适？是否必须同 prompt 仅 context 空才公平，还是双变体 N1/N2 都要？如何避免 prompt 泄漏 gold/答案？cited_chunk_ids 空数组规则会不会让 judge 误判 citation？是否应从 citation 评分剔除 N1/N2？
2) judge blind 设计：M/Q 16条×4臂=64条如何分配 batch/随机、需不需要给 judge contexts（N1 无 contexts）？同 generator judge self-family 风险如何标注；n=16 doc clustering/配对差该报什么、不能说什么？
3) 最小可执行修正/停止条件；若 N1 高或 N2 全 abstain 如何解释；是否值得做？
请短而严格。
