# P2R-12 报告：P2R-10 frozen bank 上「已审计英文翻译 query vs 中文原 query」的 dense 表征对比（same-bank exploratory follow-up；2026-12-27）

> 预注册 `p2r12_prereg.md`；顾问 `advisor_reply_p2r12.md`；Worker18 `worker_p2r12_design_audit.md`；Worker19 `worker_p2r12_stats_audit.md`。结果：`p2r12_retrieval_raw.json`、`p2r12_retrieval_results.json`、`p2r12_selfcheck.json`。
> 订正（2026-12-27）：F1 Δ=+1/24 对应 +4.17pp（原表误写 +8.33pp）；JSON 为 4.17。
> **机器可读标签**：`design_label=same_bank_exploratory_followup`；`design_origin=post_hoc_after_p2r11_results_and_old_pilot`；`researcher_df=unaccounted_post_hoc_design_selection`；`p2r11_baseline_reused=true`；`inference_status=exploratory_only`；`mcnemar_p=null`（`not_computed_by_design`）；`confirmatory_supported=0`。

## 1. 披露与边界（先读）
- **同 bank 复用**：本轮与 P2R-11 使用同一 `p2r10_bank.json`（24 queries / 48 units / 43 unique docs / 13 topics / 19 doc-connected components；5 shared docs/10 queries；4 对共享 acceptable chunks/8 queries；HQ10-HQ21 同 doc 同 chunk、quote N-LCS=30）。`ZH_RRF_B100` 即 P2R-11 D_B100（本轮新算重算并 24/24 逐位复核）；P2R-11 与 P2R-12 是两个不同问题，并列报告、不互相验证；P2R-12 不是独立验证。
- **旧 pilot 仅假设生成**：`p2r12_pilot_old_final24_dense_lang.json`（sha `435a7169…`；脚本 `p2r12_pilot_old_final24.py` sha `013dbc75…`；旧 DB/旧 final24 RPxx，n=24）显示 ZH dense all@5 0、all@10 4、cand@50 14、any@5 11 → EN dense 1、6、17、17。pilot 与 P2R-10 bank 不同、不可并入/合并检验/用于选翻译或臂；它已被看见，故本轮不是相对 P2R-11/pilot 的盲预注册；researcher df 未受控。
- **可解释边界**：实际干预是在固定 bank、固定 MiniLM snapshot `e8f8c211…`（256/256）、同一 1241-chunk 索引、同一 RRF k=60/同预算 200 raw、同一英文 BM25 列表下，把 dense 查询文本从中文原 query 换为已审计英文翻译 query。**只能称「已审计英文翻译 query vs 中文原 query 的 dense 表征对比」**；翻译措辞/长度、翻译/审计选择、语言-语料匹配（EN 臂 dense 与 BM25 同文本，ZH 臂跨语料）、MiniLM 中英 tokenization、same-bank 复用均为混杂；不得称纯语言因果、English better、translation improves、独立验证或可泛化。
- **角色**：DeepSeek = bank author + translator + decomp fidelity/leak auditor；Hy4.1 = bank clean gate + decomp generator + translation auditor（trans_full 24/24 critical 0/noncritical 0；decomp leakage 0/24 是另一项审计，不等同 translation 审计）；cross-family guardrail，非第三独立家族、非 human gold；`author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`。
- **本轮无 reranker 臂**（按 advisor/Worker19 最小多重性）：不做 BGE reranker、不做分解、不换翻译、不调 BM25/RRF、不换 bank。

## 2. 预检与流程（全部通过，无 Stop）
- 受保护文件运行前后 sha 不变（bank `310ee0b0…`、gold `8d888976…`、queries_en `899fee5b…`、p2r11 raw `0189e503…`、p2r11 audit `bb210b55…`、p2r11 results、p2r5 results、ext/old DB、definitions_v3.py）；输出只写 `p2r12_*`；未运行 `eval_p2r11_retrieval.py`/`eval_p2r5_crosslingual.py`。
- **C01 资产/结构**：24/48/43/13/19/5 shared docs/4 shared chunks/44 distinct acceptable chunks 全部核对；gold 48/48、1-based 负控 0/48、heading 争议 HQ09-B 903 已记。
- **C02 ZH 重算（新算）**：新 MiniLM 编码 + BM25 + RRF 重算；`ZH_RRF_B100` 全 100 位与 P2R-11 raw `D_B100` **24/24 逐位一致**；`ZH_RRF_B50` 全 50 位与 raw `D_B50` **24/24**；`dense_zh_top100` 与 raw `full.dense_top100` **24/24**；BM25 重算与 raw `full.bm25_100` **24/24**。
- **C03 共享 BM25**：EN/ZH 两臂用同一 `text_en`、同一 tokenizer/STOP/k1=1.5/b=0.75、同一 BM25 top100 列表；逐 query 相同；负控：用中文原 query 调 BM25 在 **24/24** query 上列表不同。
- **C04 EN/ZH dense 处理施加**：同一 chunk embedding 矩阵；ZH/EN query 分别 encode；`EN_dense != ZH_dense` **24/24**、`EN_RRF != ZH_RRF` **24/24**；query token 中英均 <256、无截断。
- **C05/C06**：MiniLM snapshot 离线加载，`max_seq_length=256` 且 `tokenizer.model_max_length=256`；ext 1241 chunk token min/med/max=10/127/189，>128=597、>256=0；`B100[:50] != B50` 在 **24/24** query 成立（B50 独立按 dense50+BM25 50 计算）；负控 RRF k=61 在 14/24 query 改变 raw `D_B100`。
- **C08–C13**：`p2r12_selfcheck.json` 独立重算 F1/F2a/F2b、BM25-only 与 arm 计数一致；bootstrap 同 seed 跨调用一致、换 seed 在合成非零向量变化；报告禁词扫描负控（注入坏样本必红）通过；所有 contrast `mcnemar_p=null`；全部预注册 contrast 均报。

