# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2R-6B 新 held-out bank 已达标：24 clean queries（HP02,03,04,06,07,08,09,10,12,13,15,17,18,19,20,21,23,25,26,28,31,32,37,39；46 unique docs，2 个 doc 被复用；来自 40 attempt/70docs；与 final24 docs/pair 0 重叠，但 topic/旧 doc 有复用已披露；非 confirmatory）。
> 现拟 **P2R-7**（新预注册；在触碰 bank 检索前冻结所有选择；Worker9 `worker_p2r6_decomp_audit.md` 已给详细协议）：
> - D baseline：P2R-5 arm D = MiniLM dense（原中文 query，chunks max_seq=256）+ BM25 heading+text（新译英文 full query）→ RRF k60 top50；先做代码复现检查（在 final24 上重建 P2R-5 D 应逐位匹配已存 top5/top50；不匹配 Stop；仅校验不用于 bank）。
> - 匹配预算控制 **D_B100**：同 full query，dense top100+BM25 top100→RRF top100（200 raw candidates = decomp 2×(50+50)）。
> - 新 **comparison-side decomp prompt**（Hy4.1 WorkBuddy，只传 pid+query，无 gold/docs；固定输出 24 条每 query 恰 2 条子查询 S1/S2，按 query 提及顺序；禁止点名摘要未给的名称/解决 generic 指代；严格 JSON；batch 2×12）；子查询翻译用**零 query-specific entity 示例**的新 DeepSeek prompt（48 条一次；与 P2R-5 Think-Bench prompt 不共用）；独立审计：decomp fidelity（无 gold，DeepSeek 非 Hy4.1）、decomp leakage（含 gold 仅审计，DeepSeek）、translation audit（Hy4.1 异于 translator，披露与 generator 共享模型）；确定性 probes（anchors 并集等源 query、0 digits、长度、无新增 Latin、无 quote/answer 8-char 命中）。
> - A2 primary merge（top5 [S1r1,S2r1,S1r2,S2r2,S1r3] 去重，fill D_B50 top5；top10 5/5 alternating fill D_B50 top10；candidate@50 25/25 alternating fill D_B50 top50）；k=2 主分析，技术失败 k=1 fallback=D_B50，ITT；>4/24 fallback Stop；不做 A3；S1/S2 顺序按 mention/audit/hash 规则；order-swap 仅敏感性。
> - 指标 definitions_v3：primary A2 vs D_B50 all_required_units@5;B=50；secondary all@10/unit recall micro-macro/any/doc_represented/candidate_all@50/union@100 diagnostics；报告 D_B100；exact 24 描述性、无 p 值/不外推；任何 confirmed leakage / ≥3/24 decomp audit fail / ≥3/48 translation fail → Stop；bank 冻结前不检索。
> 问短答：1) 方案是否可冻结？2) 审计者使用 DeepSeek（decomp）与 Hy4.1（translation）而非第三家族，是否可接受/需换？3) 是否必须做 A3 secondary？4) 停止线/不能说的话；尤其是不能把 bank 上当 confirmatory 或选 best。

---

## 顾问答复

1) **现稿不宜直接冻结；修正后可冻结。** 必须先钉死两点：①预算对照的主次——若科学问题是“等原始检索预算下的分解收益”，primary 应为 A2 vs **D_B100**；若 primary 仍为 A2 vs D_B50，只能表述为相对原 operational baseline，且不得再拿 D_B100 阳性替代主结论。两者不能看结果后切换。②冻结唯一的主顺序/去重/填充/tie-break 规则；**含 gold 的 leakage audit 只能用于 Stop/审计，绝不能参与 S1/S2 排序或检索**。随后把 prompt、模型版本/温度/seed、batch/parse、hash、分析代码全部冻结；复现不逐位匹配即 Stop。满足后，可在“不碰 bank 检索”前提下冻结。

2) **可作为跨家族操作性审计接受，但不能称第三家族独立审计。** DeepSeek 是 translator 且审 decomp；Hy4.1 是 decomp generator 且审 translation；属交叉审计，非独立。可冻结的表述是“cross-family guardrail + deterministic probes”，不是“leakage-free 证明”。若还来得及，优先至少一项换第三家族（translation audit 或含 gold 的 leakage audit）；否则披露共享关系并降级结论。

3) **A3 不是必须，且按现计划应不做。** A2 primary 足够；order-swap 只作敏感性，不能升级为主分析。事后加 A3 只能算 exploratory/multiplicity 问题，不能用来救 primary 或挑 best。

4) **Stop/禁语：** 复现不匹配、冻结前检索 bank、任何经裁决确认的 leakage、≥3/24 decomp audit fail、≥3/48 translation fail、>4/24 fallback 均 Stop；技术失败按预注册 k=1/D_B50 fallback 且 ITT，不得删 query。Stop 后不得换 prompt/模型/阈值/顺序、重跑挑好结果或改 primary。不能把该 bank/P2R-7 称为 confirmatory；不能写“bank 验证了假设”“可外推”“SOTA/best”；不能报选择性 p 值或把 exact-24 描述性结果推断总体；不能因 D_B100 或 A3 好看就改主结论；也不能把 P2R-6 的 topic/旧 doc 复用说成完全独立复现。
