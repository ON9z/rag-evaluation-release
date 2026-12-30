# P2R-13 独立统计/声明审计（Worker21；静态审计）

- 审计日期：2026-12-27
- 工作目录：`C:/Users/<USER>\rag_experiment_20261223`
- 范围：**只读静态审计**。未运行任何检索、rerank 打分、模型加载/编码或臂评分；未修改任何 frozen 文件；只写本文件 `worker_p2r13_stats_audit.md`。
- 审计对象：`p2r13_proposal.md`、`advisor_reply_p2r13.md`、`p2r12_prereg.md`、`p2r12_report.md`、`p2r12_retrieval_results.json`、`p2r12_retrieval_raw.json`、`p2r11_gold_units.json`、`p2r10_bank.json`、`definitions_spec.md` §8 v3.1、`metric_registry.md` §5、`eval_p2r12_metrics.py`、`p2r12_selfcheck.py`、`p2r12_manifest.json`、`eval_p2r5_crosslingual.py`（P2R-5 E 输入配方对照）。
- 口径：**已核** = 我用只读 Python/JSON/SQLite/哈希静态复算或直接对照源文件；**未核** = 现有文件无法验证或需运行模型/tokenizer；**推断** 会明确标注。

## 0. 结论（先读）

**总评：设计方向可行（固定 `EN_RRF_B100` top100 候选池、仅顺序重排、单一 within-EN primary），P2R-12 触发数字已静态复核一致；但当前 `p2r13_proposal.md` 是提案草稿，不能原样冻结。** 冻结前必须补以下 P0 项（详见 §6）：

1. **标签不全且只在正文**：缺 `p2r11_baseline_reused`（及 `p2r12_baseline_reused`）、`mcnemar_reason`、`same_bank_exploration_index=3`、`blind_to_trigger_evidence=false`、contrast `role`/`selection_policy`、author/non-human 标签；必须同时写入 prereg、结果 JSON 顶层、报告页眉。
2. **建议删除 ZH 对称 secondary**（advisor Q1 明确建议，最小多重性）。提案保留 ZH arm；若保留必须独立 family/role、两臂全检（4800 pairs）、明示「同一英文 `query_en` 输入，非语言对比/非控制」、全报、不选 best。
3. **候选池「与 P2R-12 raw 逐位一致」若从 raw 复制再比是恒真**：必须用 raw sha + RRF 静态重算 + 复现 P2R-12 base arm 全部已报数值（6/24 等）；并明确 `candidate_all@100`、`candidate_unit_recall`、`doc_coverage@100` 是 permutation 下的**按构造不变量**，不得当 rerank 增益或「无效应」。
4. **禁语清单有漏洞**：`p2r13_proposal.md:29` 写「reranker 有效/提升/更优（若无描述性支持或 truncation>0）」——条件句必须改成**无条件禁用**；补「显著/证明/优于/泛化/趋势/边际/接近显著/非劣/等效/无差异/机制成立」等；触发证据「排序/选择是主要 gap」只能作假设，不是已证机制；BM25-only 7/24 高于 EN_RRF 6/24（candidate miss 是 HQ04，EN dense_B50 miss 是 HQ01/HQ26），`（HQ26 之外）` 措辞需改准。
5. **统计必报缺具体计数与公式**：5 shared docs/10 queries、4 shared chunk pairs/8 queries、HQ10/HQ21 near-dup、nearest-old 各层计数、LODO 的 43/13 与 `n_rem`/`sign_flip`/`hit_zero`、`effective_clusters=min(doc_components,topic_components)`、全部 bootstrap 的 B/seed/随机分母、全部敏感性 n 清单。
6. **预检/负控缺项**：重复评分须全流程（同 batch + 输入换序，非只 top10 对）、常数分数 tie 负控、输入顺序置换不变性、tokenizer **实际** special tokens 计数（不能用 `+4` 估算代替）、CrossEncoder activation（sigmoid/identity）与饱和 tie、OOM 即 Stop、跨进程 bootstrap、完整报告+JSON 扫描、protected sha 前后、base arm 复现。
7. **Secondary 描述项不全**：缺 top5 churn / rank changes / mediators / `non_gold_doc_slots` / `unit_first_rank@top50` 与 `@top100` 的 None 数；需写死定义。
8. **不要继承 P2R-12 报告笔误**：`p2r12_report.md:43` 的 F1「+1/24 (+8.33pp)」是错的；`p2r12_retrieval_results.json` 的 `delta_pp=4.17`。+1/24 = **+4.17pp**（2/24 才是 8.33pp）。P2R-13 引用时必须写 4.17pp。

---

## 1. 已核数值、结构与资产（静态复算）

### 1.1 资产哈希（本次实际计算）

