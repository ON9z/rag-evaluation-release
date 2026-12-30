# P2R-14 独立统计/声明审计（Worker23；静态审计）

> 日期：2026-12-27。工作目录：`C:/Users/<USER>\rag_experiment_20261223`。本审计**只做静态/只读检查**：未运行检索、未运行 rerank 打分、未加载模型/tokenizer、未改任何 frozen 文件，仅写出本文件。
> 审计过程说明：启动时仅见 `p2r14_proposal.md`、`advisor_reply_p2r14.md`；审计期间（21:45–21:49）主流程落盘了 `p2r14_prereg.md`、`build_p2r14_gold.py`、`eval_p2r14_*.py`、`p2r14_gold_units.json`、`p2r14_retrieval_raw.json`、`p2r14_rerank_results.json`、`p2r14_selfcheck.*`、`p2r14_report.md`、`p2r14_manifest.*`。本审计只读核对；下文“实际结果”均读自这些已落盘文件，不是本审计执行打分；截至写出时 `worker_p2r14_design_audit.md` 未见，`worker_p2r14_stats_audit.md` 即本文件。
> 已审对象 sha256（前 16 位）：prereg `e192dd0012be88c5`；proposal `afcb04fcac6d990b`；report `f429068c0aad0e41`；raw `fa00cb9a1099c7d4`；results `c46cf2e2c179b3c3`；selfcheck `74ac062eb6df706f`；manifest `97c1a1c7ee019409`。

## 0. 结论（先读）

**定位可行，但有条件；当前报告不能按现状称“预检/扫描全部通过”。** 静态核验支持：旧 P2R-6B bank 结构、gold 48/48、DB 330/1524 与 0 overlap、ZH_RRF 复现 P2R-7 corrected D_B100 24/24、候选池/permutation、截断 0、重复稳定、常数 tie 负控、实际 primary 数值均成立。**但以下 P0 必须先修/先补，然后才能冻结报告：**

1. **旧 bank 历史暴露披露不完整**（`p2r14_prereg.md:7`、`p2r14_report.md:7`、`p2r14_rerank_results.json.meta.author_dependence`、`p2r14_selfcheck.json.deviation_notes`）：均只写“P2R-7/P2R-8 用于 decomposition 诊断”。实际 P2R-7 还在该 bank 上做过翻译、分解与**检索**（D_B50/D_B100/A2；D_B100 all@5=11/24、A2 12/24，见 `p2r7_report.md`、`p2r7_retrieval_results_corrected.json`），这些结果早已可见；P2R-8 是 v2 decomp 审计在检索前 Stop。必须披露：P2R-7 检索/翻译/分解、D_B100（=P2R-14 的 `ZH_RRF_B100` 质控靶）11/24 已知、P2R-8 审计 Stop、`p2r7_result_visible=true`、`blind_to_trigger_evidence=false`、同作者/模型家族；不能只写“decomposition 诊断（问题不同）”。
2. **受保护文件 hash 检查 fail-open**（`p2r14_selfcheck.py:44-49`）：`p2r13_manifest.json` 查不到 `p2r6b_bank.json`、`p2r7_queries_en.json`、`p2r7_retrieval_results_corrected.json`、`p2r7_audit_results.json` 的 hash 时得到 `None`，但 `all(v is not False ...)` 把 `None` 当通过；`p2r14_selfcheck.json` 这四项实际为 `null`。虽然本次独立计算这些文件的 hash 与 P2R-7 manifest/prereg 一致，**该检查本身未对篡改 fail-closed**。必须从 `p2r7_manifest.json`/prereg/p2r13 manifest 取期望值，缺期望值即红，并扩全保护清单（含 `p2r7_manifest.json`、`p2r7_audit_results.json`、`p2r7_erratum.md`、`p2r7_report.md`、`p2r7_retrieval_results.json`、`p2r7_decomp.json`、`p2r7_subq_en.json`、`p2r6b_manifest.json`、`rag_p2_arxiv_ext_bge_b.db`、`p2r13_prereg/selfcheck/token_check/manifest/report`、`definitions_spec.md`、`metric_registry.md`、模型与 MiniLM snapshot 文件）。
3. **`gold_1based_negative_ok` 语义错**（`eval_p2r14_metrics.py:35-44,288-290`；`p2r14_rerank_results.json.checks`）：字段值为 `48`，实为“48/48 unit 的 1-based 集合与 0-based 不同”，不是“负控匹配 0/48”。报告 `p2r14_report.md:14` 写 0/48 是正确的；JSON/selfcheck 应改为 `gold_1based_matches=0`、`gold_1based_differences=48`，并把 1-based 错配样本作为负控（必须 0/48 匹配）。
4. **`checks` 有硬编码 True**（`eval_p2r14_metrics.py:289-290`）：`m_eq_2_all`、`micro_equals_macro`、`permutation_ok`、`candidate_invariant` 未从数据计算；`candidate_invariant` 更应报告“两臂相等”而非假定值。实际 `candidate_all@100 = 23/24`（两臂相同），不是 24/24；唯一 candidate miss 是 **HP19-A**（acceptable chunk 778 不在 EN_RRF_B100 top100），`unit_first_rank@top100 None=1`，故 `all@5` 理论天花板为 23/24。必须落盘实际值、miss 的 pid/unit/chunk、两臂 equality，并在报告披露；不得写“candidate_all@100=24/24”或“候选恒等=增益”。
5. **报告扫描器没有扫实际报告**（`p2r14_selfcheck.py:51-54`；`p2r14_report.md:20`）：`scan` 只对两个临时字符串做子串测试，没有扫 `p2r14_report.md`/results JSON/meta；没有“缺 `confirmatory_supported=0` 必红”、空/截断文件必红、必填标签缺失必红、中文禁词（显著/稳健/独立验证等）与上下文（“不能说”章节允许引用）处理。报告 20 行“报告扫描负控全部通过”目前**不成立**；必须在最终报告上运行完整扫描器并落盘结果，注入坏样本/删标签/空文件均必须红，再更新 selfcheck/manifest/report。
6. **统计必报与敏感性口径有缺口**：
   - LODO doc 只存 min/max/sign_flip/hit_zero，未存 46 条全量数组，也未报 `n_rem` 分布（应为 44×23 + 2×22）；`p2r14_report.md:39-40` 仅写 min/max 与 n=23/22。
   - `meta.doc_reuse` 缺 endpoint A unique/B unique/overlap（实际 **23 / 24 / 1**，overlap 为 `arxiv:2504.03234`）；缺 `selection_policy`、`queries_on_shared_docs=3`、`distinct_acceptable_chunks=48`、`docs_reused_ge2` 等细节（部分有）。
   - 敏感性 JSON 只有 `contrast_all5` 与 `arm_all5_counts`，没有 all@10；`p2r14_proposal.md:27` 曾要求“全部 arm all5/all10 及 primary contrast 报出”，需补或明确记为偏差。exclude shared-doc 与 exclude shared-chunk 是**同一个 n=21 子集** `{HP03,HP12,HP39}`，不能当作两个独立稳健性证据重复叙述。
   - **multi-acceptable 的 unit-level 口径不足**（`p2r14_report.md:33`、`eval_p2r14_metrics.py:241-246`）：现有 `excl_multi` 排除整个 HP13/HP31 两题（44 units，59.09% vs 56.82%），`multi_only` 也只是这两题的 4 个 unit（50% vs 50%）；没有单独报 HP13-A、HP31-B 两个 multi-acceptable unit 的命中，也没有“48 units 全含 vs 46 units 去掉这两个 unit”的 micro。实际：HP13-A base 0→rerank 1；HP31-B base 1→rerank 0；48-unit micro 58.33%→56.25%；46-unit（去掉 HP13-A/HP31-B）58.70%→56.52%。必须分开“query-level drop HP13/HP31”与“unit-level 含/不含 HP13-A/HP31-B”，且明确 48 units 不是独立 n、不做 unit-level p。
7. **报告表述/禁词需修正**：
   - `p2r14_report.md:43,52` 写“与 P2R-10 同向（+2 vs +5）”：+5 是 P2R-13 在 P2R-10 bank 上的 primary 结果，P2R-10 本身只是 bank 构建、无 rerank 结果。若使用 advisor 的“与 P2R-10 方向一致”句式，必须解释为“与 P2R-13（P2R-10 bank）的探索性 primary all@5 方向同向”；并保留“仅 primary all@5；all@10 为 −4 不同向”的限定。
   - `p2r14_report.md:52` “不得与 P2R-10 合并/汇总 p”应为“不得与 P2R-13 / 两 bank 合并/汇总 p”。
   - `p2r14_report.md:48,51` “所有敏感性 Δ 非负 / Δ≥+1”只对 query-level primary all@5 行成立；unit-level 排除 multi 是**下降**（56.82% vs 59.09%），all@10 为 −4；必须限定，不能写“全部敏感性非负/全部同向”。
   - `p2r14_report.md:29` 把 BM25-only 标为“描述基线”、池标签 `;BM25B=100`：应统一为“仅负控描述（非竞争基线）”，池标签用规范 `;B=100`（臂名 `BM25_only_B100`）；`p2r14_report.md:9` 已写负控，表内需一致。
   - 禁语清单（`p2r14_report.md:52`）缺：稳健/robust、LODO 全正即稳健、趋势/边际/接近显著/非劣/等效/无差异、外部验证成功/独立验证/独立复制/确认性复制/验证了 P2R-13、纯语言因果、机制成立/排序是瓶颈、all@5=answer accuracy、48 units 独立、与 P2R-7 D_B100/A2 比较、选 best、两 bank 合并。
   - 建议 report 明确 `selection_policy=fixed_single_primary_all_pregistered_reported`、不选 best、无 ZH 对比、无语言因果。

