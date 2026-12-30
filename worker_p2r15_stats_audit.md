# P2R-15 独立统计/声明审计（Worker25；静态审计）

> 日期：2026-12-27。范围：只读审计 `p2r15_proposal.md`、`p2r15_prereg.md`、`advisor_reply_p2r15.md`、`p2r13_rerank_results.json`、`p2r14_rerank_results.json`、`p2r11_gold_units.json`、`p2r14_gold_units.json`、`definitions_spec.md §8`、`metric_registry.md §5`、`p2r13_report.md`、`p2r14_report.md` 及两份 raw/manifest。**未计算 FUSE 结果、未运行任何模型/检索、未改任何旧文件。** 本次只做了 hash、结构、计数、触发数字与候选覆盖的静态复算；除特别注明外，未对 P2R-15 将来结果作任何预测。

## 0. 结论（先读）

1. **定位与结构基本正确**：提案/预注册把 P2R-15 定位为 post-hoc two-bank exploratory repair，`confirmatory_supported=0`、`mcnemar_p=null`、两 bank 分开、不 pool、不择优；F1 primary（`FUSE−BASE all@5;B=100`，两 bank 分别）+ F2 secondary（`FUSE−RERANK all@5/all@10`）+ F3 secondary 回退护栏（`FUSE−BASE all@10`）+ F4 descriptive 的 hierarchy 与顾问答复一致，**不建议改 primary 或改成 `FUSE−RERANK all@10`**。
2. **但冻结/运行前必须完成 P0 修改**（详见 §6）：(a) `p2r15_prereg.md:7` “两者已被 P2R-11..14 多轮探索”事实错误，P2R6B 实为 P2R-6B/P2R-7/P2R-8/P2R-14 暴露；(b) `:35` 敏感性清单过简，且 `p2r15_proposal.md:34` 把 `HQ21` 误写 `HP21`；(c) `:34-36` 缺 LODO 全量/`n_rem`、topic bootstrap 公式、effective clusters 精确定义、candidate 预期值、`frac_positive`/`all_zero` 等；(d) 缺 BASE/RERANK 基线回归检查与手算融合 known-answer 检查；(e) `self-fusion` 恒等是数学恒真、`k=61` 被误称“错误 k”且其“必须 ≥1 query 不同”是结果依赖判据，需改为敏感性/非空式检查；(f) protected hashes 必须固定清单与 SHA、fail-closed；(g) 报告扫描器不能直接沿用 p2r14 的“含否定词整行跳过”实现；(h) 报告字段/不能说的话清单需补齐（趋势、非劣、稳健、安全、跨 bank 一致、修复成功等）。
3. **本次已核关键事实**：两 raw 24×100 均 unique、BASE/RERANK 集合相同、id 范围正确、BASE≠RERANK 24/24、top5/10/50 为前缀；两份 manifest（p2r13 36 条、p2r14 38 条）逐条与当前文件 SHA 全部一致；P2R10 bank 43 docs/13 topics/19 query-components/5 shared docs/4 shared chunks；P2R6B 46 docs/2 shared docs/2 shared chunks/2 multi-acceptable units/无 topic；gold-query 集合一致；P2R13/P2R14 触发 all@5/all@10 独立复算为 6→11/16→18 与 6→8/18→14；candidate_all@100 P2R10 两臂 24/24、P2R6B 两臂 23/24（HP19-A chunk 778 不在 top100）。
4. **当前没有 P2R-15 脚本/raw/results/manifest**（本次审计开始时仅有 proposal/prereg/advisor reply；Worker24 文件未见）；不能声称审计先于/后于运行，需在最终 prereg/manifest 如实记录时序。

## 1. 已核数值、结构与资产（静态复算）

### 1.1 关键资产 SHA256（本次实际计算；Windows 绝对路径下读取）

| 文件 | bytes | sha256（本次实测） | 一致性来源 |
|---|---:|---|---|
| `p2r13_rerank_raw.json` | 188015 | `b8a44469f919f7bb4654042729ebad2c5b858cd7fe38ca475a67e3c4574f7e65` | p2r13 raw meta / p2r13 manifest / p2r14 manifest |
| `p2r14_retrieval_raw.json` | 328847 | `fa00cb9a1099c7d4aeb9547cf54a77de833a1a0492f79b214e9e9781af38b2a0` | p2r14 results meta `raw_sha256` / manifest |
| `p2r11_gold_units.json` | 39663 | `8d8889760936a169f5091b1c2fdc46825ea7570549339312a38804193d5ee57c` | p2r13 raw meta / 两 manifest |
| `p2r14_gold_units.json` | 21314 | `e5299bd85bde926f3785a39a9edb60875c3d51abb938958de638d50f20a18461` | p2r14 raw/results meta / manifest |
| `p2r10_bank.json` | 38401 | `310ee0b005dc0d9df785fdc00d30a09b5886d48c290d58a8de5d7a059e64dc87` | p2r13 gold `bank_sha256` / 两 manifest |
| `p2r6b_bank.json` | 40253 | `c82e84f9ce1659815a1537b9b297d36af7bf0959947722191c9fa63e670edf33` | p2r13 raw protected / p2r14 gold / manifest |
| `p2r11_queries_en.json` | 9588 | `899fee5bc859ab3f4ca4ac95ef7e3901928471b6a01aad684eb48fe60459149a` | p2r13/p2r14 manifest |
| `p2r7_queries_en.json` | 8626 | `649cd9cd4be3427e4719da434393fe12a5c41d03cb91a650dc744792bf29764f` | p2r14 manifest/raw meta |
| `p2r13_rerank_results.json` | 49670 | `dd566f54853b07b4c61b7b63ca679652a68355270af934708362c2c2ed9a46f5` | 两 manifest |
| `p2r14_rerank_results.json` | 52815 | `43af20e79c3112be8d5f2ed5de3167144960af5fea087f88b4d3bd673ed2514a` | p2r14 manifest |
| `p2r13_manifest.json` | 7938 | `1fae76920f191edebbc4a9ec92bd9b05babc409445e88798a984c10c73a5d457` | p2r14 manifest |
| `p2r14_manifest.json` | 8343 | `02a402d57f8097bb914b809549e1051d6a472bdb0eba192c1d9cf474233394d5` | 本次实测（manifest 不自我 hash） |
| `definitions_spec.md` | 20963 | `14b0d773a0a93930da023e24383e12d75380351788947dcb5c3414bfce3e5e86` | 两 manifest |
| `metric_registry.md` | 7759 | `1a39673a809c896f9a24c5819898e8ba5318bee84d15ceab1ce3574ac1e926e4` | 两 manifest |
| `definitions_v3.py` | 2174 | `65d30ab1ef008120d49fe94e60402ba38b44f8155444d1a70dadb73ffc641c5d` | 两 manifest |

- 用 Python 逐条核对：`p2r13_manifest.json` **36/36** 条、`p2r14_manifest.json` **38/38** 条当前 SHA 与记录一致，无缺失/不匹配（含 worker 文件、模型文件、DB、报告）。**P2R-15 仍须自己固定 protected 清单与期望 SHA**，不能只依赖 manifest 本身（见 §5 C01/C15）。
- `p2r14_manifest.json` 自身未被其 manifest 收录；若 P2R-15 要求“与 p2r13/p2r14 manifest 一致”，必须同时 pin `p2r13_manifest.json` 与 `p2r14_manifest.json` 的期望 SHA（上表），否则改 manifest 即可绕过。未核模型加载/推理（P2R-15 不应加载）。

### 1.2 两 bank 依赖、gold 与结构（本次独立复算；读自 gold/raw）

