# Gate D v3.2：human-perspective rubric paired 审计（2026-12-24）

> 背景：用户明确要求转达顾问“**目前人工就是差，比不过 LLM**”，要么在 prompt 加人的视角；顾问 `advisor_reply_rag_human_weak.md` 接受修订：human calibration 不再作为 Gate D 唯一前置，但“以人的视角”必须是可审计 rubric 干预（非 persona/severity 词），并需预注册/版本化/paired sensitivity。旧 v3.1 `frozen_no_confirmatory` 保留；本报告是 v3.2 Gate D 审计，不覆盖旧结果。

## Gate D v3.2 协议（已写入 `definitions_spec.md` §10 / `answer_eval_rubric_v3_2.md`）
- D0 旧/新 rubric 同批 paired 报告，不覆盖；D1 primary panel 至少 3 个独立模型家族且排除 generator 同家族（DeepSeek judge 仅 secondary）；若不足则写 limited；D2 JID 盲化、顺序随机/平衡、不给 arm/generator/其他 judge 分数；D3 rubric 操作化（人类视角=合格非专家用户信息需求，由事实清单+rubric 定义；不因长度/语气/自信/引用数量/模型来源加减分；逐条 supported/unsupported/uncertain/not addressed）；D4 报告 pairwise QWK/ICC/κ、分数分布、item disagreement、leave-one-judge-out、旧 vs 新 rubric、顺序敏感性；预注册 QWK≥0.80 且 LOTO 不翻转 arm rank；D5 人工仅外部 audit/bound，不作为唯一否决 gate；D6 通过也只允许“LLM-panel-mediated conditional diagnostic evidence”，不得称 human-calibrated/confirmatory。
- 禁止的全局 severity 词已列入 rubric：宽容/大致正确/有用就行/整体印象/给部分分/critical expert-style 等；改用分数档锚点+事实清单。

## 本次执行
- 数据：同一 64 items（16 queries×4 arms: oracle/retrieved/N1 parametric/N2 strict；JIDs J01–J64 与旧 no-retrieval 诊断一致，允许 paired item-level 对比）。
- 新 rubric 文件 `answer_eval_rubric_v3_2.md`；8 个 `answer_judge_v32_prompt_1..8.md`（同 rubrics 文本、同 JID 映射）。
- Judge：
  - **Hy4.1 flash**（WorkBuddy UI，用户指定；8/8 文件含 Hy4.1 flash 标签；batch1 首次失败/空，retry 成功；64/64 JID 无缺失）。
  - **DeepSeek deepseek-v4-flash API**（secondary; 与旧 generator 同 family；`--allow-peak`；64/64 JID）。
  - 旧 rubric 结果保留：DeepSeek、MiniMax-M4（独立 family）、Hy4.1 flash 旧 rubric；旧 rubric primary 独立 family=2（MiniMax/Hy4.1），v3.2 独立 family=1（Hy4.1；DeepSeek 同 generator family 仅 secondary）。

## 结果（correctness mean；n=16/arm）
| judge / rubric | oracle | retrieved | parametric N1 | strict N2 | context_suff true（oracle/retrieved） | rank order |
|---|---:|---:|---:|---:|---|---|
| DeepSeek v2 old | 2.562 | 2.125 | 0.250 | 0.000 | 100 / 68.75 | oracle>retrieved>N1>N2 |
| MiniMax-M4 v2 old | 2.688 | 2.188 | 0.250 | 0.000 | 100 / 68.75 | oracle>retrieved>N1>N2 |
| Hy4.1 flash v2 old | 2.562 | 2.000 | 0.250 | 0.000 | 100 / 75.0 | oracle>retrieved>N1>N2 |
| **Hy4.1 flash v3.2 human-perspective** | **2.500** | **2.062** | **0.250** | **0.000** | 100 / 68.75 | **oracle>retrieved>N1>N2** |
| DeepSeek v3.2 (secondary; same family) | 2.688 | 2.188 | 0.250 | 0.000 | 100 / 68.75 | oracle>retrieved>N1>N2 |

Paired 旧 vs v3.2（同 judge、同 64 items）：
- Hy4.1 flash：old mean 1.203 → new 1.203，mean diff 0.000；exact 62/64、within1 64/64、QWK **0.9898**；better/worse/tie = 1/1/62。
- DeepSeek：old 1.234 → new 1.281，+0.047；exact 61/64、within1 64/64、QWK **0.9860**；better/worse/tie = 3/0/61。
- 所有 judge/rubric 的 arm 排序完全一致（oracle > retrieved > parametric > strict），无 rank flip；无 severity 方向翻转；N1/N2 16/16 abstain 在机械检查中保持。

## 解释与限制（必须保留）
- 结果：在无可靠人工评分约束下，按顾问修订的 Gate D v3.2，用操作化 human-perspective rubric 做 paired 审计；**旧/新 rubric 排序一致、QWK .986–.990、无 rank flip**，no-retrieval/evidence sensitivity 诊断在 rubric 替换下描述性保持。
- **Gate D 状态：limited / not full pass**：v3.2 新 rubric 只有 **1 个独立 generator-family judge（Hy4.1 flash）** + DeepSeek 同 generator-family secondary；旧 rubric 独立 family 2（MiniMax/Hy4.1），仍 <3；无 human κ/锚点。按 D1/D4 不能称 full Gate D pass；`confirmatory_supported=0`、`status=frozen_no_confirmatory` 不变。
- “以人的视角”被限定为 rubric 操作化（事实清单、分项锚点、不看长度/语气/模型来源、不脑补），不是宽容或 severity 词；共享 rubric/同输入 common-mode、LLM-LLM consensus、n=16、无人类构念效度仍是硬限制。
- 不能写 human-calibrated、human-equivalent、gold、confirmatory、显著、answer accuracy、跨 corpus/生产推广。

## 产物
- `answer_eval_rubric_v3_2.md`、`build_judge_v32_prompts.py`、`answer_judge_v32_prompt_1..8.md`
- `answer_judge_v32_hy41_reply_1_retry.md` + `_2..8.md`（Hy4.1 flash；64/64 JID）
- `answer_judge_v32_deepseek_reply_1..8.md`（DeepSeek secondary；64/64 JID）
- `eval_gate_d_v32.py`、`gate_d_v32_results.json`
- 顾问：`advisor_prompt_rag_human_weak.md` / `advisor_reply_rag_human_weak.md`
