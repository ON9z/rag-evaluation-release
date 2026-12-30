# P2R 24-pair pilot 报告（2026-12-25；修正版同主题/全文摘要/prompt v3）→ Pilot Stop

> 依据 `advisor_reply_p2r_design.md`（先做24候选 pilot，通过才扩展）；旧 P2 已因 attrition No-Go 封存，不复用/不补样。本轮诊断旧 P2 根因并测试修正 pilot。

## 1. 旧 P2 失败根因诊断（观察性）
- 源 pair 随机跨主题：旧 P2 same query-batch invalid 0/39、valid 21/521；模型 note 反复写“两者没有自然共同问题，只能机械并列”。
- 源 chunk 是 500 字切块，含残片（“nd simple baseline models.”/“licly available...”无主语/句尾），无法出题。
- 预注册缺新 author query 的 natural/both_required 语义审计（只做旧答案泄漏审计）；valid470 可能含机械并列题。
- Prompt 示例 pid `B001` 与源 `AR` pid 不一致（已按 quote 重映射，但暴露 prompt 版本 bug）；未先做 pilot 直接 560。
- 文献（4XRAG EMNLP 2025 findings 等）：跨文档问题必须 topically related，否则人工/机械；避免两个独立问题用 and 连接；multi-doc QA 需综合全部 sources 且不可单文档回答。

## 2. P2R Pilot 设计（按顾问）
- 源：arXiv 330 docs（public metadata CC0）；**同一检索 query-batch 主题内**配对（不同 doc/family，330 families）；使用**完整 abstract 全文**（不是随机 chunk 残片）；24 candidate pairs（seed 20261225，排除旧 P2 pair，distinct docs；`p2r_pilot_pairs24.json`）。
- Prompt v3（`p2r_pilot_prompts/`）：一个单一自然问句（只能一个问号、禁止并/另外/此外/同时/以及/and 机械并列、禁止两个子问拼一起）；必须同时依赖两篇摘要；quote1/quote2 逐字20–120；pid 示例用 batch 首 pid；只输出 JSON。
- Author：DeepSeek API deepseek-v4-flash，3 批（8/8/8），batch3 首轮异常只回 1 条（PP17），对 PP18–24 用更小批次重试补回 6 条（PP22 仍为 quote_not_in_any_chunk）；共 24/24 解析。
- Validator：严格 quote 在源 abstract、N_v3 长度20–120、无标签、query 不含完整 quote、LCS≤30、单问号、quote 必须落单 chunk。修正了 validator 把内容词“摘要”（如“长文档摘要”）误当标签的 bug（PP10 恢复 valid）。
- 结果：**valid 23/24；invalid 1/24=4.2%**（PP22 quote_not_in_any_chunk；相较旧 P2 16.07% attrition 显著改善）。修正后 **natural 23/23、one_question 23/23**（DeepSeek same-family screening）。
- 语义审计（同 23 valid；DeepSeek same-family screening 3批全量 + Hy4.1 flash 异家族独立审计 partial 4/23 因 WorkBuddy 超时仅部分）：
  - DeepSeek screening：both_required **true 21/23、false 2/23**（PP18：text1仅背景/理由来自text2；PP24：TANQ仅背景、NLT方案 text2 可答）；leakage **true 1/23（PP18 首句近乎完整翻译 quote1）**；natural/one_question 23/23。
  - Hy4.1 flash 独立部分（4/4 完成项：PP16/PP17/PP04 true；**PP18 both_required=false**（与 DeepSeek 一致）；PP18 leakage Hy4.1=false 而 DeepSeek=true：judge 分歧，但 both_required 已 fail）；其余 19 未完成（WorkBuddy 超时/服务慢）不作通过。
- **Pilot Gate（顾问标准）**：usable≥22/24（23/24通过）；invalid≤2/24（1/24通过）；natural≥22/24（23/23通过）；both_required≥22/24（**21/23失败**）；leakage=0（**1失败**）；**Pilot Stop**——不扩展 560、不作者/检索主实验、P2R 不是成功/不称 Go。

## 3. 结论与下一步
- 修正有效部分：同主题+full abstract+prompt v3 将 attrition 从旧 P2 16.07% 降到 4.2%，natural/one_question 23/23 通过。
- 未解决：即使同 query-batch，仍存在**主题不够相关/仅一文本必需**（both_required false 2/23≈8.7%）与**quote 泄漏**（1/23，PP18）→ Pilot Stop；不扩大到560、不用旧470/Pilot补样、不改阈值。
- 下一步（若继续）：强化**配对关联筛选**（例：per-paper summary→simple QA→只选有可验证连接/共同的 topic cluster 的 pair；或 pair 预筛后独立 relation auditor）与 prompt 反泄漏（禁止翻译/近义复述 quote 首句）；重新 pilot（新seed/新prompt hash）；停止线仍同顾问标准；不能称本 pilot 证明 invalid≤10%（n=24 CI 宽；且 Gate Stop）。
- 不能说：P2R 成功/通过；valid23干净；Hy4.1 全审通过；both_required/leakage 已解决；P2R 是外部复现/confirmatory；能扩560；旧P2失败是随机噪声。

## 4. 文件
- `p2r_pilot_pairs24.json`、`p2r_pilot_prompts/`、`p2r_pilot_reply_1..3.md`、`p2r_pilot_retry_reply_1..3.md`
- `validate_p2r_pilot.py`、`p2r_pilot_validation.json`
- `p2r_semantic_ds_prompt_1..3.md`、`p2r_semantic_ds_reply_1..3.md`（DeepSeek screening）
- `p2r_pilot_semantic_prompt_1..6.md`、`p2r_pilot_semantic_reply_1.md`（Hy4.1 partial 4/23）
- `advisor_reply_p2r_design.md`
