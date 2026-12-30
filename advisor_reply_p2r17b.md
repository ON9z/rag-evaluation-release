# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请短答（≤600字）。
> 
> P2R-17 在 judge 阶段 Stop：batch2 复制 batch1（J001–J012），J013–J024 缺失；另有协议缺陷：NO_CONTEXT 答案含“无材料”破坏盲化；judge 批次含重复 pid/同题多臂同批/臂不均；ORACLE2 2 chunks vs top5 5 chunks；prereg 字面禁 quote 不可满足；生成 batch 跨条目共享 doc/quote；无运行前 manifest/QA。
> P2R-17B 修正拟：同 5 臂（NO_CONTEXT/BASE5/RERANK5/FUSE5/ORACLE2）；生成 prompt 不提“无材料/材料/passages/检索”，按文档不相交分 4 batches×6 per arm（5对 shared-doc queries 拆开；无共享 doc/chunk 同 batch）；生成 QA 若答案出现 `无材料|未提供材料|没有材料|检索材料|给定材料|passages` → Stop；judge 用平衡不完全设计 10 batches×12：24 pids 分 G1/G2，每 group 5 batches，每 batch 12 个不同 pid 各一次，arm=(j+k) mod 5 → 每 batch 每臂 2–3 条、每 pid 在 5 batch 遍历 5 arms、无同题多臂同批；随机中性 jid seed20261251；judge 字段 score 0/1/2 + both_sides/difference_correct/hallucinated/refusal_or_empty/missing_key_points/reason；D3 不看长度/语气/自信/来源；任一 batch 缺失/重复/parse fail/页脚不符 → Stop 不补判；运行前 manifest/QA 先落盘；ORACLE2 长度差披露；无 p/CI/bootstrap，确认性 0。
> 
> 请短答：Q1) 该修正版 P2R-17B 能否冻结？Q2) 生成 batch 文档不相交/答案词扫描/ judge 平衡设计是否足够？是否有遗漏阻塞？Q3) 结论边界与不能说的话。

---

## 顾问答复

Q1：不能直接冻结；补齐后可冻结为探索性协议（确认性=0）。仍缺：原 prereg“禁 quote”的正式修订及版本化 manifest；生成/裁判调用隔离与 arm 元数据屏蔽、臂表随机化独立于题序/共享文档并落盘；关键词触发 Stop 后的缺失处置，避免 NO_CONTEXT 天然拒答致系统性中止。

Q2：文档不相交与平衡设计基本可行但不足。生成须明确跨 5 臂也不得同批共享 doc/chunk，或按调用隔离；词表扫描漏“资料不足/无法判断/上下文”等，且不能证明盲化，只能称“arm 标签盲法”；refusal_or_empty/hallucinated 仍可泄臂。judge 每 pid 五批遍历五臂可避免同批同题多臂，但须防跨批记忆/顺序效应及臂表与题序相关。ORACLE2 2 vs 5 chunks 是预算混杂，披露不消除，只能诊断。缺完整运行前 manifest、字段字典、QA 阈值仍是阻塞。

Q3：只能报描述性计数/分数分布和操作失败；不能报 p/CI/显著性、优于/等效、检索方法因果效应、真盲法、同预算公平比较或泛化。不能把“无差异”说成阴证据；ORACLE2 差异不可归因于 oracle 策略。结论仅限本 24 pids、语料与流程，确认性为 0。