**实际结果（只读核对；本审计独立复算一致）**：primary `EN_RRF_rerank_B100 − EN_RRF_B100` on `all_required_units@5;B=100`：base 6/24 → rerank 8/24，Δ=+2/24（+8.33pp），a=2,b=6,c=4,d=12,tie=14；`all@10`：18/24 → 14/24，Δ=−4/24（−16.67pp），b=3,c=7,tie=14；`exclude_HP03`：n=23，7 vs 6，Δ=+1（b=5,c=4），未翻转；LODO doc：46 条，min +4.35pp、max +13.04pp，无变号/无触 0（n_rem 44×23 + 2×22）；effective clusters=9（<10）→ `exploratory_only`；排除 shared-doc/shared-chunk 均为 n=21、+2；near-dup/both 等敏感性 query-level primary Δ 均 ≥+1；但 all@10、unit recall、any@5 下降，CI 跨 0，candidate_all=23/24（HP19-A miss）。**因此只能说“在外部旧 bank 的探索性 primary all@5 点估计上与 P2R-13（P2R-10 bank）方向同向；仅此端点，all@10 不同向；不能称稳健/验证/确认/泛化/reranker 有效/提升”。**

## 1. 已核数值、结构与资产（静态复算）

### 1.1 文件/资产 hash 与 DB（本次实际计算）

