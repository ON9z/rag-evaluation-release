# P2R-16 独立统计/声明审计（Worker27；静态审计）

> 日期：2026-12-28（本次审计时点 02:28；`p2r16_prereg.md` 02:25，`p2r16_gold_units.json` / `p2r16_translation_prompt.md` 02:26）。
> 范围：只读审计 `p2r16_proposal.md`、`p2r16_prereg.md`、`advisor_reply_p2r16.md`、`p2r16_gold_units.json`、`p2r16_translation_prompt.md`、`build_p2r16_gold.py`、`build_p2r16_trans_prompt.py`、`p2r10_pilot_validation.json`、`p2r10_semantic_audit_results.json`、`p2r10_bank.json`、`p2r10_bank_checks.json`、`p2r10_prereg.md`、`p2r15_prereg.md`、`p2r15_report.md`、`p2r15_fusion_results.json`、`definitions_spec.md §8`、`metric_registry.md §5`、`p2r9b_ext_docs.json`、`rag_p2_arxiv_ext_bge_b.db`（仅静态 SQLite 读取）、既有 manifest。
> **本审计未运行任何检索/翻译/rerank/模型；仅做 JSON/SQLite 读取、hash 与算术复算；未改任何旧文件；未写任何 P2R-16 结果。**
> 当前状态：`p2r16_translation_reply.md`、翻译审计 reply、raw/results/selfcheck/manifest **均不存在**；`worker_p2r16_design_audit.md`（Worker26）**未见，未核**。故 C02–C05 尚未执行，本审计只核预注册文本与 C01 静态部分；未核实项逐条标「未核」。

## 0. 结论（先读）

1. **定位、hierarchy 与主要统计口径基本正确，支持继续，但跑前必须补齐 P0×3 与若干 P1**。定位为 `heldout_query_checkpoint_n8`（非独立验证/非确认；`blind_to_trigger_evidence=false`；`confirmatory_supported=0`；`inference_status=exploratory_only`）；F1 primary `FUSE−BASE all@5;B=100`、F2 secondary `FUSE−RERANK all@5/all@10`、F3 secondary `FUSE−BASE all@10`、F4 三臂描述、全报不择优、无 p、无 bootstrap/CI/LODO/topic 推断、两 bank 只并列不合并——与 `advisor_reply_p2r16.md` 一致，**不建议改 primary**。
2. **P0-1（披露/字段缺口，必须先改）**：`p2r16_prereg.md:7` 与 `p2r16_gold_units.json` 只披露 `1 doc overlap（arxiv:2509.14297）`。本次实测：**同 1 doc、同 1 acceptable chunk（632；bank HQ10-B `acc2=[632]` 与 held-out HQ34-B `acc=[632]` 完全相同）、同实体 HILL**；`p2r16_gold_units.json` 无 `bank_chunk_overlap` 字段；且其对 `shared_acceptable_chunks: {}` 仅指 8 条内部，放在“与 bank 重叠 1 doc”旁边易被读成“与 bank 无 chunk 重叠”。与 P2R-6B bank 为 0 doc overlap。
3. **P0-2（翻译审计 Stop 闸门未定义，必须先改）**：`p2r16_prereg.md:12` 写“任一 critical error 或任一非 critical fail 或 incomplete → Stop”，但未写 fail 谓词与 12 键 schema。P2R-11 既有实现为：`critical = critical_error ∨ ¬entities_ok ∨ ¬negation_ok ∨ ¬numbers_ok ∨ ¬operator_relation_ok ∨ semantic_inversion ∨ ¬no_added_answer`；`noncritical_fail = ¬fidelity_ok ∨ ¬no_expansion`（`eval_p2r11_audits.py:54-56`；P2R-11 的阈值是 fail≥3 才停，`eval_p2r11_audits.py:62`）。P2R-16 把阈值收紧为“任一 fail → Stop”是预注册允许的保守选择，但**必须把谓词、schema、缺字段/null 处理、顺序/页脚 `Hy4.1 flash` 断言写死**，否则“任一 fail”可被事后解释。
4. **P0-3（protected 清单/模型哈希未落盘，必须先改）**：`p2r16_prereg.md:25` 只写“protected hashes 与既有 manifest/已知值一致”。既有文件哈希本次已核一致（§1.2），但 P2R-16 自己的 protected 清单（含 `p2r16_prereg.md`、`p2r16_gold_units.json`、`p2r16_translation_prompt.md`、p2r10 四件、ext DB、模型文件、定义/registry、p2r11 模板）与期望 SHA 尚未落盘；MiniLM 只写前缀 `e8f8c211…`（P2R-11/P2R-14 raw 的 full snapshot 为 `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`）；`bge-reranker-base` 未写 revision（P2R-13 raw meta 为 `2cfc18c9415c912f9d8155881c133215df768a70`）。必须在翻译前落盘 manifest 并做运行前后双检（fail-closed）。
5. **静态复算全部对上**：8 条 = clean 32 − bank 24（精确差集）；16 units / 16 docs（A≠B 8/8）；multi-acceptable 2（HQ35-A `[1026,1027]`、HQ40-A `[785,786]`）；8 条内部 0 shared doc/chunk，18 个 acceptable chunks 全唯一；与 P2R-10 bank 1 doc + **1 chunk（632）**，与 P2R-6B bank 0；6 topics（12×2、17×2、20/11/16/14 各 1）；与 bank 共享 topic 3 个（12/17/20）→ 5/8 条；author batch 7/8 在 batch 5、1/8 在 batch 4；semantic audit 5 批；8 条确实不在 P2R-11..15 任何产物（98 文件 grep 0 命中；各 raw `per_query` 0 命中）；gold 用 Python 3.14.6 `definitions_v3.N` + ext DB 独立复算 16/16 集合相等、0 空、1-based 负控 0/16、outside occurrence 0；P2R-15 两 bank F1 数字从 `p2r15_fusion_results.json` 复核为 P2R10 +4（10 vs 6）、P2R6B +5（11 vs 6）。
6. **其余重点披露缺口（P1）**：author batch 7/8 集中同一批；translator=author 同模型（DeepSeek v4 flash）、translation auditor=semantic gate 同模型（Hy4.1 flash）；8 条的 **18/18 acceptable chunks 与 16/16 docs 曾出现在 P2R-11..15 其他查询的 top100 列表**（“held-out”仅指查询串未做过检索/重排/融合评估，非文档盲/非 chunk 盲/非内容盲）；topic 5/8 与 bank 共享；effective clusters 真实最小值为 2 author batches / 1 translation-audit batch / 6 topics（均 <10），预注册的“≤8<10”为真但过保守；缺 paired 2×2 `a,b,c,d/tie` 与 `b_queries/c_queries`；报告扫描器不得沿用“整行含否定词即跳过”（`p2r15_report_check.py:7,12`）；缺 prompt 泄漏注入负控与旧 bank/缓存泄漏检查。