| 文件 | sha256（本次实测） | 对照 |
|---|---|---|
| `p2r12_retrieval_raw.json` | `7919b0d2b4a04e7957901cec5098724e85d976f22c5f58717d313fbab86dd61b` | 与 proposal:15 的 `7919b0d2…`、`p2r12_manifest.json`、results meta `raw_sha256` 一致 |
| `p2r10_bank.json` | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | 一致 |
| `p2r11_gold_units.json` | `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c` | 一致 |
| `p2r11_queries_en.json` | `899fee5bc859ab3f4ca4ac95ef7e3901928471b6a01aad684eb48fe60459149a` | 一致 |
| `rag_p2_arxiv_ext_bge_b.db` | `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f` | 一致；SQLite 静态查得 1241 chunks / 255 docs |
| `p2r11_retrieval_raw.json` | `0189e5033ece601dd5e13439c6f4cfc94f28b267de88f07330db3481c243f3ad` | 旧结果，只读保护 |
| `p2r11_retrieval_results.json` | `6eede2ee4fd831a9aef5c39338c3a914e8cb38ffcf6947203ed08d12553e6408` | 旧结果，只读保护 |
| `p2r12_retrieval_results.json` | `4790823b5ba70ea8846796e61666ad57e2257dd7a0e37f8d126af10ba068a765` | 与 `p2r12_manifest.json` 一致 |
| `definitions_spec.md` | `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86` | v3.1 §8 在 `:90-103` |
| `metric_registry.md` | `1a39673a809c896f9a24c5819898e8ba5318bee84d15ceab1ce3574ac1e926e4` | §5 在 `:49-52` |
| `definitions_v3.py` | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` | 只读保护 |
| `p2r5_retrieval_results.json` | `1142d8447d6e7c4ca885bc5f90f8e5064ca4b04e3f66d47217a9fd6255cddac6` | 旧结果，只读保护 |

- `p2r12_retrieval_raw.json` 的 `meta.protected_sha_before == protected_sha_after`（10 个文件均相等），说明 P2R-12 运行前后未改旧资产。
- `p2r12_retrieval_raw.json` 的 24 个 `query_en` 与 `p2r11_queries_en.json` 的 `text_en` **24/24 字节相等**；`query_zh` 与 `text_zh` 24/24 相等。P2R-13 可直接用 raw 的 `query_en`，但必须断言相等并记录两文件 sha。

### 1.2 结构与依赖（已核；来源 `p2r10_bank.json` / `p2r11_gold_units.json`）

| 项 | 数值 | 核验 |
|---|---:|---|
| queries `n` | **24** | bank/gold/raw 一致 |
| units | **48**（24×2；每 query A/B 各 1；每 unit 恰 1 个 acceptable chunk） | gold `units` 48；A=24/B=24 |
| `m(q)` | 全 24 为 **2** | `m=2`；micro=macro 是代数结果，**48 units 不是独立 n** |
| `A_doc ≠ B_doc` | **24/24** | bank 核验 |
| unique docs / doc slots | **43 / 48** | 静态集合 |
| reused docs | **5 docs 各用 2 次**（max reuse=2；38 single）：`arxiv:2506.23611`、`2507.05248`、`2509.13211`、`2502.19982`、`2510.00705` | 静态计数 |
| endpoint A unique / B unique / overlap | **22 / 24 / 3** | 静态集合 |
| topics | **13**；sizes `4,4,3,2,2,2,1×7`（topic 1:2,3:1,4:4,5:1,6:1,7:1,10:2,12:3,13:2,15:4,17:1,18:1,20:1） | gold `nearest_old_layers` |
| doc-connected components | **19** | 按 shared A/B doc 连通的 union-find 静态复算 |
| distinct acceptable chunks | **44**（48 unit-chunks 中 4 对共享） | gold `distinct_acceptable_chunks=44` |
| shared docs / queries | **5 docs / 10 queries**（HQ07,10,14,15,16,17,20,21,22,26） | `shared_doc_pairs` |
| shared acceptable chunks / queries | **4 对 / 8 queries**：chunk 23（HQ07-A/HQ15-B）、664（HQ10-A/HQ21-B）、859（HQ14-A/HQ22-B）、562（HQ17-A/HQ26-A）；queries = HQ07,10,14,15,17,21,22,26 | `shared_acceptable_chunks` / `shared_chunk_pairs` |
| near-dup quote | **HQ10/HQ21**：同 doc `2507.05248`、同 chunk `664`、同 topic `12`、quote N-LCS=**30**（LCS≥15 唯一；次高 14/13/12/11 来自 `p2r11_prereg.md:19`，本次未逐条重算 LCS；`p2r10_bank_checks.json` 的 `near_dup_quotes_lcs_ge15` 仅此一对）；query raw_lcs=14 | gold/checks |
| nearest-old（query 层） | touch≥.85 **18**、not **6**；both≥.85 **10**、not **14**；touch≥.90 **2**（HQ24,HQ27）、not **22**；touch≥.80 **24**、both≥.80 **22** | gold `nearest_old_layers` 静态计数 |
| nearest-old（doc 层） | bank docs ≥.85 **26/43**、≥.90 **2/43** | gold `nearest_old_ge085_docs` / `ge090_docs` |
| 全 corpus 255 docs nearest-old | ≥.85 105/255、≥.90 6/255 | 来自 P2R-11 报告，**未核**（本次未重算），只能作独立背景声明 |

- 以上 counts 是 P2R-13 报告/JSON 必须复述的依赖；当前 `p2r13_proposal.md:12,24` 只写了 `24/48/43/13/19` 和「同 P2R-11/12」，其余未列。

### 1.3 P2R-12 触发数字静态复核（已核；不加载模型，仅对 frozen raw + gold 做集合/公式复算）

- 24 pids；`EN_RRF_B100` / `ZH_RRF_B100` 均长度 **100**、无重复、id∈[0,1240]、`top5⊂top100`；EN≠ZH 24/24。
- 对 raw 内 `dense_en_top100`/`dense_zh_top100` + 共享 `bm25_top100` 按 RRF k=60、tie `(-score, chunk_id)` 静态重算：`EN_RRF_B100`、`ZH_RRF_B100`、`EN_RRF_B50`、`ZH_RRF_B50` 均 **0/24 mismatch**。
- 静态复算 base 两臂（与 `p2r12_retrieval_results.json.arm_summaries` 全部逐项相等）：

| arm | all@5 | all@10 | any@5 | any@10 | unit recall micro@5 | doc_rep@5 | doc_rep@10 | candidate_all@100 | doc_coverage@100 | top5_unique_docs | repeat_slot_rate | gold_acceptable_slots | non_gold_doc_slots | first_rank None top50 / top100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `EN_RRF_B100`（P2R-13 base） | **6** | **16** | 20 | 24 | 54.17% | 18 | 23 | **24** | **24** | 2.2500 | 0.5500 | 1.0833 | 0.5417 | **1 / 0** |
| `ZH_RRF_B100`（若保留 ZH 臂的 base） | **5** | **15** | 22 | 24 | 56.25% | 18 | 22 | **24** | **24** | 2.3333 | 0.5333 | 1.1250 | 0.6667 | **2 / 0** |

- 静态 base 命中集合：EN = {HQ03, HQ13, HQ17, HQ21, HQ25, HQ27}（6）；ZH = {HQ03, HQ06, HQ17, HQ21, HQ27}（5）。
- F1 `EN_RRF_B100 − ZH_RRF_B100` on all@5：**a=4, b=2, c=1, d=17, tie=21, Δ_sum=+1, Δ_pp=+4.17pp**；b=HQ13/HQ25，c=HQ06。与 `p2r12_retrieval_results.json` 的 F1 all5 一致。
- **更正**：`p2r12_report.md:43` 表格 F1 写成「`+1/24 (+8.33pp)`」，与 JSON 的 `delta_pp=4.17` 冲突；正确是 **+1/24 = +4.17pp**（8.33pp=2/24）。P2R-13 引用 P2R-12 时必须用 4.17，不要复制 8.33。
- Base EN 48 个 unit 的 first-rank 分布（静态）：≤5 **26**、≤10 **40**、≤50 **47**、≤100 **48**、None **0**、max **62**；ZH：≤5 27、≤10 39、≤50 46、≤100 48、None 0、max 69。即 base EN 有 22 个 unit 的首次可接受 chunk 位于 rank 6–100；这是「可重排空间」的描述性基准，**不是** rerank 会提升的保证。
- 候选 miss 澄清：EN/ZH RRF_B100 candidate_all@100 均 24/24；`EN_dense_B50` miss = {HQ01, HQ26}；`ZH_dense_B50` miss = {HQ01,HQ10,HQ14,HQ19,HQ22,HQ26}；`BM25_only_B100` miss = {HQ04}；`EN_RRF_B50` miss = {HQ01,HQ04}；`ZH_RRF_B50` miss = {HQ01}。因此 proposal:4 的「排序/选择是主要 gap（HQ26 之外）」应改为假设性表述，并说明 BM25-only 7/24（candidate miss HQ04）高于 EN_RRF 6/24；不能写成已证机制。

### 1.4 本地 reranker 资产（静态只读；未加载模型/tokenizer）

- `models/bge-reranker-base` 存在（`models` 是指向 `/d/C-Moved/rag_experiment_20261223/models/` 的 symlink；运行时应记录 realpath）。
- 文件与本次实测哈希：

| 文件 | bytes | sha256 |
|---|---:|---|
| `model.safetensors` | 1,112,206,140 | `ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd` |
| `config.json` | 799 | `289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708` |
| `tokenizer.json` | 17,098,107 | `9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e` |
| `tokenizer_config.json` | 443 | `a1d6bc8734a6f635dc158508bef000f8e2e5a759c7d92f984b2c86e5ff53425b` |
| `special_tokens_map.json` | 279 | `d5469a60db23249c7f8945013d78df30b44b6bf686c6bb4740f4223f77b1b535` |
| `README.md` | 34,111 | `b4223c8c1e95538f8c79168afc501f8b2da06c63221f013b79b28af78b59366d` |

- revision `2cfc18c9415c912f9d8155881c133215df768a70`：在 `models/bge-reranker-base/.cache/huggingface/download/{config.json,model.safetensors,README.md}.metadata` 中出现，与 proposal:6 一致（**已核**）。
- `config.json`：`architectures=XLMRobertaForSequenceClassification`、`model_type=xlm-roberta`、`max_position_embeddings=514`、`torch_dtype=float32`；`tokenizer_config.json`：`tokenizer_class=XLMRobertaTokenizer`、`model_max_length=512`、`bos/cls=<s>`、`eos/sep=</s>`、`pad=<pad>`。`len(q)+len(body)+4` 与 XLMRoberta pair 模板 `<s> A </s> </s> B </s>` 的 4 个 special tokens 在数量上吻合，但**必须用 tokenizer 实际 tokenize(`truncation=False, add_special_tokens=True`) 复核**（见 §5 C06）。
- P2R-5 E 代码核对（`eval_p2r5_crosslingual.py:100-107`）：`CrossEncoder(str(OUT/'models'/'bge-reranker-base'), device=DEV)`；pairs = `(r['query_en'], chunks[c]['text'])`（**body text，不含 heading**）；`ce.predict(pairs, batch_size=32, max_length=512)`；`sorted(zip(cands,scores), key=lambda x:(-float(x[1]), x[0]))`（tie `(-score, chunk_id)`）。与 proposal:10-11 描述一致。但 P2R-5 E 用旧 DB（330 docs/1524 chunks）、旧 `p2r5_queries_en.json`、D top50；P2R-13 用新 DB（1241 chunks）、`p2r11_queries_en.json`、top100；只能称「配置相近、非同一实验」（proposal:6 正确）。P2R-5 E `all@5` 3/24 vs D 4/24（`p2r5_report.md:36` 记为 mixed，不能称 rerank 提升/伤害），背景只能作假设生成。
- **未核**：`p2r13_proposal.md:6` 的「按 body text 估算 ext pair max 219 tokens <512（预计 0 截断）」；本次未加载 reranker tokenizer，不能确认 219 是 reranker tokenizer 还是其他 tokenizer 的数值，也不能把估算当结果；运行前必须实测（§5 C06）。「离线 CUDA smoke 可行」（Worker18 声明）本次亦未复跑，标未核。

---

## 2. Same-bank 第 3 次探索、family、多重性与 researcher df（审计点 1）

### 2.1 必须写死的机器可读标签（与提案对照）

建议写入 prereg 顶层、结果 JSON `meta`、报告页眉/每张主表：

| 字段 | 建议值/要求 | proposal 现状 |
|---|---|---|
| `design_label` | `"same_bank_exploratory_followup"` | proposal:12 有（正文）；proposal:25 有；**未进 JSON/报告头** |
| `design_origin` | `post_hoc_after_p2r12_and_p2r11_results`（建议加 `_and_old_pilot` 或单列 `old_pilot_seen_before_design=true`；三处字符串必须完全一致） | proposal:12 有 |
| `researcher_df` | `"unaccounted_post_hoc_design_selection"` | proposal:12 有 |
| `p2r11_baseline_reused` | **`true`**（同一 bank/gold/queries_en 的谱系） | **缺** |
| `p2r12_baseline_reused` | **`true`**（`EN_RRF_B100` top100 候选池与 base arm 直接复用 `p2r12_retrieval_raw.json`） | **缺** |
| `new_data` / `new_queries` / `new_gold` | `false` / `false` / `false` | **缺** |
| `same_bank_exploration_index` | **`3`**（P2R-11 → P2R-12 → P2R-13） | **缺** |
| `prior_same_bank_families` | `["F0_P2R11_same_bank","F0_P2R12_same_bank"]` | **缺** |
| `blind_to_trigger_evidence` | **`false`**（P2R-12 结果与 P2R-11 结果均已见；base arm 6/24 已见） | **缺** |
| `confirmatory_supported` | **`0`** | proposal:12,29 有 |
| `inference_status` | `"exploratory_only"` | proposal:12 有 |
| `mcnemar_p` | `null` | proposal:12 有 |
| `mcnemar_reason` | `"not_computed_by_design"` | **缺** |
| `tags`（每 contrast） | `["same_bank_exploratory_followup","exploratory_only","descriptive_unclustered"]` | **缺** |
| `primary_family` / `primary_contrast` | 唯一 `F1_P2R13_primary` | 有文字「唯一 primary」；无 registry/role 字段 |
| `selection_policy` | `"all_preregistered_contrasts_reported_no_best_selection"`；`best_arm_selected=null`；`post_hoc_added_arms=false` | 仅 proposal:25 文字「不择优」 |
| `author_dependence` | `"DeepSeek = bank author + translator; Hy4.1 = bank clean gate + translation auditor; cross-family guardrail, not third independent family, not human gold; author_batch_dependence_unidentifiable"` | **缺** |
| `human_blind` / `human_certified` | `false` / `false` | **缺** |
| `bank` / `bank_sha256` | `p2r10_bank.json` / `310ee0b0…e64dc87` | 有 sha 片段；补全 |
| `gold_sha256` / `queries_en_sha256` / `p2r12_raw_sha256` | `8d888976…` / `899fee5b…` / `7919b0d2…` | proposal:15 有片段 |
| `protected_sha_before` / `protected_sha_after` | 完整列表+sha（见 §5 C01/C15） | proposal:15/28 只写「protected 被改」 |

**关键披露**：P2R-13 的 reference arm `EN_RRF_B100` 的 6/24 与全部 top5/top10 结果是 P2R-12 已报告、已可见的；P2R-13 只有 rerank arm 的新顺序是新的。故本轮不是相对 P2R-12 base 的盲预注册，`researcher_df` 未受控；不能写「预注册验证了 rerank」。

### 2.2 必须的 family / contrast registry（全部报告、不择优、无 p）

当前 proposal 只有文字 primary/secondary，**没有** family ID、role、池标签、并列 family 表。建议 prereg 固定：

| family ID | contrast（sign = arm − ref） | role | endpoint / 池 | 备注 |
|---|---|---|---|---|
| `F0_P2R11_same_bank` | P2R-11 全部已报告 contrast（只读复述） | `old_family_parallel` | 见 `p2r11_retrieval_results.json` | 不进 P2R-13 推断；不覆盖 |
| `F0_P2R12_same_bank` | P2R-12 全部已报告 contrast（只读复述） | `old_family_parallel` | 见 `p2r12_retrieval_results.json` | P2R-12 的 `EN_RRF_B100` 即本轮 base；不验证 |
| `F1_P2R13_primary` | `EN_RRF_rerank_B100 − EN_RRF_B100` | **`primary`（唯一）** | `all_required_units@5;rerankB=100` vs `all_required_units@5;B=100` | n=24 paired；same-bank exploratory |
| `F2_P2R13_ZH_rerank`（**建议删**；若保住） | `ZH_RRF_rerank_B100 − ZH_RRF_B100` | `secondary_descriptive`（独立 family） | `all_required_units@5;rerankB=100` vs `;B=100` | 同 reranker、同英文 `query_en`；非语言对比/非控制；全报不选 best |
| `S_P2R13_sensitivity` | shared/near-dup/nearest-old 分层与排除、逐 topic、LODO 等 | `posthoc_exploratory_sensitivity` | 见 §4.7 | 不得替代 F1 |
| `B0_P2R13_base_EN_RRF_B100` | 单臂 `EN_RRF_B100`（复用 P2R-12） | `descriptive_baseline`（非 contrast） | `;B=100` 的 all@5/all@10/… | 只作 base 复现与描述；不进对比推断 |

规则：
- 全部预注册 contrast 与 endpoint 全报，包括全 tie、反向、零 discordant、空式；不得只报有利、不得事后加 arm、不得把 secondary 提拔为 primary、不得选 best arm/metric/depth/threshold。
- 无 p、无 Holm/BH、无推断性检验；所有 contrast `mcnemar_p=null` + `mcnemar_reason="not_computed_by_design"`；若未来加描述性 exact p，也必须 `descriptive_unclustered` 且不用于决策（建议保持 null）。
- 每个 contrast 必须有 `role`、`family`、`metric_id`（含 `definition_version`、`k`、`B`/`rerankB=100`）、`tags`。
- `F0_P2R11/F0_P2R12` 与 `F1_P2R13` 在报告中**并列**（同节相邻表/附录），三个问题不同；不能写「一致证据」「P2R-13 验证了 P2R-12 的 gap 判断」「P2R-12 复现了 P2R-11」；不合并/不池化三家族检验。P2R-11 的 `D_B100` = P2R-12 的 `ZH_RRF_B100`；P2R-12 的 `EN_RRF_B100` = P2R-13 的 base；三条结果共享 bank/gold/queries，必须写明谱系重叠。

### 2.3 「不能说」清单与提案漏洞（审计点 1）

- `p2r13_proposal.md:29` 的「reranker 有效/提升/更优（若无描述性支持或 truncation>0）」**留下条件后门**：即使 truncation=0 且有描述性差异，advisor 仍禁「reranker 有效/提升/优于/显著/证明/泛化/确认」。应删除括号，改为无条件禁用；只可说「该 bank、该固定 top100 池、该配置下 all@5 的探索性点估计/描述性变化」。
- 提案:29 缺：`显著`、`证明`、`优于`（只有「更优」）、`趋势/边际/接近显著`、`非劣/等效/无差异/不显著`、`机制成立`、`SOTA`、`faithfulness`、`citation`、`人类 gold/独立人工审计`、`把 ZH secondary 当语言对比/控制`、`截断>0 仍解释`、`与 BM25-only/旧臂比优劣`、`P2R-5 E 与本轮一致/可比`、`把 candidate_all@100 恒等当 rerank 增益`（虽有近似句）、`把 null p 当 p=1`、`把全 tie 当无差异`。
- 触发证据措辞：`p2r13_proposal.md:4` 的「说明 candidate 覆盖高而 top5 覆盖低，排序/选择是主要 gap」是**假设生成**，不是已证机制；BM25-only 7/24 > EN_RRF 6/24 且其 candidate miss 是 HQ04，`EN_dense_B50` candidate miss 是 HQ01/HQ26。必须改写为「触发假设」并保留反例；`（HQ26 之外）` 删除或改成准确句（如「EN_RRF_B100 candidate_all@100=24/24，故 top5 是其主要瓶颈候选；但其他臂的 candidate miss 各不相同，且 BM25-only 的 all@5 更高，排序机制未被证明」）。
- 角色：`p2r13_proposal.md:17` 写「Reranker 非 LLM 审计者，仅本地模型」方向对；但缺 P2R-12 的 `author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`、DeepSeek/Hy4.1 角色、`cross-family guardrail` 非第三独立/非 human。P2R-13 沿用同 bank/gold/queries，必须继承这些披露；本地 reranker 是 HuggingFace 第三方模型，不是 human audit，也不是 LLM judge。

---

## 3. Primary 与可解释边界（审计点 2）

### 3.1 设计、可说的 claim 与边界

**唯一 primary（建议写死）**：`all_required_units@5;rerankB=100`（arm=`EN_RRF_rerank_B100`）− `all_required_units@5;B=100`（ref=`EN_RRF_B100`），n=24 paired；候选池 = `p2r12_retrieval_raw.json.per_query[pid].EN_RRF_B100` 的 100 个 id（逐 query 原顺序作为输入）；rerank 输出必须是同一集合的 permutation；`candidate_all@100` 恒等（24/24）。固定：`models/bge-reranker-base`（revision `2cfc18c9…`，完整文件 hash 见 §1.4）、CUDA、float32、离线、`max_length=512`、`batch_size=32`、输入 `(query_en, chunk.text body)`、tie `(-score, chunk_id)`、不归一化/不混合/不调阈值/不换模型/不改候选深度/不做 answer generation。

**可说的 claim 模板**：
> 「在 P2R-10 frozen bank（n=24 queries；48 units 嵌套；43 docs；13 topics；19 components）上，固定 P2R-12 `EN_RRF_B100` 的 top100 候选池（raw sha `7919b0d2…`），仅用本地 `bge-reranker-base`（revision `2cfc18c9…`；英文 `query_en` + chunk body text；max_length=512；batch32；tie `(-score, chunk_id)`）重排该 top100 内部顺序，`all_required_units@5;rerankB=100` 从 6/24 变为 X/24（Δ=…；b/c/tie=…；descriptive）。这是同一 bank 第 3 次 exploratory follow-up（P2R-11→P2R-12→P2R-13），不是独立验证/确认性/可泛化结论。」
（注：X 为 P2R-13 运行后数值；当前未知，必须运行后填；本审计不预测。）

**边界**：
- 只能解释为：**在该 bank、该固定 top100 候选池、该 reranker/revision、该英文 `query_en`、该 body text、该 max_length/batch/tie 配置下，top5 覆盖的探索性配对描述**。
- 不能称「reranker 有效/提升/优于/显著/证明/泛化/独立验证/确认性/纯语言因果」；不能证明「排序/选择是瓶颈」；不能外推到其他 reranker/模型/top-k/候选深度/其他 bank/其他翻译/真实用户/生产/SOTA；不能把 `all@5` 当 answer accuracy/faithfulness/完整 RAG 有效；不能把 48 units 当独立 n；不能把 `candidate_all@100` 恒等当增益；不能把 ZH secondary 当语言对比/控制；不能与 P2R-5 E 合并或作优劣结论；不能选 best。
- 本轮 reference arm 的 6/24 已在 P2R-12 可见；只有 rerank arm 新；`blind_to_trigger_evidence=false`。

### 3.2 「同一 top100 候选池仅顺序变」的严格推论与指标分类

置换下按构造恒等（**只能作 permutation 护栏，不得当结果**）：
- `candidate_all@100`（base EN 24/24；rerank 必 24/24；ZH 若保留也 24/24）；
- `candidate_unit_recall_micro/macro@100`（必 100%）、`candidate_any_unit@100`（必 24/24）；
- `doc_coverage@100`（必 24/24）、`candidate_len`（100）、候选集合本身、`top5⊂top100`。

可随顺序改变（order-sensitive）：
- 任何 `@k`（k≤100）的 top-k 指标：`all_required_units@5`（primary）、`all_required_units@10`、`any_unit@5`（及 @10）、`unit_recall_micro/macro@5`（及 @10）、`doc_represented@5`（及 @10）；
- `unit_first_rank@top50` 与 `@top100`（top100 集合不变但名次可变；`@50` 是 reranked top100 的前 50，**不是** B=50 独立池）；
- `top5_unique_docs`、`repeat_slot_rate`（=1−unique/5）、`gold_acceptable_slots`、`non_gold_doc_slots`；
- 新增描述：top5 churn、rank changes、mediators（见 §3.3）。

提案:9 写「只可能改变 top5/top10/top50 排序指标」应改为「任何 k≤100 前缀指标及 top100 内名次（含 `unit_first_rank@top100`）可改；candidate@100 类不变」。

### 3.3 Secondary 描述项（必须列出；当前提案缺 churn/rank/mediators）

| 指标 | 定义/口径 | base EN 值（已知，静态） | 类型 |
|---|---|---:|---|
| `all_required_units@10;rerankB=100` | `∀u cov_u@10`；2×2 | 16/24 | 二值 |
| `unit_recall_micro/macro@5` | micro=Σcov/48；macro=mean_q(Σcov/m_q)；m=2 两者相等 | 54.17% | 连续 |
| `any_unit@5` | ∃u 被 top5 覆盖 | 20/24 | 二值 |
| `doc_represented@5` | 两个 gold docs 都在 top5 的 doc 集合出现；必要非充分 | 18/24 | 二值 |
| `unit_first_rank@top50` | 每 unit 可接受 chunk 首次出现的 1-based 名次（top50 内）；None 报数 | None=1（48 units） | 分布/计数 |
| `unit_first_rank@top100` | 同上但 top100 内；与 top50 **分列**，不得混写 | None=0（48 units） | 分布/计数 |
| `top5_unique_docs` | top5 中 distinct doc 数均值 | 2.2500 | 连续 |
| `repeat_slot_rate` | `1−unique_docs/5` 均值（等价 doc_redundancy@5） | 0.5500 | 连续 |
| `gold_acceptable_slots` | top5 中属于任一 unit acceptable 集合的 chunk 数均值 | 1.0833 | 连续 |
| `non_gold_doc_slots` | top5 中 doc 不属于 query gold docs 的槽数均值 | 0.5417 | 连续 |
| `top5_set_churn` | `1 − |T5_base ∩ T5_rerank|/5`，逐 query 与均值 | 待运行 | 连续 |
| `top5_order_churn` | `#{i=1..5: base[i] ≠ rerank[i]}`；可加 Kendall τ/Spearman（top5/top10/top50/top100） | 待运行 | 连续 |
| rank changes | 每 chunk `Δrank=rank_base−rank_rerank`（c∈top100）；每 unit `Δr_u`；进入/离开 top5/10/50 的 chunk/unit 数；首次名次分布 | 待运行 | 描述 |
| mediators（仅描述，不做因果中介检验） | 对每个 discordant query：哪一 unit 的 acceptable chunk 跨过 top5 边界；base/rerank first rank；rank5 vs rank6 分数/并列；top5 acceptable/non-gold 槽位；是否 shared/near-dup；按 unit A/B/both 归因计数 | 待运行 | 描述 |
| score 诊断 | score min/med/max、并列数、activation、saturation 数（若 sigmoid 计 score==1.0/0.0）、NaN/Inf（必 0）、truncation per-query | 待运行 | 护栏 |
| 不变量 | `candidate_all@100`、`candidate_unit_recall`、`doc_coverage@100` | 24/24、100%、24/24 | 护栏（必 0 变化） |
| `all@10` 的二值 2×2；连续指标只报配对均值差/逐 query 差；不得对连续指标硬套 2×2/McNemar | | | |