| 文件/对象 | 实际 sha256 | 核验 |
|---|---|---|
| `p2r6b_bank.json` | `c82e84f9ce1659815a1537b9b297d36af7bf0959947722191c9fa63e670edf33` | 与 prereg/report/manifest/p2r7 manifest 一致；40253 B |
| `p2r7_queries_en.json` | `649cd9cd4be3427e4719da434393fe12a5c41d03cb91a650dc744792bf29764f` | 与 prereg/manifest/p2r7 manifest 一致；8626 B |
| `p2r7_retrieval_results_corrected.json` | `e32e7548b1d16d632ffceb097d3f0a101e371ec11f168573247d1c7b3550f354` | 与 prereg/manifest/p2r7 manifest 一致；225082 B |
| `p2r7_audit_results.json` | `38a77ce76accf409d6e39d5da69ccbff9a7716263b4275b5b1f1635538f79191` | 与 p2r7 manifest 一致；translation_bank 23/24 pass（HP03 fail），leakage 0/24 |
| `rag_p2_arxiv_bge.db` | `96d6a1158eb6d2ccfad268c7b67479acd136bcdca1e1430516a2f815996c000e` | 1524 chunks、330 docs、id 1..1524 连续；实验 0-based cid=0..1523；bank 46 docs 全在库；acc chunks 与 doc 映射全对 |
| `rag_p2_arxiv_ext_bge_b.db` | `eb31ae65bff89525…`（前 16 位） | 255 docs/1241 chunks（P2R-10 ext 255 docs）；与 old DB **doc-ID overlap 0**；`p2r9b_ext_docs.json` 255 docs |
| `p2r14_gold_units.json` | `e5299bd85bde926f3785a39a9edb60875c3d51abb938958de638d50f20a18461` | derived sidecar；`unicode_version=16.0.0`；48 units |
| `p2r14_retrieval_raw.json` | `fa00cb9a1099c7d4aeb9547cf54a77de833a1a0492f79b214e9e9781af38b2a0` | 24 pids；meta protected before==after true；python 3.11.9 / unicodedata 14.0.0（见 §9） |
| `p2r14_rerank_results.json` | `c46cf2e2c179b3c3b39b84014edc26e1dcd90b37db8d712211ad0c5a4df918bb` | raw_sha/gold_sha 与文件一致 |
| `p2r14_selfcheck.json` | `74ac062eb6df706fa95d03e0945a73a3dfb40f1e84cb97ccf51029ce55cd9fdd` | 见 §5；protected 4 项 null |
| `models/bge-reranker-base/{config.json,model.safetensors,tokenizer.json,tokenizer_config.json}` | `289adf7a…` / `ced967c4…` / `9eb652ac…` / `a1d6bc87…` | 实测与 P2R-13 prereg/raw 记录一致；`model_dir` 为 `D:\C-Moved\rag_experiment_20261223\models\bge-reranker-base` |
| MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42` | 目录存在；未逐文件比对外部已知 hash | 路径存在；raw 记录 max_seq_length=256、tokenizer model_max_length=256 |

### 1.2 Bank 结构/依赖（本次独立复算，全部成立）

- **24 queries / 48 units / 46 unique docs / 48 doc slots**；全部 `usable=true`、flags 空；每 query m=2；A_doc≠B_doc **24/24**。
- **2 shared docs**：`arxiv:2502.03373`（HP03-A、HP39-A）、`arxiv:2504.03234`（HP03-B、HP12-A）；max reuse=2；44 docs 单用；**endpoint A unique=23、B unique=24、overlap=1（`arxiv:2504.03234`）**。
- **2 shared acceptable chunks**：`630`（HP03-A、HP39-A）、`590`（HP03-B、HP12-A）；两共享 chunk 对应同一 3 条 query `{HP03,HP12,HP39}`；distinct acceptable chunks=48；总 acc slots=50。
- **2 multi-acceptable units**：HP13-A `[479,480]`、HP31-B `[423,424]`；其它 46 units 各 1 acceptable；0 空。
- 连接依赖：query-level connected components **22**（1 个 3-query 分量 `{HP03,HP12,HP39}` + 21 单点）；doc graph components 同为 22；**无 topic 字段**（`p2r6b_bank.json` 无 topic key；`topic_cluster_unavailable`）。
- **near-dup quotes（N 规范化最长公共子串）**：仅 2 对 ≥15：`HP03-B / HP12-A = 51`、`HP08-A / HP32-A = 24`；下一高为 14（`HP10-B/HP25-B`）。与 `p2r14_gold_units.json` 一致。注：`build_p2r14_gold.py:47` 注释写 “>=20”，实际代码 `:63` 用 `>=15`；建议统一注释/阈值说明，且写明是**最长公共子串**不是 LCS 子序列。
- 报告 `p2r14_report.md:14` 的 “20 overlap 0” 表述不清，应改为“与 P2R-10 ext 255 docs 的 doc-ID overlap = 0”（实际验证：old DB 330 docs vs ext_b DB 255 docs = 0）。

### 1.3 Gold 重算（独立复算；Python 3.14 / `definitions_v3.N`）

按 `A_u(C)={c∈C: doc(c)=D_u ∧ N(quote_u) 在 N(text(c))}`，以 old DB body text（不含 heading）重算 48 units：
- 与 bank `acc1/acc2` **48/48 逐集合一致**；0 空；size 分布 46×1 + 2×2；
- **1-based 负控：0/48 匹配**（把 DB id 当 0-based 时全部不匹配；即 48/48 集合不同）；A_doc≠B_doc 24/24；
- `p2r14_gold_units.json.gold_verify` 文本正确；`p2r14_rerank_results.json.checks.gold_1based_negative_ok=48` 需改为上述语义（P0-3）。

### 1.4 P2R-7 参照与 P2R-13 触发数字（已核）

- `p2r7_retrieval_results_corrected.json` 的 D_B100：`all@5=11/24`、`all@10=18/24`、candidate_all@100=23/24；**details 仅存 top5/top10/top50（长度 5/10/50），未存 top100**；故 `ZH_RRF_B100` 只能对 top5/top10/top50 做 24/24 复现（prereg `:15` 已如实注明）。
- P2R-7 结果（可见）：D_B100 all@5 11/24；A2 12/24 vs D_B100 11/24（+1，3/2/19）；P2R-7 翻译 audit 23/24 pass（HP03 fidelity false）；P2R-7 decomp fidelity bad 2/24（HP07/HP17）；P2R-8 是 v2 decomp audit Stop（未检索）。P2R-14 的 `ZH_RRF_B100` 复现的值 11/24 早已可见，属于历史暴露。
- P2R-13 触发数字（`p2r13_rerank_results.json` 已核）：all@5 6/24→11/24（a=5,b=6,c=1,d=12,tie=17，Δ+5=+20.83pp）；all@10 16→18（b=4,c=2,tie=18，Δ+2）；LODO doc 17.39–26.09pp（n=43）、topic 15.00–26.09pp（n=13）；effective clusters=6；P2R-10 bank 24/48/43 docs/13 topics/19 components；same-bank 第 3 次探索。与 P2R-14 old bank（24/48/46 docs/无 topic/22 components）**不可 pool**。

### 1.5 P2R-14 运行产物静态核对（只读；非本审计执行）

- raw meta：`design_label=external_bank_exploratory_validation`、`design_origin=post_hoc_after_p2r13_result`、`researcher_df=unaccounted_post_hoc_design_selection`、`blind_to_trigger_evidence=false`、`confirmatory_supported=0`；`protected_sha_before == protected_sha_after`（9 文件 true）；model hashes 同 P2R-13；`crossencoder_activation=Sigmoid()`、device cuda、dtype float32、batch 32、max_length 512；old MiniLM tokens min/med/max=12/124/191，>256=0。
- preflight：`rrf_mismatch_zh=[]`；`en_eq_zh_dense=[]`、`en_eq_zh_rrf=[]`（即 24/24 不同）；`negative_rrf_k61_diff=17`、`negative_bm25_zh_diff=24`；`token_stats={n_pairs:2400,min:33,med:147,p95:174,max:196,n_gt512:0,unique_chunks:1037,unique_chunks_gt512:0}`；`synthetic_long_pair_tokens=960`；`all_max_abs_score_diff_repeat_shuffled=1.5050172805786133e-06`；`top5_mismatch_repeat=[]`；`constant_score_tie_break_ok=true`。
- 候选池（本次独立复算）：24×100、unique、0-based、id∈[0,1523]，六类列表（dense_en/zh、bm25、EN/ZH RRF、rerank）全部满足；由 raw 的 dense+bm25 独立 RRF 重算 EN/ZH 均 **0/24 mismatch**；rerank 24/24 为原 EN_RRF 集 permutation，top5⊂top10⊂top100；`EN_RRF != ZH_RRF` 24/24、`dense_en != dense_zh` 24/24。
- 2×2 独立复算：all@5 base 6、rerank 8（b=6,c=4,tie=14）；all@10 base 18、rerank 14（b=3,c=7,tie=14）；LODO 46 条 min 4.35 / max 13.04、n_rem 分布 44×23 + 2×22（结果 JSON 只存 min/max/n_docs，缺全量）；candidate_all 两臂 23/24、candidate recall 97.92%、doc_coverage 24/24；candidate miss 为 HP19-A / chunk 778（不在 EN_RRF top100；BM25 候选中覆盖，但不作比较/不换池）。

## 2. 外部 bank 定位与必须披露（审计点 1）

**允许的定位**：`external_bank_exploratory_validation`（旧外部 bank 探索性检验）；**禁止**称 external validation（单独/成功）、独立验证、独立复制、确认性复制、泛化、跨 topic 泛化、外部验证成功、验证了 P2R-13/确认了方向。机器可读标签必须同时出现在 prereg、results meta、report 页眉、manifest：`design_label=external_bank_exploratory_validation`、`design_origin=post_hoc_after_p2r13_result`、`researcher_df=unaccounted_post_hoc_design_selection`、`blind_to_trigger_evidence=false`、`p2r13_result_visible=true`、`p2r7_result_visible=true`（应补）、`confirmatory_supported=0`、`inference_status=exploratory_only`、`mcnemar_p=null`、`mcnemar_reason=not_computed_by_design`。

| 披露项 | 当前状态 | 审计要求 |
|---|---|---|
| 旧 bank 历史使用 | prereg/report 只写“P2R-7/P2R-8 decomposition 诊断（问题不同）” | **必须扩写**：P2R-6B 构建；P2R-7 翻译、分解、**检索**（D_B50/D_B100/A2；D_B100 all@5=11/24、A2 12/24，结果可见）；P2R-8 v2 decomp 审计在检索前 Stop；P2R-13 触发结果已见。不得只写 decomposition |
| 同作者/模型家族 | 有：DeepSeek author/translator、Hy4.1 clean gate/auditor；cross-family guardrail 非第三独立/非 human；reranker 本地模型非审计/human；`author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false` | 保持；补 `p2r7_result_visible=true`、`historical_exposure` 字段；不得称独立作者/人类 gold |
| blind | `blind_to_trigger_evidence=false`、`p2r13_result_visible=true` | 补 `p2r7_result_visible=true`；P2R-7 D_B100 值已知；不得写 blind |
| 无 topic | bank 无 topic 映射；`topic_cluster_unavailable=true` | 不报 topic bootstrap，不做事后 topic 聚类，不作 topic 层泛化；报告/JSON 明示 |
| 两 bank 不 pool | prereg `:7`、report `:7,43` 有“不 pool/不合并检验” | 保持；补“不合并 p/不汇总显著性/不做 meta 分析”；P2R-13（24/48/43 docs/13 topics/19 comps）与本轮（24/48/46 docs/no topic/22 comps）分列 |
| 定位边界 | report `:7,52` 有否定式 disclaimer | 可保留；扫描器需上下文感知（允许否定/“不能说”引用）；不得在结论中肯定使用禁词 |

## 3. Primary / secondary / 估计量（审计点 2）

| 项 | 预注册/报告现状 | 审计判定 |
|---|---|---|
| 唯一 primary | `EN_RRF_rerank_B100 − EN_RRF_B100` on `all_required_units@5;B=100`（n=24） | 合格；唯一；无其它 primary；`F1` |
| ZH_RRF | 仅 P2R-7 复现质控（top5/top10/top50 24/24）；不做 ZH rerank；不做 EN−ZH 对比/不作语言推断；如展示只作附录描述 | 合格（prereg `:15`、report `:9`）；**proposal `:10` 仍把 `EN_RRF_B100−ZH_RRF_B100` 列为 secondary**，必须以 prereg 为准并在报告/提案标注“proposal draft superseded”；不得放进 primary/secondary 推断或语言因果 |
| BM25-only | 仅作 negative control 描述；`BM25_only_B100` 不在 contrast | 基本合格；report `:29` 写“描述基线”、池标签 `;BM25B=100` 应改为“仅负控描述（非竞争基线）”、规范 `;B=100`；不得作 BM25 有效性/机制/竞争结论；BM25 candidate_all=24/24 与 primary pool 23/24 仅描述，不得据此换池/暗示机制 |
| 干预 | 固定 EN_RRF_B100 top100；`bge-reranker-base` 只重排；不改模型/参数/候选深度/查询/翻译；无 ZH rerank；无融合/阈值 | 合格；prereg/实际一致 |
| multi-acceptable 主口径 | query-level `all_required_units@5`；每个 unit 命中任一 acceptable chunk 即覆盖；HP13-A `[479,480]`、HP31-B `[423,424]` | 主口径合格；**unit-level 不足**：现有 `excl_multi`/`multi_only` 按 query 分组（见 §4.9），必须另报 HP13-A/HP31-B 各自命中、48-unit 全含 vs 46-unit 去掉这两个 unit，且 48 units 不作独立 n |
| shared docs/chunks | 2 docs/2 chunks；成组；LODO 按 doc 成组；敏感性 leave-one-shared-doc/chunk-pair | 合格；补：排除 shared-doc 与 shared-chunk 实际是同一子集 `{HP03,HP12,HP39}`（n=21），报告要为“同一子集”披露，不得当两条独立证据；leave-one 2 docs / 2 pairs，n=22 |
| exclude_HP03 | ITT 24 为主；exclude_HP03 敏感性 n=23 | 合格；实际 +1（7 vs 6，b=5,c=4），未翻转；HP03 同时触及 shared docs/chunks 与 near-dup（HP03-B/HP12-A），需披露重叠 |
| 反向/持平规则 | prereg `:31`、report `:11`：primary 反向/持平或 exclude_HP03 翻转 → 只能报“未显示同向/敏感不稳定”，不得改参数重跑/调口径 | 合格；实际 primary +2、exclude +1 未触发；但 all@10=−4、unit recall/any@5 下降，故“同向”只限 primary all@5，不能称整体同向/稳健；report `:43,51,52` 基本承认，需按 P0-7 精修 |

### 3.1 实际结果与原假设（只读核对；独立复算一致）

| 指标 | EN_RRF_B100（base） | EN_RRF_rerank_B100 | Δ（rerank−base） | 2×2（a,b,c,d）；tie | 说明 |
|---|---:|---:|---:|---|---|
| **all_required_units@5;B=100** | **6/24 (25.00%)** | **8/24 (33.33%)** | **+2/24 (+8.33pp)** | **a=2,b=6,c=4,d=12; tie=14** | b: HP03,HP09,HP10,HP15,HP23,HP32；c: HP06,HP12,HP26,HP28 |
| all_required_units@10;B=100 | 18/24 (75.00%) | 14/24 (58.33%) | −4/24 (−16.67pp) | a=11,b=3,c=7,d=3; tie=14 | b: HP03,HP10,HP23；c: HP04,HP08,HP12,HP18,HP20,HP21,HP26 |
| unit_recall_micro@5 | 58.33% (28/48) | 56.25% (27/48) | −2.08pp | — | macro 相同（m=2）；48 units 嵌套，不是独立 n |
| any_unit@5 | 22/24 | 19/24 | −3 | — | 下降，非“提升” |
| doc_represented@5;B=100 | 16/24 | 21/24 | +5 | — | 必要非充分，不可当 acceptable 覆盖 |
| candidate_all@100 | 23/24 | 23/24 | 0 | 两臂相等 | 非 24/24；HP19-A chunk 778 miss；护栏不变量，非增益 |
| candidate_unit_recall_micro@100 | 97.92% | 97.92% | 0 | 两臂相等 | 护栏 |
| doc_coverage@100 | 24/24 | 24/24 | 0 | 两臂相等 | doc 级，不等于 unit 覆盖 |
| unit_first_rank@top100 None | 1 | 1 | 0 | — | 同一 HP19-A 永不在 top100 |
| unit_first_rank@top50 None | 1 | 3 | +2 | — | top50 是 reranked top100 前缀（B=100），不是 B=50 池 |
| top5_unique_docs mean | 2.333 | 2.917 | +0.584 | — | 仅描述 |
| top5_repeat_slot_rate mean | 0.533 | 0.417 | −0.117 | — | 仅描述 |
| top5_gold_acceptable_slots mean | 1.208 | 1.167 | −0.042 | — | 槽位诊断，可重复计同一 unit 的 2 acceptable chunks |
| non_gold_doc_slots mean | 0.792 | 1.083 | +0.292 | — | rerank 引入更多非 gold 槽，仅描述 |
| top5_set_churn / order_churn mean | — | 2.167 / 4.375 | — | 23/24 query set churn | 描述 |

> 重要：primary all@5 正向 +2，但 **all@10 反向 −4、unit recall −2.08pp、any@5 −3、gold acceptable slots 略降、non-gold slots 升**。不能写“整体同向”“提升”“rerank 有效”；“与 P2R-13 方向一致”若写，必须限定为 primary all@5 点估计，并同时披露上述反向/下降指标、small n、历史暴露、无 topic、HP03、CI 跨 0、effective 9<10。

## 4. 统计必报口径、公式与实际数值（审计点 3）

### 4.1 依赖与样本（每个 contrast 报告头/JSON meta 必报）

`n=24` queries（paired）；`48` units（m=2 nested，**不是 n=48**）；`46` unique docs / 48 doc slots；2 reused docs（max reuse=2；44 single）；endpoint A unique **23** / B unique **24** / overlap **1**（`arxiv:2504.03234`）；2 shared docs；2 shared acceptable chunks 630/590；2 shared chunk queries = shared doc queries = `{HP03,HP12,HP39}`（3 queries）；2 multi-acceptable units（HP13-A/HP31-B）；distinct acceptable chunks 48；query components 22；doc components 22；**无 topic**（`topic_cluster_unavailable`）；near-dup quotes 2 对（51/24）；`author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`；`blind=false`；`inference_status=exploratory_only`；`confirmatory_supported=0`；`researcher_df=unaccounted_post_hoc_design_selection`；`selection_policy`（应补）。当前 `p2r14_rerank_results.json.meta.doc_reuse` 缺 endpoint A/B/overlap、shared doc queries 数、distinct chunks、selection_policy（P0-6）。

### 4.2 2×2、b/c/tie、Δ、null p

对每个二值 endpoint：`y_arm(q), y_ref(q) ∈ {0,1}`；`d_q=y_arm−y_ref`；`a=#(1,1)`、`b=#(1,0)`（gain）、`c=#(0,1)`（loss）、`d=#(0,0)`、`tie=a+d`；断言 `a+b+c+d=24`、`b+c=#discordant`、`Δ_sum=b−c=Σd_q`、`Δ_pp=100(b−c)/24`。报 `per_query_delta`、`b_queries/c_queries`（含 pid/A_doc/B_doc）、`b/c/tie/Δ`、`mcnemar_p=null`、`mcnemar_reason="not_computed_by_design"`；不报 p，不写显著/趋势/边际/接近显著/非劣/等效/无差异。当前 JSON 仅 `all5`/`all10` 有 2×2；`any@5`、`doc_represented@5`、`candidate_all@100` 仅 arm summary，建议补计数/配对差（至少报告 base/rerank 计数与方向，不作推断）；空式 `b=c=0` 应标 no discordant，不得写无差异。

