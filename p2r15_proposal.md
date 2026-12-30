# P2R-15 提案草案：用 base-ranking 与 rerank-ranking 的 RRF 融合修复 top10 回退（两 frozen bank 的 post-hoc exploratory repair；2026-12-27）

## 0. 触发证据（P2R-13/P2R-14 事后观察，只作假设生成）
- P2R-13（P2R-10 bank）：固定 EN_RRF_B100 top100 池、bge-reranker-base 重排后 all@5 6→11（+5）、all@10 16→18（+2）。
- P2R-14（旧 P2R-6B bank）：同流程 all@5 6→8（+2）但 **all@10 18→14（−4）**；逐 unit rank 显示 rerank 会把 base top1–top10 的可接受 chunk 推到 top10 之外（如 HP04-A 7→13、HP08-B 1→14、HP12-A/B 2/3→18/6、HP18-A 10→11/B 5→12、HP20-A 1→12、HP21-A 7→17、HP26-A/B 3/4→44/7），同时把 base rank 6–20 的 chunk 提升进 top5（HP03-B 14→3、HP09 8/9→3/1、HP10-A 22→4、HP15-B 9→3、HP23-A 11→2、HP32-B 8→4）。⇒ 纯 rerank 在 top5 与 top10 之间存在 tradeoff，可能由“只在单一 top-k 选一个分数最高集合”造成。
- 假设修复：**把 base RRF 顺序与 rerank 顺序再做一次 RRF（k=60）**，得到一个同时保留 base top10 稳定性与 rerank top5 提升的单一列表；候选集仍为同一 top100（permutation 不变量）。本轮不调用任何模型、不重跑检索，仅用两份已冻结 raw 的 base/rerank 顺序做确定性融合。
- **事后性**：融合规则是在看见 P2R-13/P2R-14 结果后提出的；两 bank 都已被多轮探索；标 `post_hoc_two_bank_exploratory_repair`、`blind=false`、`researcher_df=unaccounted_post_hoc_design_selection`；两 bank 分开报、不 pool、不合并检验、无 p、不称确认/验证/泛化；`confirmatory_supported=0`。

## 1. 固定融合定义与臂
- 基础臂 `BASE`：P2R-13/P2R-14 的 `EN_RRF_B100` top100（已有 raw，读入并校验）。
- 重排臂 `RERANK`：`bge-reranker-base` 重排顺序（已有 raw，读入并校验）。
- **融合臂 `FUSE_RRF_B100`**：对每个 query，对两个有序列表 `BASE`（rank 1..100）与 `RERANK`（rank 1..100）计算 RRF 分数 `score(c)=1/(60+rank_base(c))+1/(60+rank_rerank(c))`，按 `(-score, chunk_id)` 排序取 top100。固定 k=60（与现有 pipeline 的 RRF 相同），不调 k/权重/阈值、不做其他融合变体。
- 每个臂产出 `top5=L[:5]`、`top10=L[:10]`、`top50=L[:50]`（同一列表前缀），`candidate_all@100` 与 candidate recall/doc_coverage 为同一 top100 集合（permutation 不变量，仅护栏）。
- 两 bank 分别运行：`P2R10`（P2R-10 bank；`p2r13_rerank_raw.json`）与 `P2R6B`（old bank；`p2r14_retrieval_raw.json`）。

## 2. 预注册 contrast registry（全报、不择优、无 p）
| family | contrast | bank | role | 指标 |
|---|---|---|---|---|
| F1 primary（family of 2 bank-specific） | `FUSE_RRF_B100 − BASE` | P2R10 与 P2R6B 分别 | primary（仅此 family） | `all_required_units@5;B=100` |
| F2 secondary | `FUSE_RRF_B100 − RERANK` | 两 bank 分别 | secondary repair check | `all@5;B=100` 与 `all@10;B=100` |
| F3 secondary | `FUSE_RRF_B100 − BASE` | 两 bank 分别 | secondary | `all@10;B=100` |
| F4 descriptive | BASE / RERANK / FUSE 三臂全表、rank-change/churn | 两 bank | descriptive | all@5/all@10/unit recall/any/doc_rep/candidate |
- 不新增其他融合权重/k；不选 best；F1 不因结果改为 F2/F3；两 bank 不 pool。