## 1. 资产、时序与独立复算

### 1.1 文件/时序状态

| 文件 | mtime | 状态 | 备注 |
|---|---|---|---|
| `p2r16_proposal.md` | 02:25 | 已读 | 4020 B |
| `advisor_prompt_p2r16.md` / `advisor_reply_p2r16.md` | 02:25 | 已读 | reply 4356 B |
| `p2r16_prereg.md` | 02:25 | 已读 | 6907 B；引用 Worker26/27 文件为“依据” |
| `p2r16_gold_units.json` | 02:26 | 已读/已复算 | 8190 B；由 `build_p2r16_gold.py` 生成（无模型） |
| `p2r16_translation_prompt.md` | 02:26 | 已读 | 1874 B；`build_p2r16_trans_prompt.py` 生成 |
| `p2r16_translation_reply.md` | — | **不存在（未核）** | 翻译尚未发生 |
| 翻译审计 prompt/reply、C02 | — | **不存在（未核）** | |
| 检索/rerank/fuse raw/results、selfcheck、report、manifest | — | **不存在（未核）** | C03–C05 未执行 |
| `worker_p2r16_design_audit.md`（Worker26） | — | **不存在（未核）** | 若其与本审计冲突，以跑前合并修订为准 |

时序：prereg（02:25）→ gold/prompt（02:26，确定性、无模型）→ 本次审计（02:28，无模型调用）。**在本审计时点，预注册确实早于任何翻译/检索/rerank 调用**；但 gold_units 与 prompt 是 prereg 之后生成的，必须在 manifest 中记录并 pin 其 SHA，并在报告/补记中说明“post-prereg deterministic precompute”。另：`p2r16_prereg.md:3` 在 02:25 已把本文件列为“依据”，而本文件 02:28 才产生；**不得声称“Worker27 审计先于 prereg”**；本审计的 P0/P1 修改应作为跑前修订/补记（记录时间）合并，并保留原 prereg 版本与其 SHA。

### 1.2 SHA256（本次实测）与既有 manifest 对照

