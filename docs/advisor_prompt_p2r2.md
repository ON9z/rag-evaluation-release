你是 RAG 评测实验审稿人。上一轮你建议 P2R 24-pair pilot（同 topic/full abstract/prompt v3）通过 Gate 才扩展 560。现按 Gate 实测：
- 24 candidate pairs -> validator valid 23/24 (invalid 1/24=4.2%, PP22 quote_not_in_any_chunk)，natural 23/23、one_question 23/23（DeepSeek same-family screening）。
- DeepSeek same-family semantic screening：both_required true 21/23、false 2/23（PP18: text1仅背景/理由来自text2；PP24: TANQ仅背景，NLT方案 text2 可单答）；leakage true 1/23（PP18 问题首句近乎完整翻译 quote1）。
- Hy4.1 flash 异家族独立审计只完成 4/23（WorkBuddy 超时/服务慢，partial：PP16/17/04 true；PP18 both_required=false 与 DeepSeek 一致；PP18 leakage 判 false 与 DeepSeek 分歧）；其余 19 未完成，不作通过。
- 按你的 Gate：usable 23/24 通过、invalid≤2 通过、natural≥22 通过、both_required≥22 失败（21/23）、leakage=0 失败（1/23）=> **Pilot Stop**；未扩 560、未跑主实验、不再复用/补样。

你的看法后拟做 P2R-2（新 seed/新 prompt hash 的新 24-pair pilot，不 pool 旧 pilot）：
1) **配对关联预筛**：在同 query-batch topic 内，先用每篇 abstract 的 BGE embedding 相似度 / 共享实体或短语 / 或“先各生成 1 个简单 QA，再判断是否有可核验连接；无连接丢弃”筛出 topically related 且有实质连接的 pairs；只在预筛后候选池采样 24，并预注册预筛规则与候选池容量。若候选池不足，是否换 330→更多 docs 或降同 topic 约束？不能为了配对而牺牲可复现抽样。
2) **Prompt v4**：在 v3 基础上显式：单一自然问句；两篇必须都提供不可替代事实，若一篇仅背景/动机/理由则 usable=false；**禁止翻译、改写或近义复述 quote1/quote2（尤其首句/连续片段）**；quote1/quote2 逐字20-120；问题不得含 quote 连续片段；只输出 JSON；对“比较/差异”类机械并列题也要求 both_required。
3) **Validator/语义 Gate**：确定性检查 + 独立异家族语义审计；如何解决 Hy4.1 超时（小批/逐条重试/换独立 judge 是否允许？若独立审计不完整是否只能 Pilot Stop？）。是否要求所有 24 都由独立异家族完成，还是允许 same-family screening + 独立抽审？请给硬规则。
4) **Gate/停止线**是否仍用 24 候选、usable≥22、invalid≤2、natural≥22、both_required≥22、leakage=0？还是对“机械并列/only one doc needed”加更严格语义标准？
5) 有没有更稳的创新替代（例如 pair-level relation filter + author 后再独立 Compare 过滤单文档可答，仿 MDA-QA）？请指出主次和最小下一步，以及不能说的话。

请短答、给可执行预注册条款和停止线。