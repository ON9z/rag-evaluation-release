# P2R-10 fresh-for-P2R-9B query bank 报告（2026-12-27；探索性，非 confirmatory）

> 预注册 `p2r10_prereg.md`（关系预筛先跑后记，非前瞻；披露）；顾问 `advisor_reply_p2r10.md`；Worker15 `worker_p2r10_audit.md`。**Hy4.1 独立语义审计 34/34 完成；clean 32/34；final bank 24 条已冻结 `p2r10_bank.json`（sha `310ee0b0…`）。** 未做检索/decomp/QA；不称 confirmatory/成功泛化；`confirmatory_supported=0`。

## 1. 已完成流程与数字
- ext-only 语料 `p2r9b` 255 docs/20 topics；候选同 topic BGE mean-chunk embedding top-2 union **390 pairs**（255 docs covered；pool_sha `6eb4d3c3…`）；与旧/旧 bank pair/doc ID overlap 0（ext-only；但 topic/embedding 邻接非独立，Worker15 披露 265/390 pairs 触及 nearest-old cos≥0.85）。
- Relation judge 全判 390（DeepSeek v4 flash；head `12ed5e43…`；26 batches；parsed 390/390；**yes 178=45.6%**；率远高于旧 23.6%，Worker15 p<1e-10；同 family 预筛非人工真值）。
- Attempt：seed20261239，cap≤2，40 pairs HQ01..HQ40、70 docs、max doc use2；pairs_sha `a22e0b11…`；与 final24/P2R-6B/旧 pairs overlap 0（Worker15 独立复现；脚本硬编码需披露）。
- Author v4.2（DeepSeek v4 flash；5×8；40/40 parsed）：**valid 34 / invalid 5 / unusable 1**。
  - invalid 5：HQ28 `quote1_title_only`；HQ05/HQ08/HQ30/HQ37 `duplicate_bank_quote`（cap≤2 shared docs 导致同 quote；intra-bank guard）。
  - unusable1：HQ31（低秩理论综述 vs 量化微调方法，作者判无直接对照）。
  - Validator 版本序列（Worker15 披露）：v1 错连旧DB（valid0/38 quote_not_in_chunk）→ 修 ext DB（valid32）→ author 后/审计前修 title_head 全标题+≤3 token Latin phrase mask（valid34；HQ13/14/23进、HQ28出）；v4.2-ext sha `40c97e5b…`；25% mask cap 未实现（继承）；不再改。
  - flags 0；max mlcs4/token_run1；HQ10/HQ21 shared doc 2507.05248 quote LCS30（near-dup，披露）。
- Hy4.1 semantic prompts：34 valid → **9 batches**（seed20261240；head `e4f603c5…`）；预注册 §3 文字写“batch4”系笔误，实际 frozen meta 为 9 batches。

## 2. Hy4.1 语义审计（34/34 complete，全部为真 Hy4.1 flash）
- 9 个接受批次文件的“已消耗 | 成本 | 模型”页脚均为 `Hy4.1 flash` / `hy4.1-flash-paid`：batch3（0.8，23:24）、batch4（0.86，23:25）为前一晚付费额度；batch1/2/5/6/7/8/9 为 2026-12-27 13:50–13:56 生成（消耗 0，限时免费）。
- **错模型输出全部隔离未入 gate**：13:33–13:46 错选产生的 MiniMax-M4 四批（batch1/2/5/6）与 Hy4/均衡 两次（batch1）保存为 `*_INVALID*.md`，不参与统计。
- 评估脚本修正（冻结前）：`eval_p2r10_semantic_gate.py` 原 glob 把 `*_INVALID.md` 也解析，且排序在合法文件后覆盖 batch1/2/5/6 的 pid，导致 clean 33（HQ23 被错模型判 clean）；已改为只接受 `p2r10_semantic_reply_<数字>.md` 且对每个文件断言页脚模型为 Hy4.1 flash；重跑得 **clean 32/34**。
- 审计结果：expected 34 / completed 34 / missing 0。
  - **clean 32**（natural、one_question、both_required true；mechanical false；text1/2_only false；role=required_fact；leakage false）。
  - unclean 2：**HQ23 `leakage_compression`**（evidence：“Task-conditioned ensemble of expert models与Task-Agnostic Experts Composition在持续学习中的任务适应机制有何关键差异”）；**HQ29 `mechanical`**。
  - 按预注册固定顺序取前 24 clean → **final bank 24 条**：
    HQ01, HQ02, HQ03, HQ04, HQ06, HQ07, HQ09, HQ10, HQ11, HQ12, HQ13, HQ14, HQ15, HQ16, HQ17, HQ18, HQ19, HQ20, HQ21, HQ22, HQ24, HQ25, HQ26, HQ27。