- 若保留 ZH secondary，上表同样对 ZH base 汇报（base ZH：all@5 5、all@10 15、any@5 22、doc_rep@5 18、unit recall 56.25%、top5_unique_docs 2.3333、repeat 0.5333、gold slots 1.125、non-gold 0.6667、first_rank None 2/0）；并明确 reranker 输入是**英文 `query_en`**，ZH 臂不是「中文重排」也不是语言控制；两个 contrast 全报、不选 best。

### 3.4 Reranker 实现陷阱（必须冻结，提案未写全）

1. **activation**：P2R-5 E 使用 `CrossEncoder` 默认（需在 prereg 写死是 sigmoid 还是 identity/raw logit；sentence-transformers 版本行为与 `num_labels=1` 有关）。若用 sigmoid，float32 下高分可能饱和为 `1.0`，产生伪并列，随后 `(-score, chunk_id)` 会按 chunk_id 重排而与 raw logit 顺序不同；必须记录 activation、分数范围、并列数、饱和数（`score==1.0`/`0.0`）。建议冻结为 raw logit（或明确冻结默认并报告）。
2. **不四舍五入分数**：排序键严格 `(-float(score), int(chunk_id))`；先断言 `isfinite`；不要先 round/量化。
3. **batch/dtype/device**：`batch_size=32` 冻结；CUDA、float32、无 autocast；OOM 即 Stop，不得静默降 batch/换精度/换 device 续跑；记录 torch/transformers/sentence-transformers/CUDA 版本、seed、deterministic 设置。
4. **pair 构造**：`(query_en, chunk.text)`，body text 不含 heading；chunk id 0-based = SQLite id−1；与 P2R-5 E 输入配方一致但 DB/query 不同；断言候选 id∈[0,1240] 且能查表。
5. **加载**：离线 env + local path；若 `CrossEncoder` 版本不接受 `local_files_only`，用离线环境变量 + 本地路径；加载失败/版本不符/权重 hash 不符 → Stop，不联网回退、不换模型。
6. **确定性**：同 batch 重复与输入换序重复都要做（§5 C05/C08）；记录 max|Δ| 与 top5 稳定性；若 GPU 浮点导致微小差异，不得四舍五入掩盖。
7. **permutation**：输出长度 100、唯一、集合等于输入、top5⊂原 top100、无新增/丢失/重复；输入顺序置换后输出顺序应不变（同级分数用 chunk_id tie）；常数分数负控必须按 chunk_id 升序。
8. **截断**：对全部实际打分 pairs 用同一 tokenizer 模板、`truncation=False` 量长度；>512 即 Stop；合成 >512 长文本必须 >0；不得只在截断后长度上量。

