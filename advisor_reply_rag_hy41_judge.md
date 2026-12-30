# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。简短审查：在已有 no-retrieval 诊断（16 queries×4 arms=64 items；DeepSeek generator/judge 与 MiniMax-M4 independent judge 已评：correctness QWK=.986、exact 61/64、within1 64/64；oracle 2.56/2.69、retrieved 2.13/2.19、N1 parametric .25/.25、N2 strict 0/0）基础上，用户指定 WorkBuddy 模型用 **Hy4.1 flash**。拟用 WorkBuddy UI Hy4.1 flash 作为第三个 independent-family LLM judge，对同一 `answer_judge_nr_prompt_1..8.md`（64 条盲化 JID、同 v2 rubric、空 contexts N/A）重评；再算三 judge 均值/一致性/QWK 与 no-retrieval 结论是否保持；全程 LLM-only、无 human κ、n=16、不报显著/accuracy/确认。
> 请回答：1) 这是否值得做、最小改进（是否需 swap 顺序/重复采样/仲裁）？2) 三 judge 面板能写到什么强度，不能写什么（共享 rubric/common-mode、self-family、position bias）？3) 若第三 judge 与另外两个不一致，如何处理；停止条件。4) 下一步是否应优先做人工校准，而不是继续加 LLM judge。请简短严格。

---

## 顾问答复

1) **是否值得做**：边际价值低，非必须。现有两判已 QWK=.986、within1=64/64，第三 judge 主要增加“换模型是否翻盘”的描述性稳健性。仅当 Hy4.1 flash 确认为独立模型家族、WorkBuddy 能锁定版本/参数、关闭工具与会话记忆、可导出原始输出时，才作为预注册敏感性分析做一次。  
**最小改进**：固定模型版本与解码；每条独立会话、随机化 64 条呈现顺序并遮蔽 arm/JID；记录原始输出。若 prompt 是单答案绝对评分，无需 swap 答案顺序；若含成对/上下文顺序比较，则需 counterbalance。无需全量重复；可预注册抽 16 条重复 2 次估计 within-judge 稳定性。**不做 LLM 多数投票/仲裁**；仲裁留给人工。

2) **三 judge 面板可写/不可写**：可写“在既定 rubric、空 contexts 与当前 64 条上，加入第三个模型后 no-retrieval 结论在 LLM-judge 替换下描述性保持；报告 pairwise QWK/exact/within1、三判离散度”。不能写“三独立无偏 judge”“human-validated/准确率”“无 position bias”“显著”“确认”“可泛化”。共享 rubric/common-mode 会抬高一致性；DeepSeek generator+judge 有 self-family 污染；WorkBuddy 系统提示/工具可能引入额外 common-mode。QWK 近天花板且仅 3 条不一致，统计信息有限，应报原始分歧表而非只报高 QWK。

3) **第三判不一致**：先查格式、版本、顺序、rubric 误读；不改原判，按预注册报告 item-level 分歧与 arm-level 敏感性。若改变 arm 排序或 no-retrieval 结论，视为 material，交人工盲裁；不要加第四 LLM 追共识。**停止条件**：固定批次与预注册重复次数做完即停；出现无效输出、盲化泄漏、版本漂移、明显顺序效应则停止修复/排除；不得因“未达一致”继续加 judge。

4) **是，优先人工校准**。第三 LLM judge 不解决 construct validity。最小人工方案：全部 discordant 条目 + 随机抽样（≥20%，条件允许全 64）双人盲评、分歧仲裁，报告 human–LLM κ/QWK 与分歧类型；之后再决定是否值得加第三 judge。