## 3. 臂结果（n=24，48 units 嵌套，43 docs，13 topics）

| arm | 池标签 | all@5 | all@10 | unit recall micro@5 | any@5 | doc_repr@5 | candidate_all | doc_coverage | top5_unique_docs mean |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ZH_RRF_B100 | `;B=100` | 5/24 | 15/24 | 56.25% | 22/24 | 18/24 | 24/24 | 24/24 | 2.333 |
| EN_RRF_B100 | `;B=100` | **6/24** | 16/24 | 54.17% | 20/24 | 18/24 | 24/24 | 24/24 | 2.250 |
| ZH_RRF_B50 | `;B=50` | 5/24 | 14/24 | 56.25% | 22/24 | 18/24 | 23/24 | 24/24 | 2.333 |
| EN_RRF_B50 | `;B=50` | 6/24 | 16/24 | 54.17% | 20/24 | 18/24 | 22/24 | 24/24 | 2.250 |
| ZH_dense_B50 | `;denseB=50` | 3/24 | 9/24 | 45.83% | 19/24 | 14/24 | 18/24 | 23/24 | 2.417 |
| EN_dense_B50 | `;denseB=50` | 2/24 | 12/24 | 45.83% | 20/24 | 14/24 | 22/24 | 24/24 | 2.417 |
| BM25_only_B100 | `;BM25B=100` | 7/24 | 15/24 | 56.25% | 20/24 | 15/24 | 23/24 | 24/24 | 2.292 |

- 所有臂 `unit_recall_micro@5 = macro@5`（每 query m=2；48 units 不是 n=48）。
- `unit_first_rank@top50` None 数：ZH_RRF_B100 2、EN_RRF_B100 1、ZH_RRF_B50 1、EN_RRF_B50 2、ZH_dense_B50 6、EN_dense_B50 2、BM25_only 1；`unit_first_rank@top100`（仅 100 池）None 数：ZH_RRF_B100 0、EN_RRF_B100 0、BM25_only 1。
- 候选池：ZH/EN RRF B100 的 candidate_all=24/24、candidate recall=100%、doc_coverage=24/24；B50 为 23 vs 22（candidate recall 97.92% vs 95.83%）；dense B50 EN 的候选覆盖高于 ZH（22 vs 18，candidate recall 95.83% vs 87.5%，doc_coverage 24 vs 23）。
- 描述性基线：BM25-only B100 all@5 7/24、all@10 15/24、candidate_all 23/24；本轮不据此选 best 或作对比推断。

## 4. 预注册 family / contrasts（all@5 为主；全量见 JSON）

| contrast | role | arm vs ref | a,b,c,d | tie | Δ | b (gained) / c (lost) | query bootstrap CI (unclustered_display) | doc two-way pigeonhole CI (post-hoc) | LODO doc range | effective clusters |
|---|---|---|---:|---:|---:|---|---|---|---|---:|
| **F1** EN_RRF_B100 vs ZH_RRF_B100 | **primary** | 6 vs 5 | 4,2,1,17 | 21 | **+1/24 (+4.17pp)** | +HQ13,+HQ25 / −HQ06 | [−8.33, 16.67] | [−20.00, 33.33]（weighted 4.14） | doc [0.00 (n=23) .. 8.70 (n=23)]；hit_zero=true | 3 (<10) |
| F2a EN_dense_B50 vs ZH_dense_B50 | secondary_component | 2 vs 3 | 1,1,2,20 | 21 | −1/24 (−4.17pp) | +HQ15 / −HQ03,−HQ27 | [−16.67, 8.33] | [−30.00, 20.83]（weighted −3.97） | doc [−9.09 (n=22) .. 0.00 (n=23)]；hit_zero=true | 3 |
| F2b EN_RRF_B50 vs ZH_RRF_B50 | operational_secondary | 6 vs 5 | 4,2,1,17 | 21 | +1/24 | +HQ13,+HQ25 / −HQ06 | [−8.33, 16.67] | [−20.00, 33.33] | 同 F1 | 3 |

