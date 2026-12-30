# P2R-14 报告：旧 P2R-6B bank / old 330-doc corpus 上的外部 bank 探索性检验（fixed-pool cross-encoder reranking；2026-12-27）

> 预注册 `p2r14_prereg.md`（写于运行前 21:45:59；运行 21:47）；顾问 `advisor_reply_p2r14.md`；Worker22 `worker_p2r14_design_audit.md` 与 Worker23 `worker_p2r14_stats_audit.md` 为**运行后返回的独立复核审计**（非“审计先于运行”；不声称审计先行冻结）。运行后按审计意见修正的是元数据/自检/报告文字（1-based 字段、checks 实算、LODO 全量落盘、报告扫描、审计时序披露），未改 primary/臂/阈值/数据。结果：`p2r14_gold_units.json`、`p2r14_retrieval_raw.json`、`p2r14_rerank_results.json`、`p2r14_selfcheck.json`。
> **机器可读标签**：`design_label=external_bank_exploratory_validation`；`design_origin=post_hoc_after_p2r13_result`；`researcher_df=unaccounted_post_hoc_design_selection`；`blind_to_trigger_evidence=false`；`p2r13_result_visible=true`；`inference_status=exploratory_only`；`mcnemar_p=null`（`not_computed_by_design`）；`confirmatory_supported=0`。

## 1. 披露与边界（先读）
- **外部 bank 定位**：旧 `p2r6b_bank.json`（24 clean HP queries / 48 units / 46 unique docs / 2 shared docs `arxiv:2502.03373`、`arxiv:2504.03234`；2 shared acceptable chunks 630/590；2 multi-acceptable units HP13-A、HP31-B（各 2 个 acceptable chunk）；near-dup quotes HP03-B/HP12-A LCS=51、HP08-A/HP32-A LCS=24；22 query-connected components）+ 旧 DB `rag_p2_arxiv_bge.db`（330 docs/1524 chunks；与 P2R-10 ext 255 docs doc-ID **0 overlap**）。旧 bank 曾用于 P2R-7 的翻译、分解与检索（D_B100 all@5=11/24、A2=12/24 等结果已见）及 P2R-8 decomposition 审计（Stop）；历史暴露不止 decomposition；同作者/模型家族、P2R-13 结果已见（blind=false、`p2r7_result_visible=true`）；无 topic_batch 映射（不报 topic cluster bootstrap、不作 topic 泛化）。两 bank **不 pool/不合并检验**；本报告只能称“外部旧 bank 探索性结果”，不称 external validation 成功、独立验证、确认性复制或泛化。
- 翻译：复用 `p2r7_queries_en.json`；P2R-7 Hy4.1 翻译 audit 23/24 pass，**HP03 fidelity_ok=false（修饰范围错位）**，entities/no_added/no_expansion 通过；主分析 ITT 24，另报 exclude_HP03 敏感性；未重译/改译。
- **唯一 primary**：`EN_RRF_rerank_B100 − EN_RRF_B100` on `all_required_units@5;B=100`。`ZH_RRF_B100` 仅作 P2R-7 复现质控（top5/top10/top50 复现 24/24），不做 EN−ZH 语言对比/不作推断；`BM25_only_B100` 仅描述性负控。无 ZH rerank 臂；无新 LLM 调用。
- 角色：DeepSeek/Hy4.1 历史角色（cross-family guardrail，非第三独立、非 human）；本地 `bge-reranker-base` 非 LLM 审计/human；`author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`。
- 读法约束：若 primary 反向/持平或 exclude_HP03 翻转 → 只能报未显示同向/敏感不稳定；本轮 primary 为 +2 且 exclude_HP03 仍 +1（未翻转），但 all@10 为 −4，方向仅在 primary 指标上同向、在 all@10 上不同向，且样本小/历史暴露/无 topic/翻译 HP03 限制，**不能作确认或泛化**。

