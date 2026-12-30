# P2R-15 报告：BASE 与 RERANK 顺序的 RRF 融合（两 frozen bank 的 post-hoc exploratory repair；2026-12-27）

> 预注册 `p2r15_prereg.md`（写于计算任何 FUSE 结果前）；顾问 `advisor_reply_p2r15.md`；Worker24 `worker_p2r15_design_audit.md`、Worker25 `worker_p2r15_stats_audit.md`（运行前静态审计，两份均在 FUSE 计算前返回）。结果：`p2r15_fusion_results.json`、`p2r15_selfcheck.json`、`p2r15_report_check.json`。
> **机器可读标签**：`design_label=post_hoc_two_bank_exploratory_repair`；`two_bank_reuse=true`；`blind_to_trigger_evidence=false`；`p2r13_result_visible=true`；`p2r14_result_visible=true`；`design_origin=post_hoc_after_p2r13_and_p2r14_results`；`researcher_df=unaccounted_post_hoc_design_selection`；`inference_status=exploratory_only`；`mcnemar_p=null`（`not_computed_by_design`）；`confirmatory_supported=0`。

## 1. 定位与披露（先读）
- **两 bank 复用**：P2R10 = `p2r10_bank.json`（24 queries/48 units/43 docs/13 topics/19 components/5 shared docs/4 shared chunks/HQ10-HQ21 near-dup/nearest-old layers）；P2R6B = `p2r6b_bank.json`（24/48/46 docs/2 shared docs/2 shared chunks/HP13-A、HP31-B multi-acceptable/near-dup HP03-B-HP12-A LCS=51、HP08-A-HP32-A LCS=24/无 topic 映射）。P2R10 已经 P2R-11/12/13 探索；P2R6B 已经 P2R-6B/P2R-7（D_B100 11/24、A2 12/24 可见）/P2R-8（decomp audit Stop）/P2R-14 探索；两 bank 结果均可见（blind=false）。**两 bank 分别报告、不 pool、不合并检验**。
- **无模型调用、无新检索/rerank 打分**：仅使用 `p2r13_rerank_raw.json` 与 `p2r14_retrieval_raw.json` 中已冻结的 BASE/RERANK 顺序做确定性 RRF 融合（k=60，固定约定先验，不调参/不网格）。
- **固定融合定义**：`FUSE_RRF_B100 = RRF(k=60, tie=(-score,chunk_id), depth=100)(BASE_top100, RERANK_top100)`；`score(c)=1/(60+rank_base(c))+1/(60+rank_rerank(c))`；top5/top10/top50 为同一列表前缀；候选集仍是原 top100（permutation）。RRF 精确平局真实存在（P2R10 23 组/15 queries；P2R6B 21 组/14 queries），已逐组断言按 chunk_id 升序；1 组 1-based 分数 `(1,1)=2/61` 已核。
- **报告层级**：F1 primary（两 bank 分别）`FUSE_RRF_B100 − BASE` on `all_required_units@5;B=100`；F2 secondary `FUSE_RRF_B100 − RERANK` on all@5/all@10；F3 secondary `FUSE_RRF_B100 − BASE` on all@10（回退护栏 descriptive，非修复目标/非 NI/非安全终点）；F4 三臂描述。全 family 全报、不择优、无 p。
- **表述上限**：F2 相对 RERANK 的结果只能写“相对 RERANK 缓解/未回退”或“相对 RERANK 改善（探索性）”，不得写“修复成功”；只有相对 BASE 的描述性结果才可写“相对 BASE 改善（探索性）”；不得写 reranker 有效/跨 bank 一致/泛化/确认；`confirmatory_supported=0`。

## 2. 预检与自检（全部通过）
- 输入：两 raw 24×100 unique、BASE/RERANK 集合相同、id 合法（P2R10 0–1240；P2R6B 0–1523）、BASE≠RERANK 24/24；raw/gold/bank/manifest 哈希与既有 manifest 一致；protected 文件前后不变。
- **BASE/RERANK 回归**：P2R10 BASE 6/24 all@5、16/24 all@10；RERANK 11/16（与 P2R-13 一致）；P2R6B BASE 6/18、RERANK 8/14（与 P2R-14 一致）；candidate_all 24/24（P2R10）与 23/24（P2R6B，HP19-A chunk 778 候选 miss，不属融合可修复范围）。
- **融合自证**：hand-computed fixture（`[1,2,3,4]` 与 `[2,1,4,3]`，k=60 → `[1,2,3,4]`，含平局按 chunk_id）通过；`(1,1)=2/61` 分数断言通过；FUSE 输出均为原 top100 permutation（24/24 每 bank）；top5/top10/top50 前缀一致；candidate_all/candidate recall/doc_coverage 三臂相同；常数分数 tie 负控（逆序 + 错 key 必红）通过；self-fusion 恒等 `RRF(BASE,BASE)=BASE`/`RRF(RERANK,RERANK)=RERANK` 仅作 sanity（数学必然，不当逻辑证明）；k=61 与 k=60 差异 query 数仅描述（P2R10 13/24；P2R6B 18/24），不作 Stop 判据。
- 自检 `p2r15_selfcheck.json`：独立复算两 bank 三臂 all@5/all@10、F1/F2/F3 的 a/b/c/d 与 results 一致；bootstrap 同 seed 一致/换 seed 变化（合成非零）；LODO doc 数量（43/46）与 n_rem 分布（P2R10 38×23+5×22；P2R6B 44×23+2×22）；`p2r15_report_check.json` 实际扫描本报告：必需标签全在、结果/结论段禁词 0 命中、注入坏样本必红。

