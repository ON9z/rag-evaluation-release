# P2R-11 报告：P2R-10 frozen bank 上的跨语言检索方向一致性检查与 doc-diverse greedy 合并（2026-12-27；exploratory，非 confirmatory）

> 预注册 `p2r11_prereg.md`（写定于任何翻译/分解/审计/检索调用之前）；顾问 `advisor_reply_p2r11.md`；Worker16 `worker_p2r11_design_audit.md`；Worker17 `worker_p2r11_stats_audit.md`。**`confirmatory_supported=0`；全部结果标 `exploratory_only`；无 p 值/McNemar/推断性结论；未做 answer generation。**
> 结果文件：`p2r11_retrieval_results.json`（指标/配对/敏感性/统计）、`p2r11_retrieval_raw.json`（逐 query 候选与列表）、`p2r11_audit_results.json`（检索前审计）、`p2r11_gold_units.json`（gold/依赖/分层）。

## 1. 预检与流程执行（全部通过，无 Stop）
- **未偏离预注册**：prompt 哈希、模型角色、阈值、合并规则、primary 与敏感性问题均按 `p2r11_prereg.md`；无 fallback（0/24）。
- **Gold/索引**（Python 3.14，Unicode 16.0.0，`definitions_v3.N`，DB `text` body 列）：48/48 与 bank `acc1/acc2` 一致；每 unit 恰 1 个 acceptable chunk；`A_doc≠B_doc` 24/24；1-based 负控 0/48；heading 命中 0/48；outside-doc 0/48。用 heading+text 会给 HQ09-B 多出 chunk 903，故按定义只用 body text。
- **截断/编码**：MiniLM `e8f8c211…`，运行前断言 `max_seq_length=256` 且 tokenizer `model_max_length=256`；ext 1241 chunks 的 `heading+"\n"+text` token 长度 min/med/max = 10/127/189；>256 = 0（>128 = 597/1241，证明 256 override 必需）；离线加载，未加载 BGE tokenizer。
- **旧 baseline 代码一致性检查（reproduction check）**：同代码在旧 DB+final24 重建 P2R-5 D 的 top5/top50，24/24 匹配；旧 P2R-6B 上 D_B50/D_B100 的 top5/top10/top50 与 P2R-7 corrected 24/24 匹配。
- **独立重算自检**（`p2r11_selfcheck.py/json`）：由 raw+gold 直接重算 P1 Δ=+2（b=3,c=1）、M1 Δ=0、union miss=HQ26，与评估脚本一致；bootstrap 同 seed 跨调用一致、换 seed 数值变化（合成非零向量）。
- **合并自检**：P2R-7 `slot_audit` 回放 top5/top10 24/24；分深度评估回归 all@10=20/24（与存档一致；若用旧拼接式得 21/24，证明不得拼接）；A2_div 手工合成 fixture 通过；关闭 novelty 时 A2_div 的 L50 与 A2_interleave_P50 24/24 相同；`D_dup` 三臂 top5/top10/top50 均等于 `D_B50[:5]/[:10]/[:50]` 24/24；A2 各臂长度/唯一/0-based ID/前缀断言全过；S1/S2 跨臂同一（存同一 raw 列表，不依赖 gold）。
- **翻译/分解审计**（全部在检索前；ITT 24/24；无失败项需二次裁决）：
  - Full 翻译 Hy4.1 WorkBuddy：2 batches，页脚 `Hy4.1 flash`；24/24，critical 0，非 critical fail 0。确定性 token QA 唯一 flag：HQ18 `Transformer`→`Transformers`（复数差异，审计 entities_ok=true）。
  - Subquery 翻译 Hy4.1 WorkBuddy：4 batches，页脚 `Hy4.1 flash`；48/48，critical 0，非 critical fail 0。确定性 flag：HQ07-S1 译文把“三维高斯泼溅”译为 “3D Gaussian Splatting” 新增数字 token `3D`（审计判定通过）。
  - Decomp fidelity（DeepSeek，无 gold）：2 batches；24/24 pass、critical 0。
  - Decomp leakage（DeepSeek，含 gold 仅用于 Stop）：2 batches；0/24 answer_leak/quote_leak。
  - 确定性 8-char 字面命中 flag 17 条（均为 query 内方法名出现在 gold answer/quote，如 seed-pro/response 等）；逐条经 leakage 审计为无泄漏，无 confirmed leak。
  - Decomp 确定性 probes：硬失败 0/24；无缺失/新增 query token；无 s1=s2/与原 query 相同/arxiv:。
  - 角色披露：DeepSeek = bank author + translator + fidelity/leak auditor；Hy4.1 = bank clean gate + decomp generator + translation auditor；cross-family guardrail，非第三家族独立、非 human（human_blind=false, human_certified=false）。
  - 注：`p2r11_retrieval_raw.json` 中 S1/S2 相同者 0/24（每个 query 两个子查询列表不同）。

