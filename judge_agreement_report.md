# WorkBuddy 双 LLM judge 对照：Hy4 flash vs MiniMax-M4（2026-12-24）

依据用户“允许 judge 可以切换成 MiniMax-M4”。在 WorkBuddy 桌面将模型切换到 **MiniMax-M4**（screenshot 见 `wb_model_menu.png`），用同一批 16 条盲化 judge prompt（`answer_judge_prompt_a.md` / `b.md`，judge 不知 arm）重跑；输出 `answer_judge_minimax_a.md` / `b.md`，解析 `eval_minimax_judge.py` → `answer_judge_minimax_results.md/json`。双 judge 一致性见 `compare_llm_judges.py` → `judge_agreement.json`。

## 1. 双 judge 汇总（n=8/arm）

| arm | judge | correctness_mean (0–3) | faithfulness_mean (0–2) | citation_mean (0–2) | contexts insufficient (`abstain_correct=true`) |
|---|---|---:|---:|---:|---:|
| oracle | Hy4 flash | 2.75 | 2.00 | 2.00 | 0% |
| oracle | MiniMax-M4 | 2.75 | 2.00 | 2.00 | 0% |
| retrieved_bge_top5 | Hy4 flash | 2.38 | 1.88 | 1.75 | 50.0% |
| retrieved_bge_top5 | MiniMax-M4 | 2.12 | 1.88 | 1.88 | 37.5% |

- 两个 judge 的方向一致：oracle 的 correctness 均值高于 retrieved（2.75 vs 2.38/2.12），faithfulness 2.00 vs 1.88；retrieved 有 3–4/8 的 contexts 被判定不足。
- 但点估计有差异：retrieved correctness 2.38 vs 2.12；citation 1.75 vs 1.88；abstain_correct 50% vs 37.5%。

## 2. 双 judge 一致性（n=16 条盲评）

| 维度 | exact agreement | within-1 | weighted κ (QWK) |
|---|---:|---:|---:|
| correctness (0–3) | 12/16 = **75.0%** | 16/16 = 100% | **0.752** |
| faithfulness (0–2) | 16/16 = **100%** | — | 1.000 |
| citation (0–2) | 15/16 = **93.8%** | — | 0.636 |
| abstain_correct (bool) | 15/16 = **93.8%** | — | — |

分歧 6 条（`judge_agreement.json`）：
- J03 (retrieved M04): correctness Hy4=3 vs MiniMax=2；两者都判 contexts insufficient；Hy4 把“只答可答的 B 侧”当 full credit，MiniMax 扣为 2——再次确认原 rubric 对“上下文不足时的 correctness 基准”有歧义。
- J05 (retrieved M03): correctness 均 1、faithfulness/citation 均 1；但 abstain_correct Hy4=true vs MiniMax=false（MiniMax 认为 contexts 对某子问足够/不充分判定不一致）。
- J07 (oracle M03): correctness 3 vs 2（MiniMax 要求补 `≤9/12` 限定）。
- J11 (retrieved M02): citation 1 vs 2（Hy4 认为引用不支持错误前半，MiniMax 给 2）。
- J13 (retrieved M05): correctness 3 vs 2（MiniMax 对纯拒答更严格）。
- J15 (oracle M07): correctness 2 vs 3（Hy4 认为缺 S2 限定，MiniMax 认为齐全）。

## 3. 定义与优先级判断（避免避重就轻）

- correctness 的 QWK=0.752 **低于通常人工校准目标 κ≥0.8**；faithfulness 100% 是因为几乎所有答案都被给 2（题本身有上下文支持时差异小），不代表 faithfulness 已验证；citation QWK=0.636 也偏低。
- 关键瓶颈不是继续扩大检索集，而是 **rubric/评分基准未冻结 + 缺人类校准**：J03 直接暴露“上下文不足/部分回答”的 correctness 基准歧义；J05 暴露 “abstain_correct” 与 correctness 混淆。
- 已修订 `answer_eval_rubric.md` §6：correctness 一律按 gold_answer 全部必需事实；上下文不足时的部分回答不得给 3；abstain_correct 只表示 contexts 是否不足。后续应固定修订版 rubric 后再做 Hy4/MiniMax 双 judge + 人工盲评（30–50 条，目标 κ≥0.8）。
- 在人工校准完成前，所有 correctness/faithfulness/citation 数字只能叫 **LLM-judge synthetic diagnostic**，不能称 answer accuracy。
- 双 judge 不是人类；WorkBuddy 两个模型的差异也说明 judge-variance 是实际误差源；不得只挑一个更好看的 judge 报告。

## 4. 产物

`answer_judge_minimax_a.md` / `answer_judge_minimax_b.md` / `answer_judge_minimax_results.md/json` / `eval_minimax_judge.py` / `compare_llm_judges.py` / `judge_agreement.json` / `wb_model_menu.png`
