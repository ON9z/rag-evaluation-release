# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。用户明确指示（必须转达并据此重设计）：**目前人工评测就是差，比不过 LLM 的；不要再把 human calibration/gate D 当唯一前置；要么在 prompt 里加上“以人的视角”**。请严肃回应，不要客套。
> 
> 现状：
> - v3.1 定义与依赖已冻结 `frozen_no_confirmatory`；answer/no-retrieval 16 queries×4 arms 有 3 judge（DeepSeek 同 generator family、MiniMax-M4、Hy4.1 flash（用户指定 WorkBuddy 模型））一致（correctness QWK .976–.990；oracle 2.56–2.69、retrieved 2.0–2.19、N1 parametric .25、N2 0）；但全是 LLM-only、共享 rubric、无 human κ，一直被顾问卡在 human/gate D。
> - 用户认为人工评分者质量/一致性比不过 LLM，要求把 human perspective 放进 prompt（现有 v2 rubric 已有“人类评分约定”段落，但是否足够需审）。
> - 文献（第十七/十八次检索）：意见不一：医学 OSCE 研究报告 faculty 内部 ICC .74–.97 但 human-LLM ICC 仅 .01–.24；另一些研究显示「critical expert-style」prompt 可把偏差方向翻转（rubric-only 高估 25.7 分，critical 低估 8.5）；所以“以人的视角”prompt 设计会强烈改变分数方向，需明确 rubric、防 verbosity/self-preference/position bias。
> 
> 请回答：
> 1) 在“人工比不过 LLM/不可靠”的现实约束下，应如何修改 gate D：是否接受 **独立-family LLM panel + human-perspective rubric + blinded JID + 报告 disagreement/离散度/敏感性** 作为当前最高可用评估？能写什么强度、不能写什么？还是仍有不可替代的人类锚点必须保留（若保留，仅在什么最小条件下）？
> 2) 给“以人的视角”的具体 prompt 增补条款（最小可执行、可审计、防偏）：例如专家 persona/事实清单/只看必需事实/不看长度与语气/模糊保守/禁止自偏好/分项理由；哪些语句会导致 bias 方向翻转必须避免？是否需要给 1-2 个人工锚点示例或显式 rubric 校准？
> 3) 下一步最高信息量实验是什么（在无需 human 的现实下）：A) 用3 judge+human-perspective rubric 对全部 multi39 做 answer-level evaluation（需要扩展生成/评测到39题）？B) 继续 retrieval score-merge/新方法在独立 item 新集（同 author 不确认）？C) 停下不再扩 LLM judge，冻结当前诊断？请给优先级、停止条件、能写/不能写。
> 请简短严格、逐条给出我必须修改的 prompt 文本方向与 gate 定义。

---

## 顾问答复

已转达并据此重设计。先定两条，不客套：

1. **human calibration 不再作为 Gate D 的唯一前置**；人工评分不可靠作为现实约束处理，不粉饰。  
2. **“以人的视角”不是一句 persona，而是可审计的 rubric 干预**。文献已显示 critical/expert 与 rubric-only 会翻转偏差方向，因此该 prompt 必须预注册、版本化，并与旧 prompt 做 paired sensitivity；不能事后挑方向。

---

## 1) Gate D 怎么改：接受“独立-family LLM panel + human-perspective rubric + 盲化 JID + disagreement/敏感性”作为当前最高可用评估吗？

**接受，但只能作为“当前最高可用、非确证性、条件性评估”，不能写成 human-calibrated / human-equivalent / gold / confirmatory。** 且必须满足以下条件，否则降级为 limited/indeterminate。

### 修订后的 Gate D（建议直接写入协议）

- **D0 冻结与修订**：保留 v3.1 `frozen_no_confirmatory`，另立 v3.2 Gate D 修订；prompt、rubric、事实清单、聚合规则、哈希预注册；旧/新 prompt 在同一批 item 上 paired 报告，不覆盖旧结果。
- **D1 panel 独立性**：primary panel 至少 **3 个独立模型家族**，且**排除与 generator 同家族 judge**。当前 DeepSeek judge 对 DeepSeek 生成答案不是独立家族，只能做 secondary/sensitivity；若最终只有 2 个独立家族，状态写 **limited two-family panel**，不能写 full Gate D pass。
- **D2 盲化与顺序**：JID 盲化——judge 不知 arm/generator/假设/其他 judge 分数；答案顺序随机并平衡；不向 judge 提供 generator rationale、检索日志或模型名。
- **D3 rubric 操作化**：必须包含“人的视角”操作条款、分项分数锚点、事实清单、uncertain/abstain 规则、证据引用、防长度/语气/自偏好条款；聚合规则预注册。
- **D4 一致性与敏感性**：报告 pairwise QWK/ICC/κ、分数分布、item-level disagreement、leave-one-judge-out、旧 vs human-perspective rubric、顺序敏感性。预注册阈值建议：primary QWK≥0.80 且 LOTO 不翻转主 arm ranking；否则 **indeterminate**。高一致只是 reliability，不是 validity。
- **D5 人类锚点**：不是当前诊断的唯一 gate；有则作为外部 audit/bound 报告，不覆盖 LLM panel；无则写明“无人类构念效度锚点”。
- **D6 claim ceiling**：Gate D 通过只允许写“LLM-panel-mediated conditional diagnostic evidence”，不允许写人类对齐、部署有效、确证性结论。

