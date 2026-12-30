# P2R-19 预注册：第二 judge 家族（DeepSeek v4 flash）对 P2R-18B 48 items 的评分一致性诊断（2026-12-28）

> 依据 `advisor_reply_p2r19.md`、`advisor_reply_p2r18b.md`。**本 prereg + preflight + manifest_pre 落盘后才调用 judge API。** 不改旧 answers/results；P2R-18B 结果只读。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="second_judge_family_reliability_diagnostic"`；`blind_to_trigger_evidence=false`；`p2r18b_result_visible=true`；`design_origin="post_hoc_after_p2r18b_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 48 items = ORACLE2 24 + ORACLE_DOCS 24（同一 P2R-10 bank 24 queries 每 query 两臂；非 48 独立观测）。复用冻结 items：
  - queries/gold：`p2r10_bank.json`（24 queries，gold_answer）；ORACLE2 answers `p2r17c_answers.json`（sha `54d564fe…`）；ORACLE_DOCS answers `p2r18_answers_docs.json`（sha `db683ed2…`）。
  - Hy4.1 judge scores：`p2r18b_judge_results` 等（48 items；见 `p2r18b_results.json`、`p2r18b_judge_batches.json`、`p2r18b_jid_map.json`）。
- 第二 judge：**DeepSeek v4 flash API**（`_ask_advisor.py --domain other`；model `deepseek-v4-flash`；API 默认 temperature/top_p（不显式设，记录 finish_reason/model 标识）；max_tokens=32000；无 seed 参数可用/未设，披露为 API 默认非确定性）；**与 generator/bank author 同模型，非生成独立 judge**；与 Hy4.1 是不同模型家族但仅作第二 LLM judge；非 human gold。
- 角色限制：generator 与 bank author DeepSeek v4 flash；Hy4.1（第一 judge）与 bank clean gate 同家族；gold_answer LLM 作者答案；n=24 paired queries（48 items 非独立）；arm-label blind（judge 不知道 arm/generator/retrieval；非真盲）；ORACLE_DOCS/ORACLE2 不等量（8–11 chunks/3383–5168 chars vs 2/~1155 chars）；无 p/CI/bootstrap/显著性；不是 answer accuracy/human gold。

## 1. Judge 协议（与 P2R-18B 同 items/同批设计/同 rubric）
- 复用 `p2r18b_judge_batches.json`（8 batches×6：每 batch 6 unique pid、3 each arm、无同题双臂同批、48 对全覆盖）与 `p2r18b_jid_map.json`（K001–K048），batch 内顺序同；DeepSeek 只看 `jid/question/gold_answer/candidate_answer`（无 arm/generator/retrieval 标签）。
- 固定 prompt `p2r19_judge_prompt_*.md`（与 P2R-18B 同 rubric/D3/8 字段：`jid, score 0/1/2, both_sides, difference_correct, hallucinated_or_unsupported, refusal_or_empty, missing_key_points, reason`）；8 calls（每 batch 1 次）。
- 技术失败（空/截断/JSON parse/缺 jid/模型标识非 deepseek-v4-flash）同 prompt 重试一次；第二次仍失败 → Stop，不补判、不分析部分。记录 model/finish_reason/headers/raw reply/hash。
- 预检/运行前 manifest_pre：answers/bank/gold/judge batches/jid map/prompts/hashes；prompt 无 arm 标签；protected hashes；输出仅 `p2r19_*`。

## 2. 主/次分析（精确；无 p/CI/bootstrap）
- **Primary（测量一致性）**：Hy4.1（P2R-18B）vs DeepSeek（P2R-19）在 48 个相同 items 上的 score 3×3 列联表；exact agreement（48/48 中同 score）、adjacent agreement（|diff|≤1）、direction agreement（score=2 vs <2）；**描述性 QWK**（quadratic weighted kappa，按 3 档线性权重，公式 `κ_w=1−Σ w_ij O_ij / Σ w_ij E_ij`，w_ij=(i−j)^2/4；仅描述，无 CI/p）。按 item（48，非独立）与按 query 的 24 对（每 query 两臂）报告；不称“正确/一致=正确”。
- **Secondary**：DeepSeek judge 下 ORACLE2/ORACLE_DOCS 的 score 2/1/0 counts、mean score、子字段；配对 3×3（ORACLE2→ORACLE_DOCS score）与 score2 diff、improved/same/worse pids；与 Hy4.1 结果（同 48 items）并列：两 judge 给 ORACLE_DOCS−ORACLE2 的 score2 差是否同号（仅描述 direction；不称支持/验证）；逐 item 分歧表（Hy4.1 score, DeepSeek score, arm, pid, reasons）。
- 不报 p/CI/bootstrap/显著性；不选 best；不合并两 judge 为“真值”。

## 3. Stop/不能说的话
- Stop：answers/bank/gold/jid/batch/hash 不符；prompt 含 arm 标签；任一 call 缺失/parse fail/重试后仍失败；任何事后改 prompt/rubric/items/model/批次/权重；protected 改动；日志不全。
- 不能说：answer accuracy/准确率/human gold/独立 judge/独立验证/因果/confirmatory；一致=正确；方向同号=支持/验证/可泛化；显著/p/CI/bootstrap；ORACLE_DOCS 可部署/等预算/上界；all@5 必要/充分；score<2=真实错误；n=48 独立；`confirmatory_supported=0`。
