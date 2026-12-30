# P2R-18 预注册：ORACLE_DOCS（全 gold-doc 上下文）与 ORACLE2 的同批盲评补充诊断（P2R-10 bank；2026-12-28）

> 依据 `advisor_reply_p2r18.md`；**运行前落盘 preflight + manifest_pre 后才可调用生成/判分**；不改旧 P2R-17C 结果/答案/judge records。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签/披露
- `design_label="answer_layer_oracle_docs_exploratory"`；`blind_to_trigger_evidence=false`；`p2r17c_result_visible=true`；`design_origin="post_hoc_after_p2r17c_result"`；`researcher_df="unaccounted_post_hoc_design_selection"`；`confirmatory_supported=0`。
- 目的：P2R-17C 中 ORACLE2（仅 2 个 acceptable quote chunks）19/24 score2、5/24 score<2；本补充检验将上下文扩展为两篇 gold docs 的全部 chunks（ORACLE_DOCS）是否改变同一 rubric 的 judge score，并对 ORACLE2 做**同批同 run 重评**以便严格配对（不是只与旧 ORACLE2 分数跨批比较）。不是 answer accuracy 验证；generator 与 bank author 同模型 DeepSeek v4 flash；judge Hy4.1 单一（非 human/非第三独立）；gold_answer 为 LLM 作者答案；n=24；无 p/CI/bootstrap；ORACLE_DOCS/ORACLE2 均非部署/非等预算（ORACLE_DOCS 8–11 chunks/3383–5168 chars vs ORACLE2 2 chunks/~1155 chars vs top5 5 chunks）；差异不可归因于 anchor/长度/策略任一（同时改变块数、长度、文档覆盖）。

## 1. 数据与上下文
- P2R-10 bank 24 queries；gold docs A_doc/B_doc；ext DB `rag_p2_arxiv_ext_bge_b.db`（255/1241）。
- `ORACLE_DOCS` 上下文：两篇 gold docs 在 DB 中的全部 chunks（按 doc A、doc B、DB id 升序），文本 `heading+"\n"+text`，编号 `[1]..[m]`；记录 chunk ids、doc ids、order、chars、token 数（MiniLM/tokenizer 或字符统计；仅记录，不截断）；不注入 gold_answer/quote/acc/arm 字段。静态核对：chunks/query min/med/max=8/10/11；chars=3383/4219.5/5168。
- `ORACLE2` 上下文同 P2R-17C（2 acceptable chunks）；其 24 个已冻结答案 `p2r17c_answers.json` 用于同批评分；不重生成 ORACLE2。
- 旧 P2R-17C 五臂结果/ORACLE2 旧 scores 只读引用；与本轮新评分并列/一致性核对，不覆盖。

## 2. 生成 ORACLE_DOCS（固定）
- DeepSeek v4 flash；安全 prompt 模板（不提及材料/passages/检索/系统提示/未提供；items 仅 `pid/question/ref`；中文简明比较答案，基于给定参考信息，不足自然不确定，不编造，输出 JSON `[{"pid","answer"}]`）。
- 24 queries 按实际 doc 冲突贪心分批（每 batch ≤6、组内无共享 doc/chunk；`p2r18_gen_batches.json` 断言）；每 call 单臂；技术失败同 prompt 重发一次，仍失败 Stop；不按质量重生成；QA 24/24 pid/order、answer 非空；答案暴露词 flags 记录不自动 Stop；生成前 preflight+manifest_pre；生成后 `p2r18_manifest_postgen.json`。

## 3. Judge（Hy4.1 flash；同批同 run 盲评 ORACLE2 与 ORACLE_DOCS）
- 48 items = 2 arms（ORACLE2 重评 + ORACLE_DOCS 新生成）×24；分 **4 batches×12**：G1=pids[0:12], G2=pids[12:24]；每组 2 batches k=0,1；batch k 对 j=0..11：pid=G[j]，arm=ARMS2[(j+k)%2]，ARMS2=['ORACLE2','ORACLE_DOCS']。⇒ 每 batch 12 unique pid、每臂 6 条、无同题双臂同批；每 pid 在 2 batch 中各出现一次且两臂各一次；48 (pid,arm) 对全覆盖。`p2r18_judge_batches.json` 运行前生成并断言。
- 每 item 随机中性 jid（seed 20261252）；batch 内顺序 seed 随机；映射 `p2r18_jid_map.json` 独立；judge prompt 仅 `jid, question, gold_answer, candidate_answer`；无 arm/generator/retrieval 标签；D3/8 字段/rubric 与 P2R-17C 完全同（score 0/1/2；both_sides/difference_correct/hallucinated_or_unsupported/refusal_or_empty/missing_key_points/reason）；页脚 `Hy4.1 flash` 断言；每个 batch reply 必须含本 batch 12 unique jid/顺序/parse/字段完整；任一缺失/重复/parse fail/页脚不符 → Stop，不补判、不继续、不分析部分；`--must-contain` 防陈旧回复；每 batch 新建 WorkBuddy 任务。
- 与旧 P2R-17C ORACLE2 scores 做一致性核对（同 rubric/同 judge 模型不同调用；记录一致/不一致矩阵；仅描述）。

## 4. 预检/分析/Stop/不能说的话
- 运行前 preflight：bank/gold/contexts（ORACLE_DOCS chunk ids/顺序/长度/与 ORACLE2 区分）；gen batches 实际 doc/chunk 冲突为空；prompts header 禁词 0、items keys、无 gold answer/元数据；judge 设计断言；protected hashes；manifest_pre。
- 主指标：**ORACLE_DOCS score=2 计数 vs ORACLE2（同批新评）score=2 计数**（exact n=24 paired）；次要：score 2/1/0 counts、mean score、子字段、ORACLE2 新旧评分一致性、逐 query 表、ORACLE_DOCS vs P2R-17C 其他 arms 并列（只引用 old scores）；配对 transitions ORACLE2→ORACLE_DOCS 3×3 counts；context chunk/char/token 长度。无 p/CI/bootstrap/显著性；不选 best。
- Stop：任一 preflight/manifest/生成 QA/模型/prompt/ judge batch 缺失/重复/parse/页脚失败；任何事后改 prompt/arm/rubric/批次/模型/query；protected 改动；日志不完整。
- 不能说：answer accuracy/准确率/显著/提升/因果/泛化/独立验证/confirmatory；ORACLE_DOCS 可部署/等预算/上界；all@5 必要/充分；长上下文更好/anchor 已解决覆盖；score<2 当 human 正确率或真实错误；跨批/跨日 judge 严格一致；n=24 外推；`confirmatory_supported=0`。
