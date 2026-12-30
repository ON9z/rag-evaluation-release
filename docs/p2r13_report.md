# P2R-13 报告：固定 top100 候选池的 cross-encoder reranking 对 top5 多证据覆盖的检验（P2R-10 frozen bank；same-bank exploratory follow-up；2026-12-27）

> 预注册 `p2r13_prereg.md`；顾问 `advisor_reply_p2r13.md`；Worker20 `worker_p2r13_design_audit.md`；Worker21 `worker_p2r13_stats_audit.md`。结果：`p2r13_rerank_raw.json`、`p2r13_rerank_results.json`、`p2r13_token_check.json`、`p2r13_selfcheck.json`。
> **机器可读标签**：`design_label=same_bank_exploratory_followup`；`same_bank_exploration_index=3`；`blind_to_trigger_evidence=false`；`design_origin=post_hoc_after_p2r12_and_p2r11_results`；`researcher_df=unaccounted_post_hoc_design_selection`；`p2r11_baseline_reused=true`；`p2r12_baseline_reused=true`；`prior_same_bank_families=[P2R-11,P2R-12]`；`inference_status=exploratory_only`；`mcnemar_p=null`（`not_computed_by_design`）；`confirmatory_supported=0`。
> 前置订正：P2R-12 报告表 F1 `+1/24` 应为 **+4.17pp**（原表误写 8.33pp；JSON 为 4.17）；P2R-12 报告已订正，见 `claims_ledger_v3_1.md` §36-订正。P2R-13 不继承该笔误。

## 1. 披露与边界（先读）
- **same-bank 第 3 次探索**：P2R-11（A2 merge）、P2R-12（dense query language）、P2R-13（rerank）共用同一 `p2r10_bank.json`（24 queries / 48 units / 43 docs / 13 topics / 19 doc-connected components；5 shared docs/10 queries；4 shared acceptable chunks/8 queries；HQ10/HQ21 同 doc 同 chunk、quote N-LCS=30；nearest-old 分层同前）。三轮并列报告、不互相验证、不合并；P2R-13 的 base EN_RRF_B100 6/24 已可见（`blind=false`）。
- **唯一 primary**：`EN_RRF_rerank_B100 − EN_RRF_B100` on `all_required_units@5;B=100`（canonical metric id；臂名区分 rerank/base）。**不做 ZH rerank 臂**（按 advisor Q1 最小多重性）。固定候选池为 `EN_RRF_B100` top100，唯一干预是用本地 `models/bge-reranker-base` 对同一 100 候选用 `(query_en, chunk body text)` 重排；`candidate_all@100`、candidate recall、`doc_coverage@100` 按构造恒等（仅护栏，不作增益）。
- **可解释边界**：只描述“在该固定 bank、固定 top100 池、该 bge-reranker-base 配置与固定英文翻译 query 下，重排后 all@5 的探索性配对点估计”；**绝不能称 reranker 有效/提升/优于/显著/证明/可泛化/独立验证/确认性**，不能与 BM25-only/P2R-5 E/旧臂作竞争或选型结论，不能把 all@5 当 answer accuracy。
- **角色**：无新 LLM 调用；复用 DeepSeek/Hy4.1 的翻译/审计角色（cross-family guardrail，非第三独立、非 human）；reranker 是本地开源模型（Sigmoid 输出），非 LLM 审计者/非 human；`author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`。

