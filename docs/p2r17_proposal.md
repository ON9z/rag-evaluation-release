# P2R-17 提案草案：从 retrieval coverage 到 answer-layer 诊断（P2R-10 bank；DeepSeek generator + Hy4.1 LLM judge；探索性；2026-12-28）

## 0. 触发证据与目标
- 目前所有结果都停在 quote-anchor retrieval coverage（`all_required_units@k`）；从未测 answer correctness/faithfulness；定义 v3 §4 明确写出 answer accuracy 未测。P2R-15 FUSE 在 P2R-10/P2R-6B bank 的 all@5 为 10/24、11/24，相对 BASE +4/+5，但 coverage 是否足够生成正确比较答案未知。用户要求检查定义的充要条件、突破到 end-to-end，因此本轮转向 **answer-layer 诊断**：同生成器下比较 NO_CONTEXT / BASE5 / FUSE5 / ORACLE2 四种上下文的答案表现，并检查 all@5 coverage 与 answer correctness 的关系。
- **定义核查目标**：(a) all_required_units@5 是 context coverage 的操作指标，不是 answer correctness/语义充分的充要条件；(b) 用 ORACLE2（两个 quote-bearing acceptable chunks）作 upper bound；若 ORACLE2 仍不总能正确，说明 reader/gold-answer 口径或 context 不足，不能把失败全归 retrieval；(c) 无 retrieval 与有 retrieval 同生成器对照，检验 evidence 使用。
- 所有工作为 exploratory diagnostic；n=24（P2R-10 bank）；无 p/无显著性/无确认；LLM judge panel limited（仅 Hy4.1 vs DeepSeek generator；非第三家族/非 human）；`confirmatory_supported=0`。

## 1. 数据与固定上下文
- 查询/答案：`p2r10_bank.json`（24 clean queries；`answer` 为 gold answer；`quote1/quote2`；48 units；43 docs）；不改 bank。
- 语料：`rag_p2_arxiv_ext_bge_b.db`（255 docs/1241 chunks；body `text`/heading）。
- 臂（每 query 固定 4 种上下文，不调）：
  - `NO_CONTEXT`：无 passages；生成器仅凭 parametric knowledge 回答。
  - `BASE5`：P2R-13 raw `base_top100[:5]`（EN_RRF_B100）的 5 个 chunks（`heading+"\n"+text`）。
  - `FUSE5`：P2R-15 FUSE_RRF_B100 由 P2R-13 raw 确定性计算 `RRF(k=60)(BASE_top100, RERANK_top100)` 的 top5（同 P2R-15 公式；不新检索）。
  - `ORACLE2`：bank 两个 unit 的 acceptable chunks（各 1 个，共 2 个；仅诊断/非可部署）作为上下文。
- 上下文格式固定：按列表顺序，编号 `[1]...[m]`，文本 `chunk['text']`（body）可附 heading；不包含 doc_id/arm名/coverage/gold；生成 prompt 只含 query + passages（or 无 passages）。
- 生成器：DeepSeek v4 flash（API；与 P2R-10 bank author 同模型家族，披露）；温度/参数按 API 默认；每 arm 24 queries 分 2 batches×12；prompt 固定模板 `p2r17_gen_prompt.md`，要求中文简明比较答案、仅用给定 passages（NO_CONTEXT 用已知知识）、不足时明确说不确定、只输出 JSON 数组 `[{"pid":"...","answer":"..."}]`；技术失败同 prompt 重发一次；仍失败该 batch 记 missing → Stop（不补/不换模型）。
- 生成 QA：pid 顺序 24/24 per arm；answer 非空单行/可多行 JSON；不包含 "quote1/quote2" 原文复制检测仅记录；prompt 泄漏扫描（生成 prompt 不得含 gold answer/quote1/quote2；只可含 query+chunks；NO_CONTEXT 不含任何 chunks）。

