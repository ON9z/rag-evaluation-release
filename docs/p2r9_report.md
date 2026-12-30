# P2R-9 Phase A 外部 arXiv 新主题扩容报告（2026-12-26）→ 语料构建通过确定性审计；旧答案语义 screening 20.8% > 5% → **Phase A Audit Stop**

> 预注册 `p2r9_prereg.md`；顾问 `advisor_reply_p2r9.md`；Worker13 `worker_p2r9_corpus_audit.md`（若已完成见文件）。**仅 Phase A 取新 docs + 审计；未 author/未 relation judge/未跑实验检索；非 confirmatory；不触碰 P2R-7/P2R-8 结论。**

## 1. 抓取与新语料（ext-only）
- 20 个新主题（`p2r9_queries.json`，避免旧 18 主题）；每主题 `_ds_search --count 20 --content --json`；20/20 batches 返回。
- 过滤：arxiv.org/abs、2025/2026 arXiv ID、title+abstract≥200 chars；去重：旧 ID 3、within ID 19、非目标年份 14 跳过；最终 **364 new docs / 1724 chunks**（20 topics 每主题 16–20 docs，均≥12；无 underpowered topic）。
- 建库：`rag_p2_arxiv_ext_bge.db`（**仅新 docs**；chunk 500/100/min10；BGE-small-zh-v1.5 embedding；metadata CC0/ToU 记录；不下载全文）；docs sha `759c92ed…`；db sha `aefcc599…`；chunks/doc min1/median5/max6；`corpus_stats_p2_arxiv_ext.json`。

## 2. 确定性审计（部分被 Worker13 撤回，见 §2b）
- ID overlap old **0**；normalized title overlap old **0**。
- 旧 quotes（仅覆盖 129/204 arXiv-bank quotes）：normalized exact in new chunks **0**（Worker13 复核 0/306；正控 old 330 204/204 命中）；但“8-token shingle 0”因脚本对 N() 去空白文本再按空格 tokenize 而**结构性恒真，已撤回**；legacy 102 + sealed_b 240 quotes 未被检查。
- 旧 queries/answers 的 13-token/exact_norm “0” **结构性失明已撤回**：186 条旧 query/answer 为中文（0 all-ASCII；仅 2/186 query 与 76/186 answer 含≥13 alnum token）；不能用该零命中证明无泄漏。
- duplicate：abstract 8-gram Jaccard≥0.8 pairs **0**；family .95 components **363**（largest 2）；cross-old BGE doc cos max **0.9233**。
- 每主题 docs 16–20；chunks/doc median 5/max 6。

## 2b. Worker13 增补/撤回（必须同读）
- 撤回：8-token shingle 0、旧 query/answer 13-token 0（脚本结构性恒真/中文失明）；旧 quote 检查仅覆盖 129/204。保留的确定性结论仅：ID/title overlap 0、exact old-quote N hits 0（检查范围内）、abstract 8-gram Jaccard max 0.0101、无 token>512 截断、extraction contamination 0。
- Category 过滤未实现：29/364（8%）在 cs.CL/LG/CV/IR/SD 外或无法解析；within-ext 1 对 cos≥0.95（2604.27598 vs 2507.00920, .9561；titles/authors 不同、8-gram Jaccard 0）待人工处置；9 cross-old docs ≥0.90；4 个 first-author clusters of 2（姓名可能碰撞）。
- 校准：old 330 内部 cross-topic nearest cos≥0.85 为 66% median；ext cross-old 50% ≥0.85、max .9233 < old internal .9492；old 330 上 BGE dense top5 仅 27/48 命中 gold doc → partial hits 是 topic adjacency 基线级，不能称 corpus-level old-answer leakage。

## 3. 旧答案语义可答性 screening（审计用，不是实验检索；20.8% 不可与旧 0/65 直接比较）
- 旧 queries：final24 24 + P2R-6B bank 24 = **48**；用新 ext chunks 的 MiniLM 嵌入（max_seq256）取 top5（仅审计，不作为实验检索）；DeepSeek judge（`p2r9_screen_prompts/`，label Full/Partial/Not）。
- 结果：**Full 0/48；Partial 10/48 = 20.83%；Not 38/48**（IDs: p2r3_RP18/20/25/26/31/32/35, p2r6b_HP04/07/08）。
- 按保守阈值（Full≤2% 且 Full+Partial≤5%）：**Full+Partial 20.83% > 5% → Audit Stop 成立**；但 Worker13 指出与旧 0/65 存在 4 轴 rubric drift（query-only vs query+gold_answer；MiniLM top5 vs BGE hybrid top10；loose Partial vs gold-answer-anchored；48 vs 65 FinAgent answers），10 个 Partial 证据均为“未提/未比较旧目标”，其中 7/10 来自主题 #4/#20；**不能把 20.8% 报成旧答案泄漏率或与旧 0/65 比较**。
- 按 `advisor_reply_p2r9.md` / `p2r9_prereg.md` 停止线：Phase A **Audit Stop**；不进入 author/relation/fresh bank；不将本 ext corpus 用于 confirmatory/fresh 声明；不静默删命中 docs 试图翻案。

## 4. 结论与下一步（Worker13 建议纳入）
- P2R-9 Phase A 得到 364 docs/1724 chunks 新语料；ID/title/exact-quote（129/204 范围）/dup/family 通过，但 8-token 与 13-token 零命中因结构性失明已撤回；旧答案语义 screening 20.8% >5% → **Audit Stop**，未 author、未检索；`confirmatory_supported=0`；P2R-7/P2R-8 结果不变。
- 下一步（**P2R-9B 新预注册**）：修正协议——gold_answer + strict prior rubric + 同 BGE hybrid_rerank B=50→top10 + full old-answer universe + old-330 positive control；阈值 Full≤2% 且 Full+Partial≤5%；主题 drop #4/#14/#20（旧 ID/高 overlap），替换 #1/#15/#16 等（见 `worker_p2r9_corpus_audit.md` §5.2 的 20 条推荐 queries：3D point cloud、knowledge editing/unlearning、speculative decoding、continual learning/model merging、medical imaging、MoE 等）；count=20 可考虑 count=30+deterministic cap20/topic；364 docs 仅够 24 clean 约 50–95 relation-yes，480 需 Phase B 60–100 主题/2,500–3,000 docs；不称 fresh/480 ready；Stop 维持。

## 5. 文件
`p2r9_prereg.md`, `p2r9_queries.json`, `p2r9_batch_1..20.json`, `build_p2r9_ext_corpus.py`, `p2r9_ext_docs.json`, `rag_p2_arxiv_ext_bge.db`, `corpus_stats_p2_arxiv_ext.json`, `audit_p2r9_ext.py`, `p2r9_ext_audit.json`, `p2r9_screen_queries.json`, `p2r9_screen_prompts/`, `p2r9_screen_reply_1..4.md`, `p2r9_screen_results.json`, `p2r9_report.md`, `advisor_reply_p2r9.md`, `worker_p2r9_corpus_audit.md`, `p2r9_manifest.json`。
