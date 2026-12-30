# P2R-9B Phase A' 修正外部 arXiv 扩容预注册（2026-12-26；新主题/修正审计；非 confirmatory）

> 依据 Worker13 `worker_p2r9_corpus_audit.md` 与 `advisor_reply_p2r9.md`：扩 corpus 换更远主题；ext-only；修正 8/13-token 审计；语义 screening strict gold-answer + 47? full old answer + BGE hybrid top10 + old-330 正控；不 author/检索；不称 fresh/480 ready。
> **时序披露**：抓取/建库/确定性审计在 `p2r9b_prereg.md` 写成之前已执行（p2r9b_prereg 为执行后补记）；P2R-9B 语义 screening 前冻结本文件；不追认抓取为前瞻预注册。

## 1. 主题与抓取（已执行，记录）
- 20 条主题来自 Worker13 §5.2（drop #4/#14/#20，替换 #1/#15/#16 等；`p2r9b_queries.json`）；每主题 `_ds_search --count 30 --content --json`（20/20 batches）。
- 过滤：arxiv.org/abs、arXiv ID 2025/2026、category any-match 含 cs.CL/LG/CV/IR/SD、title+abstract≥200；canonical ID/title 去重 vs 旧 330 + P2R-9 ext 364；每主题 sha256(doc_id+salt) 确定性 cap 20（超20剔除39）；最终 **255 docs / 1241 chunks**（**订正**：15 topics≥10、5 topics<10 为 7–9（topic5=7）；topics<10=5/20=25%<1/3；**12/20 topics<12 underpowered caveat**；docs=255≥250）。旧 ID skip 261 = prev_ext 260 + old330 1。
- 建库 `rag_p2_arxiv_ext_bge_b.db`（ext-only；chunk 500/100/min10；BGE-small-zh-v1.5；metadata CC0/ToU；docs sha `1800925d…`；db sha `eb31ae65…`）；`p2r9b_ext_docs.json`。旧 ID skip 261 已记录（新主题仍与旧库有重合，但所有 kept 新 docs 与旧 330/P2R-9 ext ID/title 0 重叠）。

## 2. 确定性审计（已执行，修正 Worker13 指出的 bug）
- `audit_p2r9b_ext.py`：原始 token（不先 N() 去空白）；full old quote universe 471；old QA pairs 273。
- 结果：ID/title overlap 0；quote exact hits new **0/471**（old330 正控 129 hits）；quote **8-token shingle** hits new **0/471**（old330 正控 **113 hits**，证明 check 非空转）；old QA ascii-13/cjk-13 hits new **0/273**；dup 8-gram Jaccard≥0.8 **0**；within-ext max cos **0.9213**；family .95 **255 comps**（largest1）；cross-old max **0.9384**；chunks/doc min2/median5/max6。
- 旧 QA ascii-13 在 old330 正控 0（因旧 QA 中文/无≥13 alnum），故 CJK-13 作为中文分支；报告不作全部泄漏证明。

## 3. 旧答案语义 screening（本文件冻结后执行；strict gold-answer + BGE hybrid top10）
- 旧 answer universe（**订正为 full 314 old QA pairs**；原273缺41全部为 arXiv-native 已补筛；full314 结果 Full0/Partial1=0.32%/Not313；old330 正控48/48 Full6/Partial32/Not10）；对每条 query 用新 ext DB：BGE-small-zh-v1.5 + query instruction dense top50 + BM25 jieba heading+text top50 → RRF k60 → `bge-reranker-base`（CUDA max_length=512）→ top10（同 P2R-4/P1 冻结组件；审计用，不作为实验检索结果）。
- Judge：DeepSeek v4 flash；严格 rubric：同时给 query、gold_answer、top10 chunks；Full 仅当 top10 能完整回答且与 gold_answer 一致；Partial 当只提供部分/背景；Not 当不能回答；只输出 JSON。
- 门槛：**Full≤2% 且 Full+Partial≤5%**；命中 docs（Full+Partial 引用 doc_ids）从 fresh 池剔除并披露；>5% → Stop 重做。
- Old-330 正控：同 pipeline 在 old 330 上对固定样本（或全部273）运行，确认检索/judge 非空转；报告命中率（不作为 fresh 门槛）。
- 通过后才谈下一轮 relation/author fresh bank；不 author/不检索实验；不称 confirmatory/480 ready；`confirmatory_supported=0`。

## 4. 停止线/不能说的话
- 若 screening Full+Partial>5%、或审计不完整/实现偏离：Stop；不静默删 docs 翻案；不称 fresh；不能以 13-token 零命中代替语义审计；不称 480 ready；不翻案 P2R-7/P2R-8。


## 5. 执行后补记（Worker14 后闭合）
- full quote 546：exact new 0、old330 pos 204/204；8-token new 1 通用短语（old330 pos 183）。
- full QA 314：ascii/CJK13 new 0；missing 41 已补筛（Partial1/314=0.32%，idx1032 judge 行异常待复核）；old330 正控 48/48（Full6/Partial32/Not10）；阈值 Pass。
- 披露：255 docs 略高于250、12/20 topics<12、category any-match、top10 400 chars 截断送判180 chars、DeepSeek 同family judge、≥0.90 9 within/12 cross-old 均同主题不同论文、未做 chunk-level/first-author family；p2r9b_manifest 已建（93项）但仍缺 ToU URL/fetch timestamp/model hash 字段，caveat。
