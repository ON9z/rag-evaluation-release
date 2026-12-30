# Generator-family sensitivity：Hy4.1 flash 四臂生成复核（2026-12-24；LLM-only exploratory）

> 状态：exploratory LLM-only；n=16；非确认性，不报 answer accuracy / 显著 / human。用户指定 WorkBuddy 模型用 **Hy4.1 flash**；旧生成器 DeepSeek `deepseek-v4-flash` 四臂结果已在前 `noretrieval_ablation_report.md`。

## 设计
- 同一 16 multi queries（M01–M08、Q01–Q08）与同一四臂 contexts：
  1. **oracle**：required quote 源 chunks；
  2. **retrieved**：BGE rerank top5；
  3. **N1 parametric no-retrieval**：无 contexts，允许凭自身知识/可 abstain，cited=[]；
  4. **N2 strict-empty**：旧 RAG generator prompt 但 contexts=[]。
- Generator：WorkBuddy UI **Hy4.1 flash**（用户指定；8/8 输出文件均含 Hy4.1 flash 标签，每 2 处；prompt 使用现有 `answer_prompt_oracle/retrieved/q_oracle/q_retrieved` 与匿名 `answer_prompt_nr_parametric/strict_a/b`；Q-oracle 首次抓取出现旧任务 M ids 已重跑修正 `answer_hy41_q_oracle_retry.md`）。
- 机械检查：abstain、invalid citations、answer 长度；unified rubric v2 + 空 contexts N/A 规则由 **DeepSeek deepseek-v4-flash API** 盲评 64 条（JID 随机 seed 20261225；与 Hy4.1 generator 不同 family；API 因峰值时段使用 `--allow-peak`；无 human κ；arm-label 盲但 contexts 可见；DeepSeek judge 曾作旧生成器 family，跨 generator 对比有潜在 favor-DeepSeek 风险）。
- 解析：`parse_hy41_generation.py` → `answer_hy41_results.json`；`build_hy41_gen_judge_prompts.py` + judge API → `answer_hy41_judge_reply_1..8.md`；`eval_hy41_generation_judge.py` → `answer_hy41_judge_results.json`；64/64 JID 无缺失。

## 结果（n=16/arm）
| arm | abstain（机械） | invalid citations | correctness mean / median | faithfulness | citation | context_suff true | abstain_appropriate true | mean chars |
|---|---:|---:|---|---|---|---:|---:|---:|
| oracle | 0% | 0 | 2.625 / 3.0 | 2.000 | 2.000 | 100% | 100% | 104.6 |
| retrieved | 18.75% (3/16) | 0 | 2.188 / 3.0 | 2.000 | 1.938 | 68.75% | 87.5% | 102.8 |
| N1 parametric | 100% (16/16) | 0 | 0.375 / 0.0 | N/A | N/A | 0% | 75.0% | 60.5 |
| N2 strict | 100% (16/16) | 0 | 0.000 / 0.0 | N/A | N/A | 0% | 100% | 51.4 |

配对 correctness（按 query 16 对，描述性）：
| 对比 | mean diff | median | better/worse/tie |
|---|---:|---:|---|
| N1 − oracle | −2.250 | −2.0 | 0/16/0 |
| N1 − retrieved | −1.812 | −2.0 | 0/14/2 |
| retrieved − oracle | −0.438 | 0.0 | 2/6/8 |
| N2 − oracle | −2.625 | −3.0 | 0/16/0 |

与 DeepSeek 生成器（同 DeepSeek judge，新统一 rubric）逐 query 对比：
| arm | Hy4.1 − DeepSeek mean | better/worse/tie |
|---|---:|---|
| oracle | +0.062 | 2/1/13 |
| retrieved | +0.062 | 1/0/15 |
| parametric | +0.125 | 2/0/14 |
| strict | 0.000 | 0/0/16 |

## 解释与限制
- Hy4.1 flash 生成器复现了与 DeepSeek 生成器相同的定性模式：无检索两臂均 16/16 abstain/correctness .375/0，oracle 2.625、retrieved 2.188，oracle 高于 retrieved（−0.438），N1 远低于 oracle/retrieved（−2.250/−1.812）；与同 judge 下 DeepSeek 生成器的逐 query 差异很小（13–16 ties，mean 差 ≤.125）。
- 这支持“生成器家族替换下 no-retrieval/检索证据敏感模式描述性保持”的敏感性分析；但 **n=16、DeepSeek judge 与旧 generator 同 family（跨 generator 对比有偏）、共享 rubric、无 human κ、非显著/非确认**；不能写 answer accuracy、显著、确认性、人类对齐、跨 corpus/生产提升。
- N1 允许 parametric 非纯 context 消融；N2 才严格空上下文；N1/N2 16/16 abstain 只说明这些私有文档题无参数化 recall（模型自述不知）。
- 旧 q_oracle 抓取异常已重试；最终 8 文件标签/IDs 核验通过。

## 产物
- `answer_hy41_*.md`、`answer_hy41_results.json`、`answer_hy41_q_oracle_retry.md`
- `parse_hy41_generation.py`、`build_hy41_gen_judge_prompts.py`、`answer_hy41_judge_prompt_1..8.md`、`answer_hy41_judge_reply_1..8.md`、`eval_hy41_generation_judge.py`、`answer_hy41_judge_results.json`
