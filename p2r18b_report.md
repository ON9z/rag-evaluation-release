# P2R-18B 报告：ORACLE_DOCS vs ORACLE2 同 run 盲评（含 judge 重测一致性；P2R-10 bank；2026-12-28）

> 预注册 `p2r18b_prereg.md`；顾问 `advisor_reply_p2r18b.md`；结果：`p2r18b_results.json`、`p2r18b_selfcheck.json`、`p2r18b_report_check.json`。P2R-18 已 Stop 不重开其部分批次；本报告只分析 P2R-18B 新完成的 8×6 judge run。
> **机器可读标签**：`design_label=answer_layer_oracle_docs_vs_oracle2_corrected_run`；`blind_to_trigger_evidence=false`；`p2r17c_result_visible=true`；`p2r18_stop_visible=true`；`design_origin=post_hoc_after_p2r17c_and_p2r18_stop`；`researcher_df=unaccounted_post_hoc_design_selection`；`inference_status=exploratory_only`；`confirmatory_supported=0`。

## 1. 协议与预检（全部通过；无技术重试）
- 复用冻结 answers：ORACLE_DOCS `p2r18_answers_docs.json` sha `db683ed2…`（24 pids，暴露词 flags 0/24）；ORACLE2 `p2r17c_answers.json` sha `54d564fe…`；旧 ORACLE2 scores `p2r17c_judge_results.json` 仅一致性对照。运行前 preflight+manifest_pre 落盘。
- Judge 设计：48 items（2 arms×24 pids）分 **8 batches×6**（4 组×6 pids、每组 2 批 k=0,1、arm=(j+k)%2）；每 batch 6 unique pid、3 each arm、无同题双臂同批；每 pid 跨两批各一次且两臂各一次；48 对全覆盖；中性 jid K001–K048 随机（seed 20261253）；judge prompt 仅 `jid/question/gold_answer/candidate_answer`、无 arm 标签。
- WorkBuddy Hy4.1 judge：**8/8 batches 第一次尝试即有效**（页脚 `Hy4.1 flash`、6 unique jids 顺序一致、8 字段 parse 完整；无 retry/无缺失）；`p2r18b_judge_run_log.json` 记录 attempts。
- 上下文不等量披露：ORACLE_DOCS=两 gold docs 全 chunks（8–11 chunks，3383–5168 chars；中位 10/4219.5）；ORACLE2=2 chunks（约 1155 chars）；top5 arms=5 chunks；仅诊断，不是部署/等预算/因果上界。

## 2. 结果（exact counts；n=24；无 p/CI/bootstrap）

| arm（同 run 新评） | score=2 | score=1 | score=0 | mean score | both_sides | difference_correct | hallucinated_or_unsupported | refusal_or_empty |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ORACLE2 | 16 | 5 | 3 | 1.542 | 23/24 | 22/24 | 3/24 | 1/24 |
| ORACLE_DOCS | **19** | 3 | 2 | 1.708 | 24/24 | 24/24 | 4/24 | 0/24 |

- **Primary（同 run 配对）**：ORACLE_DOCS score=2 19 vs ORACLE2 16，差 **+3/24**；3×3 matrix：0→1:2、0→2:1、1→0:1、1→1:1、1→2:3、2→0:1、2→1:0、2→2:15；improved **6**（HQ04,HQ06,HQ13,HQ18,HQ20,HQ24），same 16，worse **2**（HQ15,HQ19）；mean Δscore +0.167。配对按 pid 跨批（同 run、不同 WorkBuddy 调用），不是同请求内配对。
- **与 P2R-17C 旧 ORACLE2 重测一致性（同 rubric/同 judge 模型、不同调用）**：exact 一致 **20/24**（83.3%），方向（是否 score=2）一致 **21/24**；matrix old→new：2→2 16、2→1 2、2→0 1、1→1 3、1→0 1、0→0 1。不一致：HQ13 2→1、HQ18 2→0、HQ19 2→1、HQ24 1→0。
- 关键观察：judge 重测在 4/24 题上改写档位（含 3 个旧 score2 变 <2）；ORACLE_DOCS 相对 ORACLE2 同 run 的 +3 与 judge 重测不一致规模同量级。**不能据此称 ORACLE_DOCS 更好/长上下文更好/quote-only 不足已解决**；只能说在本 24 题、单 LLM judge、该 run 下 ORACLE_DOCS score2 19/24 vs ORACLE2 16/24，且 judge 本身重测不稳定。

## 3. 逐题变化（摘要）
- ORACLE_DOCS 提高：HQ04（1→? 见 JSON）、HQ06、HQ13、HQ18、HQ20、HQ24（improved 6 题）；worse：HQ15、HQ19（2 题）；其余 16 题同分。
- 旧/新 ORACLE2 不一致 4 题：HQ13（2→1）、HQ18（2→0）、HQ19（2→1）、HQ24（1→0）；说明部分“ORACLE2 低分”本身是 judge 波动而非稳定判断。逐题 reason/missing 见 `p2r18b_results.json.per_query`。

## 4. 边界与不能说
- 判分仅单一 Hy4.1 LLM-judge rubric score（arm-label blind，非真盲）；generator 与 bank author 同为 DeepSeek v4 flash；gold_answer 为 LLM 作者答案非 human gold；n=24、同 bank、无 p/CI/bootstrap；ORACLE_DOCS/ORACLE2 不等量（8–11 chunks/3383–5168 chars vs 2 chunks/~1155 chars）且同时改变块数/长度/文档覆盖，差异不可归因于任一因素；不是 answer accuracy/因果/部署/等预算/上界；不能称 all@5 必要/充分；不能称 answer accuracy/人类校准/独立验证/confirmatory；`confirmatory_supported=0`。
- P2R-17C 的 ORACLE2 19/24 旧分与 P2R-18B 新评 16/24 并列保留，不覆盖；两轮 judge 稳定性本身是重要限制。
