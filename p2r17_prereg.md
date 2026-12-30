# P2R-17 预注册：answer-layer 探索性诊断（P2R-10 bank；DeepSeek generator + Hy4.1 盲 LLM judge；2026-12-28）

> 依据 `advisor_reply_p2r17.md`、`worker_p2r17_design_audit.md`（Worker28）、`worker_p2r17_stats_audit.md`（Worker29）。**在任何生成/判分调用前写定**；不改旧 bank/raw/gold。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签与披露
- `design_label = "answer_layer_exploratory_diagnostic"`；`blind_to_trigger_evidence = false`；`p2r13_result_visible = true`；`p2r15_result_visible = true`；`design_origin = "post_hoc_after_p2r15_result"`；`researcher_df = "unaccounted_post_hoc_design_selection"`；`confirmatory_supported = 0`。
- 角色/限制：生成器 **DeepSeek v4 flash**（与 P2R-10 bank author 同模型家族，作者写题时已见 A/B 文本）；judge **Hy4.1 flash**（单一 LLM judge；与 bank clean gate/decomp 同家族；非第三家族独立、非 human）；gold_answer 为 LLM 作者答案，非 human gold；n=24；无 p/bootstrap/CI；**不能称 answer accuracy 验证/人类校准/confirmatory**。
- 查询/答案：`p2r10_bank.json` 24 clean queries（48 units/43 docs；answer/quote1/quote2/acc1/acc2）；上下文来自 `p2r13_rerank_raw.json` 与冻结 ext DB；不新检索、不调 bank。

## 1. 五上下文臂（每 query 固定；无调参）
- `NO_CONTEXT`：无 passages（仅 query；生成器 parametric prior）。
- `BASE5`：P2R-13 raw `base_top100[:5]`（EN_RRF_B100）5 chunks。
- `RERANK5`：`rerank_top100[:5]`（bge-reranker-base order）5 chunks。
- `FUSE5`：由 P2R-13 raw 确定性计算 `RRF(k=60, tie=(-score,chunk_id), depth=100)(BASE_top100, RERANK_top100)` 的 top5（与 P2R-15 同公式）。
- `ORACLE2`：bank 两个 unit 的 acceptable chunks（各 1；2 chunks；**仅上界、非可部署；2 vs 5 chunks 不等量，不能作部署或等量比较**）。
- 上下文文本：按列表顺序编号 `[1]...[m]`，每 chunk 用 `text`（body，可附 heading；heading 全非空）；不包含 doc_id/arm/coverage/gold；固定模板 `p2r17_gen_prompt_*.md`（每 arm 2 batches×12）。NO_CONTEXT 无任何 passages。生成 prompt 不得含 gold answer/quote1/quote2；运行前扫描断言。
- 生成器：DeepSeek v4 flash（API `_ask_advisor.py --domain other`，默认参数，记录模型/finish）；prompt 要求中文简明比较答案、只依据 given passages（NO_CONTEXT 凭已知知识）、信息不足明确说明、只输出 JSON 数组 `[{"pid":"...","answer":"..."}]`，顺序 pid 一致；技术失败同 prompt 重发一次；仍失败 → Stop（缺失/Schema fail）；不换模型/不改 prompt。
- 生成 QA：每 arm 24/24 pid 顺序、answer 非空字符串；记录原始回复/headers/hash；不得包含 "quote1/quote2" 原样键；不根据答案质量筛选/重生成。