- F1 node single-weight CI [−19.35, 31.58]，topic cluster CI [−8.33, 20.00]；discordant 3 queries（HQ13/HQ25 增、HQ06 减），discordant unique docs 6、doc components 3、topic components 3、无 shared doc/chunk/near-dup；所有 CI 跨 0，LODO 触 0，effective clusters=3 → `exploratory_only`。
- F1 all@10：16 vs 15，Δ+1（b=1 HQ14，c=0，tie=23）；LODO doc [0.00..4.55]，topic [0.00..5.00]，hit_zero=true，effective clusters=1。
- F2a all@10：12 vs 9，Δ+3（b=3 HQ06,HQ11,HQ13，c=0，tie=21）；LODO doc [8.70..13.64]、topic [8.70..15.00]，无触 0/无变号，但 effective clusters=3 且 same-bank；仅描述。
- F2b all@10：16 vs 14，Δ+2（b=2 HQ14,HQ19，c=0，tie=22）；LODO [4.35..9.09]（topic [4.35..10.00]），effective clusters=2。
- 解读限制：F1 仅 1 条净增（2 增 1 减）；不能写语言效应/翻译提高/独立验证；仅能报“该固定翻译文本下的 dense 表征对比”的 paired 描述。

## 5. 预注册敏感性（全部 post-hoc/exploratory；不得替代 F1）
- **shared/near-dup**：F1 在所有主要排除下 Δ=+1（排除全部 shared-doc queries n=14：4 vs 3；排除 shared-chunk n=16：4 vs 3；leave-one-shared-doc-out 5 个均 +1；leave-one-shared-chunk-pair-out 4 个均 +1；drop HQ10/HQ21/两者均 +1）；F1 discordant 均不涉及 shared doc/chunk/near-dup。
- **nearest-old 分层/排除**（阈值固定）：F1 stratum touch≥.85（18 条）4 vs 4（Δ0，b/c=1/1）；not touch≥.85（6 条）2 vs 1（Δ+1，b/c=1/0）；exclude touch≥.85（剩 6）2 vs 1（+1）；both≥.85（10 条）3 vs 3（0）；not both≥.85（14 条）3 vs 2（+1）；touch≥.90（2 条）1 vs 1（0）；exclude touch≥.90（22 条）+1；exclude both≥.80（2 条）0 vs 0；exclude touch≥.80 剩 0（空式，不可评估）。→ F1 的净 +1 位于低相似 6 条层，而高相似 18 条为 0；不得把高相似层结果外推，也不得忽略该分层。
- **F2a**：all@5 在 touch≥.85 层为 1 vs 3（−2），低相似层 1 vs 0（+1）；排除 shared doc n=14 为 0 vs 2（−2）；排除 touch≥.90 为 2 vs 2（0）；其余多为 −1；all@10 在 touch≥.85 为? 仅见 JSON 全量表；汇总 all@10 +3 但 n 小。
- **F2b**：分层模式与 F1 同（all@5）；all@10 在排除 shared 后等仍 +1/+2；全量表在 `p2r12_retrieval_results.json.sensitivities`。
- **per-topic**：F1 +1 topic12（HQ25）、+1 topic17（HQ13）、−1 topic4（HQ06），其余 10 个 topic Δ0；F2a +1 topic1（HQ15）、−1 topic7（HQ03）、−1 topic13（HQ27），其余 0；7 个 singleton 只单列，不作 topic 推断。
- 明细与全部 b/c/tie 见 `p2r12_retrieval_results.json.sensitivities` / `per_topic`。

## 6. 结论与不能说
- 在 P2R-10 frozen bank 上，固定 MiniLM(256)、同一英文 BM25 列表与 RRF(k=60,B=100)，把 dense 查询文本从中文原 query 换为已审计英文翻译 query：F1 `all_required_units@5;B=100` 从 5/24 变为 6/24（Δ+1，b=2/c=1/tie=21），all@10 15→16；但 LODO 触 0、effective clusters=3、CI 跨 0、same-bank/翻译混杂/researcher df 未受控，**只能作为 same-bank exploratory follow-up 的描述性结果**。
- 单组件 dense B50：EN all@5 2 vs ZH 3（−1），但 candidate_all 22 vs 18、all@10 12 vs 9（+3）；说明 dense 候选覆盖与 top5 覆盖不是同一量；该分层结果同样仅描述。BM25-only B100 all@5 7/24 高于两 RRF 臂（描述性，不作选型结论）。
- 不得说：独立验证/独立复现/confirmatory/确认性证据/验证了 P2R-11/pilot/假设；纯语言因果/English better/中文更差/翻译提高检索；外推到 255 docs/20 topics/1738 pairs/其他模型/其他翻译/真实用户/生产/SOTA；任何推断性 p/显著/趋势/边际/接近显著/非劣/等效/无差异；把 all@5 当 answer accuracy/faithfulness；把 48 units 当独立 n；把 effective clusters/LODO/CI 当确认性；把旧 pilot 当本轮结果或合并；把 Hy4.1 当独立人工审计；把 decomp leakage 0 当 translation 审计；选 best arm/depth/metric；`confirmatory_supported=0`。
