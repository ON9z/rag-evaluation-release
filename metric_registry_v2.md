# RAG 实验 Metric Registry（冻结 v2；2026-12-23）

范围：本目录所有 `results*.json`、`annotation_eval.*`、`paired_comparisons.*`、`chunk_sensitivity.*`、`overlap_ablation.*`。
原则：**指标名必须精确到输入集合、候选池、去重规则、cutoff 与 any/all**；名字不得大于实际口径。

## 1. 规范指标名与定义

| canonical name | 精确定义 | 输入/候选池 | 不是什么 |
|---|---|---|---|
| `gold_doc_keyword_chunk_hit@k` | `1[L(q)[:k] ∩ A(q;C) ≠ ∅]`，其中 `A(q;C)={c∈C: doc(c)=gold_doc(q) ∧ norm(text(c)) 含 norm(gold_keyword(q))}`（子串、大小写不敏感；单关键字 any-hit） | `L`：方法返回的有序 chunk id 列表；`C`：指定 corpus DB 的 chunks；id 0-based | 不是 semantic evidence span hit；不是 answer accuracy；不是 recall；不处理多证据 all/recall |
| `gold_doc_keyword_chunk_hit@1` | 只看 `L(q)[0]` 是否在 `A(q;C)` | 同上 | 同上 |
| `required_unit_recall@k`（canonical；旧称 evidence_recall@k） | 对每条 query 的 `m` 个必需 evidence unit（`evidence_units.jsonl`：doc_id + char offsets + quote + required + logic），`covered(q)=#units with L(q)[:k]∩acceptable_chunks(unit;C)≠∅`；`required_unit_recall@k = mean_q covered(q)/m` | 指定 corpus DB；k=5 或 50 | 是必需 unit 命中比例，不是标准 IR recall；unit 的必需性目前由 advisor 模板声明（human_certified=false），未做 answer rubric remove-one 人工认证 |
| `all_required_units@k`（canonical；旧称 all_evidence_completeness@k） | `1[covered(q)=m]` 的样本比例；所有必需 unit 都在 top-k | 同上 | 不是 any-hit；不是 answer correctness；若 m 个 unit 在同 chunk 需按 unit 去重/布尔公式另记（当前 A/B 来自不同 doc） |
| `candidate_any_unit@50` | 任一必需 unit 在 top-50 chunk 候选列表被覆盖的样本比例 | first-stage top-50 chunks | 不能替代 all_required_units；只说明候选池有部分证据 |
| `candidate_all_units@50` | 全部必需 unit 均在 top-50 chunk 候选列表的样本比例 | 同上 | 与 all_required_units@5 的差才度量 top5 排序/截断损失；不能混写成 top5 指标 |
| `doc_coverage@50`（multi 集） | 全部 gold_docs 都在 top-50 chunk 所属文档集合中的样本比例 | 同上 | doc 级候选覆盖，不等价 chunk/unit 级证据覆盖 |
| `negative_lexical_hit@5`（planned designed negatives） | 负例中 `altered_detail`（改写的槽位词）是否出现在 top-5 chunk（若该词在 corpus 全量 lexical absent，则预期恒 0，只作污染诊断） | 指定 corpus | 不是拒答/正确率；没有 generator 时不能测 abstention |
| `negative_origin_doc_hit@5`（diagnostic） | 负例的 answerable twin 原 gold_doc 是否出现在 top-5 chunk 所属文档 | 同上 | 只说明检索仍找到原文档，不等于回答正确或错误 |
| `required_unit_recall@k` 别名 `evidence_recall@k`（multi39 集） | 对每条 query 的 `m=2` 个必需 quote，先按源 doc 定义 `acceptable_chunks(q,quote;C)`；`covered(q)=#quotes with L(q)[:k]∩acceptable≠∅`；`evidence_recall@k = mean_q covered(q)/m` | 指定 corpus DB；top-k 或 top-50 | 是必需 quote 命中比例，不是标准 IR recall（qrels 不完整，只有 2 个必需 quote）；不是 answer correctness |
| `all_required_units@k` 别名 `all_evidence_completeness@k`（multi39 集） | `1[covered(q)=m]` 的样本比例；必须全部必需 quote 都在 top-k | 同上 | 不是 any-hit；若 m 条 quote 来自同一 chunk 需去重语义（当前按 quote 分别计） |
| `any_unit@k` 别名 `any_evidence_hit@k`（multi39 集） | `1[covered(q)≥1]` 的样本比例 | 同上 | 仅 any-hit，不能代表多证据可回答 |
| `gold_doc_quote_chunk_hit@k` | `1[L(q)[:k] ∩ Q(q;C) ≠ ∅]`，`Q(q;C)={c∈C: doc(c)=gold_doc(q) ∧ strip_ws(text(c)) 含 strip_ws(gold_quote(q))}`（advisor-authored 12 条用；quote 32–84 字符，须逐字/仅空白折叠验证） | 指定 corpus DB | 仍是 quote 字符串锚定；不是 answer correctness / semantic entailment；仅用于 synthetic 压力测试 |
| `doc_first_occ_hit@k` | 对方法完整候选列表 `L(q)`（当前 depth=50 chunks）按 `doc_id` 首次出现去重得 `docs(q)`；`1[gold_doc(q)∈docs(q)[:k]]` | top-50 chunk 候选列表（所有方法均为 50；rerank 是 RRF top-50 的重排） | 不是 top-k chunk 中出现 gold_doc；不是标准 doc Recall@k；受 chunk 密度/overlap 影响 |
| `doc_first_occ_mrr@10` | `1/rank`，rank 是 `gold_doc` 在 `docs(q)[:10]` 中的 1-based 位置；不在前10为 0 | 同上 | 不是 chunk MRR；不是全库 doc MRR |
| `keyword_in_topk@k`（旧 `evidence_hit@k` / 结果 JSON `evidence_hit@5`） | `1[∃ c∈L(q)[:k]: norm(text(c)) 含 norm(gold_keyword(q))]`（不限制 doc） | top-k chunk | 不是 evidence recall/accuracy；可能由其他文档/标题碰巧命中 |
| `top5_unique_docs` | top-5 chunk ids 对应的 distinct `doc_id` 数量均值 | 每个查询 top-5 | 不是相关性指标；衡量槽位多样性 |
| `top5_repeat_slot_rate` | `(len(top5_docs_names)-unique_docs)/len(top5_docs_names)` 的均值×100%，重复文档占用的槽位比例 | top-5 | 仅诊断 redundancy |
| `top5_gold_acceptable_slots` | top-5 中属于 `A(q;C)` 的 chunk 数量均值 | top-5 | 衡量 evidence 槽位是否被同一 gold 证据多占（overlap 时可能 >1）；不是 recall |
| `latency_ms` | CPU 单查询方法调用耗时（不含模型加载/索引构建；rerank 含候选生成+rerank） | 同机同次运行 | 不是生产延迟；并行跑时受争用影响，不可跨运行比较 |

