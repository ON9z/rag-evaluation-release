# Answer/citation 小规模 pilot（8 multi-evidence；oracle vs BGE-retrieved；非人类 judge）

日期：2026-12-24。依据 `answer_eval_rubric.md` 与 `advisor_reply_rag_expand_next.md` 的 C 路线：先做 8 multi ×2 arms 的生成/引用诊断；**没有独立 judge/人工校准，因此不报 answer accuracy**，只报机械可核的 citation/abstain 指标与人工可读的输出检查。

## 1. 固定设置

- 8 条 multi-evidence queries：M01–M08（from `queries_multi39_annotated.jsonl`）。
- 生成器：advisor LLM（DeepSeek），固定 prompt `build_answer_eval_prompts.py` → `answer_prompt_oracle.md` / `answer_prompt_retrieved.md`；只给 question + contexts（chunk_id + text），**不泄漏 gold_answer/gold_quote**。
- Arms：
  - **oracle**：contexts = 两条 required quote 的源 chunks（2 个/题）；
  - **retrieved**：contexts = `results_multi39_bgererank.json` 的 hybrid_rerank top-5 chunks（BGE-reranker-base，best retrieval on multi39）。
- 输出字段：`answer`, `cited_chunk_ids`, `abstain`；`cited_chunk_ids` 只允许来自该题 contexts。
- 评估：只用机械规则（引用是否在 contexts、是否覆盖 required quote chunk、是否 abstain、gold evidence citation precision）；**answer correctness / faithfulness 未由独立 judge/人类评分**。生成结果在 `answer_reply_oracle.md` / `answer_reply_retrieved.md`。

## 2. 结果（n=8）

| arm | context_all_evidence | abstain | cites_any_unit | cites_all_units | unit_citation_recall | gold_evidence_citation_precision | invalid citations |
|---|---:|---:|---:|---:|---:|---:|---:|
| oracle | 100.0% | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 0 |
| retrieved_bge_top5 | 50.0% | 25.0% | 87.5% | 50.0% | 68.75% | 72.92% | 0 |

- `context_all_evidence`：contexts 本身是否包含两个 required quote 的 chunk（oracle 8/8；retrieved 4/8：M01/M06/M07/M08）。
- retrieved 中 abstain 2/8：M04（只拿到 B 侧，明确说未说明 A 分工）与 M05（两侧均缺）。这是生成器在上下文缺失时拒答/部分拒答的表现，**不是拒答率评测**（无负查询、无校准）。
- retrieved 的 `cites_all_units` 仅 50%（与 context_all_evidence 相同）；`unit_citation_recall` 68.75%；所有 cited_chunk_ids 均在 contexts 内（invalid=0）。
- **重要观察（不是 accuracy 统计）**：M02/M03 的 retrieved contexts 缺 A 侧，但生成器仍给出看似完整的答案，且内容与 gold_answer 不符（M02 答“计算面为唯一瓶颈；N3 b=0”而 gold 为 top-3 执行上限/`by_gate` 为空；M03 答“12/12”而 gold 阈值是 `≥11/12`）。它们引用的仍是 contexts 内 chunk，说明**citation ∈ context 不等于答案正确**；这是 citation-level 检查不能替代 answer correctness 的直接例证。
- oracle 8/8 均引用两个源 chunk，abstain=0；结构上也说明当证据齐时生成器会使用双证据，但 oracle 的 answer 仍未经独立 judge 核准确率（仅可读检查，不报分数）。

## 3. 定义与充要条件审查

- `gold_evidence_citation_precision` = 引用中属于 required quote acceptable_chunks 的比例；**不是通用 citation correctness**（非 gold 但相关的 context chunk 也可能合理支持答案）；只作机械诊断。
- `cites_all_units` 只说明“引用了含 required quote 的 chunk”，不保证答案事实正确/关系正确（M02/M03 是反例）。
- `abstain` 只是生成器输出字段；无 unanswerable 集与独立 judge，不能报 `abstention accuracy` 或 `refusal rate`。
- oracle arm 的 `context_all_evidence=100%` 是上限校验；retrieved arm 的 context 覆盖只 50%，说明生成准确率的一部分瓶颈首先在检索覆盖（与 multi39 `all_required_units@5` 的 BGE 71.79% 同向，但这里是 M01–M08 子集 4/8）。
- 无独立 judge/人工校准 ⇒ **answer accuracy / faithfulness / citation correctness 仍标 not measured**；这 8 条是 synthetic diagnostic，不是性能结论。

