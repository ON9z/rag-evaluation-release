# P2R-20 预注册：context-aware judge rubric 校准诊断（含 context-only 与旧 prompt 重测；2026-12-28）

> 依据 `advisor_reply_p2r20.md`、`worker_p2r20_design_audit.md`、`worker_p2r20_stats_audit.md`。**本 prereg + preflight + manifest_pre 落盘后才调用 judge API/WorkBuddy。** 不改旧 answers/results；P2R-18B/P2R-19 只读。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露与动机（事后）
- `design_label="context_aware_judge_rubric_calibration_diagnostic"`；`blind_to_trigger_evidence=false`；`p2r19_result_visible=true`；`design_origin="post_hoc_after_p2r19_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 48 items = ORACLE2 24 + ORACLE_DOCS 24（24 queries×2 臂；非 48 独立观测）。冻结：
  - queries/gold `p2r10_bank.json`；ORACLE2 answers `p2r17c_answers.json`；ORACLE_DOCS answers `p2r18_answers_docs.json`。
  - 生成时真实上下文：ORACLE2 = `p2r17_contexts.json[p]["ORACLE2"]["passages"]`（2 chunks；1104–1190 chars）；ORACLE_DOCS = `p2r18_contexts.json[p]["passages"]`（8–11 chunks；3390–5178 chars）。逐项核对与对应生成 prompt 的 ref 一致。
  - P2R-18B Hy4.1 原判：`p2r18b_results.json`（C0-H）；P2R-19 DeepSeek 原判：`p2r19_results.json` + `p2r19_judge_reply_1..8.md`（C0-D）。
  - 同批/jid：`p2r18b_judge_batches.json`（8 batches×6：6 unique pid、每臂3、无同题双臂同批）与 `p2r18b_jid_map.json`（K001–K048），batch 内顺序同。
- 动机（事后观察，未核为结论）：P2R-19 原 judge prompt 只给 question+gold_answer+candidate_answer，不给上下文；14 分歧中 9 条 Hy4.1=2→DeepSeek=0，DeepSeek reason 多为“gold 不支持的额外细节/hallucination”；抽查显示多条被罚细节可在生成上下文找到依据（如 QLoRA=Quantized Low-Rank Adaptation、冻结检索键/正交惩罚、multimodal/cross-modal）。本实验检验：补充上下文并明文化规则后，两 judge 评分/分歧的描述性变化。
- 角色限制：generator/bank author DeepSeek v4 flash；DeepSeek judge 与 generator 同模型（非独立），经 API（`_ask_advisor.py --domain other`，默认温度/top_p，max_tokens=32000，无 seed，API 默认非确定性）；Hy4.1 flash 经 WorkBuddy 网页（与 bank clean gate 同家族）；gold_answer 为 LLM 作者答案；非 human gold；arm-label blind（隐藏臂/生成器/旧分/旧理由），但上下文长度与结构可暴露臂（非真盲）；ORACLE2⊂ORACLE_DOCS 且不等量；无 p/CI/bootstrap；不是 answer accuracy。

## 1. 条件（不完全 2×2×family）
- **C0（冻结原判）**：reference-only + 旧 rubric（P2R-18B Hy4.1、P2R-19 DeepSeek）。
- **C1（旧 prompt 重测，仅 DeepSeek）**：reference-only + 旧 rubric，8 calls；度量 API/同 prompt 抖动（对照 C0-D）。
- **C2（context + 旧 rubric，仅 DeepSeek）**：8 calls；prompt 给 question/gold_answer/context/candidate_answer，但保留旧 rubric 字面（“编造 gold 没有的事实/数字/名称”）；检验“仅给上下文、不改规则”下的迁移。
- **C3（context + 明确化 rubric，两家族）**：DeepSeek 8 calls + Hy4.1 8 calls；给同一上下文与明确化规则；**两家族使用完全相同 prompt 文本**（仅输出调用通道不同）。
- 披露：Hy4.1 只有 C0/C3；DeepSeek 有 C0/C1/C2/C3。C3 相对 C2 只改规则；C2 相对 C0 只改上下文可见性（但 prompt 增加 context 字段与“依据 context”说明，属于“上下文可见”整体干预）。C3 相对 C0 同时改上下文与规则；不能把 C0→C3 差归因于单一成分。家族×通道（DeepSeek API vs Hy4.1 WorkBuddy）混淆不可分解。

## 2. Judge prompt（冻结）
- C3/C2 每项 JSON 键与顺序固定：`jid, question, gold_answer, context (list[str], 原文逐块，不截断、不改序、不加 chunk/doc 标签), candidate_answer`。无 arm/generator/旧分/旧理由/分歧标识。
- C3 rubric（8 字段同 P2R-19 输出 schema；`reason<=60字`）：
  - score=2（correct）：同时覆盖两侧核心结论与关键差异/关系，与 gold_answer 等价；允许含 given context 支持且不与 gold_answer 矛盾的额外细节；无实质性编造或矛盾。
  - score=1（partial）：只覆盖一侧、遗漏关键差异或重要限定，或含少量 given context 与 gold_answer 均不支持的附加说法但核心方向未错；无实质性矛盾。
  - score=0（wrong/refusal/empty）：比较方向/结论错误、与 gold_answer 或 given context 矛盾、编造 given context 与 gold_answer 均不支持的事实/数字/名称、无关、明确拒答或空白。
  - `hallucinated_or_unsupported`：仅当含 given context 与 gold_answer 均不支持的实质性事实/数字/名称，或与二者之一矛盾；context 支持的细节即使 gold_answer 未提及也不计；同义改写/合理概括不算。
  - gold–context 冲突：candidate 细节被 context 支持但不见于/不同于 gold，不记为 hallucination；score 以核心结论是否与 gold 等价为主，并在 reason 注明冲突。
  - `missing_key_points`：只列 gold_answer 中缺失的关键点（不列 gold 外细节）。
  - D3 约束：不要根据答案长度、语气、自信程度、引用数量、模型/系统来源评分；只按语义内容与 gold/context 对照。
- C2 保留 P2R-19 旧 rubric 三档与旧 `hallucinated_or_unsupported` 定义，只把输入说明改为“依据 question、gold_answer、given context 与 candidate_answer 判分”，并附 context 字段。
- C1 = P2R-19 原 prompt 逐字节复用（`p2r19_judge_prompts/p2r19_judge_{bi}.md`）。
- 调用：DeepSeek 每 batch 1 call（`_ask_advisor.py --domain other --max-tokens 32000`），C1/C2/C3 各 8 calls = 24 calls；Hy4.1 每 batch 1 call（`wb_send_prompt.py --model hy4flash --max-wait 300 --must-contain <首 jid>`）8 calls。技术失败（空/截断/JSON parse/缺 jid/顺序不符/非 8 字段/模型头或页脚不符）同 prompt 重试 1 次；第二次仍失败 → **Stop**，不补判、不分析部分。记录 model/finish/日期/raw/hash。

## 3. 主/次分析（精确；无 p/CI/bootstrap）
- **Primary P1（C3 两家族一致性）**：H_C3 vs D_C3 48 items 的 score 3×3、exact/adjacent(|diff|≤1)/direction(score=2 vs <2)、描述性 QWK（二次权 w=(i−j)²/4，`κ_w=1−ΣwO/ΣwE`；线性/无权为敏感性）；与 C0 原值 exact 34/48=70.83%、QWK 0.4079 作数值并列（不设显著性、不称改善）。
- **Primary P2（各 judge C0→C3 迁移）**：D0→D_C3、H0→H_C3 的 3×3 迁移、improved/same/worse（按 score 大小）；并以 D0→D_C1（重复抖动参照）、D0→D_C2（context-only）、D_C2→D_C3（规则明确化）分解 DeepSeek 路径；全部 exact counts。
- **Secondary**：各条件（D0/D_C1/D_C2/D_C3/H0/H_C3）下 ORACLE2 与 ORACLE_DOCS 的 score 2/1/0 counts、mean、子字段（both/diff/halluc/refusal）；配对 ORACLE2→ORACLE_DOCS 3×3、score2 diff、improved/same/worse pids；两 judge 在 C3 下 DOCS−ORACLE2 差是否同号（仅描述）；14 条原分歧逐条在各条件 score 迁移；9 条原 2→0 列表及 C1/C2/C3 下是否仍 0；原 48 中 C3 score 迁移逐条附表。
- **事后补充（仅描述）**：对 14 分歧项中 DeepSeek=0 的 11 条（9 条 2→0 + 2 条 1→0）用固定关键词表检查争议细节是否出现在各自 context（literal hit/未命中），统计命中数；只作机制线索，不作因果。
- 敏感性（描述）：QWK 线性/无权；direction 定义 ≥1 vs <1；按臂分列 24/24；剔除 batch5/6 共享 doc 项（HQ16/HQ20）；不插补。
- 不报 p/CI/bootstrap/显著性；不选 best；不合并两 judge 为真值；不 pool 到其他轮。

## 4. Stop / 不能说的话
- Stop：hash/answers/context/批次/jid 不符；context 与生成 ref 不一致或截断；prompt 含 arm/旧分/旧理由；任一 call 缺失/parse fail/重试后仍失败；事后改 prompt/rubric/items/model/批次/权重/分母；protected 改动。
- 不能说的话：answer accuracy/准确率/正确率；因果/确认/验证/证明/复现/独立；校准/更公平/更准/偏见已消除/假幻觉已消除/原判错/严格性已证实；agreement 提高=质量提高；DOCS 更优/可部署/等预算/上界；显著/p/CI/bootstrap；泛化/代表性；真盲；gold 标准；context 支持=事实正确；score<2=真实错误；n=48 独立；`confirmatory_supported=0`。