| 项 | P2R10（`p2r10_bank.json` / `p2r11_gold_units.json`） | P2R6B（`p2r6b_bank.json` / `p2r14_gold_units.json`） |
|---|---:|---:|
| queries / units | 24 / 48（每 query m=2） | 24 / 48（每 query m=2） |
| unique docs / doc slots | **43** / 48 | **46** / 48 |
| shared docs（≥2 使用） | **5**（`2506.23611`,`2507.05248`,`2509.13211`,`2502.19982`,`2510.00705`，各 2） | **2**（`2502.03373`,`2504.03234`，各 2） |
| shared-doc queries | 10（`HQ07,HQ10,HQ14,HQ15,HQ16,HQ17,HQ20,HQ21,HQ22,HQ26`）；exclude 剩 14 | 3（`HP03,HP12,HP39`）；exclude 剩 21 |
| shared acceptable chunks | **4**：23, 664, 859, 562（各 2） | **2**：630, 590（各 2） |
| shared-chunk queries | 8（`HQ07,HQ10,HQ14,HQ15,HQ17,HQ21,HQ22,HQ26`）；exclude 剩 16 | 3（同 `HP03,HP12,HP39`；与 shared-doc 同子集） |
| acceptable slots / distinct chunks | 48 / 44 | 50 / 48；**multi-acceptable**：`HP13-A`、`HP31-B`（各 2） |
| topic / query-components | **13 topics**（sizes 2,1,4,1,1,1,2,3,2,4,1,1,1）；**19** query doc-components | 无 topic；**22** query-components |
| endpoints unique / overlap | A=22, B=24, overlap=3（p2r13 meta） | A=23, B=24, overlap=1（p2r14 meta） |
| near-dup | `HQ10`、`HQ21`（同 doc 同 chunk；`near_dup_quote=true`；p2r13 报告称 N-LCS=30，未独立复算） | `HP03-B/HP12-A` LCS=51、`HP08-A/HP32-A` LCS=24（gold 记录） |
| 历史暴露 | P2R-11（A2 merge）、P2R-12（dense query language）、P2R-13（rerank），same-bank 第 3 次探索 | P2R-6B 建 bank、P2R-7 翻译/分解/检索（`D_B100 all@5=11/24`、`A2=12/24` 可见）、P2R-8 decomposition audit Stop、P2R-14 rerank |

> `p2r15_prereg.md:7` 写“两者已被 P2R-11..14 多轮探索”是**事实错误**：P2R-11/P2R-12 只用于 P2R10，P2R-14 用旧 P2R6B（其报告 `p2r14_report.md:7` 明列历史暴露）。必须拆开披露，并加 `p2r7_result_visible=true`、`p2r8_audit_stop`、`historical_exposure`。P2R6B 还要写 `HP03` 翻译 audit `fidelity_ok=false`（P2R-7）及 `exclude_HP03` 敏感性；不能只写“near-dup”。

### 1.3 两份 raw 的结构与触发数字（只读复算；非 FUSE）

| 检查 | P2R13 raw（`p2r13_rerank_raw.json`） | P2R14 raw（`p2r14_retrieval_raw.json`） |
|---|---|---|
| per_query | 24（`HQ01..HQ27` 子集） | 24（`HP02..HP39` 子集） |
| BASE / RERANK 字段 | `base_top100` / `rerank_top100` | `EN_RRF_B100` / `rerank_top100` |
| 长度/唯一/set | 24/24：len 100、unique 100、set 相同 | 24/24：len 100、unique 100、set 相同 |
| id 范围 | 0–1240（0-based） | 0–1523（0-based） |
| BASE≠RERANK | **24/24** | **24/24** |
| top5/10/50 前缀 | 24/24 一致 | 24/24 一致 |
| gold query 集 | 与 raw 24/24 相同 | 与 raw 24/24 相同 |
| candidate_all@100（本次复算） | 两臂 **24/24** | 两臂 **23/24**；唯一 miss=`HP19-A`（acceptable 778 不在 top100；B 的 800 在）；all@5 上限 23/24 |
| 触发 all@5 / all@10（本次复算） | base **6/16** → rerank **11/18** | base **6/18** → rerank **8/14** |

- 24/24 `BASE≠RERANK` 与 `set` 相同意味着 P2R-15 的“非空处理”在原始数据上成立；但 P2R-15 仍应在 preflight 中断言并记录 `n_diff_queries=24/24`，不能只写“至少 1”（若未来输入变 0 必须 Stop）。
- P2R6B `candidate_all@100=23/24` 不是 24/24；`p2r15_prereg.md:29` 写“candidate_all@100/candidate recall/doc_coverage 三臂相等”时必须写清 **per-query 相等**与两 bank 期望值（P2R10 24/24、100%、24/24；P2R6B 23/24、97.92%、24/24），否则实现/报告可能错写 24/24，或静默 drop HP19。`unit_first_rank@top100 None` 预期 P2R10=0、P2R6B=1；`top50 None` 预期 P2R13 base1/rerank2、P2R14 base1/rerank3（本次仅读 results，未重算）。
- P2R13/P2R14 的 `sensitivities` 现有键数：P2R13 **25**、P2R14 **13**；P2R15 的敏感性必须在两 bank 各自全部沿用并报告，详见 §4.4。
- `p2r15_proposal.md:5` 的逐 unit 例子（HP04-A 7→13 等）本次**未核**；触发数字 6→11/16→18、6→8/18→14 已从 raw+gold 独立复算并与 `p2r13_report.md:31-32` / `p2r14_report.md:26-27` 一致。

## 2. 审计点 1：定位、标签与措辞

### 2.1 必需的机器可读标签/字段对照

| 必需要求 | 提案 | 预注册 | 审计结论/必须补 |
|---|---|---|---|
| `design_label=post_hoc_two_bank_exploratory_repair` | `p2r15_proposal.md:7` | `p2r15_prereg.md:6` | 有；报告/结果 meta/selfcheck 必须以精确字符串出现 |
| `two_bank_reuse=true` | 提案未显式列 key（仅标题/§0） | `:6` 有 | 报告/结果 meta 必须显式；并写两 bank 非独立验证、非池化 |
| `blind=false` / `blind_to_trigger_evidence=false` | `:7` 写 `blind=false` | `:6` 写 `blind_to_trigger_evidence=false`；`:8` `human_blind=false` | 建议报告同时出现 `blind_to_trigger_evidence=false` 与 `human_blind=false`；不得写 blind=true/未暴露 |
| `p2r13_result_visible=true` / `p2r14_result_visible=true` | 提案 §0 暗示 | `:6` 有 | 有；另加 `p2r7_result_visible=true`、`p2r8_audit_stop=true`（历史暴露） |
| `design_origin=post_hoc_after_p2r13_and_p2r14_results` | 提案 §0 | `:6` 有 | 有 |
| `researcher_df=unaccounted_post_hoc_design_selection` | `:7` | `:6` 有 | 有 |
| `inference_status=exploratory_only` | `:39` 简写 | `:6` 有 | 有；即使 effective clusters≥10 也必须 exploratory |
| `mcnemar_p=null`（+ reason） | `:39` “无 p” | `:6` 有 | 有；输出必须写 `mcnemar_reason=not_computed_by_design`，不计算任何 p |
| `confirmatory_supported=0` | `:7` | `:6` 有 | 有；整数/字符串全文一致；不得写 confirmatory/预注册确认 |
| 不 pool / 不择优 / 全报 | `:7`,`:23` | `:14`,`:23` | 议题正确；补机器字段 `pooled=false`, `selection_policy="all_pregistered_reported_no_best"`, `best_selected=false`, `k_fixed=60`, `weights_fixed=[1,1]`, `tie_break="(-score,chunk_id)"`, `rank_basis="1-based"` |
| 角色/人工 | 提案未展开 | `:8` 有（cross-family guardrail/非第三独立/非 human；`author_batch_dependence_unidentifiable`；`human_blind=false`；`human_certified=false`） | 有；报告须保留，顾问 `deepseek-v4-flash` 也只是 LLM advisor，不是 human 审定 |

- `p2r15_prereg.md:3` 把 `worker_p2r15_design_audit.md`、`worker_p2r15_stats_audit.md` 列为“依据”；本次审计开始时这两文件均不存在（仅 advisor reply）。若预注册在审计返回前写定，不能声称“审计先于预注册”；最终 manifest 应如实记录文件生成顺序/hash。不得把 Worker25 的静态审计写成“已确认结果”。
- 建议全文统一称“**post-hoc two-bank exploratory repair（frozen analysis plan before FUSE computation）**”，不要称 confirmatory preregistration / 独立验证 / 外部验证成功。

### 2.2 措辞上限与提案/预注册中已存在的边界

- `p2r15_prereg.md:24` 已写：F2 `FUSE vs RERANK` 改善只能写“相对 RERANK 缓解/未回退”；只有相对 BASE 的描述性结果才写“相对 BASE 改善（探索性）”。**需再限定**：
  - “未回退”必须注明参照臂：F2 只能指“相对 RERANK 未回退/缓解”；F3（相对 BASE 的 `all@10`）才是 BASE 回退护栏，但 F3 不是“安全性/非劣性检验”（无 margin δ，按 `definitions_spec.md §8 S7` 不得写非劣/等效/安全）。
  - 即使 F1 或 F3 为正，也只能写“相对 BASE 的探索性配对点估计”，**不得写“修复成功/修复了 top10 回退/reranker 有效/提升/优于/显著/证明”**。
  - 即使两 bank 的 F1 点估计方向相同，也**不得写“跨 bank 一致/同向/相互验证/泛化/确认”**；只并列两行结果，不做一致性检验/合并 p。
