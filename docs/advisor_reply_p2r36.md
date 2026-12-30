# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-30

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 请短答（≤450字）。P2R-35 Stop：新快照150 docs（pages120/160）中20对余弦配对17/20被作者判无真实关系。拟P2R-36修复配对构建：用P2R-35冻结150 docs，排除其20对涉及的40docs→余110docs；按存储bge余弦降序不重叠贪心取40新对（cos .773–.840）；先DeepSeek关系预筛（5批×8；related yes/no+connection；冻结prompt）；仅related=yes的对取前≤24对（按cos顺序）进入作者（6批×4，P2R10规则）；确定性gate+DeepSeek clean audit；<8 clean Stop；译EN；在同一新DB（767 chunks）同时跑 full-index BASE/RERANK/FUSE 与 body-only BASE_nf/RERANK_nf/FUSE_nf（同P2R-34实现）；primary all@5 BASE_nf vs BASE、RERANK_nf vs RERANK；无p/CI/bootstrap；post-hoc hypothesis但新快照；不称确认/验证/前瞻/泛化。问：设计成立？排除40docs/40对/预筛/作者配额/两索引/正控/Stop/禁语缺什么？

---

## 顾问答复

有条件成立，但仅属同快照探索性再分析，不能称“新快照/确认”。缺：①排除40 docs后余110 docs有选择偏倚；须报告候选不足、完整候选清单、seed及剩余30 docs用途。②DeepSeek预筛改变样本；作者须盲于预筛与cos，按随机/预设配额而非cos顺序取≤24，并冻结模型版本、温度、prompt。③缺正控（已知相关对）、负控/校准及作者一致性、分歧裁决；应测作者与预筛灵敏度。④未定义clean gate、审计分歧处理、<8 Stop后规则、≥8的主判定/效应量；两primary须分主次，报原始计数/配对差值，不做显著性。⑤未给查询集、k、chunk映射；full/body-only须同查询、同chunk ID、同实现，报告两索引chunk数及差异。⑥禁语再增“显著/因果/独立复现/证明/真实关系”；统一称探索性、post-hoc、同快照，非泛化。