---

## 4. 统计必报口径与公式（审计点 3）

### 4.1 依赖与样本（每个 contrast 报告头/JSON meta 必报）

`n=24` queries（paired）；`48` units（m=2 nested；**不是 n=48**）；`43` unique docs / 48 doc slots；5 reused docs（max reuse=2；38 single）；endpoint A unique 22 / B unique 24 / overlap 3；13 topics（4,4,3,2,2,2,1×7）；19 doc-connected components；44 distinct acceptable chunks；5 shared docs / 10 queries；4 shared chunk pairs / 8 queries；HQ10/HQ21 near-dup（doc `2507.05248`、chunk `664`、topic `12`、quote N-LCS=30、次高 14/13/12/11）；nearest-old（query 层 touch≥.85 18/6、both≥.85 10/14、touch≥.90 2/22、touch≥.80 24、both≥.80 22；bank docs 26/43≥.85、2/43≥.90）；`author_batch_dependence_unidentifiable`；`human_blind=false`；`human_certified=false`；`inference_status=exploratory_only`；`confirmatory_supported=0`；`researcher_df=unaccounted_post_hoc_design_selection`。
**当前提案只写 24/48/43/13/19 与「同 P2R-11/12」；以上必须补全。**

### 4.2 配对 2×2、b/c/tie、Δ、null p

对每个二值 endpoint（primary `all@5;rerankB=100`；secondary `all@10`、`any@5`、`doc_represented@5`、`candidate_all@100` 等）：
- `y_arm(q), y_ref(q) ∈ {0,1}`；`d_q = y_arm(q) − y_ref(q)`。
- `a=#(1,1)`，`b=#(1,0)`（arm hit/ref miss），`c=#(0,1)`（arm miss/ref hit），`d=#(0,0)`；`tie=a+d`。
- 断言 `a+b+c+d=24`、`b+c=#discordant`、`Δ_sum=b−c=Σd_q`、`Δ_pp=100*(b−c)/24`。
- 报 `per_query_delta`、`b_queries/c_queries`（含 `pid, A_doc, B_doc, topic`）、`b/c/tie/Δ`；`mcnemar_p=null`、`mcnemar_reason="not_computed_by_design"`；不报 p、不写显著/trend/等效。连续指标（unit recall、槽位均值、churn、rank delta）只报配对均值差/逐 query 差，不套 2×2。
- 空式：`b=c=0` 时不得写「无差异/等效/非劣」；须标 no discordant。

### 4.3 Query bootstrap（`unclustered_display`）

`B=5000`、`seed=20261241`（全 bootstrap 统一，运行前写死）；24 个 query 有放回抽 24 次：`Δ_h = (1/24) Σ_{i=1}^{24} d_{q_i}`；percentile 索引 `sorted[int(q*(B−1))]`，q∈{.025,.975}。报 `ci95_pp`、`mean_pp`、`frac_positive`、`all_zero`、`B`、`seed`、`tag="unclustered_display"`。若全部 `d_q=0`：`all_zero=true`、CI=[0,0]，这是**空式**，不是「无效应/等效」证据。

### 4.4 Doc two-way pigeonhole（post-hoc；随机分母）

- 固定支撑 `D=43` unique docs（预注册固定，不按 endpoint/结果改）。
- 每次 draw：`W_A` 与 `W_B` 各自做 43 次 iid 有放回抽样（等价 multinomial(43,1/43)）。
- 对 query q（endpoints `A_q`,`B_q`）：`w_q = W_A(A_q)·W_B(B_q)`；`Δ_h = (Σ_q w_q d_q)/(Σ_q w_q)`。
- 若 `Σ_q w_q = 0`：丢弃该 draw，`zero_weight_draws += 1`；**禁止固定除以 24 或 43**。
- `B=5000`、`seed=20261241`；报 `weighted_diff_pp`、`ci95_pp`、`frac_positive`（**不是后验概率**）、`zero_weight_draws`、留存 n、`denom_min_med_max`、`support="all 43 unique docs (A/B each 43 draws)"`、`tag="posthoc_exploratory_sensitivity"`。
- 参考：P2R-12 F1 all5 的 `denom_min_med_max=[5.0,24.0,56.0]`、`zero_weight_draws=0`；P2R-13 的 endpoints 与 P2R-12 相同，分母分布应同量级，必须报出。

