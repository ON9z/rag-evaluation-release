# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-28

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。请短答（中文分点，≤700 字）。
> 
> 背景：此前仅测 quote-anchor retrieval coverage（all@required_units@k），从未测 answer 层；定义 v3 明说 answer accuracy 未测。拟 P2R-17 探索性 answer-layer 诊断（P2R-10 bank，24 queries/48 units，同生成器）：4 上下文臂 NO_CONTEXT / BASE5（P2R-13 EN_RRF_B100 top5）/ FUSE5（P2R-15 FUSE top5）/ ORACLE2（两个 acceptable chunks，仅上界、非部署）。生成器 DeepSeek v4 flash（与 bank author 同家族，披露），生成 prompt 只含 query+passages（or 无），JSON 24 answers/arm（2 batches×12）。判分：Hy4.1 flash LLM judge 盲化（96 个答案随机中性 jid，不告诉 arm/generator；8 batches×12；给 query+gold_answer+candidate_answer；rubric score 2 correct /1 partial /0 wrong-refusal-empty + both_sides/difference_correct/hallucinated/missing/reason；页脚核验；任一缺失 Stop）。分析：各 arm exact counts、配对 transitions（BASE/NO_CONTEXT、FUSE/BASE、ORACLE/BASE/FUSE）、coverage(all@5 0/1)×score=2 2×2（看 all@5 是否 answer 必要/充分）、逐 query；无 p/bootstrap/CI/confirm；LLM judge limited（仅 Hy4.1 vs DeepSeek generator；非第三家族/非 human）；`confirmatory_supported=0`。
> 
> 请短答：
> Q1) 作为 answer-layer exploratory diagnostic 能否冻结？已知限制/披露还需要什么（同家族 generator/author、judge/clean gate；LLM judge 单一；n=24；gold answer 为 LLM 作者答案非人工）？
> Q2) 4 arms（含 ORACLE2）与生成/judge protocol 是否有明显混淆或遗漏？是否应加入 RERANK5 或去掉 FUSE5/ORACLE2？如何避免把 judge score 当 answer accuracy/human gold？
> Q3) 预检/盲化/Stop/报告标签与不能说的话（特别是“all@5 必要/充分”“RAG 端到端”“reranker 提升 accuracy”）？
> Q4) 可执行修改建议。

---

## 顾问答复

Q1) 可**条件性冻结**为 answer-layer 探索性诊断，但只能标 exploratory / non-confirmatory，不能称 answer accuracy 验证。冻结前须披露：generator 与 bank author 同为 DeepSeek v4 flash 家族；judge 仅 Hy4.1 flash 单一模型，无第三家族/人工校准；gold_answer 为 LLM 作者答案非人工 gold；n=24、2 batches、无 p/CI；ORACLE2 仅为上界、非部署。补 clean gate：96 答案及 judge 记录 JSON 合法、字段完整、页脚核验通过、中性 jid 映射独立保存；任一缺失/非法即 Stop。

Q2) 4 臂无明显致命混淆，但 ORACLE2 为 2 chunks 而 top5 为 5 chunks，上下文数量/长度不匹配，只能作“oracle 可用性上界”，不可作部署或等量比较；BASE5/FUSE5 同 k，可做系统级描述；NO_CONTEXT 控生成器先验。若目标含 reranker 效应，应加同生成器/judge 的 RERANK5；否则不要提 reranker，且不必为探索性删 FUSE5/ORACLE2。判分只能称“LLM-judge rubric score/判分”，非 human gold、非 answer accuracy；score=2 仅表示该 judge 判 correct，保留子项与理由，报告原始计数和配对转移。

Q3) 预检：冻结 prompt/schema/模型版本/批序；随机中性 jid、批内答案顺序随机；judge 不见 arm/generator；生成 prompt 不含 gold。Stop：任一字段缺失、非法 JSON、judge 缺项即停，异常不静默重试。报告标签：exploratory、n=24、single judge、LLM gold、same-family、ORACLE2 upper bound、confirmatory_supported=0。禁说：all@5 必要/充分（2×2 稀疏且受 judge/小样本影响，只能描述本样本模式）；RAG 端到端；reranker 提升 accuracy；judge 分=answer accuracy/human 正确率；ORACLE2 可达部署。

Q4) 修改：① 协议/README 冻结并写禁用结论；② 加自动校验、coverage join、逐 query 表、transitions、2×2；③ 盲化映射分离并随机化；④ 若要 reranker 结论加 RERANK5 同协议，否则删该主张；⑤ 可选小样本人工盲评校准并报告 judge 分歧；⑥ 输出只写“本探索中 judge=2 的计数/转移”，不写提升、必要、充分。
