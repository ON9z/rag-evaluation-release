# P2R-16 报告：P2R-10 未入 bank 的 8 条 clean 查询 held-out 查询检查点（BASE/RERANK/FUSE；2026-12-28）

> 预注册 `p2r16_prereg.md`；顾问 `advisor_reply_p2r16.md`；Worker26 `worker_p2r16_design_audit.md`、Worker27 `worker_p2r16_stats_audit.md`（静态审计在主流程运行后返回；不声称审计先行；其披露项已在报告补记，未改 primary/臂/数据）。结果：`p2r16_gold_units.json`、`p2r16_translation_prompt.md`/`reply.md`、`p2r16_audit_prompt.md`/`reply.md`、`p2r16_retrieval_raw.json`、`p2r16_results.json`。
> **机器可读标签**：`design_label=heldout_query_checkpoint_n8`；`blind_to_trigger_evidence=false`；`p2r13_result_visible=true`；`p2r15_result_visible=true`；`design_origin=post_hoc_after_p2r15_result`；`researcher_df=unaccounted_post_hoc_design_selection`；`inference_status=exploratory_only`；`confirmatory_supported=0`。

## 1. 披露与边界（先读）
- **held-out 仅为查询层**：8 条 `HQ32,HQ33,HQ34,HQ35,HQ36,HQ38,HQ39,HQ40` 是 P2R-10 clean 32 中未入 bank 24 的剩余 8 条（固定顺序尾批、非随机抽样），从未参与 P2R-11..15 的检索/重排/融合；但**同 corpus（ext 255 docs）、同 author/模型家族、同一 clean 32 来源、语义审计已见**（非盲）。
- **重叠披露**：8 条内部 16 units/16 unique docs，无 shared doc/chunk；multi-acceptable：HQ35-A（[1026,1027]）、HQ40-A（[785,786]）；与 P2R-10 bank 重叠 **1 doc**（`arxiv:2509.14297`，HQ34-B）且 **1 acceptable chunk（632 = bank HQ10-B acc2，同实体 HILL）**；与 P2R-6B bank 0 doc/chunk；**5/8 queries 与 bank 共享 topic**（topic12: HQ34,HQ39；topic17: HQ35,HQ38；topic20: HQ32），3/8 为新 topic（11/16/14）；7/8 属 author batch 5（HQ32 为 batch 4）；18/18 acceptable chunks 与 16/16 docs 曾出现在 P2R-11..15 的候选列表（只有查询本身未见检索/重排）。因此不是独立验证、不是外部验证、不是盲测；n=8 极小，单条翻转即改计数。
- **角色**：翻译 DeepSeek v4 flash（与 P2R-10 author 同模型家族）；翻译审计 Hy4.1（与 bank clean gate/decomp 同家族，cross-family guardrail，非第三独立、非 human）；本地 `bge-reranker-base` 非审计/human；`author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`。
- 无新 bank authoring、无 ZH rerank/对比、无 BM25-only、无参数搜索；只做 exact counts，无 p/无 bootstrap/无 LODO 推断/无 topic 推断；与 P2R-13/14/15 两 bank 仅并列，不 pool、不合并。

## 2. 翻译与预检（全部通过）
- **翻译**：`p2r16_translation_prompt.md` 用 P2R-11 零 query-specific entity 模板（仅示例 id 改 HQ32；无 gold/docs/旧结果），DeepSeek 输出 8/8 pid 顺序、无 CJK、实体/数字 QA 0 issue。Hy4.1 审计 1 batch，页脚 `Hy4.1 flash`；8/8 PASS（critical 0、非 critical fail 0；`p2r16_audit_results.json`）。
- **Gold**：Python 3.14 `definitions_v3.N` + ext DB body text 重算 16/16 与 valid acc1/acc2 逐集合一致；0 空；1-based 负控 matches **0/16**；16 units/16 docs；multi-acceptable 2；1 doc/1 chunk overlap 已披露。
- **检索/候选**：MiniLM 256（ext tokens min/med/max 10/127/189，>256=0）；BASE 8×100 unique、0-based、id∈[0,1240]；RERANK 与 FUSE 均为同 top100 permutation（8/8）；candidate_all@100 三臂均 8/8（全部候选覆盖，仅护栏）。
- **Reranker 截断/重复**：800 pairs token min/med/p95/max = **34/138/161/196**，`n_gt512=0`，unique chunks=532、`unique_chunks_gt512=0`；合成 >512 负控=928；原序 vs 换序重复 `max|Δ|=2.00e-6`，top5 稳定 8/8；真实 RRF 平局组 5 组均按 chunk_id 升序；hand fixture 通过；常数 tie 负控在运行后 selfcheck 中补齐并通过（反序输入 + 错误 key 必红；原跑脚本未实现，Worker26 指出后仅在 selfcheck 补记，未改数据）；protected hash 前后一致；无 NaN/Inf。

