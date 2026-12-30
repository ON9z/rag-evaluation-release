# 外部顾问答复 · domain=other · provider=deepseek · model=deepseek-v4-flash · 2026-12-25

> ⚠ 触发：外部顾问咨询（五步流程第 4 步）。⚠ 结论**未落地** —— 本页只是提问与答复，动作另记。

## 我的提问（全文）

> 你是 RAG 实验审稿人。P2R-3 预注册过滤管线已 Go：36 attempt → 29 deterministic valid → Hy4.1 29/29 审完 → 24 clean（final 24，Wilson yield 50.3–79.8%）；非 confirmatory；P2R-2 Stop 不翻案。现在拟做下一步 **P2R-4 检索 pilot**（探索性，非确认；不在 final24 上调参）：
> - 数据：`p2r3_final24.json`（24 条 clean query，48 required units；每条 2 个 quote 分别对应 A_doc/B_doc，validation 有 acc1/acc2 0-based chunk IDs）；语料 `rag_p2_arxiv_bge.db`（330 docs/1524 chunks，英文 arXiv 摘要；query 为中文；同 P2/P2R 语料）。
> - 冻结检索基线（同 P1）：BGE-small-zh-v1.5 + query instruction `为这个句子生成表示以用于检索相关文章：`；BM25(jieba,k1=1.5,b=0.75)；RRF k=60；BGE-reranker-base；GPU cuda；B=50 candidate → top5/top10；Dense/BM25/RRF/Hybrid+Rerank 四臂同候选深度/文本。仅跑一次，不调阈值/权重/rerank 模型。
> - 指标（definitions_v3 canonical）：主描述性 `all_required_units@5;B=50`（两 unit 都进入 top5 即 1）；secondary：unit_recall_micro@5/macro@5、any_unit@5、doc_represented@5、candidate_all_units@50、candidate_any_unit@50、candidate_unit_recall@50；报告 exact 24-query mean / 逐条细节，不当 confirmatory；n=24 不跑显著性/不外推。
> - 不使用 `usable`/semantic clean 重选样本；不补样；final24 是由于过滤产生，明确声明是 **post-filter feasibility bank**，不是总体 query 分布代表，也不是原始 P2R-3 构念效度的独立验证。
> 拟问：
> 1) 这个 P2R-4 检索 pilot 是否是 P2R-3 之后正确的最小下一步？还是应先扩 corpus/扩到 560 再检索？考虑到 330-doc 池已无法扩 560、最终24 clean 只是过滤后 bank。
> 2) 检索配置应沿用 P1 BGE-small-zh-v1.5+BGE-reranker-base 吗？BM25 用 jieba 在中文 query vs 英文摘要可能几乎无效（会引入偏置）；是否应加一个跨语言/单词法 baseline 或只报告 BM25 为 frozen baseline 而不据此推断？是否应该只跑 BGE reranker，不比较 mmarco（避免调参/网格）？
> 3) 指标定义有无充要条件问题：all_required_units@5 只说明 top5 覆盖 quote-anchor chunks，不是 answer correctness/semantic sufficiency；`doc_represented@5` 非充分；quote 在 chunks 内可能 acc 多 chunk；要不要报告 candidate@50 定位 candidate vs ranking loss？要不要报告 exact CI（Clopper-Pearson/Wilson）或只报描述性 24 条？
> 4) 是否应做 decomp 子查询 A3？我们尚未给 final24 生成 decomp（需要额外 Hy4.1 WorkBuddy 24 queries；成本较高），先做基线检索 pilot 是否合理？若做，必须新预注册避免在24上选择。
> 5) 请给停止线/不能说的话。问短答。

---

## 顾问答复

1) **结论：先做 P2R-4 检索 pilot 是正确的最小下一步。**  
不要在此时扩 corpus/追 560；330-doc 池本身不可扩到 560，扩池会变成新数据/新协议，不是当前最小验证。final24 明确作为 **post-filter feasibility bank**，只回答“在这 24 条过滤后 clean query 上，冻结检索管线大致表现如何”。必须在报告中写死：不代表总体 query 分布、不是 P2R-3 原始构念效度的独立验证、非 confirmatory。先预注册冻结本 pilot 再跑。

2) **检索配置沿用 P1 冻结基线。**  
四臂 Dense/BM25/RRF/Hybrid+Rerank 同 B=50、同文本、同 reranker，仅跑一次；只保留 BGE-reranker-base，**不要加 mmarco 比较**，否则变成模型选择/调参。  
BM25(jieba) 在中文 query vs 英文摘要上基本不是有效跨语言词法基线：只作为 **frozen legacy diagnostic** 报告，不据此说“BM25 弱/稠密优/RRF 有效”，也不把它用于选择。若必须补跨语言词法参照，应另开预注册 supplemental（固定翻译/分词/一次运行），不要混入本次四臂。  
Dense/Hybrid+Rerank 的解释也受 BM25 污染 RRF 的 caveat 限制。

3) **指标是检索覆盖代理，不是答案正确性或语义充分性。**  
`all_required_units@5` 只表示两个 quote-anchor chunk 是否都进 top5；不是 answer correctness/semantic sufficiency 的充分条件，也不宜宣称为普遍必要。  
`doc_represented@5` 很粗，非充分。若 quote 可落在多个 acceptable chunks，须用 validation 的 acc IDs 定义“任一可接受 chunk 命中即 unit hit”，否则会低估。  
要报告 candidate@50 与 @5 的配对：`candidate_all_units@50` 高而 `all_required_units@5` 低 → 排序损失；candidate@50 低 → 候选生成/覆盖问题。  
n=24 只报 exact 24-query mean + 逐条细节；可附 Wilson/Clopper-Pearson 区间但标注“描述性、非推断”，不跑显著性、不外推。micro/macro、any、doc、candidate 指标按 definitions_v3 预注册。

4) **先不做 decomp A3。**  
当前最小 pilot 应先冻结基线检索；decomp 需额外 Hy4.1 生成 24 条子查询，成本高且改变 query 侧。若做，必须新预注册：固定生成 prompt、全 24 条一次生成、不手改、不按检索结果筛选，作为独立 exploratory stage；不能在看到本次结果后决定。

5) **停止线与禁语。**  
- 停止线：冻结协议→一次运行→描述性报告→停止；不改阈值/权重/rerank 模型/query/样本，不补样，不用 `usable`/semantic clean 重选，不因结果再调参。  
- 不能说：P2R-4 验证了 P2R-3 构念效度；final24 代表总体 query；BM25 弱证明 dense 好；`all_required_units@5=1` 等于答对/语义充分；`doc_represented@5` 足够；pilot 有 confirmatory 结论；可外推到 560/总体；P2R-2 Stop 被翻案。