- 提案标题 `p2r15_proposal.md:1` 与 §0 “修复 top10 回退”、§5 “不能说”可保留为草案；**最终报告标题/摘要**应改为“BASE 与 RERANK 顺序的 RRF 融合：两 frozen bank 的 post-hoc exploratory repair”，避免“修复 top10 回退”被读成已成功；若保留“repair”仅作设计标签，不得作结果判断。
- `p2r15_proposal.md:34` 的 `HQ10/HP21` 是笔误（P2R10 为 `HQ21`；`HP21` 是 P2R6B 的 query）；必须在冻结前改，且 prereg 用精确键名。
- `p2r15_prereg.md:39-40` 的不能说清单已有大部分，但**缺**：趋势/边际/接近显著、稳健/robust、非劣/等效/无差异、安全、跨 bank 一致/同向、修复成功/修复了回退、验证了 P2R-13/P2R-14、预注册确认、`frac_positive` 当后验概率、把 F3 当非劣/安全终点、把 P2R6B 说成外部验证或独立复制、把 P2R-7 D_B100 当本轮基线。§7 给出完整表。

## 3. 审计点 2：Reporting hierarchy、多重性与事后换指标风险

### 3.1 预注册 hierarchy 评估

| family | 对比（两 bank 分别） | 角色 | 指标（canonical 建议） | 审计意见 |
|---|---|---|---|---|
| **F1 primary** | `FUSE_RRF_B100 − BASE` | primary（唯一 primary family；2 个 bank-specific contrast） | `all_required_units@5;B=100` | 保留；不建议改 primary；两 bank 分别报，不合并 |
| F2 secondary | `FUSE_RRF_B100 − RERANK` | secondary repair check | `all_required_units@5;B=100` 与 `all_required_units@10;B=100` | 保留两个指标；两指标都报；不得把 F2 all@10 升为 primary |
| F3 secondary | `FUSE_RRF_B100 − BASE` | 回退护栏/安全性终点（非修复目标） | `all_required_units@10;B=100` | 保留；建议改称“回退护栏（rollback guardrail）”；不做非劣检验 |
| F4 descriptive | BASE / RERANK / FUSE 三臂全表、rank-change/churn、acceptable 移动 | descriptive | all@5/all@10/unit recall/any/doc_rep/candidate/槽位/churn | 保留；只描述、无推断检验、无 p |

- **共 8 个 bank-contrast**（F1 2 + F2 4 + F3 2），另有 F4 三臂描述表与两 bank 各自敏感性。按 `definitions_spec.md §8 S6/S8`，即便无 p/无确认性，也必须**全报**，不得只报有利 contrast、不得事后换 family/role/指标。无 p 时不需 Holm/Bonferroni，但报告须明示“no confirmatory inference; no multiplicity-adjusted p; all contrasts reported descriptively”。
- **F1 与触发证据的关系**：触发证据是 P2R-14 的 `all@10` 18→14（`p2r14_report.md:37-43`），而 F1 primary 是 `all@5`。顾问 `advisor_reply_p2r15.md:23` 明确建议保留 `FUSE−BASE all@5` 作 primary、不要在看见 rerank 回退后改成 `FUSE−RERANK all@10`。**结构上可保留**，但报告必须在 hierarchy 表旁明确：
  1. F1 检验的是“FUSE 相对 BASE 的 all@5 点估计”，**不是**“修复 all@10 回退”的直接检验；
  2. `all@10` 回退由 F2（vs RERANK）与 F3（vs BASE）分别覆盖；
  3. 若 F1 负而 F2/F3 正，**不得**把 F2/F3 改称 primary 或据此改写主结论；只能按预注册 secondary 报告；
  4. 若 F1 正，也只写“F1 primary 相对 BASE 的探索性点估计”，不能写“修复成功”。
- **F3 不是安全/非劣终点**：`p2r15_prereg.md:21` “回退护栏/安全性终点”中的“安全性”是运营意义（防止回退），不是统计 NI/safety；没有预注册 margin δ、样本量/功效、cluster-aware CI 全落非劣界内（`definitions_spec.md §8 S7`），因此不能说“非劣/安全/无回退”。建议表述为“F3: BASE all@10 rollback guardrail (descriptive; not NI)”。
- **多重性/选择风险清单**：指标多（all@5/all@10、unit recall、any、doc_rep、candidate、槽位、churn、rank），敏感性 25+13 个子集，bank×contrast×metric 组合多；且两 bank 历史上已被探索。风险不在“p 值多重比较”（无 p），而在**事后选指标/选 bank/选子集/称 best**。缓解已在提案/预注册体现大半；必须再加：
  - `selection_policy` 禁止 best；所有预注册 contrast/敏感性必须落 JSON 与报告（含负/空/不可评估）；
  - 不新增融合权重/k/阈值/臂/指标作为 secondary；敏感性只作 post-hoc，不得替代 F1；
  - 不因 F2 或 F3 好看而改变 F1 的地位；不因两 bank 结果不同而只报一个；
  - F4 的机制诊断不做因果推断，不得写“瓶颈已证/排序是原因”。
- **是否应改 endpoint/结构？** 结论：**不修改预注册 hierarchy**。保持 F1 primary 两 bank 分别、F2/F3 secondary、F4 descriptive；仅补上述精确命名、公式、字段与禁止规则。若考虑增加 endpoint（如 co-primary F1+F3、或把 unit recall 升 secondary），会引入额外多重性并有事后换指标风险，不建议在冻结前新增。

## 4. 审计点 3：统计必报口径、公式与敏感性

### 4.1 每个 contrast 的必报头/字段（两 bank 各自）

每个 `(bank, family, arm, ref, metric)` 至少包含：
- `bank`（P2R10 / P2R6B）、`n=24`、`units=48`（m=2）；依赖：P2R10 `docs=43, topics=13, doc_components=19, shared_docs=5, shared_doc_queries=10, shared_acceptable_chunks=4, shared_chunk_queries=8, endpoint_A/B/overlap=22/24/3, near_dup=HQ10,HQ21`；P2R6B `docs=46, shared_docs=2, shared_doc_queries=3, shared_acceptable_chunks=2, shared_chunk_queries=3, multi_acceptable=HP13-A,HP31-B, doc_components=22, endpoint=23/24/1, near_dup=HP03-B/HP12-A(LCS51),HP08-A/HP32-A(LCS24), topic=unavailable`。
- `family`（F1/F2/F3）、`role`（primary/secondary/descriptive）、`arm`/`ref`、`metric` canonical（含 `;B=100`）、`definition_version=rag-def-v3-20261224`、`stats_version=rag-stats-v3.1-20261224`。
- `a,b,c,d`、`tie`、`delta_sum`、`delta_pp`、`b_queries`/`c_queries`（pid、A_doc、B_doc；P2R10 加 topic）、`per_query_delta`；`tie` 必须定义为 **`a+d`（两臂同结果）**，不是 `b+c`；`a+b+c+d=24`，`delta_sum=b−c`（本次从 p2r13/p2r14 results 核对：all@5 P2R13 a=5,b=6,c=1,d=12,tie=17；P2R14 a=2,b=6,c=4,d=12,tie=14；all@10 P2R13 14,4,2,4,tie=18；P2R14 11,3,7,3,tie=14）。
- `mcnemar_p=null` 与 `mcnemar_reason="not_computed_by_design"`；不要 JSON 缺字段；不计算/不报告 exact p；若 schema 需要 `mcnemar_p_descriptive_unclustered`，值也只能为 `null` 并同带 reason。
- query bootstrap（`unclustered_display`）、doc two-way pigeonhole、node single-weight、topic（P2R10）/unavailable（P2R6B）、LODO full、discordant、effective clusters、status/tags、`all_zero`、`frac_positive`。
- `definitions_spec.md §8 S9` 必报：b,c、two-sided exact p（此处 null 但需标 reason）、query bootstrap CI（标 unclustered）、doc-cluster CI、LODO 范围、doc reuse、discordant doc/fact 簇数、family、posthoc 标签、有效簇警告。`metric_registry.md §5` 额外要求 `pigeonhole_CI_doc_cluster_sensitivity_posthoc`、`node_single_weight_CI_doc_cluster_sensitivity_posthoc`、`LODO_range_pp`、`discordant_unique_docs`、`discordant_doc_components`、`doc_reuse`、`author_dependence`、`tags`。

### 4.2 公式（固定；本次审计给出实现必须写死的版本）

