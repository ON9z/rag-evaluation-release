# P2R-23 预注册：P2R-16 未入 bank 的 8 条查询的 answer-layer 操作检查点（2026-12-29）

> 依据 `advisor_reply_p2r23.md`、`worker_p2r23_design_audit.md`、`worker_p2r23_stats_audit.md`。**本 prereg + gen preflight/manifest_pre 落盘后才调用生成；judge preflight/manifest_pre 落盘后才调用 judge。** 不改 P2R-16/17C/21/22 冻结数据。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="p2r16_excluded_answer_layer_checkpoint_n8"`；`blind_to_trigger_evidence=false`；`p2r16_result_visible=true`；`p2r21_result_visible=true`；`p2r22_result_visible=true`；`design_origin="post_hoc_after_p2r22_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 查询：P2R-16 的 8 条未入 P2R-10 bank 的 clean 查询 HQ32, HQ33, HQ34, HQ35, HQ36, HQ38, HQ39, HQ40（来自 clean32−bank24；同 corpus/author；16 units/16 docs；2 个 multi-acceptable HQ35-A[1026,1027]、HQ40-A[785,786]；与 bank 1 doc 重叠 arxiv:2509.14297 且 chunk 632 与 bank HQ10-B acceptable 同；5/8 topic 共享；非盲、非独立）。**不称独立 held-out/验证。**
- 五臂×8=40 答案：NO_CONTEXT / BASE5 / RERANK5 / FUSE5 / ORACLE2(first)。
  - BASE5/RERANK5/FUSE5 contexts = `p2r16_results.json` 的 `rows[arm][pid].top5_ids`（0-based internal ids；按 `chunks[id-1]` 取 heading+text，与生成器实际 ref 一致，逐项记录 chars）；ORACLE2(first) = 每 unit `acceptable[0]` 的 chunk（A+B 共 2 chunks；HQ35/HQ40 备选 acceptable 不换入，披露为限制）。
  - 生成：DeepSeek v4 flash API（`_ask_advisor.py --domain other`，默认参数，max_tokens=32000；与 P2R-17C 同款安全 prompt；NO_CONTEXT 无 ref；JSON `[{"pid","answer"}]`）；按实际 top5 docs/chunks 冲突分 per-arm 批（cap=4/6；每臂 2 批×4 项；`p2r23_gen_batches.json`）；生成答案暴露词扫描（禁词表：材料/passages/passage/检索/系统提示/未提供）应为 0/8 per arm；技术失败同 prompt 重试 1 次，仍失败 → Stop。
  - 生成方差未测（每臂仅 1 次生成）；D1×3 只重判同一批答案。
- Judge：context-aware 明确化 rubric（与 P2R-21 `ctx_new` 同文本同规则：gold 外细节若被 given context 支持且不矛盾不算 hallucination；gold–context 冲突不记 hallucination、score 以 gold 核心为准；8 字段 schema）。DeepSeek D1 3 次重复（30 calls）；Hy4.1 H1 2 次重复（20 calls；P2R-22 显示 H1 单次 run 变动大，故至少两次仅报成对一致性，不称稳定）。
- 判分批次设计：10 批×4 项（`p2r23_judge_batches.json`，L001–L040，seed 20261254）：两组 pids（前4/后4），每组 5 轮，每批 4 unique pid、4 distinct arms（j=0..3, arm=(j+k)%5）；每 pid 跨 5 批遍历 5 臂；每臂总 8；批内顺序与 JID 随机化（seed 20261254）；所有 judge run 共用同一 JID/批/顺序。无 arm/旧分标签；context 长度/空/块数暴露臂（非盲）。
- 角色限制：generator DeepSeek；gold 来自 P2R-10 作者答案（DeepSeek 家族）；D1 judge 与 generator/gold 同模型家族（同模型自评，非独立）；Hy4.1 WorkBuddy 与 clean gate 同家族；无 human、无第三家族；ORACLE2(first) 2 chunks vs top5 5 chunks 不等量；n=40=8 pid×5 臂（非独立）。

## 1. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary P1（context-aware 下各臂，D1 三次 run 为主）**：每 run 及合并并列（不平均）报告 5 臂 score 2/1/0、mean（n=8/臂）；同 pid 配对臂间转移（BASE5→RERANK5、BASE5→FUSE5、RERANK5→FUSE5、BASE5→ORACLE2、FUSE5→ORACLE2、NO_CONTEXT→BASE5；n=8）improved/same/worse、mean Δ；D1 三次 run 间 exact/adjacent/direction/QWK（3×3/marginals/线性/无权）与 score2 counts 范围。
- **Primary P2（H1 两次 run，仅描述）**：H1a/H1b 各臂 score2/1/0、mean、配对臂间转移；H1a vs H1b exact/adjacent/direction/QWK（n=40；成对重测只报观测，不称稳定）；与 D1 三次 run 并列。
- **Secondary**：H1 vs D1 跨 run 一致（exact/adjacent/direction/QWK；仅描述）；coverage all@5 × score2 2×2（仅 BASE/RERANK/FUSE，n=8；NO_CONTEXT N/A；ORACLE2 cov=1 构造 8/8，cov0 格空，仅“任一 acceptable”覆盖）；与 P2R-21 bank24 的 D1/H1 结果仅并列不 pool；逐题表 `p2r23_results.json` 的 item_scores。
- **敏感性（仅描述，预列）**：剔除 NO_CONTEXT；剔除 ORACLE2（仅 5-chunk 三臂）；剔除 HQ34（唯一 bank doc 重叠；且 P2R-16 F2 唯一 worse 项）；仅 3 个新 topic（HQ33,36,40）；逐 pid 留一（仅列 score2 counts 变化，n=7）；同集合异序（HQ35 RERANK=FUSE、HQ36 BASE=FUSE）逐条标注；不事后改分母/不插补。
- 不报 p/CI/bootstrap/显著性；不选 best；不合并两 judge 为真值；不 pool 到 P2R-21/其他轮。

## 2. Stop / 措辞
- 执行 Stop：hash/answers/context/批次/JID 不符；context 与生成 ref 不一致或截断；prompt 含 arm/旧分/旧理由；生成或 judge 任一 call 缺失/parse fail/模型头或页脚不符/重试后仍失败；批平衡失败；事后改 prompt/rubric/items/批次/权重/分母；protected 改动。
- 主张 Stop：若结果被写成验证/确认/独立/泛化/accuracy/因果/排序/提升，停止该措辞；若 QWK 与 exact 反向或 marginals 漂移，撤回“一致/稳定”类措辞。
- 不能说的话：answer accuracy/准确率/正确率/事实正确；验证/确认/证明/复现/独立/held-out/盲/泛化；因果/归因/提升/优于/有效/修复/排序；稳定/可靠/效度/校准/更准/更公平；ORACLE2 上界/可部署/同预算/等量；all@5 必要/充分（一般性）；显著/p/CI/bootstrap；真盲/human gold；n=40 或 n=8 独立；生成方差已测；`confirmatory_supported=0`。
