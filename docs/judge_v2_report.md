# Judge v2（人类评分视角 rubric）：Hy4 flash / MiniMax-M4 / DeepSeek（2026-12-24）

> **模型标注订正（用户指出）**：01:03–01:06 首次 v2 WorkBuddy 运行实际用的是 **Hy4 flash**（页面/回复文本含 Hy4 flash），不是 MiniMax-M4；原文件已改名 `answer_judge_hy4_v2_a/b.md`。随后在 WorkBuddy 明确切换并核对菜单为 **MiniMax-M4** 后重跑，正确文件为 `answer_judge_minimax_v2_a/b.md`（回复含 MiniMax-M4），并重跑了 DeepSeek advisor v2。

按用户要求“judge 可以给顾问；人工盲评比 LLM 差；给 LLM 时补充人工视角”，修订 rubric（`answer_eval_rubric.md` §6 + `answer_judge_prompt_v2_a/b.md`）：
- correctness 按 gold_answer 全部必需事实评，不因 contexts 缺失放宽；部分回答/部分拒答不得给 3；
- `context_sufficiency` 与 `abstain_appropriate` 独立字段；
- 人类评分约定：不因语言流畅/篇幅/语气给高分；同义算覆盖、数字/名称/关系准确；逐 claim 对 contexts 核 faithfulness/citation。

## 1. 三 judge 均值（16 条盲评：8 oracle +8 retrieved）

| judge | arm | n | correctness_mean (0–3) | faithfulness (0–2) | citation (0–2) | context insufficient% | abstain appropriate% |
|---|---|---:|---:|---:|---:|---:|---:|
| Hy4 flash | oracle | 8 | 2.38 | 2.00 | 2.00 | 0.0 | 100.0 |
| Hy4 flash | retrieved | 8 | 1.75 | 1.88 | 1.88 | 50.0 | 75.0 |
| MiniMax-M4 | oracle | 8 | 2.75 | 2.00 | 2.00 | 0.0 | 100.0 |
| MiniMax-M4 | retrieved | 8 | 1.88 | 1.75 | 1.75 | 50.0 | 75.0 |
| DeepSeek advisor | oracle | 8 | 2.75 | 2.00 | 2.00 | 0.0 | 100.0 |
| DeepSeek advisor | retrieved | 8 | 1.75 | 1.88 | 1.88 | 50.0 | 75.0 |

- 三者一致的方向：oracle correctness > retrieved；context insufficient 0 vs 50%；abstain_appropriate 100 vs 75%。
- 严格度差异：Hy4 flash 对 oracle 缺次要限定更严（2.38 vs MiniMax/DeepSeek 2.75）；MiniMax 对 retrieved faithfulness/citation 给 1.75（Hy4/DeepSeek 1.88）。

## 2. 三 judge 一致性（v2 同一 rubric，n=16）

| 对照 | correctness exact | correctness QWK | faithfulness exact | citation exact | context_suff exact | abstain appropriate exact |
|---|---:|---:|---:|---:|---:|---:|
| Hy4 vs DeepSeek | 13/16 (81.2%) | 0.895 | 16/16 | 16/16 | 16/16 | 16/16 |
| MiniMax vs DeepSeek | 15/16 (93.8%) | **0.967** | 15/16 | 15/16 | 16/16 | 16/16 |
| Hy4 vs MiniMax | 12/16 (75.0%) | 0.864 | 15/16 | 15/16 | 16/16 | 16/16 |

- 修订 rubric 后，v2 的 correctness QWK 0.864–0.967，均高于旧口径 .752；context_sufficiency 与 abstain_appropriate 三 judge 完全一致。
- 分歧点集中在少数“次要限定是否算必需事实”和 retrieved faithfulness/citation 宽严（详见 `judge_v2_three_results.md` 及 `judge_v2_results.json`）。
- 旧口径异常 J03(M04 correctness 3 vs2) 已在 v2 消失：三 judge 都按 gold 全量扣分（如 MiniMax/DeepSeek J03 correctness=1）。

## 3. 主结论与限制

- 修订版 human-perspective rubric 明显降低了 LLM judge 分歧；可用 MiniMax-M4（与 DeepSeek 最一致，QWK .967）为主 judge，DeepSeek advisor 与 Hy4 flash 作 sanity check。
- 仍为 **LLM-only judge**，不是人类校准；无 human κ；DeepSeek 与生成器同 provider（self-family 风险），Hy4/MiniMax 独立；n=8/arm 很小，不能外推为真实用户 answer accuracy。
- 不把旧口径 .752 与 v2 混报；不把本报告写成 human-calibrated accuracy。
- 下一步若继续：可用 v2 rubric + MiniMax-M4 主 judge 扩到更广的 answer eval（如 multi39 所有 39 条或 single24），但需固定 prompt/版本，并报告 judge 间一致性。

## 4. 产物

- `answer_judge_prompt_v2_a.md` / `answer_judge_prompt_v2_b.md`
- `answer_judge_hy4_v2_a.md` / `answer_judge_hy4_v2_b.md`（01:03–01:06 实为 Hy4 flash）
- `answer_judge_minimax_v2_a.md` / `answer_judge_minimax_v2_b.md`（核对 MiniMax-M4 后重跑）
- `answer_judge_deepseek_v2_a.md` / `answer_judge_deepseek_v2_b.md`
- `eval_judge_v2.py` / `judge_v2_results.md/json`
- `compare_three_judges_v2.py` / `judge_v2_three_results.md`