## 2. 预检、执行与运行后审计记录（全部通过；偏离如实记录）
- **候选池非自比**：从 P2R-12 raw `dense_en_top100` + `bm25_top100` 独立静态 RRF 重算 `EN_RRF_B100`，与 raw 24/24 逐位一致；24×100 unique、0-based、id∈[0,1240]；base 臂复现 P2R-12 全部已报值（all@5 6/24、all@10 16/24、any 20、doc_rep 18、candidate_all 24/24 等）；gold 按 Python 3.14 `definitions_v3.N`+body text 重算 48/48、1-based 负控 0/48。
- **模型/离线**：`models/bge-reranker-base` 离线 CUDA 加载成功（2.68s）；revision `2cfc18c9415c912f9d8155881c133215df768a70`；config/model/tokenizer/tokenizer_config sha 与 prereg 一致；CrossEncoder activation 记录为 `Sigmoid()`，`max_seq_length=512`、tokenizer `model_max_length=512`；batch=32、float32、CUDA、`(-score, chunk_id)` 排序。
- **截断（先于打分）**：实际 24×100=2400 个 `(query_en, body text)` pair 的 reranker 配对模板 token 长度 min/med/p95/max = **32/144/166/206**；`n_gt512=0`；unique chunks=935，`unique_chunks_gt512=0`（`p2r13_token_check.py` 运行后独立复核一致）；合成 >512 长文本负控 = 933 tokens >512。无截断/无 NaN/Inf。
- **置换/恒等**：24/24 rerank 输出为原 top100 集合 permutation（100/100 unique，id 0–1240）；candidate_all@100=24/24、candidate recall 100%、doc_coverage@100=24/24 在 rerank 前后逐 query 完全一致；base 与 rerank top100 的首次 rank None 均为 0（top100），top50 None 为 1 vs 2。
- **重复评分/确定性**：pass1 原输入顺序 + pass2 按 chunk_id 排序输入（换序）全部 24×100 对重跑；两轮分数 `max_abs_diff = 1.55e-6`（≤1e-4 容差），top5 稳定 24/24（`top5_mismatch=[]`）；2400 分数中只有 2 个等值并列（distinct 分数 99–100/100），tie 由 chunk_id 决定；分数范围 [3.73e-5, 0.9928]。
- **运行后审计发现与处理（Worker20 于运行启动后返回）**：
  1. raw 预检未记录 `unique_chunks_gt512` → 运行后 `p2r13_token_check.py` 补测为 **0/935**，并确认 n_gt512=0；不改 raw。
  2. 原 prereg/结果用 `;rerankB=100` 标签，非 definitions v3 规范 `;B=100` → 结果 meta 已按 canonical `;B=100` 重标注（臂名区分 rerank/base；无数据改动），原 prereg 标签保留为执行记录。
  3. 重复评分 pass2 用**换序**输入，未做同序全量重复 → 如实披露；Worker20 独立合成同序重复 max|Δ|=0，本轮不重跑（避免结果后重跑）。
  4. raw 中常数 tie 负控较弱 → `p2r13_selfcheck.py` 用逆序输入 + 错误 key `(-score)` 负控，正确 key 得升序 id、错误 key 保留逆序（两者不同），通过。
  5. 受保护文件（bank/gold/queries_en/p2r11、p2r12 raw/results/p2r5 results/两 DB/definitions 三件）与 P2R-12 manifest 的 sha 全部一致；`p2r13_*` 之外无改动。
- 自检 `p2r13_selfcheck.json`：独立重算 F1 all5 Δ+5（b=6,c=1,tie=17）、all10 Δ+2（b=4,c=2,tie=18）；bootstrap 同 seed 一致、换 seed 变化；报告扫描负控通过；无偏离未记录。

## 3. 结果（n=24；每 query m=2；48 units；43 docs；13 topics）

| arm | 池标签 | all@5 | all@10 | unit recall micro@5 | any@5 | doc_repr@5 | candidate_all | doc_coverage | top5_unique_docs mean | gold acceptable slots mean | non-gold doc slots mean |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EN_RRF_B100（base） | `;B=100` | 6/24 (25.0%) | 16/24 (66.67%) | 54.17% | 20/24 | 18/24 | 24/24 | 24/24 | 2.250 | 1.083 | 0.542 |
| EN_RRF_rerank_B100 | `;B=100`（rerank 顺序） | **11/24 (45.83%)** | 18/24 (75.0%) | 68.75% | 22/24 | 23/24 | 24/24 | 24/24 | 2.833 | 1.375 | 0.917 |

- 两臂 `unit_recall_micro@5 = macro@5`（每 query m=2；48 units 嵌套，不是 n=48）；candidate 指标恒等（24/24、100%、doc_coverage 24/24）只作护栏。
- top5 churn（描述性）：`mean_top5_set_churn=2.042`（24/24 query 的 top5 集合有替换），`mean_top5_order_churn=4.25`；48 units 的 top100 首次 rank 变化：25 个变好、8 个不变、15 个变差（含大幅变化，如 -30/-19/-18 与 +79/+30/+27）。
- base 臂 top5 单 doc 冗余 `repeat_slot_rate` 0.55→0.433；gold acceptable slots 1.083→1.375；non-gold doc slots 0.542→0.917（rerank 既引入更多非 gold 槽，也引入更多 gold acceptable 槽；仅描述）。

## 4. 预注册 primary 对比（all@5 主；全量见 JSON）