实际：all@5 a=2,b=6,c=4,d=12,tie=14,Δ=+2；all@10 a=11,b=3,c=7,d=3,tie=14,Δ=−4。`b+c=5` 时 exact two-sided p 最低 0.0625（本设计不报 p；仅说明即使报也不可能 <.05）；`mcnemar_p=null` 不是 p=1。

### 4.3 Query bootstrap（`unclustered_display`）

`B=5000`、`seed=20261241`；24 query 有放回抽 24：`Δ_h=(1/24)Σ d_{q_i}`；percentile `sorted[int(q*(B−1))]`，q∈{.025,.975}。报 `ci95_pp/mean_pp/frac_positive/all_zero/B/seed/tag="unclustered_display"`；全零 `all_zero=true` 为**空式**，不是无效应/等效。实际 all@5：CI `[-16.67, 33.33]`、mean `8.44`、frac_positive `.683`、all_zero false；all@10：CI `[-41.67, 8.33]`、mean `−16.63`、all_zero false。CI 跨 0 ≠ 无效应；`frac_positive` 不是后验概率。共享 doc/chunk/翻译结构下只能作未聚类展示。

### 4.4 Doc two-way pigeonhole（`posthoc_exploratory_sensitivity`）

固定 support = **全部 46 unique docs**（endpoints 的并集，不按结果改）；每次 draw：`W_A`、`W_B` 各自做 46 次 iid 有放回抽样；对 query q endpoints `A_q,B_q`：`w_q=W_A(A_q)W_B(B_q)`；`Δ_h=(Σ_q w_q d_q)/(Σ_q w_q)`；`Σw=0` 丢弃并 `zero_weight_draws+=1`；**禁止固定 /24 或 /46**。报 `weighted_diff_pp/ci95_pp/frac_positive/zero_weight_draws/denom_min_med_max/support/B/seed/tag`。实际 all@5：weighted `8.36pp`、CI `[-36.00, 52.00]`、frac_positive `.613`、zero_weight_draws `0`、denom min/med/max `[4,24,52]`、support `all 46 unique docs (A/B each 46 draws)`；all@10：weighted `−16.52pp`、CI `[-58.82, 25.00]`、zero 0、denom `[4,24,52]`。合格；报告 `p2r14_report.md:42` 写 denom 4/24/52。

### 4.5 Node single-weight（`posthoc_exploratory_sensitivity`）

每个 physical doc 一个 `W(d)`（46 次 iid 有放回，A/B 共享）；`w_q=W(A_q)W(B_q)`；`Δ_h=Σw_q d_q/Σw_q`；零权重丢弃计数；字段同 4.4、`support="single weight per 46 docs"`。实际 all@5：weighted `7.87pp`、CI `[-35.00, 50.00]`、frac_positive `.608`、zero 0、denom `[7,23,46]`；all@10：weighted `−16.98pp`、CI `[-58.06, 25.00]`、zero 0、denom `[7,23,46]`。合格。

### 4.6 LODO doc（46 成组留出；不拆 shared）

对每个 `u ∈ 46 docs`：`Q_{-u}={q: A_q≠u 且 B_q≠u}`；`Δ_{-u}=100*Σ_{q∈Q_{-u}}d_q/|Q_{-u}|`；报 `min/max`（含 Δ_pp,n_rem,id）、`n_docs=46`、`sign_flip`、`hit_zero`；**全量 46 条必须落 JSON**；`n_rem` 分布应为：2 个 shared doc 各删 2 queries → n=22；44 个单用 doc → n=23。实际 all@5：`min=[4.35,23,arxiv:2402.09906]`、`max=[13.04,23,arxiv:2512.24092]`、n_docs=46、sign_flip=false、hit_zero=false；all@10：`min=[-22.73,22,arxiv:2502.03373]`、`max=[-13.04,23,arxiv:2511.00505]`、sign_flip=false、hit_zero=false。LODO 是稳健性描述，不是 CI/p；all@5 LODO 全正**不等于稳健**（CI 跨 0、effective 9<10、all@10 为负）。当前 JSON 缺全量 46 条与 n_rem 分布（P0-6）。

### 4.7 无 topic / discordant / effective clusters

- 无 topic mapping：`topic_cluster_CI_posthoc={status:"topic_cluster_unavailable", reason:"old P2R-6B bank has no topic_batch mapping"}`；不报 topic bootstrap、不作 topic 泛化。合格；报告需明示。
- all@5 discordant 10 queries（b 6 + c 4）；`discordant_unique_docs=19`；`discordant_doc_components=9`；`discordant_shared_docs=2`；`discordant_queries_using_reused_doc=2`；`discordant_shared_chunk_queries=2`；`effective_clusters=min? = doc components=9`（本数据 query/doc 连通分量同数；预注册 `:29` 已写明 effective=doc components）；`9<10 → exploratory_only`；即使 ≥10 也只能 exploratory（无 p/历史设计/researcher df/小 n）。实际 all@10 同样 10 discordant、doc comps 9、effective 9。合格；报告 `:42` 已报。

### 4.8 必做敏感性清单（全部 post-hoc；不替代 primary；全部报告、不选 best）