### 4.5 Node single-weight 与 topic cluster（post-hoc）

- **node single-weight**：每个 physical doc 一个 `W(d)`（43 次 iid 有放回，A/B 共享）；`w_q=W(A_q)W(B_q)`；`Δ_h=Σw_q d_q/Σw_q`；`Σ=0` 丢弃并计数；字段同 §4.4（`support="single weight per 43 docs"`、`tag="posthoc_exploratory_sensitivity"`）。
- **topic cluster**：13 topics；每次有放回抽 13 个 topic 得 `W_t`；`Δ_h = [Σ_t W_t Σ_{q∈Q_t} d_q] / [Σ_t W_t |Q_t|]`；报 `weighted_diff_pp`、`ci95_pp`、`frac_positive`、`cluster_sizes`、`B`、`seed`、`tag`。7 个 singleton 使 bootstrap 不稳定，只描述、不作 topic 推断。

### 4.6 LODO（doc 43 / topic 13；范围不是 CI/p）

- **doc LODO**：对每个 `u∈43 docs`，`Q_{-u}={q: A_q≠u 且 B_q≠u}`；`Δ_{-u}=100*Σ_{q∈Q_{-u}}d_q/|Q_{-u}|`；`n_rem` 应为 **22**（5 个共享 doc）或 **23**（38 个单用 doc）；`n_docs=43`。
- **topic LODO**：对每个 `t∈13 topics`，`Q_{-t}={q: topic(q)≠t}`；`Δ_{-t}=...`；`n_rem ∈ {20,21,22,23}`；`n_topics=13`。
- 报 `min/max` 及 `(Δ_pp, n_rem, id)`；全量 43/13 条落盘（报告至少报计数+极值；JSON 保留完整数组）；**不能漏条目**。
- `sign_flip`：`Δ0>0` 时任一 `Δ_{-} <0`；`Δ0<0` 时任一 `>0`；`Δ0=0` 时任一 `≠0`；`hit_zero`：任一 `==0`。若 `b=c=0`，LODO 全 0、诊断空式，必须标「no discordant / LODO vacuous」。
- `LODO_range_pp` 是稳健性描述，不是 CI/p；不得写成确认性。

### 4.7 Discordant / effective clusters

- `b_queries/c_queries` 并集；`discordant_unique_docs` = A/B doc 并集大小；`discordant_doc_components` = 以 discordant query 为节点、共享 A/B doc 连边的连通分量数；`discordant_topic_components` = discordant query 涉及的不同 topic 数（与图分量分开报）。
- `effective_clusters = min(discordant_doc_components, discordant_topic_components)`；报实际值；`<10 → exploratory_only`；**即使 ≥10 也仍 exploratory_only**（same-bank/无 p/researcher df/仅 24 queries）。
- 另报 `discordant_shared_docs`、`discordant_queries_using_reused_doc`、`discordant_shared_chunk_queries`、`HQ10/HQ21` 是否 discordant（分开报）。
- 若 `b=c=0`：`effective_clusters=0`，空式。参考 P2R-12 F1：3 discordant queries（HQ13/HQ25 增，HQ06 减）、unique docs 6、doc components 3、topic components 3、effective 3、无 shared/near-dup。

### 4.8 必做敏感性清单（全部 post-hoc；不得替代 primary）

| 敏感性 | 子集/定义 | n | 状态（proposal） |
|---|---|---:|---|
| full | 全部 24 queries | 24 | 基准 |
| exclude shared-doc | 排除 10 条（HQ07,10,14,15,16,17,20,21,22,26） | **14** | 只写类别，缺 n |
| exclude shared-chunk | 排除 8 条（HQ07,10,14,15,17,21,22,26） | **16** | 只写类别，缺 n |
| leave-one-shared-doc-out | 5 个 doc 各删其 2 queries：2502.19982/2506.23611/2507.05248/2509.13211/2510.00705 | **22 each** | 缺 |
| leave-one-shared-chunk-pair-out | 4 对：HQ07-HQ15 / HQ10-HQ21 / HQ14-HQ22 / HQ17-HQ26 | **22 each** | 只写「4 对」 |
| drop HQ10 / HQ21 / both | 单删 / 同删 near-dup | **23 / 23 / 22** | 有类别，缺 n |
| nearest-old strata | touch≥.85: 18 vs not 6；both≥.85: 10 vs not 14；touch≥.90: 2 vs not 22 | 18/6、10/14、2/22 | 只写「分层」 |
| nearest-old excludes | exclude touch≥.85 → 6；exclude both≥.85 → 14；exclude touch≥.90 → 22；exclude both≥.80 → 2（剩 HQ07,HQ15）；exclude touch≥.80 → **0（空式/不可评估）** | 6/14/22/2/0 | 只写「排除」 |
| per-topic | 13 行：每 arm all@5/all@10 计数、contrast Δ、shared/near-dup flags；7 singleton 只单列，不作 topic 推断 | 24 | 有类别，缺规格 |
| sanity sensitivities（advisor Q3） | tie 规则、重复评分（同 batch/换序）、输入顺序置换、truncation=0、batch 固定 | — | 缺 |

- 每个敏感性都报 primary contrast 的 `arm_hits/ref_hits/b/c/tie/Δ_pp`；若保留 ZH secondary 也全报；全部 `posthoc_exploratory`；不做层间检验；不因某层更有利而替换 primary 或改阈值。
- `both_080` 有 22 条，`exclude_both080` 剩 2 条（HQ07/HQ15），命名易混；`exclude_touch080` 剩 0 条必须报 `not_evaluable`，不能当 0 效应。`stratum_touch090` 恰为 HQ24/HQ27。

### 4.9 提案与必报的差距（摘要）

- 有：2×2 字样、query bootstrap B/seed、two-way 公式、node/topic、LODO 43/13、discordant/effective、敏感性类别、`mcnemar_p=null`。
- 缺：全部依赖计数（§4.1）；随机分母的 `d_q`/W 抽样/zero_weight 丢弃规则与字段（§4.4-4.5）；LODO 的 `n_rem/sign_flip/hit_zero` 与「范围非 CI」；`effective=min(...)` 与「≥10 仍 exploratory」；全部 bootstrap 的 `B=5000/seed=20261241`（当前只挂在 query bootstrap）；percentile 公式；全部 `frac_positive/all_zero/denom` 字段；敏感性 n 表；`role/tags/family` 字段；报告头「n=24、无 p、描述性」。

### 4.10 空式/恒真风险（统计侧）

1. `candidate_all@100` / `candidate_unit_recall` / `doc_coverage@100` 恒等是置换的数学结果（base 24/24、100%、24/24），Δ=0；不得当「rerank 无效应/有效」或增益。
2. 若 rerank 输出与输入完全相同：所有指标 tie、`all_zero=true`、`effective_clusters=0`；这是 no-order-change 描述，不是「reranker 无效/等效」。
3. `mcnemar_p=null` 不是 p=1；`b=c=0` 或全 tie 不得写成「无差异/等效/非劣」；`frac_positive` 不是后验概率。
4. LODO 在 `b=c=0` 时全 0、无变号：空式，不得写「稳健」。
5. `exclude_touch080` 剩 0 条：不可评估，不是 0 效应。
6. `effective_clusters<10 → exploratory_only` 在无 discordant 时为 0，恒满足；且即使 ≥10 也仍 exploratory_only。
7. Bootstrap 在真实全零向量上任何 seed 都相同（恒真）：必须用合成非零向量做换 seed 测试，并如实标真实 `all_zero`。
8. Query bootstrap 是 `unclustered_display`；共享 doc/chunk/near-dup 存在，不能当独立 query CI 作推断；CI 跨 0 也不等于无效应。
9. 48 units（m=2）嵌套：micro=macro 是代数结果，不是 48 个独立样本；`unit_recall` 的 CI/差异不能按 48 算。
10. `unit_first_rank@top50`（base EN None=1）与 `@top100`（None=0）是不同量；不得混写或用 top100 名次冒充 top50。
11. `doc_represented@5` 是必要非充分（doc 出现≠acceptable chunk 出现）；不得当 unit 覆盖。
12. `all@5` 是 required-unit retrieval coverage，不是 answer accuracy/faithfulness/完整 RAG 有效；`multi-hop` 用语亦禁止（本数据是并列双源）。
13. `candidate_all@100=24/24` 只说明候选覆盖，不等于 rerank 一定能提升 all@5（headroom 是描述，不是保证）。
14. P2R-12 报告 F1 `+8.33pp` 笔误不得继承；正确 +4.17pp。
15. P2R-5 E（all@5 3/24 vs D 4/24，mixed）是旧配置背景，不是 rerank 有效证据；不得与本轮直接比较。

---

## 5. 可执行 sanity / 负控清单（审计点 4）

> 每条都应有「已知坏样本必须变红」的负控；任一 fail 按预注册 Stop；不要只打印「通过」，要落盘 JSON 检查结果与输入 hash。