1. **2×2 / Δ**：arm 命中 `y_a(q)∈{0,1}`，ref 命中 `y_r(q)∈{0,1}`；`a=#(1,1)`, `b=#(1,0)`, `c=#(0,1)`, `d=#(0,0)`；`n=24`；`tie=a+d`；`Δ_sum=b−c`；`Δ_pp=100*(b−c)/24`。`p2r15_prereg.md:20-22` 的 `F2/F3` 各 metric 都按此算。
2. **Query bootstrap**：`d_q=y_a(q)−y_r(q)`；`B=5000`，`seed=20261241`；每次从 24 个 query 有放回抽 24 个，计算均值，取 2.5%/97.5% 分位为 `ci95_pp`；`mean_pp`、`frac_positive`；`all_zero=all(d_q==0)`；`tag="unclustered_display"`。**不得**把 CI 当 p/显著性；`frac_positive` 不是后验概率（`definitions_spec.md §8 S8`）。
3. **Doc two-way pigeonhole**：`D` 为该 bank 全部 unique docs（P2R10 43、P2R6B 46）；每次 `W_A ~ Multinomial(|D|; 1/|D|)`、`W_B ~ Multinomial(|D|;1/|D|)` 独立；`w_q=W_A(A_doc(q))*W_B(B_doc(q))`；`Δ_h=Σ_q w_q d_q / Σ_q w_q`；若 `Σ w=0` 丢弃并计入 `zero_weight_draws`；`denom_min_med_max` 对非零权重求和统计；报 `weighted_diff_pp, ci95_pp, frac_positive, zero_weight_draws, B, seed, support="all 43/46 unique docs (A/B each 43/46 draws)", tag="posthoc_exploratory_sensitivity"`。**禁固定除以 n**（不能写 `Σw_q d_q / n` 或 `/24`）；`p2r14_metrics` 的 `den=Σw` 是参照实现。
4. **Node single-weight**：每个 physical doc 一个 `W(d) ~ Multinomial(|D|;1/|D|)`，A/B 共用；`w_q=W(A_q)W(B_q)`；其余同 pigeonhole；`support="single weight per 43/46 docs"`；`tag=posthoc_exploratory_sensitivity`。
5. **Topic cluster（仅 P2R10）**：13 topics；`W_t ~ Multinomial(13;1/13)`；`num=Σ_t W_t * Σ_{q∈t} d_q`；`den=Σ_t W_t * n_t`；`Δ_topic=num/den`；报 `cluster_sizes`、`zero_weight_draws`、`denom_min_med_max`、`ci95_pp`、`frac_positive`、`B=5000, seed=20261241`、`tag=posthoc_exploratory_sensitivity`。`p2r13_metrics.py:127-131` 是冻结参照实现。P2R6B **只写** `topic_cluster_CI_posthoc={"status":"topic_cluster_unavailable","reason":"old P2R-6B bank has no topic_batch mapping"}`；不得用 doc 代替 topic 或静默跳过。P2R10 的 LODO topic 可选（既有 P2R13 有）；若不做，须预先写明“LODO 仅 doc”或注明偏差，不能事后选取。
6. **LODO doc（成组删 query）**：对每个 `d∈D`（43/46），`Q_{-d}={q: A_doc(q)≠d 且 B_doc(q)≠d}`（删该 doc 涉及的**全部** queries，不拆 shared）；`Δ_{-d}=100*Σ_{q∈Q_{-d}}d_q/|Q_{-d}|`；报 `min=[Δ_pp,n_rem,doc]`、`max=...`、`n_docs=43/46`、`sign_flip`、`hit_zero`、`n_rem_dist`、**全量列表**（建议 `full` 落 JSON，参照 `p2r14_rerank_results.json:40` 现有 full 列表）。必须核对 `n_rem_dist`：**P2R10 = 38×23 + 5×22**；**P2R6B = 44×23 + 2×22**（本次从 gold 独立复算）。`sign_flip`：Δ0>0 时 `min<0`，Δ0<0 时 `max>0`，Δ0=0 时 `any(Δ≠0)`；`hit_zero=any(Δ=0)`。LODO 是稳健性描述，不是 CI/p；LODO 全正不等于稳健（n=24、CI 可跨 0、effective<10、all@10 可负）。
7. **Discordant / effective clusters**：`Dq=b_q+c_q`；`discordant_unique_docs`=Dq 的 A/B doc 并集（P2R10 all@5 既有 14；P2R6B 19，仅作参照）；`discordant_doc_components` 按既有 P2R13/P2R14 口径：Dq 内两 query 若共享任一 A/B doc 则连边，求连通分量数（`eval_p2r14_metrics.py:150-160`）；P2R10 `topic_components = len(set(topic_batch(q) for q in Dq))`；**effective_clusters = min(doc_components, topic_components)（P2R10）/ doc_components（P2R6B）**，每 contrast 单独算；若 `Dq=∅`，记 `0/vacuous`，不得把 0 当强证据；`<10 → exploratory_only`，但**即使 ≥10，post-hoc/无 p/two-bank reuse 也一律 `exploratory_only`、`confirmatory_supported=0`**。注意 P2R10 的 19 个 query components 是整 bank 依赖，不是 contrast 的 effective_clusters；不能用 19/22 代替 discordant components。
8. **Top5 churn/rank changes（F4 描述性）**：沿用 `eval_p2r14_metrics.py:201-216`：`top5_set_churn=|set(arm5)−set(ref5)|`（两 top5 均 unique，等价对称差/2）；`top5_order_churn=#[i: arm5[i]≠ref5[i]]`；`unit_rank_delta=rank_arm−rank_ref`（first rank；无则 None）；报 `promoted`（rank 变小）与 `demoted`（rank 变大）及 unchanged/None 计数，并分别对 BASE→RERANK、BASE→FUSE、RERANK→FUSE 报。机制诊断中“被 rerank 移出 top10 的 unit”须明确定义为 `base_top10_cov=1 且 rerank_top10_cov=0` 的 `(pid,label)` 单元，FUSE 统计其中 `fuse_top10_cov=1` 的个数及分母；不得把 query 当 unit 或把 48 units 当独立样本。

### 4.3 必报敏感性清单（两 bank 各自，全部 post-hoc；不得替代 F1；全报/不择优）

**P2R10（沿用 `p2r13_rerank_results.json.sensitivities` 全部 25 项）**：

| 敏感性键 | 排除/保留（n） | 备注 |
|---|---|---|
| `exclude_shared_doc_queries` | 排除 shared-doc 10 题，n=14 | `HQ07,HQ10,HQ14,HQ15,HQ16,HQ17,HQ20,HQ21,HQ22,HQ26` |
| `exclude_shared_chunk_queries` | 排除 shared-chunk 8 题，n=16 | `HQ07,HQ10,HQ14,HQ15,HQ17,HQ21,HQ22,HQ26` |
| `leave_one_shared_doc_out_<5 docs>` | 各 n=22 | `2502.19982`,`2506.23611`,`2507.05248`,`2509.13211`,`2510.00705` |
| `leave_one_shared_chunk_pair_out_<4 pairs>` | 各 n=22 | `HQ07/HQ15`,`HQ10/HQ21`,`HQ14/HQ22`,`HQ17/HQ26` |
| `drop_HQ10`, `drop_HQ21`, `drop_HQ10_HQ21` | n=23,23,22 | near-dup HQ10/HQ21 |
| `exclude_touch085` | n=6 | 与 `stratum_not_touch085` 同一子集 |
| `exclude_both085` | n=14 | 与 `stratum_not_both085` 同一子集 |
| `exclude_touch090` | n=22 | 与 `stratum_not_touch090` 同一子集 |
| `exclude_touch080` | **n=0** | **空子集：必须 `evaluable=false`/NA，不得报 Δ=0** |
| `exclude_both080` | n=2 | 极小，仅描述 |
| `stratum_touch085` / `not_touch085` | n=18 / 6 | closest-old 分层 |
| `stratum_both085` / `not_both085` | n=10 / 14 | 同上 |
| `stratum_touch090` / `not_touch090` | n=2 / 22 | 极小/大层；仅描述 |

- P2R10 等价关系（本次静态核对）：`leave_one_shared_doc_out_2506.23611 == leave_one_shared_chunk_pair_out_HQ07_HQ15`；`2507.05248 == HQ10_HQ21 == drop_HQ10_HQ21`；`2509.13211 == HQ14_HQ22`；`2510.00705 == HQ17_HQ26`；`exclude_touch085 == stratum_not_touch085`；`exclude_both085 == stratum_not_both085`；`exclude_touch090 == stratum_not_touch090`。报告须注明这些是重复子集/重叠结构，**不得数成多条独立稳健性证据**。

**P2R6B（沿用 `p2r14_rerank_results.json.sensitivities` 全部 13 项）**：