## 4. 产物

- `build_answer_eval_prompts.py` / `answer_prompt_oracle.md` / `answer_prompt_retrieved.md`
- `answer_reply_oracle.md` / `answer_reply_retrieved.md`
- `eval_answer_pilot.py` / `answer_pilot_results.md/json`

## 5. 独立 judge 可用性复核（2026-12-24）

尝试按顾问要求用不同 provider 做独立 judge，结果：
- Kimi 网页 `--check`：logged_out=True（未登录，不可用）；
- Qwen 网页 `--check`（`_ask_advisor_web.py:98-104`）初看 logged_out=False；随后实际调用 `_ask_advisor.py --domain trading` 失败：browse snapshot 中只有 `[textbox] "Ask Qwen"` 与 `Log in`/`Sign up` 按钮，而 `_ask_advisor_web.py:32` 期望的 input_name 候选（「询问 Qwen」/「有什么我能帮你的吗」/「有什么可以帮你」）均未匹配；失败快照见当次 task 输出，检查汇总保存于 `judge_availability_check.txt`；
- Qwen API `--smoke qwen`：`QWEN_API_KEY` 存在（key_len=22）但 HTTP 401 Unauthorized；
- Kimi API：`MOONSHOT_API_KEY` 未配置（key_len=0）。

因此 Qwen/Kimi 独立 judge 通路不可用，没有生成/伪造它们的分数。随后按用户指定改用 WorkBuddy（Hy4 flash）完成了独立 LLM judge 盲评，见 §6；它仍不是人类校准，不能称 human-calibrated answer accuracy。

## 6. WorkBuddy（Hy4 flash）独立 LLM judge 盲评（2026-12-24 补充）

用户指定改用 WorkBuddy。通过 `wb_send_prompt.py` 经桌面 UI 将 `answer_judge_prompt_a.md` / `answer_judge_prompt_b.md`（16 条已随机盲化，judge 不知 arm；只给 query/contexts/gold_answer/required_quotes/answer/citations）发送到 WorkBuddy（Hy4 flash，独立于生成为 DeepSeek 的模型）；输出保存 `answer_judge_wb_a.md` / `answer_judge_wb_b.md`，解析见 `eval_wb_judge.py` → `answer_judge_wb_results.md/json`。

| arm | n | correctness_mean (0–3) | faithfulness_mean (0–2) | citation_mean (0–2) | contexts judged insufficient (`abstain_correct=true`) |
|---|---:|---:|---:|---:|---:|
| oracle | 8 | 2.75 | 2.00 | 2.00 | 0% |
| retrieved_bge_top5 | 8 | 2.38 | 1.88 | 1.75 | 50% |

逐 query 配对（oracle vs retrieved）：
- M02: correctness 3 vs **1**；M03: 3 vs **1**（M02/M03 的 contexts 缺 A 侧，judge 也指出检索缺证据）；
- M04: 2 vs 3（**rubric 歧义**：retrieved 对 A 侧 abstain、只答 B；judge 却给 correctness=3，可能按“可答部分”而非 gold-required facts 打分）；
- M07: 2 vs 3（oracle 答案少了 S2 限定、retrieved 较全）；M06: 3 vs 2；M01/M05/M08 均 3 vs 3；
- M02/M03 的 `citation` 2 vs 1、M03 `faithfulness` 2 vs 1。