## 3. 三臂结果（n=8；16 units；16 docs；无 p、无 bootstrap）

| arm | all@5 | all@10 | unit recall micro@5 | any@5 | doc_repr@5 | candidate_all |
|---|---:|---:|---:|---:|---:|---:|
| BASE (EN_RRF_B100) | 3/8 | 6/8 | 50.0% | 5/8 | 6/8 | 8/8 |
| RERANK | 5/8 | 7/8 | 81.25% | 8/8 | 8/8 | 8/8 |
| FUSE_RRF_B100 | 4/8 | 8/8 | 75.0% | 8/8 | 8/8 | 8/8 |

逐条（top5 unit 覆盖；`A/B` 表示该 unit 的 acceptable 是否在 top5；括号为 top100 首次 rank A/B）：
- HQ32：BASE none (7/6) → RERANK A,B (1/4) → FUSE A,B (3/5)
- HQ33：BASE A (1/6) → RERANK A (1/8) → FUSE A (1/7)
- HQ34：BASE none (18/7) → RERANK A,B (2/3) → FUSE B (8/4) 【HQ34-B 为 1 doc/1 chunk overlap】
- HQ35：BASE A,B (1/2) → RERANK A,B (1/4) → FUSE A,B (1/2)
- HQ36：BASE A,B (1/5) → RERANK A,B (2/3) → FUSE A,B (2/3)
- HQ38：BASE none (21/6) → RERANK B (8/3) → FUSE B (9/2)
- HQ39：BASE B (6/2) → RERANK A,B (3/2) → FUSE A,B (3/2)
- HQ40：BASE A,B (2/1) → RERANK B (18/1) → FUSE B (9/1)

## 4. 预注册 contrasts（exact counts；无 p、无 CI/bootstrap；全报）
| contrast | a,b,c,d,tie | Δ | b / c | 注 |
|---|---:|---:|---|---|
| **F1 primary FUSE−BASE all@5** | 2,2,1,3 / tie5 | **+1/8** | +HQ32,+HQ39 / −HQ40 | RERANK alone 5/8 |
| F1 FUSE−BASE all@10 | 6,2,0,0 / tie6 | +2/8 | +HQ34,+HQ38 / none | |
| F2 FUSE−RERANK all@5 | 4,0,1,3 / tie7 | −1/8 | none / −HQ34 | RERANK 5 vs FUSE 4 |
| F2 FUSE−RERANK all@10 | 7,1,0,0 / tie7 | +1/8 | +HQ40 / none | |
| F3 FUSE−BASE all@10 | 6,2,0,0 / tie6 | +2/8 | +HQ34,+HQ38 / none | 回退护栏 descriptive |
- 另：RERANK−BASE all@5 为 5 vs3（+2；b=HQ32,HQ39,HQ34；c=HQ40? 由逐条：HQ32/HQ34/HQ39 增，HQ40 减，tie4）仅供逐条核对，不是新 primary；RERANK all@10 7 vs6；FUSE all@10 8/8。
- 解释上限：只能报“在这 8 条与冻结流程下的描述性 exact 计数/逐条覆盖差异”。n=8 单条翻转即改计数；同一 corpus/author、1 doc/1 chunk overlap、5/8 topic 共享、7/8 同 author batch、18/18 chunks 曾入旧候选列表、非盲；与 P2R-15 两 bank 只并列，不合并 n/计数/比例/p；不称显著/独立验证/外部验证/泛化/方向一致（不加限定）/稳定证据/reranker 有效/修复成功/选择 best；`confirmatory_supported=0`。

## 5. 结论
- 在这 8 条未参与 P2R-11..15 检索/重排的 clean 查询上：BASE all@5 3/8、all@10 6/8；RERANK 5/8、7/8；FUSE 4/8、8/8。F1 primary FUSE−BASE all@5 为 +1（2 增 1 减，HQ32/HQ39 增、HQ40 减），all@10 +2；F2 FUSE−RERANK all@5 −1（HQ34 失）、all@10 +1（HQ40）；RERANK 单独 all@5 5/8、all@10 7/8。与 P2R-15 的 24 条 bank 比，样本极小/非盲/重叠，只能作错误检查与方向参考，不构成验证或确认。
- 本报告纠正/披露了运行后 Worker26/27 审计指出的项：1 doc/1 chunk overlap（chunk 632/HILL）、5/8 topic 共享、7/8 author batch 5、18/18 chunks 曾入旧候选、n=8 不做 bootstrap/推断、报告扫描、常数 tie 负控在 selfcheck 补齐；1-based 负控口径为“1-based 集合==stored 集合=0/16；误读 stored 为 1-based 则 2/16 命中（HQ35-A/HQ40-A）”；审计时序为运行后返回，不声称审计先行。
