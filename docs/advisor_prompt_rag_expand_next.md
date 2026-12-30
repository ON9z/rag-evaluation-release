你是 RAG 实验审稿人。请审查并给出下一步优先级（不要客套）。用户说“继续下一步（随时可以扩）”，但仍要求严格定义/充要条件、不能妄下断言；需要人工的可以交给你（LLM）但必须标 synthetic。

现状（2026-12-23/24，小 pilot）：
- 语料：77 篇私有技术文档（`rag_expanded_bge_v2.db`，7317 chunks，500 字符名义 chunk、MIN_CHARS=10、跳过纯标题、overlap=100）；55 篇 5813 chunks 也有。
- 已修定义：canonical 主检索指标 `gold_doc_keyword_chunk_hit@5`（keyword-anchored，不是 semantic/answer accuracy）；`doc_first_occ_hit@5`/`doc_first_occ_mrr@10`（top50 chunk 去重 doc 排名）；`keyword_in_topk`；`answerability=not_assessed`+`lexical_support_presence`；`metric_registry.md` 冻结口径。
- 切块消融：500 overlap 0 vs 100：rerank orig28 85.71 vs 85.71、para28 85.71 vs 82.14（−3.57, n=28, 不显著；overlap 改变 chunk 数 5813→5380）；300/500/800：rerank 82.14/85.71/89.29，但 800 截断（rerank 168/3959、BGE 373/3959），300 vs 800 差 7.15pp；均非严格单变量。
- 原有 query：orig28+para28(共享事实)+new22(55篇)+expanded22(77篇)，均同作者写过文档，非盲；mmarco rerank 在 orig28 上 span@5 85.71、RRF 64.29、BM25 75.0。
- Advisor-authored synthetic 12 条单证据：quote 32–84 字符，12/12 校验；77篇上 BM25 100%、mmarco rerank 100%、RRF 91.67%、dense 75% → **天花板，无区分度**。
- Advisor-authored 8 条并列双源（conjunctive parallel，非 multi-hop）：每条 2 个必需 quote；77篇 top5：`evidence_recall@5` dense 12.5 / BM25 68.75 / RRF 37.5 / rerank 31.25；`all_evidence_completeness@5` 0/50/0/0%；top50 覆盖与 top5 相同；BM25 vs rerank all−50pp CI[−87.5,−12.5] p=.125 q=.25，n=8 不显著。
- 无 generator/answer judge 评测；无 unanswerable/拒答标注；无第二人类标注者/独立人类作者。
- 本轮查资料（已记 `research_notes.md`）：
  - *Towards Understanding Bias in Synthetic Data for Evaluation* (CIKM 2025)：LLM 合成 test collection 会引入评测偏差；
  - *Beyond Benchmark Scores: How Synthetic and Authentic Query Distributions Diverge in RAG Evaluation* (arXiv 2609.14579)：即使把合成 query 扩到 165 条，类别分布与真实 query 的 JS 距离仍远大于抽样噪声，扩量不能修复分布错配；
  - *Bridging the Gap between Subsampled and Full-Corpus Evaluation* (2026)：只用相关+少量 distractors 的子语料会改变排序，未观测非相关文档的影响需建模；
  - *Recall Is Not Completeness* (NLLP 2026)：recall 高 ≠ 所有必需证据被覆盖，completeness 影响 answer correctness。

请回答：
1) 下一步优先级：A) 扩文档语料（如 77→150/200 篇，测 distractor 稳健性）；B) 扩 synthetic query（例如 12+8→50–100，分层含更多 low-lexical/多证据/受控不可答）；C) 做 answer generation + rubric 小规模 pilot（用固定 LLM generator，标 LLM-judge，未人工校准）；D) 换 reranker（BGE vs mmarco）在 multi8/扩展集上验证；E) 其他。给出排序、每步最小可执行设计与停止条件。
2) 哪些定义/充要条件还有问题？尤其：top50 候选覆盖与 top5 指标、all_evidence_completeness 的 quote 最小集、unanswerable 的受控定义、generator/judge 分开、corpus distractor 扩大时哪些结论不能比。
3) 在“随时可以扩”但无第二人类标注者的约束下，扩什么最有信息量、最不会制造虚假结论？请具体到样本量、分层、主指标和禁止说法。