## 3. 三臂结果（每 bank n=24；48 units；单位 recall@5 micro=macro）

**P2R10 bank（43 docs；13 topics）**

| arm | all@5 | all@10 | unit recall@5 | any@5 | doc_repr@5 | candidate_all |
|---|---:|---:|---:|---:|---:|---:|
| BASE (EN_RRF_B100) | 6/24 | 16/24 | 54.17% | 20/24 | 18/24 | 24/24 |
| RERANK | 11/24 | 18/24 | 68.75% | 22/24 | 23/24 | 24/24 |
| **FUSE_RRF_B100** | **10/24** | **18/24** | 68.75% | **23/24** | 22/24 | 24/24 |

**P2R6B old bank（46 docs；无 topic）**

| arm | all@5 | all@10 | unit recall@5 | any@5 | doc_repr@5 | candidate_all |
|---|---:|---:|---:|---:|---:|---:|
| BASE (EN_RRF_B100) | 6/24 | 18/24 | 58.33% | 22/24 | 16/24 | 23/24 |
| RERANK | 8/24 | 14/24 | 56.25% | 19/24 | 21/24 | 23/24 |
| **FUSE_RRF_B100** | **11/24** | **20/24** | 66.67% | 21/24 | 21/24 | 23/24 |

- 候选指标三臂恒等（24/24 与 23/24）；FUSE 无法改变 candidate miss（P2R6B HP19-A）。
- rank 诊断（BASE→RERANK / BASE→FUSE）：P2R10 units improved/worsened/same = 25/15/8 vs **29/9/10**；P2R6B = 20/25/2(+none1) vs **19/15/13(+none1)**；rerank 移出 top10 的 unit 数 P2R10=4、FUSE 留回 2；P2R6B=10、FUSE 留回 7。top5 集合 churn（BASE→FUSE）均值 P2R10 1.46/5、P2R6B 1.21/5。

## 4. 预注册 contrasts（每 bank 分别；all@5 主；全量见 JSON）

### P2R10
| contrast | a,b,c,d,tie | Δ | b / c | q bootstrap CI | doc pigeonhole CI | node CI | topic CI | LODO doc | eff clusters |
|---|---:|---:|---|---|---|---|---|---|---:|
| **F1 FUSE−BASE all@5** | 5,5,1,13 / tie18 | **+4/24 (+16.67pp)** | +HQ06,+HQ09,+HQ11,+HQ14,+HQ19 / −HQ03 | [0, 37.50] | [−12.50, 51.85] | [−12.12, 52.17] | [−4.55, 34.78] | +13.04..+21.74 | 5 |
| F1 FUSE−BASE all@10 | 15,3,1,5 / tie20 | +2/24 | +HQ10,+HQ24,+HQ26 / −HQ03 | [−8.33, 25.00] | [−16.67, 39.13] | [−16.67, 38.10] | [−7.69, 25.00] | +4.35..+13.04 | 4 |
| F2 FUSE−RERANK all@5 | 9,1,2,12 / tie21 | −1/24 | +HQ11 / −HQ10,−HQ18 | [−16.67, 8.33] | [−31.25, 19.05] | [−31.82, 20.00] | [−20.00, 11.11] | −8.70..0.00 | 3 |
| F2 FUSE−RERANK all@10 | 17,1,1,5 / tie22 | 0 | +HQ15 / −HQ01 | [−12.50, 12.50] | [−22.22, 21.43] | [−23.08, 20.00] | [−13.04, 11.54] | −4.55..+4.35 | 2 |
| F3 FUSE−BASE all@10 | 15,3,1,5 / tie20 | +2/24 | +HQ10,+HQ24,+HQ26 / −HQ03 | [−8.33, 25.00] | [−16.67, 39.13] | [−16.67, 38.10] | [−7.69, 25.00] | +4.35..+13.04 | 4 |