| ID | 检查/断言 | 通过条件 | 负控（必须失败/红） | 恒真/空式风险 |
|---|---|---|---|---|
| **C01** 资产/结构/protected | 运行前后 sha 不变：`p2r10_bank.json`、`p2r11_gold_units.json`、`p2r11_queries_en.json`、`p2r11_audit_results.json`、`p2r11_retrieval_raw.json`、`p2r11_retrieval_results.json`、`p2r11_manifest.json`、`p2r12_retrieval_raw.json`、`p2r12_retrieval_results.json`、`p2r12_selfcheck.json`、`p2r12_manifest.json`、`p2r12_prereg.md`、`p2r12_report.md`、`p2r5_retrieval_results.json`、`rag_p2_arxiv_ext_bge_b.db`、`rag_p2_arxiv_bge.db`、`definitions_v3.py`、`definitions_spec.md`、`metric_registry.md`；结构 24/48/43/13/19/5/4/44；gold 48/48、each len1、1-based negative 0/48、A_doc≠B_doc 24/24；输出仅 `p2r13_*` | 逐项 sha 与上表一致；结构计数复算一致 | 改 1 byte / 少 1 unit / 改 sha / 试图写 `p2r12_*` → 红 | 只信文件名不 hash、只看 len 不查集合 → 恒绿 |
| **C02** 候选池与 P2R-12 raw 一致 | raw sha=`7919b0d2…`；24 pids；`EN_RRF_B100`/`ZH_RRF_B100` 各 100 unique、id∈[0,1240]、top5⊂top100、EN≠ZH 24/24；用 raw `dense_*_top100`+`bm25_top100` 静态 RRF 重算 0/24 mismatch；从 raw+gold 复算 base arm 命中（EN 6/24、ZH 5/24）等于 `p2r12_retrieval_results.json` | 以上全成立；记录 raw sha、manifest sha、base 指标 | 把池中两 id 交换/删 id/重复 id/改一条 raw 列表/改 gold → 必须 mismatch；**若只是把 raw 读进 `candidate_pool` 再与 raw 比 → 恒真，不算通过** | 自比恒真；必须加 raw sha + RRF 重算 + base 指标复现；不得称「独立重跑检索」 |
| **C03** base arm 复现 | 静态复算 `EN_RRF_B100`：all@5=6、all@10=16、any@5=20、any@10=24、recall@5=54.17%、doc_rep@5=18、doc_rep@10=23、candidate_all@100=24、doc_coverage@100=24、unit_rank None 1/0、top5_unique_docs 2.25、repeat 0.55、gold_slots 1.0833、non_gold 0.5417；逐 query base hit={HQ03,13,17,21,25,27} | 与 `p2r12_retrieval_results.json.arm_summaries.EN_RRF_B100` 逐项一致 | 改 top5 一位/换两个 id → 断言红；把 base 换成 ZH 列表 → 红 | 不要从 P2R-12 meta 抄数而不重算；注意 base 结果已可见（非盲） |
| **C04** rerank permutation 与输入置换不变性 | 每 query 输出长度 100、unique、set==输入 set、top5⊂输入 top100、id 可追溯；输入顺序按固定 seed 置换后重新打分，排序输出应相同（分数差 ≤ 记录容差；tie 用 chunk_id）；记录每 query 是否 identity、并列数 | 24/24 permutation；置换后 top5/顺序不变 | 删 id/重复/加入不在池中的 id/改候选池 → 红；用「只看 Score 稳定排序」实现 → 输入置换/常数分数负控红 | 输出与输入相同是合法结果，不是恒真；permutation 检查不能只看长度 |
| **C05** 重复评分（同 batch + 换序） | **全流程重复**（至少全部 24×100 pairs；非只 top10）：① 同 batch 同序重复一次；② 候选/批次换序重复一次；报 NaN/Inf（必 0）、max|Δscore|、top5 集合/顺序稳定性、rank 变化数、分数范围/并列数、activation/饱和数 | NaN/Inf=0；同序 max|Δ| 记录（宜 0）；换序 top5 不变且 max|Δ| 在记录容差内；若 top5 变→Stop/调查 | 注入 NaN/Inf → 必 Stop；只重复前 10 对不能证明全量；换序若改变 top5 必须红/停 | 只重复单条/top10 → 漏掉长 pair/batch 效应；四舍五入/忽略 NaN 会假绿 |
| **C06** 截断测量（含 special tokens；>0 Stop） | 用 reranker tokenizer 对**实际打分 pairs** `(query_en, body text)`，`truncation=False, add_special_tokens=True`，按模板量 `len(input_ids)`（XLMRoberta pair 预期 `len(q)+len(body)+4`，必须验证）；报 n_pairs（EN 2400；若保留 ZH 另 2400=4800）、max/med/p95、n>512、unique chunks>512、逐 query 最大；断言 tokenizer `model_max_length=512`、config `max_position_embeddings=514`；记录 template version；body only；0-based DB 查表 | `n>512=0`；max≤512；合成 >512 负控必 >0；`len(q)+len(body)+4` 与 tokenizer 实测逐 pair 相等 | 合成 600-token body 若仍报 0 → 测量 Bug 必须红；若在已截断后量/默认 cap → 恒 0；body 用错（含 heading/错 id）→ 红 | 只用 `len(q)+len(body)+4` 不验证 tokenizer、或忽略 special tokens → 可能漏；>512 必须 Stop 不继续打分 |
| **C07** 模型/离线/环境/hash | 记录 revision `2cfc18c9…`、model/config/tokenizer/tokenizer_config/special_tokens_map 的 sha（§1.4）；`HF_HUB_OFFLINE=1`、`TRANSFORMERS_OFFLINE=1`、local path、`local_files_only`（若 API 支持）；CUDA、float32、无 autocast、device 单卡；torch/transformers/sentence-transformers/CUDA 版本；seed/确定性设置；realpath | 全部断言成立；hash 与 prereg 一致；加载失败/OOM/版本不符 → Stop | 改错路径/hash、关闭 offline、换 dtype/batch/device、注入非有限分数 → 必红/Stop | 只设 env 不校验 hash → 可加载错权重；OOM 后静默降 batch → 违反 freeze |
| **C08** tie/常数分数负控 | 用常数分数（全 0/全等）+ 打乱输入候选调用排序逻辑：输出必须严格按 `chunk_id` 升序；再测正式评分中 `(-score, chunk_id)` 的并列数；activation 固定 | 常数分数输出 == sorted(cands)；并列数记录；无 NaN | 若实现是 `sorted(zip(cands,scores), key=-score)`（稳定排序依赖输入序）→ 打乱后顺序变 → 必红；若 activation 饱和产生伪并列 → 记录/调查 | 不测常数分数 → tie 规则只在正例上「看起来对」；四舍五入分数会造伪 tie |
| **C09** bootstrap seed 同/异/跨进程 | query/two-way/node/topic 四类均 `B=5000, seed=20261241`；同 seed 两个独立进程逐位一致；换 seed 在合成非零向量上数值变化；真实数据报 `all_zero`；percentile=`int(q*(B−1))`；固定排序 `all_docs`/`topics` | 同 seed 相同；换 seed 合成向量变化；真实 all_zero 正确标记 | 全 0 向量上换 seed 不变 → 必须标空式，不得当「通过」；不同 doc 顺序导致跨进程不同 → 必须排序；只测一个 bootstrap → 漏 | 真实全零时 seed 恒等是恒真；必须合成非零 + 标 all_zero |
| **C10** 随机分母/zero_weight | two-way：W_A/W_B 各 43 次；分母 `Σw_q` 随机；`zero_weight_draws`、`denom_min_med_max` 必报；node/topic 同；合成稀疏用例使 den=0 被丢弃并计数；断言无固定 /24 或 /43 | 四类公式与字段齐全；稀疏用例 den=0 计数>0；固定 /24 的对照实现结果不同 | 把公式改成固定 /24 → 与真实随机分母结果不同（sentinel 必须红）；构造 den=0 → 不除零且计数；只报 CI 不报分母 → 漏 | 不报 denom → 可能把固定除法的错实现当对；`frac_positive` 不是后验概率 |
| **C11** LODO 完整 | doc entries=43（n_rem 22×5、23×38）；topic entries=13（n_rem 20..23）；min/max 含 `(Δ,n_rem,id)`；sign_flip/hit_zero 规则；JSON 保留完整 43/13 条数组（报告可展示计数+极值） | 计数/分布精确；sign_flip 规则经合成用例验证 | 删 1 个 doc entry/改 n_rem → 红；合成 Δ0>0 且一个 LODO<0 → sign_flip=true；b=c=0 → 标 vacuous | 只报 min/max 不核对 43/13 数 → 可能漏；全 0 时「无变号」是空式 |
| **C12** discordant/effective clusters | 报 b/c queries（pid,A_doc,B_doc,topic）、unique docs、doc components（union-find）、discordant topics、shared/near-dup 标志、`effective=min(doc_comp,topic_comp)`；`<10` 标 exploratory_only；≥10 也 exploratory_only | 图算法用已知小图负控（2 个分量）；实际值报出 | 构造两张不相连图 → 分量数应 2；构造共享 doc 连边 → 应合并；b=c=0 → effective=0 空式 | 把 topic 数当图分量 → 口径错；`<10` 恒满足不证明任何事 |
| **C13** 报告标签/禁词扫描（注入坏样本必红） | 扫描**最终完整报告 + 结果 JSON**：必需标签（`same_bank_exploratory_followup`、`exploratory_only`、`confirmatory_supported=0`、`mcnemar_p=null`、`mcnemar_reason`、`design_origin`、`researcher_df`、`p2r11_baseline_reused`、`p2r12_baseline_reused`、`same_bank_exploration_index=3`、`family`/`role`、`selection_policy`）；禁词/禁式（§7）不得肯定性使用；上下文感知（「不能说」章允许引用禁词） | 必填齐；无肯定性禁词；扫描返回非零在坏样本上 | 向临时副本注入 `reranker 有效`/`显著提升`/`p=0.01`/`独立验证成功` → 必红；删 `confirmatory_supported=0` → 必红；空文件/截断文件 → 必红；只扫模板/摘要 → 漏 | 扫描器恒返回 0、或只扫摘要/只扫正文不扫 JSON → 假绿；必须双向（坏样本/缺标签都红） |
| **C14** registry/指标标签/池标签 | JSON keys 与 family registry 一一对应；唯一 primary；全部预注册 contrast/endpoint/敏感性全报；每 contrast 带 `role`/`family`/`tags`；每 metric 带 `definition_version=rag-def-v3-20261224`、`stats_version=rag-stats-v3.1-20261224`、name、k、B/pool（`;B=100`、`;rerankB=100`）；`unit_first_rank` 分 `@top50`/`@top100`；48 units 非独立；micro=macro 说明；无 best 字段 | 全部齐全；无未预注册臂 | 删任一 contrast/加事后 arm/把 secondary 标 primary/把 rerankB=100 写成 B=50/缺 definition_version → 红 | 只报有结果的臂、把 top50 数标 top100、把 dense 池标 B=100 → 混池 |
| **C15** 输出隔离/manifest/日志 | 只写 `p2r13_*`（新目录/命名空间）；原子写；不覆盖任何旧文件；manifest 记录所有输入/输出/代码/模型/报告 hash、env、seed、revision、truncation 统计、检查结果、运行日志；无自动重试/调参 | manifest 完整；protected before/after 相等 | 写 `p2r12_*`/改旧文件 → 红；缺 manifest 字段 → 红；出现未记录的配置偏离 → Stop | 只写结果不记 manifest/日志 → 事后不可核；重试择优 → researcher df 更坏 |