| 敏感性 | 定义/子集 | n | 实际 arm/base | b | c | tie | Δpp | 状态/备注 |
|---|---|---:|---|---:|---:|---:|---:|---|
| full | 24 queries | 24 | 8/6 | 6 | 4 | 14 | +8.33 | 基准 |
| exclude shared-doc | 排除 `{HP03,HP12,HP39}` | 21 | 7/5 | 5 | 3 | 13 | +9.52 | 与 exclude shared-chunk **同一子集** |
| exclude shared-chunk | 同上 | 21 | 7/5 | 5 | 3 | 13 | +9.52 | 同一子集；不得当两条独立证据 |
| leave-one-shared-doc-out | `2502.03373`（删 HP03,HP39） | 22 | 7/6 | 5 | 4 | 13 | +4.55 | 删该 doc 的全部 query |
| leave-one-shared-doc-out | `2504.03234`（删 HP03,HP12） | 22 | 7/5 | 5 | 3 | 14 | +9.09 | 不拆 shared |
| leave-one-shared-chunk-pair-out | 630（HP03,HP39） | 22 | 7/6 | 5 | 4 | 13 | +4.55 | 2 pair |
| leave-one-shared-chunk-pair-out | 590（HP03,HP12） | 22 | 7/5 | 5 | 3 | 14 | +9.09 | 2 pair |
| drop HP13 | 多 acceptable A | 23 | 8/6 | 6 | 4 | 13 | +8.70 | query-level |
| drop HP31 | 多 acceptable B | 23 | 8/6 | 6 | 4 | 13 | +8.70 | query-level |
| drop HP13+HP31 | 两题 | 22 | 8/6 | 6 | 4 | 12 | +9.09 | query-level |
| exclude HP03 | translation fail | 23 | 7/6 | 5 | 4 | 14 | +4.35 | 未翻转；仍 +1 |
| drop HP03&HP12 | near-dup pair 51 | 22 | 7/5 | 5 | 3 | 14 | +9.09 | 描述性 |
| drop HP08&HP32 | near-dup pair 24 | 22 | 7/6 | 5 | 4 | 13 | +4.55 | 描述性 |
| drop both near-dup pairs | 4 题 | 20 | 6/5 | 4 | 3 | 13 | +5.00 | 描述性 |
| unit-level excl HP13/HP31（现有） | 排除两 whole query（44 units） | 44 units | 59.09% / 56.82% | — | — | — | **−2.27pp** | 误把 query-level 当 unit-level；见下 |
| unit-level multi_only（现有） | 两 query 的 4 units | 4 units | 50% / 50% | — | — | — | 0 | 非“仅 multi-acceptable unit” |
| **unit-level 48 all** | 48 units | 48 | 58.33% / 56.25% | — | — | — | −2.08pp | 应报 |
| **unit-level excl 2 multi** | 去掉 HP13-A/HP31-B，46 units | 46 | 58.70% / 56.52% | — | — | — | −2.17pp | 应报；实际值本次复算 |
| **HP13-A / HP31-B** | 各自命中 | 2 units | 0→1 / 1→0 | — | — | — | — | 必须单列，不合并为 50% |

- 结论：全部 **query-level primary all@5** 敏感性 Δ ≥ +1、无反向；但 **unit-level（含/不含 multi）与 all@10 为负**。报告 `:33,48,51` 不得用“所有敏感性 Δ 非负”覆盖 unit-level；必须限定“query-level primary all@5 敏感性非负，但 unit-level/all@10 不稳定”。
- JSON 敏感性只有 `arm_all5_counts` 与 `contrast_all5`；无 all@10（proposal `:27` 曾要求全臂 all5/all10；prereg `:30` 只写 primary counts；若保留现范围，报告须注明该偏差，不称预注册全报）。无 best 字段/选择；不得选 best。`sensitivities` 中 `arm_all5_counts` 含 ZH/BM25 仅作描述，不作对比推断。
- `exclude shared-doc`/`exclude shared-chunk` 同一 n=21 子集；`leave-one` 4 行实为两对重复结构（doc 与 chunk 同组）；报告不要把它们数成 4 个独立稳健性证据；`drop HP03&HP12` 与 `leave-one shared doc 2504.03234` 也不同但高度重叠；明确重叠。

### 4.9 空式/恒真/误读风险（实现与报告逐条防）

1. `candidate_all@100` 两臂相等（23/24）是 permutation 的数学结果，Δ=0，不是增益；且**值不是 24/24**；HP19-A miss 使 all@5 上限 23/24；不得静默 drop HP19；`candidate_unit_recall` 97.92%、`unit_first_rank@top100 None=1` 必须同报。
2. `doc_coverage@100=24/24` 是 doc 级，不等于 acceptable chunk 覆盖；`doc_represented@5` 必要非充分（16→21 不等于 all@5 提升）。
3. `mcnemar_p=null` ≠ p=1；`b=c=0` 或全 tie 不得写无差异/等效/非劣；`frac_positive` 不是后验概率；CI 跨 0 不是无效应。
4. LODO all positive 是稳健性描述，不是 CI/p；`all@5 LODO 全正` 不得写“稳健”；all@10 LODO 全负、Δ0<0 无变号，也不是“稳定提升”。
5. `effective_clusters=9<10` 已强制 `exploratory_only`；即使 ≥10 也仍 exploratory；`<10` 在无 discordant 时恒 0 为空式。
6. 48 units（m=2）嵌套；micro=macro 是代数结果；不做 unit-level 独立 n/p/CI；`HP13-A/HP31-B` 2 acceptable chunks：任一命中即覆盖，`gold_acceptable_slots` 可把一个 unit 的两个 chunk 计两槽，不能当两个证据单位。
7. `unit_first_rank@top50` 是 reranked top100 前缀，不是 B=50 独立池；不得与 B50 比较；`None` 数必须报（base 1 / rerank 3）。
8. `all@5` 是 required-unit retrieval coverage，不是 answer accuracy/faithfulness/完整 RAG/多跳；无生成/答案/引用/人工评估。
9. P2R-7 D_B100（11/24）不是本轮 base 或对照；P2R-13（6→11）不是本轮复制；两 bank 不 pool、不合并 p；`BM25_only` 不是竞争基线；`ZH_RRF` 不是语言控制/对比。
10. 报告 `p2r14_report.md:14` 的 “20 overlap 0” 措辞修正；`p2r14_report.md:40` all@10 LODO n=22/23（实际 2 条 n=22、44 条 n=23）；`p2r14_report.md:39` all@5 LODO n=23 只列 min/max，需补 n_docs=46 与 44×23+2×22。

## 5. 可执行 sanity / 负控（审计点 4）

> 原则：每条检查都要有“已知坏样本必须变红”的负控；不要只打印“通过”；检查结果与输入 hash 落盘；任一 fail 按 prereg Stop。下表“现状”为对现有 `eval_p2r14_rerank.py` / `eval_p2r14_metrics.py` / `p2r14_selfcheck.py` / raw/results/log 的静态核对。