### 能写 / 不能写

**可写：**“在无可靠人工评分约束下，本结果为预注册的独立家族 LLM panel 在操作化 human-perspective rubric 下的条件性诊断证据；跨 judge/rubric/顺序敏感性稳定（或列出不稳定）。”  
**不可写：**“human-calibrated”“human-equivalent”“gold standard”“confirmatory”“Gate D 已证明人类有效性”“可推广到真实用户/高风险部署”。共享 rubric 的共同方法偏差仍在，独立家族只降低部分相关性，不消除。

### 人类锚点是否必须保留

**对内部诊断/方法比较：不必作为唯一前置。**  
**对“人类效用/人类偏好/高风险部署/构念效度”主张：必须保留最小人类锚点。** 最小条件：至少 2 名独立 human raters，对分层随机子集（覆盖边界/歧义 item，建议 10–20% 或每分数层至少若干）盲评；预注册 rubric；不一致有 adjudication；报告 human-human 与 human-LLM ICC/QWK/κ、分歧和方向；仅作外部 audit/bound，不作唯一否决 gate。若 human-human 本身不可靠，报告并不得用其覆盖 LLM panel。

---

## 2) “以人的视角” prompt 增补条款

必须把“人的视角”写成**合格非专家用户的信息需求与可接受错误标准，由事实清单和 rubric 定义**，不是“宽容/印象评分”。最小可执行条款：

```text
你是受训的人类评估者，只执行下列 rubric；不得推断模型、系统或作者身份。
“人的视角”指合格非专家用户的信息需求与可接受错误标准，由给定事实清单和 rubric 明确定义；不是宽容，不是常识印象，不是专家额外知识。
先提取答案中可核验的事实主张，逐条对照给定事实清单/证据，标注 supported / unsupported / uncertain / not addressed。
只按 rubric 分项打分；不得以长度、格式、语气、自信度、术语密度、引用数量、模型来源作为加分或减分依据；不得偏好与你风格相似的答案。
每个分数必须给出答案片段 + 证据 + 一句理由；证据不足或事实清单未覆盖时标 uncertain，按预注册的中间/弃权规则处理，不得脑补。
每次只评一个答案，不看其他候选；忽略答案顺序与标签；不得猜测其他 judge 的分数。
```

### 必须避免的语句（会导致偏差方向翻转）

不要写无锚点的全局严重度词：  
“像人类一样宽容”“大致正确即可”“有用就行”“不要吹毛求疵”“从用户角度觉得合理”“专家会认为”“常识上成立”“整体印象”“给部分分”“宁可严格/宁可宽松”“critical expert-style”“模型也会犯错”“只要不误导”。  
这些会把 prompt 变成 severity intervention；文献已显示 rubric-only 与 critical prompt 可反向翻转。要用**分数档锚点+事实清单**替代全局形容词。

### 是否需要 1–2 个人工锚点示例

**显式 rubric 分数锚点是强制项，优先于 human anchor examples。** 1–2 个人工示例不足以校准 ordinal scale；若使用，必须是双人裁定共识、盲化、覆盖边界/反例，不能只给高低分各一，也不能把原始人类分数当 gold。否则只作为 directional calibration，并单独报告敏感性。

---

## 3) 下一步最高信息量实验与优先级

**P0（先做，不扩题）：** 在现有 16 queries×4 arms 上做 Gate D v3.2 审计：旧 rubric vs human-perspective rubric paired；排除同家族 judge 的 primary panel（DeepSeek 仅 sensitivity）；盲化/随机顺序；报告 QWK、离散度、LOTO、rank flip。**P0 不通过就不扩。**

**P1：选 B。** 在独立 item 新集上预注册测试 retrieval score-merge/新方法；这是最高信息量，因为它检验方法泛化，而不是继续给同一构造加 LLM 标签。可写：“在新 item 集、LLM-panel 条件下方法有/无预注册增益”；不能写确证性或人类效用。“同 author 不确认”必须明确写为独立性限制。

**P2：A 次之。** 只有 P0 稳定且 B 有信号，或 coverage 是主要瓶颈时，才把 answer-level 扩到全部 multi39。A 的边际信息低于 B，因为仍是同一 LLM rubric 构造，容易增加相关标签而非构念效度。可写 coverage/heterogeneity；不能写 human-validated。

**C 的停止条件：** 若 P0 出现 QWK<0.80、LOTO/rubric/顺序翻转主 ranking，或无法补齐独立家族 panel，或 B 在独立 item 集无预注册增益/仅单 judge 单 rubric 有增益，则停止扩 A，冻结当前诊断为“LLM-panel-only, non-confirmatory”，只报告现有 16 题诊断与限制。