| metric | a,b,c,d | tie | Δ | b (gained) / c (lost) | query bootstrap CI (unclustered_display) | doc two-way pigeonhole CI (post-hoc) | node CI | topic CI | LODO doc/topic range | effective clusters |
|---|---:|---:|---:|---|---|---|---|---|---|---:|
| **all_required_units@5;B=100** | **5,6,1,12** | **17** | **+5/24 (+20.83pp)** | **+HQ06,+HQ09,+HQ10,+HQ14,+HQ18,+HQ19 / −HQ03** | [0.00, 41.67]（mean 20.91, frac_positive .972） | [−10.00, 58.33]（weighted 21.24） | [−10.00, 56.76] | [0.00, 38.10] | doc [17.39 (n=23) .. 26.09 (n=23)]；topic [15.00 (n=20) .. 26.09 (n=23)]；无变号/无触 0 | 6 (<10) |
| all@10;B=100（secondary） | 14,4,2,4 | 18 | +2/24 (+8.33pp) | +HQ01,+HQ10,+HQ24,+HQ26 / −HQ03,−HQ15 | [−12.50, 29.17]（mean 8.28） | [−24.00, 43.75]（weighted 8.71） | [−25.71, 42.86] | [−11.54, 30.00] | doc [4.35 .. 13.64]；topic [4.35 .. 13.64]；无变号/无触 0 | 6 |

- all@5：discordant 7 queries（HQ06/HQ09/HQ10/HQ14/HQ18/HQ19 增；HQ03 减），discordant unique docs 14、doc components 7、topic components 6、shared docs 2、shared chunk queries 2、near-dup 不在 discordant；`effective_clusters=min(7,6)=6 <10` → `exploratory_only`。pigeonhole 的随机分母 min/med/max=5/24/56，zero_weight_draws=0。
- 解读限制：虽然 Δ=+5、LODO 全正、敏感性子集均非负，但 **same-bank 第 3 次探索、无 p/null、effective clusters=6、单翻译/单 reranker/单模型、researcher df 未受控**；只能报告上述描述性配对点估计与敏感性，不能称 rerank 有效/提升/优于或确认性结论。

## 5. 预注册敏感性（全部 post-hoc/exploratory；不得替代 primary）
- **shared/near-dup**：排除全部 shared-doc queries（n=14）rerank 7 vs base 4（Δ+3，b/c=4/1）；排除 shared-chunk queries（n=16）7 vs4（+3）；leave-one-shared-doc-out 5 个：Δ=+4 或 +5；leave-one-shared-chunk-pair-out 4 个：Δ=+4 或 +5；drop HQ10（23）4（10 vs6）；drop HQ21（23）+5（10 vs5）；drop both（22）+4（9 vs5）。所有子集 Δ≥+3，无反向。
- **nearest-old 分层/排除**：touch≥.85（18 条）rerank 8 vs base 4（+4，b/c=5/1）；not touch≥.85（6 条）3 vs2（+1）；both≥.85（10 条）5 vs3（+2）；not both≥.85（14 条）6 vs3（+3）；touch≥.90（2 条）1 vs1（0）；not touch≥.90（22 条）10 vs5（+5）；exclude touch≥.85（剩6）3 vs2（+1）；exclude both≥.85（剩14）6 vs3（+3）；exclude touch≥.90（22）10 vs5（+5）；exclude both≥.80（剩2）0 vs0；exclude touch≥.80（剩0）空式不可评估。
- **逐 topic**：+1 topic4（HQ06）、+1 topic6（HQ18）、+1 topic12（HQ10 等）、+2 topic15（HQ09,HQ14）、+1 topic18（HQ19）、−1 topic7（HQ03），其余 7 个 topic Δ0；7 个 singleton 只单列，不作 topic 推断。
- 全部子集明细在 `p2r13_rerank_results.json.sensitivities` / `per_topic`。

## 6. 结论与不能说
- 在该 same-bank exploratory 设置下（固定 P2R-10 bank、固定 EN_RRF_B100 top100 候选池、固定 `bge-reranker-base` 配置与固定英文翻译 query、重排仅改变顺序），`all_required_units@5;B=100` 为 **11/24 vs 6/24**（Δ+5，b=6/c=1/tie=17）；`all@10` 18 vs16（Δ+2）；candidate 覆盖恒等 24/24；LODO doc/topic 全正（17.39–26.09pp / 15.00–26.09pp），分层与 shared 敏感性均非负。但 effective clusters=6（<10）、CI 跨 0/触 0、same-bank 复用/无 p/researcher df/单翻译单模型 → **仅 exploratory_only 描述性结果**。
- 不得说：reranker 有效/提升/优于/显著/证明/可泛化/独立验证/确认性；优于 BM25-only 或旧臂/P2R-5 E；纯语言因果；机制成立（“top5 排序是瓶颈”只是触发假设）；all@5 = answer accuracy/faithfulness/完整 RAG；48 units 独立；candidate 恒等作增益；把 LODO range/CI/effective clusters 当确认性；选 best/改配置重跑；旧 P2R-11/P2R-12 结果翻案；`confirmatory_supported=0`。
