你是 RAG 实验审稿人。用户明确指示（必须转达并据此重设计）：**目前人工评测就是差，比不过 LLM 的；不要再把 human calibration/gate D 当唯一前置；要么在 prompt 里加上“以人的视角”**。请严肃回应，不要客套。

现状：
- v3.1 定义与依赖已冻结 `frozen_no_confirmatory`；answer/no-retrieval 16 queries×4 arms 有 3 judge（DeepSeek 同 generator family、MiniMax-M4、Hy4.1 flash（用户指定 WorkBuddy 模型））一致（correctness QWK .976–.990；oracle 2.56–2.69、retrieved 2.0–2.19、N1 parametric .25、N2 0）；但全是 LLM-only、共享 rubric、无 human κ，一直被顾问卡在 human/gate D。
- 用户认为人工评分者质量/一致性比不过 LLM，要求把 human perspective 放进 prompt（现有 v2 rubric 已有“人类评分约定”段落，但是否足够需审）。
- 文献（第十七/十八次检索）：意见不一：医学 OSCE 研究报告 faculty 内部 ICC .74–.97 但 human-LLM ICC 仅 .01–.24；另一些研究显示「critical expert-style」prompt 可把偏差方向翻转（rubric-only 高估 25.7 分，critical 低估 8.5）；所以“以人的视角”prompt 设计会强烈改变分数方向，需明确 rubric、防 verbosity/self-preference/position bias。

请回答：
1) 在“人工比不过 LLM/不可靠”的现实约束下，应如何修改 gate D：是否接受 **独立-family LLM panel + human-perspective rubric + blinded JID + 报告 disagreement/离散度/敏感性** 作为当前最高可用评估？能写什么强度、不能写什么？还是仍有不可替代的人类锚点必须保留（若保留，仅在什么最小条件下）？
2) 给“以人的视角”的具体 prompt 增补条款（最小可执行、可审计、防偏）：例如专家 persona/事实清单/只看必需事实/不看长度与语气/模糊保守/禁止自偏好/分项理由；哪些语句会导致 bias 方向翻转必须避免？是否需要给 1-2 个人工锚点示例或显式 rubric 校准？
3) 下一步最高信息量实验是什么（在无需 human 的现实下）：A) 用3 judge+human-perspective rubric 对全部 multi39 做 answer-level evaluation（需要扩展生成/评测到39题）？B) 继续 retrieval score-merge/新方法在独立 item 新集（同 author 不确认）？C) 停下不再扩 LLM judge，冻结当前诊断？请给优先级、停止条件、能写/不能写。
请简短严格、逐条给出我必须修改的 prompt 文本方向与 gate 定义。