### 本次已执行的只读静态检查（结果，不是臂评分）

- 资产 sha：§1.1 全部实测；与 proposal/manifest 一致。
- 结构：24/48/43/13/19/5/4/44、A/B endpoint 22/24/3、topics/nearest-old 计数全部复算一致（§1.2）。
- raw 结构：`EN_RRF_B100`/`ZH_RRF_B100` 24×100 unique、id∈[0,1240]、top5⊂top100、EN≠ZH 24/24。
- RRF 静态复算（raw 的 dense 列表 + 共享 BM25）：EN/ZH B100 与 B50 均 **0/24 mismatch**（`eval_p2r12_retrieval.py:90-119` 的公式；本次只读复算，不调用模型）。
- Base 两臂静态复算（raw top-k + gold acceptable + DB doc）：与 `p2r12_retrieval_results.json` 的 arm_summary 全部相等（§1.3 表）；F1 2×2 与 b/c=HQ13/HQ25、HQ06 一致。
- base EN 48 units first-rank：≤5 26 / ≤10 40 / ≤50 47 / ≤100 48，None 0，max 62；ZH 27/39/46/48，None 0，max 69。
- `query_en` 与 `p2r11_queries_en.json` 24/24 相等；query tokens（MiniLM tokenizer）en max 49、zh max 42（**不是** reranker tokenizer；仅记录）。
- reranker 本地文件存在、revision 与 §1.4 hash 实测；`config.json`/`tokenizer_config.json` 参数读取。
- P2R-5 E 代码 `eval_p2r5_crosslingual.py:100-107` 核对输入 recipe。
- **未执行**：任何模型加载/encode/rerank 打分/tokenizer 长度测量；rerank 结果、truncation 实际值、分数/tie、重复性均未知。

### 恒真/空式风险总表（实现时逐条写进 selfcheck）

1. 候选池「与 raw 一致」若从 raw 复制再自比 → 恒真；必须 raw sha + RRF 重算 + base 指标复现。
2. `candidate_all@100`/`candidate_unit_recall`/`doc_coverage@100` 在 permutation 下恒等（24/24、100%、24/24）→ 不可当结果/增益。
3. base arm 全部结果已见于 P2R-12（6/24 等）→ `blind=false`；不是独立验证。
4. 截断若在 tokenizer 默认 cap 后或截断后文本上量 → 恒 0；必须 `truncation=False` + 合成 >512 负控。
5. 真实 `d_q` 全 0 时 bootstrap 任何 seed 相同 → 空式；必须合成非零换 seed + 标 `all_zero`。
6. `b=c=0` 时 LODO 全 0、effective=0、CI=[0,0] → 空式；不得写「稳健/无差异/等效」。
7. `exclude_touch080` 剩 0 → 不可评估，不是 0 效应。
8. `effective_clusters<10` 在无 discordant 时恒为 0/恒真；且任何情况均 `exploratory_only`。
9. `mcnemar_p=null` ≠ p=1；不显著 ≠ 非劣/等效。
10. `frac_positive` 不是后验概率；CI 跨 0 不是「无效应」。
11. 48 units 嵌套、m=2；micro=macro 是代数结果；不是 n=48。
12. `unit_first_rank@top50`（base None=1）≠ `@top100`（None=0）；不可混写。
13. `doc_represented@5` 必要非充分；`candidate_all@100=24/24` 不等于 rerank 能提升；`all@5` 不是答案准确率。
14. CrossEncoder activation（sigmoid）饱和/分数取整/输入顺序稳定排序 → 伪并列、顺序随输入变；常数分数负控必测。
15. P2R-12 报告 `+8.33pp` 笔误；正确 `+4.17pp`。
16. P2R-5 E 结果 mixed（3 vs 4）；旧 DB/旧翻译/top50，不是本轮证据。
17. 若保留 ZH secondary：2 个 contrast / 2× 候选池（4800 pairs）；即使无 p，也增加事后叙事/选择空间；且「对称」不是语言对称（两臂 rerank 输入都是英文 `query_en`）。

---

## 6. 给 prereg 的必须修改清单

### P0（冻结前必须改）

1. **机器可读标签与披露（prereg/JSON/报告页眉）**：补 §2.1 全表，特别是 `p2r11_baseline_reused=true`、`p2r12_baseline_reused=true`、`same_bank_exploration_index=3`、`prior_same_bank_families`、`blind_to_trigger_evidence=false`、`mcnemar_reason="not_computed_by_design"`、`tags`、`author_dependence`、`human_blind=false`、`human_certified=false`、`selection_policy`、`protected_sha_before/after`。明确 P2R-13 是同一 P2R-10 bank 第 3 次 exploratory；P2R-11/12/13 并列、不互相验证、不合并；base EN_RRF_B100 的 6/24 已可见。
2. **删除 ZH 对称 secondary（推荐，advisor Q1）**；若坚持保留：`F2_P2R13_ZH_rerank` 独立 family、role `secondary_descriptive`、两臂均做 truncation（EN 2400 + ZH 2400 = 4800 pairs）/permutation/重复评分、明示两臂均用英文 `query_en`、不是语言对比/控制、全报、不选 best；不得把它称为「对称控制」。
3. **Family/contrast registry 表**（§2.2）：加入 `F0_P2R11_same_bank`、`F0_P2R12_same_bank`、`F1_P2R13_primary`（唯一 primary）、`S_P2R13_sensitivity`、`B0_P2R13_base_EN_RRF_B100`；固定 role、pool 标签、全报/不择优/no p/无 Holm；禁止事后加 arm/改 role/提拔 secondary。
4. **Primary 与边界**（§3.1-3.2）：写死 `all_required_units@5;rerankB=100` vs `;B=100`；固定 reranker revision+文件 hash、input、max_length=512、batch32、float32/CUDA/离线、tie `(-score, chunk_id)`、不归一化/不混合/不调阈值；说明仅该 bank/该配置/该池的探索性点估计；禁止 reranker 有效/提升/优于/显著/证明/泛化/独立验证/确认性/纯语言因果/机制成立。把 proposal:29 的「（若无描述性支持或 truncation>0）」条件句改为**无条件禁**。
5. **候选池非恒真检查**（§5 C02-C03）：写死 raw sha `7919b0d2…`；从 raw `dense_en_top100`/`dense_zh_top100`+`bm25_top100` 静态 RRF 重算 0/24；24×100 unique/id 范围；复现 P2R-12 base arm 全部已报值（EN 6/24、all@10 16、candidate_all 24 等）；负控：扰动列表必红；不得只做 raw 自比；不得称「独立重跑检索」。
6. **统计公式与字段**（§4）：补全依赖计数（§4.1：5 shared docs/10 queries、4 shared chunks/8 queries、HQ10/HQ21、nearest-old 18/6、10/14、2/22、24/22、doc 26/43、2/43）；`mcnemar_p=null` + reason；四种 bootstrap 的 B=5000/seed=20261241/公式/字段/随机分母/zero_weight/denom；LODO 43/13、n_rem、sign_flip/hit_zero、范围非 CI；`effective=min(doc_comp,topic_comp)` 且 `<10`/`≥10` 均 exploratory；全部敏感性 n 表（§4.8）；每项 tags/role。
7. **指标与 secondary 描述项**（§3.3）：列表补 `top5_set_churn`、`top5_order_churn`、rank changes、mediators（描述性，不做因果中介检验）、`non_gold_doc_slots`、`unit_first_rank@top50/@top100` 的 None 数与分布、score/ties/truncation/stability 护栏；明确 invariant vs order-sensitive（§3.2）；所有 metric id 带 `definition_version/name/k/B或rerankB=100`。
8. **预检/负控写进 prereg**（§5）：C04 输入顺序置换不变性；C05 全流程重复（同 batch + 换序，全部 2400 pairs，NaN/Inf、max|Δ|、top5 稳定性）；C06 tokenizer 实测 special tokens（不能只用 +4）、合成 >512 负控、>0 Stop；C08 常数分数 + chunk_id tie 负控；C09 跨进程 seed；C11 LODO 完整；C13 完整报告+JSON 扫描（注入坏样本必红 + 缺必需标签必红）；C15 protected sha 前后/manifest/日志。
9. **Reranker 实现冻结**（§3.4）：activation（sigmoid/identity）+ 饱和/ties；不四舍五入分数；OOM 即 Stop（不改 batch/精度/device）；单 CUDA/fp32/无 autocast/seed/deterministic；CrossEncoder 版本/API；离线加载失败/API 不兼容 Stop；chunk 0-based 查表/body text；记录库版本、realpath、tokenizer/config/revision/hash。
10. **Stop 线补全**（proposal:28）：raw sha/base arm 不符；候选池结构/置换失败；截断>0；重复评分不稳定/NaN；模型 hash/revision/tokenizer/template 不符；离线/加载/smoke/OOM 失败；activation 改变；protected 被改；报告扫描失败；任何事后改配置/候选深度/查询/翻译/阈值/臂/primary/role；未记录偏离；不再重跑择优。
11. **更正 P2R-12 引用**：F1 `+1/24 = +4.17pp`，不是 8.33pp；BM25-only 7/24 candidate miss 是 HQ04，EN_dense_B50 miss 是 HQ01/HQ26；「排序是瓶颈」只作假设。
12. **manifest/selfcheck 计划**：落盘 `p2r13_manifest.json`、`p2r13_selfcheck.json`、运行日志；记录全部输入/输出/代码 hash、env（Python 版本/Unicode/jieba/transformers/torch/CUDA）、seed、B、revision、truncation 统计、checks；输出只写 `p2r13_*`。

