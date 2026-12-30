# P2R-8 same-bank 关系保留分解机制探针（2026-12-26）→ 检索前审计 Stop（v2 过度保留关系导致 11/24 fidelity fail）

> 预注册 `p2r8_prereg.md`；顾问 `advisor_reply_p2r8.md`。**探索性机制探针，非验证；未运行 v2 检索（按 prereg 审计 Stop）；P2R-7 v1 结果不变。**

## 1. 目标与 v2 prompt
- 针对 P2R-7 中 HP07/HP17 的“结合/互补关系被改写成各自独立问题”做最小 prompt v2：先输出 `relation_type/axis`，并要求两子查询均保留比较/互补/结合关系与共同轴；同样只传 pid+query，无 gold/docs；Hy4.1 WorkBuddy 2×12。
- 预注册条件面板：prompt {v1,v2} × order × merge {3/2 quota, symmetric RRF}；主关注 v2+RRF；但先做全部 24 条 decomp/translation/leakage 审计，任一 ≥3/24 fidelity fail 或 relation omission 即机制探针 Stop。

## 2. 审计结果（检索前；全部 24）
- v2 decomp：24/24 parsed，恰 2 子查询；确定性 probes 0 issues（但关系保留规则产生语义问题，见下）。
- **DeepSeek decomp fidelity audit：bad 11/24**（HP17, HP18, HP19, HP20, HP21, HP23, HP25, HP26, HP28, HP31, HP32）；`faithful_split=false` / `relation_preserved=false` 或 `complementary_cover=false`：
  - 例 HP18：“MMOA-RAG…训练机制有何不同？” / “Finetune-RAG…训练机制有何不同？”——两子查询各留“有何不同”但**缺另一侧比较对象**；
  - HP20：“查询级扰动实验…如何互补？” / “不同 LLM 能力条件下检索贡献的分析…如何互补？”——各留“如何互补”但**缺互补对象**；
  - HP21：两个子查询各自保留“共同揭示”，却把跨源综合写成各自综合；
  - HP17：两子查询互为反向、语义近重复，未分侧抽取贡献。
  - 根因：v2 同时要求“两侧拆分 + 每子查询保留比较/互补关系”，模型把关系词保留在单侧子查询中但没有保持可组合/对照对象；v1 prompt 原 2/24 fail（HP07/HP17）→ v2 反而增至 11/24，属于**过度修正**。
- Decomp leakage audit（含 gold）：**0/24**。
- v2 子查询翻译 Hy4.1 审计：**bad 2/48**（HP09-S1、HP26-S1）；<3/48 阈值，但 fidelity 已触发 Stop。
- 阈值/停止：fidelity bad 11/24 ≥3/24 且 relation_preserved false 存在 → 按 `p2r8_prereg.md` **在检索前 Stop**；因此**未运行 v2+RRF/quota 检索**，未计算 P2R-8 检索指标，不改 P2R-7 primary/结果，不再在本 bank 调 prompt/merge。

## 3. 结论与下一步
- P2R-8 **机制探针 Stop（audit failure）**：v2 不能修复 HP07/HP17，反而扩大 fidelity 失败；P2R-7 的 A2 +1/24 描述性结果与 v1 2/24 失败仍为当前记录；不能称 v2/RRF 有效，不建新 held-out、不推进 decomposition 推广。
- 按顾问停止线：**停止 decomposition 线**；下一步回到扩 corpus / 构建更大 fresh query bank（或新建 v2.1 prompt 的新预注册在新 bank 验证，不在本 24 调参）；confirmatory 仍需扩 corpus/power；`confirmatory_supported=0`；P2R-2 Stop 不翻案。
- 不能说的话：P2R-8 验证/证实 v2/RRF；v2 修复关系遗漏；可继续在同 bank 调参；P2R-7 提升显著/确认；可外推 560；审计是独立/人工。

## 4. 文件
`p2r8_prereg.md`, `advisor_prompt_p2r8.md`, `advisor_reply_p2r8.md`, `p2r8_decomp_prompts/`, `p2r8_decomp_reply_1..2.md`, `p2r8_decomp.json`, `p2r8_translation_prompt_subq.md`, `p2r8_translation_reply_subq.md`, `p2r8_subq_en.json`, `p2r8_audit_prompts/`, `p2r8_audit_reply_*`, `p2r8_audit_results.json`, `p2r8_report.md`, `p2r8_manifest.json`。
