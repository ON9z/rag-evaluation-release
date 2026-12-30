# P2R-3 新 pipeline pilot 报告（2026-12-25）→ 预注册过滤管线 Go（final 24 clean；非 confirmatory）

> 预注册：`p2r3_prereg.md`（新 seed 20261231；validator v4.1；两分母 Gate；未改 P2R-2 结论）。顾问：`advisor_reply_p2r3.md`；工人审计：`worker_p2r3_audit.md`、`worker_authorability_prefilter.md`。
> **定性：仅 P2R-3 预注册过滤管线在本 36-attempt pilot 上得到 24 条 clean final set；不是 confirmatory，不是 raw authoring 24/24，不是 560 ready，不是人工金标。P2R-2 的 Pilot Stop 不翻案。**

## 1. 候选池与 attempt batch
- 复用 P2R-2 relation-yes 137 剔除旧 P2R-2 pilot 24 pairs → **113 pair-level held-out**；pair 与旧 pilot 重叠 **0**；文档复用（36 对 72 docs 中 **19** 与旧 pilot 48 docs 重叠）已披露；relation 池含 P2R-2 的非初始 240 扩展 → 只能称 pair-level held-out，不是新独立 relation seed。
- 不做 authorability inclusion veto（顾问/worker3：DeepSeek 同 author family 不得单否且循环）；worker4 的 authorability prompt 只作设计归档。
- seed 20261231 从 113 随机排列，greedy doc-disjoint（集合内 72 docs 互异）取 **N=36 attempt batch**：RP01..RP36（`p2r3_pairs36.json` sha `7da49577…`；内容 sha `a4e58bf0…`）。

## 2. 定义修正 v4.1（修复 P2R-2 伪影）
- **quote**：去空白 N 20–80 且原文 raw≤100；必须逐字在对应 full abstract；保留“至少一个 chunk 完整包含”的绑定校验。→ 本轮 0 个 quote 边界 invalid（P2R-2 为 2/24 跨块）。chunk 500/overlap100/步长400 下 raw≤100 必落入单 chunk。
- **LCS/专名**：不再删除全部 Latin；改为遮蔽 title-head 专名 + 源文本中出现的 identifier token 后：masked LCS≤15（对正文与 quote）；query 连续 Latin token 串命中源文/quote ≥4 token 则 HARD；raw LCS 仅报告。自测：旧 PP20 `Think When You Need` masked_lcs 0/token_run 0（不再误伤）；合成 5-token 照抄 `sentiment is an effective factor` masked_lcs=28/token_run=5 → **红**；合成 `GODE effectively fuses...` → mlcs84/tokrun10 → **红**。
- Worker3 指出首版 `mask_alnum` 删除全部 Latin 导致 LCS 空转、5-token 抄写漏检；已在 validation 前修正（hash 记录在 manifest），未用 P2R-3 结果调参。
- 7-key strict schema；usable=false 显式空字段+note 记 unusable；validator v4.1 无 parse issues。

## 3. Author v4.1 结果（attempt N=36；DeepSeek v4 flash，5 batches）
- parsed **36/36**，schema 全部合规；**unusable 7/36**（RP01/RP10/RP11/RP12/RP15/RP21/RP30：作者判无共同评价维度/单文可答/综述仅背景/无法双文承重）；
- **deterministic invalid 0/36**（invalid rate 0.0%，Wilson 95% 上界 9.6%）；
- **deterministic valid 29/36**（80.6%，Wilson 65.0–90.2%）；flags：RP26 `multi_interrogative_suspect`；其余无 premise/numeric flag；masked spans 如实记录（如 FaithfulRAG/ParamMute/EPPO/ORAC/CompSelect 等）。
- Prompt v4.1：quote raw≤100/N20–80；强化“核心答案不能只由单篇支撑”；其余 v4 单问/双文承重/反泄漏/7-key 不变。

## 4. 独立语义审计（gate judge：WorkBuddy Hy4.1 flash；29/29 完整）
- 独立异家族 Hy4.1（每批回复含 `Hy4.1 flash` 标签；8/8 批验证通过）；审计**全部 29 deterministic-valid attempt pairs**（不只最终24，防选择偏倚）；8 batches，seed 20261232；prompt v4.1（LEAK-DEF-v1：答案性命题泄漏；仅点主题/对象/比较维度不算；正反例含翻译/数字/答案/共同推断）。
- 审计完成 **29/29，missing=0**；结果：
  - **clean 24/29 valid（82.8%，Wilson 65.5–92.4%）**；**clean 24/36 attempt（66.7%，Wilson 50.3–79.8%）**；
  - unclean 5/29：RP22 leakage_compression（“单一嵌入模型层面的整合”压缩复述 quote2 机制命题）；RP23/RP24/RP36 mechanical_parallel（“分别”拼两个独立子问）；RP33 text2_only_can_answer=true + role=background + both_required=false。
  - 最终集 = 固定尝试顺序前 **24 条 clean**：RP02,03,04,05,06,07,08,09,13,14,16,17,18,19,20,25,26,27,28,29,31,32,34,35；无 extra clean；final 24 全部 natural/one_question true、mechanical false、both_required true、text1_only/text2_only false、role required_fact、leakage false（按 clean 定义构造性成立）。
