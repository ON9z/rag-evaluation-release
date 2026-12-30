# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-24

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。短答：为利用更多可用文档，我们将本地非 FinAgent clean 外部 docs 从 148 cap3 扩到全部 480 docs（84 dirs），构建 `rag_p2_ext_all_bge.db`：5120 chunks、480 docs、old quote leak0、cross?；doc-family（embedding>0.95 连通分量）审计发现：**95 families（最大 component 342 docs！）**，每 family 留最多 chunks 共1485；family cap4 最多 **190 pairs**，cap2 最多95 pairs；若 >0.90 则仅 **57 families**/913 chunks。远低于你 power 计算的无loss n≥360（有loss需>480）和 cap4 独立要求；family giant component 显示大量模板/README/文档近重互相连接。
> 问：1) 是否确认即使全量480本地外部docs，P2 confirmatory 最终仍 No-Go（无需再 semantic audit/author）？2) family=embedding>.95连通分量导致 giant component 342，这个 family 定义是否合理（是否过宽导致把不同文档都算一 family）？要不要用阈值敏感性/强连通 vs 弱连接/去重后语义审计判定？3) 当前最终产出/下一步：写最终 No-Go/外部公开corpus prerequisite 并停；还是其他？请短答，不要客套。

---

## 顾问答复

1) **确认 No-Go（当前证据强）。** 全量 480 docs 不是瓶颈；瓶颈是独立 family/pair 预算：95 families 下 cap4 最多 **190 pairs**、cap2 **95 pairs**，均远低于无 loss 的 **n≥360**；有 loss >480 更不可能。阈值 >0.90 更差（57 families/913 chunks）。语义审计/author 不会增加独立样本，不能救 confirmatory；**无需再 semantic audit/author**。

2) **family=embedding>.95 连通分量作为保守泄漏控制单元合理，作为“语义 family”过宽。** 连通分量是 single-linkage，桥文档可链式合并，giant 342 很可能过并。应做一次低成本自动敏感性：阈值 0.90/0.93/0.95/0.97；**直接边簇 vs 连通分量**；complete-linkage/k-core；先去重（hash/MinHash/near-dup）后重算 family 数、有效 chunks、cap4 pairs。当前相似度图对称，强/弱连通无实质区别；只有有向 kNN 图才需区分。semantic audit 仅在敏感性显示可能拆出 ≥180 families 且 pairs 达 ≥360 时才需要；否则不必要。

3) **下一步：先跑上述阈值/直接边敏感性（自动，非人工）。** 若仍 <360：写最终 **No-Go + 外部公开 corpus prerequisite** 并停止；交付 family 定义与敏感性、pair 预算、power 缺口、old quote leak0、cross-family leakage 状态（未测则标未测）。若敏感性可拆出 ≥180 families 且 cap4 pairs≥360，则不能停在当前 No-Go，转去重+语义审计或换外部 corpus。
