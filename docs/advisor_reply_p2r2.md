# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 评测实验审稿人。上一轮你建议 P2R 24-pair pilot（同 topic/full abstract/prompt v3）通过 Gate 才扩展 560。现按 Gate 实测：
> - 24 candidate pairs -> validator valid 23/24 (invalid 1/24=4.2%, PP22 quote_not_in_any_chunk)，natural 23/23、one_question 23/23（DeepSeek same-family screening）。
> - DeepSeek same-family semantic screening：both_required true 21/23、false 2/23（PP18: text1仅背景/理由来自text2；PP24: TANQ仅背景，NLT方案 text2 可单答）；leakage true 1/23（PP18 问题首句近乎完整翻译 quote1）。
> - Hy4.1 flash 异家族独立审计只完成 4/23（WorkBuddy 超时/服务慢，partial：PP16/17/04 true；PP18 both_required=false 与 DeepSeek 一致；PP18 leakage 判 false 与 DeepSeek 分歧）；其余 19 未完成，不作通过。
> - 按你的 Gate：usable 23/24 通过、invalid≤2 通过、natural≥22 通过、both_required≥22 失败（21/23）、leakage=0 失败（1/23）=> **Pilot Stop**；未扩 560、未跑主实验、不再复用/补样。
> 
> 你的看法后拟做 P2R-2（新 seed/新 prompt hash 的新 24-pair pilot，不 pool 旧 pilot）：
> 1) **配对关联预筛**：在同 query-batch topic 内，先用每篇 abstract 的 BGE embedding 相似度 / 共享实体或短语 / 或“先各生成 1 个简单 QA，再判断是否有可核验连接；无连接丢弃”筛出 topically related 且有实质连接的 pairs；只在预筛后候选池采样 24，并预注册预筛规则与候选池容量。若候选池不足，是否换 330→更多 docs 或降同 topic 约束？不能为了配对而牺牲可复现抽样。
> 2) **Prompt v4**：在 v3 基础上显式：单一自然问句；两篇必须都提供不可替代事实，若一篇仅背景/动机/理由则 usable=false；**禁止翻译、改写或近义复述 quote1/quote2（尤其首句/连续片段）**；quote1/quote2 逐字20-120；问题不得含 quote 连续片段；只输出 JSON；对“比较/差异”类机械并列题也要求 both_required。
> 3) **Validator/语义 Gate**：确定性检查 + 独立异家族语义审计；如何解决 Hy4.1 超时（小批/逐条重试/换独立 judge 是否允许？若独立审计不完整是否只能 Pilot Stop？）。是否要求所有 24 都由独立异家族完成，还是允许 same-family screening + 独立抽审？请给硬规则。
> 4) **Gate/停止线**是否仍用 24 候选、usable≥22、invalid≤2、natural≥22、both_required≥22、leakage=0？还是对“机械并列/only one doc needed”加更严格语义标准？
> 5) 有没有更稳的创新替代（例如 pair-level relation filter + author 后再独立 Compare 过滤单文档可答，仿 MDA-QA）？请指出主次和最小下一步，以及不能说的话。
> 
> 请短答、给可执行预注册条款和停止线。

---

## 顾问答复

同意上一轮结论：**Pilot Stop 正确**；旧 24 不 pool、不补样、不扩 560。P2R-2 只能作为**新 seed/新 prompt hash 的新 24-pair pilot 条件接受**，不是 560 的补救。主次上：**独立 Compare 的 single-doc sufficiency veto 是主**；pair-level relation prefilter 只是提高候选池命中率，不能替代 both_required 审计。

**可执行预注册条款**
1. **冻结与抽样**：冻结 corpus、同 query-batch topic 定义、BGE 模型/版本、relation judge prompt/hash、采样 seed、Prompt v4 hash、validator 代码。候选池冻结后，24 对用 simple random without replacement 抽；不得人工补对。
2. **配对预筛**：只允许同 query-batch topic。候选对取“同 topic 内 BGE top-k（k 预注册，如 10）”与“共享标准化实体/短语≥1”的并集，再过 relation judge：“两 abstract 是否有可核验的实质连接”；yes 才入池。BGE 单独不够。**候选池容量≥96（4×24）**；不足时只允许按预注册规则确定性扩 corpus，或 abort；**不得降同 topic 约束、不得手工补样**。
3. **Prompt v4**：显式加入——单一自然问句；两篇均须提供不可替代事实；一篇仅背景/动机/理由或单篇可答则 `usable=false`；禁止翻译/改写/近义复述 quote1/quote2，尤其首句/连续片段；quote1/quote2 必须逐字来自各自 abstract/chunk，长度 20–120；问题不得含 quote 连续片段（预注册 LCS/ n-gram 阈值，如非空白≥8 字符或≥5 token）；比较/差异类机械并列题也须 both_required；只输出 JSON。
4. **Validator/审计**：确定性检查 + **24/24 独立异家族语义审计**。same-family screening 只能 triage，不能替代任何一对。审计至少含：both_required、leakage、one_question/natural、Compare 单文档充分性（text1-only? text2-only?）。保守规则：leakage 任一 judge 判 true 即 fail；both_required 仅当所有已完成独立 judge 判 true 且 Compare 判两篇单独均不足才计 true；分歧/uncertain 视为 fail，除非预注册第三独立裁决者能解决；未解决即 fail。超时：小批 1–4、逐条重试≤2–3、缓存续跑；换 fallback judge 只允许在审计前预注册、且非生成器同家族、同 rubric，禁止看结果后换 judge。**任一对缺独立审计，Gate 不得通过，Pilot Stop/不扩。**
5. **Gate/停止线**：保留 24 候选；保留 `usable≥22、invalid≤2、natural≥22、both_required≥22、leakage=0`；加 `one_question≥22` 与 `独立审计完成=24/24`。另加硬 veto：任一作者标 both_required=true 的 pair 被独立 Compare 判单篇可答或机械并列，即 fail，不能用总量≥22 救；任一 leakage 即 fail；任一未解决分歧即 fail。失败后不跑 560、不 pool 旧 pilot、不补样。
6. **创新替代**：可做“relation filter → author Prompt v4 → 独立 Compare 过滤单文档可答”，仿 MDA-QA 的 single-doc sufficiency 过滤；但 **Compare 是主，embedding/短语预筛是辅**。最小下一步就是冻结上述规则跑 P2R-2 的 24 对；通过后再谈 560。

**不能说的话**：不能说 P2R-2 已解决 both_required/leakage；不能把 4/23 partial audit 当通过或整体结论；不能把 same-family screening 当独立审计；不能按有利解释处理 PP18 分歧；不能因 relation prefilter=yes 就宣称 both_required；不能因无连续 n-gram 重叠就宣称无 leakage；不能事后降 topic、换 judge、调阈值或合并旧 pilot 宣称通过；Gate 未过前不能说 560/主实验 ready。
