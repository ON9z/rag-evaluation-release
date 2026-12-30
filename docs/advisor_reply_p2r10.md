# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-26

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2R-9B ext-only corpus Audit Pass with caveats：255 docs/1241 chunks（20 new topics；与旧330及P2R-9 ext ID/title 0 overlap；full 546 quotes exact 0、full 314 QA semantic screening Full0/Partial1=0.32%≤5%；old330 正控48/48 Full6/Partial32）。现拟 **P2R-10 fresh-for-P2R-9B query bank**（exploratory/non-confirmatory；仅该 ext corpus；不动旧 P2R-6B/final24）：
> - 候选 pairs：同 topic batch（255 docs/20 topics；all same-topic 1738 pairs；取每 doc 同 topic 内 BGE top-2 邻居并集 → 390 pairs）；无旧 pair（新 docs）；relation judge 全判 390（DeepSeek v4 flash，同 relation prompt head 12ed5e43；预计 26 batches）。
> - 从 relation-yes 用 seed 20261239 抽 40 attempt（doc cap≤2；若不足则同 seed 重抽 cap≤3；仍不足 Stop；不手工挑）；与旧 bank/最终集 pair/doc 均不重叠（ext docs 0 overlap）。
> - Author prompt v4.2（self-contained 规则+generic deictic regex；同 P2R-6B）；Validator v4.2；attempt 40 全跑；Hy4.1 独立审计全部 valid; clean 定义同前; target 24 clean（clean≥24 取前24；20–23 actual N；<20 feasibility）；不补样；bank 冻结前不检索/decomp；后续验证另名。
> - 风险：255 docs 各 topic 7–20（12/20 <12 underpowered）；relation 率未知；author v4.2 clean yield ~60%（P2R-6B 24/40）。
> 问短答：1) 方案/抽样是否可冻结？2) 390 relation judge all vs sample？3) 40 attempt target 24 是否合理（255 docs下是否需改 N/扩 docs）？4) 停止线/不能说的话。请短答。

---

## 顾问答复

1) **可有条件冻结，但仅作 exploratory。** 冻结前须固定：390 pair 清单哈希（BGE/embedding版本、topic映射、并列规则）、relation judge版本/prompt hash/批处理、seed与cap≤2→≤3的确定性抽样代码、错误/缺失处理、Validator/Hy4.1裁决规则、clean定义与分析计划。未固定不得冻结。注意390是BGE top-2邻域并集，不是1738同topic全集。

2) **建议全判390。** 26 batches成本可控，可得到完整relation-yes抽样框并避免二阶段选择与cap不足。仅在预算强制时才预注册随机子集；那样不得报告relation率或声称代表390候选框。

3) **40 attempt→target 24可接受为探索性上限，不是有把握的产出。** 60% yield下<20约7%、20–23并非小概率；按20–23实际N、不补样正确。255 docs下12/20 topics<12 docs，提高N也修不了topic级功效与聚类问题；若要confirmatory topic级推断，应扩docs/topics并重做audit，而非只加attempt。否则限总量/整体描述，不做topic级外推。

4) **停止线：** 冻结规则下relation-yes不足40个可抽attempt（含cap≤3）、clean<20、任何旧bank/final24 pair/doc重叠、审计失败或争议未裁决、检索/decomp先于bank冻结、或事后改seed/cap/prompt/validator——均Stop；禁止手工挑、补样、回抽或换语料救援。  
**不能说：** confirmatory/代表性/有功效、20 topic或全corpus泛化、relation-yes=人工真值、390=全部同topic pairs、已证明零污染、或未做后续验证就声称检索/QA性能；实际<24不得称N=24。