## 2. Judge（Hy4.1 flash；臂盲）
- 将 5 arms ×24 = 120 个 (query, candidate_answer, gold_answer) 按固定 seed 20261250 随机打乱，分配中性 `jid` J001..J120；映射表 `p2r17_jid_map.json` 单独保存（不放入 judge prompt）；judge prompt 只含 `jid, query, gold_answer, candidate_answer`（无 arm/generator/retrieval/coverage/quotes/chunk ids）。
- 10 batches ×12；固定 prompt `p2r17_judge_prompt_*.md`；WorkBuddy Hy4.1 flash，仅接受页脚 `Hy4.1 flash`/`hy4.1-flash-paid` 文件；错模型文件隔离不入统计；不重试改 rubric。
- Rubric（操作化）：
  - `score=2`：同时覆盖比较两侧的核心结论与关键差异（与 gold_answer 等价），无实质性编造或与 gold 矛盾；
  - `score=1`：只覆盖一侧/遗漏关键差异或重要限定，但无实质矛盾；
  - `score=0`：比较方向/结论错误、与 gold 矛盾、编造事实、无关、拒答或空白。
  - 字段：`jid, score(0/1/2), both_sides(bool), difference_correct(bool), hallucinated_or_unsupported(bool), missing_key_points(list), reason(<=60字)`。
- 完整性：120 unique jid、每 arm 24 条映射后齐全；所有 reply 页脚 Hy4.1、JSON parse、字段齐全；任一缺失/parse fail/incomplete → Stop（不补判）。
- 判分仅为 LLM-judge rubric score；不等于 human gold/answer accuracy；不做第二 judge（DeepSeek 为 generator 自评不独立）。

## 3. 指标/分析（exact counts；无 p/CI/bootstrap/显著性）
- 每 arm：score 2/1/0 exact counts（n=24）、mean score（描述性，0–2）、both_sides count、difference_correct count、hallucinated count；逐 query 表（pid, arm, score, both_sides, difference_correct, hallucinated, missing_key_points/reason）。
- 配对 transitions（exact counts，无 p）：NO_CONTEXT→BASE5、BASE5→RERANK5、BASE5→FUSE5、RERANK5→FUSE5、BASE5→ORACLE2、FUSE5→ORACLE2 的 3×3（score 提升/持平/下降 count）；逐 query delta。
- Coverage–judge 关系（exact 2×2）：对 BASE5/FUSE5/RERANK5，`all_required_units@5`（来自 P2R-13/P2R-15 定义；0/1）× `score=2`（yes/no）；ORACLE2 coverage=1 by construction；NO_CONTEXT N/A；列出 all@5=1 但 score<2、all@5=0 但 score=2 的 query。**只能描述本样本模式，不能称 all@5 必要/充分**。
- 同 k 系统级对比：BASE5/RERANK5/FUSE5 均为 5 chunks；ORACLE2 为 2 chunks 上界、非等量比较。全报、不择优。
- 报告实际扫描（必需标签/禁词/注入坏样本必红）；protected hash；生成/判分日志完整。

## 4. Stop 线 / 不能说的话
- Stop：任一生成/判分 batch 缺失、模型错误/页脚不符、prompt 含 gold/quote、QA/parse/schema fail、jid 映射缺失/重复/错序、arm 上下文混入、protected 文件改动、任何事后改 rubric/arm/query/model/prompt、日志不完整/偏离未记录。
- 不能说：answer accuracy/answer accuracy 验证/人类校准/human gold/独立验证/confirmatory/第三独立家族；RAG 端到端成功；reranker/FUSE 提升 answer accuracy；all@5 对 answer 必要/充分；LLM judge score = human 正确率；ORACLE2 可部署；n=24 外推；选 best；`confirmatory_supported=0`。

## 5. 运行后 Stop 补记（2026-12-28；不改预注册规则）
- judge batch2 回复与 batch1 字节相同（J001–J012），J013–J024 缺失，触发预注册 Stop；已隔离为 `p2r17_judge_reply_2_DUPLICATE_INVALID.md`；未补判、未继续 batch6–10、未分析部分结果。详见 `p2r17_stop_report.md`。
- 运行后 Worker28/29 审计另指出：NO_CONTEXT 文本暴露“无材料”导致 judge 非盲；judge 批次含重复 pid/臂不均/同题多臂同批；ORACLE2 2 chunks vs top5 5 chunks 长度不匹配；prereg 字面 quote Stop 不可满足；提案臂数 4 vs 预注册 5；生成 batch 跨条目共享 doc/quote；审计返回晚于运行。均写入 Stop 报告，作为 P2R-17B 新预注册的前置修正。