| ID | 检查/断言 | 通过条件（实际记录） | 已知坏样本/负控（必须红） | 现状/缺口 |
|---|---|---|---|---|
| **C01** 资产/DB/protected | 哈希：bank `c82e…`、queries `649c…`、corrected `e32e…`、audit `38a7…`、old DB `96d6…`、p2r13 inputs；DB 330 docs/1524 chunks、id 1..1524、cid 0..1523；old vs P2R-10 ext 255 docs overlap=0；结构 24/48/46/2/2/2/48/22；受保护前后 sha 不变 | 本次独立计算全部成立；raw `protected_sha_before==after` true（9 文件）；manifest 记录更多 | 改 1 byte/少 unit/改 gold/换 DB/改 expected hash/缺 expected → 必红；**当前 selfcheck 对 4 个旧文件 null 当通过（fail-open）→ 必须修** | 部分：`p2r14_selfcheck.py:44-49` 需 fail-closed；扩保护清单；`eval_p2r14_rerank.py:15` 仅 9 文件 |
| **C02** gold | Python 3.14 `definitions_v3.N`+old DB body text 重算 48 units；与 bank 48/48 逐集合一致；0 空；HP13-A/HP31-B 各 2；1-based 负控 0/48；A_doc≠B_doc 24/24 | 本次独立重算：48/48、0 空、1-based 0/48、2 个 multi、A≠B 24/24；`gold_units` 记录 `gold_verify` | 改成 1-based id → 必须 0/48 匹配（本次 0/48）；改 quote/acc/空集/改 doc → red；**当前 results `gold_1based_negative_ok=48` 语义错，须改为 matches=0/differences=48** | 已实现于 build/eval_metrics；语义字段与 selfcheck 断言需修；selfcheck 未独立重算 gold |
| **C03** ZH_RRF 复现 | 旧 DB MiniLM 新编码+BM25+RRF；`ZH_RRF_B100` top5/top10/top50 与 `p2r7_retrieval_results_corrected.json` D_B100 逐位 24/24；P2R-7 仅存 top50（top100 不可旧核）；raw 存 ZH top100 | raw `rrf_mismatch_zh=[]`；selfcheck `mm==[]`；负控 RRF k=61 改变 17/24、zh-query BM25 24/24 不同 | 换一个 top5 顺序/换 id/改 dense/改 BM25/改 query → mismatch → Stop；负控 RRF k61、zh BM25 必须非零（本次 17/24、24/24） | 合格；selfcheck 已断言；注意写清“top5/10/50，P2R-7 无 top100” |
| **C04** BM25 同一性 / EN≠ZH | EN 与 ZH 共用同一 `query_en` BM25 top100；EN_dense≠ZH_dense 24/24、EN_RRF≠ZH_RRF 24/24；`bm25_top100` 24×100 unique 0-based | raw preflight：en_eq_zh_dense=[]、en_eq_zh_rrf=[]；本次独立 24/24 不同；raw 两臂均用同一 `bm25_top100`；负控 zh 查询 BM25 24/24 不同 | 把 EN dense 换成 ZH dense → 24/24 equal 必须 Stop；把 ZH BM25 用于一臂 → 复现 mismatch；**selfcheck 未 assert en_eq_zh 列表与 BM25 identity 字段** | 代码/raw 有；报告 `:15` 已写；补 selfcheck 断言与显式 `bm25_en_used_both=true`、`en_zh_diff_counts=24/24` |
| **C05** 候选池/RRF/置换/candidate 恒等 | EN_RRF 24×100 unique 0-based ∈[0,1523]；raw dense/bm25 独立 RRF 重算 0/24 mismatch；rerank 24/24 permutation；top5⊂top10⊂top100；candidate_all=23/24 两臂相同；candidate recall 97.92%；doc_coverage 24/24；miss=HP19-A chunk 778；unit_first_rank top100 None=1 | 本次独立复算全部成立；`eval` 有 set 相等/unique 断言；结果两臂 23/24；不是 24/24 | 交换/删/重复 id、加池外 id、改 gold、改 top5 前缀 → red；**当前 `checks` 硬编码 True；必须实算并落盘真实值/equality；不得断言 candidate_all==24** | 部分：`eval_p2r14_metrics.py:289-290` 需改；报告 `:18` 已写 23/24，但未写 miss/ceiling；补 |
| **C06** 截断（先于打分） | reranker tokenizer 对 24×100 `(query_en, body text)`，配对模板含 special、`truncation=False`；2400 pairs；max/med/p95/min=196/147/174/33；n_gt512=0；unique chunks=1037，unique_chunks_gt512=0；old MiniLM tokens 12/124/191、>256=0；记录 body only/空文本 | raw preflight 与 log 一致；`n_gt512=0`；syn=960>512；无 NaN/Inf | 合成 >512 必须计 >512（syn=960；若计 0 → 测量 Bug 必须红）；若 n_gt512>0 → Stop 不继续打分；改 tokenizer/模板/截断默认 cap → red；**selfcheck 未 assert syn>512；未记录空文本数/truncation ratio（可由 stats 推 0/2400）** | 基本实现；补 selfcheck 断言、empty_text 计数、truncation_ratio、per-query max 落盘 |
| **C07** 重复评分/确定性 | pass1 原序 + pass2 按 chunk_id 排序换序，全部 2400 pairs；`all_max_abs_score_diff_repeat_shuffled=1.505e-6 ≤1e-4`；top5 mismatch=[]；无 NaN/Inf；分数范围约 `[3.73e-5, 0.9981]`；distinct 98–100/100；共 4 个等值 ties（24×100） | log/raw 一致；selfcheck 断言 maxdiff/top5；实际 top5 稳定 | 注入 NaN/Inf 或扰动 >1e-4 或换序改 top5 → Stop；只重复前 10 对不足；**无同序全量重复**（P2R-13 同样偏差；须披露；建议加同序全量重复） | 基本合格；报告 `:19` 应补“无同序全量重复”及分数/tie 统计；selfcheck 已断言 |
| **C08** 常数 tie 负控 | 常数分数 + 逆序输入：正确 key `(-score,chunk_id)` 得升序 id；错误 key `(-score)`（稳定排序）保留逆序；两者不同 | `eval_p2r14_rerank.py` 与 selfcheck 均断言 good==sorted(c0)、bad==sh、good!=bad | 若实现用 `sorted(zip(...), key=-score)` → 逆序输出 → 必红；若四舍五入造成伪 tie → 记录/调查；当前通过 | 合格；selfcheck 记录 `constant_tie_neg=true` |
| **C09** bootstrap/LODO/pigeonhole/node | `B=5000,seed=20261241`；query bootstrap `unclustered_display`；pigeonhole W_A/W_B 各 46 draws；node 单权重 46；随机分母、zero_weight、denom；LODO 46、sign_flip/hit_zero；同 seed 跨调用/换 seed 合成非零变化 | results 数值已核（§4.3-4.6）；selfcheck synthetic seed 变化；all@5 与 all@10 的 CI/denom/zero 均为 0；LODO min/max 与独立复算一致 | 固定 /24 的对照实现应产生不同结果（sentinel 必红）；样本全零时换 seed 不变是空式，必须标 all_zero；构造稀疏 den=0 应计数不除零；**当前 LODO 全量 46 条未存，无法对每 doc 核** | 部分：补 LODO 46 全量、n_rem 分布、跨进程同 seed、selfcheck 对照 results |
| **C10** 模型/离线/环境 | model hash 4 个文件同 P2R-13；revision 元数据 `2cfc18c9…`；`HF_HUB_OFFLINE=1`、`TRANSFORMERS_OFFLINE=1`、local path；CUDA fp32、无 autocast、batch32、max_length512；activation Sigmoid；OOM/hash/加载失败 → Stop | 本次实测 model 文件 hash 与 P2R-13/raw 一致；raw 记录 device/dtype/activation；重跑 log 无 OOM | 改错路径/hash/关闭 offline/换 dtype/batch/device → 必红/Stop；OOM 后静默降 batch → 违反冻结；**raw python 3.11.9/unicode 14.0.0 与 gold 3.14/16.0.0 不一致需披露/记录** | 模型 hash 合格；补 MiniLM snapshot 文件 hash、metrics 环境记录、Python/Unicode 说明 |
| **C11** 报告标签/禁词扫描 | 扫**最终 `p2r14_report.md` + `p2r14_rerank_results.json` meta + manifest**：必需标签（design_label/design_origin/researcher_df/blind=false/confirmatory_supported=0/mcnemar_p=null/reason/exploratory_only/p2r7/p2r13 visible/selection_policy）；禁词肯定性使用；上下文感知（否定/“不能说”引用允许）；空/截断/缺标签必红 | **当前未达**：selfcheck 只对两字符串 `scan()`（`p2r14_selfcheck.py:51-54`）；report 未扫；缺 `p2r7_result_visible`、selection_policy；中文禁词未入 badp；缺标签/空文件未测 | 向临时副本注入 `reranker 有效`/`显著提升`/`p=0.01`/`外部验证成功`/`独立验证`/`稳健`/`LODO 全正即稳健` → 必红；删 `confirmatory_supported=0` → 必红；空/截断 → 必红；只扫摘要 → 漏；`external_bank_exploratory_validation` 标签与否定式 disclaimer 不应误红 | **P0：必须实现并跑实际报告/JSON；当前 report `:20` 的“报告扫描负控全部通过”不成立** |
| **C12** manifest/日志/隔离 | manifest 记录所有输入/输出/代码/模型/报告 hash、env、seed、revision、truncation、checks；输出仅 `p2r14_*`；protected before/after；无自动重试/调参 | `p2r14_manifest.json` 已建；含 model/report/results/raw/scripts/prereg；raw protected before==after；旧文件 hash 与既有 manifest 一致 | 写旧文件/缺 manifest 字段/改 protected → 红；manifest 当前 `worker_p2r14_design_audit.md`、`worker_p2r14_stats_audit.md` 标 missing；重复 `p2r6b_bank.json`；缺 p2r7 manifest/旧结果/erratum/其他 p2r13 文件/MiniLM → 需刷新 | 部分；报告 `:3` 引用 Worker22/23，release 前补文件并刷新 manifest；加模型/MiniLM/旧资产全清单 |
| **C13** selfcheck 独立性/负控 | selfcheck 应对 raw/results 实际字段独立复算 primary、secondary、LODO、敏感性；对 raw 改动/错 gold/错 top5 必红；不能只靠硬编码期望 | 当前 selfcheck 重算 all5/all10 并硬编码期望 `{'delta':2,'b':6,'c':4,'tie':14}` / `{-4,3,7,14}`（`p2r14_selfcheck.py:17-18`）；`res` 读取但未使用；不核结果 JSON 的 LODO/敏感性/CI；硬编码期望与实际一致但非双向独立 | 改 raw 一条 top5 或 gold 一位 → selfcheck 应红（all5/all10 会变）；改 results 次要字段而 raw 不变 → 当前不自检；应为每个核心检查加 known-bad 输入 | 部分：改为比对 results 全字段 + 独立计算 LODO 46/b/c/敏感性；记录负控输出 |
| **C14** registry/metric 标签/role | JSON keys 与 family registry 一一对应；唯一 primary；全部预注册 contrast/敏感性全报；每 contrast 带 role/family/tags；metric 带 definition_version、stats_version、name、k、B（`;B=100`）；`unit_first_rank` 分 `@50/@100`；无 best | results 有 definition/stats version、primary contrast、design labels；但 arm summary keys 缺 `;B=100`（`all_required_units@5`、`candidate_all_units`、`doc_coverage_candidate_pool` 等）；contrast `metric: all5` 非 canonical；`BM25_only` 标 `;BM25B=100`；缺 `selection_policy`、role/family 字段；all@10 敏感性缺 | 删 primary/加事后臂/把 secondary 标 primary/把 B50 写成 B100/缺 definition_version → 红 | 部分；按 definitions v3/metric_registry §5 补齐标签与 role；不选 best |

**本次已执行的只读静态检查（结果，不是本审计打分）**：文件 hash 实测；DB 330/1524 与 0 overlap；bank 结构/共享/多 acceptable/endpoint/组件/near-dup 复算；Python 3.14 gold 重算 48/48、0 空、1-based 0/48；P2R-7 corrected D_B100 top5/10/50 结构（长度 5/10/50）；P2R-14 raw 候选 24×100/unique/0-based/RRF 重算/permutation/EN≠ZH 复算；all@5/all@10 2×2、LODO 46 条 min/max/n_rem、candidate miss、multi-unit per-unit 独立复算。**未执行**：模型/tokenizer 加载、检索/rerank 打分、bootstrap 5000 次重跑、selfcheck 重跑、报告扫描器（当前不存在完整实现）、manifest 重生成。

