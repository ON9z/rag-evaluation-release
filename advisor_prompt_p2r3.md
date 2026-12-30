你是 RAG 评测实验审稿人。P2R-2 新 24-pair pilot 按你 Gate 实测：
- 24 candidates -> author prompt v4：unusable 3/24（PP02/PP06/PP17，作者判断关联过弱/无法双文承重）；deterministic invalid 3/24：PP07/PP23 因 quote 原文长 118/114 > chunk=500/overlap=100（跨 chunk，无任一 chunk 含全 quote）→quote_not_in_any_chunk；PP20 LCS=16 恰为方法名 ThinkWhenYouNeed（raw LCS≤15 误伤）；valid 18/24；即使修掉3伪影，usable=21<22（3弃题仍拦门）。
- 独立 Hy4.1 flash（18/18 complete，标签核验）：natural 18/18、one_question 18/18、mechanical 0/18、both_required 17/18、leakage 0/18；PP03 hard veto（text1_only_can_answer=true, text2 background, both_required=false）。同家族 DeepSeek triage：both_required 17/18（PP03 一致）；leakage 3/18（PP08/PP22 判“主题短语 compression”、PP21 判 translation；Hy4.1 均判 false）。Gate Stop：usable<22、invalid>2、PP03 veto、leakage 分歧未第三裁决。
- 顾问你此前：Compare single-doc sufficiency veto 为主；relation prefilter 辅助；任何 valid both_required false/leakage true 硬 fail；新 pilot 需新 seed/新 prereg；同家族 screening 只 triage。
- MDA-QA 文献（EMNLP 2025）实际流程：8573 生成→LLM single-doc Answer+Compare 过滤→6804 保留（79.3%），并只保留“多文档答案严格优于单文档答案”。这提示 compare filtering 可作为管线组成，但你的 pilot Gate 要求 raw 24 中 ≥22 usable 且任一 both_required false 即 fail。

拟 P2R-3（新 prereg/新 seed，不 pool P2R-2）：
1) 复用 P2R-2 relation-yes 137 中**未用于旧 pilot 的 113 对**（pair 不重叠，文档可复用披露；同 relation judge prompt）作为新候选池；对其加 **authorability prefilter**（DeepSeek 同 author family；只判“该 pair 能否形成单一自然且双文承重问题，拒框架+组件/宽泛同主题/benchmark+method无直接比较”；yes 才入池；需 authorable & doc-disjoint≥24；不补样）。
2) 修定义（新 prereg，非事后改 P2R-2）：quote raw≤100 或 N≤80 保证落单 chunk；LCS 先遮蔽题名/方法名专名（**PP20 应为 pass**）或改 token-run；保留 chunk 定位校验。
3) Prompt v4.1：在 v4 上明确 quote 20–80 N / raw≤100，强化“两篇各自具体机制/结果共同承重，若核心答案可由单篇构成另一篇仅背景则 usable=false”；其余单问/反泄漏/7键 schema 不变。
4) 语义 gate：Hy4.1 独立全审（题目+Compare 字段）；DeepSeek 同家族 triage 仅诊断不 veto；**leakage 操作化定义**：仅在问句泄漏 quote 的结论/结果/关键谓词（逐字/翻译/改写/压缩）、结果数字或答案结论时 true；仅点出主题/对象名/比较维度（如“A与B在X上有何不同”）不算 leakage；给正反例。若想消除 DS 对 PP08/PP22 的“主题压缩”分歧，这是否合理？还是要更严把主题短语也判 leak？
5) Gate 是否仍用 usable≥22/24、invalid≤2、natural≥22、one_question≥22、both_required≥22、leakage=0、独立审计100%、**任一 both_required false/单文足够/mechanical/leakage 硬 veto**？还是应把 Compare 过滤作为管线（生成>24候选，过滤后≥22 clean）？若改，如何避免“事后筛选/无补样”的指责？
问短答：P2R-3 方案是否成立？authorability prefilter 是否足够/需要更强？leakage 操作化与 Gate 应怎么定？最小下一步与停止线；不能说的话。