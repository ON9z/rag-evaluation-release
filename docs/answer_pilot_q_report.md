# Answer pilot 扩展：Q01–Q08 multi-evidence（oracle vs BGE top5；MiniMax-M4 + DeepSeek judge）

日期：2026-12-24。按上一步固定修订版 human-perspective rubric，把 answer pilot 从 M01–M08 扩到另一组 8 条 multi39 查询 Q01–Q08（两组共 16 query / 32 answer items）。生成器仍为 DeepSeek advisor，固定 prompt，只看 query+contexts（不见 gold）；独立 judge 为 WorkBuddy **MiniMax-M4**（输出含 MiniMax-M4，已核对）与 DeepSeek advisor。

## 1. 机械 citation/abstain 指标（n=8/arm）

| arm | context_all_evidence | abstain | cites_any_unit | cites_all_units | unit_citation_recall | gold_citation_precision | invalid citations |
|---|---:|---:|---:|---:|---:|---:|---:|
| oracle | 100.0% | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 0 |
| retrieved_bge_top5 | 87.5% | 12.5% | 100.0% | 62.5% | 81.25% | 83.33% | 0 |

- Q 组 BGE retrieved 的上下文覆盖（87.5%）明显好于 M 组（50%），只有 Q? 1/8 contexts 不足；retrieved abstain 1/8，所有 cited ids 都在 contexts 内。
- `cites_all_units` 仍只 62.5%（5/8；其余条目不完整覆盖两个必需 quote）；citation 覆盖与回答正确性不是同一件事，逐条见 `answer_q_pilot_results.json`。

## 2. LLM judge 结果（v2 human-perspective rubric，n=8/arm）

| judge | arm | correctness_mean (0–3) | faithfulness | citation | context_insufficient% | abstain_appropriate% |
|---|---|---:|---:|---:|---:|---:|
| MiniMax-M4 | oracle | 2.75 | 2.00 | 2.00 | 0% | 100% |
| MiniMax-M4 | retrieved | 2.50 | 2.00 | 2.00 | 12.5% | 100% |
| DeepSeek advisor | oracle | 2.62 | 2.00 | 2.00 | 0% | 100% |
| DeepSeek advisor | retrieved | 2.25 | 2.00 | 2.00 | 12.5% | 100% |

- 两 judge 的 context_insufficient 都是 12.5%，与机械 `context_all_evidence` 87.5% 互补一致。
- DeepSeek 比 MiniMax 严格（oracle 2.62 vs2.75；retrieved 2.25 vs2.50）：3 条分歧均 correctness 3 vs2（K02/Q07 retrieved、K10/Q01 retrieved、K15/Q07 oracle），原因是“次要限定是否算必需事实”。
- 一致性：correctness 13/16=81.2%，QWK **0.755**；faithfulness 16/16、citation 16/16、context_sufficiency 16/16、abstain_appropriate 16/16。

## 3. 与 M01–M08 合并观察（不 pool 成单一大 n，仅分层对照）

| set | BGE context_all_evidence | retrieved correctness (MiniMax/DeepSeek) | oracle correctness | context insufficient |
|---|---:|---|---:|---:|
| M01–M08 | 50.0% | 1.88 / 1.75 | 2.75 / 2.75 | 50% |
| Q01–Q08 | 87.5% | 2.50 / 2.25 | 2.75 / 2.62 | 12.5% |

- 方向清晰：BGE retrieved 上下文覆盖越高，retrieved correctness 点估计越高（M 50%→1.88/1.75；Q 87.5%→2.50/2.25）；oracle 保持 ~2.6–2.75。
- 两 judge 在两组上方向一致；Q 组一致性 QWK .755 < M 组 .967，主要因 3 条“次要限定”边界；仍为 LLM-only judge，无 human κ；DeepSeek 与生成器同 provider（self-family），MiniMax 为独立模型。
- 结论：answer correctness 的瓶颈首先在检索上下文覆盖（是否含双证据），其次才在生成器/评分严格度；当前可作 **LLM-judge synthetic diagnostic**，不能写生产 accuracy。

## 4. 产物

- `build_answer_eval_prompts_q.py` / `answer_prompt_q_oracle.md` / `answer_prompt_q_retrieved.md`
- `answer_reply_q_oracle.md` / `answer_reply_q_retrieved.md`
- `eval_answer_pilot_q.py` / `answer_q_pilot_results.md/json`
- `build_judge_q_v2.py` / `answer_judge_q_v2_a/b.md` / `answer_judge_q_mapping.json`
- `answer_judge_q_minimax_a/b.md` / `answer_judge_q_deepseek_a/b.md`
- `eval_judge_q.py` / `answer_judge_q_results.md`