| 敏感性键 | 排除/保留（n） | 备注 |
|---|---|---|
| `exclude_shared_doc_queries` | 排除 `{HP03,HP12,HP39}`，n=21 | 与 `exclude_shared_chunk_queries` **同一子集** |
| `exclude_shared_chunk_queries` | n=21 | 同上，不是两条独立证据 |
| `leave_one_shared_doc_out_arxiv:2502.03373` | n=22（删 HP03,HP39） | 与 `leave_one_shared_chunk_pair_out_HP03_HP39` 同子集 |
| `leave_one_shared_doc_out_arxiv:2504.03234` | n=22（删 HP03,HP12） | 与 `leave_one_shared_chunk_pair_out_HP03_HP12`、`drop_HP03_HP12_near_dup` 同子集 |
| `leave_one_shared_chunk_pair_out_HP03_HP39` | n=22 | 同上 |
| `leave_one_shared_chunk_pair_out_HP03_HP12` | n=22 | 同上 |
| `drop_HP13_multi_acceptable` | n=23 | 多 acceptable A |
| `drop_HP31_multi_acceptable` | n=23 | 多 acceptable B |
| `drop_HP13_HP31` | n=22 | 两 multi 题 |
| `exclude_HP03_translation_fail` | n=23 | P2R-7 Hy4.1 audit `fidelity_ok=false`（修饰范围）；必须保留并披露 |
| `drop_HP03_HP12_near_dup` | n=22 | LCS=51 |
| `drop_HP08_HP32_near_dup` | n=22 | LCS=24 |
| `drop_both_near_dup_pairs` | n=20 | 两题对 |

- 每个子集须报 **F1/F2/F3 各自 Δ**（F1: FUSE−BASE all@5；F2: FUSE−RERANK all@5 与 all@10；F3: FUSE−BASE all@10），并带 `n`、`pids`、`evaluable`、arm/ref hits、`b,c,tie`。空子集记 `evaluable=false`；不要对子集跑 p/选择 best；不要宣称“全部敏感性均非负”（除非逐项核对且限定在具体 contrast/metric；unit-level/all@10 可能为负）。
- P2R15 应把两 bank 的敏感性键名在 prereg 中**逐项写出**，而非“shared docs/chunks、near-dup、nearest-old 分层/排除”的缩写；至少写出上表全部键名/子集，否则实现容易漏项（尤其 `stratum_not_*`、`exclude_touch080` 空集、`drop_HP13_HP31`、`drop_both_near_dup_pairs`、`leave_one_shared_*`）。

### 4.4 必报指标/字段缺口与空式风险

- `p2r15_prereg.md:32-36` 已列大部分 arms/contrasts；但输出 JSON/报告应明确包含：`definition_version`, `stats_version`, `candidate_pool_label="B=100"`, 每 arm 命名（`BASE`/`RERANK`/`FUSE_RRF_B100` 或与 p2r13/p2r14 保持可追溯映射），以及 `non_gold_doc_slots`、`any_unit@5`、`doc_represented@5`、`unit_recall_micro/macro@5`、`candidate_all@100`、`candidate_unit_recall`、`doc_coverage@100`、`unit_first_rank@top50`/`@top100`（带 `;B=100`，确认是 top100 前缀，不是 B=50 独立池）、`top5_unique_docs`、`repeat_slot_rate`、`gold_acceptable_slots`、`top5_set_churn/order_churn`、rank changes。
- **空式/恒真/误读风险**：
  1. `candidate_all@100`/candidate recall/doc_coverage 三臂相同是 FUSE 为原 top100 permutation 的代数结果，**不是增益**；且 P2R6B 两臂均为 **23/24**（HP19-A 778 miss），不是 24/24；不得静默 drop HP19。
  2. `mcnemar_p=null` 不等于 p=1；`b=c=0`/全 tie 不是“无差异/等效”；CI 跨 0 不是“无效应”；`frac_positive` 不是后验概率；`all_zero` 需显式标记；不得写“趋势/边际/接近显著”（`definitions_spec.md §8 S8`）。
  3. LODO 全正不是“稳健/确认”；LODO 不是 CI/p；`effective_clusters<10` 强制 exploratory，≥10 也仍 exploratory；`Dq=∅` 时 effective=0 为空式，不得写“簇少所以保守”掩盖没有 discordant。
  4. 48 units 嵌套（m=2），`micro=macro` 是代数结果；不得当 n=48 独立样本做 unit-level p/CI；multi-acceptable 的 `HP13-A`/`HP31-B` 任一 acceptable chunk 命中即覆盖，`gold_acceptable_slots` 可计 2 槽，不等于两个独立证据单位。
  5. `doc_coverage@100` 是 doc 级，不等于 acceptable chunk/unit 覆盖；`doc_represented@5` 必要非充分；`top5_unique_docs`/`repeat_slot_rate` 仅冗余诊断。
  6. P2R6B 无 topic：不得报 topic bootstrap/跨 topic 泛化；`topic_cluster_unavailable` 必须实际写入结果。
  7. P2R15 的 `FUSE` 只在两 bank 各自内做配对；不得将两 bank 合并成 n=48/汇总 p/合并 CI；不得把 P2R13/P2R14 当作 P2R15 的确认或重复；不得把 `P2R-7 D_B100`、`A2`、`BM25_only`、`ZH_RRF` 当本轮对照/竞争基线。
  8. `all@5` 是 quote-anchored required-unit retrieval coverage，**不是 answer accuracy/faithfulness/完整 RAG/多跳**；无生成/答案/人工评估。

## 5. 审计点 4：可执行 sanity / 负控（含空式/恒真风险）

> 原则：每条都应有“已知坏样本/注入必红”；检查结果、输入 hash、负控输出落 JSON。下表“现状/缺口”为对 p2r15 提案/prereg 的静态核对（本次未运行任何 P2R-15 检查脚本；尚无脚本）。