### P1（建议同时改）

13. 删除 ZH secondary 后，把 proposal:10/23 相应文字改为「本轮仅 EN 一条 primary；不做 ZH 重排臂」；若保留则按 P0-2。
14. 文献（Zenodo/arXiv:2608.18448）保持「仅背景、未核全文」；不得作为「排序是瓶颈」或 rerank 预期的证据。
15. 旧 pilot 若在报告中再提，只作历史假设生成，不与 P2R-10/P2R-12/P2R-13 合并，不用于选配置。
16. 报告结构：先披露（same-bank/第3次/无 p/researcher df/base 已可见），再 base 复现表，再 primary 2×2 表，再 secondary 描述（含 churn/rank/mediators），再敏感性，再 Stop/偏离记录，最后不可说清单；P2R-11/12 只读并列。
17. 敏感性表按 §4.8 全量列（含 4 pairs 清单、leave-one-pair-out、touch≥.80 空式、both≥.80 剩 2 条命名、per-topic 13 行）；不做层间检验。
18. 若想进一步减重：可只报 primary + base 复现 + 描述性 secondary + 敏感性；不要增加额外 reranker/融合/权重/阈值/分解臂。

---

## 7. 不可说清单（报告禁词/禁句）

| 类别 | 不可说（示例/必禁词） | 可说/替代 |
|---|---|---|
| 独立/确认 | 独立验证、独立复现、confirmatory、确认性证据、验证了 P2R-11/P2R-12、复现了 P2R-11/12、确认了 gap、P2R-13 验证了上一轮 | 「same-bank 第 3 次 exploratory follow-up；与 P2R-11/12 并列；仅描述性；非独立验证」 |
| rerank 有效性 | reranker 有效、提升、更优、优于、显著提升、证明 rerank 有效、rerank 带来的增益、截断>0 仍解释 | 「该 bank/该池/该配置下 all@5 的探索性配对点估计：6/24 → X/24（Δ=…，b/c/tie=…）；仅描述」 |
| 竞争/对照 | 优于 BM25、优于旧臂、比 P2R-5 E 好、与 P2R-5 E 一致、candidate 覆盖高所以 rerank 有效、BM25 无效、BM25-only 是基线对照 | 「BM25-only 7/24 仅作 P2R-12 描述性背景；P2R-5 E 是旧配置、不可比；本轮唯一 primary 是 within-EN rerank vs base」 |
| 语言因果 | 纯语言因果、英文更好、中文更差、翻译提高检索、跨语言对齐被证明、ZH 臂是语言控制/对照 | 「本轮 reranker 对两臂均用英文 `query_en`；若保留 ZH 仅为描述性 secondary，不是语言对比/控制」 |
| 泛化/外推 | 可泛化、外推到 255 docs/20 topics/1738 pairs/其他模型/其他 reranker/其他 top-k/其他 bank/真实用户/生产、SOTA | 「只限 P2R-10 frozen bank 的 24 queries/43 docs、该 top100 池与该 bge-reranker-base 配置」 |
| 统计推断/空式 | 显著、趋势、边际、接近显著、非劣、等效、无差异、不显著、p<.05、p=0.01、集群稳健、确认性 CI、LODO 证明、CI 跨 0 说明无差异、frac_positive 当后验概率、null p 当 p=1、全 tie 当无差异 | 「无 p / `mcnemar_p=null`；描述性配对差；`unclustered_display` / post-hoc sensitivity；exploratory_only；空式标 vacuous」 |
| 机制/瓶颈 | 排序/选择是主要瓶颈已证、机制成立、证明 rerank 解决了排序、candidate 高所以一定提升、排序机制成立 | 「触发假设：EN_RRF_B100 candidate_all@100=24/24 而 all@5=6/24；其他臂 candidate miss 不同、BM25-only 7/24；机制未被证明」 |
| 答案层 | all@5 = answer accuracy / faithfulness / citation 正确 / 完整 RAG 有效 / 多跳推理已证 | 「quote-anchor required-unit retrieval coverage；未做生成/答案/引用/人类评估；不是 multi-hop」 |
| 样本/依赖 | n=48 独立、48 units 独立重复、24 query 独立 cluster 推断、effective clusters 可 confirmatory、candidate 恒等是增益、doc_represented=acceptable 覆盖 | 「n=24 paired；48 units 嵌套 m=2；43 docs/13 topics/19 components；permutation 不变量只作护栏；exploratory」 |
| 选择/多重性 | 选 best arm/metric/depth/threshold、把 secondary 提拔为 primary、只报有利对比、看结果改配置/翻译/池深、事后加臂 | 「固定唯一 primary；全部预注册 contrast/endpoint/敏感性全报，不选 best，不改 role/阈值/配置」 |
| 角色/人工 | Hy4.1 或 reranker 是独立人工审计、human gold、人类校准、独立作者 | 「DeepSeek/Hy4.1 为 cross-family guardrail（非第三独立、非 human）；本地 reranker 非 LLM 审计者/非 human；`author_batch_dependence_unidentifiable`」 |
| 截断/实现 | 估算 219 tokens 说明 0 截断、截断>0 仍报结果、忽略 NaN/四舍五入/换 batch 续跑 | 「运行前用 tokenizer `truncation=False` 实测全部 pairs；>512 即 Stop；NaN/Inf/OOM/重复不一致即 Stop」 |
| 文献/背景 | 文献证明 rerank 有效、Zenodo/arXiv 预印本已验证 | 「仅搜索 snippet、未核全文，只作背景/假设生成」 |
| 旧结果 | 旧 pilot 当本轮/合并、P2R-5 E 当本轮、P2R-12 base 当独立新基线、P2R-13 确认 P2R-12 | 「P2R-12 base 已可见（`blind=false`）；旧 pilot/P2R-5 E 仅历史背景；三轮并列不互相验证」 |

---

## 8. 未核与限制

1. **未运行任何检索/rerank/模型/tokenizer**：P2R-13 rerank arm 的全部数值（all@5/all@10、分数、tie、truncation、permutation 实际结果、重复一致性）未知；本审计只审设计与既有资产/口径。
2. **Truncation 估算未核**：`p2r13_proposal.md:6` 的「body text 估算 ext pair max 219 tokens」及「预计 0 截断」、Worker18 的「离线 CUDA smoke 可行」均未复跑；必须运行前实测并加合成 >512 负控。
3. **文献未核**：Zenodo DOI 10.5281/zenodo.24031388、arXiv:2608.18448 仅提案摘要，无联网核查；不得作前提。
4. **P2R-5 E 旧实验**：代码/输入配方已读（`eval_p2r5_crosslingual.py:100-107`），旧 DB/旧翻译/top50 的 provenance 仅按旧 manifest/report 对照，未重跑；P2R-5 E 结果 3/24 vs D 4/24 仅作背景。
5. **P2R-12 arm 数值**：EN/ZH base 臂（all@5/all@10/any/doc_rep/recall/candidate/first-rank/槽位）已从 raw+gold 静态复算并与 results 一致；其余 P2R-12 臂（B50/dense/BM25）只对照 results JSON，未全部重算；F2a/F2b 未重算。
6. **near-dup 次高 LCS 14/13/12/11** 来自 `p2r11_prereg.md:19`，本次只核了 `p2r10_bank_checks.json` 中 LCS≥15 仅 HQ10/HQ21（lcs=30）与 gold flags；未逐条重算全部 quote pair LCS。
7. **全 corpus nearest-old 105/255、6/255** 来自 P2R-11 报告，本次未重算，标未核。
8. **模型加载/显存/确定性**：未加载 `models/bge-reranker-base`；CrossEncoder 的 activation 默认值、库版本行为、CUDA 显存/确定性、OOM 行为均需运行前实测确认；本报告只提出冻结与负控要求。
9. **P2R-12 报告笔误**：`p2r12_report.md:43` 的 `+8.33pp` 已核为笔误（JSON 4.17）；P2R-12 其他报告数字未逐项核对。
10. **角色/审计盲度**：P2R-13 沿用 P2R-11/P2R-12 的 bank/gold/queries；bank author/translator/auditor 的角色与 `author_batch_dependence_unidentifiable` 未重新审计，按已有 prereg/report 继承；本地 reranker 不是人工/LLM 审计。

---

## 9. ≤500 字摘要

P2R-13 审计：固定 EN_RRF_B100 top100 仅重排可行；P2R-12 触发已核（EN 6/ZH 5/24，b=2/c=1，Δ+1=4.17pp 非 8.33；candidate_all 24/24）。提案不能直接冻结：须补 p2r11/p2r12_baseline_reused、mcnemar_reason、第3次探索、并列 family、唯一 primary、不择优、author/non-human；建议删 ZH secondary，留则独立 family、全报、非语言对比、4800 pairs；候选池须 raw sha+RRF 重算+复现 base arm，禁自比；candidate@100 等不变量非增益；补依赖计数、2×2、bootstrap 随机分母、LODO、敏感性 n；补全流程重复/常数 tie/置换/tokenizer 实测（>512 Stop）/activation 饱和/OOM/seed/报告扫描/protected sha；禁语补显著/证明/优于/泛化/无差异/机制成立；「排序是瓶颈」仅假设（BM25 7/24，miss HQ04）。