## 2. 实验臂结果（n=24；每 query m=2；48 units；43 unique docs）

| arm | all@5 | all@10 | unit recall micro@5 | any@5 | doc_repr@5 | candidate_all@B | candidate recall | doc_coverage@pool | fill5/10/50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| D_B50 (`;B=50`) | 5/24 | 14/24 | 56.25% | 22/24 | 18/24 | 23/24 (@50) | 97.92% | 24/24 | 0/0/0 |
| D_B100 (`;B=100`) | 5/24 | 15/24 | 56.25% | 22/24 | 18/24 | **24/24 (@100)** | 100.0% | 24/24 | 0/0/0 |
| A2_standard（P2R-7 冻结合并实现） | **7/24** | 16/24 | 56.25% | 20/24 | 20/24 | 23/24 (@merged50)；union 23/24 | 97.92% | 24/24 | 6/35/363 |
| A2_interleave_P50（同 P 交错前缀） | 7/24 | 15/24 | 58.33% | 21/24 | 20/24 | 23/24；union 23/24 | 97.92% | 24/24 | 0/0/363 |
| A2_div_docgreedy（doc-diverse greedy） | 7/24 | 13/24 | 56.25% | 20/24 | 20/24 | 23/24；union 23/24 | 97.92% | 24/24 | 0/0/363 |
| A2_swap（A2_standard S1/S2 交换，敏感性） | 7/24 | 16/24 | 56.25% | 20/24 | 19/24 | 23/24；union 23/24 | 97.92% | 24/24 | 9/35/363 |

- 单位 recall micro 与 macro 在所有臂相同（每 query m=2，说明 48 units 不是 n=48；仅作描述）。
- A2 各臂 union 候选长度 min/med/max = 57/68/85（均 <100，不标 B=100）；union candidate_all=23/24，唯一候选层 miss 为 **HQ26**（其 B unit 不在两子查询 top50 并集中，而 D_B100 top100 覆盖 24/24）。
- 预算披露：D_B100 = dense100+BM25 100 = 200 raw（1× query-side）；A2 = 2×(dense50+BM25 50) = 200 raw（2× query-side）；A2 的 top5/top10/top50 在不足时从 D_B50（额外 full-query 100 raw）补位：P_len=去重后 27–42（<50，全部 24 条 fill50>0）；A2_standard 另在 6 条 query 有 fill5、35 槽 fill10；A2_interleave_P50/A2_div 的 top5/top10 为同 P 前缀，无 fill5/fill10。
- 机制 mediators：A2_div 相比 A2_interleave_P50 提高 `top5_unique_docs_mean`（2.417→2.708）并降低 `doc_redundancy@5_mean`（0.517→0.458），但 `top5_gold_acceptable_slots_mean` 1.167→1.125、`non_gold_doc_slots_mean` 0.667→0.958；top5 可接受槽位变化：relative to interleave 仅 HQ26 移出 1 个可接受槽（0 移入）；relative to standard 1 移出（HQ26）/1 移入（HQ18）。

## 3. 预注册对比（all_required_units@5；全部 exploratory_only）