| ID | 检查/断言 | 通过条件 | 已知坏样本/负控（必须红） | 现状/缺口 |
|---|---|---|---|---|
| **C01** 资产/protected hash | 读取并校验 p2r13 raw `b8a4…`、p2r14 raw `fa00…`、两 gold、两 bank、p2r13/p2r14 results、两 manifest、definitions/registry；对 protected 前后 SHA 一致 | 任一项 mismatch/missing → Stop；`protected_sha_before==after`；输出仅 `p2r15_*` | 改 1 byte/删文件/改 gold/改 manifest/改 hash 常量、把缺失当 None 通过 → 必红（p2r14 selfcheck 的 `null` 当通过是反例，不可复制） | `prereg.md:27` 仅泛称；须加 pinned 清单（§1.1 表）与 fail-closed 语义；**不能只信 manifest**，需同时 pin 两 manifest SHA |
| **C02** 输入结构/候选/置换 | 每 bank 24 q；BASE/RERANK len100 unique、id 范围（P2R10 0–1240；P2R6B 0–1523）、集合相同；24/24 Base≠RR；top5/10/50 前缀；gold query 集=raw query 集 | 本次 raw 已全部成立；若任一失败 Stop | 少/多/重复 id、池外 id、改 top5 前缀、把 P2R14 的 `ZH_RRF_B100`/`bm25_top100` 当 BASE、BASE==RERANK 全同 → 必红 | `prereg.md:28` 基本有；须写清 `BASE` 映射（P2R13 `base_top100`；P2R14 `EN_RRF_B100`）；断言 `n_diff_queries=24/24` 与拒绝 ZH/BM25 |
| **C03** BASE/RERANK 基线回归 | 用 P2R15 自己的指标代码独立重算 BASE/RERANK 的 all@5/all@10（及 unit recall、any、doc_rep、candidate、first-rank）并与 `p2r13_rerank_results.json`/`p2r14_rerank_results.json` 比较 | 两 bank 已知值：P2R13 base 6/16、rerank 11/18；P2R14 base 6/18、rerank 8/14；candidate 24/24 vs 23/24；P2R6B HP19-A 778 miss；P2R6B top100 None=1 | 改一条 top5/错 gold/用错 BASE 字段/把 unit 当 query/把 B50 当 B100 → 必红；若只硬编码期望而不比对 results 全字段则不够 | **prereg 未明确要求**；P0 增加；这是防止 P2R15 metrics 实现 bug 的 known-answer 回归（不涉及 FUSE 计算假设） |
| **C04** 融合公式独立复算 + hand-computed known-answer | 独立实现（非同一函数）按 `score(c)=1/(60+rank_base(c))+1/(60+rank_rerank(c))`（**1-based rank**；rank 1 → 1/61）、`(-score, chunk_id)` 排序；24/24 全 top100 与写入一致；另用人工 small fixture 验证顺序与分数 | 独立复算 24/24；small fixture 含 ties、非对称 rank、已知正确 top100 逐位一致；score 允许 1e-12 级浮点误差 | 0-based rank、平均而非求和、权重不等、k 用错、tie 丢弃 chunk_id、只比 top5 不比 top100、同函数复算（同 bug）→ 必红；fixture 不能只选结果恒等输入 | `prereg.md:29` 有“独立重算”；须把 1-based、sum、exact tie、hand fixture、独立实现、score/order 双比写死；须先跑 C03 |
| **C05** self-fusion 恒等 | `RRF(BASE,BASE)==BASE`、`RRF(RERANK,RERANK)==RERANK` 24/24 | 24/24 逐位；仅证明排序/单调评分路径，不证明融合逻辑正确 | **恒真风险**：对任意单调 `f(rank)` 的 self-fusion 都恒等；0-based/weight/mean 错法也可能通过；须与 C04 small fixture、不等权/交换控制（见下）并用；不能作唯一“融合正确”证据 | `prereg.md:29` 有；须标“tautological identity, only sort sanity”；补 unequal-weight 控制：`2×BASE+RERANK` 与等权在 ≥1 query 不同（否则融合逻辑对权重失明）；交换两列表顺序应同分（tie-break 仅按 id，不依赖输入顺序） |
| **C06** k=61 负控 | 审阅/重算 k=61 与 k=60 的 top100 差异 query 数（只记数，不作臂/不择优） | 记录 `k61_diff_queries` 与 `k61_identical_banks`；**若实现/复算错误 → 红**；若两 bank 全同，记为 `k_inert`，不是自动失败（见左） | `prereg.md:29/39` 把 k=61 叫“错误 k”且“必须 ≥1 query 不同，否则 Stop”——k=61 只是替代先验、不是错；若数据上恰好全同，合法实现也会被误停，且这是结果依赖判据；应改为“敏感性/非空式控制”：全同则报告 k 不敏感、不得宣称 k 选择有影响；不得把 k=61 当臂/选 best | **P0 修正**；建议命名 `k61_sensitivity`；可保留 `if k61 differs report count`，不设为 Stop（除非复算不一致/代码错误） |
| **C07** 常数分数 tie 负控 + 真实 tie | 合成固定乱序 fixture：错误 key `(-score)` 保留原序；正确 key `(-score,chunk_id)` 按 id 升序；两者不同；并统计真实 FUSE 的 tied scores 并断言同分按 chunk_id 升序 | 合成 fixture 非已排序输入；`good==sorted(ids)`、`bad==原始乱序`、`good!=bad`；真实 FUSE 同分对按 id 升序（若存在）；记录每 query tie 数 | 用已排序输入（恒真）、实现漏 chunk_id、只断言 `bad!=good` 而不查 good 值、真实 FUSE 有 tie 却未验证 → 必红；p2r13 raw 有 2 个、p2r14 raw 有 3 个等值 rerank ties（HQ06/HQ25；HP04/HP25/HP37），可作为对照 | `prereg.md:29` 有合成 tie 负控；须写 fixture 非有序、错误 key 结果检查、真实 FUSE ties 统计；本轮未计算 FUSE tie 数（未核） |
| **C08** FUSE permutation / candidate 不变 | FUSE top100 是原 top100 permutation（对 BASE 与 RERANK 两个 set 都相等；len100 unique）；top5/10/50 为 FUSE 前缀；candidate_all@100/candidate recall/doc_coverage 逐 query 与 BASE/RERANK 相等 | P2R10 24/24、100%、24/24；P2R6B 23/24、97.92%、24/24；per-query 全等；HP19-A 778 miss 不可消失 | 丢/重/加池外 id、FUSE 用交集或只融 top50、把 candidate_all 写 24/24、把不变性当增益 → 必红 | `prereg.md:12,29` 有 permutation/prefix；须补 P2R6B 期望值与 per-query 断言；`candidate` 标签“护栏非增益” |
| **C09** bootstrap seed/固定分母 sentinel | `random.Random(20261241)`、B=5000；同 seed 重跑完全一致、换 seed 改变；全零输入 `all_zero=true`、CI=[0,0]；合成异权输入下固定 `/24` 实现与加权分母不同 | 合成非零变化；same-seed 一致；fixed-denom 对照必输出不同（sentinel 红） | 改 seed 不影响（硬编码）、固定除 24/除 n、漏 zero_weight、把全零当换 seed 变化 → 必红 | `prereg.md:34` 与 `:30` 要求 seed 合成；须分 query/pigeonhole/node/topic 各自测；本轮未运行（未核） |
| **C10** pigeonhole / node / topic | 按 §4.2 公式；support 43/46；denom/zero/CI/frac_positive；P2R10 topic 13；P2R6B unavailable | 本次仅核 docs 43/46 与 P2R10 topics 13；P2R6B topic_batch 全 None；公式静态核对；实际 bootstrap 数值未复算 | 把 denom 固定 n、把 query 重抽样当 pigeonhole、把 topic 当 doc、P2R6B 报 topic、漏 support/zero/denom → 必红；注意 `frac_positive` 非后验 | `prereg.md:34` 有要点；须补 topic 公式、P2R6B unavailable 对象断言、denom 期望范围；P2R10 43 docs / P2R6B 46 docs 已核 |
| **C11** LODO 完整性 | 全 43/46 docs 逐个成组删 query；`n_rem` 分布 P2R10 38×23+5×22、P2R6B 44×23+2×22；full 列表、min/max、sign_flip、hit_zero | 本次从 gold 独立复算 n_rem 分布成立；实际 LODO 数值待 P2R15 计算（未核） | 共享 doc 只删 1 query、漏 doc、n_docs≠43/46、只存 min/max 无 full、把 LODO 当 CI/p → 必红；`rem` 空不应出现（本数据无） | `prereg.md:34` 只列 n_rem/sign_flip/hit_zero；**缺 full 与 n_rem 分布期望**；P0 补（参照 p2r14 full） |
| **C12** effective clusters / discordant | 每 contrast 算 discordant queries、unique docs、doc components、P2R10 unique discordant topics 与 effective=min；P2R6B only doc；<10 → exploratory；`Dq=0` → vacuous | 本次只核整 bank components 19/22 与 topic 13；P2R15 的 discordant 需运行后算（未核） | 用整 bank 19/22 当 effective、用 b/c 个数当 components、Dq=0 仍称有效簇、effective≥10 就允许确认 → 必红 | `prereg.md:34` 有“min with topic components”；须写明连通分量定义（与 p2r14 一致）、always exploratory 与 0/vacuous |
| **C13** 敏感性完整/重叠/空集 | 两 bank 全 25/13 键；每子集报 F1/F2/F3 Δ、n、pids、evaluable；空集不报 Δ0；等价值注明 | 本次列全键与等价关系（§4.3）；实际 Δ 待 P2R15 计算（未核） | 漏键、把空集 `exclude_touch080` 报 Δ=0、把 n=21 同一子集数成两条独立证据、只报 F1、选 best/删负结果 → 必红 | `prereg.md:35` 过简；`proposal.md:34` HP21 笔误；P0 补全表与规则 |
| **C14** 报告标签/禁词实际扫描 + 注入必红 | 扫描最终 `p2r15_report.md` + results meta + manifest：必需标签全在；禁词仅在“不可说/否定”上下文；缺标签/空/截断/命中 → fail | 本次静态审阅 `p2r14_report_check.py:4-19`：`required` 列表短、`bad` 列表缺“修复成功/跨 bank 一致/确认/有效/成功/安全/非劣/趋势/稳健”等；`scan_text` 遇任意 `不/非/仅/不是/禁止/不可` 整行跳过（过度放行）；注入只 `assert nonempty`，未逐条断言 | 注入坏样本必须让每类都红：`修复成功`、`reranker 有效`、`cross-bank 一致`、`泛化`、`确认`、`显著`、`p=0.01`、`非劣/等效`、`趋势/接近显著`、`pooled p`、`all@5=answer accuracy`、`48 units 独立`；注入到含“不/仅/非”的行也要红；删 `confirmatory_supported=0`、空/截断文件也要红 | `prereg.md:30` 有“实际扫描+注入坏样本”；**须写扫描器规格**；不能直接复用 p2r14 逻辑；落盘 report_check JSON + 注入输出；完成后才可写“全部通过” |
| **C15** protected hash fail-closed 细项 | 期望字典缺键/None 必须断言失败；核对 p2r13/p2r14 manifest 内部条目与当前文件一致；记录 before/after；禁止写旧文件 | 本次核对两 manifest 36/36、38/38 全一致；P2R15 运行前后须再核 | `exp is None` 当通过（p2r13 selfcheck `is not False` 反例）、manifest 被改仍放过、只核输出不核输入、写 `p2r13_*`/`p2r14_*` → 必红 | `prereg.md:27` 有要求；须给 pinned 清单（§1.1）与 fail-closed 代码；p2r14_manifest 未自我收录，需 pin 其 SHA |
| **C16** 指标标签/臂/role/版本 | 结果含 definition/stats version、canonical `;B=100`、arm 映射、family/role、每个 contrast/敏感性全报；无 best/p | 待 P2R15 输出（未核）；P2R13/P2R14 存在 arm summary key 缺 `;B=100` 的历史问题，P2R15 不应复制 | 缺版本/写 B50 为 B100、把 F2/F3 标 primary、arm 映射错、缺 sensitivity、加 best 字段、算 p → 必红 | `prereg.md:32-36` 框架有；须写输出 schema 与 canonical 字段；全报 |
| **C17** 报告/结果一致性 | 报告数字（计数/CI/LODO/敏感性）必须与 results JSON 逐项一致；报告标签/权限/边界与 meta 一致；无 FUSE 结果不得预写 | 自动比对 report↔results；固定 hash；本轮未运行（未核） | 报告写 24/24 candidate（P2R6B）、报告漏负结果、报告写“修复成功/确认”、报告与 JSON 不一致、提前写“全部通过” → 必红 | `prereg.md:30` 有自检但未写 report↔results 比对；P1/P0 建议纳入 selfcheck |
| **C18** manifest/日志/隔离/时序 | manifest 记录所有输入/输出/脚本/模型未调用/seed/B/k/公式/checks/before-after；输出仅 `p2r15_*`；日志完整；无重试/网格/选 best | 本次无 p2r15 资产；p2r13/p2r14 manifest 可作为字段模板 | 写旧文件/缺 manifest/改参数重试/隐藏失败/silent fallback/无日志、声称 Worker24/25 审计先于 prereg 而实际不存在 → 必红 | 待建；P0 记录 audit 时序与 hash；不要以 mtime 代替冻结证明 |

