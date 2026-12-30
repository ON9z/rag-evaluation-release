# P2R-18B 预注册：ORACLE_DOCS vs ORACLE2 同 run 盲评（含预注册技术缺失一次重试；P2R-10 bank；2026-12-28）

> 依据 `advisor_reply_p2r18b.md`、`advisor_reply_p2r18.md`、`worker_p2r17b_*`（前序协议审计）；**本预注册正式取代 P2R-18 的 judge 运行（P2R-18 已 Stop，不重开其部分批次）**；不修改任何旧 answers/results。**本 prereg + preflight + manifest_pre 落盘后才可调用 judge API。`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="answer_layer_oracle_docs_vs_oracle2_corrected_run"`；`blind_to_trigger_evidence=false`；`p2r17c_result_visible=true`；`p2r18_stop_visible=true`；`design_origin="post_hoc_after_p2r17c_and_p2r18_stop"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 复用冻结 answers（不重生成）：
  - ORACLE_DOCS：`p2r18_answers_docs.json`，sha256 `db683ed279fe965b26d4d9ec35c888c6850fc9f7ed7ed078ab4b8ec6d801cac9`（24 pids HQ01..HQ27 bank 顺序；2026-12-28 22:02:46），由 P2R-18 preflight/manifest_pre 后生成；答案暴露词 flags 0/24（`p2r18_exposure_flags.json`）。
  - ORACLE2：`p2r17c_answers.json`（sha256 `54d564fe9079db54c8652e065f30242f851a4d9a4eef1f361d43f9b718e9ee0b`，ORACLE2 24 answers）；旧 ORACLE2 judge scores 仅作一致性对照：`p2r17c_judge_results.json` sha256 `16e80d70f15eac681ef63a68ef32ba0d2a9711bd32e9acd78153134eba441bab`。
  - bank `p2r10_bank.json` sha `310ee0b0…`；gold `p2r11_gold_units.json` sha `8d888976…`。
- 角色限制：generator DeepSeek v4 flash（与 bank author 同模型）；gold_answer 为 LLM 作者答案；judge 单一 Hy4.1 flash（与 bank clean gate 同家族；非第三独立/非 human）；仅 LLM-judge rubric score（arm-label blind，非真盲）；ORACLE_DOCS 8–11 chunks/3383–5168 chars vs ORACLE2 2 chunks/~1155 chars vs top5 5 chunks；不等量；不是 answer accuracy，不归因于 anchor/长度/策略任一；无 p/CI/bootstrap。

## 1. Judge 设计（8 batches×6；同 run；每 pid 出现两次各一臂）
- 48 items = 2 arms（ORACLE2, ORACLE_DOCS）×24 pids。
- 24 pids（P2R-10 bank 顺序）分 4 组 G0..G3，每组 6 pids：G0=pids[0:6], G1=pids[6:12], G2=pids[12:18], G3=pids[18:24]。每组 2 batches k=0,1：对 j=0..5，pid=G[j], arm=ARMS2[(j+k)%2]，ARMS2=['ORACLE2','ORACLE_DOCS']。⇒ 每 batch 6 unique pid、3 each arm、无同题双臂同批；每 pid 跨 2 batch 各出现一次且两臂各一次；48 个 (pid,arm) 对全覆盖。断言写入 `p2r18b_judge_batches.json`。
- 每 item 中性随机 jid K001..K048（seed 20261253）；batch 内顺序 seed 随机；映射 `p2r18b_jid_map.json` 独立保存；judge prompt 仅 `jid, question, gold_answer, candidate_answer`（无 arm/generator/retrieval/coverage/quotes/chunk ids）。
- 固定 prompt `p2r18b_judge_prompt_*.md`；rubric/8 字段同 P2R-17C：`jid, score(0/1/2), both_sides, difference_correct, hallucinated_or_unsupported, refusal_or_empty, missing_key_points, reason`；score 2 correct /1 partial /0 wrong-refusal-empty；D3 不看长度/语气/自信/引用数量/模型来源；不脑补。
- WorkBuddy Hy4.1 flash；页脚 `Hy4.1 flash`/`hy4.1-flash-paid` 断言；每 batch 新任务；用 `--must-contain` 等待期望首个 jid 防陈旧剪贴板；每 batch reply 必须含本 batch 6 unique jid、顺序/parse/字段完整。
- **预注册技术缺失重试**：若某 batch 第一次尝试出现 超时/空回复（无完整可解析数组/缺期望 jid）/页脚不符/JSON parse fail，则用**完全相同 prompt** 在新任务重试 **1 次**（max-wait 300s）；记录 attempt1/attempt2 日志/原因/hash。第二次仍失败 → **Stop**：不补判、不继续后续 batch、不分析任何部分批次。若某 batch retry 成功，只用成功回复；不得改 prompt/rubric/model/jid/batch 组成。若 batch 内容/模型错误而非技术缺失（如非 Hy4.1 页脚）→ 同属可重试一次技术失败；仍失败 Stop。

## 2. 主/次指标（精确；n=24；无 p/CI/bootstrap）
- **Primary**：同 run 下 ORACLE_DOCS vs ORACLE2 的 `score=2` 精确计数及配对 3×3 transition matrix `(score_ORACLE2, score_ORACLE_DOCS)`（配对键 pid；每个 pid 的两个 score 来自同一 judge 周期但不同 batch/不同 WorkBuddy 调用；明确披露非同一请求内配对）。报告 score=2 counts、diff count、improved（DOCS>ORACLE2）/same/worse 的 pid 列表与 exact counts；分子/分母均为 24。
- **Secondary**：每 arm score 2/1/0 counts、mean score（0–2 描述）、both_sides/difference_correct/hallucinated_or_unsupported/refusal_or_empty counts；逐 query 表（pid、ORACLE2 旧 P2R-17C score、ORACLE2 新 score、ORACLE_DOCS score、reason/missing）；与 P2R-17C 旧 ORACLE2 scores 的一致性 3×3 表（新 vs 旧）；context chunk/char 长度。
- 不报 p/CI/bootstrap/显著性；不选 best；不称因果/提升/准确率。

## 3. 预检/Stop/不能说的话
- 运行前 preflight+manifest_pre：answers 文件 hash/pid 完整性（各 24 pids、非空答案）、ORACLE2/ORACLE_DOCS 区分（contexts 仅用于披露，不送 judge）；judge 设计断言（8×6、unique pid、3/3 arm、每 pid 两批两臂、48 对）；prompt 泄漏/无 arm/无 gold quote 等；protected hashes（answers/results/bank/gold/prereg）；输出仅 `p2r18b_*`；任何失败 Stop。
- 运行后 selfcheck 独立复算 48 jids/8 batches、score counts/transitions/一致性；report_check 实际扫描（标签/禁词/注入必红，分句否定处理）。
- Stop：任一预检/manifest/answers hash 漂移；judge 任一 batch 二次技术失败/缺失/parse/字段/页脚；任何事后改 rubric/prompt/arm/batch/jid/model；日志不全；protected 改动；分析部分结果。
- 不能说：answer accuracy/准确率/显著/提升/优于/因果/泛化/独立验证/confirmatory；ORACLE_DOCS 可部署/等预算/上界；all@5 必要/充分；长上下文更好/anchor 已解决；score<2 当真实错误/human 正确率；跨批严格一致；n=24 外推；`confirmatory_supported=0`。