### 标签字段（已按顾问意见改名）

| 字段 | 含义 | 限制 |
|---|---|---|
| `gold_keywords` | `[{doc, keyword, occurrences:[{start,end,text},...]}]`，列出关键词字符串在原文的全部字符 occurrence | 是 keyword occurrence，不是 answer evidence span；没有 `role`/`supports_answer` 人工判断 |
| `acceptable_chunks` | 指定 corpus 中 gold_doc 内含 gold_keyword 的 0-based chunk id 列表 | keyword-anchored；不是语义充分证据集；不是多 gold doc qrels |
| `lexical_support_presence` | `present`/`absent`：gold_keyword 是否在原文找到 occurrence | 不是 `answerability`；不是必要/充分条件（同义/跨 chunk/否认可支持答案而不含 keyword） |
| `answerability` | 固定为 `not_assessed` | 当前没有语义可答性/不可答人工标注；不能用于拒答评测 |
| `gold_docs` | `[gold_doc]`（单 gold） | 单 gold doc 不是唯一相关文档的证明 |

## 2. 别名与旧结果文件（不得混写）

- `results*.json` 旧字段 `doc_hit@k` / `mrr@10` 等价于 `doc_first_occ_hit@k` / `doc_first_occ_mrr@10`（完整 top-50 chunk 去重口径）。
- 旧字段 `evidence_hit@k` 等价于 `keyword_in_topk@k`（不限定 gold doc）；**不是** `gold_doc_keyword_chunk_hit`。
- 旧 `chunk_hit@5` 是 `gold_doc_keyword_chunk_hit@5` 的早期称呼，但旧结果只在 keyword 字符串层面算，未做 per-corpus 0-based 标注校验；**以 `annotation_eval.*` 重算值为准**。
- 新 `run_eval.py` 输出已改成 `doc_first_occ_hit@k` / `doc_first_occ_mrr@10` / `keyword_in_topk@k`；旧结果文件保留历史字段名，读时按本表映射。