## 6. 必须修改清单（冻结/运行前；P0 必须，P1 建议）

### P0（必须在计算任何 FUSE 前完成；否则不得开跑）

1. **历史暴露/标签（`p2r15_prereg.md:6-8`）**：把 `:7` “两者已被 P2R-11..14 多轮探索”拆开改正：
   - P2R10 = P2R-11（A2 merge）、P2R-12（dense query language）、P2R-13（rerank），same-bank 第 3 次；`p2r13_result_visible=true`；
   - P2R6B = P2R-6B 建 bank、P2R-7 翻译/分解/检索（`D_B100 all@5=11/24`、`A2=12/24` 可见）、P2R-8 decomposition audit Stop、P2R-14 rerank；`p2r7_result_visible=true`、`p2r8_audit_stop=true`、`p2r14_result_visible=true`；
   - 补 `two_bank_reuse=true`、`blind_to_trigger_evidence=false`（及 `blind=false`）、`design_origin`、`researcher_df`、`inference_status=exploratory_only`、`mcnemar_p=null`+reason、`confirmatory_supported=0`、`pooled=false`、`selection_policy="all_pregistered_reported_no_best"`、`best_selected=false`；角色/`human_blind=false`/`human_certified=false`/`author_batch_dependence_unidentifiable` 保留。写明两 bank 非独立验证、非外部验证成功。
2. **敏感性清单精确化（`p2r15_prereg.md:35`、`p2r15_proposal.md:34`）**：改 `HP21`→`HQ21`；逐项列出 §4.3 的 P2R10 25 项、P2R6B 13 项及 n/子集；写明 `exclude_touch080`(n=0) `evaluable=false`、等价子集/重叠不计独立证据、每子集报 F1/F2/F3 Δ、全报不择优；P2R6B 明确 `HP03` 翻译 audit `fidelity_ok=false` 与 `exclude_HP03`。
3. **统计公式/字段写死（`p2r15_prereg.md:34-36`）**：补 §4.2 的 1-based rank、`tie=a+d`、`Δ_sum=b−c`、query bootstrap、pigeonhole 随机分母、node、P2R10 topic 公式、P2R6B `topic_cluster_unavailable`、LODO 全量 + n_rem 分布（**P2R10 38×23+5×22；P2R6B 44×23+2×22**）、effective clusters 定义、`Dq=0` vacuous、`all_zero`/`frac_positive` 标注、`definition_version`/`stats_version`/tags、`unit_first_rank;B=100`、churn/rank 定义、机制诊断分母；明确始终 `exploratory_only`（即使 effective≥10）。
4. **基线回归 + candidate 期望值（`p2r15_prereg.md:29` 前加）**：P2R15 代码先独立复算 BASE/RERANK 并比对 P2R13/P2R14 既有结果（all@5/all@10/候选/unit 指标）；P2R6B `candidate_all@100=23/24`、HP19-A chunk 778 miss、`candidate_unit_recall=97.92%`、`doc_coverage=24/24`、`unit_first_rank@top100 None=1`；P2R10 24/24、100%、24/24、None=0；任何不一致 Stop。历史既有值不得当 P2R15 新结果。
5. **负控规格重写（`p2r15_prereg.md:29,39`）**：
   - self-fusion 恒等标为“sorting/monotonicity sanity，恒真，不证明融合逻辑”；加 hand-computed toy（1-based、ties、非对称）与不等权/交换负控、独立实现复算（C04）；
   - `k=61` 改称 `k61_sensitivity`，不是“错误 k”；不把“≥1 query 不同”当 Stop；全同记 `k_inert`；差异数记录；不得把 k61 当臂/选 best；
   - constant tie 负控固定非有序 fixture；断言错误 key 保留乱序、正确 key 升序、两者不同；另统计真实 FUSE ties 并验证 chunk_id 升序（本次未算，未核）；
   - bootstrap 加 fixed-denom sentinel、all_zero、same/diff seed；LODO 完整性；空集敏感性与 `evaluable=false`。
6. **Protected hashes fail-closed（`p2r15_prereg.md:27`）**：在 prereg 或冻结 `p2r15_protected.json` 列出 §1.1 全部资产 + pinned SHA（含 `p2r13_manifest.json` `1fae…`、`p2r14_manifest.json` `02a4…`）；缺期望/None 必红；before/after 一致；核对 p2r13/p2r14 manifest 条目与当前文件（本次已核 36/36、38/38）；输出仅 `p2r15_*`；不得覆盖旧文件。
7. **报告扫描器（`p2r15_prereg.md:30`）**：不要把 p2r14 的“含否定词整行跳过”直接搬来；改为：扫描最终报告 + results meta + manifest；必需标签精确匹配；禁词表按 §7 扩展（含修复成功/跨 bank 一致/确认/有效/显著/非劣/等效/趋势/稳健/安全/合并 p/answer accuracy 等）；否定仅限“不可说/不能说/禁止”专用区块或明确句法；注入坏样本覆盖每类 + 含“不/非/仅”行 + 缺标签 + 空/截断文件，**每条都断言红**；落盘 `p2r15_report_check.json`；扫描未通过前不得写“全部通过”。
8. **表述边界补齐（`p2r15_prereg.md:21,24,39-40`）**：F3 改“回退护栏（非 NI、非安全终点）”；F2 “相对 RERANK 缓解/未回退”注明参考臂；F1 仅“相对 BASE 的 all@5 探索性点估计”，不是修复 all@10；禁止“修复成功/reranker 有效/跨 bank 一致/同向/泛化/确认/验证了 P2R-13/14/预注册确认”；补“趋势/边际/接近显著/非劣/等效/稳健/安全/无差异”禁语；`all@5≠answer accuracy`、48 units 非独立、LODO/CI/effective 非确认性、不选 best、不合并 p 保留；报告标题去掉“修复 top10 回退”或仅作设计标签。
9. **输出 schema/冻结脚本/审计时序（`p2r15_prereg.md:3,27`）**：明确输出文件名/schema（raw、results、selfcheck、report、manifest、report_check）；脚本/参数/公式 hash 先冻结；不加载模型/不新检索；manifest 记录所有输入/输出/环境/seed/B/k/检查结果；Worker24/25 文件在本审计开始时未见，最终 prereg/manifest 如实记录审计与 prereg 的实际先后；若 prereg 在本审计后修改，记录新 hash/版本，不能倒填“先前冻结”。

### P1（建议同时改）

