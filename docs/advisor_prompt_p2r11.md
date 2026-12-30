你是 RAG 实验审稿人。请短答（中文、分点、≤900 字）。

背景：P2R-10 已在 P2R-9B ext-only corpus（255 docs/1241 chunks/20 topics；与旧330 doc ID/title 0 overlap，但 nearest-old doc cosine median .842、≥.85 105/255）上用 seed/cap/author v4.2/独立 Hy4.1 semantic audit 得到 24 clean 的 frozen bank（43 unique docs/48 units/13 topics；5 docs 复用 2 次；1 near-dup quote HQ10/HQ21 同 doc LCS30；每 unit 恰 1 个 acceptable chunk）。P2R-11 拟在该 bank 做检索/decomp 新预注册（exploratory，非 confirmatory）。

拟议设计（详见 `p2r11_proposal.md`）：
1) 两条 pre-registered primary contrasts（family，不择优）：(a) 复现 P2R-7 的 A2_decomp vs D_B100，all_required_units@5，候选预算 200=200；(b) 新机制 A2_div_docmerge vs D_B100：同样子查询检索（MiniLM 中英翻译 query dense top50 + 英文翻译 BM25 50 → RRF k60 top50），但合并时贪心优先选 doc_id 尚未出现在已选列表的候选（确定性 prefix 一致，不拼列表）。两臂都披露 query-side 2× 成本。
2) 翻译：DeepSeek v4 flash 复用 P2R-7 零 entity 示例模板（24 full + 48 subq）；Hy4.1 独立审计 fail≥3/24(full)、≥3/48(subq)→Stop。
3) 分解：Hy4.1 WorkBuddy v1 prompt（2×12 batches；技术失败重发一次，仍失败 fallback k=1 ITT），DeepSeek fidelity（无 gold）fail≥3/24→Stop + leakage（含 gold 仅 Stop）任一 leak→Stop。
4) 统计：n=24 描述性；无 p 值/显著性/非劣；query bootstrap 标 unclustered_display；doc two-way pigeonhole bootstrap + topic-cluster bootstrap 仅 post-hoc sensitivity；LODO 范围/变号；shared-doc/near-dup 排除 sensitivity；共享依赖下禁止确认性 cluster 结论。
5) 停止线：gold 重算不一致/A_u 空、审计失败/incomplete、confirmed leak、D_dup sanity 失败、模型页脚错、未记录偏离。

请短答：
Q1) 两条 contrasts 作为 family 是否可冻结？是否应只留一条 primary（哪条），避免多重性/事后再解释？
Q2) A2_div_docmerge 的 doc-diversity 贪心定义有没有明显漏洞（例如把不相干 doc 塞进 top5 反而降 recall、与 gold 无关的 doc 偏好）？应如何表述假设/边界？
Q3) 新 bank 43 docs/13 topics/18/24 pairs 触 nearest-old≥.85、5 shared docs、HQ10/HQ21 near-dup：统计上最少应报哪些敏感性？哪些结论必须禁止？
Q4) 翻译/分解审计阈值、fallback 与模型角色（DeepSeek vs Hy4.1 cross-family guardrail）是否合理？有没有遗漏的 Stop 条件或不能说的话？请只给可执行修改意见。