# P2 fresh corpus 选样与构建审计（2026-12-24；仅 corpus，未 author/未跑 P2）

> 按 `advisor_reply_rag_p1_exhaust.md` A 与 `advisor_reply_rag_p2_corpus.md`：当前 v2_77 剩余池不足以做 P2（`p2_go_no_go.md`）；本轮做 document-level fresh corpus 选样、去近重、构建与审计。**尚未生成 P2 query/未 author/未运行 P2。**

## 选样流程与发现
- 扫描 `finagent/docs` + `factor-falsification` 非 v2_77 md：5398 extra；过滤 `_tmp`/backup/archive/tmp、size 1–50KB、非空/唯一 sha256、alnum>=500、且不含旧 annotated quote/keyword（stripped>=8）：**clean 4529 docs / 74 parent dirs**。
- 首版简单随机 180 docs：**108/180 来自 `anchor/handoff`**（目录过集中）→ 判定不合格，改为 **parent dir cap3 + seed 20261224**：162 docs / 74 dirs（每 dir≤3）。
- 近重复审计（fresh 内部 & 对旧 v2_77，embedding cosine）：
  - 162-doc 版发现 fresh 内 9 个跨 doc 近重对（>0.95；如 audit-20261013/20261017、alias-ladder q3/q5、marathon/ext 多个 README）；对旧库 1 个 doc（pead-residual user-adjudication-memo）有 >0.95 chunk 重（max .972）。
  - 剔除参与 >0.95 跨 doc/对旧近重的 10 docs（不事后按结果；仅 corpus 质量控制）→ **152 docs / 69 dirs / 3817 chunks / dim512**；doc_id 与 v2_77 交集 0；old quote leak chunks 0。
- 冻结产物：`p2_fresh_docs_clean_nodup.json`（152 docs manifest）、`rag_p2_fresh_bge.db`、`corpus_stats_p2_fresh.json`（sources sha256 `f1b262...`，model BGE-small-zh-v1.5 GPU，max_chars500/min10/overlap100，heading-only skip 331）。

## 审计统计（`p2_fresh_corpus_audit.json`）
- chunks/doc：min 3、p25 10、median 15.5、p75 35、max 108；chunks 3817，heading-only in DB 0。
- BGE token len：min 7、p25 157、median 241、p75 311、max 496；**>512 = 0**（无截断）。
- table line ratio mean .219；code line ratio .021；前版 408/331 skipped heading-only（纯标题）。
- embedding cross old v2_77：max cosine **0.891**（>0.95=0，>0.90=0）；within fresh cross-doc：max **0.9395**（>0.95=0，>0.90=18 chunks 仍标 family 敏感性 candidate）。
- 标题前缀：150 unique / 152 docs（少数重复 `# 分片报告` 3 docs 等）→ 需 P2 前 doc family/version 审查。

## 尚缺（Go 前置，不执行 author）
- **旧结论可答性泄漏**：未用旧 P1/旧 multi39 问题+gold answer 对 fresh corpus 做检索+LLM/人工审计（仅做了旧 quote/keyword 词面 leak=0，不等于旧结论不可答）。
- **doc family/version 隔离**：parent dir cap 只是目录级，仍需跨目录同源/版本/标题 family 聚类与剔除敏感性（18 chunks >0.90 需人工/LLM 审查）。
- **模型配置**：P1 author=DeepSeek, decomp=Hy4.1；P2 若 author=Hy4.1 flash（WorkBuddy 用户指定）+ decomp=DeepSeek API 属 **role-swapped**（两个 family 已在 P1 出现），不能叫“全新 author+decomp”；若要求全新 family 当前配置 No-Go；需预注册 role-swapped 标签与 pilot（20–30 docs）valid≥90% 等停止条件。
- **n/power**：152 docs 可支撑 cap2/doc 最多 304 source slots（约152 pairs），若 n≈240 valid 需每 doc 多 pair（需预注册 cap 与 cluster bootstrap），不能事后补；先 audit/pilot 再定 n。

## 结论
- Corpus 构建与去近重完成：**152 docs/3817 chunks/旧 quote leak0/对旧库 cosine<0.891/无 >0.95 近重**，是 document-level fresh 可用起点；但 Go 仍需：旧结论可答性审计、doc family/version 隔离、role-swapped 模型配置预注册、author pilot。
- 当前**未启动 P2 author/query/decomp/retrieval**；P1 维持 frozen；`confirmatory_supported=0`、`status=frozen_no_confirmatory` 不变。

## 语义可答性审计（旧 P1/multi39 vs fresh corpus；2026-12-24）
- 顾问 `advisor_reply_rag_fresh_audit2.md`：P2 当前 No-Go；仅 A 语义可答性审计 Go；阈值 **Full ≤2% 且 Full+Partial ≤5%**（~≤3/159、≤8/159）；13-gram 阳性层 Full+Partial >10% 也停；单 family 驱动 leak 也停。定义：Full=top-k fresh chunks 支持旧 gold_answer 全部关键 units；Partial=支持部分/泛结论但缺关键条件/数值；Not=无/矛盾/仅术语重合；独立 LLM judge 盲于 13-gram 分组，读 query+gold+fresh evidence 并引 chunk。
- 执行：旧 P1 120 + multi39 39 =159 queries 用 fresh corpus 做同 pipeline B=50→top10（`old_queries_for_fresh_audit.jsonl` → `results_fresh_for_old_queries.json`）；快速筛选样本 **65**（29 个 13-gram 阳性 + 36 随机阴性；`fresh_answerability_audit_sample.json`），DeepSeek deepseek-v4-flash LLM audit（**author 同 family，非独立 judge；仅 screening，非最终授权**；`fresh_answerability_audit_results.json`）：65/65 解析。
- 结果：**Full 0/65**；**Partial 25/65 = 38.5%**；Not 40/65=61.5%。分层：13-gram 阳性 layer **Partial 14/29 = 48.3%**；阴性 sample Partial 11/36=30.6%；P1 subset Partial 21/54=38.9%；multi39 subset Partial 4/11=36.4%。
- **判定：Full+Partial 38.5% ≫ 5% 阈值、阳性层 48.3% ≫10% → 按顾问阈值 P2 fresh corpus 语义可答性审计失败 → P2 当前 No-Go**。不得把 13-gram/n-gram 当纯 noise，也不得靠剔 97 docs（仅剩 52 docs 不足）；不能授权 P2 author/P2 query。
- 局限：LLM audit 与旧 author 同 family、未见人类 κ、仅 screening 65/159；但即使只作 screening，失败已明确，按预注册阈值停止，不允许改阈值/换 judge/事后排除以过关。
- 结论：当前 FinAgent 内部新文档与旧 P1/multi39 同 repo/主题，部分旧结论仍可由 fresh docs 支持；**需要换外部/新领域文档 corpus（读不到旧结论）** 或重新定义“可答性”并预注册更低阈值（不建议）；P2 不授权。产物：`fresh_answerability_audit_sample.json`、`fresh_answerability_audit_results.json`、`fresh_answerability_judge_mapping.json`、`build_fresh_answerability_judge.py`、`results_fresh_for_old_queries.json`。
