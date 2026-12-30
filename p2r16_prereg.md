# P2R-16 预注册：P2R-10 未入 bank 的 8 条 clean 查询 held-out 查询检查点（BASE/RERANK/FUSE；2026-12-28）

> 依据：`advisor_reply_p2r16.md`、`worker_p2r16_design_audit.md`（Worker26）、`worker_p2r16_stats_audit.md`（Worker27）。**在任何 P2R-16 翻译/检索/rerank 调用前写定**；不修改旧 bank/gold/raw/results/定义。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签与披露
- `design_label = "heldout_query_checkpoint_n8"`；`blind_to_trigger_evidence = false`；`p2r13_result_visible = true`；`p2r15_result_visible = true`；`design_origin = "post_hoc_after_p2r15_result"`；`researcher_df = "unaccounted_post_hoc_design_selection"`；`confirmatory_supported = 0`；`inference_status = "exploratory_only"`。
- **查询集（held-out 查询，非独立验证）**：P2R-10 attempt 40 中 valid 34、semantic clean 32、前 24 入 `p2r10_bank.json`；剩余 8 条 clean 查询（**HQ32,HQ33,HQ34,HQ35,HQ36,HQ38,HQ39,HQ40**）从未参与 P2R-11..15 的检索/重排/融合。静态核对：16 units / 16 unique docs（无 shared doc/chunk）；multi-acceptable：HQ35-A（[1026,1027]）、HQ40-A（[785,786]）；A_doc≠B_doc 8/8；与 P2R-10 bank 文档重叠 **1 个**（`arxiv:2509.14297`，HQ34-B 与 bank HQ10-B）；6 个 topic（12×2,17×2,20/11/16/14 各 1）；无 topic 推断。**同 corpus（ext 255 docs）/同 author/同模型家族/同 topic 邻接/同一 clean 32 来源/语义审计已见、1 doc 复用、非盲、非外部**；n=8 极小，单条翻转即可改计数。只能作错误检查与方向一致性描述，不能称独立验证/外部验证/泛化/确认。
- 角色：沿用 DeepSeek/Hy4.1 历史角色（cross-family guardrail，非第三独立、非 human）；本地 `bge-reranker-base` 非审计/human；`author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`。

## 1. 固定流程（与 P2R-12/13/15 相同）
- 语料 `rag_p2_arxiv_ext_bge_b.db`（255 docs/1241 chunks；chunk=`heading+"\n"+text`）；MiniLM snapshot `e8f8c211…`（max_seq_length=256、tokenizer model_max_length=256）；BM25 精确同前（jieba、STOP、k1=1.5、b=0.75、heading+text、score>0、tie `(-score,chunk_id)`）。
- **翻译**：8 条新查询用 DeepSeek v4 flash、P2R-11 零 query-specific entity 示例模板（只传 id+text，无 gold/docs/旧结果）；`p2r16_translation_prompt.md`/`p2r16_translation_reply.md`；确定性 QA：8/8 pid 顺序、无 CJK/单行、实体/数字保留（token 规则同 P2R-11）；Hy4.1 翻译审计 1 batch（字段含 fidelity_ok/entities_ok/negation_ok/numbers_ok/operator_relation_ok/semantic_inversion/no_added_answer/no_expansion/critical_error/issue/reason；页脚 Hy4.1 flash 断言）；**任一 critical error 或任一非 critical fail 或 incomplete → Stop（不检索）**；不重译/不改译。
- **Arms**（每 query）：
  - `BASE = EN_RRF_B100`：EN 翻译 query MiniLM dense top100 + 同 query_en BM25 top100 → RRF k60 top100。
  - `RERANK`：BASE top100 用 `models/bge-reranker-base`（离线 CUDA fp32、Sigmoid、max_length=512、batch32、输入 `(query_en, body text)`、tie `(-score,chunk_id)`）重排。
  - `FUSE_RRF_B100 = RRF(k=60, tie=(-score,chunk_id), depth=100)(BASE_top100, RERANK_top100)`。
- 无 ZH rerank/无 ZH 对比/无 BM25-only/无新 authoring/无参数搜索。
- 预注册 contrasts（n=8，仅描述、无 p、不择优）：**F1 primary** `FUSE_RRF_B100 − BASE` on `all_required_units@5;B=100`；F2 secondary `FUSE − RERANK` on all@5/all@10；F3 secondary `FUSE − BASE` on all@10；F4 三臂全表/逐条。