| contrast | 角色 | arm vs ref | a,b,c,d | tie | Δ | b (gained) / c (lost) | query bootstrap CI (unclustered_display) | doc two-way pigeonhole CI (post-hoc) | node single-weight CI | topic cluster CI | LODO doc/topic range | effective clusters |
|---|---|---|---:|---:|---:|---|---|---|---|---|---:|
| **P1** A2_standard vs D_B100 | primary | 7 vs 5 | 4,3,1,16 | 20 | +2/24 (+8.33pp) | +HQ09,+HQ13,+HQ19 / −HQ17 | [−8.33, 25.00] | [−16.67, 40.00] (weighted 8.44) | [−17.24, 40.00] | [−7.69, 26.32] | doc [4.35..13.64]; topic [4.35..13.64]；无变号/无触 0 | 4 (<10) |
| **M1** A2_div vs A2_interleave_P50 | secondary（同 P/同 fill 仅排序规则） | 7 vs 7 | 7,0,0,17 | 24 | 0 | 无 discordant | [0,0]（空式） | [0,0] | [0,0] | [0,0] | 0..0（hit_zero=True，无 discordant） | 0 |
| **M2a** A2_div vs D_B100 | secondary pipeline | 7 vs 5 | 4,3,1,16 | 20 | +2/24 | 同 P1 | [−8.33,25.00] | [−16.67,40.00] | [−17.24,40.00] | [−7.69,26.32] | 同 P1 | 4 |
| **M2b** A2_div vs A2_standard | secondary pipeline | 7 vs 7 | 7,0,0,17 | 24 | 0 | 无 discordant | [0,0] | [0,0] | [0,0] | [0,0] | 0 | 0 |
| **S1** A2_standard vs D_B50 | secondary operational | 7 vs 5 | 4,3,1,16 | 20 | +2/24 | 同 P1 | [−8.33,25.00] | [−16.67,40.00] | [−17.24,40.00] | [−7.69,26.32] | 同 P1 | 4 |
| **B1** D_B50 vs D_B100 | baseline operational | 5 vs 5 | 5,0,0,19 | 24 | 0 | 无 discordant | [0,0] | [0,0] | [0,0] | [0,0] | 0 | 0 |
| A2_swap vs A2_standard | sensitivity | 7 vs 7 | 7,0,0,17 | 24 | 0 | 无 discordant | [0,0] | [0,0] | [0,0] | [0,0] | 0 | 0 |

- **P1 primary 读法（仅探索性）**：A2_standard 7/24 vs D_B100 5/24，Δ=+2（b=3,c=1,tie=20）；方向与 P2R-7 的 +1/24 同号，但这只是 P2R-10 doc-ID-disjoint bank 上的方向一致性观察，**不构成对旧结果的验证或确认**。discordant 只涉及 4 条 query（HQ09/HQ13/HQ19 增，HQ17 减），有效不一致簇 effective=4（<10），按 v3.1 只能 `exploratory_only`；全部 LODO 值仍为正（+4.35..+13.64pp），但 CI 均跨 0，且 n=24/共享依赖，不得作推断性结论。
- **M1 读法**：给定同一 P/同一 fill，doc-diverse greedy 在 all@5 上 24/24 完全同分（b=c=0，bootstrap 为全零空式）；all@10 为 **13/24 vs 15/24（Δ=−2；HQ02、HQ18 变差）**；unit recall@5 为 56.25% vs 58.33%（HQ26 的 A 单元被挤出）。mediator 显示唯一 doc 数增加、冗余下降，但非 gold doc 槽位增加，且未转化为 all@5 收益。**按预注册负结果规则报告：未观察到 doc-diverse greedy 改善覆盖；不得称为“合并规则有效”。**
- **M2/其他**：A2_div vs D_B100 与 P1 同数值，但只能视为 pipeline secondary；A2_div vs A2_standard all@10 为 13 vs 16（−3：HQ02/HQ16/HQ18）；A2_swap 与 A2_standard 全同（all@5/all@10 均 0 差），本 bank 未观察到 P2R-7 报道的 S1/S2 交换差异。B1 D_B50 vs D_B100 all@5 相同（5 vs 5），all@10 14 vs 15（HQ19）。
- **all@10（secondary，P1）**：A2_standard 16 vs D_B100 15，Δ=+1（b=2: HQ07/HQ20；c=1: HQ12）。

