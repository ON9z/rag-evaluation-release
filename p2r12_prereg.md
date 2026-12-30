# P2R-12 预注册：P2R-10 frozen bank 上「已审计英文翻译 query vs 中文原 query」的 dense 表征对比（same-bank exploratory follow-up；2026-12-27）

> 依据：`advisor_reply_p2r12.md`（DeepSeek v4 flash）、`worker_p2r12_stats_audit.md`（Worker19）、`worker_p2r12_design_audit.md`（Worker18，若后续有修订以该文件为准）。**本文件在任何 P2R-12 检索/评分前写定**；不修改 `p2r10_bank.json`、`p2r11_gold_units.json`、`p2r11_queries_en.json`、`p2r11_retrieval_raw.json`、`p2r11_retrieval_results.json`、definitions v3 / metric registry v3。**`confirmatory_supported=0`；`inference_status=exploratory_only`。**

## 0. 机器可读标签与披露（顶层/报告必须带）
- `design_label = "same_bank_exploratory_followup"`
- `design_origin = "post_hoc_after_p2r11_results_and_old_pilot"`
- `researcher_df = "unaccounted_post_hoc_design_selection"`
- `p2r11_baseline_reused = true`；`bank = "p2r10_bank.json"`；`bank_sha256 = "310ee0b0…e64dc87"`
- `inference_status = "exploratory_only"`；`mcnemar_p = null`；`mcnemar_reason = "not_computed_by_design"`；`confirmatory_supported = 0`
- **同 bank 复用披露**：P2R-11 与本轮都使用同一 P2R-10 bank（24 queries / 48 units / 43 unique docs / 13 topics / 19 doc-connected components；5 shared docs / 10 queries；4 对共享 acceptable chunks / 8 queries；HQ10-HQ21 同 doc 同 chunk、quote N-LCS=30）。P2R-12 的 `ZH_RRF_B100` = P2R-11 D_B100（重算并逐位复核）。P2R-11 与 P2R-12 是两个不同问题，并列报告，不互相验证；任何 P2R-12 结果不得写成对 P2R-11/pilot 的验证。
- **旧 pilot 披露**：`p2r12_pilot_old_final24_dense_lang.json`（sha `435a7169c41e76237dd78e9045d965c946e495049fdb670bca22c906643c6ad6`；由 `p2r12_pilot_old_final24.py` sha `013dbc759e6eba94284580b199fa1c0022e371d7f4b82ef81a9620303db88ef0` 生成，含 DB/queries/model hash；旧 DB `rag_p2_arxiv_bge.db`、旧 `p2r3_final24.json`、旧 `p2r5_queries_en.json`，pids RPxx）只作假设生成：ZH dense all@5 0/24、all@10 4/24、candidate@50 14/24、any@5 11/24 → EN dense 1/24、6/24、17/24、17/24。旧 pilot 与 P2R-10 bank 不同、不可并入、不可合并检验、不可用于选翻译/选臂/选 primary；它已被看见，故本预注册不是相对 P2R-11/pilot 的盲预注册。
- **角色**：DeepSeek = bank author + translator + decomp fidelity/leak auditor（translation_full audit 24/24 critical 0/noncritical 0 由 Hy4.1 做；decomp leakage 0/24 是另一审计）；Hy4.1 = bank clean gate + decomp generator + translation auditor；cross-family guardrail，非第三独立家族、非 human gold；`author_batch_dependence_unidentifiable`；`human_blind=false`；`human_certified=false`。