## 2. 预检与执行（全部通过，无 Stop）
- **资产/结构**：bank sha `c82e84f9…`、queries_en sha `649cd9cd…`、old DB sha `96d6a115…`、p2r7 corrected sha `e32e7548…`；受保护文件前后 sha 不变。Gold 按 Python 3.14 `definitions_v3.N` + old DB body text 重算，并先逐 unit 断言 gold 的 pid/label/doc/quote/acceptable 与 bank 一致（48/48）：48/48 units 的 acceptable 集合与 bank acc1/acc2 逐集合一致（HP13-A/HP31-B 各 2 个 acceptable）；0 空；**1-based 负控 matches=0/48（differences=48/48）**；A_doc≠B_doc 24/24；46 unique docs/48 slots、2 shared docs、2 shared chunks、2 multi-acceptable、distinct acceptable chunks 48；P2R-10 ext overlap 0；22 query components；near-dup 记录：N-规范化最长公共子串（非子序列）≥15 为 HP03-B/HP12-A LCS=51、HP08-A/HP32-A LCS=24；raw 小写子串口径另有 2 对边界（HP23-B/HP28-B、HP10-B/HP25-B）已披露。
- **检索复现/质量**：旧 DB 新 MiniLM 编码（tokens min/med/max=12/124/191，>256=0）+ BM25 + RRF；**`ZH_RRF_B100` top5/top10/top50 与 P2R-7 corrected D_B100 24/24 逐位一致**；EN/ZH 共享同一 BM25 top100 列表；EN_dense≠ZH_dense 24/24、EN_RRF≠ZH_RRF 24/24；负控：RRF k=61 在 17/24 改变，中文 query BM25 在 24/24 不同。
- **Reranker**：`models/bge-reranker-base` 离线 CUDA 加载；revision/hash 同 P2R-13；CrossEncoder activation 记录为 `Sigmoid()`、`max_seq_length=512`、batch32、输入 `(query_en, body text)`、tie `(-score,chunk_id)`。
- **截断（先于打分）**：2400 pairs token min/med/p95/max = **33/147/174/196**；`n_gt512=0`；unique chunks=1037、`unique_chunks_gt512=0`；合成 >512 负控=960。无 NaN/Inf。
- **置换/恒等**：24/24 rerank 输出为原 EN_RRF_B100 top100 集合 permutation；candidate_all@100=23/24、candidate recall 97.92%、doc_coverage@100=24/24 在 rerank 前后逐 query 完全一致（不变量护栏）。
- **重复评分**：pass1 原输入顺序 + pass2 按 chunk_id 排序换序，全部 2400 pairs；`max|Δ|=1.51e-6`，top5 稳定 24/24；分数 tie 由 chunk_id 决定；常数分数 tie 负控（逆序 + 错误 key 必红）通过。
- 自检 `p2r14_selfcheck.json`（运行后修正）：独立重算 primary all5 Δ+2（b=6,c=4,tie=14）、all10 Δ−4（b=3,c=7,tie=14）；ZH_RRF 复现 24/24；token/permutation/candidate 指标逐 query 恒等 24/24/tie 负控/受保护 hash 对齐旧 manifest 全部通过；`p2r14_report_check.json` 实际扫描本报告：必需标签全在、结果/结论段禁词 0 命中、注入坏样本必红。

## 3. 臂结果（n=24；48 units；46 docs；无 topic 映射）

| arm | 池标签 | all@5 | all@10 | unit recall micro@5 | any@5 | doc_repr@5 | candidate_all | doc_coverage | top5_unique_docs mean |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EN_RRF_B100（base） | `;B=100` | 6/24 (25.0%) | 18/24 (75.0%) | 58.33% | 22/24 | 16/24 | 23/24 | 24/24 | 2.333 |
| EN_RRF_rerank_B100 | `;B=100`（rerank 顺序） | **8/24 (33.33%)** | 14/24 (58.33%) | 56.25% | 19/24 | 21/24 | 23/24 | 24/24 | 2.917 |
| ZH_RRF_B100（仅质控） | `;B=100` | 11/24 | 18/24 | 68.75% | 22/24 | 17/24 | 23/24 | 24/24 | 2.5 |
| BM25_only_B100（仅负控描述，非竞争基线） | `;B=100`（BM25-only 池） | 6/24 | 16/24 | 56.25% | 21/24 | 17/24 | 24/24 | 24/24 | 2.25 |

- 两臂 `unit_recall_micro@5 = macro@5`（每 query m=2；48 units 嵌套，不是 n=48）；candidate 指标 rerank 前后恒等（23/24、97.92%、doc_coverage 24/24）仅护栏；唯一 candidate miss 为 **HP19-A（chunk 778）**，all@5 理论上限 23/24，两臂 candidate_unit_recall 97.92%；`unit_first_rank@top100` None=1（top50 None base 1 / rerank 3）。
- top5 churn：`mean_top5_set_churn=2.167`（23/24 query 有替换）、`mean_top5_order_churn=4.375`；gold acceptable slots 1.208→1.167；non-gold doc slots 0.792→1.083。
- 多 acceptable unit 敏感性：排除 HP13/HP31 的 unit recall@5 base 59.09% vs rerank 56.82%；HP13/HP31 两题上 base 50% vs rerank 50%（均描述性）。

## 4. 预注册 primary 对比（all@5 主；全量见 JSON）

