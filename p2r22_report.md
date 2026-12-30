# P2R-22 报告：context-aware judge 同 prompt 三次重复（重测变异审计；2026-12-29）

> 标签：`context_aware_judge_test_retest_variability_audit`；`exploratory_only`；`blind_to_trigger_evidence=false`；`p2r21_result_visible=true`；`confirmatory_supported=0`。
> 预注册 `p2r22_prereg.md`；运行前 `p2r22_preflight.json`/`p2r22_manifest_pre.json`；顾问 `advisor_reply_p2r22.md`；运行前审计 `worker_p2r22_design_audit.md`、`worker_p2r22_stats_audit.md`。n=120（24 pids×5 臂，非独立），无 p/CI/bootstrap。

## 1. 设计
- 复用 P2R-21 完全相同的 120 items / 10×12 批 / J001–J120 / prompt 文件（sha 与 P2R-21 manifest 一致）：D1/H1 用 `p2r21_judge_ctx_new_{bi}.md`，D2 用 `p2r21_judge_ctx_old_{bi}.md`。
- 三个条件各 3 次独立调用（run1 为 P2R-21 冻结结果，run2/run3 新跑）：
  - D1：DeepSeek context+明确化（run1；新 D1b、D1c 各 10 calls）。
  - D2：DeepSeek context+旧 rubric 字面（run1；新 D2b、D2c 各 10 calls）。
  - H1：Hy4.1 context+明确化（run1；新 H1b、H1c 各 10 calls）。
- 新调用 60 个：DeepSeek 40（D1b/D1c/D2b/D2c）+ Hy4.1 20（H1b/H1c）。**D1c batch5 首次 JSON 少 1 条（jid_mismatch:11），按预注册同 prompt 重试 1 次后有效；其余 59 次全部首次有效；无 Stop。** 8 字段/model 头/页脚校验；prompt hashes 与 P2R-21 一致；protected hashes 一致。
- 角色限制同 P2R-21：DeepSeek=generator/author 家族（非独立）、Hy4.1 WorkBuddy=clean gate 家族、LLM gold、无 human anchor、无第三家族、context 暴露臂、n=120 非独立。

## 2. 结果（exact counts；无 p/CI/bootstrap）
### 2.1 同条件三次重复的成对一致性（120 items；3 对）
| 条件 | 对 | exact | adjacent | direction(2 vs<2) | QWK 二次 | 线性 | 无权 | 升/同/降 | mean Δ |
|---|---|---|---|---|---|---|---|---|---|
| D1 | 1-2 | 115/120 (95.83%) | 120 | 116 | 0.9545 | 0.9372 | 0.9224 | 3/115/2 | +0.008 |
| D1 | 1-3 | 114/120 (95.00%) | 120 | 115 | 0.9455 | 0.9244 | 0.9064 | 4/114/2 | +0.017 |
| D1 | 2-3 | 119/120 (99.17%) | 120 | 119 | 0.9911 | 0.9875 | 0.9843 | 1/119/0 | +0.008 |
| D2 | 1-2 | 115/120 (95.83%) | 120 | 116 | 0.9603 | 0.9410 | 0.9220 | 0/115/5 | −0.042 |
| D2 | 1-3 | 114/120 (95.00%) | 120 | 115 | 0.9524 | 0.9295 | 0.9071 | 0/114/6 | −0.050 |
| D2 | 2-3 | 117/120 (97.50%) | 120 | 117 | 0.9765 | 0.9654 | 0.9546 | 1/117/2 | −0.008 |
| H1 | 1-2 | 106/120 (88.33%) | 119 | 108 | 0.8553 | 0.8218 | 0.7926 | 8/106/6 | +0.008 |
| H1 | 1-3 | 108/120 (90.00%) | 120 | 109 | 0.8974 | 0.8585 | 0.8255 | 4/108/8 | −0.033 |
| H1 | 2-3 | 107/120 (89.17%) | 120 | 111 | 0.8909 | 0.8478 | 0.8103 | 4/107/9 | −0.042 |

- D1/D2 三次重复彼此 exact 114–119/120（QWK 0.945–0.991）；H1 三次 exact 106–108/120（QWK 0.855–0.897）。marginals 各对见 `p2r22_results.json`（如 H1 1-2：14/38/68 vs 15/35/70；D1 1-3：12/36/72 vs 13/32/75）。
- 逐臂 score2 每次 run（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）与 range：
  - D1：`[3,14,17,18,20]`、`[3,14,17,18,22]`、`[3,14,18,18,22]`；range 0/0/1/0/2。
  - D2：`[4,15,18,18,22]`、`[4,14,17,17,21]`、`[4,14,17,18,19]`；range 0/1/1/1/3。
  - H1：`[0,13,16,18,21]`、`[3,15,15,16,21]`、`[1,12,14,17,21]`；range 3/3/2/2/0。