## 1. 唯一 primary 与可解释边界
- **primary_family = {F1}**：`EN_RRF_B100 − ZH_RRF_B100` on `all_required_units@5;B=100`（n=24；paired）。
- 实际干预：固定 P2R-10 bank、同一 MiniLM snapshot `e8f8c211…`（max_seq_length=256、tokenizer model_max_length=256）、同一 1241-chunk 索引（chunk=`heading+"\n"+text`）、同一 RRF k=60/top100 预算（dense100 + BM25 100 = 200 raw）、同一英文 BM25 列表（同一 `text_en`、同一 tokenizer/k1/b/score>0/tie）；仅把 dense 查询文本从中文原 query（`text_zh`）换为已审计英文翻译 query（`text_en`）。
- 可解释边界：**只能称「已审计英文翻译 query vs 中文原 query 的 dense 表征对比」**。翻译文本措辞/长度、翻译/审计选择、语言-语料匹配（英文 query 对英文语料；EN 臂 dense 与 BM25 同文本，ZH 臂跨语料）、MiniLM 中英 tokenization、same-bank 复用均为混杂；不得写纯语言因果、English better、translation improves、独立验证、confirmatory、可泛化。
- 不做：A2/分解、BM25 参数、RRF k/权重/深度网格、BGE-M3、其他 reranker、answer generation、换 bank、换翻译、换 query 或重译。**不设 reranker 臂**（按 Worker19/advisor：保持最小多重性；本轮只做主对比与对照）。

## 2. 预注册 family / contrast registry（全部报告，不择优，无 p）
| family ID | contrast（sign = arm − ref） | role | 指标/池 | 备注 |
|---|---|---|---|---|
| `F0_P2R11_same_bank` | P2R-11 全部已报告 contrast（只读复述） | 旧 family（并列展示，不进本轮推断） | 见 `p2r11_retrieval_results.json` | 不覆盖；两个问题不同 |
| `F1_P2R12_primary` | `EN_RRF_B100 − ZH_RRF_B100` | **primary（唯一）** | `all_required_units@5;B=100` | |
| `F2a_P2R12_components` | `EN_dense_B50 − ZH_dense_B50` | secondary_component | dense-only `;denseB=50`：all@5/all@10/any@5/candidate_all@50/doc_covered | 单组件对照；dense 不是 RRF |
| `F2b_P2R12_operational` | `EN_RRF_B50 − ZH_RRF_B50`（ZH_RRF_B50 = D_B50） | operational_secondary | `all_required_units@5;B=50` | B50/B100 非前缀；全报 |
| `B0_P2R12_BM25_only` | BM25-only 单臂（两臂共享同一列表） | descriptive_baseline | `;BM25B=100` 的 all@5/all@10/any@5/candidate_all@100 等 | 非 contrast，无检验 |
| `B1_P2R12_dense_components` | ZH_dense_B50 / EN_dense_B50 单臂数值 | descriptive | `;denseB=50` | 与 F2a 同数据，全报 |
| `S_P2R12_sensitivity` | shared/near-dup/nearest-old 分层与排除、逐 topic、LODO 等 | posthoc_exploratory_sensitivity | 见 §5 | 不得替代 primary |

- 无 p 值/McNemar/推断性检验：所有 contrast 的 `mcnemar_p=null`；无 Holm/BH（不做推断）；全部预注册 contrast 全报，包括全 tie/反向；不得事后加 arm/改 role/选 best 臂或 depth。
- 臂/池标签：`ZH_RRF_B100`、`EN_RRF_B100`（`;B=100`：dense100+BM25 100→RRF k60 top100）；`ZH_RRF_B50`、`EN_RRF_B50`（`;B=50`：各自 dense top50（dense top100 的前 50）+ 共享 bm25 top50（bm25 top100 的前 50）→ RRF k60 top50；**禁止用 RRF_B100[:50] 代替**，已证 D_B100[:50]≠D_B50 24/24）；`ZH_dense_B50`、`EN_dense_B50`（`;denseB=50`）；`BM25_only_B100`（`;BM25B=100`）。不得把 dense/BM25 池称 `;B=100`；不得给 B50 套 B100 标签。

