# P2R-9B Phase A' 修正外部 arXiv 语料审计报告（2026-12-26）→ **Audit Pass（带 caveat；non-confirmatory fresh-for-P2R-9B）**

> 预注册 `p2r9b_prereg.md`（执行后补记，暴露披露）；顾问 `advisor_reply_p2r9.md`；Worker13 `worker_p2r9_corpus_audit.md`；Worker14 `worker_p2r9b_corpus_audit.md`。**ext-only；未 author/未 relation/未实验检索；非 confirmatory；不称 480 ready；不触碰 P2R-7/P2R-8 结论。**

## 1. 语料构建（ext-only；Worker14 独立复算）
- 20 主题（Worker13 §5.2 替换版：drop #4/#14/#20 等；`p2r9b_queries.json`），每主题 `_ds_search --count 30 --content --json`；600 results。
- 过滤：not_2025_26 skip **31**；old_id dup **261 = prev_ext 260 + 旧330 1**；within_id 14；category any-match skip **0**（ALLOWED 任一命中；all 255 含允许类别；仅 any-match 语义，非主类别筛选）；cap20/topic 剔 **39**；最终 **255 docs / 1241 chunks**（docs sha `1800925d…`；DB sha `eb31ae65…`）。
- 每主题 docs：15 topics ≥10、5 topics <10（#3,5,6,13,17；<10 25% <1/3 stop 线）；**12/20 topics <12（underpowered 60%，caveat）**；topic 5=7（非 8–10）；已订正 prereg 原错误数字。
- chunks/doc min2/median5/max6；chunk 字符 min11/median499/max570（1 条 >500，overlap 拼接导致；meta max_chars=500 应披露）；title-only chunks 255（每 doc 首 chunk）；抽取污染 0；嵌入 norm≈1、NaN 0。
- 建库 `rag_p2_arxiv_ext_bge_b.db`（仅新 docs；500/100/min10；BGE-small-zh-v1.5；metadata CC0/ToU；`p2r9b_ext_docs.json`、`corpus_stats_p2_arxiv_ext_b.json`）。

## 2. 确定性审计（full universe；Worker14 指出缺口已补）
- 旧 quote **full 546**（含 p2r6_clean22/p2r6/p2r3/p2r6b valid 等；原471缺75已补）：new **exact 0/546**；old330 正控 **204/204**；8-token new **1 条通用短语**（MemGAS quote `outperforms state-of-the-art methods on both`；6-gram 最大覆盖 .333，>0.5=0；实质无 quote 复用，但不可写“8-token 全零”）；old330 8-token 正控 **183**。
- 旧 QA **full 314**（原273缺41已补）：new ascii-13 **0/314**、CJK-13 **0/314**；old330 正控 ascii/cjk13 0（旧 docs 英文）；合成 13-CJK 注入测试证明 cjk 分支可红；备注旧 QA 中 89/546 item 有≥13 alnum，原“全中文/无13 token”表述不准确，已订正。
- ID/title overlap old+prev_ext **0/0**；abstract 8-gram Jaccard max 0.005（≥0.8 0）；within-ext doc-mean cos max **0.9213**（≥0.90 9 对、≥0.95 0）；family .95 **255 comps**（largest1）；cross-old max **0.9384**（≥0.90 12 对、≥0.95 0）；均为同主题不同论文、无同篇/title/ID 重叠；未做 chunk-level >.95/first-author family（caveat）。

## 3. 旧答案语义可答性 screening（full old QA 314；strict gold-answer；BGE hybrid+rerank top10）
- 旧 QA full **314** 对（273 原有 + 41 缺失补筛）；每 query 用新 ext DB：BGE-small-zh-v1.5 + instruction dense50 + BM25 jieba heading+text50 → RRF k60 → bge-reranker-base top10；DeepSeek strict gold-answer rubric（query+gold_answer+top10 chunks）。
- 结果：**Full 0/314 (0%)；Partial 1/314 = 0.32%（idx1032）；Not 313/314**；按阈值 Full≤2% 且 Full+Partial≤5% → **Pass**（0.32%≤5%）。
  - 唯一 Partial（idx1032，Worker15 复核为**实质性 Partial**，不是 judge 行错误）：doc_ids `arxiv:2503.11127`（top10 rank4/8）与 `arxiv:2601.23149`（rank6）；前者在 P2R-10 的 HQ37 中出现且 HQ37 deterministic invalid（duplicate_bank_quote），后者未进 pairs40；发布 bank 前必须程序断言 final bank docs 与这2 doc交集=0。阈值 0.32%≤5% 仍 Pass。
- **old-330 正控 48/48**（同 pipeline/judge）：Full 6、Partial 32、Not 10（judge 可红；非恒 Not、管线非空转）；正控为 48 样本，不是全314。
- 披露：top10 以 400 字符存储、prompt 仅取前180字符（43.9% 新 chunks/57.5% 正控恰好截断 → 只会少报命中，放水方向）；judge 为 DeepSeek v4-flash 同 author family，非独立 judge；screening 为审计用非实验检索；ext-only、与旧330/p2r9 ext ID/title 0 重叠；仍不称 confirmatory。

## 4. 结论 / 下一步
- **P2R-9B Phase A' Audit Pass with caveats**：255 docs/1241 chunks ext-only；full 546 quotes exact 0（1 generic 8-token 短语）、full 314 QA ascii/cjk13 0、full 314 QA semantic screening Full+Partial 0.32%≤5%（old330 正控 48: 6 Full/32 Partial 证明 judge 有效）；ID/title/dup/family 审计通过。
- **Caveats**：docs 255 仅略高于 250 底线，12/20 topics <12 underpowered 60%；1 个 generic 8-token quote collision；1 个 Partial judge 行不一致；top10 截断；同家族 judge；category any-match 名义过滤；未做 chunk-level/first-author family；不称 480 ready/confirmatory；`confirmatory_supported=0`。
- 下一步：可用 ext-only `p2r9b` 作 **non-confirmatory fresh-for-P2R-9B** 语料，另立新预注册做 relation judge → author v4.1/v4.2 → Hy4.1 audit → fresh bank（24 clean target），不触碰旧 P2R-7/P2R-8 结果；不把本轮当 confirmatory/480/总体；P2R-2 Stop 不翻案。

## 5. 文件
`p2r9b_prereg.md`, `p2r9b_queries.json`, `p2r9b_batch_1..20.json`, `build_p2r9b_ext_corpus.py`, `p2r9b_ext_docs.json`, `rag_p2_arxiv_ext_bge_b.db`, `corpus_stats_p2_arxiv_ext_b.json`, `audit_p2r9b_ext.py`, `p2r9b_ext_audit.json`, `p2r9b_full_old_quotes.json`, `p2r9b_full_old_qa.json`, `p2r9b_old_qa.json`, `p2r9b_missing_qa.json`, `p2r9b_screen_retrieve.py`, `p2r9b_screen_retrieved.json`, `p2r9b_screen_retrieved_missing.json`, `p2r9b_screen_prompts/`, `p2r9b_screen_missing_prompts/`, `p2r9b_screen_reply_*.md`, `p2r9b_screen_missing_reply_*.md`, `p2r9b_screen_results.json`, `p2r9b_screen_missing_results.json`, `p2r9b_screen_retrieved_old48.json`, `p2r9b_screen_old_prompts/`, `p2r9b_screen_old_reply_*.md`, `p2r9b_screen_old48_results.json`, `p2r9b_report.md`, `worker_p2r9b_corpus_audit.md`, `p2r9b_manifest.json`。
