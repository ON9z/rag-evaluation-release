你是 RAG 实验审稿人。请短答（≤600字）。

P2R-17 在 judge 阶段 Stop：batch2 复制 batch1（J001–J012），J013–J024 缺失；另有协议缺陷：NO_CONTEXT 答案含“无材料”破坏盲化；judge 批次含重复 pid/同题多臂同批/臂不均；ORACLE2 2 chunks vs top5 5 chunks；prereg 字面禁 quote 不可满足；生成 batch 跨条目共享 doc/quote；无运行前 manifest/QA。
P2R-17B 修正拟：同 5 臂（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）；生成 prompt 不提“无材料/材料/passages/检索”，按文档不相交分 4 batches×6 per arm（5对 shared-doc queries 拆开；无共享 doc/chunk 同 batch）；生成 QA 若答案出现 `无材料|未提供材料|没有材料|检索材料|给定材料|passages` → Stop；judge 用平衡不完全设计 10 batches×12：24 pids 分 G1/G2，每 group 5 batches，每 batch 12 个不同 pid 各一次，arm=(j+k) mod 5 → 每 batch 每臂 2–3 条、每 pid 在 5 batch 遍历 5 arms、无同题多臂同批；随机中性 jid seed20261251；judge 字段 score 0/1/2 + both_sides/difference_correct/hallucinated/refusal_or_empty/missing_key_points/reason；D3 不看长度/语气/自信/来源；任一 batch 缺失/重复/parse fail/页脚不符 → Stop 不补判；运行前 manifest/QA 先落盘；ORACLE2 长度差披露；无 p/CI/bootstrap，确认性 0。

请短答：Q1) 该修正版 P2R-17B 能否冻结？Q2) 生成 batch 文档不相交/答案词扫描/ judge 平衡设计是否足够？是否有遗漏阻塞？Q3) 结论边界与不能说的话。