| 文件 | bytes | sha256（实测） | 对照 |
|---|---:|---|---|
| `p2r10_bank.json` | 38401 | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | = `p2r10_manifest` / `p2r11_manifest` |
| `p2r10_pilot_validation.json` | 37364 | `f306176bff3ce801bd0d3f6fba0ed116289b7aa8165eeab319636bb46a14c0f2` | = `p2r10_manifest` |
| `p2r10_semantic_audit_results.json` | 20724 | `f62a3862c1552933e703e49b9ada89e89c0d3699dae9dbffeb4a502666d43782` | = `p2r10_manifest` |
| `p2r10_bank_checks.json` | 7062 | `956256ac5ebcc55a22c20e2e5fbbf2c4fc459890b84cc187a00ccf67fba8ca3d` | = `p2r10_manifest` / `p2r11_manifest` |
| `p2r9b_ext_docs.json` | 478523 | `e434d064a4e03822dac3d032ca60e52a33866eeee119dfef67af37a11bc5c845` | = `p2r9b_manifest` / `p2r11_manifest` |
| `rag_p2_arxiv_ext_bge_b.db` | 5103616 | `eb31ae65bff8952598db8b867ed666c8bc15bf2389d86562b153aca41f4b060f` | = `p2r9b_manifest` / `p2r11_manifest` |
| `definitions_v3.py` | 2174 | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` | = `p2r11/p2r14/p2r15_manifest` |
| `definitions_spec.md` | 20963 | `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86` | = 同上 |
| `metric_registry.md` | 7759 | `1a39673a809c896f9a24c5819898e8ba5318bee84d15ceab1ce3574ac1e926e4` | = 同上 |
| `p2r11_translation_prompt_bank.md` | 4218 | `41d0a3eeddbac517a9773002e777e236d94f0f7b06a147df674bd17c2ddc3614` | = `p2r11_manifest`（模板对照） |
| `models/bge-reranker-base/{config.json,model.safetensors,tokenizer.json,tokenizer_config.json}` | — | 4/4 与 `p2r13_manifest` 一致 | model.safetensors 1112206140 B |
| `models/bge-small-zh-v1.5/` | — | config `3853a797…`; model `354763b9…`; tokenizer `48cea5d4…`; tokenizer_config `e6f3b96d…` | **既有 manifest 未记录 MiniLM 文件哈希**；需 P2R-16 自己 pin |
| `p2r16_prereg.md` | 6907 | `8e4e32d6fdd39da74bb8b096d9d66d06bb29e5f8e8a5e67de240796a2337cc49` | 尚无 P2R-16 manifest |
| `p2r16_gold_units.json` | 8190 | `c0ea3bde4957714f595339433d7c20f594179f711c8c20db7235d980ba7c242b` | 尚无 P2R-16 manifest |
| `p2r16_translation_prompt.md` | 1874 | `1b89c05f12da355512d5115d3815d62865aaf255cfcf63121758a005600bf760` | 尚无 P2R-16 manifest |
| `p2r16_proposal.md` | 4020 | `5bbf13b8f2881a1871c03967fa4fa03acfd4f5c49dbed67a518b92cdfcaa338c` | — |
| `advisor_reply_p2r16.md` | 4356 | `c7e5ae1c0f3f58fde09c8ea7d2b07bd13a623fe6524855f4a105ecc6be380bc9` | — |

> 模型 full 版本：`minilm_snapshot=e8f8c211226b894fcb81acc59f3b34ba3efd5f42`（`p2r11_retrieval_raw.json` / `p2r14_retrieval_raw.json` meta）；reranker `model_revision_metadata=2cfc18c9415c912f9d8155881c133215df768a70`（`p2r14_retrieval_raw.json` / `p2r13_rerank_raw.json` meta）。`p2r13_manifest.json` / `p2r14_manifest.json` 自身也应被 P2R-16 pin 住（否则改 manifest 可绕过“与既有 manifest 一致”）。

### 1.3 独立复算（公式与结果）

**(a) held-out 集合与 gold**

- `H = clean_ids(32) \ final_set_ids(24) = {HQ32,HQ33,HQ34,HQ35,HQ36,HQ38,HQ39,HQ40}`，|H|=8；clean 32 = valid 34 − `{HQ23:leakage_compression, HQ29:mechanical}`。
- 规范 acceptable 集合：`A_u = {c : doc(c)=D_u ∧ N(anchor(u)) ⊂ N(text(c))}`，`N = remove_ws(NFKC(casefold(s)))`（`definitions_v3.py`）。以 Python 3.14.6 + Unicode 16.0.0 对 ext DB 1241 chunks 全量重算：
  - **16/16 units 的 A_u 与 `p2r16_gold_units.json` / `p2r10_pilot_validation.json` 的 `acc1/acc2` 逐集合相等**；
  - **0 空**；**1-based 负控：0/16 匹配**（把 DB 1-based id 当 0-based 时无一相同）；
  - **outside occurrence = 0**（16 个 quote 均未在 `D_u` 之外的 chunk 出现；仅诊断，不计入 A_u）；
  - 16 个 doc 的 acceptable chunks 共 **18 个且全唯一**；全部 acceptable chunks 的 heading/body 非空；`queries[].query` 与 `pilot_validation` 8/8 相同；`A_doc≠B_doc` 8/8。
  - 结构：8 queries × m=2 = 16 units；`bank_doc_overlap`（与 `p2r10_bank.json` 的 43 docs）= `{arxiv:2509.14297}`；**`bank_chunk_overlap`（与 bank 44 个 unique acceptable chunks / 48 slots）= `{632}`**（bank HQ10-B `acc2=[632]`；HQ34-B `acc=[632]`）；与 `p2r6b_bank.json`（46 docs）doc overlap = `∅`。
- **Per-query 表（本次复算）**

| pid | A_doc / acc1 | B_doc / acc2 | topic | author batch | semantic audit batch | 与 P2R-10 bank |
|---|---|---|---|---|---|---|
| HQ32 | `arxiv:2605.25166` / [1223] | `arxiv:2606.04284` / [1194] | 20 | 4 (reply_4) | 8 | 无 |
| HQ33 | `arxiv:2509.13148` / [615] | `arxiv:2604.15383` / [598] | 11 | 5 (reply_5) | 1 | 无 |
| HQ34 | `arxiv:2508.10404` / [679] | `arxiv:2509.14297` / [632] | 12 | 5 | 8 | **doc + chunk 632** |
| HQ35 | `arxiv:2603.15802` / [1026,1027] | `arxiv:2604.08400` / [1023] | 17 | 5 | 1 | 无 |
| HQ36 | `arxiv:2509.03800` / [908] | `arxiv:2510.15042` / [997] | 16 | 5 | 5 | 无 |
| HQ38 | `arxiv:2502.03264` / [1031] | `arxiv:2506.07584` / [1045] | 17 | 5 | 4 | 无 |
| HQ39 | `arxiv:2502.09638` / [668] | `arxiv:2505.13527` / [642] | 12 | 5 | 2 | 无 |
| HQ40 | `arxiv:2605.29727` / [785,786] | `arxiv:2612.38485` / [760] | 14 | 5 | 4 | 无 |

**(b) topics / 批次 / 聚类（本次复算）**

- `topic_batch`（取自 `p2r9b_ext_docs.json`）：每 query A_doc 与 B_doc 同 topic（8/8）；计数 `{12:2, 17:2, 20:1, 11:1, 16:1, 14:1}`（6 topics）。
- 与 P2R-10 bank（13 topics：`{1,3,4,5,6,7,10,12,13,15,17,18,20}`）的 topic 共享：`{12,17,20}` → **5/8 queries**：topic 12 = HQ34/HQ39（bank HQ10/HQ21/HQ25）；topic 17 = HQ35/HQ38（bank HQ13）；topic 20 = HQ32（bank HQ11）；新 topic `{11,14,16}` → HQ33/HQ36/HQ40（3/8）。
- author batches（`p2r10_author_reply_1..5.md`，每批 8）：batch 5 含 7/8（HQ33–HQ40，缺 HQ37），batch 4 含 HQ32（HQ25–HQ32）；即 **7/8 同 author batch**。
- semantic audit batches（`p2r10_semantic_reply_1..9.md`，每批≤4）：5 个批次（1: HQ33,HQ35；2: HQ39；4: HQ38,HQ40；5: HQ36；8: HQ32,HQ34）。
- **有效独立簇（精确表）**：queries 8；topics 6；docs 16（内部全唯一）；author batches 2（7/8 同一批）；semantic audit batches 5；translation audit batch 1（1 批 8 条）。按 v3.1 S5（author/batch 高于 doc），最小有效簇 = **2（author batch）或 1（translation audit batch）**，按 topic 为 6；全部 <10。预注册“effective clusters≤8<10”为真但未给出该分解；报告应逐项列出。

**(c) 历史暴露与 P2R-11..15 缺席**

- 8 个 pid 在 `p2r11_*`、`p2r12_*`、`p2r13_*`、`p2r14_*`、`p2r15_*` 共 98 个文件中 grep **0 命中**；各 raw `per_query` 键集：p2r11 24、p2r12 24、p2r13 24（HQ01..）、p2r14 24（HP02..），0 held-out；p2r15 只有两 bank。**“未参与 P2R-11..15 的检索/重排/融合”成立。**
- 但**语料/文档/chunk 非盲**：8 条的 18 个 acceptable chunks 全部（18/18）出现在 P2R-13 raw（48 个 top100 列表）或 P2R-14 raw（144 个 top100 列表）的其他查询候选里，16/16 docs 随之出现过；另 P2R-10 author prompt 含 A_text/B_text，author 与 semantic auditor 均已在写题/审计时见到两篇文本。**“held-out”仅限查询字符串未进入 P2R-11..15 的评估流程，不是文档盲、chunk 盲、内容盲或作者盲。**

**(d) quote near-dup（补充静态扫描，N-LCS）**

- 16 个 held-out quote 对两 bank 共 96 个 quote：无 exact duplicate；N-LCS≥15 仅 1 对：`HQ38-A`（`arxiv:2502.03264`, "learning time granularity-aware representations"）× `HP25-B`（`arxiv:2612.35385`）LCS=16，公共串为 `erepresentations`（跨词界的通用词 `representations`，docs/事实不同）；其后 14（HQ38-A/HP10-B）、13（HQ36-A/HP10-A；HQ34-B/HP04-B）等。8 条内部最高 14（HQ32-A/HQ32-B，同 query 两 unit）。建议把该扫描落盘并注明“非事实近重复”。

**(e) P2R-15 两 bank 并列数字（从 `p2r15_fusion_results.json` 复核，非转述）**

- P2R10 F1：`a=5,b=5,c=1,d=13,tie=18`，Δ=+4（FUSE 10 vs BASE 6，n=24）；P2R6B F1：`a=4,b=7,c=2,d=11,tie=15`，Δ=+5（11 vs 6，n=24）。P2R-16 只能把 8 条结果作为**第三张独立表**并列，不得合并 n、不得合并计数/比例/p，不得称“复现/跨 bank 一致”。

## 2. 审计点 1：定位/披露

| 项 | 预注册/提案表述 | 本次核对 | 结论 |
|---|---|---|---|
| 8 条查询，n=8 | `p2r16_prereg.md:7`，`p2r16_proposal.md:4-5` | clean 32 − bank 24 精确 = 8；pilot valid 含 8；不在 bank | 通过 |
| 非独立验证/非确认 | `prereg:3,6-7`；`design_label=heldout_query_checkpoint_n8`；`blind_to_trigger_evidence=false`；`confirmatory_supported=0`；`inference_status=exploratory_only`；`design_origin=post_hoc_after_p2r15_result` | 标签/字段均在 | 通过 |
| 同 corpus / 同 author | `prereg:7`；ext DB 255 docs/1241 chunks | 8 条均来自 P2R-10 ext；author = DeepSeek v4 flash（5 batches） | 通过；但见 P1 批次浓度 |
| 1 doc overlap | `prereg:7`；`gold_units.bank_doc_overlap` | 1 doc（`2509.14297`）；**另有 1 chunk（632）与同实体 HILL** | **P0-1 需补** |
| 已见语义审计 | `prereg:7` | 8 条在 `p2r10_semantic_audit_results.json` 全为 clean；5 个审计批次 | 通过（补批次数） |
| 极小 n | `prereg:7,29` | n=8/16 units；单条翻转即改计数 | 通过 |
| 不能事后挑查询/指标/模型 | `prereg:33` Stop 列表 | 已列；建议补“不得因审计/结果删条或换题，只能整体 Stop” | 基本通过 |
| 角色 | `prereg:8` | DeepSeek/Hy4.1 历史角色；非第三独立、非 human；本地 reranker 非审计 | 通过；建议写明 translator=author 同模型、audit=gate 同模型、1 batch 审计 |
| 历史暴露 | `prereg:6` `p2r13_result_visible=true; p2r15_result_visible=true` | 均在；另 `p2r10_pilot_validation`/`semantic_audit` 可见 | 通过 |

**未写但应披露的静态事实（P1）**：(i) 8 条是 P2R-10 固定顺序前 24 之后**剩余尾批**（非随机抽样；`p2r10_prereg.md` §3 “固定顺序取前24”），7/8 来自同一 author batch；(ii) topic 5/8 与 bank 共享（12/17/20），其中 HQ34 与 bank HQ10 同 topic 12 且同 doc/chunk/HILL；(iii) 18/18 acceptable chunks 曾出现在 P2R-11..15 候选列表（见 §1.3c）；(iv) `heldout` 只指查询未参与检索/重排/融合评估。

## 3. 审计点 2：Primary / secondary 与报告规则

| family | contrast | 指标 | 预注册角色 | 核对 |
|---|---|---|---|---|
| F1 | `FUSE_RRF_B100 − BASE` | `all_required_units@5;B=100` | 唯一 primary | 与顾问/提案一致；family size 1 |
| F2 | `FUSE_RRF_B100 − RERANK` | `all@5;B=100`、`all@10;B=100` | secondary | 两条都须全报 |
| F3 | `FUSE_RRF_B100 − BASE` | `all@10;B=100` | secondary（建议标“回退护栏 descriptive”，非 NI/安全终点） | 全报 |
| F4 | 三臂全表、rank-change/churn、acceptable-chunk 移动 | descriptive | 全报 | 与 `prereg:18,28-30` 一致 |

- **无 p、无 McNemar、无 bootstrap/CI、无 LODO/topic 推断**：`prereg:29` 已明确；与 `advisor_reply_p2r16.md` Q3“优先只报逐条 exact，不做 bootstrap/p/CI 推断”一致。**注意 `p2r16_proposal.md:18` 仍写“可报 query bootstrap 仅作显示”，与 prereg 冲突**：以 prereg 为准（不报）；若报告出现任何 bootstrap，须标 exploratory sensitivity、B/seed，且不作为结论。
- 建议在 §3 补：**负向/零 primary 也必须原样报告**；不得改称 F2 为 primary、不得只报有利 secondary、不得只报 all@10 而略 all@5。
- 建议每个 contrast 报 **2×2 `a,b,c,d/tie` + `b_queries/c_queries` + per-query Δ（精确计数，无 p）**，这是 P2R-14/15 的既有格式，也是“全报不择优”的最小证明。
- 建议所有指标显式写 `;B=100`（`definitions_spec.md §2`/`metric_registry.md §1` 硬性要求）；`all@5` 不得与 B50 混。
- 建议在 v3.1 结构字段中显式写 null：`mcnemar_p=null (not_computed_by_design)`、`query_bootstrap_CI=null`、`pigeonhole_CI=null`、`node_CI=null`、`LODO_range_pp=null`、`frac_positive=N/A`、`effective_clusters`、`doc_reuse`、`author_dependence="author_batch_dependence_unidentifiable"`、`tags=["exploratory_only","post_hoc","not_independently_validated"]`；并写明“不做 Fisher/置换/符号检验”。

## 4. 审计点 3：统计必报项

| 必报项 | 预注册位置/写法 | 核对与建议 |
|---|---|---|
| n=8, 16 units | `prereg:7,29-30` | 通过；denominator=8，`n_m0=0`、无 ineligible unit（16/16 非空），建议显式写 |
| multi-acceptable HQ35-A/HQ40-A | `prereg:7,21,28`；`gold_units.multi_acceptable_units` | 通过；主口径“任一 acceptable 命中”，两 chunk 同时命中只计 1 unit；建议写明 `top5_gold_acceptable_slots` 可计 2 槽 |
| 16 docs / 1 doc overlap / 6 topics | `prereg:7` | 16 docs、6 topics 通过；overlap 需补 chunk 632/HILL（P0-1）；补 topic 5/8 共享与 author batch |
| all@5/10 | `prereg:28` | 通过；补 `;B=100`；all@10 仅描述 |
| unit recall micro/macro | `prereg:28` | 通过；**m=2 全 8，micro≡macro 数学恒等**（Σcov/16 = mean(cov/2)），须报但不得当两条独立证据；加 `micro_equals_macro` 断言 |
| any@5 / doc_represented@5 / candidate | `prereg:28` | 通过；建议加结构性不等式断言 `any≥all`、`doc_repr≥all`、`candidate≥all`；`candidate_all@100` 为三臂同一候选池（置换恒等），须报实际值 0..8 与 miss 列表（若有），并说明它是 all@k 的上界 |
| 逐 unit rank | `prereg:28,30`（`unit_first_rank@top50/@top100`） | 通过；需定义“首次 acceptable chunk 的 list rank（1-based）或 None”；报 None 数；逐条表加 top100 rank |
| churn | `prereg:28` | 通过；建议拆 `top5_set_churn` 与 `top5_order_churn` 并给定义（如 mean |S_new\S_old| 等），同时报 `top5_unique_docs/repeat_slot_rate/gold_acceptable_slots/non_gold_doc_slots` |
| 逐条表 | `prereg:30` | 8 行（每 HQ 一行）+ query、A/B doc、acc、三臂 top5/top10 覆盖、unit 首次 rank、multi-acceptable、bank overlap | 建议补：per-query Δ、candidate miss、author/audit batch、chunk overlap 标记 |
| 无 p / 无 McNemar / 无 LODO 推断 | `prereg:29` | 通过；建议明确“无 Fisher/置换/符号检验”，null 字段按 §3 |
| effective clusters | `prereg:29` “≤8<10” | 表述为真但过保守；应报 §1.3b 精确表（min=2 author batches / 6 topics / 1 audit batch）并保持 exploratory_only |
| 两 bank 只并列不合并 | `prereg:29` | 通过；建议写明“不与 P2R-15 的 P2R10/P2R6B 合并 n、合并计数/比例、汇总 p、跨 bank 检验、称第三 bank/验证 bank”；另因 1 doc/1 chunk/HILL/author/corpus 共享，不得称独立复现 |
| 百分比 | `prereg:29` | “exact counts 为主，百分比附注”通过；建议不做相对提升%、不四舍五入到像有精度 |

**公式（definitions v3 / registry §5；all 必带 B=100）**：
- `cov_u(k;B,q) = 1[ ∃c ∈ L_B(q)[:k] ∩ A_u ≠ ∅ ]`；`A_u` 见 §1.3a。
- `all_required_units@k;B = (1/8) Σ_q 1[ ∀u∈U(q) cov_u(k;B,q)=1 ]`（分母 8；m=2 全 8、无 NA）。
- `unit_recall_micro@5;B = (Σ_q Σ_u cov_u) / 16`；`unit_recall_macro@5;B = (1/8) Σ_q (Σ_u cov_u / m_q)`；m_q=2 ⇒ 两者恒等。
- `any_unit@5;B = (1/8) Σ_q 1[ ∃u cov_u=1 ]`；`doc_represented@5;B = (1/8) Σ_q 1[ ∀D_u ∃c∈L_B(q)[:5], doc(c)∈D_u ]`。
- `candidate_all_units@B` 同 all 但用 `L_B(q)`；`candidate_unit_recall` 用 `L_B(q)`；`doc_coverage@B` 用 doc 集合（B=100）。
- `Δ = b − c`（paired 2×2：a=both 1, b=arm1 1 & ref 0, c=arm1 0 & ref 1, d=both 0, tie=a+d）；无 p，不计算 CI。
- `effective clusters` 见 §1.3b；`LODO=null`。

**建议逐条表列**（每 query）：`pid, A_doc, B_doc, acc1, acc2, multi_acceptable, topic, author_batch, audit_batch, bank_doc_overlap, bank_chunk_overlap, BASE/RERANK/FUSE 的 all@5/all@10/unit ranks, candidate_all@100, missing/failure`。

## 5. 审计点 4：sanity / 负控（C01–C05）

| 项 | 预注册要求 | 本次核对/缺口 |
|---|---|---|
| gold 16/16 | `prereg:21` C01 | **已独立复算 16/16、0 空、1-based 0/16**；但 `p2r16_gold_units.json` 的 `gold_verify` 是 `build_p2r16_gold.py:29` **硬编码字符串**，不是同一次计算的产物（准则 [32]）。建议改成 computed `checks` 对象（n_equal/n_empty/n_one_based/n_outside/unique_docs/unique_chunks=18/multi=2/doc_overlap/chunk_overlap）并在 selfcheck 重算 |
| builder 断言覆盖 | `build_p2r16_gold.py:9,17-22,26` | 已断言 p∈val∧clean∧¬bank、acc==stored∧nonempty、1-based≠stored、16 units、16 docs、unique acc；**未断言 `set(pids)==set(clean)-set(bank)`（恰好 8 条）**；topics 只取 A_doc（应加 `topic[A]==topic[B]` 断言） |
| multi-acceptable 口径 | `prereg:28` | 通过；建议写明两 chunk 命中计一次、槽位统计另计 |
| permutation / candidate 恒等 | `prereg:23` C03 | 通过；建议标注为“数学必然护栏，不作检索证据”；报 `candidate_all@100` 实际值、miss |
| token / 截断 | `prereg:24-25` C04/C05 | C04 reranker 全 8×100 pairs `truncation=False`、`n_gt512>0→Stop`、合成 >512 负控：在；C05 MiniLM 256 断言 + ext chunk >256=0：在；**缺 EN 8 条 query token≤256 检查**（MiniLM 同 max_seq_length=256）；缺 full snapshot/file hash（§1.2）；建议报 n_pairs/max/med/p95/n_gt512/unique_chunks_gt512 与 dense/BM25/RRF 实际长度 |
| 重复/换序 | `prereg:24` C04 | 通过；pass1 原序 + pass2 按 chunk_id 换序，max|Δ|≤1e-4、top5 稳定，否则 Stop；建议加 NaN/Inf/tie/score 范围记录 |
| tie / RRF 平局 | `prereg:23` C03 | 通过；**建议写显式公式 `s(c)=1/(60+rank_B(c))+1/(60+rank_R(c))`（1-based，k=60 固定不调）**、dense/BM25/RRF 均 `(-score, chunk_id)`、报每 query 真实平局组数并逐组断言；`hand fixture` 建议写死具体列表与期望序列（如 P2R-15 的 `[1,2,3,4]` vs `[2,1,4,3]→[1,2,3,4]`，含 1 组 tie 按 chunk_id）；常数分数 tie 负控（逆序+错 key `(-score)` 必红）；`BASE==RERANK` 全 8 时的处置规则（非空处理）需写死（退化报、不静默） |
| protected hash | `prereg:25` C05 | 既有文件哈希本次已核一致（§1.2）；**P2R-16 自己的 manifest/期望 SHA/运行前后双检未落盘（P0-3）**；保护清单应含：`p2r16_prereg.md`、`p2r16_gold_units.json`、`p2r16_translation_prompt.md`、`p2r16_translation_reply.md`、审计 prompt/reply、`p2r10_bank.json`、`p2r10_pilot_validation.json`、`p2r10_semantic_audit_results.json`、`p2r10_bank_checks.json`、`p2r10_manifest.json`、`p2r9b_manifest.json`、ext DB、`p2r9b_ext_docs.json`、`definitions_v3.py`、`definitions_spec.md`、`metric_registry.md`、`p2r11_translation_prompt_bank.md`、MiniLM/reranker 模型文件；输出只写 `p2r16_*`（不覆盖旧文件） |
| 报告扫描 | `prereg:25` C05 | “必需标签、结果/结论段禁词 0、注入坏样本必红”在；**不得沿用 `p2r15_report_check.py:7,12` 的“整行含否定词即跳过”**（“不是重点，但结果显著”会被漏过）。建议：必需标签含 `heldout_query_checkpoint_n8`、`confirmatory_supported=0`、`blind_to_trigger_evidence=false`、`inference_status=exploratory_only`、`mcnemar_p=null`、`n=8`、`16 units`、`1 doc overlap`、`confirmatory_supported=0`；禁词含 confirmatory/独立验证/外部验证/held-out 验证成功/泛化/跨 bank 一致/方向一致（无限定）/验证 P2R-13/14/15/修复成功/reranker 有效/提升/优于/显著/证明/稳定证据/趋势/marginal/接近显著/非劣/等效/因果/answer accuracy/合并 p/汇总 p/选 best；注入负控至少 3 个：(i) 禁词句必红；(ii) 缺必需标签必红；(iii) “否定词+肯定句”混合句必红 |
| prompt 泄漏扫描 | **未在 prereg C02 中写明**（builder 有断言） | `build_p2r16_trans_prompt.py:16-18` 断言 16 个 quote 不在 prompt、无 `arxiv:`、无 `HP0`；**未断言无旧 bank pid/query、无旧结果；未把 prompt sha 落盘**；建议加入 C02：prompt 仅 id+text、无 gold/docs/quote/旧 pid；注入 1 个 gold quote 必红；reply 同样扫描 |
| 缓存/旧 bank 泄漏 | 顾问 Q4 陷阱；**prereg 未列** | 建议 C02/C03：禁止读取 P2R-11..15 raw/results 作为输入；声明无缓存复用/缓存 key 隔离；输出 query 集必须==8；输入文件只来自本次翻译/固定 DB |
| 翻译审计本身 | `prereg:12,22` C02 | **未执行（未核）**；需落盘 12 键 schema（`id,fidelity_ok,entities_ok,negation_ok,numbers_ok,operator_relation_ok,semantic_inversion,no_added_answer,no_expansion,critical_error,issue,reason`；`p2r11_audit_prompts/p2r11_trans_full_audit_prompt_1.md:11`）、顺序==8、无缺失/重复/额外、页脚 `Hy4.1 flash` 断言（`eval_p2r11_audits.py:49`）、`issue` 含 `critical:<类型>` 当 critical；失败/缺失/null → Stop |

**建议的 selfcheck 检查清单（对应 C05）**：gold 实际重算（非硬编码）；三臂 counts 独立复算；`micro_equals_macro`；`any≥all`、`doc_repr≥all`、`candidate≥all`；permutation 8/8；candidate 三臂恒等；top5/10/50 前缀；RRF 逐 query 独立重算 8/8；hand fixture 逐位；tie 组逐组升序；常数分数负控；重复换序 max|Δ|≤1e-4/top5 一致；token stats `n_gt512=0` 与合成 >512；`minilm max_seq_length=256/tokenizer=256` 与 EN query token≤256；`p2r16` 结果 query 集=8；protected before/after；报告扫描（含注入）；日志完整。

## 6. 审计点 5：Stop 线、不能说的话、必须修改清单

### 6.1 Stop 线（现有 + 建议补）

现有（`prereg:33`）：C01–C05 任一失败；任一翻译/审计 fail/incomplete；n≠8 或 units≠16；query/库/模型/hash/seed 漂移；任何事后改查询/翻译/模型/参数/臂/primary/指标；日志不完整/偏离未记录；报告扫描失败。**建议补**：
- doc overlap >1 或 chunk overlap >1（预设：与 P2R-10 bank 恰为 1 doc/1 chunk；与 P2R-6B bank 0）；出现新的重叠即 Stop；
- prompt/reply 泄漏（gold quote/doc/旧 pid/旧结果）；缓存命中旧 bank；输出写到 `p2r16_*` 之外或覆盖旧文件；
- MiniLM/reranker full revision 或模型文件 hash 不符；translation audit reply 缺字段/null/非 Hy4.1 页脚；BASE 候选池 <100 或非 unique；`BASE==RERANK` 全 8 按预先写死的规则处理（不得临时决定）；
- 任一 contrast 缺失（必须 F1+F2 两条+F3+F4 全报）；发现报告把 F2 改称 primary 或隐藏负向结果。

### 6.2 不能说的话（上限）

- **只能**说“在这 8 条、该冻结流程下的描述性 exact 计数差异/方向（增/平/减）”，且同时给出 n=8、1 doc/1 chunk overlap、5/8 topic 共享、7/8 同 author batch、18/18 chunk 曾在候选列表、非盲、非独立。
- **不能说**：confirmatory / 独立验证 / 外部验证 / held-out 验证成功 / 验证 P2R-13/14/15 / 泛化 / 外部效度 / 跨 bank 一致 / 方向一致（不加“仅描述性并列”限定）/ 稳定证据 / 独立复现 / 第三验证 bank / reranker 有效 / 提升 / 优于 / 显著 / 证明 / 修复成功 / 趋势 / marginal / 接近显著 / 非劣 / 等效 / 因果 / 机制成立 / all@5=answer accuracy / 选择 best / 合并或汇总 p / 把 16 units 当独立 n / 把 n=8 作统计或 topic 推断 / 把 CI 或 LODO 当确认性 / 隐去 1 doc/1 chunk overlap / 写 `confirmatory_supported` 非 0。
- 允许的限定句式：“在该 8 条与冻结流程下，F1 为 BASE a/8 → FUSE b/8（b−c=+d）；这只是描述性 exact 计数，不是显著/独立验证/泛化；与 P2R-15 两 bank 仅并列展示，不合并、不检验。”

### 6.3 必须修改清单（按优先级）

**P0（翻译/检索前必须完成）**
1. **补 chunk 级重叠披露与字段**：改 `p2r16_prereg.md:7`、`p2r16_proposal.md:5`、`p2r16_gold_units.json`：写明“8 条内部 0 shared doc/chunk；与 P2R-10 bank：1 doc（`arxiv:2509.14297`）、**1 acceptable chunk（632 = bank HQ10-B `acc2`）**、同实体 HILL；与 P2R-6B bank：0 doc/chunk”；gold 增加 `bank_doc_overlap_count=1`、`bank_chunk_overlap=[632]`、`bank_chunk_overlap_units=["HQ34-B"]`、`p2r6b_doc_overlap=[]`；把 `shared_docs`/`shared_acceptable_chunks` 改名为 `*_within_heldout`。
2. **写死翻译审计 Stop 闸门**：在 `p2r16_prereg.md:12,22` 引用 P2R-11 谓词（`eval_p2r11_audits.py:54-56`：critical = critical_error ∨ ¬entities_ok ∨ ¬negation_ok ∨ ¬numbers_ok ∨ ¬operator_relation_ok ∨ semantic_inversion ∨ ¬no_added_answer；noncritical fail = ¬fidelity_ok ∨ ¬no_expansion）、12 键 schema、顺序/8 条/无缺失、页脚 `Hy4.1 flash` 断言、critical 时 `issue` 含 `critical:<类型>`、缺字段/null/parse fail → Stop；明确“任何 fail 均 Stop，不重译/不替换/不删条；P2R-11 原 ≥3 阈值在此收紧为 0 容忍”。
3. **落盘 protected manifest 与模型 full hash**：`p2r16_manifest.py/json` 固定 §5 清单 + 期望 SHA（含 `p2r16_prereg.md` `8e4e32d6…`、`p2r16_gold_units.json` `c0ea3bde…`、`p2r16_translation_prompt.md` `1b89c05f…`、p2r10 四件、ext DB `eb31ae65…`、definitions/registry、p2r11 模板、MiniLM 4 文件 SHA、reranker 4 文件 SHA/revision `2cfc18c9…`、MiniLM snapshot `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`），运行前后各校验一次，不符即 Stop。

**P1（跑前/报告前完成）**
4. **披露补充**：7/8 author batch 5（HQ32 为 batch 4）；semantic audit 5 批；translation audit 1 批；translator=author 模型（DeepSeek v4 flash）、translation auditor=Hy4.1（同 semantic gate）；author 生成时已见 A/B 文本；18/18 acceptable chunks 与 16/16 docs 曾出现在 P2R-11..15 候选列表（查询非盲、文档/chunk 非盲）；8 条为固定顺序尾批、非随机抽样。
5. **topic 共享披露**：5/8 与 bank 同 topic（12: HQ34/HQ39 ↔ bank HQ10/HQ21/HQ25；17: HQ35/HQ38 ↔ HQ13；20: HQ32 ↔ HQ11）；3/8 新 topic（11/16/14）；HQ34 与 bank HQ10 同 topic 12 且同 doc/chunk/HILL；topic 12/17 各 2 条同 topic（非独立）。
6. **effective clusters 精确表**：queries 8 / topics 6 / docs 16 / author batches 2（7/8 同批）/ semantic audit batches 5 / translation audit batch 1；min=2（author batch）或 1（audit batch）、topic=6；均 <10 → exploratory_only；不得写 author-batch robust。
7. **paired counts 与全报**：每个 contrast 报 `a,b,c,d,tie`、`b_queries`、`c_queries`、per-query Δ（精确计数）；负/零 primary 原样报；不得把 F2 升为 primary；F3 标“回退护栏 descriptive”。
8. **指标定义补齐**：所有指标 `;B=100`；RRF 公式 1-based、k=60 固定；dense/BM25/RRF tie `(-score,chunk_id)`；`candidate_all@100` 实际值/miss 列表；`unit_first_rank` None 规则；`top5_set_churn`/`top5_order_churn` 定义；`n_m0=0`、`n_ineligible=0`；`micro_equals_macro`、`any≥all`、`doc_repr≥all`、`candidate≥all` 断言；dense/BM25/RRF 实际长度。
9. **gold 检查机器化与补充扫描**：以 computed `checks` 对象替代硬编码 `gold_verify` 字符串；builder 加 `set(pids)==set(clean)-set(bank)`、`topic[A]==topic[B]`；加 `bank_chunk_overlap`、`near_dup_scan`（HQ38-A/HP25-B N-LCS=16 通用词，披露为非事实重复）；selfcheck 重算 gold。
10. **预检负控补齐**：prompt/reply 泄漏扫描 + 注入 gold quote 负控；旧 bank/缓存泄漏检查；输出隔离；EN query token≤256；MiniLM/reranker full hash；`hand fixture` 写死期望；tie 组数与常数分数负控；重复换序；BASE==RERANK 退化规则；k=61 仅描述。
11. **报告扫描器**：不得用 `p2r15_report_check.py:7,12` 的整行否定跳过；实现 clause 级否定或“结果/结论段零容忍 + 全文禁词（除明确‘不能说’块）”；必需标签/禁词按 §5；注入负控覆盖“缺标签”“否定词+肯定句”“禁词句”。
12. **v3.1 字段对齐**：对比表加 `mcnemar_p=null (not_computed_by_design)`、bootstrap/pigeonhole/node CI=null、`LODO_range_pp=null`、`frac_positive=N/A`、`doc_reuse`、`effective_clusters`、`author_dependence`、tags；写明不做 Fisher/置换/符号检验；若未来加 bootstrap，只作 exploratory sensitivity 且不作结论（当前 prereg 为不做，以 prereg 为准，删/改 `p2r16_proposal.md:18` 的“可报 bootstrap 仅作显示”避免冲突）。
13. **Stop 补齐**：§6.1 的重叠上限、prompt 泄漏、输出覆盖、模型 revision、审计 parse/incomplete、候选池<100、BASE==RERANK 规则、任一 contrast 缺失。

**P2（建议）**
14. `p2r16_translation_prompt.md` 与 `p2r11_translation_prompt_bank.md` 规则头逐字一致，仅规则 4 的示例 id 由 `HQ01` 改为 `HQ32`；在报告/补记披露（或改回中性 `HQxx`）。
15. 机器可读 meta 增 `heldout_scope="unseen_in_p2r11_15_retrieval_rerank_fusion_only"`、`same_corpus=true`、`same_author=true`、`semantic_audit_seen=true`、`doc_overlap_p2r10=1`、`chunk_overlap_p2r10=1`、`topic_overlap_queries=5`、`author_batch_concentration="7/8 in batch 5"`。
16. 逐条表增加 `missing/failure` 列（期望空）；报告加“未生成/未核项”清单；两 bank 并列表注明“不合并 n、不合并计数/比例、不汇总 p”。
17. 所有 relative improvement 不报；百分比仅附注，避免 1/8=12.5% 被当作高精度；`all@5` 不等于 answer accuracy 的声明放在结果表前。

## 7. ≤500字摘要

P2R-16 定位（heldout_query_checkpoint_n8，非独立/非盲/confirmatory_supported=0），F1 primary/F2/F3 secondary、无 p、无 bootstrap/CI/LODO/topic 推断、两 bank 只并列，不建议改 primary。复算对上：8 条=clean32−bank24；16 units/16 docs；gold 16/16、0 空、1-based 0/16；8 条不在 P2R-11..15。跑前补 P0：①chunk 632（bank HQ10-B）与 HILL 重叠未披露；②翻译审计 fail 谓词/12 键/页脚未写死；③protected 清单与模型 revision 未落盘。P1：7/8 同 author batch；18/18 chunks 曾入旧候选；topic 5/8 共享；effective clusters 报 2 batches/6 topics；补 a,b,c,d/tie、B=100、负向 primary 必报、报告扫描禁整行跳否定、prompt 泄漏注入负控。
