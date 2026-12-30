# P2R-35 停止报告：新快照配对的 authoring usable 仅 3/20（<8 预注册阈值；2026-12-30）

- 预注册 `p2r35_prereg.md`：新快照 5 类 start=120/160 两页 max40=400 raw；每页 40 条、同类两页无重复；去重后 333→盐哈希截 150 docs（类别 cs.IR 39/cs.CV 34/cs.LG 32/cs.CL 30/cs.AI 15；published 2026-12-15…28）；新 DB 767 chunks（title-only 计入）；20 对（cos 0.840–0.896）；DeepSeek 作者 5 批×4（5/5 首次通过）；**预注册 Stop 条件：eligible <8（clean 后）→ Stop，不检索、不分析、不补题/不换对**。
- 确定性 gate 结果：20 对 → usable **3/20**（P2R35C007, C008, C016）；unusable **17/20**（作者判无共同评价维度/可验证关系）；deterministic excluded 0。
- 处理：按预注册 Stop；不运行 clean audit、不翻译、不检索、不产生 body-only vs full 对照结果；`p2r35_author_answers.json`、`p2r35_deterministic_gate.json`、`p2r35_corpus_docs.json`、`rag_p2r35_corpus_bge.db` 保留为停止记录。
- 观察（诊断，不是结论）：更深分页（start=120/160，published 12-15…28）的候选对按存储 bge-small-zh-v1.5 余弦仍有 0.840–0.896，但 LLM 作者判定 17/20 对无真实可比关系 ⇒ 该余弦配对算法在这些页上的精确率显著低；P2R-34 的 body-only 索引方向在本新快照上**未获检验**（Stop 先于检索）。后续若继续需先改进配对构建（关系预筛/多模型/主题约束），不能在失败后重挑配对。