## 3. 数据/预检（fail-closed）
- 只读资产：`p2r13_rerank_raw.json`（sha 冻结）、`p2r14_retrieval_raw.json`、`p2r10_bank.json`、`p2r11_gold_units.json`（P2R10）、`p2r6b_bank.json`、`p2r14_gold_units.json`（P2R6B）；不覆盖任何旧文件；输出 `p2r15_*`。
- 对每个 bank：24 queries；BASE/RERANK top100 长度 100、unique、id 范围正确、集合相同；融合输出必须为同一集合 permutation（24/24）；融合列表无重复/长度 100；top5/top10/top50 前缀一致；candidate_all@100 等恒等；`BASE` 与 `RERANK` 在至少 1 query 不同（处理非空）；常数分数 tie 负控（错误 key 必红，正确 `(-score,chunk_id)`）。
- Gold 复用两冻结 gold sidecar（P2R10 48 units/1 acceptable each；P2R6B 48 units/HP13-A/HP31-B 各 2 acceptable）；核对 gold 与 raw 的 query 集一致；不重算/重跑模型；无新 LLM 调用。
- 自检：独立重算三臂 all@5/all@10；融合公式独立复算 24/24 与写入一致；bootstrap seed 合成验证；报告标签/禁词扫描（含实际报告扫描与注入坏样本必红）；protected hashes 与 p2r13/p2r14 manifest 一致；LODO/boot 以两 bank 各自依赖（P2R10 43 docs、P2R6B 46 docs；P2R10 有 topic 13 可报 topic bootstrap，P2R6B 无 topic 只报 doc）。

## 4. 指标/统计（definitions v3 / stats v3.1；exploratory_only）
- 各 bank、各臂：all@5/all@10、unit recall micro/macro@5、any@5、doc_represented@5、candidate_all@100、candidate_unit_recall、doc_coverage@100、unit_first_rank@top50/@top100、top5_unique_docs/repeat_slot_rate/gold_acceptable_slots、top5_set_churn/order_churn、unit rank changes（BASE→RERANK→FUSE）。
- 每个 contrast（两 bank x registry）：2×2 a,b,c,d/b/c queries/tie/Δ；`mcnemar_p=null`；query bootstrap B=5000 seed=20261241 `unclustered_display`；doc two-way pigeonhole（各 bank support 43/46 docs，随机分母 ΣW_A W_B d / ΣW_A W_B；zero_weight/denom）、node single-weight；P2R10 另报 topic cluster bootstrap（13 topics），P2R6B 标 `topic_cluster_unavailable`；LODO doc 43/46（n_rem、sign_flip、hit_zero）；discordant doc components/effective clusters<10 → exploratory_only。
- 敏感性：各自沿用冻结 bank 的敏感性清单（P2R10：shared docs/chunks、HQ10/HP21、nearest-old 分层/排除；P2R6B：shared docs/chunks、HP13/HP31 multi、HP03、near-dup pairs），每个子集报 F1/F2/F3 的 Δ。
- 机制诊断（描述性）：BASE→RERANK 与 BASE→FUSE 的 unit rank 变化分布（promoted/demoted counts）、top5 churn、all@10 被 demote 的单元数；不含推断检验。

## 5. Stop 线/不能说的话
- Stop：任一 raw/gold/hash/候选集合/permutation/融合公式/自检/报告扫描失败；任何事后改 k/权重/阈值/臂/primary/替换 bank；日志不完整/偏离未记录。
- 不能说：confirmatory/独立验证/外部验证成功/泛化/验证了 P2R-13/14；reranker 有效/提升/优于/显著/证明；两 bank 合并/汇总 p；FUSE 修复成功（若仅描述性）；all@5=answer accuracy；48 units 独立；effective clusters/CI/LODO 确认性；选 best；`confirmatory_supported=0`。