## 4. 预注册敏感性（全部 post-hoc/exploratory；不得替代 P1）
- **shared/near-dup**：排除全部 shared-doc queries（10→n=14）：P1 6 vs 3（Δ+3，b/c=3/0）；排除 shared-chunk queries（8→n=16）：P1 6 vs 3（+3）；leave-one-shared-doc-out（5 个 n=22）：P1 Δ=+2（4 个）或 +3（删 2510.00705，移除 HQ17 的 loss），无变号；drop HQ10（23）：+2；drop HQ21（23）：+2；drop both（22）：+2；M1 在所有上述子集均 0 差（b=c=0）。
- **nearest-old 分层/剔除（阈值固定于 checks）**：
  - P1：touch≥.85（18 条）6 vs 4（Δ+2，b/c=2/0：HQ09/HQ13 增）；**非 touch≥.85（6 条）1 vs 1（Δ0，b/c=1/1：HQ19 增、HQ17 减）**；exclude touch≥.85（剩 6 条）Δ0（1 vs 1）；both≥.85（10 条）4 vs 3（+1）；非 both≥.85（14 条）3 vs 2（+1）；touch≥.90（2 条）1 vs 1（0）；exclude touch≥.90（22 条）+2；exclude both≥.80（2 条）0 vs 0；exclude touch≥.80 剩 0 条（不可评估，报空式）。
  - **含义**：P1 的净 +2 全部来自 touch≥.85 的 18 条；在低相似 6 条中为 0（1 增 1 减）。不得把该净差外推到低相似层，也不得忽略此分层。
  - M1 在所有分层均为 Δ0（b=c=0）。
- **per-topic（13 topics）**：P1 增益出现在 topic15（+1：HQ09）、topic17（+1：HQ13）、topic18（+1：HQ19），损失在 topic10（−1：HQ17）；其余 9 个 topic（含 7 个 singleton）Δ0；M1 所有 topic Δ0。逐 topic 明细见 `p2r11_retrieval_results.json.per_topic`；7 个 singleton 只单列，不作 topic 推断。
- **fill-free 子集**：P1 all@5 在 A2_standard `fill5=0` 的 18 条：5 vs 4（Δ+1）；all@10 在 `fill5=fill10=0` 的 7 条：4 vs 3（Δ+1）。A2 的 fill50 在 24/24 条均发生（P_len 27–42 <50），因此不存在无 fill 的 top50 子集。
- **oracle/merge-loss**：A2 union 候选覆盖 23/24（长度 57–85），D_B100 候选 24/24；merge_loss 对三 A2 臂均为 16/24（从 union 覆盖到 top5 全覆盖的损失；仅诊断，不是可部署方法）。

## 5. 边界（必读）
- n=24、43 docs、48 units、13 topics、19 doc-connected components；5 shared docs（10 queries）、4 对共享 acceptable chunk、HQ10/HQ21 同 doc/同 chunk/N-LCS=30；7 个 singleton topic；`effective_clusters=4`（主对比）；shared/near-dup 与高相似层敏感性决定外推边界。
- 依赖披露：bank docs 与旧 330 doc ID 交集空，但 nearest-old（BGE doc-mean cos）bank docs 中位 .857、26/43 ≥.85、18/24 pairs 触及 ≥.85、2/24 触及 ≥.90、24/24 触及 ≥.80；全 corpus 105/255 ≥.85。因此只能称 doc/pair-ID disjoint，不得称语料/主题彼此无关；高相似层是 P1 净差的全部来源。
- 角色披露：DeepSeek/Hy4.1 为 cross-family guardrail，非第三独立家族、非人工 gold；`human_blind=false, human_certified=false`；`author_batch_dependence_unidentifiable`。
- 本报告未测 answer accuracy、faithfulness、citation correctness、标准 Recall@k、真实用户查询或 255 docs/20 topics/1738 pairs 总体；`all_required_units@5` 只是 quote-anchor 的 required-unit retrieval coverage。
- `confirmatory_supported=0`；禁止推断性 p/检验/确认性簇推断、禁止把本结果称为确认性证据或旧结果的验证；P2R-7/P2R-8 旧结果不变。

## 6. 结论（一句话）
在预注册的 P2R-10 24 条 doc-ID-disjoint bank 上，A2_standard 的 `all_required_units@5` 为 7/24 vs D_B100 5/24（+2，b/c=3/1），方向与 P2R-7 同号但仅 `exploratory_only`（effective clusters 4；增益集中于 nearest-old≥.85 的 18 条）；同候选池的 doc-diverse greedy（M1）all@5 24/24 同分且 all@10 低 2 条，未显示合并层收益。
