# C 阶段预注册：子查询 rerank 分数感知合并（单一 post-hoc 诊断；非确认性）

> 依据 `advisor_reply_rag_def_audit.md` 的 A>B>C>D：A 已完成；B 经 `advisor_reply_rag_b_replication.md` 判定存在 P0 未满足（独立 author/模型锁定、文档聚类、盲语义审计等），本轮不执行 B。按顾问对 C 的预先许可：在 multi39 上做**一个**预先写死的 score-aware merge 诊断，不迭代多规则，不称确认性。

## 冻结输入与规则
- 数据：multi39（39 q，78 required quote units），v3 canonical 映射 `canonical_units_v3.json`；子查询与 k=2 来自 `multi39_decomp_validation.json`（MiniMax-M4 原分解，未改）；每个子查询 top5 id 列表来自既有 `results_multi39_subq_bge.json`（BGE-reranker-base CPU 重排 top50→top5）。
- 分数补算：仅对每个子查询已存的这 5 个 chunk，用同一 `BAAI/bge-reranker-base` CPU（`CrossEncoder(..., device='cpu')`，batch_size=32，max_length 默认 512）对 `(子查询文本, chunk text)` 重新打分；先核对重算分数按降序的 id 顺序与已存 top5 顺序逐条一致；若不一致则记录并停止本诊断（不换模型/不调 batch）。
- 归一化：每个子查询内部对 top5 分数做 min-max：`z_i(r)=(s_i(r)-min_i)/(max_i-min_i)`；若 max=min 则全部 z=0。
- **唯一并冻结的合并规则 `score_minmax_forced_top1`**：
  1. 必选 S1 第1名、S2 第1名（按 S1→S2 顺序；重复 chunk 只占一个 slot）；记录来源。
  2. 当 slot<5 时：每个子查询维护 next 指针（从第2名开始），跳过已在 selected 的 chunk；在所有未耗尽的 next 候选中选 z 最大者；若 z 并列，优先 chunk id 小者，再按 S1 优先；选入后对应指针后移。
  3. 若两个列表都耗尽且 slot<5：用原 query baseline top5（`results_multi39_bgererank.json`）中未出现的 chunk 按原顺序补位，直到 5（若 baseline 也不足则长度<5）。
- 评估：`all_required_units@5`（v3 exact quote unit，top5）；`unit_recall_micro/macro@5`；`distinct_acceptable_source_all@5`；`doc_represented@5`；与 baseline（28/39=71.79）及预注册 primary round-robin（32/39=82.05）逐题配对差异、exact McNemar（仅描述）、query bootstrap CI、slot 来源审计、与 baseline 重叠。
- 停止/声明：只跑此规则一次，不调 minmax/规则/预算；即便超过 32/39，也仅为 post-hoc 机制诊断，不能替代 B 的新 item 复现或独立 holdout；不声称“突破/确认”。