## 3. 固定比较口径与统计

- 候选深度：所有方法 retriever 返回 top-50 chunks；rerank 在 hybrid RRF top-50 上重排并取 top-5；rerank 对比是 **pipeline 对比**（有更大候选池与重排），不是“纯 reranker 模型”单变量。
- 查询集：`orig28`(28) / `paraphrase28`(28，与 orig28 共享事实) / `new22`(22) / `expanded22`(22)。**orig28 与 paraphrase28 不是独立样本，不合并 n；主分析取 orig28，paraphrase 仅压力测试。**
- 证据单元覆盖规则冻结：unit 被 top-k 覆盖 = top-k 中某 chunk 的 text 包含该 unit 的完整 quote（去空白后子串；等价于该 chunk ∈ acceptable_chunks(unit)）；不采用“跨 chunk 拼合 quote”口径，跨 chunk 切割会记为假阴性（chunk-boundary artifact）。
- 所有数字为探索性 pilot；不按 fact-family 聚类的跨集合 p 值只作描述。`paired_comparisons.md` 同时报原始 McNemar p 与 BH 校正 `q_BH(all)`；**所有原始 p 与 q 都不足以支持“显著优于”声明**（小 n、非盲、共享事实、多重比较）。
- 相关统计单位应为事实簇（orig 与 paraphrase 同一事实）；当前报告分开展示，未合并。
- 无盲测作者/第二人类标注者时，不得声称 human κ、独立盲测或人类仲裁；LLM 标注只能叫 synthetic/LLM agreement。

| `gold_evidence_citation_precision`（answer pilot 诊断） | 生成答案 `cited_chunk_ids` 中属于 gold required quote acceptable_chunks 的比例（按 answer 平均×100%） | 固定 top-k contexts + generator 输出 | 不是通用 citation correctness（非 gold 但相关的 context chunk 可能合理支持答案）；无独立 judge/人工校准不称 answer accuracy |
| `cites_all_units@answer` | 生成答案 cited chunks 是否覆盖该 query 全部 required quote 的 acceptable chunks 的样本比例 | 同上 | 引用覆盖 ≠ 答案正确/忠实；M02/M03 为反例（引用了 context chunk 但答案与 gold 不符） |
| `abstain_rate`（generator 输出字段） | 生成器自报 abstain=true 的样本比例 | 固定 prompt/generator | 不是拒答准确率；无 unanswerable 集与 HUMAN 校准，不能称 refusal rate |

## 4. 当前 unavailable / 未测

- semantic evidence span hit / `chunk_recall@k`（需完整相关证据/多证据 qrels）
- answer correctness / citation correctness / faithfulness / refusal（需 generator + gold answer + 人工校准 rubric）
- 通用多证据 qrels / multi-hop（当前仅 advisor multi39 并列双源 synthetic pilot，2 个 quote/题；非真 multi-hop，也不是语义充分性标注）
- 独立盲测查询集、第二人类标注 κ
- 完整 overlap 消融已完成 0 vs 100（见 `overlap_ablation.md`）；overlap 不是严格单变量且 800 有截断混淆