- 不补样、不换 seed、不换 judge、不删题；HQ23/HQ29 保留在审计表中，未重新裁决。

## 3. Bank 冻结后检查（`check_p2r10_bank.py` → `p2r10_bank_checks.json`）
- bank 24 pairs / 48 doc slots / **43 unique docs**；5 个 doc 各用 2 次（2506.23611、2507.05248、2509.13211、2502.19982、2510.00705）。
- **Partial docs 断言通过**：bank docs ∩ {arxiv:2503.11127, arxiv:2601.23149} = ∅。
- old doc ID intersection = ∅；quote 精确重复 0；唯一近重复 quote：HQ10 vs HQ21（同一 shared doc 2507.05248，N-规范化 LCS=30）。
- topic：bank 覆盖 **13/20 topics**（不是 pairs40 的 16/20）；分布：topic4=4、topic15=4、topic12=3、topic1/10/13=2、topic3/5/6/7/17/18/20=1。
- 依赖（同一算法复算 per-doc mean chunk embedding 到最近旧 doc 的 max cosine）：bank 43 docs min/med/max = **0.756 / 0.857 / 0.938**；≥0.85 **26/43（60.5%）**、≥0.90 **2/43（2505.13252→旧池、2509.25241→旧 nearest 在 P2R-6B bank）**；**18/24 pairs 触 ≥0.85**、2/24 触 ≥0.90、10/24 pairs 双方 docs 均 ≥0.85。
- ⇒ bank 只满足 doc/pair-ID disjoint 与 Partial 排除；**不能称“独立新语料/独立 topic”**；后续统计需报告 doc-cluster/topic-cluster 敏感性，且 13 topics/43 docs 为有效簇数上界。

## 4. Worker15 保留发现（未因 bank 完成而消失）
- P2R-9B 的 Partial idx1032 是实质 Partial（doc 2503.11127/2601.23149；非 judge 行错误）；HQ37 含 2503.11127 但已 invalid；2601.23149 未进 pairs40；bank 已断言不交。
- 关系率 178/390 与旧 93/394 差异极大（topic 异质 8–92%）；不能当可复现率/外推 1738。
- 255 ext docs vs 旧 nearest cos median .842；≥.85 105/255；390 池 265 对触 ≥.85；12/20 topics<12；不能称“新独立 topic/完全独立”。
- validator duplicate 仅查 final24 未查 p2r6b_bank；select_pairs overlap 硬编码；quote boilerplate 漏 `code is available at this https url`（4 docs，本批 quotes 未触发）；generic regex 仅表面。
- cap≤2 导致 10 shared docs；valid34 中 15 触及 shared doc；bank 5 docs 复用 / HQ10-HQ21 near-dup。

## 5. 结论与边界
- 达成预注册目标：34/34 审计完成、clean 32≥24、final bank 24 冻结；这是 **fresh-for-P2R-9B 探索性银行** 的构建完成，不是模型性能成功，也不是 confirmatory 证据。
- 未做任何检索/decomp/answer 评估；bank 冻结前未触碰检索。
- `confirmatory_supported=0`；P2R-2 Stop 不翻案；P2R-7/P2R-8 结果不变；不外推 255 docs 以外或 1738 pairs。

## 6. 下一步（须新预注册）
1. 以 `p2r10_bank.json`（sha `310ee0b0…`）为 frozen bank，另行预注册检索/decomp 验证（不得看完结果改 bank/阈值）。
2. 必须纳入：doc-cluster/topic-cluster 敏感性、shared-doc 5 处、HQ10/HQ21 near-dup、13 topics 下有效 N；检索指标仍按 definitions v3/v3.1；n=24 描述性，不做确证推断。
3. 若要 confirmatory：需更大且与旧语料/旧 bank 更独立的 corpus 与 power 计算，另立预注册；不得把本轮当 confirmatory。
