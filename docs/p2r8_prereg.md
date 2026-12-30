# P2R-8 same-bank 关系保留分解 + 对称 RRF 机制探针预注册（2026-12-26；探索性，非验证）

> 顾问 `advisor_reply_p2r8.md`：选 (1) 一次性冻结机制探针；不称验证/不替代 P2R-7 primary；先不扩 corpus。Prompt v2 最小修改：保留 relation_type/axis/两侧对象且两子查询均携带关系与共同轴；**唯一主 merge = 对称 RRF k=60**（对 S1/S2 交换严格对称；缺失贡献0；平局按 min rank、再 doc_id、再 chunk_id）。条件面板 = prompt {v1,v2} × order {原序,swap} × merge {3/2 quota, RRF}；主关注固定 **v2+RRF**；不做 A3/不调参/不补样；audit 全部 24，HP03 单列不排除。

## 冻结
- 数据 `p2r6b_bank.json`（24 clean/48 units/46 docs）；gold 0-based 48/48；P2R-7 v1 decomp 与检索结果已存在（v1 不重跑/不修改）。
- v2 decomp prompt `p2r8_decomp_prompts/`（Hy4.1 WorkBuddy，2×12，只传 pid+query，无 gold/docs；要求 relation_type/axis/s1/s2，保留关系与共同轴，禁止互相独立化；其余与 v1 相同）；seed/模型/解码冻结；仅生成一次，不按结果重发。技术失败同 prompt 重发一次；仍失败 fallback k=1 D_B50（ITT），>4/24 Stop。
- 子查询翻译：零 query-specific entity 示例 prompt（DeepSeek v4 flash，48 条一次）；审计 Hy4.1 全部 48；任何泄漏/≥3/48 fail Stop；与 P2R-7 同规则。
- Decomp 审计（DeepSeek，检索前）：fidelity 无 gold（同一 rubric + relation_preserved/relation_type/axis 检查；relation_preserved=false 计 fail）；leakage 含 gold 仅 Stop；全部 24；任何 leakage 或 ≥3/24 fail 或 relation_preserved=false 任一 → **机制探针 Stop**（per advisor：v2 relation-omission 应为 0 且无新增失败；HP03 单列保留 ITT）。
- 检索：与 P2R-7 相同 MiniLM dense（原中文，max_seq256）+ BM25 heading+text（英文翻译）+ RRF k60；D_B50/D_B100 复用/重算一次；v1/v2 子查询各自 dense50+BM25-50→RRF top50。
- Merge：
  - A2 3/2 quota：同 P2R-7 冻结规则（top5 S1r1,S2r1,S1r2,S2r2,S1r3；top10 5/5；candidate@50 25/25；fill D_B50）。
  - **Symmetric RRF（primary merge）**：对每个子查询 top50，union 上 `score(d)=Σ_i 1/(60+rank_i(d))`（不出现贡献 0；k=60 不变）；sort by `(-score, min_rank, doc_id, chunk_id)`；取 top5/top10/top50；无 D_B50 fill（除非 union<k；实际各50条）；对 S1/S2 交换严格同分/同序（构造性断言 24/24）。
  - 全部 2×2×2 面板：prompt {v1,v2} × order {orig,swap} × merge {quota,RRF}；主关注固定 v2+RRF (orig)。
- 指标：primary 描述性 `v2+RRF all_required_units@5` vs `D_B100 all_required_units@5;B=100`；secondary v2+RRF vs v1+A2/orig 12/24、all@10/unit recall/any/doc_rep/candidate@50/union@100、逐条 gain/loss/不变、slot/merge diagnostics；exact 24 描述性，无 p 值/显著性/不外推；可附描述性计数。
- 机制终点（全部满足才允许下一步建新 held-out）：
  1) v2 relation-omission failure=0 且无新增 fidelity/leakage/translation 失败；
  2) Symmetric RRF 对 S1/S2 swap 最终 top5/top10/top50 列表 24/24 完全一致（构造性断言）；
  3) v2+RRF (orig) all@5 ≥ v1+A2/orig 12/24 且 > D_B100 11/24。
- 若任一不满足：停止 decomposition 推广（按顾问转扩 corpus/更大 bank）；不得同 bank 再改 prompt/merge。
- 不能说：P2R-8 验证/证实 v2 或 RRF、消除顺序偏置的一般问题、14/24 显著、替代 P2R-7、union24/24 证明方法有效；不能按 HP07/17 或结果挑 query/merge；不能把 n=24 描述性外推；`confirmatory_supported=0`。
