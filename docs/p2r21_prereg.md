# P2R-21 预注册：context-aware rubric 重评 P2R-17C 五臂（2026-12-28）

> 依据 `advisor_reply_p2r21.md`、`worker_p2r21_design_audit.md`、`worker_p2r21_stats_audit.md`。**本 prereg + preflight + manifest_pre 落盘后才调用 judge。** 不改旧 answers/results；P2R-17C/18B/19/20 只读。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="context_aware_answer_layer_arm_reevaluation"`；`blind_to_trigger_evidence=false`；`p2r20_result_visible=true`；`design_origin="post_hoc_after_p2r20_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 120 items = 5 臂（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）×24 pids（同一 P2R-10 bank；24 queries×5 answers，非独立）。冻结：
  - answers `p2r17c_answers.json`；contexts `p2r17_contexts.json`；gold/queries `p2r10_bank.json`；批次/JID `p2r17c_judge_batches.json`（10×12 平衡不完全设计，J001–J120，每 batch 12 unique pid、每臂 2–3、每 pid 跨 5 批遍历 5 臂；沿用原顺序与 JID）；旧 Hy4.1 分数 `p2r17c_judge_results.json`（H0）。
  - context 逐项核对与 `p2r17c_gen_prompts/` 实际生成 ref 一致（120/120）：NO_CONTEXT=[]（未提供 context）；BASE5/RERANK5/FUSE5 各 5 chunks（实际字符见 `p2r21_preflight.json`）；ORACLE2 2 chunks。
- 角色限制：generator/bank author DeepSeek v4 flash；DeepSeek judge 与其同模型（非独立），经 API（`_ask_advisor.py --domain other`，默认温度/top_p，max_tokens=32000，无 seed，API 默认非确定性）；Hy4.1 flash 经 WorkBuddy（与 bank clean gate 同家族）；gold_answer 为 LLM 作者答案；非 human gold；arm-label blind（隐藏臂/旧分/旧理由）但 context 长度/空/块数暴露臂（非真盲）；无 p/CI/bootstrap；不是 answer accuracy。
- 批次决策：保留 P2R-17C 原 10×12 批（实测 context-aware prompt JSON 23.4–27.3k chars，最大 27.3k，低于 P2R-20 H3 已跑通的 ~30k；避免 H0/H1 批组成混杂）；advisor 建议的 20×6 不采用，理由记录于此。

## 1. 条件与 rubric
- **H0**：P2R-17C Hy4.1 reference-only + 旧 rubric（冻结）。**H1**：Hy4.1 context + 明确化 rubric（10 calls）。
- **D0**：DeepSeek reference-only + 旧 rubric（10 calls，复用 `p2r17c_judge_prompts/p2r17c_judge_prompt_{bi}.md`）。**D2**：DeepSeek context + 旧 rubric 字面（10 calls；输入加 context，保留旧三档/旧 `hallucinated_or_unsupported` 字面，并加空 context 说明）。**D1**：DeepSeek context + 明确化 rubric（10 calls；与 H1 同 prompt 文本）。
- 同批/JID/顺序：每条件 10 calls，每批 1 call；prompt JSON 键序固定 `jid, question, gold_answer, context, candidate_answer`；context 原文逐块不截断、不改序、无 chunk/doc 标签；无 arm/旧分/旧理由标签。
- 明确化 rubric（与 P2R-20 C3 同规则，另加空 context 句）：
  - score=2：覆盖两侧核心结论与关键差异/关系，与 gold_answer 等价；允许 given context 支持且不与 gold_answer 矛盾的额外细节；无实质性编造或矛盾。
  - score=1：只覆盖一侧、遗漏关键差异或重要限定，或含少量 given context 与 gold_answer 均不支持的附加说法但核心方向未错；无实质性矛盾。
  - score=0：比较方向/结论错误、与 gold_answer 或 given context 矛盾、编造 given context 与 gold_answer 均不支持的事实/数字/名称、无关、明确拒答或空白。
  - hallucinated_or_unsupported：仅当 given context 与 gold_answer 均不支持或与二者之一矛盾；given context 支持的细节即使 gold 未提及不计；同义改写/合理概括不算。
  - gold–context 冲突：细节被 context 支持但不见于/不同于 gold 不记 hallucination；score 以核心结论是否与 gold 等价为主，reason 注明冲突。
  - missing_key_points：只列 gold_answer 中缺失的关键点。空 context 句：`若 given context 为空，表示生成时未提供参考上下文；仅按 gold_answer 判断，不假定外部知识。`
- 技术失败（空/截断/JSON parse/缺 jid/顺序不符/非 8 字段/模型头或页脚不符）同 prompt 重试 1 次；第二次仍失败 → **Stop**，不补判、不分析部分、记录 JID 与错误。

## 2. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary P1（context-aware 下各臂）**：H1 与 D1 分别报告 5 臂 score 2/1/0、mean、子字段（both/diff/halluc/refusal，n=24/臂）；同 judge 配对臂间转移（同 pid 的 BASE5→RERANK5、BASE5→FUSE5、RERANK5→FUSE5、BASE5→ORACLE2、FUSE5→ORACLE2、NO_CONTEXT→BASE5）improved/same/worse 与 mean Δ（分母 24）；H1 与 H0 并列旧值。
- **Primary P2（同 judge 内 context 条件迁移）**：D0→D2（context 可见，旧 rubric）、D2→D1（rubric 明确化，context 已给）、D0→D1（joint）与 H0→H1（joint）的 120 items 3×3 迁移/升同降/按臂分解；D2 vs D1 逐项 score 相同数。
- **Secondary**：H1 vs D1（n=120）exact/adjacent/direction(2 vs<2)/direction(≥1)/3×3/QWK（二次、线性、无权；并列 marginals）；coverage all@5 × score2 2×2（仅 context 四臂；NO_CONTEXT N/A；仅本样本描述）；按臂分母 24/24；逐题表 `p2r21_results.json` 的 item_scores。
- **敏感性（仅描述）**：剔除 ORACLE2（仅 5-chunk 四臂含 NO_CONTEXT 或仅 BASE/RERANK/FUSE）；剔除 NO_CONTEXT（四检索臂）；QWK 线性/无权；NO_CONTEXT 单独列；不事后改分母/不插补。
- 不报 p/CI/bootstrap/显著性；不选 best；不合并两 judge 为真值；不 pool 到其他轮。

## 3. Stop / 不能说的话
- Stop：hash/answers/context/批次/jid 不符；context 与生成 ref 不一致；prompt 含 arm/旧分/旧理由；任一 call 缺失/parse fail/重试后仍失败；事后改 prompt/rubric/items/model/批次/权重/分母；protected 改动。
- 不能说的话：answer accuracy/准确率/正确率/事实正确；因果/确认/验证/证明/复现/独立；原判错/更准/更公平/偏见或假幻觉已消除；臂提升/排序/RERANK 或 FUSE 提升质量/ORACLE2 可部署/等预算/上界/等量；all@5 必要/充分；长度因果；一致=正确/校准；显著/p/CI/bootstrap；泛化/代表性；真盲/human gold；n=120 独立；`confirmatory_supported=0`。
