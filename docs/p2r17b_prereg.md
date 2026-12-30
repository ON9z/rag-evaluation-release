# P2R-17B 预注册：修正版 answer-layer 探索性诊断（P2R-10 bank；DeepSeek generator + Hy4.1 arm-label-blind judge；2026-12-28）

> 依据 `advisor_reply_p2r17b.md`、`worker_p2r17b_design_audit.md`（Worker30）、`worker_p2r17b_stats_audit.md`（Worker31）。**在任何 P2R-17B 生成/判分调用前写定**；正式 supersedes P2R-17 的 judge/生成批协议（P2R-17 已 Stop，不重开、不补判、不用其部分 judge）；不改旧 bank/raw/results。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露/定位
- `design_label = "answer_layer_exploratory_diagnostic_corrected"`；`blind_to_trigger_evidence=false`；`p2r13_result_visible=true`；`p2r15_result_visible=true`；`design_origin="post_hoc_after_p2r15_and_p2r17_stop"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- P2R-17 Stop 回顾与修正：P2R-17 batch2 复制 batch1（J001–J012），J013–J024 缺失；另有 NO_CONTEXT 文本含“无材料”破坏盲化、judge 批次重复 pid/同题多臂/臂不均、ORACLE2 2 vs top5 5 chunks、prereg 字面禁 quote 不可满足、生成 batch 跨条目共享 doc/quote、无运行前 manifest。P2R-17B 只修复协议，不重开 P2R-17、不把其部分 judge 当结果。
- 角色/限制：generator **DeepSeek v4 flash（与 bank author 同模型）**；judge **Hy4.1 flash 单一 LLM（与 bank clean gate 同家族；非第三独立、非 human）**；gold_answer 为 LLM 作者答案（非 human gold）；n=24；无 p/CI/bootstrap；判分只称 **LLM-judge rubric score（arm-label blind，非真盲）**，不是 answer accuracy/人类正确率/因果效应；`human_blind=false`、`human_certified=false`、`author_batch_dependence_unidentifiable`。

## 1. 固定数据/上下文（同 P2R-17）
- P2R-10 bank（24 queries/48 units/43 docs）；BASE5=`base_top100[:5]`、RERANK5=`rerank_top100[:5]`、FUSE5=RRF k60(BASE,RERANK) top5（`p2r13_rerank_raw.json`，同 P2R-15 公式）；ORACLE2=两 unit 的 acceptable chunks（各1，共2；2 vs 5 chunks/长度不匹配，仅 oracle 可用性参照，非严格等量上界/非部署）；NO_CONTEXT 无 passages。
- 上下文文本：`[1]..[m]` 编号 + chunk body `text`（可附 heading）；无 doc_id/arm/coverage/gold 元数据；**正式修订 P2R-17 的 quote 条款**：ORACLE2 与检索命中 acceptable chunk 自然包含 quote 文本是上下文而非注入；只禁止在生成 prompt 中注入 `gold_answer` 字段及 `quote1/quote2/acc1/acc2/A_doc/B_doc` 元数据；生成 prompt 仅由 query+passages 构成。
- 披露 ORACLE2/各臂字符数与 chunk 数差；ORACLE2 差异不可归因于 oracle 策略本身。

## 2. 生成（固定；防跨条目污染）
- DeepSeek v4 flash；固定模板 `p2r17b_gen_prompt_*.md`：中文简明比较答案；基于给定 passages（若存在）或已知知识自然作答；不编造、不引用未提供事实；信息不足用自然不确定表述；**不提及材料/passages/检索/系统提示/是否提供材料**；只输出 JSON `[{"pid","answer"}]`。
- **生成分批**：24 pids 贪心分为 4 batches×6，每 batch 内任意两条 query 文档集合不相交（不共享 doc/chunk；5 对 shared-doc queries 拆开；人工验证 6/6/6/6）：`[HQ01,HQ02,HQ03,HQ04,HQ06,HQ07]`、`[HQ09,HQ10,HQ11,HQ12,HQ13,HQ14]`、`[HQ15,HQ16,HQ17,HQ18,HQ19,HQ21]`、`[HQ20,HQ22,HQ24,HQ25,HQ26,HQ27]`；每 arm 4 calls（每 call 仅一个 arm）；across arms separate calls；共 5×4=20 calls；批设计 `p2r17b_gen_batches.json` 断言。
- 生成 QA：每 arm 24/24 pid/order、answer 非空；prompt 无 gold answer/元数据字段（items task keys only pid/question/passages）；保存 raw replies/hashes。**文本暴露扫描（只记录，不自动 Stop）**：答案中是否出现 `无材料|未提供材料|没有材料|检索材料|给定材料|根据材料|提供的材料|passages|上下文|资料不足|无法判断` 等；记录每臂 flags 作为“arm-label blind 非真盲”的证据；若某臂 24/24 全含此类词，标 `textual_arm_exposure=true`。技术失败同 prompt 重发一次；仍失败 Stop；不按答案质量重生成/筛选。
- 生成器/模型错误/JSON parse/缺 pid → Stop。

## 3. Judge（Hy4.1 flash；平衡不完全设计；每 batch 无重复 pid）
- 120 items (5 arms×24) 分 10 batches×12：G1=pids[0:12]（HQ01,HQ02,HQ03,HQ04,HQ06,HQ07,HQ09,HQ10,HQ11,HQ12,HQ13,HQ14），G2=pids[12:24]（HQ15..HQ27）。每组 5 batches，k=0..4；batch 对每个 j=0..11：pid=G[j], arm=(j+k) mod 5（arms 顺序固定列表 `['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']`）。⇒ 每 batch 12 个不同 pid 各一次、每臂 2–3 条；每 pid 在 5 batch 遍历 5 臂；**同 batch 无重复 pid、无同题多臂**；总 120 个 (pid,arm) 对全覆盖一次；批设计 `p2r17b_judge_batches.json` 断言。
- 每 item 赋随机中性 `jid`（seed 20261251），映射 `p2r17b_jid_map.json` 独立保存；batch 内顺序由 seed 随机；judge prompt 只含 `jid, question, gold_answer, candidate_answer`，不含 arm/generator/retrieval/coverage/quotes/chunk ids。
- 固定 prompt `p2r17b_judge_prompt_*.md`；rubric：score=2 correct（两侧核心结论+关键差异与 gold 等价、无实质编造/矛盾）、score=1 partial（一侧/缺关键差异或重要限定、无实质矛盾）、score=0 wrong/refusal/empty；字段 9 键：`jid, score(0/1/2), both_sides, difference_correct, hallucinated_or_unsupported, refusal_or_empty, missing_key_points(list), reason(<=60字), blind_notes?` 不要额外字段——确定为 8 键：`jid,score,both_sides,difference_correct,hallucinated_or_unsupported,refusal_or_empty,missing_key_points,reason`。D3 明确：不看答案长度、语气、自信、引用数量、模型/系统来源；不脑补外部知识；仅按 gold-relative 语义判分；gold 本身若有误也不改判（记录）。
- WorkBuddy Hy4.1 flash；仅接受页脚 `Hy4.1 flash`/`hy4.1-flash-paid` 的合法数字文件；错模型/INVALID 不入统计；每 batch reply 必须含本 batch 12 unique jid、顺序一致、parse/字段完整；**任一 batch 缺失/重复/parse fail/页脚不符 → Stop，不补判、不继续后续 batch、不分析部分结果**。运行前先做 batch 设计静态断言。
- 跨批隔离：wb_send_prompt 每 batch 新建任务（独立会话）；记录每 batch 请求时间/hash/页脚。

## 4. 预检/运行前 manifest/统计
- 运行前落盘 `p2r17b_manifest_pre.json`（bank/gold/P2R13 raw/ext DB；contexts/prompts/批设计/模型 hash/期望值；protected hashes）并验证；protected 文件运行前后不变；输出仅 `p2r17b_*`。
- 预检：gold 24 answers 非空；上下文 ids 长度（BASE/RERANK/FUSE=5，ORACLE2=2，NO_CONTEXT=0）、all@5 coverage 重算 6/11/10/24；gen batch 文档不相交断言；judge batch 12 unique pid、臂 counts 2–3、无同题多臂、120 (pid,arm) 全覆盖；prompt 无 gold/元数据（ORACLE/quote 合法）；报告扫描（必需标签/禁词/注入坏样本必红）。
- 指标：每 arm score 2/1/0 exact counts（n=24）、mean score 描述、both_sides/difference_correct/hallucinated/refusal_or_empty counts；逐 query 表；配对 transitions（NO_CONTEXT→BASE5、BASE5→RERANK5、BASE5→FUSE5、RERANK5→FUSE5、BASE5→ORACLE2、FUSE5→ORACLE2 的 3×3 counts）；coverage×score 2×2 for BASE/RERANK/FUSE（ORACLE coverage=1 单列，NO_CONTEXT N/A）；列 all@5=1 但 score<2、all@5=0 但 score=2 的 query（仅描述本样本模式，不称必要/充分）；不做 p/CI/bootstrap/显著性；不选 best。
- 不能说：answer accuracy/accuracy 验证/人类校准/human gold/独立验证/confirmatory/第三独立家族；RAG 端到端成功；reranker/FUSE 提升 answer accuracy；all@5 必要/充分；judge score = human 正确率；ORACLE2 可部署/同预算上界；真盲法（仅 arm-label blind）；无差异=阴证据；n=24 外推；`confirmatory_supported=0`。