- 本轮按 prereg **未运行** DeepSeek 同家族 triage 作为 gate（避免同 family 单方面 veto；P2R-2 的 DS/Hy 分歧已用于校准 LEAK-DEF-v1，不作为本轮 gate）。
- **唯一非平凡 gate**：独立审计完成 100% 且 clean≥24/36。实测 **24≥24 且 29/29 完成 → P2R-3 pipeline pilot Go**（Wilson 下界 50.3% 说明 yield 不确定性宽；24 恰为门槛，不是宽裕通过）。final-24 natural/one_question/hard-clean 条件按定义恒真，不作独立效度证据（worker3 D9）。

## 4b. 审计局限（worker3 摘要补充）
- LEAK-DEF-v1 与语义 prompt 的负例使用了 P2R-2 争议项 PP08（以及旧 PP18 正例）；这是在旧数据上校准 rubric，非人工金标校准；未对旧正/负控运行独立校准门（worker3 T11）。虽本轮只审 P2R-3 新数据，仍应在后续预注册中先独立冻结 rubric 并做校准；不能把 Hy4.1 判 clean 当人工核验。
- Author prompt v4.1 正文写 LCS≤15（专名除外），未逐字写明 validator 的 masked LCS/token-run 细则；validator 实际执行 entity-aware masking + token-run≥4 HARD；二者方向一致但措辞不完全等价，属已知局限。
- 最终 24 条按预注册从 29 valid 的前 24 clean 选择；clean 恰为 24 未超门槛，yield 置信区间宽（Wilson 50.3–79.8%）。

## 5. 不能说的话 / 局限
- 不能说 P2R-2 因修 quote/LCS 翻案（P2R-2 Stop 仍成立；usable21<22 + PP03 veto）。
- 不能说 raw authoring 24/24 clean：raw attempt 有 7 unusable + 5 unclean；24 clean 是**预注册过滤管线**的最终集。
- 不能说 P2R-3 是 confirmatory/外部复现；113 relation-yes 只是 pair-level held-out，doc 复用 19/72，relation 池含 P2R-2 非初始扩展。
- 不能说 Hy4.1 是人工金标；不能称最终 24/24 clean 证明总体零错误率或原始构念效度；未做人工复审。
- 不能说 560 ready：当前 clean yield 24/36≈66.7%；即使目标 480 valid，按此 yield 需约 720 candidates，且 330-doc 候选池 1028 已 judge 480（137 relation-yes，剩余 113 已用）— 当前 113 池已耗尽；更大规模必须扩 corpus/新预注册，不能从 24 条外推 560。
- 不能说“主题短语一律 leak”或 DS 同族是独立证据。

## 6. 下一步（建议）
1) 冻结 `p2r3_final24.json` 24 条 clean query 作为 **pipeline feasibility bank**（非确认性），可在其上做探索性检索/answer 评估（需预注册、标明非 confirmatory）。
2) 若继续 P2 confirmatory 目标：需外部公开 corpus 扩容（现 330 docs/1028 候选池不足）；新预注册应写明 yield（attempt 24/36）、所需候选数 N（例如目标 480 clean 需 >720 candidates at observed yield）、relation 池容量扩审/新主题取数、power 重算；不得把本轮 final24 当 480 储备。
3) 保留 LEAK-DEF-v1 + 独立异家族 gate + 两分母报告；下一步若改 prompt/validator 视为新版本新 seed，不回溯本轮。

## 7. 文件
- 预注册/审计/顾问：`p2r3_prereg.md`, `advisor_prompt_p2r3.md`, `advisor_reply_p2r3.md`, `worker_p2r3_audit.md`, `worker_authorability_prefilter.md`
- 候选/author：`p2r3_pairs36.json`, `p2r3_pairs36_meta.json`, `p2r3_author_prompts/`, `p2r3_author_reply_1..5.md`, `validate_p2r3_pilot.py`, `p2r3_pilot_validation.json`
- 语义/最终集：`p2r3_semantic_prompts/`, `p2r3_semantic_reply_1..8.md`, `p2r3_semantic_audit_results.json`, `eval_p2r3_semantic_gate.py`, `p2r3_final24.json`
- manifest：`p2r3_manifest.json`
