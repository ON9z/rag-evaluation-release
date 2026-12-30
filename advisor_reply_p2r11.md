# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-27

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请短答（中文、分点、≤900 字）。
> 
> 背景：P2R-10 已在 P2R-9B ext-only corpus（255 docs/1241 chunks/20 topics；与旧330 doc ID/title 0 overlap，但 nearest-old doc cosine median .842、≥.85 105/255）上用 seed/cap/author v4.2/独立 Hy4.1 semantic audit 得到 24 clean 的 frozen bank（43 unique docs/48 units/13 topics；5 docs 复用 2 次；1 near-dup quote HQ10/HQ21 同 doc LCS30；每 unit 恰 1 个 acceptable chunk）。P2R-11 拟在该 bank 做检索/decomp 新预注册（exploratory，非 confirmatory）。
> 
> 拟议设计（详见 `p2r11_proposal.md`）：
> 1) 两条 pre-registered primary contrasts（family，不择优）：(a) 复现 P2R-7 的 A2_decomp vs D_B100，all_required_units@5，候选预算 200=200；(b) 新机制 A2_div_docmerge vs D_B100：同样子查询检索（MiniLM 中英翻译 query dense top50 + 英文翻译 BM25 50 → RRF k60 top50），但合并时贪心优先选 doc_id 尚未出现在已选列表的候选（确定性 prefix 一致，不拼列表）。两臂都披露 query-side 2× 成本。
> 2) 翻译：DeepSeek v4 flash 复用 P2R-7 零 entity 示例模板（24 full + 48 subq）；Hy4.1 独立审计 fail≥3/24(full)、≥3/48(subq)→Stop。
> 3) 分解：Hy4.1 WorkBuddy v1 prompt（2×12 batches；技术失败重发一次，仍失败 fallback k=1 ITT），DeepSeek fidelity（无 gold）fail≥3/24→Stop + leakage（含 gold 仅 Stop）任一 leak→Stop。
> 4) 统计：n=24 描述性；无 p 值/显著性/非劣；query bootstrap 标 unclustered_display；doc two-way pigeonhole bootstrap + topic-cluster bootstrap 仅 post-hoc sensitivity；LODO 范围/变号；shared-doc/near-dup 排除 sensitivity；共享依赖下禁止确认性 cluster 结论。
> 5) 停止线：gold 重算不一致/A_u 空、审计失败/incomplete、confirmed leak、D_dup sanity 失败、模型页脚错、未记录偏离。
> 
> 请短答：
> Q1) 两条 contrasts 作为 family 是否可冻结？是否应只留一条 primary（哪条），避免多重性/事后再解释？
> Q2) A2_div_docmerge 的 doc-diversity 贪心定义有没有明显漏洞（例如把不相干 doc 塞进 top5 反而降 recall、与 gold 无关的 doc 偏好）？应如何表述假设/边界？
> Q3) 新 bank 43 docs/13 topics/18/24 pairs 触 nearest-old≥.85、5 shared docs、HQ10/HQ21 near-dup：统计上最少应报哪些敏感性？哪些结论必须禁止？
> Q4) 翻译/分解审计阈值、fallback 与模型角色（DeepSeek vs Hy4.1 cross-family guardrail）是否合理？有没有遗漏的 Stop 条件或不能说的话？请只给可执行修改意见。

---

## 顾问答复

1) **Q1**：两条 contrast 只能作为 exploratory 描述性 family 冻结；若要避免事后择优，应只留一条 primary。建议保留 (a) A2_decomp vs D_B100 作复现锚点，(b) 降 secondary。若核心科学问题是 doc-merge 新机制，则 primary 必须改为 **A2_div_docmerge vs 同子查询检索的标准合并臂 A2_standard**，而非 vs D_B100；否则 (b) 混合了分解与合并效应，不能解释为 diversity 机制。两臂同报 query-side 2× 成本，不做 p 值/择优叙事。

2) **Q2**：有明显漏洞。doc_id 多样性≠unit 覆盖；贪心插入未见 doc 会把不相干 doc 塞入 top5，并挤掉同一 doc 内多个 required units 的 acceptable chunk，降低 all_required@5。应冻结：同检索、同预算、同 RRF 后仅改合并规则；确定性 tie-break；保持 prefix 一致；不得用 gold 选 doc；同时报 required-unit recall、doc 冗余率、被挤出率与负结果。假设边界只能表述为“在冗余 doc 占用 top-k 且多 unit 跨 doc 时，doc 去重可能降低检索冗余、改善覆盖”，不得说普遍提升 recall。

3) **Q3**：至少报：①按 nearest-old≥.85 分层/剔除高相似 105 docs 的敏感性；②剔除 5 shared docs；③分别排除 HQ10/HQ21 及两者同时排除；④LODO doc/topic 范围与变号；⑤doc two-way pigeonhole 与 topic-cluster bootstrap 仅 post-hoc；⑥逐 topic 结果及 query bootstrap 明标 unclustered。必须禁止：确认性 cluster 推断、显著性/非劣、把 24 当独立样本、宣称新库与旧库独立或无污染、把高相似/共享 doc 结果外推、在无匹配 A2_standard 时宣称 doc-merge 机制成立。

4) **Q4**：现阈值可作为非关键错误线，但须先定义“critical error”：实体/否定/数字/操作词错误、gold 泄漏、query 与子查询语义反转任一即 Stop，不能允许 3/48 漏过关键错误。Hy4.1 跨家族审计合理但非人工金标；需盲审、失败项二次裁决并记录哈希/版本。DeepSeek fidelity 无 gold 只能作弱检查。fallback k=1 ITT 可冻结，但仅限预定义技术失败、仅重发一次、全量入 ITT，并报 complete-case 与 fallback 率分臂差异。补 Stop：未裁决审计冲突、gold/unit 映射不一致、配置/seed/模型 hash 漂移、日志不完整、分臂缺失/fallback 不平衡、发现未标记 shared/near-dup。不能说“已证明无泄漏/无污染”“Hy4.1 独立验证”“clean bank 与旧库无关”“确认性/显著/非劣/聚类结论”。
