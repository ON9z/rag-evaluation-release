你是 RAG 评测审稿人。请严格审查以下「定义一致性审计发现 + 下一步优先级」，不要客套。背景 2026-12-24，77 篇私有文档 v2_77=7317 chunks；所有 query 为 synthetic LLM，非人类盲测。

一、刚完成的审计（可复现脚本 `audit_definitions_v3.py` / `audit_definitions_v3_results.json`）确认的问题：
1) `definitions_spec.md` 写 `gold_chunks(q;C) = {c∈C: doc(c)=gold_doc(q) ∧ norm(text(c)) 含 norm(keyword(q))}` 且 `acceptable_chunks(q;C) 等同 gold_chunks`。但实际有至少三套规则：
   - `queries_annotated.jsonl`（orig28/para28/new22/expanded22 等）：gold_doc 内含 gold_keyword（raw `.lower()` 子串）；
   - `queries_single24_annotated` / `queries_para24_annotated`：gold_doc 内含 advisor `gold_quote` 的“去空白子串”，不是 keyword 规则；
   - `queries_multi39_annotated`：没有顶层 acceptable_chunks，只有 `required_quotes[*].acceptable_chunks`（每 unit 按 quote 去空白锚定，且只在该 unit 源 doc 内搜索）。
   当前数据上 quote 规则与 keyword 规则在 single24/para24 恰好给出相同 chunk 集（0 diffs），但定义文本与实现不一致，未来换词/换库会分叉。
2) 归一化未定义且实现不一致：annotate_queries.py 用 raw `.lower()` 子串；parse_single2_expand/parse_multi3/eval_evidence_units 用 `re.sub(r'\s+','',s)`（去空白，不 casefold、不 NFKC）。在 v2_77 旧 keyword 50 条记录上 raw-lower vs 折叠空白+lower 差异 0；quote 全局出现检查：multi39 78 units 与 single24/para24 48 units 在 gold_doc 外均无额外出现（outside acceptable=0），所以当前数字不变；但规范没有写明实际归一化函数。
3) `queries_single24_annotated.jsonl` 24/24 `gold_keywords[*].occurrences` 为空列表；其中 12 条 `lexical_support_presence="present"` 但 occurrences 为空（不一致）；`para24` 24/24 occurrences 也为空且无 lexical_support_presence 字段。`definitions_spec.md` 却写 gold_keywords 列出全部 occurrence。
4) `doc_first_occ_hit@k` 定义依赖完整候选列表深度：multi39 BGE B=50 时 hit@5=36/39、mrr10=0.6186；B=100 时 hit@5=35/39、mrr10=0.6007（字段同名，结果文件 candidate_depth 不同）。规范写“当前实现 depth=50”，但代码 `RAG_TOP_CAND` 改变 depth 后指标名不变 → 跨深度不可直接比。
5) `all_required_units@k` 的 registry 写“若 m 个 unit 在同 chunk 需按 unit 去重/布尔公式另记（当前按 quote 分别计）”，语义含糊：当前实现是每个 required unit 独立布尔 covered，all=AND；一个 chunk 同时覆盖两个 unit 时两个 unit 各算 covered，all 成功，不分母去重。需要明确 unit 是覆盖判定的原子，不是独立样本；distinct_source_all@5 只是 doc 来源诊断，不等于 unit 覆盖。
6) 其他 stale/格式错误：`evidence_unit_protocol.md` 写“27/28 exact、1/28 whitespace_stripped”，实际 evidence_units.jsonl 90 units=89 exact+1 whitespace_stripped；`annotation_protocol.md` 示例 JSON 中 answerability 出现两次（先 answerable/unanswerable/ambiguous，后又 not_assessed），且示例未包含 multi39 的 `required_quotes` 字段；`metric_registry` 个别说明模糊。

二、此前已验证的 RAG 结论（供判断是否受这些定义修订影响）：
- 77 docs / multi39 BGE baseline `all_required_units@5`=28/39=71.79%，unit recall 66/78=84.62%，distinct_source 71.79%；B100 baseline 28/39=71.79%；union top50 oracle 35/39=89.74%。
- query decomposition 探索性 primary 32/39=82.05% vs baseline 28/39（+5/-1，exact McNemar p=.2188），按预注册仅探索性趋势；post-hoc union→原 query rerank 29/39；single24/para24 sanity hit@5 100/100、79.17/79.17（n=24 不证非劣）。
- answer pilot/judge 仅 LLM-LLM consensus（无 human κ），非 answer accuracy。

三、请审查并回答：
1) 这些定义问题中哪些必须立即修正、哪些只是文档瑕疵？修 `definitions_spec.md`/`metric_registry.md`/`annotation_protocol.md`/`evidence_unit_protocol.md` 并补 `gold_keywords.occurrences` 是否正确？还是应保留历史文件不动、另建 v3 修正版并标 provenance？是否需要重算/改名任何已报数值（尤其 doc_first_occ hit 跨 B50/B100、single24/para24 lexical_support_presence、所有依赖 acceptable_chunks 的指标）？
2) “必要/充分条件”层面，还有哪些被混淆或写错的：all_required_units 的 unit 原子性与同 chunk 覆盖、acceptable_chunks 只在 gold_doc 内搜索 vs 全 corpus 出现、keyword vs quote 锚定、any-hit vs recall、distinct_source_all、doc_first_occ 深度依赖、m=0/无 acceptable chunk 分母。请逐项给严格定义修正。
3) 下一步优先级：在 prompt 审查后（见 `heldout_prompt_audit.md`），独立 author heldout 现在受模型锁定/独立作者可用性限制（WorkBuddy UI 会回退“均衡”路由、不显示锁定模型；DeepSeek 只能作同作者复现）。您认为下一步最高信息量是：
   A. 先做定义/标签修订 + 全量重算审计（只改文档/标签，无新模型调用），确认既有数字哪些变/不变；
   B. 用已修正 prompt v2 做同 author、新 item 的 n≈120 预注册复现（只作探索/效应量估计，不称独立确认），并补 B50/B100/same-k 改写/分解四臂；
   C. 做 score-aware 子查询合并（需重存子查询 rerank 分数，仅 multi39 post-hoc 诊断，不确认）；
   D. 暂停新实验，等待真正独立 author/人工校准资源。
   请排序并给停止条件；若选 B，同 author 结论能写到什么程度？若选 A，修完后还剩什么未解决必要条件？
4) 请指出我们知识储备/主次上的盲点：是否还有什么定义或实验设计问题被忽略（例如 hidden test contamination、chunk overlap duplicate evidence slots、answer-level vs retrieval coverage 的边界、LLM author 自偏好）？

请输出：结论、逐项定义修正、必须重算/不能重算清单、优先级与停止条件、不能说的话。
