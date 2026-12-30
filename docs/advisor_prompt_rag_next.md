你是 RAG 实验审稿人。请严格检查下面“下一步”设计的定义、充要条件、逻辑跳跃与可执行性，给出优先级和停止条件；不要客套。

背景（2026-12-23，小 pilot，非盲、单作者）：
- 语料：55 篇私有技术文档（后扩到 77 篇），Markdown 切节再切 chunk。
- 已完成 P0 修复：
  1) 修正 chunk id 0-based/1-based 错位；按 corpus 重算 acceptable_chunks；主检索指标冻结为 evidence_span_hit@5（top5 chunk 是否命中 gold_doc 内含 gold_keyword 的 chunk）。
  2) v2 chunk 构建：MIN_CHARS=10 并跳过纯标题 chunk；55 篇 5813 chunks，77 篇 7317 chunks；x21 的 45 字符短节恢复可评。
  3) 定义修正：旧 evidence_hit 实为 keyword_in_topk；doc_hit@5 实现是“对完整 top-50 chunk 列表按 doc_id 首次出现去重后的 doc 排名命中”，不是 top-5 chunk 命中，也不是标准 recall；answerability 仅 keyword_span_only_not_semantic。
  4) v2 结果（mmarco rerank, 500 字符 chunk）：orig28 span@5: dense 53.57, BM25 75.0, RRF 64.29, rerank 85.71；paraphrase28: 42.86/67.86/71.43/85.71；new22: 36.36/77.27/54.55/86.36；77 篇 expanded22: 54.55/68.18/72.73/81.82；77 篇 orig28: 53.57/71.43/60.71/82.14。rerank 相对 RRF 方向一致，部分配对 p≈.03/.04 但未校正多重比较且 n≈22–28，查询非盲。
  5) 300/500/800 字符 chunk 敏感性（55 篇 orig28 mmarco, span@5）：rerank 82.14/85.71/89.29，各方法差异均 ≤3.57pp；但 800 有截断（BGE-small 373/3959 token>512，mmarco 168/3959 token>512），300/500 截断 0。
- 仍缺：双人独立标注/Cohen κ（当前只有单作者）、独立作者盲测查询（现有 28+28+22+22 都由同一作者看过文档写成；28 改写与原 28 共享事实）、不可答/拒答负查询、多证据 query 标注、overlap 消融、LLM generator 与 answer accuracy/citation/faithfulness 校准。
- 当前没有第二位人类标注者；不能伪造双人 κ 或“独立盲测”。

请回答：
1) 上述定义/口径还有哪些错误、循环论证、必要/充分条件混淆、知识储备不足？特别检查：evidence_span_hit@5、doc_hit@5（top-50 去重口径）、keyword_in_topk、answerability、gold_spans、mrr@10（实际 doc-MRR）是否命名/定义不一致。
2) 下一步优先级：A) 先做 500 字符 chunk 的 overlap=0 vs overlap=100 消融；B) 用同一作者写新 query 集（无法盲测）；C) 用 LLM 生成“半盲”查询或 LLM 二次标注（只能标为 synthetic/LLM-agreement，不能当人类 κ）；D) 先做小规模 answer eval rubric/gold answer 设计；E) 其他。请给出排序和每一步的准入/停止条件。
3) 在无第二位人类标注者、无可靠盲测作者的约束下，怎样在论文/报告中诚实呈现当前证据，哪些话不能说？如果要得到一个最小但可发表的结论，最低还需要补什么？
4) 请指出任何“代理指标被误当 ground truth”或“比较条件不等价”的风险（如改 overlap 会改 chunk 数/候选池，是否还能叫单变量；800 截断如何表述）。
