# P2R-25 预注册：P2R-24 新 doc bank 的 answer-layer 操作检查点（2026-12-29）

> 依据 `advisor_reply_p2r25.md`、`worker_p2r25_design_audit.md`、`worker_p2r25_stats_audit.md`。**本 prereg + gen preflight/manifest_pre 落盘后才生成；judge preflight/manifest_pre 落盘后才判分。** 不改 P2R-24 冻结数据。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="p2r24_newdoc_answer_layer_checkpoint_n10"`；`blind_to_trigger_evidence=false`；`p2r24_result_visible=true`；`p2r21_result_visible=true`；`p2r23c_result_visible=true`；`design_origin="post_hoc_after_p2r24_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 查询：P2R-24 的 10 条 clean eligible 查询（P2R24C003,004,009,010,011,012,013,014,015,016；32 新 docs 未入旧 bank/pairs40；作者 Hy4.1 WorkBuddy；quote 唯一 acceptable chunk 20/20；DeepSeek audit 10/10 PASS；DeepSeek 译 EN）；gold answer = P2R-24 Hy4.1 作者答案（与 DeepSeek generator 不同家族）。
- 五臂×10=50 答案：NO_CONTEXT / BASE5 / RERANK5 / FUSE5 / ORACLE2。contexts：BASE5/RERANK5/FUSE5 = `p2r24_retrieval_raw.json` 对应臂 top5 chunks 的 heading+text，**每个 pid 用固定 seed 20261257 洗牌 chunk 顺序（同集合同序；NO_CONTEXT 真为空；ORACLE2=每 unit 唯一 acceptable chunk，2 chunks，同样洗牌）**；逐项记录 ids/chars；无臂/旧分标签。ORACLE2 为构造 cov=1 参照（2 chunks/约 0.7–1.2k chars）vs top5 5 chunks/约 1.2–2.9k chars，不等量。
- 生成：DeepSeek v4 flash API（`_ask_advisor.py --domain other`，默认参数，max_tokens=32000）；P2R-23C 同款安全生成 prompt（“给出的内容”；禁词表：材料/passages/passage/检索/系统提示/未提供/arm/ORACLE/gold/rubric/score/judge/acceptable/正确答案 不进 prompt 头；答案暴露词仅对答案文本扫描，要求 **0/10 per arm**，非 0 → Stop）；per-arm 按实际 top5 docs/chunks 冲突分批（cap=5；`p2r25_gen_batches.json`；NO/BASE/FUSE/ORACLE 2 批、RERANK 3 批=11 calls）；JSON `[{"pid","answer"}]`；非空/pid 顺序；技术失败同 prompt 重试 1 次仍失败 → Stop；记录 rc/stderr。
- Judge：context-aware 明确化 rubric 同 P2R-21 `ctx_new` 文本 + 空 context 句；8 字段 schema；10 批×5 完全平衡拉丁方（`p2r25_judge_batches.json`，M001–M050，seed 20261256）：2 组 pids（各 5）×5 轮，每批 5 unique pid、5 distinct arms（arm=(j+k)%5），每 pid 跨 5 批遍历 5 臂，每臂 10，批内顺序与 JID 随机化；所有 run 共用同 JID/批/顺序。DeepSeek D1 3 runs（30 calls）+ Hy4.1 H1 2 runs（20 calls）；model 头/页脚/8 字段；技术失败重试 1 次仍败 → Stop。
- 角色限制：gold=Hy4.1 作者（WorkBuddy）；generator=DeepSeek；D1=DeepSeek 与 generator 同家族（独立于 gold 作者）；H1=Hy4.1 与 gold 作者同家族（独立于 generator）；三方家族不可分离；无 human/第三独立 judge；context 空/2/5 块暴露臂（非盲）；n=10 pid（50 重复测量非独立）；无 p/CI/bootstrap；不是 accuracy。

## 1. 主/次分析（exact counts；无 p/CI/bootstrap）
- **Primary P1（D1 三次 run）**：每 run 及三次并列 5 臂 score 2/1/0、mean（n=10/臂）；同 pid 配对臂间转移（OBJECTIVE pairs：NO_CONTEXT→BASE5、BASE5→RERANK5、BASE5→FUSE5、RERANK5→FUSE5、BASE5→ORACLE2、FUSE5→ORACLE2；n=10）improved/same/worse、mean Δ；D1 三对 run 间 exact/adjacent/direction/QWK（3×3/marginals/线性/无权；den=0 写 NA）与 score2 counts/范围。
- **Primary P2（H1 两次 run）**：H1a/H1b 各臂汇总、配对转移、两次 run exact/adjacent/direction/QWK（仅描述）；与 D1 三次并列。
- **Secondary**：H1 vs D1 六对跨 run 一致（exact/adjacent/direction/QWK）；coverage all@5 × score2 2×2（仅 BASE/RERANK/FUSE；ORACLE2 构造 cov=1、cov0 空；NO_CONTEXT N/A；P2R-24 all@5 BASE 1、RERANK 3、FUSE 4；空格写 0/0 或 0/k）；与 P2R-21/P2R-23C 只并列不 pool；逐 item 分数表与 reason。
- **敏感性（仅描述，预列）**：剔 NO_CONTEXT；剔 ORACLE2（仅 5-chunk 三臂）；仅异 top5 集合 pid（剔 C013 三臂同集与 C003/C009 RERANK=FUSE 同集）；逐 pid 留一（只列 score2 范围）；cos≥0.90 子集（n=2：C003,C004）；D1 三对+H1 一对+H1×D1 六对范围；不设 Δ 阈值、不插补。
- 不报 p/CI/bootstrap/显著性；不选 best；不合并两 judge 为真值；不 pool 到其他轮。

## 2. Stop / 措辞
- 执行 Stop：hash/answers/context/批次/JID 不符；context 与生成 ref 不一致或被截断；prompt 含 arm/旧分/旧理由；生成/判分任一 call 缺失/parse fail/模型头或页脚不符/重试后仍失败；批平衡失败；暴露词非 0；事后改 prompt/rubric/items/批次/权重/分母；protected 改动。
- 主张 Stop：若写成验证/确认/独立/泛化/accuracy/因果/排序/胜出/提升，停止该措辞；若 QWK 与 exact 反向或 marginals 漂移，撤回“一致/稳定”类措辞。
- 不能说的话：answer accuracy/准确率/正确率/事实正确；验证/确认/证明/复现/独立/外部/held-out/盲/泛化/代表；因果/机制/趋势/提升/优于/有效/胜出/修复/排序；稳定/可靠/效度/校准/更准/更公平；ORACLE2 上界/可部署/同预算/等量；all@5 必要/充分（一般性）；显著/p/CI/bootstrap；真盲/human gold；n=50 或 n=10 独立；生成方差已测；`confirmatory_supported=0`。
