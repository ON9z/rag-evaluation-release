# P2R-17B 提案草案：修正版 answer-layer 诊断（P2R-10 bank；DeepSeek generator + Hy4.1 盲 judge；2026-12-28）

## 0. P2R-17 Stop 回顾与修正目标
- P2R-17 在 judge 阶段 Stop：batch2 复制 batch1（J001–J012），J013–J024 缺失；并且运行后审计发现：(a) NO_CONTEXT 答案含“无材料回答”破坏文本盲化；(b) judge 批次含重复 pid/同题多臂同批/臂不均；(c) ORACLE2 2 chunks vs top5 5 chunks 长度不匹配；(d) prereg 字面禁 quote 不可满足；(e) 提案 4 arms vs prereg 5 arms；(f) 生成 batch 跨条目共享 doc/quote；(g) 无运行前 manifest/QA/selfcheck，审计后到。
- P2R-17B 仅修复上述协议缺陷，不改变科学问题：同生成器下比较 NO_CONTEXT / BASE5 / RERANK5 / FUSE5 / ORACLE2 的 LLM-judge rubric score，并描述 all@5 coverage 与 judge score 的关系；不是 answer accuracy 验证/非 confirmatory；`confirmatory_supported=0`。

## 1. 固定数据/上下文（同 P2R-17，不变）
- P2R-10 bank 24 queries/48 units/43 docs；BASE5=`base_top100[:5]`、RERANK5=`rerank_top100[:5]`、FUSE5=RRF k60(BASE,RERANK) top5（P2R-13 raw）；ORACLE2=两个 acceptable chunks（各 1；2 chunks，非等量上界参照）；NO_CONTEXT 无 passages。
- 上下文文本按列表编号 `[1]..[m]`，body text（可附 heading）；不传 doc_id/arm/coverage/gold 字段。ORACLE2 及检索命中 acceptable chunk 会自然含 quote 文本，这是上下文而非注入；生成 prompt 仅由 query+passages 构成，禁止注入 gold_answer/quote/acc/A_doc 等元数据字段。披露 ORACLE2 与 top5 的 chunk 数/字符长度差。

## 2. 生成（固定）

- 生成器 DeepSeek v4 flash；prompt 模板固定 `p2r17b_gen_prompt_*.md`：**不要求、不提及“无材料回答/材料/passages/检索”**；只要求中文简明比较答案，基于给定 passages（若存在）或已知知识自然作答，不编造，信息不足用自然不确定表述，不提及作答依据/系统提示/检索，只输出 JSON `[{"pid","answer"}]`。
- **防跨条目污染的分批**：24 queries 按固定算法分成 4 batches×6，使同一 batch 内任意两条 query 的文档集合不相交（不共享 doc/chunk；5 对 shared-doc queries 拆到不同 batch）；每 arm 4 calls；共 5×4=20 calls。batch 组成/验证写入 `p2r17b_gen_batches.json`；若无法满足不相交则 Stop。生成 QA：每 arm 24/24 pid 顺序、answer 非空、无 `无材料|未提供材料|没有材料|检索材料|给定材料|passages` 文本（任一出现 → 该臂标记文本暴露并 Stop，不重生成挽救）；prompt 泄漏扫描（无 gold_answer/元数据字段）。
- 生成失败技术重试同 prompt 一次；仍失败 Stop；不按答案质量重生成/筛选。

## 3. Judge（Hy4.1 flash；臂盲；修正批次设计）
- 120 items (5 arms×24) 按以下**平衡不完全设计**分 10 batches×12：pids 分两组 G1=pids[0:12], G2=pids[12:24]；每组 5 个 batch；每个 batch 含该组全部 12 个 pid 各一次；batch k (k=0..4) 中第 j 个 pid 分配 arm=(j+k) mod 5 → 每 batch 每 arm 2–3 条、每 pid 在 5 batch 中各出现一次且 arm 遍历 5 种。**同一 batch 无重复 pid、无同题多臂**；每 batch 12 items。
- 每 item 分配随机中性 `jid`（seed 20261251；映射 `p2r17b_jid_map.json` 独立保存；judge prompt 不含 arm/generator/retrieval/coverage/quote）；batch 内顺序固定 seed 随机。
- Judge prompt 字段：`jid, question, gold_answer, candidate_answer`；D3 明确不看长度/语气/自信/引用数量/模型来源，不脑补；rubric：`score=2 correct`（两侧核心结论+关键差异等价、无实质编造/矛盾）、`score=1 partial`（一侧/缺关键差异/重要限定，无实质矛盾）、`score=0 wrong/refusal/empty`；增加 `refusal_or_empty` bool；字段 `jid,score,both_sides,difference_correct,hallucinated_or_unsupported,refusal_or_empty,missing_key_points,reason`（8 键）。
- 页脚 `Hy4.1 flash` 断言；每 batch reply 需含本 batch 12 unique jid、顺序一致、parse/字段完整；任何 batch 重复/缺失/parse fail/页脚不符 → Stop，不补判、不继续后续 batch、不分析部分结果。运行前先验证 10 个 batch 的 pid 唯一/臂平衡/覆盖 120 个 (pid,arm) 对。
- Judge 是单一 LLM（Hy4.1；与 bank clean gate 同家族；非 human/第三独立）；gold_answer 为 DeepSeek 作者 LLM 答案；generator 与 author 同模型；只作 LLM-judge diagnostic。

## 4. 预检/运行前 manifest/Stop
- 运行前落盘 `p2r17b_manifest_pre.json`（bank/gold/raw/db/prompts/contexts/批设计/模型 hash/protected hashes）并验证；protected 文件前后不变。
- 预检：gold 24/24 answers 非空；BASE/RERANK/FUSE/ORACLE2 上下文 ids/长度/顺序；all@5 coverage 核对 6/11/10/24；batch 设计断言（gen batches docs disjoint；judge batches 12 unique pids、arm counts 2–3、无同题多臂、120 (pid,arm) 全覆盖）；prompt 泄漏扫描（无 gold answer/元数据；quote 合法性说明）；hand fixture 等不适用（无 retrieval 计分）；报告实际扫描（标签/禁词/注入坏样本必红）。
- 指标/分析（同 P2R-17 预注册）：三档 score exact counts、子字段计数、逐 query 表；配对 transitions（NO_CONTEXT/BASE5、BASE5/RERANK5、BASE5/FUSE5、RERANK5/FUSE5、BASE5/ORACLE2、FUSE5/ORACLE2）；coverage×score 2×2 for BASE/RERANK/FUSE（ORACLE coverage=1 单列，NO_CONTEXT N/A）；不做 p/CI/bootstrap/显著性；不称 all@5 必要/充分；不称 answer accuracy/human gold/RAG 端到端/reranker 提升 accuracy。
- Stop/不能说同 P2R-17 修正版；任何协议失败即 Stop，不重开、不补判、不重生成择优。