## 6. 与 P2R-13 的对比表述边界（审计点 5）

| 维度 | P2R-13（P2R-10 bank） | P2R-14（旧 P2R-6B bank） |
|---|---|---|
| bank | 24 queries / 48 units / 43 docs / 13 topics / 19 doc components；same-bank 第 3 次探索 | 24 queries / 48 units / 46 docs / 无 topic / 22 query components；旧 bank 历史暴露 |
| primary all@5 | 6/24→11/24，Δ+5（b=6,c=1,tie=17），+20.83pp | 6/24→8/24，Δ+2（b=6,c=4,tie=14），+8.33pp |
| all@10 | 16→18，Δ+2（b=4,c=2,tie=18） | 18→14，Δ−4（b=3,c=7,tie=14） |
| LODO doc | 17.39–26.09pp，n=43，全正 | 4.35–13.04pp，n=46，全正；n_rem 44×23+2×22 |
| effective clusters | 6（<10）→ exploratory_only | 9（<10）→ exploratory_only |
| CI | qCI [0,41.67]；pigeonhole [−10,58.33]；node [−10,56.76]；topic [0,38.10] | qCI [−16.67,33.33]；pigeonhole [−36,52]；node [−35,50]；无 topic |
| 依赖 | 5 shared docs/10 queries；4 shared chunks/8 queries；HQ10/HQ21 near-dup | 2 shared docs/3 queries；2 shared chunks/3 queries；2 near-dup pairs；HP19-A candidate miss |
| 触发可见 | P2R-11/12 结果可见 | P2R-13 结果可见；P2R-7 D_B100/A2 结果可见 |

**可说（仅在主端点且加限定）**：
- “在该外部旧 P2R-6B bank 的固定 EN_RRF_B100 top100 池与固定 bge-reranker-base 配置下，`all_required_units@5;B=100` 的探索性配对点估计为 8/24 vs 6/24（Δ+2/24，+8.33pp；b=6,c=4,tie=14）；若只限定于该 primary 端点，可说其方向与 P2R-13 在 P2R-10 bank 上的探索性 primary 结果（6/24→11/24，+5）同向。必须同时注明：历史探索/非盲、n=24 小样本、无 topic 映射、HP03 翻译敏感性（exclude HP03 后 +1）、effective clusters=9<10、CI 跨 0、all@10 为 −4/24 不同向、unit recall/any@5 下降、candidate_all 23/24（HP19-A miss）、两 bank 不 pool/不合并显著性；仅 exploratory_only，不是外部验证/独立复制/确认/稳健。”
- “P2R-10 方向一致”若按 advisor 原句使用，须写明“P2R-13 在 P2R-10 bank 上的 primary 方向”，因为 P2R-10 本身是 bank 构建、无 rerank 结果；不得把 +5 说成 P2R-10 的 rerank 结果。

**不可说**：
- external validation（单独/成功）、独立验证、独立复制、确认性复制、confirmatory、确认性证据、验证了 P2R-13/P2R-10、复现了 P2R-13、两个 bank 合并/汇总 p/合并显著/合并样本量；
- 与 P2R-10 合并/汇总 p（应改为 P2R-13/两 bank）；
- reranker 有效/提升/更优/优于/显著/证明/趋势/边际/接近显著/非劣/等效/无差异/稳健/LODO 全正即稳健/机制成立/排序或选择是瓶颈已证；
- 泛化/跨 topic 泛化/外推到其他 bank/corpus/模型/reranker/top-k/真实用户/生产/SOTA；
- 纯语言因果、ZH/BM25 证明语言或负控机制、BM25 无效、BM25_only 是竞争基线、ZH_RRF 是语言控制；
- all@5=answer accuracy/faithfulness/引用正确/完整 RAG/多跳；48 units 独立/n=48；candidate 恒等=增益；doc_represented=acceptable 覆盖；
- 与 P2R-7 D_B100/A2 直接比较或用其当本轮基线；与 P2R-5 E 比较；选 best；事后改参数/查询/翻译/池深/阈值重跑。

## 7. 给 prereg / report 的必须修改清单（审计点 6）

### P0（冻结/最终报告前必须完成；若运行已完成，只能作为披露/分析/报告修正，不得事后改 primary/arm/阈值）

1. **历史暴露披露（prereg `:7`、report `:7`、results meta、selfcheck deviation）**：旧 bank 不只是 decomposition：P2R-7 有翻译、分解、检索（D_B50/D_B100/A2；D_B100 all@5=11/24、A2 12/24 结果可见）；P2R-8 审计 Stop；P2R-7 D_B100 即本轮 ZH_RRF 质控靶，值已知；补 `p2r7_result_visible=true`、`historical_exposure` 字段；`blind=false`；同作者/模型家族/无 topic；`topic_cluster_unavailable`；两 bank 不 pool、不合并 p。
2. **protected hash fail-closed**（`p2r14_selfcheck.py:44-49`）：从 `p2r7_manifest.json`（bank、queries、audit、corrected）、prereg、p2r13 manifest 取期望 hash；缺期望即红；扩全保护清单（§0 P0-2）；校验 raw `protected_sha_before==after`；补 MiniLM snapshot 文件 hash；报告 `:20` 只在修好并重跑后改写。
3. **gold/checks 语义**：`gold_1based` 记录 `matches=0/48`、`differences=48/48`；`m_eq_2_all`、`micro_equals_macro`、`permutation_ok`、`candidate_invariant` 从数据实算；candidate 记录实际 23/24、两臂相等、HP19-A chunk 778 miss、candidate recall 97.92%、doc_coverage 24/24、top100 None=1、all@5 上限 23/24。
4. **报告扫描器**：实现并扫描最终 `p2r14_report.md` + results/meta + manifest；必填标签、禁词（含稳健/robust/LODO 全正即稳健/趋势/边际/接近显著/非劣/等效/无差异/外部验证成功/独立复制/验证了 P2R-13/纯语言因果/机制成立/answer accuracy/合并 p 等）、上下文感知（允许否定/“不能说”引用与必需 label）；注入坏样本、缺 `confirmatory_supported=0`、空/截断文件均必须红；落盘结果并刷新 selfcheck/manifest；在完成前不得保留 `p2r14_report.md:20` 的“全部通过”断言。
5. **统计补全**：LODO 全量 46 条（含 Δ_pp,n_rem,id）与 n_rem 分布（44×23+2×22）落 JSON；endpoint A=23/B=24/overlap=1；`selection_policy`；`queries_on_shared_docs=3`、distinct chunks=48；敏感性 all@10（若保留现 only all5，明确记为与 proposal `:27` 的偏差，不得称全报）；exclude shared-doc 与 shared-chunk 同一子集说明；leave-one 各 doc/pair 明细；单位级 HP13-A/HP31-B 各自命中、48-unit 全含 58.33→56.25、46-unit 去掉两 multi 58.70→56.52；query-level drop HP13/HP31 分开；48 units 非独立；不做 unit-level p。
6. **报告文字纠错**：
   - `:43,52` “与 P2R-10 同向（+2 vs +5）” → “与 P2R-13（P2R-10 bank）的探索性 primary all@5 方向同向（+2 vs +5）；仅 primary，all@10 −4 不同向”；若保留“与 P2R-10 方向一致”原句，紧邻解释 P2R-10 是 bank、+5 是 P2R-13。
   - `:52` “不得与 P2R-10 合并/汇总 p” → “不得与 P2R-13 / 两 bank 合并/汇总 p”；补禁语（§8）。
   - `:33,48,51` 明确“全部 query-level primary all@5 敏感性 Δ≥+1；unit-level 排除 multi 为 −2.27pp/46-unit −2.17pp、all@10 −4、unit recall 全 48 −2.08pp、any@5 −3；不是所有敏感性非负”。
   - `:29` BM25 改“仅负控描述（非竞争基线）”、池标签 `;B=100`；`:14` “20 overlap 0”改清晰；`:18` 补 candidate miss/ceiling；`:19` 补无同序全量重复、score range/ties；`:39-40` 补 LODO n_docs=46/n_rem 分布；`:20` 按实际检查重写；`:3` Worker22/23 文件补齐并刷新 manifest。
7. **标签/指标规范**：所有 metric id 带 `definition_version=rag-def-v3-20261224`、`stats_version=rag-stats-v3.1-20261224`、name、k、B/pool；`all_required_units@5;B=100`、`candidate_all_units@100`、`candidate_unit_recall_micro@100`、`doc_coverage@100`、`doc_represented@5;B=100`、`unit_first_rank@top50;B=100`/`@top100;B=100`；contrast 写 canonical metric_id；补 role/family（primary/base/QC/negative/sensitivity）；`selection_policy`；不选 best；ZH 仅 QC、BM25 仅负控；无 ZH 对比；无 B50。
8. **manifest/selfcheck 刷新**：manifest 补全保护/输入/输出/模型/MiniLM/旧资产、Worker22/23 文件（当前 missing）、去除重复 `p2r6b_bank.json`、刷新最终报告/selfcheck hash；selfcheck 需比对 results 全字段、独立复算 LODO/敏感性、加 known-bad 负控；运行后若任何 preflight/selfcheck 变化，记录偏差，不改 primary/参数。

