# P2R-17C 预注册：answer-layer 探索性诊断（协议修正执行版；P2R-10 bank；2026-12-28）

> 依据 `advisor_reply_p2r17b.md`、`worker_p2r17b_design_audit.md`（Worker30）、`worker_p2r17b_stats_audit.md`（Worker31）、P2R-17/17B Stop 报告。**本文件与 `p2r17c_manifest_pre.json`/preflight 落盘并通过后才可调用任何生成/判分 API。** P2R-17、17B 不重开；17/17B 回复全部隔离不入统计。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露/定位
- `design_label="answer_layer_exploratory_diagnostic_corrected_v2"`；`blind_to_trigger_evidence=false`；`p2r13_result_visible=true`；`p2r15_result_visible=true`；`design_origin="post_hoc_after_p2r15_and_p2r17_stops"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 角色：generator DeepSeek v4 flash（与 bank author 同模型）；judge Hy4.1 flash 单一（与 bank clean gate 同家族；非第三独立、非 human）；gold_answer 为 LLM 作者答案；仅称 **LLM-judge rubric score（arm-label blind，非真盲）**；不是 answer accuracy/human gold/causal；`human_blind=false`、`human_certified=false`。
- 数据/上下文同 P2R-17：P2R-10 bank 24/48/43；BASE5/RERANK5/FUSE5=5 chunks（P2R-13 raw + RRF k60(BASE,RERANK) top5）；ORACLE2=2 acceptable chunks（各1；2 vs5 chunks 不等量、长度差披露，仅 oracle 可用性参照、非部署/非严格等量上界）；NO_CONTEXT 无 ref。上下文仅由 query+chunk body text 构成；不注入 gold_answer/quote/acc/A_doc/B_doc 字段；ORACLE/检索自然含 quote 是上下文。

## 1. 生成（运行前冻结）
- 生成器 DeepSeek v4 flash；**每 arm 单独调用**，每 call 一个 arm 的 batch；prompt 模板 `p2r17c_gen_prompt_*`：
  - 有 ref（BASE5/RERANK5/FUSE5/ORACLE2）：中文简明比较答案；只依据给定参考信息，不编造；不足用自然不确定表述；**不提及作答依据/编号/系统提示等**；开头指令不得含 `材料|passages|passage|检索|系统提示|未提供` 词；item keys 仅 `pid, question, ref`；输出 JSON `[{"pid","answer"}]`。
  - NO_CONTEXT 单独模板： “依据已有知识自然作答；不提及作答依据或编号”；无 ref 字段；不提“未提供/材料/检索/passages”。
- **实际 passage 冲突分批**：对每个 arm，构造 query 冲突图（两 query 的 ref chunk 集合或对应 doc 集合相交）；贪心分成 batches，每 batch ≤6 且内部无冲突（必要时可变 batch 数；若某臂无法分批则 Stop）；`p2r17c_gen_batches.json` 记录每臂 batch 及 chunk/doc 交集为空断言；生成前验证。
- 运行前 `p2r17c_preflight.py`：gold 24 answers 非空；contexts ids 长度 0/5/5/5/2、coverage all@5 6/11/10/24；batch 冲突断言；prompt header 禁词扫描 + item keys/无 gold answer 扫描（chunk 文本自然含词只记录）；judge 设计断言；protected hashes；输出 `p2r17c_preflight.json`；随后落盘 `p2r17c_manifest_pre.json`（所有输入/prompt/批次/脚本/模型 hash）。
- 生成 QA：每 arm 24/24 pid/order、answer 非空；技术失败同 prompt 重发一次；仍失败 Stop；不以答案质量重生成。记录答案暴露 flags（`无材料|未提供材料|没有材料|检索材料|给定材料|根据材料|提供的材料|passages` 等；只记录，不自动 Stop；若某臂 24/24 全含则标 `textual_arm_exposure=true`）。
- 生成后落盘 `p2r17c_manifest_postgen.json`（replies/hashes/QA flags）。

## 2. Judge（Hy4.1 flash；平衡不完全设计；臂标签盲）
- 120 items 分 10 batches×12：G1=pids[0:12], G2=pids[12:24]；每组 5 batches k=0..4；batch k 对每个 j=0..11：pid=G[j], arm=`ARMS[(j+k)%5]`，ARMS=['NO_CONTEXT','BASE5','RERANK5','FUSE5','ORACLE2']。断言：每 batch 12 unique pid、每臂 2–3 条、每 pid 跨 5 batch 遍历 5 臂、120 (pid,arm) 对全覆盖、同 batch 无同题多臂。`p2r17c_judge_batches.json` 运行前生成并断言。
- `jid` 随机中性 J001..J120（seed 20261251；映射 `p2r17c_jid_map.json` 独立）；batch 内顺序 seed 随机。Judge prompt 仅 `jid, question, gold_answer, candidate_answer`；不含 arm/generator/retrieval/coverage/quotes/chunk ids。
- 固定 rubric/字段 8 键：`jid, score(0/1/2), both_sides(bool), difference_correct(bool), hallucinated_or_unsupported(bool), refusal_or_empty(bool), missing_key_points(list), reason(<=60字)`；score 2 correct /1 partial /0 wrong-refusal-empty；D3 明确不看长度/语气/自信/引用数量/模型来源；不脑补；gold-relative。
- WorkBuddy Hy4.1 flash；页脚 `Hy4.1 flash`/`hy4.1-flash-paid` 断言；每 batch 运行前用 `--must-contain` 等待期望首个 jid，防陈旧剪贴板回复；每 batch reply 必须含本 batch 12 unique jid、顺序/parse/字段完整；任一 batch 缺失/重复/parse fail/页脚不符 → Stop，不补判、不继续后续 batch、不分析部分结果。每 batch 独立新建 WorkBuddy 任务。
- 错模型/INVALID 文件隔离不入统计；任何 Stop 记录。

## 3. 分析/预检/Stop/不能说的话
- 指标：每 arm score 2/1/0 exact counts（n=24）、mean score 描述、both_sides/difference_correct/hallucinated_or_unsupported/refusal_or_empty counts；逐 query 表；配对 transitions（NO_CONTEXT→BASE5、BASE5→RERANK5、BASE5→FUSE5、RERANK5→FUSE5、BASE5→ORACLE2、FUSE5→ORACLE2；3×3 counts）；coverage all@5 0/1×score=2 2×2 for BASE/RERANK/FUSE（ORACLE=1 单列，NO_CONTEXT N/A；body-only A_u）；列 all@5=1/score<2 与 all@5=0/score=2 query；仅描述本样本模式，不称 all@5 必要/充分；无 p/CI/bootstrap/显著性；不选 best。
- 运行后 `p2r17c_selfcheck.py` 独立复算 counts/transitions/2×2、batch/jid 对应、protected hash；`p2r17c_report_check.py` 实际扫描报告（必需标签/禁词/注入坏样本必红，分句否定处理）。
- Stop：任一预检/manifest 失败；生成 QA/模型错；prompt header 违规；judge batch 缺失/重复/parse/页脚失败；任何事后改 prompt/arm/rubric/批次/模型/query；日志不全；protected 改动。Stop 不补、不重跑、不分析部分。
- 不能说：answer accuracy/accuracy 验证/人类校准/human gold/独立验证/confirmatory/第三独立；RAG 端到端成功；reranker/FUSE 提升 answer accuracy；all@5 必要/充分；judge score=human 正确率；ORACLE2 可部署/同预算上界/差异归因 oracle 策略；真盲法（仅 arm-label blind）；无差异=阴证据；n=24 外推；`confirmatory_supported=0`。
