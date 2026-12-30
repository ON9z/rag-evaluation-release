# P2R-19 报告：第二 judge 家族（DeepSeek v4 flash）对 48 个 answer-layer items 的评分一致性诊断（2026-12-28）

> 预注册 `p2r19_prereg.md`；顾问 `advisor_reply_p2r19.md`；结果：`p2r19_results.json`、`p2r19_selfcheck.json`、`p2r19_report_check.json`。
> **标签**：`design_label=second_judge_family_reliability_diagnostic`；`blind_to_trigger_evidence=false`；`p2r18b_result_visible=true`；`design_origin=post_hoc_after_p2r18b_result`；`researcher_df=unaccounted_post_hoc_design_selection`；`inference_status=exploratory_only`；`confirmatory_supported=0`。

## 1. 目的与协议（全部通过）
- 背景：P2R-18B 中 Hy4.1 对 ORACLE2/ORACLE_DOCS 48 items 评分重测有 4/24 变化；ORACLE_DOCS score2 19 vs ORACLE2 16（+3）与 judge 波动同量级。P2R-19 用 **DeepSeek v4 flash API** 作为第二 judge 家族，对同一 48 frozen items（24 queries×2 arms）在完全相同 8×6 batches/jid map（K001–K048；每批6 unique pid、3 each arm、无同题双臂同批）上盲评；prompt 仅 `jid/question/gold_answer/candidate_answer`，同 8 字段 rubric/D3（不看长度/语气/自信/引用数量/来源）。
- DeepSeek 与 generator/bank author 同模型（非生成独立）；Hy4.1 为单一第一 judge（非 human）；item 级 48 非独立（24 paired queries）；arm-label blind 非真盲。运行前 preflight/manifest_pre；8/8 calls 解析成功（header `model=deepseek-v4-flash`、jids 顺序一致、8 字段完整；无 retry）。

## 2. 主结果：两 judge 评分一致性（48 items；描述性，无 CI/p）
- **Exact agreement 34/48 = 70.83%**；adjacent (|Δ|≤1) 39/48 = 81.25%；direction (score=2 vs <2) 38/48 = 79.17%；**QWK（quadratic, 3 档）= 0.4079**（仅描述，无 CI/p）。
- 3×3 matrix（Hy4.1 行、DeepSeek 列）：0→0:4、0→1:1、1→0:3、1→1:4、1→2:1、**2→0:9**、2→2:26；Hy4.1 marginals 0/1/2 =5/8/35；DeepSeek marginals =16/5/27。**14/48 items 不一致，其中 9 个是 Hy4.1=2 而 DeepSeek=0**。
- 主要分歧原因（逐条 reason）：DeepSeek 对“gold 未支持的额外事实/细节”执行更严格的 hallucinated/unsupported 规则，把多个 Hy4.1 判 2 的答案降为 0（如 ORACLE_DOCS 的 HQ04/HQ06/HQ12/HQ16/HQ20/HQ22/HQ24/HQ25/HQ26 等含额外细节或表述）；反向 Hy4.1=0/1 而 DeepSeek 较高者 4 条（如 HQ14、HQ24 等）。即** judge 间差异主要来自 rubric 中“额外内容是否算 hallucination/矛盾”的边界口径**，不是简单随机噪声。
- 14 条分歧明细见 `p2r19_results.json.disagreements`（含两个 judge 的 score/reason/arm/pid）。

## 3. 第二 judge 下的 ORACLE 对比（DeepSeek；exact counts，n=24）
| arm | score=2 | score=1 | score=0 | mean score | both_sides | difference_correct | hallucinated_or_unsupported | refusal_or_empty |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ORACLE2 | 14 | 4 | 6 | 1.333 | 24/24 | 23/24 | 6/24 | 0/24 |
| ORACLE_DOCS | 13 | 1 | 10 | 1.125 | 24/24 | 24/24 | 10/24 | 0/24 |
- 配对 DeepSeek：ORACLE_DOCS score2 13 vs ORACLE2 14，差 **−1/24**；matrix：0→2:2、1→0:3、1→2:1、2→0:3、2→1:1、2→2:10（其余 0）；improved 3（HQ13,HQ22,HQ25），same 14，worse 7（HQ04,HQ06,HQ12,HQ14,HQ15,HQ16,HQ24）；mean Δscore −0.208。
- 与 Hy4.1 的 P2R-18B 结果并列：**Hy4.1 score2 diff = +3（DOCS 19 vs ORACLE2 16）；DeepSeek diff = −1（DOCS 13 vs ORACLE2 14）；方向不同号**（`same_sign_descriptive=false`）。⇒ ORACLE_DOCS vs ORACLE2 的差异不跨 judge 家族稳定；不能称 ORACLE_DOCS 改善/长上下文更好/quote-only 不足已解决，也不能称 ORACLE2 更优；只能说本两 judge/48 items 下结果依赖 judge rubric 边界。

## 4. 边界与不能说的话
- 判分仅两个 LLM judge（Hy4.1 单一 + DeepSeek 单一；DeepSeek 与 generator/bank author 同模型，不是生成独立；Hy4.1 与 clean gate 同家族）；gold_answer 为 LLM 作者答案非 human gold；n=48 items =24 paired queries（非独立）；arm-label blind；ORACLE_DOCS/ORACLE2 不等量（8–11 chunks/3383–5168 chars vs 2/~1155 chars）；无 p/CI/bootstrap；不是 answer accuracy/人类校准/独立验证/confirmatory；一致≠正确，方向同号≠支持/验证/可泛化；不能称 ORACLE_DOCS 可部署/等预算/上界；不能称 all@5 必要/充分；`confirmatory_supported=0`。
- 测量结论：**answer-layer 当前主瓶颈是 judge rubric/家族差异**（exact 70.83%、QWK 0.408、方向在 arm 对比上反转）；在 rubric 未统一/未多家族校准/未人类锚定前，不宜把 LLM judge score 作为 answer 层主判决。

## 5. 归档与下一步
- 已归档：`p2r19_prereg.md`、`p2r19_preflight.json`、`p2r19_manifest_pre.json`、`p2r17...`（只读）、`p2r19_judge_prompts/`、`p2r19_judge_reply_1..8.md`、`p2r19_results.json`、`p2r19_selfcheck.json`、`p2r19_report_check.json`、`p2r19_manifest.json`；`claims_ledger_v3_1.md` §45、`definitions_audit.md` §71、`next_step_decision.md`、`research_notes.md`。
- 下一步（新预注册）：若要继续 answer 层，需先做 judge rubric 校准（明确额外事实的 penalty 规则、多家族 ≥3 judge + 失败项二次裁决 + 人类小样本锚点）与等 chunk 数/等长度 oracle 对照；在 judge 可靠性未解决前，停止用当前 LLM judge score 做 arm 比较/结论，保留 P2R-17C/18B/19 的描述性测量证据。
