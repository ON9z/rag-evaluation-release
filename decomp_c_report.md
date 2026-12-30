# C 阶段诊断：子查询 rerank 分数感知合并（2026-12-24，post-hoc 单一规则，非确认性）

## 背景与门槛
- 按顾问 `advisor_reply_rag_def_audit.md`：A 完成 → B（同 author 新 item n≈120）→ C（score-aware 诊断）→ D（独立 author/人工 gate）。
- B 经 `advisor_reply_rag_b_replication.md` 审查：现稿未满足 P0（独立 author/模型快照不可锁、文档聚类与 exact McNemar 独立性、盲语义审计、A3 定义/回退等），**本轮未执行 B、未生成任何 B query/分解/改写/检索**；`sealed_sources_b.json` 仅冻结候选源采样（140 对，hash 见 `sealed_b_hashes.json`），未进入实验。
- 按顾问对 C 的预先许可，在 multi39 上只跑**一个**预写死规则的 post-hoc 诊断（`decomp_c_prereg.md`），不迭代规则/参数。

## 冻结规则
- 输入：multi39 原分解（`multi39_decomp_validation.json`，k=2×39）、既有 BGE reranker 子查询 top5（`results_multi39_subq_bge.json`）与 v3 canonical 映射（`canonical_units_v3.json`）。
- 对每个子查询 top5 重新用同一 `BAAI/bge-reranker-base` CPU 打分；390/390 pair 顺序核对 **0 mismatch**。
- 每个子查询 top5 内 min-max 标准化 `z=(s-min)/(max-min)`；必选 S1r1、S2r1，其余 slot 按 next 候选 z 最大贪心选择（跳过已选重复；并列按 chunk id/ S1），不足用原 baseline top5 补位。

## 结果（multi39，n=39）
| 方法 | all_required_units@5 | unit_recall@5 | distinct_acceptable_source_all@5 | doc_represented@5 |
|---|---:|---:|---:|---:|
| baseline BGE B=50 | 28/39 = 71.79% | 84.62% | 71.79% | 71.79% |
| 预注册 primary round-robin（decomp） | 32/39 = 82.05% | 88.46% | 82.05% | 89.74% |
| **C：score_minmax_forced_top1（本次单一规则）** | **33/39 = 84.62%** | **89.74%** | **84.62%** | **89.74%** |
| union top50 oracle（非方法结果） | 35/39 = 89.74% | 94.87% | 89.74% | 94.87% |

- C vs baseline：+5/-0（M02、M04、R05、R08、R09 成功），diff **+12.82pp**，query bootstrap 95% CI **[2.56, 23.08]pp**（注意 bootstrap CI 不含0但 exact McNemar **p=0.0625**，因 b=5,c=0 的最小双侧 exact p 为 0.0625；按预注册不能称显著）。
- C vs primary RR：+1/-0（只补回 R03），diff **+2.56pp**，CI **[0.0, 7.69]pp**，exact McNemar p=1.0。
- recall：89.74% vs baseline 84.62%（+5.13pp，5 improve/1 worsen，p=.2188）；vs primary 88.46%（+1.28pp）。
- 与 baseline top5 平均重叠 3.23 个 chunk；slot 来源：S1r1=39、S2r1=39、S1r2=33、S2r2=36、S1r3=20、S2r3=19、S1r4=3、S2r4=6。
- 剩余 2 条 union oracle 可达但 C 未达：Q11（unit1 在 S1 rank5）、R06（两 unit 均在 rank4）；C 仍无法在 5 slot 内保留深位证据，merge loss 从 3 条降到 2 条。

## 解释与限制
- 机制假设：min-max 置信度分配把 slot 从“固定 3:2 轮询”改为按子查询置信度分配，补回 R03；但它仍然只有 5 个 slots，无法覆盖两条 list 的 rank4/5。
- **这是 post-hoc 诊断**：规则在看到 multi39 primary 结果后定义，存在选择偏差；即便点估计 84.62% 高于 baseline/primary，也不能称确认性突破/显著提升/SOTA；p=.0625 未达预注册 α=.05，且 n=39 小、同源 synthetic。
- 未在 single24/para24 或其他 multi 集验证；不得外推 answer accuracy、人类相关性、跨 corpus。
- 不得据此改 B 的 primary 或把 C 数当确认结果；若继续，需按顾问 D 建立独立 author/human 与独立 item 新集复验，并只冻结一个方法（含此 score merge 或原 RR 二选一，不能事后择优）。

## 文件
- `decomp_c_prereg.md`、`decomp_score_merge.py`、`decomp_score_merge_results.json`
- 顾问：`advisor_reply_rag_def_audit.md`（A/B/C 优先级）、`advisor_reply_rag_b_replication.md`（B P0 审查）


---
> **订正（统计 v3.1，2026-12-24）**：C vs baseline 的 exact McNemar p=0.0625 仅 `descriptive_unclustered`；query bootstrap CI [2.56,23.08] 仅 `unclustered_display`；doc-cluster pigeonhole CI（敏感性）[0.00,34.69]pp、node bootstrap [0.00,33.33]pp、LODO 10.53–13.51pp、独立不一致簇 5<10；C vs primary 仅 R03 单例，p=1.0，doc-cluster CI [0.00,15.15]pp。结论为“方向为正但不确定；不称显著/趋势/稳健/机制成立”。详见 `cluster_inference_v3_1_report.md`。
