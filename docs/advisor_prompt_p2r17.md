你是 RAG 实验审稿人。请短答（中文分点，≤700 字）。

背景：此前仅测 quote-anchor retrieval coverage（all@required_units@k），从未测 answer 层；定义 v3 明说 answer accuracy 未测。拟 P2R-17 探索性 answer-layer 诊断（P2R-10 bank，24 queries/48 units，同生成器）：4 上下文臂 NO_CONTEXT / BASE5（P2R-13 EN_RRF_B100 top5）/ FUSE5（P2R-15 FUSE top5）/ ORACLE2（两个 acceptable chunks，仅上界、非部署）。生成器 DeepSeek v4 flash（与 bank author 同家族，披露），生成 prompt 只含 query+passages（or 无），JSON 24 answers/arm（2 batches×12）。判分：Hy4.1 flash LLM judge 盲化（96 个答案随机中性 jid，不告诉 arm/generator；8 batches×12；给 query+gold_answer+candidate_answer；rubric score 2 correct /1 partial /0 wrong-refusal-empty + both_sides/difference_correct/hallucinated/missing/reason；页脚核验；任一缺失 Stop）。分析：各 arm exact counts、配对 transitions（BASE/NO_CONTEXT、FUSE/BASE、ORACLE/BASE/FUSE）、coverage(all@5 0/1)×score=2 2×2（看 all@5 是否 answer 必要/充分）、逐 query；无 p/bootstrap/CI/confirm；LLM judge limited（仅 Hy4.1 vs DeepSeek generator；非第三家族/非 human）；`confirmatory_supported=0`。

请短答：
Q1) 作为 answer-layer exploratory diagnostic 能否冻结？已知限制/披露还需要什么（同家族 generator/author、judge/clean gate；LLM judge 单一；n=24；gold answer 为 LLM 作者答案非人工）？
Q2) 4 arms（含 ORACLE2）与生成/judge protocol 是否有明显混淆或遗漏？是否应加入 RERANK5 或去掉 FUSE5/ORACLE2？如何避免把 judge score 当 answer accuracy/human gold？
Q3) 预检/盲化/Stop/报告标签与不能说的话（特别是“all@5 必要/充分”“RAG 端到端”“reranker 提升 accuracy”）？
Q4) 可执行修改建议。