| metric | a,b,c,d | tie | Δ | b (gained) / c (lost) | query bootstrap CI (unclustered_display) | doc two-way pigeonhole CI (post-hoc) | node CI | LODO doc range | effective clusters |
|---|---:|---:|---:|---|---|---|---|---|---:|
| **all_required_units@5;B=100** | **2,6,4,12** | **14** | **+2/24 (+8.33pp)** | **+HP03,+HP09,+HP10,+HP15,+HP23,+HP32 / −HP06,−HP12,−HP26,−HP28** | [−16.67, 33.33]（mean 8.44, frac_positive .683） | [−36.00, 52.00]（weighted 8.36） | [−35.00, 50.00] | doc n_docs=46；**n_rem 44×23 + 2×22**；范围 [4.35 .. 13.04]，无变号/无触 0 | 9 (<10) |
| all@10;B=100（secondary） | 11,3,7,3 | 14 | −4/24 (−16.67pp) | +HP03,+HP10,+HP23 / −HP04,−HP08,−HP12,−HP18,−HP20,−HP21,−HP26 | [−41.67, 8.33]（mean −16.63） | [−58.82, 25.00]（weighted −16.52） | [−58.06, 25.00] | doc [−22.73 .. −13.04]（n=22/23；无变号/无触 0） | 9 |

- all@5：discordant 10 queries，discordant unique docs 19、doc components 9、shared docs 2、shared chunk queries 2；`effective_clusters=9 <10` → `exploratory_only`。pigeonhole 随机分母 min/med/max=4/24/52、zero_weight_draws=0。
- 与 P2R-13（P2R-10 bank）的并列描述（不 pool、不合并检验）：P2R-13 primary all@5 +5/24（6→11），本外部 bank +2/24（6→8）——**仅与 P2R-13（P2R-10 bank）的 primary all@5 探索性方向同向**；本 bank all@10 为 −4/24（18→14），与 P2R-13 的 +2 方向不同；unit recall@5 58.33%→56.25%（−2.08pp）、any@5 22→19（−3）。仅能写“该外部旧 bank 的探索性 primary all@5 结果与 P2R-13（P2R-10 bank）方向同向，但量级更小、all@10 与 unit recall/any 不同向；不是外部验证成功/不是确认/不是整体同向”。

## 5. 预注册敏感性（全部 post-hoc/exploratory；不得替代 primary）
- shared/near-dup：排除 shared-doc queries（n=21）rerank 7 vs base 5（Δ+2）；排除 shared-chunk（n=21）7 vs5（+2）；leave-one-shared-doc-out 2 个：Δ+1/+2；leave-one-shared-chunk-pair-out 2 个：Δ+1/+2；drop HP03&HP12（near-dup）7 vs5（+2）；drop HP08&HP32 7 vs6（+1）；drop both near-dup pairs（n=20）6 vs5（+1）。
- 多 acceptable/翻译：drop HP13（n=23）8 vs6（+2）；drop HP31 8 vs6（+2）；drop both 8 vs6（+2）；**exclude HP03（translation fail）7 vs6（+1，仍同向但变小，未翻转）**。
- 全部 query-level primary all@5 敏感性 Δ≥+1、无反向（注意：仅限 query-level primary all@5；unit-level 并非全部非负：全 48 unit recall 58.33→56.25（−2.08pp），去掉两个 multi-acceptable unit 后 46-unit 58.70→56.52，HP13-A 由未中→中、HP31-B 由中→未中；all@10 为 −4；any@5 22→19）。敏感性中 shared-doc 与 shared-chunk 标签实为同一子集（n=21，均排除 {HP03,HP12,HP39}），leave-one shared doc 与 leave-one shared chunk pair 亦存在等价子集；不得把多个标签当独立佐证。样本小、CI 宽、effective clusters=9<10、历史暴露与无 topic 限制 → 仅描述。

## 6. 结论与不能说
- 在该外部旧 bank 固定 EN_RRF_B100 top100 池、固定 `bge-reranker-base` 配置（英文 query+body）下，rerank 后 `all_required_units@5;B=100` 为 8/24 vs base 6/24（Δ+2，b=6/c=4/tie=14）；all@10 为 14 vs18（Δ−4）；candidate 覆盖恒等（23/24）；doc_represented@5 16→21；LODO doc +4.35..+13.04pp（46 docs，44×n_rem23 + 2×n_rem22），无变号/触 0；effective clusters=9<10；全部 query-level primary all@5 敏感性 Δ≥+1，exclude HP03 仍 +1（7 vs6）；unit-level/all@10/any@5 方向不一致。
- 输出边界：只能说“在外部旧 P2R-6B bank 的探索性 primary all@5 上，结果与 P2R-13（P2R-10 bank）方向同向（+2 vs +5），但量级更小、all@10 与 unit recall/any 不同向；不是 external validation/独立验证/确认性复制/整体同向”。不得说 reranker 有效/提升/优于/显著/证明/泛化/跨 topic 泛化；不得与 P2R-13/两 bank 合并/汇总 p；不得把 ZH_RRF 11/24 或 BM25 6/24 作语言/机制结论；不得把 48 units 当独立 n；`confirmatory_supported=0`。