- P2R10 可加 topic LODO（既有 P2R13 有此字段）或明确“本轮 LODO 仅 doc”；若加，必须同样 post-hoc 描述、不是 CI/p；P2R6B 不可用 topic。
- 保留 P2R13/P2R14 的 arm 指标全表（含 `unit_recall_micro/macro@5`、`any@5`、`doc_represented@5`、槽位、first-rank、churn），避免只报少数指标造成选择性报告；所有额外指标标 descriptive；不新增 secondary contrast。
- 规范 canonical metric id（`all_required_units@5;B=100`、`all_required_units@10;B=100`、`candidate_all_units@100`、`doc_coverage@100`、`unit_first_rank@top50;B=100`/`@top100;B=100`）；可用短名做展示别名，但 JSON 以 canonical 为主。
- 报告/JSON 明确 `doc_reuse` 与 endpoint 字段（P2R10 22/24/3；P2R6B 23/24/1）、endpoint A/B unique、queries_on_shared_docs、shared_chunk_queries、`author_dependence`；P2R10 43 docs / P2R6B 46 docs 是 support，不是 n=43/46 独立 query。
- 建议在 prereg 中加“触发数字表”（P2R13 6/16→11/18；P2R14 6/18→8/14）并标“仅历史触发，不是 P2R15 结果”；避免报告混淆。
- 若报告需要给“两 bank 并列叙述”，只用两行独立表 + “不 pool/不合并检验/不称一致/不称泛化”；可写“P2R15 在该两 bank 上的 post-hoc 探索性结果”，不得写“跨 bank 验证”。

## 7. 不可说清单（禁词/禁句；报告扫描器按此扩表）

| 类别 | 不可肯定性使用 | 可说/替代 |
|---|---|---|
| 定位/确认 | confirmatory、确认性证据、预注册确认、独立验证、外部验证成功、验证了 P2R-13/P2R-14、跨 bank 一致/同向/互相验证、泛化、外部泛化、独立复制、外部验证成功 | “post-hoc two-bank exploratory repair；`exploratory_only`；`confirmatory_supported=0`；两 bank 分别报告、不 pool；仅在该 bank 固定 raw 顺序上的描述性点估计” |
| 修复/有效性 | 修复成功、修复了 top10 回退、reranker 有效、rerank 有效/提升/优于/更优、FUSE 有效/提升/改善（无限定）、显著/显著提升/证明、优于 BASE/RERANK | F1/F2/F3 按 §3 的参考臂限定：“F2 相对 RERANK 缓解/未回退（探索性描述）”；“相对 BASE 的 all@5/all@10 探索性点估计（描述性）”；不写修复成功/有效/显著 |
| 泛化/外推 | 泛化、跨 topic 泛化、可外推到其他 bank/corpus/模型/reranker/真实用户/生产/SOTA、两 bank 独立样本 | “只限 P2R10/P2R6B 各自 24 queries、48 units、固定 top100、固定融合 k=60；无模型调用/无新检索；不 pool” |
| 统计/空式 | 显著、p<.05、p=0.01、significant、mcnemar p=1、CI 跨 0 说明无差异、非劣/等效/无差异/安全、趋势/边际/接近显著、稳健/robust、LODO 全正即稳健、frac_positive 当后验概率、有效簇可确认、把 0 当空式通过、选 best、合并 p | “`mcnemar_p=null (not_computed_by_design)`；`unclustered_display`；`posthoc_exploratory_sensitivity`；`effective_clusters<10 → exploratory_only`；LODO 是稳健性描述不是 CI/p；`frac_positive` 不是后验；全报不选 best” |
| 终点/安全 | F3 是安全/非劣终点；FUSE 安全；F3 未回退即成功；all@10 修复目标已达成；把 F2 all@10 当 primary | “F3 = BASE all@10 回退护栏（descriptive; 非 NI/非安全终点）；所有 family 全报；primary 固定 F1，不因结果切换” |
| 机制/因果 | 机制成立、排序/选择是瓶颈已证、纯语言因果、reranker 因果、融合通过消除 tradeoff 已证明 | “rank-change/churn 仅描述性；不推断机制/因果” |
| 答案层/样本 | all@5=answer accuracy/faithfulness/引用正确/完整 RAG/多跳；48 units 独立/n=48；24 query 独立 cluster 推断；candidate 恒等=增益；doc_represented=acceptable 覆盖；all@5 上限 24/24（P2R6B） | “quote-anchored required-unit retrieval coverage；n=24 paired；48 units 嵌套 m=2；P2R6B candidate_all=23/24（HP19-A 778 miss）；candidate 恒等（per-query）是护栏非增益” |
| 竞争/历史 | 与 P2R13/P2R14 合并/汇总 p/合并 CI；P2R-7 D_B100/A2 当本轮基线；BM25_only 是竞争基线；ZH_RRF 是语言控制；两 bank 是 external validation | “P2R13/P2R14 仅触发/基线回归参照；P2R-7 D_B100/A2 是历史暴露；两 bank 不 pool；不比较 P2R-5/BM25/ZH；P2R6B 非外部验证” |
| 角色/人工 | DeepSeek/Hy4.1/本地 reranker 是独立人工审计、human gold、人类校准、独立作者、author-cluster robust | “DeepSeek/Hy4.1 cross-family guardrail（非第三独立/非 human）；本地 bge-reranker-base 非审计/human；`author_batch_dependence_unidentifiable`、`human_blind=false`、`human_certified=false`” |
| 实现/日志 | 无模型调用但实际调用；跳过 preflight；负控失败仍继续；post-hoc 改 k/权重/阈值/臂/primary/替换 bank；隐藏负结果/偏差 | “无模型/无新检索/仅确定性融合；preflight/负控/哈希/报告扫描任一失败即 Stop；所有偏离/负结果/空子集如实记录；不选 best” |

## 8. 未核与限制

1. **未计算 FUSE**：本文未生成任何 P2R-15 FUSE 顺序/分数/指标、未预测其方向；文中触发数字/基线/候选覆盖均为 read-only 复算或读取既有 P2R13/P2R14 结果；P2R-15 的实际 F1/F2/F3、CI、LODO、敏感性、churn 均**未核（尚未产生）**。
2. **未运行任何 P2R-15 代码**：审计时不存在 `p2r15_*.py`、raw/results/selfcheck/manifest；只有 `p2r15_proposal.md`、`p2r15_prereg.md`、`advisor_reply_p2r15.md`。故 §5 的检查是设计规格/静态核对，不代表已通过；p2r15 的实际实现、路径、异常处理未核。
3. **未运行模型/检索/rerank/DB**：未加载 bge-reranker-base/MiniLM/DB；模型 hash 仅在 manifest 层记录、未重新计算大文件（本次 hash 计算只覆盖 §1.1 小资产；两 manifest 全部条目与当前文件比对包含模型文件哈希，但未验证其加载/推理行为）；P2R-15 不应调用模型。
4. **未重跑 bootstrap/CI**：未独立重跑 P2R13/P2R14 的 5000 次 query/pigeonhole/node/topic bootstrap；其公式从 `eval_p2r13_metrics.py` / `eval_p2r14_metrics.py` 静态读取；P2R15 需独立实现并回归 BASE/RERANK 已知值。
5. **未逐条核提案示例**：`p2r15_proposal.md:5` 的逐 unit rank 例子（HP04-A 7→13 等）未核；触发总数 6→11/16→18、6→8/18→14 已独立复算并一致。P2R10 near-dup LCS=30 来自 p2r13 报告，未独立复算；P2R6B near-dup LCS=51/24 已从 gold 读取。
6. **未审 Worker24 设计审计**：审计时 `worker_p2r15_design_audit.md` 未出现；无法互核 Worker24 结论；本文件仅 Worker25 统计/声明审计。`p2r15_prereg.md:3` 引用两 worker 文件为“依据”，时序需如实披露。
7. **未改旧文件**：本次只有只读命令；未写任何 p2r13/p2r14/bank/gold/raw/results/manifest；新建文件仅本报告 `worker_p2r15_stats_audit.md`。哈希/计数以本报告 §1 所示为准。
8. **不确定项标「未核」**：P2R15 的 FUSE 实际值、实际 FUSE ties、实际 bootstrap/CI/LODO/effective clusters、实际报告扫描结果、实际 manifest、以及 P2R15 是否会在 prereg 修改后重跑均**未核**。

## 9. ≤500 字摘要

Worker25 静态审计（未算 FUSE/未跑模型/未改旧文件）：已核两 raw 24×100 unique/permutation、BASE≠RERANK 24/24、gold 48 units、两 bank 依赖与 candidate@100（P2R10 24/24，P2R6B 23/24）、两 manifest 全一致、触发 6→11/16→18 与 6→8/18→14。P0：prereg:7 误称两 bank 均经 P2R-11..14（P2R6B 实为 P2R-7/8/14，补 HP03）；:35 敏感性过简（HP21→HQ21）；补 LODO 全量/n_rem、topic 公式、effective 定义、candidate 期望、BASE 回归、融合负控；self-fusion 恒真、k61 非错 k；protected hash fail-closed；报告扫描器扩禁词注入必红。保留 F1 primary、F2/F3 secondary；全报不 pool/不择优/无 p；exploratory_only、confirmatory_supported=0。
