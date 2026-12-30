# P2R-7 比较型 query 分解诊断报告（P2R-6B held-out bank；2026-12-26）→ 描述性：A2 vs D_B100 +1/24，未称显著/确认

> 预注册 `p2r7_prereg.md`；顾问 `advisor_reply_p2r7.md`；Worker9 `worker_p2r6_decomp_audit.md`；Worker11 `worker_p2r7_audit.md`。**探索性、描述性、非 confirmatory；bank 是 P2R-6B 24 clean held-out feasibility bank；不改 primary/不选 best/不外推 560；`confirmatory_supported=0`。**

## 1. 数据与预注册修复
- 查询：`p2r6b_bank.json`（24 clean；48 units；46 unique docs，2 doc 复用；与 final24 docs/pair 0 重叠；与旧 attempts doc/topic 复用已披露）。Gold 复核 0-based `cid=DB id−1` 48/48 一致；1-based 负控 0/24（符合预期）。
- 按 Worker11 审计修正 prereg：bank 非 0 digits（6/24 含 `HY-MT1.5/m3TQA/2019/CVGR^2/Memory-T1/UniMixer-V2`）→ 数字/identifier token 保真；primary 标签改为 `A2 all_required_units@5` vs `D_B100 all_required_units@5;B=100`；补 0-based/负控、candidate@50 固定序列、长度总字符 4–120、audit 字段 added_entities/order_matches_mention/complementary_cover、交叉 guardrail 披露。
- 复现检查：同代码在 final24 重建 P2R-5 D，`reproduction_mismatch=[]`（24/24 top5/top50 逐位一致）；`D_dup_sanity=True`；fallback_n=0。

## 2. 翻译/分解与检索前审计
- Bank 翻译：零 query-specific entity 示例 prompt（DeepSeek v4 flash，24 条）；独立 Hy4.1 审计 24 条：bad **1/24（HP03）**（低于 ≥3/24 Stop 阈值）；无泄漏。
- 分解：Hy4.1 flash WorkBuddy，2 batches×12；24/24 parsed，恰 2 中文子查询/条；确定性 probes 0 issues（问号/标点/长度/anchors union/数字 token/无新增 Latin/无 arxiv）。
- 子查询翻译：同一零实体示例 prompt（DeepSeek，48 条）；Hy4.1 审计 48 条：bad **0/48**。
- Decomp fidelity audit（DeepSeek，无 gold）：bad **2/24（HP07/HP17：遗漏“结合/互补”比较维度，complementary_cover=false）**；低于 ≥3/24 Stop 阈值；其余 faithful；order_matches_mention 均 true；无 added_entities / added_facts / resolved_generic。
- Decomp leakage audit（DeepSeek，含 gold 仅审计）：**0/24 answer_leak/quote_leak**。
- 阈值内（<3/24 decomp fail、<3/48 trans fail）→ 进入检索；审计为 cross-family guardrail（DeepSeek=translator+decomp auditor；Hy4.1=clean-gate+generator+translation auditor），非第三家族独立/非 human；已披露。

## 3. 检索结果（一次运行；exact 24-query；definitions_v3）
| arm | all_required_units@5 | all@10 | candidate_all@50 | candidate_unit_recall@50 | any_unit@5 | doc_represented@5 |
|---|---:|---:|---:|---:|---:|---:|
| D_B50 (operational, ;B=50) | 11/24 | 18/24 | 23/24 | 97.92% | 22/24 | 18/24 |
| D_B100 (matched budget, ;B=100) | 11/24 | 18/24 | 23/24 | 97.92% | 22/24 | 17/24 |
| A2_decomp (primary arm; E1 corrected) | **12/24** | 20/24 | 24/24 | 100.0% | 22/24 | 21/24 |
| A2_swap_sensitivity (描述性；all@10 Worker12重建) | 14/24 | 20/24 | n/a（原拼接损坏不可复算） | n/a | 22/24 | 21/24 |