## 3. 数据/冻结资产与预检（fail-closed；运行前重算并落盘）
- 资产：`p2r10_bank.json` sha `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87`；`p2r11_gold_units.json` sha `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c`；`p2r11_queries_en.json` sha `899fee5bc859ab3f4ca4ac95ef7e3901928471b6a01aad684eb48fe60459149a`；`p2r11_retrieval_raw.json` sha `0189e5033ece601dd5e13439c6f4cfc94f28b267de88f07330db3481c243f3ad`；`rag_p2_arxiv_ext_bge_b.db` sha `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f`；MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`（tokenizer.json sha `2c3387be…`）。
- 定义/归一化：gold/acceptable 读 Python 3.14（Unicode 16.0.0）生成的 `p2r11_gold_units.json`（48/48；每 unit 恰 1；A_doc≠B_doc 24/24）；检索在 Python 3.11.9（transformers 环境，Unicode 14）运行且不调用 `definitions_v3.N`；指标/统计在 Python 3.14 运行。两个版本写入 manifest。
- **C01 资产/结构**：上述 sha 逐项校验；bank 24 queries/48 units/43 docs/13 topics/19 components/5 shared docs/4 shared chunks/44 distinct acceptable chunks；任一不符 Stop。
- **C02 ZH_RRF 重算复核（新算，不读 raw 自比）**：用 MiniLM 中文 query 重新 encode + BM25(`text_en`) 重算 + RRF k60；`ZH_RRF_B100` 的 top100 全列表（不是只 top5/10/50）与 `p2r11_retrieval_raw.json` 的 `D_B100` **24/24 逐位一致**；`ZH_RRF_B50` 的 top50 全列表与 raw `D_B50` 24/24 逐位一致；`ZH_dense` top100 与 raw `full.dense_top100` 24/24；BM25 重算 top100 与 raw `full.bm25_100` 24/24。任一不符 Stop。
- **C03 共享 BM25 同一性**：EN/ZH 两臂必须用同一 `text_en`、同一 tokenizer/STOP/k1=1.5/b=0.75、同一 BM25 top100 列表；逐 query 断言 `bm25_en == bm25_zh == raw.full.bm25_100`（24/24）；负控：用 `text_zh` 调 BM25 必须在 ≥1 query 上产生不同列表（否则 Stop/证明输入错误）；记录实际 BM25 长度（应为 100）。
- **C04 EN/ZH dense 处理施加**：同一 chunk embedding 矩阵（同一 MiniLM/256/`heading+"\n"+text`，chunk 文本不改）；ZH query embedding 由 `text_zh`、EN 由 `text_en` 分别 encode；`ZH_dense` 复算=raw `full.dense_top100` 24/24；断言 `EN_dense != ZH_dense` 至少 1 query（报告相同条数；全同则 Stop）；断言 `EN_RRF_B100 != ZH_RRF_B100` 至少 1 query；记录 query token 长度（中/英）与 truncation=0（query length <256）。
- **C05 RRF/池**：RRF k=60、tie `(-score, chunk_id)`；D_B100/D_B50 分别计算（`D_B100[:50] != D_B50` 报 24/24，不能互作前缀）；每 arm 记录 dense/BM25 实际长度、RRF 唯一池长度、top5/10/50/100 列表长度=5/10/50/100、unique、id∈[0,1240]；无 fill。
- **C06 MiniLM/截断**：`mini.max_seq_length == 256 == mini.tokenizer.model_max_length` 运行前断言；ext 1241 chunk token min/med/max = 10/127/189、>256=0（记录）；强制 `HF_HUB_OFFLINE=1`、`TRANSFORMERS_OFFLINE=1`、`local_files_only=True`；不加载 BGE tokenizer/reranker；device=cuda、float32、normalize、batch 同 P2R-11。
- **C07 缓存/命名空间/受保护文件**：P2R-12 输出只写 `p2r12_*`；不覆盖任何 `p2r11_*`；**不得运行 `eval_p2r11_retrieval.py` 或 `eval_p2r5_crosslingual.py`**（会覆盖旧结果）；运行前后校验受保护文件 sha 不变：`p2r10_bank.json`、`p2r11_gold_units.json`、`p2r11_queries_en.json`、`p2r11_audit_results.json`（sha `bb210b55…`）、`p2r11_retrieval_raw.json`、`p2r11_retrieval_results.json`、`p2r5_retrieval_results.json`、`rag_p2_arxiv_ext_bge_b.db`、`rag_p2_arxiv_bge.db`、`definitions_v3.py`；所有 hash/seed/env 写 manifest。
- **C08–C13 自检**：bootstrap 固定 seed 跨进程一致、换 seed 在非零合成向量上数值变化、真实数据全零报 `all_zero`；doc two-way 随机分母与 `zero_weight_draws`/`denom_min_med_max` 报出；LODO doc 43/topic 13 完整（doc n_rem∈{22,23}；topic n_rem∈{20..23}）与 sign_flip/hit_zero；报告标签/禁词扫描（注入坏样本必红；缺 `confirmatory_supported=0` 必红）；registry contrast/endpoint 齐全（缺一或事后加 arm 必红）；指标标签 `definition_version/name/k/B或池` 齐全。

## 4. 指标（definitions v3 `rag-def-v3-20261224`；全部 exploratory_only）
- Primary：`all_required_units@5;B=100`（ZH/EN RRF B100）。
- Secondary：all@10（各池）、unit_recall_micro@5/macro@5（m=2 全 24，数值相等，说明 48 units 不是独立 n）、any_unit@5、doc_represented@5、`candidate_all_units@100;B=100`（RRF B100、BM25-only B100）、`candidate_all_units@50;B=50`（B50 臂）、`candidate_all_units@50;denseB=50`（dense-only）、`candidate_unit_recall_micro/macro`、`doc_coverage@pool`（两 gold docs 是否各有 ≥1 chunk 进入该候选池；标签随池）、`unit_first_rank@top50` 与 `unit_first_rank@top100` 分列（None 报数；不与 top50 混写）、`top5_unique_docs`、`repeat_slot_rate`、`gold_acceptable_slots`、`non_gold_doc_slots`、dense/BM25 实际长度、query token 长度。
- 连续指标（recall 等）只报配对均值差/逐 query 差；2×2 只用于二值指标（all@5、all@10、any@5、doc_represented@5、candidate_all 等）。

## 5. 统计（`stats_version=rag-stats-v3.1-20261224`；n=24 描述性；无 p/检验）
- 依赖必报：n=24、48 units（嵌套）、43 unique docs/48 slots、5 reused（max 2，38 single）、endpoint A unique 22/B unique 24/overlap 3、13 topics（4,4,3,2,2,2,1×7）、19 doc-connected components、44 distinct acceptable chunks、5 shared docs/10 queries、4 shared chunk pairs/8 queries、HQ10/HQ21（同 doc 2507.05248、同 chunk 664、topic 12、quote N-LCS=30、次高 14/13/12/11）、nearest-old 层（bank docs 26/43≥.85、2/43≥.90；pairs touch≥.85 18/24、both≥.85 10/24、touch≥.90 2/24、touch≥.80 24/24、both≥.80 22/24）。
- 每个 contrast：2×2 `a,b,c,d,b_queries,c_queries,tie,delta_pp,per_query_delta`；`mcnemar_p=null (not_computed_by_design)`。
- query bootstrap：B=5000、seed=20261241、24 有放回、percentile `int(q*(B-1))`；标 `unclustered_display`；全零标 `all_zero`（空式，不是稳健证据）。
- doc two-way pigeonhole（post-hoc）：support = union 43 docs；W_A、W_B 各 43 次 iid 有放回；`Δ* = Σ_q W_A(A_q)W_B(B_q)d_q / Σ_q W_A(A_q)W_B(B_q)`；禁止固定 /24 或 /43；报 weighted_diff_pp、ci95_pp、frac_positive（非后验概率）、zero_weight_draws、denom_min_med_max、B=5000、seed。
- node single-weight（post-hoc）：每 physical doc 一个 W(d)（43 次 iid 有放回，A/B 共享），pair 权重 W(A)W(B)；同公式/seed/B。
- topic cluster bootstrap（post-hoc）：13 topics 有放回抽 13 个，cluster 权重 W_t；`Δ*=Σ_t W_t Σ_{q∈Q_t} d_q / Σ_t W_t |Q_t|`；报 cluster_sizes、frac_positive、seed、B。
- LODO：doc 43 个（drop 使用该 doc 的 query；n_rem=22/23）、topic 13 个（drop 该 topic 全部 query；n_rem=20..23）；报 min/max（带 id,n_rem）、sign_flip（含 Δ0=0 时非零变号与 hit_zero）；LODO 是范围不是 CI/p。
- discordant：b/c queries（pid,A_doc,B_doc,topic）、unique docs、doc 图连通分量、discordant topic components、shared docs/chunks、near-dup；`effective_clusters=min(doc_components,topic_components)`；<10 标 `exploratory_only`；≥10 也仍 exploratory_only（same-bank/无 p/researcher df）。
- **必做敏感性**（全部 post-hoc；不得替代 F1）：
  - shared/near-dup：排除全部 shared-doc queries（10→n=14）；排除 shared-chunk queries（8→n=16）；leave-one-shared-doc-out 5 个（n=22）；drop HQ10（23）、drop HQ21（23）、drop both（22）；leave-one-shared-chunk-pair-out 4 个（n=22）。
  - nearest-old 分层/排除（阈值固定）：touch≥.85（18）、not touch≥.85（6）；both≥.85（10）、not both≥.85（14）；touch≥.90（2）、not touch≥.90（22）；exclude touch≥.85（剩 6）、exclude both≥.85（剩 14）、exclude touch≥.90（剩 22）、exclude both≥.80（剩 2）、exclude touch≥.80（剩 0，空式→不可评估）。
  - per-topic 13 行表（各臂 all@5/all@10 计数、contrast delta、shared/near-dup flags；7 singleton 不作 topic 推断）。
  - 各敏感性中所有 registry contrast 的 b/c/tie/Δ 全报；不做层间检验。

## 6. Stop 线（任一触发即停，不换配置重跑择优）
- 任一 C01–C06/C08–C13 失败；ZH_RRF 重算与 P2R-11 raw 不全 100 位一致；BM25 列表不一致；EN dense 处理未施加（全同）或 EN_RRF 与 ZH_RRF 全同；MiniLM 256 断言失败；gold/结构不符；hash/seed/model/环境漂移未记录；输出覆盖 P2R-11；日志不完整；实现偏离未记录；任何事后改翻译/查询/阈值/臂/primary/role；尝试加载 BGE/reranker/联网。
- 若 Stop：如实记录停点与原因，不补样/不换翻译/不换模型/不重跑挑选。

## 7. 不能说的话
- 不能称独立验证、独立复现、confirmatory、确认性证据、验证了 P2R-11/pilot/假设；不能称纯语言因果/English better/中文更差/翻译提高检索；不能外推到 255 docs/20 topics/1738 pairs/其他模型/其他翻译/真实用户/生产/SOTA；不能使用推断性 p/显著/趋势/边际/接近显著/非劣/等效/无差异（由 null p 或全 tie 得出）；不能把 `all@5` 当 answer accuracy/faithfulness/完整 RAG 有效；不能把 48 units 当独立 n；不能把 effective clusters/CI/LODO range 当确认性；不能把旧 pilot 当本轮结果或合并；不能把 Hy4.1 称为独立人工审计；不能把 `audit_leak 0` 当 translation 通过（decomp leakage 与 translation audit 是两项）；不能选 best arm/depth/metric；`confirmatory_supported=0`。
