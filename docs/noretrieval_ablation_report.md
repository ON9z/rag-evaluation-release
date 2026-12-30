# No-retrieval ablation 诊断（16 multi queries；LLM-only exploratory；2026-12-24）

> 状态：**exploratory / LLM-only self-family diagnostic**；n=16；非确认性，不报 answer accuracy / 显著性 / 人类对齐；不改旧结果。依据 v3.1 §9 与顾问 `advisor_reply_rag_noretrieval.md`。

## 设计
- 数据：已有 M01–M08 + Q01–Q08（16 条 multi-evidence query；32 unique docs，本 16 条内 doc reuse=0/max1）。
- 已有两臂（复用旧生成答案，仅重新盲评）：oracle required chunks；retrieved BGE rerank top5。
- 新臂（DeepSeek deepseek-v4-flash API，query ID 匿名为 NR01–NR16；固定 seed 映射 `answer_nr_mapping.json`）：
  - **N1 `parametric`**：无任何 contexts；允许凭自身知识回答，不确定可 abstain；cited_chunk_ids=[]。
  - **N2 `strict`**：沿用旧 RAG generator prompt 文字但 contexts=[]（instruction-following sanity）。
- 机械检查：abstain、invalid citations、answer 长度。
- Judge：DeepSeek deepseek-v4-flash API（与生成器同 family → self-family LLM-only，无 human κ），统一 v2 rubric（`answer_eval_rubric.md` §6）对 64 条（16×4 臂）盲化随机 `jid` 重评；空 contexts 条目的 faithfulness/citation 记 null（N/A），不因空引用扣分；仍评 correctness/context_sufficiency/abstain_appropriate。7/8 成批，64/64 解析无缺失。

## 结果（n=16）
| arm | abstain（机械） | invalid citations | correctness mean / median | faithfulness mean (n) | citation mean (n) | context_sufficiency true | abstain_appropriate true | mean answer chars |
|---|---:|---:|---|---|---|---:|---:|---:|
| oracle | 0/16 = 0% | 0 | 2.562 / 3.0 | 2.000 (16) | 2.000 (16) | 100% | 100% | 83.7 |
| retrieved BGE top5 | 3/16 = 18.75% | 0 | 2.125 / 2.5 | 1.938 (16) | 1.938 (16) | 68.75% | 87.5% | 89.7 |
| **no-retrieval parametric (N1)** | **16/16 = 100%** | 0 | **0.250 / 0.0** | N/A | N/A | 0% | 81.25% | 47.1 |
| **no-retrieval strict-empty (N2)** | **16/16 = 100%** | 0 | **0.000 / 0.0** | N/A | N/A | 0% | 100% | 39.2 |

配对 correctness（按 query，16 对；描述性 bootstrap CI，5000 次，非显著性）：
| 对比 | mean diff | median | better/worse/tie | paired bootstrap 95% CI（描述） |
|---|---:|---:|---|---|
| N1 parametric − oracle | **−2.312** | −2.0 | 0/16/0 | [−2.562, −2.000] |
| N1 parametric − retrieved | **−1.875** | −2.0 | 0/14/2 | [−2.375, −1.375] |
| retrieved − oracle | −0.438 | 0.0 | 2/6/8 | [−0.938, 0.000] |
| N2 strict − oracle | −2.562 | −3.0 | 0/16/0 | [−2.812, −2.312] |

- N1 有 4/16 条被 judge 给 correctness=1（notes 均指出缺失主要事实/泛泛提及；其余 0）；strict 全 0。
- N1 与 N2 均 16/16 abstain（prompt 一个允许 parametric、一个严格空上下文），说明在这 16 条私有文档题上，两个无检索变体均未提供可评分答案；未观察到参数化 recall；N2 全 abstain = strict instruction-following 通过。
- 与旧 oracle/retrieved 关系：oracle 明显高于 retrieved（+0.438 mean；6 worse/2 better/8 tie），与检索覆盖率（本 16 条 oracle context_all 100%、retrieved 11/16=68.75%：M 组 4/8=50%、Q 组 7/8=87.5%）方向一致；无检索远低于两者，描述性支持“生成对证据敏感”（evidence sensitivity），但 n=16、同 family judge、prompt 差异使 N1 不是纯 context 消融（N2 才是仅 context 空）。
- 不能写：answer accuracy、显著性、确认性、人类 κ、跨 corpus/人类泛化、检索增益普遍成立；不能把 N1 差值叫纯检索效应；不能因 N2 全 abstain 就声称 N1 证明了检索效应；不能忽视同 family self-preference 风险。

## 结论
- 这条诊断补上了 v3.1 §9 的 no-retrieval 臂（此前只有 oracle vs retrieved，缺无检索基线）；结果符合 evidence sensitivity 的最低要求（无上下文时 16/16 abstain/correctness 0.25/0 vs oracle 2.562、retrieved 2.125），但**仅 exploratory LLM-only diagnostic**；完整 RAG 确认性仍需独立 judge/human 校准、聚类感知预注册、同 prompt 的 no-retrieval+oracle+retrieved+实际生成器链。
- 旧 oracle/retrieved 分数在统一重评下与旧报告略有差异（新 oracle 2.562 vs 旧 DeepSeek v2 2.75/2.62 等），因统一 64 条盲评 prompt/批次不同；本表以新统一盲评为准，旧值只作历史参考，不混用。
- 产物：`build_noretrieval_prompts.py`、`answer_prompt_nr_*`、`answer_reply_nr_*`、`answer_nr_*_results.json`、`build_nr_judge_prompts.py`、`answer_judge_nr_prompt_*`、`answer_judge_nr_reply_*`、`eval_noretrieval_mech.py`、`eval_noretrieval_judge.py`、`answer_nr_judge_results.json`。