- **Primary（预注册）：A2 all@5 12/24 vs D_B100 all@5;B=100 11/24**：paired delta +1；**gained 3 / lost 2 / tie 19**；描述性，不报 p 值/显著性/不外推；不能称分解提升或确认。
- **E1 订正**：原 `eval_p2r7_decomp.py` 的 A2 list 拼接 bug 污染 secondary；经 frozen slot_audit 独立复算（`p2r7_erratum.md`）：A2 all@10 **20/24**（原报17）、candidate_all@50 **24/24**（原报21）、candidate_unit_recall@50 **100.0%**（原报93.75%）、doc_coverage@B **24/24**（原报23）；primary all@5 12/24 不变。D_B50/D_B100 不变。
- Secondary（订正后）：A2 vs D_B50 主对比仍 12 vs 11（+1，3/2/19）；A2 vs D_B100：all@10 20 vs 18、candidate@50 24 vs 23、candidate_recall@50 100% vs 97.92%、doc_covered@B 24 vs 24、doc_represented@5 21 vs 17；union_candidate_all@100=24/24（oracle 诊断）；A2_swap all@5 14/24、all@10 20/24（Worker12 重建，swap details 原拼接损坏不可独立复算；仅敏感性，不能择优）。
- 解释限制：bank 是 P2R-6B held-out clean bank（46 docs, 2 reuse；topic/旧 attempts 重叠已披露），D_B50/B100 在该 bank 上 all@5 11/24 明显高于 final24 的 4/24，不能跨 bank 比较；n=24 描述性；decomp fail 2/24、translation fail 1/24 保留 ITT 未剔除；A2 的 query-side 2× 成本与 D_B100 的 raw candidates 200=200 匹配口径已披露；审计为交叉 guardrail 非第三家族/human；无 answer generation/faithfulness/标准 recall 声明。

## 4. 结论 / 不能说的话 / 下一步
- 结论：在 P2R-6B 24 clean held-out bank 上，预注册 primary（A2 vs D_B100）描述性差异 +1/24（3 gain/2 loss/19 tie）；E1 订正后 A2 的 secondary all@10/candidate@50/recall 高于 D_B100，primary 仍仅 +1 且不称显著/确认、不选 best、不翻案任何旧结果；order-swap 敏感性 14/24 提示 3/2 槽顺序交互，仅后续预注册检验。
- 不能说：P2R-7 验证了分解/假设/SOTA/可外推；bank 代表总体；审计是独立/人工；可外推 560；D_B100 或 swap 结果替代 primary；不能忽略 2/24 fidelity fail、1/24 HP03 translation fail 与 doc/topic 复用；`confirmatory_supported=0`。
- 下一步：如需继续，先扩大 held-out bank（更多 clean queries/新 corpus）与更强独立审计；对 order-swap/3-2 槽规则、decomp prompt 遗漏互补维度（HP07/HP17）在新预注册中修复并独立验证；不在本 24 条上调参/择优；confirmatory P2 仍需扩 corpus/power。

## 5. 文件
`p2r7_prereg.md`, `advisor_prompt_p2r7.md`, `advisor_reply_p2r7.md`, `worker_p2r7_audit.md`, `worker_p2r6_decomp_audit.md`, `p2r7_translation_prompt_bank.md`, `p2r7_translation_reply_bank.md`, `p2r7_queries_en.json`, `p2r7_decomp_prompts/`, `p2r7_decomp_reply_1..2.md`, `p2r7_decomp.json`, `p2r7_translation_prompt_subq.md`, `p2r7_translation_reply_subq.md`, `p2r7_subq_en.json`, `p2r7_audit_prompts/`, `p2r7_audit_reply_*`, `p2r7_audit_results.json`, `eval_p2r7_decomp.py`, `p2r7_retrieval_results.json`, `p2r7_retrieval_report.md`, `p2r7_manifest.json`。