## 2. Judge（Hy4.1 flash；盲化）
- 将 4 arms ×24 = 96 个 (query, candidate_answer, gold_answer) 以固定 seed 随机打乱、分配中性 `jid`（J001..J096），**不告诉 judge arm/generator/retrieval 结果**；每 batch 12 个，共 8 batches（`p2r17_judge_prompts/`）；每题给出 query、gold_answer、candidate_answer；不给 quote1/quote2/chunk ids/coverage。
- 固定 rubric（操作化）：
  - `score=2 (correct)`：同时覆盖比较两侧的核心结论与关键差异，必须项与 gold answer 等价，无实质性编造/与 gold 矛盾；
  - `score=1 (partial)`：只覆盖一侧或遗漏关键差异/重要限定，但无实质矛盾；
  - `score=0 (wrong/refusal/empty)`：比较方向/结论错误、与 gold 矛盾、编造事实、无关、拒答或空白；
  - 字段：`jid, score (0/1/2), both_sides (bool), difference_correct (bool), hallucinated_or_unsupported (bool), missing_key_points (list), reason (<=60字)`。
- WorkBuddy Hy4.1 flash；页脚 `Hy4.1 flash` 断言；错模型/INVALID 文件不入统计；8 batches 全 parsed；任一 missing/parse fail → Stop（不补）。Judge 是 LLM，非 human gold；Gate D panel limited（仅 Hy4.1；DeepSeek 为 generator 不独立），只作 LLM-judge diagnostic；记录角色披露。
- 可选：判完后再用 DeepSeek 作第二 judge 仅作敏感性？不做（避免 generator 自评/增加工作量）；只报 Hy4.1 单 judge，明确 limited。

## 3. 指标/分析（探索性；无 p）
- 每 arm：score 2/1/0 的 exact counts（n=24）、mean score（描述性）、both_sides count、difference_correct count、hallucinated count；逐 query 表（pid, arm, score, both_sides, difference_correct, hallucination）。
- 配对 transitions（exact counts、无 p）：`BASE5 vs NO_CONTEXT`、`FUSE5 vs NO_CONTEXT`、`FUSE5 vs BASE5`、`ORACLE2 vs BASE5`、`ORACLE2 vs FUSE5` 的 score 提升/持平/下降 2×3 表。
- Coverage–answer 关系（2×2/3×3 exact）：对 BASE5/FUSE5 的 `all_required_units@5`（P2R-13/P2R-15 定义；0/1）× judge `score=2`（yes/no）；ORACLE2 coverage=1 by construction；报告全部 24 条。验证 `all@5=1` 是否足够：列出 all@5=1 但 score<2 的 query；`all@5=0` 但 score=2 的 query（若存在，说明 quote coverage 非 answer 的必要条件）。
- 不报 p/bootstrap/CI（n=24、LLM judge limited）；不称 answer accuracy/gold；不称 RAG 端到端确认；与 retrieval 结果并列，不合并。
- 上下文/生成成本披露：4 arms × 24 answers；judge 96 answers; 生成器与 bank author 同家族；judge 与 bank clean gate 同家族（Hy4.1）；`human_blind=false/human_certified=false`。

## 4. 预检/Stop/不能说的话
- 预检：bank sha/gold answers 非空 24/24；BASE/FUSE/ORACLE2 chunks 存在/顺序正确/长度为 5,5,2（或 empty NO_CONTEXT）；生成 prompt 无 gold/按 arm 分派无混入；生成 QA/模型调用日志；judge 96 unique jid/8 batches/24 per arm 一一对应/页脚 Hy4.1；judge parse 完整；report 实际扫描（必需标签/禁词/注入坏样本必红）；protected 文件 hash。
- Stop：任一生成 batch 缺失/QA fail/模型错误；任一 judge batch 缺失/parse/incomplete/模型错误；arm 上下文混入；prompt 含 gold/answer；任何事后改 rubric/arm/query/judge/model；日志不完整/偏离未记录。
- 不能说：answer accuracy/人类校准/独立验证/confirmatory/RAG 端到端成功；reranker/FUSE 提升 answer accuracy；LLM judge=human gold；all@5=answer 充分/必要；QWK/κ/human 一致；n=24 外推；`confirmatory_supported=0`。