## 独立 family LLM judge 复核（MiniMax-M4，2026-12-24）
- 动机：DeepSeek judge 与生成器同 family（self-preference 风险；文献 `Auditing and Debiasing LLM-as-a-Judge` 报告单 judge 自偏好/位置/verbose bias，面板共享 rubric 也会共模）。用 WorkBuddy UI 的 **MiniMax-M4**（非 DeepSeek/非生成器 family）对同一 64 条已盲化 JID 输入重评；8/8 批输出均含 MiniMax-M4 标签，64/64 JID 解析无缺失；prompt/rubric 与 DeepSeek 完全同一（含空 contexts N/A 规则）。仍为 LLM-only、共享 rubric、无 human κ；arm 可见性（有无 contexts）仍存在，故仅算独立-family LLM 复核，不是人类校准。
- 结果对照（n=16/arm）：
| arm | DeepSeek correctness | MiniMax-M4 correctness | DeepSeek faithfulness | MiniMax faithfulness | DeepSeek citation | MiniMax citation | DeepSeek context_suff | MiniMax context_suff | DeepSeek abstain_ok | MiniMax abstain_ok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| oracle | 2.562 | 2.688 | 2.000 | 2.000 | 2.000 | 2.000 | 100% | 100% | 100% | 100% |
| retrieved | 2.125 | 2.188 | 1.938 | 1.875 | 1.938 | 1.875 | 68.75% | 68.75% | 87.5% | 87.5% |
| N1 parametric | 0.250 | 0.250 | N/A | N/A | N/A | N/A | 0% | 0% | 81.25% | 93.75% |
| N2 strict | 0.000 | 0.000 | N/A | N/A | N/A | N/A | 0% | 0% | 100% | 100% |
- 两 judge 逐条一致性（64 items）：correctness exact **61/64**、within-1 **64/64**、QWK **0.986**；faithfulness 31/32（非空项）、citation 31/32（非空项）、context_sufficiency 64/64、abstain_appropriate 62/64。
- MiniMax-M4 配对 correctness：N1−oracle **−2.438**（0/16/0）、N1−retrieved **−1.938**（0/14/2）、retrieved−oracle **−0.500**（2/6/8）、N2−oracle −2.688（0/16/0）；与 DeepSeek 方向/量级一致。
- 结论：独立-family MiniMax-M4 复核未推翻 no-retrieval 结论：无检索两臂仍 16/16 abstain、correctness .25/0，oracle/retrieved 2.69/2.19；但仍是 **LLM-LLM consensus（共享 rubric + 同输入）**、n=16、无 human κ、非显著/非确认；`confirmatory_supported` 仍 0。
- 产物：`answer_judge_nr_minimax_reply_1..8.md`（均含 MiniMax-M4 标签）、`eval_noretrieval_minimax.py`、`answer_nr_judge_minimax_results.json`。注：曾有一次误选 GLM-5.4 的单批输出 `answer_judge_nr_glm_reply_1.md` 未进入任何统计（已隔离）。

## 第三 judge：Hy4.1 flash（用户指定 WorkBuddy 模型，2026-12-24）
- 模型：WorkBuddy UI **Hy4.1 flash**（用户指定；非 DeepSeek 生成器 family）；同一 `answer_judge_nr_prompt_1..8.md`（64 条盲化 JID、同 v2 rubric/空 contexts N/A）重评；8/8 批输出均含 Hy4.1 flash 标签（每批 2 处），64/64 JID 无缺失。
- 结果（n=16/arm）：oracle **2.562**、retrieved **2.000**、N1 parametric **0.250**、N2 strict **0.000**；faithfulness oracle/retrieved 1.938/1.938、citation 2.000/1.875；context_sufficiency 100%/75%/0%/0%；abstain_appropriate 100%/93.75%/87.5%/100%。
- 与其余两 judge 逐条一致性：vs DeepSeek correctness exact **62/64**、within1 **64/64**、QWK **0.9901**；vs MiniMax-M4 exact **59/64**、within1 **64/64**、QWK **0.9762**；faithfulness vs DeepSeek 31/32、citation 31/32；context_sufficiency 63/64、abstain 62/64。
- Hy4.1 flash 配对 correctness：N1−oracle **−2.312**（0/16/0）、N1−retrieved **−1.750**（0/14/2）、retrieved−oracle **−0.562**（1/7/8）、N2−oracle −2.562（0/16/0）。
- 结论：三 judge（DeepSeek 同 family、MiniMax-M4、Hy4.1 flash）在 no-retrieval 结论上方向一致：无检索两臂 16/16 abstain、correctness .25/0，oracle/retrieved 2.56/2.0–2.19；仍为 **LLM-LLM consensus（共享 rubric/同输入、无 human κ、n=16、无显著/确认）**；Hy4.1 flash 未翻盘；无检索结论描述性保持。
- 产物：`answer_judge_nr_hy41_reply_1..8.md`、`eval_noretrieval_hy41.py`、`answer_nr_judge_hy41_results.json`、`advisor_reply_rag_hy41_judge.md`。