### P1（建议同时改）

- 将 `p2r14_proposal.md:10` 的 `EN_RRF_B100−ZH_RRF_B100` secondary 标为“proposal draft，已被 prereg `:15` supersede（ZH 仅复现质控、不做对比）”；`proposal` 的 B50 组件不进入本轮。
- 报告结构建议：先披露/历史暴露/标签 → 依赖与样本 → 预检+负控结果 → primary 2×2 → secondary/槽位/churn → 敏感性（含 unit-level）→ LODO/CI → 限制/空式 → 不可说清单 → 文件；ZH/BM25 放 QC 单独小节/附录，避免与 primary 混排；不写“描述基线”。
- `build_p2r14_gold.py` near-dup 注释 `>=20` 与代码 `>=15` 统一，并标注“最长公共子串（N 规范化）”；`range 14` 列出但不必敏感；near-dup 敏感性 post-hoc 描述即可。
- `p2r14_prereg` 第 3 行将 Worker22/23 列为依据；本文件产出时 Worker22 未见，应在 manifest/report 如实记录审计时序，不声称审计先于 prereg 冻结。
- 不新增 ZH rerank、不新增对比、不改 B/模型/查询/翻译/阈值/池；不因新增敏感性好看而替换 primary；全报不选 best。

## 8. 不可说清单（禁词/禁句；扫描器按此扩表）

| 类别 | 不可说（肯定性使用） | 可说/替代 |
|---|---|---|
| 独立/确认 | external validation（单独）、外部验证成功、独立验证、独立复制、确认性复制、confirmatory、确认性证据、验证了 P2R-13/P2R-10、确认了方向、两个 bank 合并/合并显著/汇总 p | “旧外部 bank 探索性检验；`external_bank_exploratory_validation`；exploratory_only；与 P2R-13（P2R-10 bank）primary all@5 探索性方向同向（仅 primary）”；否定式 disclaimer 可用 |
| rerank 有效性 | reranker 有效、提升、更优、优于、显著、显著提升、证明、趋势、边际、接近显著、非劣、等效、无差异、稳健、robust、LODO 全正即稳健、机制成立、排序/选择是瓶颈已证 “提升” | “固定池/配置下 all@5 的探索性点估计 6→8（Δ+2，b=6/c=4/tie=14）；all@10 18→14（−4）；unit recall/any@5 下降；仅描述” |
| 泛化/外推 | 泛化、跨 topic 泛化、可外推到其他 bank/corpus/模型/reranker/top-k/真实用户/生产、SOTA | “只限旧 P2R-6B bank 24 queries/46 docs、EN_RRF_B100 top100、bge-reranker-base 配置；无 topic 映射” |
| 统计/空式 | 显著、p<.05、p=0.01、significant、mcnemar p=1、CI 跨 0 说明无差异、frac_positive 当后验概率、有效簇可确认、LODO 范围当 CI/p、全 tie 当无差异、选 best、把 query-level 敏感性与 unit-level 混称“全部非负” | “mcnemar_p=null/not_computed_by_design；unclustered_display/post-hoc sensitivity；effective 9<10；exploratory_only；空式标 vacuous；unit-level 为负；不选 best” |
| 竞争/对照 | 优于 BM25_only、BM25_only 是竞争基线、BM25 无效、与 P2R-7 D_B100/A2 比较、与 P2R-5 E 可比、与 P2R-13 合并、选 best、candidate 恒等=增益 | “ZH_RRF_B100 仅 P2R-7 复现质控；BM25_only 仅负控描述；两 bank 不 pool；candidate 两臂相等（23/24）护栏，非增益；HP19-A miss” |
| 语言/机制 | 纯语言因果、英文更好/中文更差、ZH_RRF 是语言控制/对照、ZH/BM25 证明语言或负控机制、翻译提高检索、跨语言对齐被证明 | “无 ZH rerank；无 EN−ZH contrast；无语言因果；BM25 仅负控；机制未证” |
| 答案层/样本 | all@5=answer accuracy/faithfulness/引用正确/完整 RAG/多跳；48 units 独立/n=48；24 query 独立 cluster 推断；doc_represented=acceptable 覆盖；candidate_all=24/24 | “quote-anchor required-unit retrieval coverage；n=24 paired；48 units 嵌套 m=2；46 docs；48 units 非独立；candidate_all=23/24” |
| 角色/人工 | DeepSeek/Hy4.1/reranker 是独立人工审计、human gold、人类校准、独立作者、author-cluster robust | “DeepSeek/Hy4.1 cross-family guardrail（非第三独立/非 human）；本地 reranker 非审计/human；`author_batch_dependence_unidentifiable`、human_blind=false、human_certified=false” |
| 截断/实现 | 估算 token 说明 0 截断、截断>0 仍解释、忽略 NaN/四舍五入、OOM 后换 batch/精度、只重复部分 pairs、无同序重复却称全量确定 | “tokenizer `truncation=False` 实测 2400 pairs；n_gt512=0（max196）；syn 960 负控；无 NaN；重复换序 max|Δ|=1.51e-6、top5 稳定；未做同序全量重复如实披露” |
| 旧结果/历史 | 旧 bank 独立/全新、旧银行只用于 decomposition、未暴露、blind=true、P2R-7 D_B100 当本轮基线、P2R-13 证实/复制 | “P2R-7 翻译/分解/检索及 D_B100=11/24、A2=12/24 结果可见；P2R-8 decomp audit Stop；P2R-13 触发可见；blind=false；两 bank 不 pool” |

## 9. 未核与限制

1. **未执行任何检索/rerank 打分/模型或 tokenizer 加载**：本文对 P2R-14 实际结果的核对均来自已落盘 raw/results/log；实际模型加载、CUDA 显存、OOM、确定性、tokenizer 模板行为仅由 raw meta/log 记录，未独立重跑验证。
2. **未重跑 bootstrap B=5000**：query/pigeonhole/node CI、denom、frac_positive 读自 results，未独立重算 5000 次；LODO min/max 已独立复算，但全量 46 条未在 JSON 中，无法逐条核（仅核 n=46、n_rem 分布、min/max）。
3. **未运行现有 selfcheck/扫描器**：静态阅读代码；`p2r14_selfcheck.py` 的 protected null、硬编码期望、scanner 范围问题按代码判定；实际 `p2r14_selfcheck.json` 读自文件。未验证报告 `:20` 声称的“报告扫描负控全部通过”。
4. **模型/MiniLM**：bge-reranker-base 四文件 hash 实测匹配；MiniLM snapshot 目录存在，但未逐文件核对外部已知 hash，也未验证其加载；raw 记录 MiniLM tokens 12/124/191、>256=0。
5. **环境**：raw meta 记录 `python 3.11.9`、`unicodedata 14.0.0`；`p2r14_gold_units.json` 记录 `unicode_version 16.0.0`（Python 3.14）；rerank 脚本不调用 `definitions_v3.N`，但 metrics/gold 依赖 N；需在 manifest 记录 metrics/gold 环境并说明 raw Python 3.11/Unicode 14 的原因；未验证是否影响任何 N 依赖步骤。
6. **历史暴露**：P2R-7/P2R-8/P2R-13 事实读自既有报告/JSON；P2R-7 D_B100 11/24、A2 12/24 已核对 corrected JSON/report；P2R-8 为 decomp audit Stop；P2R-10 报告仅 bank 构建，无 rerank 结果。
7. **时序**：prereg 标称“打分前”，但本审计启动时未见 prereg/scripts；主流程 21:45–21:49 落盘全部产物；无法独立证明 prereg/hash 在打分前冻结（仅 mtime 支持）；selfcheck 于 21:48 在结果后创建且硬编码期望；这些应作为时序/事后偏差如实披露，不能回填成前瞻。
8. **报告/manifest 正在变化**：`p2r14_report.md`、`p2r14_manifest.json` 在审计中 21:49 出现，manifest 当时把 Worker22/23 标 missing，且有重复条目；若之后被修改，本文引用以 sha/mtime 为准，需重新核对。
9. **未做的分析**：未核 all@10 全部敏感性、未核 full 46 LODO 逐条、未核每个 bootstrap 路径；未审 `worker_p2r14_design_audit.md`（未见）；未审 P2R-14 之外任何线。

## 10. ≤500 字摘要

Worker23 审计：旧 bank/gold 48/48、1-based 0/48、DB 330/1524、overlap 0 已核。可作 external_bank_exploratory_validation，禁称 external validation/独立/确认/泛化；须披露 P2R-7 含检索 D_B100=11/24、P2R-8 Stop、blind=false、无 topic。唯一 primary 合格；ZH 仅质控 24/24；BM25 仅负控。实际 all@5 6→8（+2,b6/c4）、all@10 18→14（−4）、exclude_HP03 +1、LODO 4.35..13.04、effective<10、candidate 23/24（HP19-A miss）；仅 primary 点估计，不可称整体同向/稳健。P0：selfcheck hash null 当通过；gold_1based 应 0/48；checks 硬编码；扫描器未扫报告；补 LODO 全 46、all10 敏感性；用“与 P2R-13（P2R-10 bank）primary 同向”。