### 2.2 跨条件 run 对的 exact 分布 vs 同条件重测（预写规则）
- **D2 vs D1**：9 个跨条件对 exact = 111, 114, 115, 112, 113, 112, 113, 112, 111（中位 112；范围 111–115）；同条件重测 exact = 114–119（6 对：114,114,115,115,117,119）。跨条件对中 **7/9 低于 114**、2/9 落在 [114,119] → 预写判读 `mixed`。
- **H1 vs D1**：9 个跨条件对 exact = 109, 108, 107, 107, 112, 111, 102, 105, 104（中位 107；范围 102–112）；同条件重测 exact = 106–108（H1 3 对）与 114–119（D1 3 对），合并 106–119；跨条件对 7/9 落在 106–108 附近/区间内、2/9 高于 108 但仍低于 D1 重测下界 114 → 预写判读 `mixed`。
- **H1 vs D2**：9 个跨条件对 exact = 104, 105, 106, 110, 109, 108, 103, 104, 103（范围 103–110）；同条件重测 106–117 → `mixed`。
- 预写规则下三组均为 `mixed`：不能写“不可区分”，也不能写“超出本次重复变异范围”。可写的是：D2 vs D1 多数跨条件对 exact 低于同条件重测最低值，但有 2/9 重叠；H1 vs D1 的 exact 与 H1 自身重测（106–108）同量级。

### 2.3 臂级重复（每次 run 的 score2 差，n=24；无负值，含 0 写死）
- D1：FUSE−RERANK `+1,+1,0`；RERANK−BASE `+3,+3,+4`；BASE−NO_CONTEXT `+11,+11,+11`；ORACLE−FUSE `+2,+4,+4`。
- D2：FUSE−RERANK `0,0,+1`；RERANK−BASE `+3,+3,+3`；BASE−NO_CONTEXT `+11,+10,+10`；ORACLE−FUSE `+4,+4,+1`。
- H1：FUSE−RERANK `+2,+1,+3`；RERANK−BASE `+3,0,+2`；BASE−NO_CONTEXT `+13,+12,+11`；ORACLE−FUSE `+3,+5,+4`。
- 0 值出现在 D1/D2 的 FUSE−RERANK 与 H1 的 RERANK−BASE；这些差值在各次 run 间幅度可变（如 H1 ORACLE−FUSE 3–5、BASE−NO_CONTEXT 11–13），不称稳定；无负值。

### 2.4 探索性词法锚（非 LLM；固定 token 化与停用表）
- 各臂 gold_answer ASCII token 召回均值（n=24/臂）：NO_CONTEXT 0.688、BASE5 0.818、RERANK5 0.847、FUSE5 0.797、ORACLE2 0.832。
- 按 judge run1 score 分组均值：score 0：D1 0.640（n=12）/D2 0.651（n=16）/H1 0.644（n=14）；score 1：0.864/0.889/0.848（n=36/27/38）；score 2：0.789/0.794/0.798（n=72/77/68）。**score 1 的 token 召回在三个 judge 下均高于 score 2** ⇒ 该词法锚非单调、不能当正确性或效度代理（部分答案提及模型名但机制/差异不完整）；仅描述。

## 3. 解释与边界
- 同一 context-aware prompt 重测：DeepSeek 三次彼此 exact 114–119/120、QWK 0.945–0.991；Hy4.1 三次彼此 exact 106–108/120、QWK 0.855–0.897。两者使用相同 120 items/prompts/批次，差异仅通道/家族/调用；该观测提示跨 harness 比较的单次 Hy4.1 读数变动幅度（12–14/120）大于 DeepSeek（1–6/120），因此 P2R-21 的 H1_vs_D1 109/120 与 H1 自身重测同量级，单次跨家族 exact 差不能区分。
- D2 vs D1 的 9 对跨条件 exact 111–115 中 7 对低于同条件重测下界 114、2 对重叠 → `mixed`；不能把 111/120 与 114–119 的差异简单归给 rubric 措辞或归给重复变异；P2R-21 “D2→D1 有 9 条变动”仍是描述性观察。
- 臂级：BASE>NO_CONTEXT 在全部 9 次 run 中差值 +10~+13；RERANK>BASE 在 D1/D2 全部为正、H1 出现 0；FUSE−RERANK 在 D1/D2 出现 0、H1 为 +1~+3；ORACLE>FUSE 全部为正但幅度 1–5。均为同 judge、同 24 题的 score2 计数差；不能作因果或质量排序断言。
- 词法锚在 score 1 高于 score 2，说明“模型名/实体提及率”不是分数的单调代理；定义上 score 2 要求两侧核心结论与关键差异，而非实体命中。
- 无 human anchor、无第三家族、LLM gold、DeepSeek 与 generator 同模型、Hy4.1 与 clean gate 同家族、context 长度/空/块数暴露臂、n=120 非独立、无 p/CI/bootstrap；不称 accuracy/因果/确认/可靠/稳定；`confirmatory_supported=0`。

## 4. 不能说的话
- 不能写/暗示：accuracy/准确率/正确率/真值；可靠/稳定/有效/效度/校准/更准/更公平；噪声内/噪声外/纯噪声/上界；因果/家族效应/确认/验证/证明/复现/独立；提升/原判错/修复/偏见或假幻觉已消除；显著/p/CI/bootstrap/泛化/代表性/真盲/human gold/n 独立。