## 2. 预检（fail-closed）
- **C01 查询/gold**：8 pid 精确等于上述集合；`p2r10_pilot_validation.json` valid 含这 8 且不在 `p2r10_bank.json`；`p2r16_gold_units.json` 用 Python3.14 `definitions_v3.N` + ext DB body text 重算 16/16 与 acc1/acc2 一致；0 空；1-based 负控 matches 0/16；multi-acceptable 2；16 unique docs；无 shared doc/chunk；记录 doc/chunk overlap 与逐条可接受数；headings 非空/body 文本非空。
- **C02 翻译 QA/审计**：8/8 pid、Order/format/entity/number QA；Hy4.1 页脚断言；任一 audit fail → Stop；记录 hash。
- **C03 检索/候选**：BASE 8×100 unique/0-based/id∈[0,1240]；RERANK 输出为同 top100 permutation（8/8）；FUSE 为同 top100 permutation（8/8）；top5/10/50 前缀一致；candidate_all@100/candidate recall/doc_coverage 三臂恒等；BASE≠RERANK ≥1 query（处理非空）；RRF 真实平局按 chunk_id 升序；hand fixture；k=61 差异仅描述；常数分数 tie 负控通过。
- **C04 截断/重复**：reranker tokenizer 对全部 8×100 `(query_en, body text)` pairs `truncation=False` 计 token；报 n_pairs/max/med/p95/n_gt512/unique chunks>512；**n_gt512>0 → Stop**；合成 >512 负控；pass1 原序 + pass2 排序换序重复，max|Δ|≤1e-4、top5 稳定否则 Stop；NaN/Inf/OOM/hash/离线失败 → Stop。
- **C05 自检**：MiniLM 256 断言、ext chunk token 统计 >256=0；gold 实际重算；protected hashes 与既有 manifest/已知值一致；报告扫描实际执行（必需标签；结果/结论段禁词 0；注入坏样本必红）；独立复算三臂 counts。

## 3. 指标/统计（definitions v3 / stats v3.1；n=8；exploratory_only）
- 各臂：all@5/all@10、unit recall micro/macro@5（16 units 嵌套，不是 n=16）、any@5、doc_represented@5、candidate_all@100、candidate_unit_recall、doc_coverage@100、unit_first_rank@top50/@top100、top5_unique_docs/repeat_slot_rate/gold_acceptable_slots、top5 churn、unit rank changes；multi-acceptable 主口径“任一 acceptable chunk 命中”。
- 统计：**只报逐条 exact counts 与汇总 exact counts/百分比附注**；无 p/McNemar；**不做 bootstrap/CI 推断**（n=8 极小，顾问建议不做）；不做 LODO/topic 推断（effective clusters≤8<10，全部 exploratory_only）；与 P2R-13/14/15 两 bank 只并列展示，不 pool、不合并、不比较显著性。
- 逐条表：每个 HQ 的 8 个 pid：query、A/B docs、acceptable chunk ids、BASE/RERANK/FUSE 的 top5/top10 覆盖、各 unit 首次 rank（top100）、是否 multi-acceptable、是否与 bank doc overlap。

## 4. Stop 线 / 不能说的话
- Stop：C01–C05 任一失败；任一翻译/审计 fail/incomplete；n≠8 或 units≠16；query/库/模型/hash/seed 漂移；任何事后改查询/翻译/模型/参数/臂/primary/指标；日志不完整/偏离未记录；报告扫描失败。
- 不能说：confirmatory/独立验证/外部验证/held-out 验证成功/验证 P2R-13/14/15/泛化/跨 bank 一致/稳定证据；reranker 有效/提升/优于/显著/证明；修复成功；n=8 可作统计/显著性/topic 推断；把同 corpus 同 author/1 doc overlap 隐去；选 best；all@5=answer accuracy；`confirmatory_supported=0`。

## 5. 运行后补记（2026-12-28；不改 primary/臂/数据）
- Worker26/27 静态审计在主流程（翻译/审计/检索/rerank）启动后返回，非“审计先于 prereg”；Worker27 指出并在报告/审计记录补记（gold 文件保持原 hash 未改）：与 P2R-10 bank 另有 **1 acceptable chunk 重叠（632 = bank HQ10-B acc2，HQ34-B，同实体 HILL）**；5/8 queries 与 bank 共享 topic（12/17/20）；7/8 属 author batch 5（HQ32 batch4）；18/18 acceptable chunks 与 16/16 docs 曾出现在 P2R-13/14 候选列表（仅查询未见检索）；`within_heldout_shared_*` 改名以避免误解；翻译审计按“任一 fail Stop”标准 8/8 PASS；n=8 不做 bootstrap/CI/LODO/topic 推断。
