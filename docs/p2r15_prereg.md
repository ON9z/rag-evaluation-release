# P2R-15 预注册：BASE 与 RERANK 顺序的 RRF 融合（两 frozen bank 的 post-hoc exploratory repair；2026-12-27）

> 依据：`advisor_reply_p2r15.md`、`worker_p2r15_design_audit.md`（Worker24）、`worker_p2r15_stats_audit.md`（Worker25）。**在计算任何 FUSE 结果前写定**；不覆盖/不修改任何旧 raw/results/gold/bank。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 标签与披露
- `design_label = "post_hoc_two_bank_exploratory_repair"`；`two_bank_reuse = true`；`blind_to_trigger_evidence = false`；`p2r13_result_visible = true`；`p2r14_result_visible = true`；`design_origin = "post_hoc_after_p2r13_and_p2r14_results"`；`researcher_df = "unaccounted_post_hoc_design_selection"`；`inference_status = "exploratory_only"`；`mcnemar_p = null`；`confirmatory_supported = 0`。
- **两 bank 复用/历史暴露**：P2R10 = `p2r10_bank.json`（24 queries/48 units/43 docs/13 topics/19 components/5 shared docs/4 shared chunks/HQ10-HQ21 near-dup/nearest-old layers）；P2R6B = `p2r6b_bank.json`（24 queries/48 units/46 docs/2 shared docs/2 shared chunks/2 multi-acceptable units HP13-A/HP31-B/near-dup HP03-B-HP12-A LCS51、HP08-A-HP32-A LCS24/无 topic 映射）。P2R10 已被 P2R-11/12/13 多轮探索；P2R6B 已被 P2R-6B/P2R-7（D_B100 11/24、A2 12/24 可见）/P2R-8（decomp audit Stop）/P2R-14 探索；翻译 `p2r7_queries_en.json` 复用，HP03 fidelity_ok=false（修饰范围错位，ITT+exclude_HP03）。两 bank **分别报告、不 pool、不合并检验**。无模型调用、无新检索/rerank 打分；仅用两份冻结 raw 的顺序做确定性融合。
- 角色：沿用 DeepSeek/Hy4.1 cross-family guardrail（非第三独立、非 human）；本地 reranker 非审计/human；`author_batch_dependence_unidentifiable`；`human_blind=false`；`human_certified=false`。

## 1. 固定融合定义与臂
- 输入（只读、冻结）：P2R10 来自 `p2r13_rerank_raw.json`：`BASE` = `base_top100`、`RERANK` = `rerank_top100`；P2R6B 来自 `p2r14_retrieval_raw.json`：`BASE` = `EN_RRF_B100`、`RERANK` = `rerank_top100`。每 query 均为同一 100 候选集的两个顺序（读入时断言 24/24、100 unique、set 相等、id 合法）。
- **FUSE_RRF_B100**：每 query，对 `BASE`（rank 1..100）与 `RERANK`（rank 1..100）计算 RRF：`score(c)=1/(60+rank_base(c))+1/(60+rank_rerank(c))`，按 `(-score, chunk_id)` 排序取 top100。k=60 固定（约定先验，不调参/不网格/不改权重/不换 tie-break）。`top5=L[:5]`、`top10=L[:10]`、`top50=L[:50]` 为同一列表前缀；候选集仍为原 top100（permutation，仅护栏；candidate_all/candidate recall/doc_coverage 恒等）。
- 臂：`BASE`、`RERANK`、`FUSE_RRF_B100`，两 bank 分开各 24 query。
- 不做：其他 k/权重/线性融合/新 reranker/新检索/重译/调阈值；不选 best。

## 2. 预注册 family / reporting hierarchy（全报、不择优、无 p）
| family | contrast | bank | role | 指标 |
|---|---|---|---|---|
| **F1 primary**（family of 2 bank-specific） | `FUSE_RRF_B100 − BASE` | P2R10 与 P2R6B **分别** | **primary（唯一 hierarchy）** | `all_required_units@5;B=100` |
| F2 secondary | `FUSE_RRF_B100 − RERANK` | 两 bank 分别 | secondary | `all@5;B=100` 与 `all@10;B=100` |
| F3 secondary（回退护栏，descriptive；非 NI/非安全终点/非修复目标） | `FUSE_RRF_B100 − BASE` | 两 bank 分别 | secondary_guardrail | `all@10;B=100` |
| F4 descriptive | 三臂全表、rank-change/churn、acceptable-chunk 移动 | 两 bank 分别 | descriptive | all@5/all@10/unit recall/any/doc_rep/candidate |
- 不因结果把 primary 改为 `FUSE−RERANK all@10`；all@10 只称回退护栏（descriptive，不做非劣/等效/安全推断）；全 family 全报（含负/空结果）；两 bank 不 pool。
- 表述上限：F2 `FUSE vs RERANK` 改善只能写“相对 RERANK 缓解/未回退”；只有相对 BASE 的描述性结果才写“相对 BASE 改善（探索性）”；不得写“修复成功/reranker 有效/跨 bank 一致/泛化/确认”。