定义/限制：
- 这是**独立 provider 的 LLM judge**（WorkBuddy Hy4 flash），仍不是人类 judge：没有 human κ/人工校准；8 条样本量很小，均值差异不作显著性/准确率结论。
- `abstain_correct` 的取值被定义为“contexts 是否确实不足以回答”，不是模型的拒答正确率；oracle 全 false（上下文足）、retrieved 4/8 true（M02/M03/M04/M05 缺证据）与机械 `context_all_evidence` 50% 一致。
- 发现 rubric 漏洞：上下文不足时 correctness 应明确为“按 gold 全量必需事实打分”还是“按可用上下文可答部分打分”；J03（M04 retrieved）的 correctness=3 暴露该歧义，须修订 rubric；M04 的 gold-answer-backed correctness 仍应反映缺席的 A 侧。
- 因此现在可以报告 **WorkBuddy LLM-judge diagnostic**；仍不能称 answer accuracy 或人类校准后的结论。

## 7. 双 judge 对照（Hy4 flash vs MiniMax-M4，2026-12-24）

使用 WorkBuddy 切换到 MiniMax-M4，对同一批 16 条盲化输入重跑：
- 均值：oracle correctness 2.75（两 judge 一致）；retrieved 2.38（Hy4） vs 2.12（MiniMax）；faithfulness oracle 2.00 / retrieved 1.88（两 judge 同）；citation oracle 2.00，retrieved 1.75 vs 1.88；contexts insufficient 0% vs retrieved 50% / 37.5%。
- 一致性：correctness exact 12/16=75%，within-1 16/16，QWK 0.752；faithfulness 16/16；citation 15/16（QWK 0.636）；abstain_correct 15/16。
- 分歧集中在 M04/M03/M05/M07/M02（含 rubric 上下文不足基准、拒答判定与引用宽严），详见 `judge_agreement_report.md`。
- 结论：双 judge 仍属 uncalibrated LLM；correctness QWK 0.752 <0.8，不能称 answer accuracy；优先修 rubric 并做人工校准，而不是继续扩题/调检索。


## 8. 修订 rubric 后的三 judge（Hy4 flash / MiniMax-M4 / DeepSeek，2026-12-24）

按“给 LLM 补充人工视角”修订 rubric 后重跑（模型标注已订正：首次 v2 其实是 Hy4 flash，随后核对 MiniMax-M4 重跑）：
- Hy4 flash：oracle correctness 2.38 / retrieved 1.75；faithfulness 2.00/1.88；citation 2.00/1.88。
- MiniMax-M4：oracle 2.75 / retrieved 1.88；faithfulness 2.00/1.75；citation 2.00/1.75。
- DeepSeek advisor：oracle 2.75 / retrieved 1.75；faithfulness 2.00/1.88；citation 2.00/1.88。
- 三者一致：context insufficient 0% vs 50%；abstain appropriate 100% vs 75%。
- 一致性：MiniMax vs DeepSeek correctness 15/16 (93.8%, QWK **0.967**)；Hy4 vs DeepSeek 13/16 (81.2%, .895)；Hy4 vs MiniMax 12/16 (75.0%, .864)；faithfulness/citation 15–16/16；context/abstain 16/16。
- 旧 J03(M04 correctness 3 vs2) 等歧义在 v2 消失；仍为 LLM-only judge（无 human κ），详见 `judge_v2_report.md` / `judge_v2_three_results.md`。

## 9. Answer pilot 扩展 Q01–Q08（2026-12-24）

- 机械：oracle context_all 100%、retrieved 87.5%、abstain 0/12.5%、cites_all 100/62.5%、unit recall 100/81.25%、gold citation precision 100/83.33%、invalid 0。
- Judge：MiniMax-M4 oracle correctness 2.75 / retrieved 2.50；DeepSeek oracle 2.62 / retrieved 2.25；faithfulness/citation 两 judge 均 2.0/2.0；context_insufficient 0/12.5%；abstain appropriate 100/100%。judge 一致性 correctness 13/16 (81.2%, QWK .755)，faithfulness/citation/context/abstain 16/16。
- 与 M 组对照：context_all_evidence 50%→retrieved correctness 1.88/1.75；87.5%→2.50/2.25；oracle 约 2.6–2.75。证据覆盖是 answer correctness 首要瓶颈；仍是 LLM-only judge，无 human κ；详见 `answer_pilot_q_report.md`。