### P2R6B
| contrast | a,b,c,d,tie | Δ | b / c | q bootstrap CI | doc pigeonhole CI | node CI | topic | LODO doc | eff clusters |
|---|---:|---:|---|---|---|---|---|---|---:|
| **F1 FUSE−BASE all@5** | 4,7,2,11 / tie15 | **+5/24 (+20.83pp)** | +HP03,+HP08,+HP13,+HP15,+HP17,+HP20,+HP31 / −HP26,−HP28 | [0, 45.83] | [−20.00, 60.00] | [−20.00, 60.71] | unavailable | +17.39..+26.09 | 9 |
| F1 FUSE−BASE all@10 | 17,3,1,3 / tie20 | +2/24 | +HP03,+HP10,+HP23 / −HP26 | [−8.33, 25.00] | [−18.75, 38.46] | [−18.75, 38.10] | unavailable | +4.35..+13.04 | 4 |
| F2 FUSE−RERANK all@5 | 4,7,4,9 / tie13 | +3/24 | +HP06,+HP08,+HP12,+HP13,+HP17,+HP20,+HP31 / −HP09,−HP10,−HP23,−HP32 | [−12.50, 37.50] | [−35.00, 57.69] | [−34.38, 57.14] | unavailable | +8.70..+17.39 | 11 |
| F2 FUSE−RERANK all@10 | 14,6,0,4 / tie18 | **+6/24** | +HP04,+HP08,+HP12,+HP18,+HP20,+HP21 / none | [8.33, 41.67] | [0.00, 57.69] | [0.00, 58.33] | unavailable | +21.74..+27.27 | 6 |
| F3 FUSE−BASE all@10 | 17,3,1,3 / tie20 | +2/24 | +HP03,+HP10,+HP23 / −HP26 | [−8.33, 25.00] | [−18.75, 38.46] | [−18.75, 38.10] | unavailable | +4.35..+13.04 | 4 |

- 全部 contrast：`mcnemar_p=null`；effective clusters 均 <10（或 P2R6B 无 topic 仅 doc components），标 `exploratory_only`；CI 多跨 0/触 0；pigeonhole 随机分母/zero_weight=0；LODO 无变号/无触 0（除 F2 all5 P2R10 的 0 边界/负值）。
- 读法：F1 primary 在两 bank 均相对 BASE 为正（P2R10 +4；P2R6B +5）；F2 相对 RERANK：P2R6B all@10 +6（6 增 0 减）且 all@5 +3；P2R10 all@10 0 差，all@5 −1（HQ11 增、HQ10/HQ18 减）。即融合在 P2R6B 缓解了 rerank 的 all@10 回退并提高 all@5；在 P2R10 保持 all@10 不回退但 all@5 比 RERANK 少 1。**仅探索性描述，不是“修复成功/跨 bank 一致/确认”。**

## 5. 预注册敏感性（post-hoc；两 bank 各自）
- **P2R10**：F1 all@5 在所有非空子集 Δ≥+1（shared doc/chunk 排除 n=14/16 为 +3；leave-one shared doc/chunk-pair +3/+4；drop HQ10/HQ21/both +4；touch≥.85 层 +3、非 touch≥.85 +1；exclude touch≥.85 n=6 +1；both≥.85 层 +1；exclude touch≥.90 +4；exclude both≥.80 n=2 为 0；exclude touch≥.80 n=0 空式不可评估）。F2 all@10 在部分子集 −1 或 0（shared 排除 −1；touch≥.85 层 −1；other 0/+1），F2 all@5 多为 0/−1；F3 all@10 多为 +1/+2。
- **P2R6B**：F1 all@5 在所有 13 个子集 Δ+3..+4（shared doc/chunk n=21 为 +4；leave-one +4；drop HP13/HP31 +4/+3；exclude HP03 +4；near-dup drops +3/+4）；F1 all@10 全 +1..+2；F2 all@5 全 +1..+3；F2 all@10 全 +4..+6；F3 all@10 全 +1/+2。等价子集（shared-doc=shared-chunk n=21）不得视为独立佐证。
- 详细每子集数值见 `p2r15_fusion_results.json.banks.*.sensitivities`。

## 6. 结论与不能说
- 在两 frozen bank 上（无新模型/检索，仅 base 顺序与 rerank 顺序的 RRF k=60 融合），F1 primary `FUSE − BASE` 的 `all@5` 为 P2R10 10 vs 6（Δ+4，b=5/c=1/tie=18）与 P2R6B 11 vs 6（Δ+5，b=7/c=2/tie=15）；`all@10` 两 bank 均 +2（18 vs16；20 vs18）。相对 RERANK：P2R6B all@10 20 vs14（+6，b=6/c=0）、all@5 11 vs8（+3）；P2R10 all@10 18 vs18（0）、all@5 10 vs11（−1）。rank 诊断支持“FUSE 保留更多 base top10 单元、同时保留大部分 rerank top5 提升”（P2R6B rerank 移出 top10 的 10 个 unit 中 FUSE 留回 7；P2R10 4 个留回 2）。
- 但这是**事后、两 bank 复用、无 p、CI 宽、effective clusters<10、单一 k=60/单 reranker/单翻译**的探索性结果；只能说“在该两 frozen bank 的描述性结果中，FUSE 相对 BASE 的 all@5/all@10 均为正；相对 RERANK 在 P2R6B 缓解了 all@10 回退并提高 all@5，在 P2R10 all@10 持平、all@5 少 1”。**不得说**：修复成功、reranker 有效/提升/优于/显著/证明、跨 bank 一致、泛化、独立验证/外部验证/确认性；不得与旧结果合并/汇总 p；不得把 FUSE 当最优方法选择；`confirmatory_supported=0`。