## 3. 预检（fail-closed）
- 资产 hash：读取并校验 `p2r13_rerank_raw.json`、`p2r14_retrieval_raw.json`、两 gold、两 bank 与各自 manifest 的 sha；protected 文件前后不变；输出仅 `p2r15_*`。
- 输入：每 bank 24 queries；BASE/RERANK top100 长度 100、unique、id 范围（P2R10 0–1240；P2R6B 0–1523）、set 相同；BASE != RERANK 至少 1 query（非空处理）。
- **融合复算/自证**：独立重算 FUSE RRF（每个 query）与写入结果 24/24；**hand-computed 小 fixture**（2 个列表、含并列与重复项，手算 RRF 序列必须逐位一致）；**base 回归**：三臂评估代码必须复现既有 P2R13（6/11/16/18）与 P2R14（6/8/18/14）的 BASE/RERANK all@5/all@10 以及 candidate 24/24 vs 23/24；**self-fusion 恒等仅作 sanity（数学上必然，不作融合逻辑证明）**：`RRF(BASE, BASE)==BASE`、`RRF(RERANK,RERANK)==RERANK`；记录 k=61 与 k=60 的差异 query 数（仅描述，不作为 Stop 判据）；**常数分数 tie 负控**：对非有序 fixture 用错误 key `(-score)` 保留逆序、正确 `(-score,chunk_id)` 升序，二者不同；FUSE 必须是原 top100 的 permutation（24/24，len 100 unique）；top5/top10/top50 前缀一致；candidate_all@100/candidate recall/doc_coverage 三臂相等。
- 自检：独立重算三臂 all@5/all@10；bootstrap 同 seed 一致/换 seed 变化（合成非零）；gold 与 raw query 集一致（P2R10 48 units/1 acceptable；P2R6B HP13-A/HP31-B 各 2 acceptable）；LODO doc 43/46 完整；报告标签/禁词实际扫描 + 注入坏样本必红；protected hashes 与 p2r13/p2r14 manifest 一致。

## 4. 指标/统计（definitions v3 / stats v3.1；exploratory_only）
- 三臂（每 bank）：all@5/all@10、unit recall micro/macro@5、any@5、doc_represented@5、candidate_all@100、candidate_unit_recall、doc_coverage@100、unit_first_rank@top50/@top100、top5_unique_docs、repeat_slot_rate、gold_acceptable_slots、non_gold_doc_slots、top5_set_churn、top5_order_churn、unit rank changes（BASE→RERANK→FUSE）。
- 每个 contrast（两 bank 分别）：2×2 a,b,c,d/b/c queries/tie/Δ；`mcnemar_p=null`；query bootstrap B=5000 seed=20261241 `unclustered_display`；doc two-way pigeonhole（P2R10 support 43 docs；P2R6B support 46 docs；W_A/W_B 各 len(docs) 次 iid 有放回；ΣW_A W_B d / ΣW_A W_B；禁固定除 n；报 zero_weight/denom_min_med_max/CI/frac_positive）；node single-weight；P2R10 另报 topic cluster bootstrap（13 topics），P2R6B 标 `topic_cluster_unavailable`；LODO doc（P2R10 43、P2R6B 46，成组删 query；n_rem、sign_flip、hit_zero）；discordant unique docs/doc components、effective clusters=doc components（P2R10 min with topic components），<10 → exploratory_only。
- 敏感性（每 bank 各自，post-hoc；不得替代 F1）：P2R10 逐项：exclude shared-doc/shared-chunk、leave-one-shared-doc-out 5、leave-one-shared-chunk-pair-out 4、drop HQ10/HQ21/both、exclude touch085/both085/touch090/both080/touch080（n=0 标 `evaluable=false`，不得报 Δ=0）、stratum touch085/not/both085/not/touch090/not（共 25 项）；P2R6B 逐项：exclude shared-doc/shared-chunk、leave-one-shared-doc-out 2、leave-one-shared-chunk-pair-out 2、drop HP13/HP31/HP13+HP31、exclude HP03、drop HP03+HP12、drop HP08+HP32、drop both near-dup pairs（共 13 项）；标注等价子集（如 P2R6B shared-doc=shared-chunk n=21、leave-one 等价）不得当独立佐证；每个子集报 F1/F2/F3 的 Δ。
- 机制诊断（描述性，不做因果推断）：BASE→RERANK 与 BASE→FUSE 的 48 units rank 变化分布（promoted/demoted/unchanged）、top5 churn、被 rerank 移出 top10 的 unit 有多少被 FUSE 留回 top10（描述性计数）。

## 5. Stop 线 / 不能说的话
- Stop：任一输入 hash/候选集合/permutation/融合复算/self-fusion 恒等/负控/报告扫描/自检失败；两 bank 被错误 pool 或合并；任何事后改 k/权重/阈值/臂/primary/替换 bank/文件；日志不完整/偏离未记录。
- 不能说：confirmatory/独立验证/外部验证成功/验证了 P2R-13/14/泛化/跨 bank 一致；reranker 有效/提升/优于/显著/证明；修复成功（F2 只能写相对 RERANK 缓解/未回退；F3 仅护栏）；两 bank 合并/汇总 p；all@5=answer accuracy；48 units 独立；effective clusters/CI/LODO 确认性；选 best；`confirmatory_supported=0`。
