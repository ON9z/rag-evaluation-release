# RAG 研究定义审计：充要条件、错误与修正

日期：2026-12-23。审计对象：`rag_audit_20261223.md`、`README.md`、`results_v2.md`、`ablation_plan.md`、`diagnostics.py`、`run_eval.py`、`run_reader.py`、`summarize_results.py`、`round2_diag.py`。

## 0. 审计标准

对每个术语写三件事：

1. **操作性定义**：脚本实际怎么算（不是口头怎么讲）。
2. **必要性**：没有这个条件是否仍能叫那个概念。
3. **充分性**：有这些条件是否就一定等于那个概念。

**核心结论：本实验里的多数指标是“操作化代理”，不是标准 IR 定义。必须改名字、补限定，不能拿旧名字当结论。**

## 1. 概念层

| 术语 | 当前实际定义 | 必要/充分条件判断 | 问题 | 修正 |
|---|---|---|---|---|
| **RAG（广义）** | 本实验未直接定义 | 必要：外部检索器 + 生成器/读者使用检索结果；不需要向量库/BM25/rerank/引用；充分性不能只看“用了检索”，还要看检索结果真的进入生成 | `rag_audit` 把“文档→…→引用→召回准确率”混成一个“严格 RAG 端到端”；其中 **recall/accuracy 属于评测要求，不是 RAG 系统定义的一部分**；向量库/混合/rerank 也不是 RAG 的必要条件。旧表述把系统定义、架构选择、评测要求合并了 | 拆成三层：**RAG 系统**（检索+证据进入生成）、**全栈工程清单**（本项目选择的向量库/混合/rerank/引用）、**评测要求**（qrels/answer judge）；不满足任何一层都不能直接推“没有 RAG” |
| **向量库 / 向量数据库** | `rag.db` / `rag_500_bge.db` 的 SQLite 表 `chunks(embedding BLOB)` + numpy 全量 cosine | 最小必要：存有向量表示 + 支持相似度查询；**不必需**：持久化（可内存）、ANN 索引、元数据过滤、更新接口；“数据库”通常还含持久化/查询/管理接口 | 之前把“持久化”写成必要，过窄；把 SQLite BLOB 叫“向量数据库”又过宽；“全表 cosine”不是 ANN 索引 | 统一叫 **SQLite 向量存储（brute-force cosine）**；若叫“向量数据库”必须证明有 ANN/索引/管理能力 |
| **混合检索（hybrid）** | dense top-50 + BM25 top-50 → RRF(k=60) top-50 | 必要：≥2 个检索通道 + 有定义的融合函数；不需要融合后排序一定改变（可能同序）；BM25 不是唯一稀疏实现 | 之前把“排序确实改变”写成必要条件，过窄；也不能把“向量记忆 + SQL 结构化查询”自动叫 hybrid（没有融合） | 本实验的 hybrid 精确定义为 **dense+BM25 rank fusion（RRF k=60, 等权, depth=50）** |
| **Rerank** | `CrossEncoder(query, chunk_text)` 对 hybrid top-50 重新打分并取 top-5 | 必要：存在候选集、第二级打分改变排序；充分：不是拿第一级同一分数重排即可；模型可同系但应独立打分 | 不能把“按原分数再排一次”叫 rerank；当前 mmarco 是跨语言 cross-encoder，BGE reranker 是对照 | 精确定义：**候选集固定为 RRF top-50，只换第二级 cross-encoder** |
| **Chunk** | `build_corpus.py`: 按 Markdown 标题切节，再按段落到 ≤500 字符，超长段硬切，预置 100 字符重叠的拼接 | 必要：来自原文档的连续文本片段；充分：不是任意截断就行，需保留来源/标题/边界 | 500 字符是经验参数，不是普遍最优；500 字符 chunk 的 BGE token max=504、mmarco max=423，刚好在 512 下；更小/更大需重测 | 写明“500 字是经过 token 统计后选的实验参数，不是最佳实践”；chunk 边界会切断表格/句子 |
| **Truncation** | 用对应 tokenizer 数 `input_ids`；MiniLM 看 `sentence_bert_config.max_seq_length=128`，reranker/BGE 看 tokenizer max 512 | 必要：token 数超过模型上限会截断；充分：计算时必须用同一 tokenizer 且含 query+special | 早期 `diagnostics.py` 误用 `AutoTokenizer.model_max_length` 得到 512，后来才改成 `sentence_bert_config` 的 128；旧结果已标“不可解释” | 所有长度报告注明 tokenizer、是否含 query/special；旧 MiniLM-128 结果保留为 baseline，不当干净结论 |

## 2. 指标层

| 指标 | 实际实现 | 标准定义是否等价 | 错误/风险 | 应改名或限定 |
|---|---|---|---|---|
| **doc_hit@k** | 从 top10 chunks 按 doc_id 去重得到前 k 个不同文档，看 gold_doc 是否在其中；`first_gold_rank` 是去重后的文档名次 | **不是**标准 Recall@k（标准要 qrels 集合与覆盖率）；当每条查询只有单 gold doc 时，hit@k 可近似 recall，但仍有“去重、只看 top10 chunks”限定 | 容易把“文档进了前5个不同文档”说成“recall@5”；`MRR@10` 也是文档级去重 MRR 不是 chunk MRR | 改称 **`doc_hit@k`（doc-dedup over top10 chunks）**；报告必须写去重口径 |
| **chunk_hit@k** | top-k chunk 中是否存在 `doc_id == gold_doc` 且文本含 `gold_keyword` 的 chunk | 仅当把“含关键词的 gold-doc chunk”定义为全部相关集合时，才是该集合上的 recall；若有多 gold chunk，我们用的是 any（hit），不是比例 | 不是标准 Recall@k；关键词可能出现在标题/无关上下文；gold_doc 外文档可能包含答案却被判负 | 改称 **`gold_keyword_chunk_hit@k`**；同时报告 `gold_doc` 外含关键词的文档数 |
| **evidence_hit@k** | top-k chunk 文本（含标题）是否出现 `gold_keyword` 的 normalized substring | **不是** accuracy，也不是标准 evidence recall；关键词出现 ≠ 支持答案；答案正确可用同义表达（假阴性）；关键词也可出现在无关句（假阳性） | 旧 README 把 extractive 指标叫 `answer_accuracy`；`results_v2` 之前用 `evidence@5` 容易读成准确率 | 改称 **`keyword_in_topk@k`（keyword containment proxy）**；另加 `body_only`（去标题）版本；不叫 accuracy/recall |
| **MRR@10** | 文档去重列表中第一个 gold_doc 的倒数排名平均 | 标准 MRR 定义只要求第一个相关项排名；在“单 gold_doc + 去重文档列表”下是 MRR，但不是 chunk 级 MRR | 文档级/ chunk 级不要混用；当前结果只有 doc 级 | 写 **doc-MRR@10 (dedup)**；若需要 chunk-MRR 另算 |
| **extractive_answer_accuracy** | top-5 里按 query token 重叠贪心选一句，再检查 gold_keyword 是否在该句 | 不是 answer accuracy；正确答案可以不含该关键词、含关键词也不一定对 | 旧 `README.md`/`run_reader.py` 称作 answer accuracy；不能据此称 reader 瓶颈 | 改称 **`extractive_keyword_hit`**，只作 heuristic baseline；不是 LLM answer accuracy |
| **random_evidence@5** | 均匀随机抽 5 个 chunk（不放回）至少含一个 keyword chunk 的概率 = 1−C(N−M,5)/C(N,5) | 是“随机 chunk 抽样的关键词命中基线”，不是随机检索器/文档级基线 | 不能叫 random retriever accuracy；关键词 prevalence 高时基线会高（如 q27 8.9%） | 写 **random-chunk keyword-hit@5 baseline**；与模型结果并排展示 |
| **latency** | 单查询 CPU 耗时；不含模型加载、索引构建、批处理、并发；rerank 为每 query top50 pairs | 不是生产 latency/SLA | 旧结果只报一个均值，无 p50/p95、无线程/批量/内存；不可当部署延迟 | 标注 **CPU warm-query microbenchmark, excl. load/index**；报告 mean/p50/p95、batch/threads |

## 3. 标签层

| 标签 | 实际定义 | 必要性/充分性 | 问题 | 修正 |
|---|---|---|---|---|
| **gold_doc** | 每条查询手写指定的一个文档 | 必要：评估要有参照；不充分：可能多个文档都回答同一问题；`gold_doc` 是“作者选定的参考文档”，不是客观唯一相关集 | q28 的 thesis chunk 是否也相关未核；关键词在许多文档里出现（137 在 8 docs）时单 gold 会误罚/误奖 | 记录 `gold_docs` 多标签、`other_docs_with_keyword`；扩样时双人标注 |
| **gold_keyword** | 作者从答案里挑的一个字符串/数字 | 不是答案正确性的必要或充分条件；只作“答案关键词是否出现”的代理 | 可能来自标题而非正文；可能跨 chunk 被切开；同义表达会漏 | 改称 **reference_keyword**；必须附 `gold_span` / 原文证据；统计标题命中 vs 正文命中 |
| **关键证据 chunk** | gold_doc 中含 keyword 的 chunk | 若 keyword 在标题或跨 chunk，这个定义会把标题块/相邻块算作证据 | 需要 span 级标注；当前无法区分“证据在 chunk 里”与“chunk 只是碰巧含关键词” | 下一步标 `gold_chunk_ids` + `gold_span`；本报告只用 `gold_keyword_chunk_hit` 这个受限名字 |

## 4. 评价协议层

| 项 | 当前状态 | 问题 | 修正 |
|---|---|---|---|
| **dev/test** | `queries_v2.jsonl` 有交替的 dev/test 字段，但所有实验都用全部 28 条；没有真正留出 test | 不能把当前结果叫“test 结果”；交替切分也不是随机/分层抽样 | 要么删掉未用 split，要么标“draft split, unused”；扩样时重建真正 blind test |
| **pilot 推断** | 28 条 + bootstrap CI | bootstrap 是对这 28 个固定查询重采样，不是从总体随机抽题；CI 是描述性，不外推 | 统一写“28-query pilot descriptive CI”；不下“稳定/显著”结论 |
| **改写集** | 28 条改写，与原始 28 条共享同一事实 | 不是独立样本；不能合并成 56 条做统计检验 | 按原 query 聚类；只作为“词面压力测试”，不进入独立样本数 |
| **BGE vs MiniLM** | BGE 带 query 指令，MiniLM 无 | 不仅是 embedding 模型差异，也包含 query instruction；不应把差异全归给“模型” | 写“BGE-small + query instruction”整体；若需单变量，另测 MiniLM + 指令 / BGE 无指令 |
| **chunk 实验** | baseline 1000 字/MiniLM128 vs A 1000 字/MiniLM512 vs B 500 字/MiniLM512 vs C 500 字/BGE | A 对 baseline 只改 embedding 长度；B 对 A 只改 chunk；C 对 B 同时改模型+指令 | 报告里逐组说明“这是单变量/复合变量”；不要把 C 的改进说成只来自模型 |
| **500 字 chunk 的充分条件** | 仅证明 500 字 < 512 token 的截断约束下可行 | 不能证明 500 字是“最佳 chunk”；没有做 300/700 等全面对照 | 写“500 字是满足 reranker 预算的实验选择，不是最优推断” |

## 5. 已确认的错误/命名问题（要改）

1. `ablation_plan.md:18` 写 “Recall@5”，但实际要算的是 `doc_hit@5` / `chunk_hit@5`（不是标准 recall）。改为 **hit@k** 并注明口径。
2. `README.md:20,33` / `run_reader.py` 的 `extractive_answer_accuracy` 必须改名 `extractive_keyword_hit`；正文注明“不是 answer accuracy”。
3. `diagnostics.py` 早期 `minilm_max_len` 读错为 512；现读取 `sentence_bert_config.json` 的 128，已修正。需确认 `diagnostics.json` 的字段是 128，并在结果里写清。
4. `results_v2.md` 的 `evidence@5` 应明确是 `keyword_in_top5`；`doc_hit` 应注明“doc-dedup over top10 chunks”；`chunk_hit` 应注明“gold_doc+keyword chunk hit”；不能简称 recall/accuracy。
5. `queries_v2.jsonl` 的 `split` 字段未用于实验，不能当 test；要么删除 split 字段，要么标 draft/unused。
6. `rag_audit_20261223.md` 的“严格端到端”清单是**自定义全栈判据**，不是 RAG 的普遍必要定义；文中应显式区分“广义 RAG”与“本实验严格全栈清单”。

## 6. 结论（改完后怎么读）

- 本实验能回答：**在这个 55 文档、28 条手写查询的 pilot 上，哪种检索/重排组合的 keyword-in-top5、文档去重命中、chunk 命中更高**。
- 不能回答：标准 Recall@k（缺完整 qrels）、answer accuracy（无 LLM 生成与判分）、生产延迟、全局 RAG 能力。
- 下一步扩样前必须：改指标名、补 `gold_span`/多 gold、固定真正的 dev/blind、报告标题命中 vs 正文命中、把 BGE 的 query prefix 作为整体写清。


## 7. 已落地的规格与自检

- `definitions_spec.md`：逐项给出集合、打分函数、比较规则与限制。
- `metric_selftest.py`：17 个合成用例全部 PASS，验证了 top1/rank2/空结果/重复文档/错误文档关键词命中的行为——最后一项明确展示 `keyword_in_topk` 会因“别的文档碰巧含关键词”而亮，不能当 gold evidence accuracy。新结果 JSON 已改用 `keyword_in_topk@1/5` 与 `keyword_in_top5` 字段名。

## 8. P0 执行后的补充（标注 / chunk / 0-based id）

1. **0-based vs 1-based 混淆（已修）**：`run_eval.py` 把 SQLite 主键 `id` 存成 `chunks[cid-1]`，因此结果里的 `top5_ids` 是 **0-based**；DB 主键 `acceptable_chunks` 必须 `cid-1` 才能比较。之前把两者直接取交集会系统性给低值；`annotate_queries.py` 现已输出 0-based，并在 `eval_annotations.py` 中按 (corpus, set) 重算。
2. **acceptable_chunks 的定位**：它是 `gold_doc` 内含 `gold_keyword` 的 chunk（per-corpus），所以 `evidence_span_hit@5` 是 **keyword-anchored 可接受 chunk 命中率**，不是标准 evidence recall，也不是 answer accuracy；它既不必要（同义改写可答）也不充分（关键词出现在无关语境/否定句仍可能命中）。定义中的“evidence span”目前只由关键词 occurrence 生成，未做人工语义标注。
3. **chunk 构建器过滤（已修）**：旧 `MIN_CHARS=80` 丢掉 10–79 字符的短节（x21 的 `factors=29 PASS=0` 即 45 字符节），使标注出现 `no_acceptable_chunk`。v2 改为 `MIN_CHARS=10`，同时跳过纯标题 chunk（否则会加入 440/549 个只有标题的噪声项）；v2 只比旧版多 38/66 个内容短节，x21 恢复可评。
4. **仍缺失/不能冒称的 P0 项**：
   - 双人独立标注与 Cohen κ：当前只有单作者标注，**没有 κ**；
   - 语义可答性、不可答/拒答负查询、多证据/多跳标注：未做；当前 `answerability` 只是“关键词是否出现”的代理；
   - 300/500/800 字符敏感性与 overlap 0/100 已完成（见 `chunk_sensitivity.md`、`overlap_ablation.md`）；800 存在 token 截断、overlap 改变 chunk 数/候选池，均非严格单变量；
   - LLM answer eval 与 judge-human 校准：未做；
   - 查询非盲测、非独立作者：28 原始与 28 改写共享事实，22 新文档查询也非盲。
5. **doc_hit 的 doc 排名池（已修 spec）**：`run_eval.py` 对每个方法返回的完整 top-50 chunk 列表按 `doc_id` 首次出现去重，再取 `docs[:10]` 算 `doc_hit@1/5/10` 与 doc-MRR；旧 spec 写“取 L(q)[:10]”与实现不符。已改为明确“完整候选 top-50 去重”，并注明 `doc_hit@5` 不等于 top-5 chunk 含 gold_doc，更不是标准 recall。主指标是 chunk 级 `gold_doc_keyword_chunk_hit@5`（旧称 `evidence_span_hit@5`；是 keyword-anchored 操作性命中，不是 semantic span hit）。

## 9. 顾问复核后的命名冻结与剩余限制（2026-12-23）

顾问（`advisor_reply_rag_next.md`）指出：当前最大问题不是数值而是“名字大于口径”。已据此落地 `metric_registry.md`，并把新代码字段改为规范名：

| 旧名 | 新规范名/字段 | 必须保留的限制 |
|---|---|---|
| `evidence_span_hit@5` | `gold_doc_keyword_chunk_hit@5` | top-5 chunk 是否命中 gold_doc 内含 gold_keyword 的 chunk；keyword-anchored，不是 semantic span hit / answer accuracy / recall；单关键字 any-hit，不处理多证据 all/recall |
| `evidence_hit@k` | `keyword_in_topk@k` | 不限制 gold_doc；可能由其他文档/标题碰巧命中；旧结果文件仍用旧字段名 |
| `doc_hit@5` / `mrr@10` | `doc_first_occ_hit@5` / `doc_first_occ_mrr@10`（from top-50 chunks） | 对完整 top-50 chunk 按 doc_id 首次出现去重后的 doc 排名；不是 top-5 chunk doc hit、不是标准 recall、不是 chunk MRR；new `run_eval.py` 已输出新字段 |
| `answerability` | `answerability=not_assessed` + `lexical_support_presence` | keyword 存在不是可答性的必要/充分条件；当前没有语义可答性/负查询/拒答评测 |
| `gold_spans` | `gold_keywords`（含 occurrences char offsets） | 仅 keyword 字符串 occurrence，不是标注的 answer evidence span |

补充硬性问题（尚未解决，必须在报告中写 limitation）：
- 多证据 query 的 any/all/recall 未定义也未标注；当前 single keyword any-hit 不能代表多证据可回答。
- keyword 被切到两个 chunk 时会产生假阴性（chunk-boundary artifact），当前 acceptable_chunks 只能捕捉含完整关键词的 chunk。
- overlap 会产生近重复 chunk，top-5 槽位可被同一证据占多槽；已新增 `top5_unique_docs`、`top5_repeat_slot_rate`、`top5_gold_acceptable_slots` 诊断，但仍不是语义 unique-evidence 去重。
- orig28 与 paraphrase28 共享事实，不能合并成 56 个独立样本；当前分开展示，配对 p 值未按 fact-family 聚类，全部为探索性；`paired_comparisons.md` 新增 BH `q_BH(all)`，但小 n/非盲下仍不足以支持“显著优于”。
- rerank 是 pipeline 对比（更大候选池 + 重排），不是纯 reranker 模型单变量；55 vs 77、new22 vs expanded22 不构成同条件重复实验。
- 800 字符条件有 512-token 截断（BGE 373/3959、reranker 168/3959），只能表述为“带截断的 800 字符条件”；overlap=0 改变 chunk 数/候选池（5813→5380），只能叫固定其他设置下的 chunking-policy 消融。
- 没有第二人类标注者/独立盲测作者：human κ、独立 blind、人类 adjudication 均不可执行；不能伪造，LLM 标注只能叫 synthetic/LLM agreement。

## 10. Advisor-authored synthetic 小集（12 条；非人类盲测）

- 依据用户“需要人工的交给顾问”，由 DeepSeek 顾问从 12 段匿名源文本写 query + gold_answer + 逐字 quote（`advisor_reply_rag_synth_queries.md`）；不是人类作者/人类盲测，不能报 human κ。
- 校验：12/12 quote 通过（11 exact、1 whitespace_stripped）；quote 32–84 字符；acceptable chunks 9 条为 1、3 条为 2；query-源最大公共连续子串 3–11（中位 6）。仍存在与源文本实体/数字词面重合，BM25 受益。
- 结果（77 篇 v2，mmarco）：`gold_doc_quote_chunk_hit@5` dense 75.00%、BM25 100%、hybrid_rrf 91.67%、hybrid_rerank 100%；天花板效应，12 条无法区分 BM25/rerank；配对 McNemar p≥.25，BH q=1.0。
- 结论限制：只能当 synthetic stress test，不是独立盲测；quote chunk 命中不是答案正确率；不得在这 12 条上调参。详见 `advisor_synth_queries_report.md`。

## 11. Multi-evidence 小集（advisor-authored 8 条；并列双源，不是 multi-hop）

- 依据查资料（NLLP 2026 *Recall Is Not Completeness*；arXiv 2607.24165 指出 conjunctive 检索需条件级覆盖分解）与顾问风险审阅（`advisor_reply_rag_multi_queries.md`），区分三层：
  - `any_evidence_hit@5`：任一必需 quote 命中；
  - `evidence_recall@5 = mean_q covered_quotes/2`：必需 quote 的命中比例；
  - `all_evidence_completeness@5`：两条必需 quote 均被 top5 覆盖的样本比例。
- 数据：8 对来自不同文档的匿名源文本；顾问写并列双问 + 组合答案 + A/B 逐字 quote；第一版 query 含 `P01_A` 等段标签，已退回顾问重写为自然问题（`advisor_reply_rag_multi_rewrite.md`）；8/8 quote 精确通过；quote 长度 A 32–84、B 43–101；query-源最大公共连续子串 4–10。
- 结果（77 篇 v2，mmarco）：`evidence_recall@5` dense 12.5 / BM25 68.75 / RRF 37.5 / rerank 31.25；`all_completeness@5` 0 / 50 / 0 / 0；top-50 候选 completeness 为 dense 0 / BM25 62.5 / RRF 62.5 / rerank 62.5%（hybrid/rerank 的瓶颈在 top-5 排序保留，dense 在候选召回）。BM25 vs rerank all-completeness@5 −50pp（CI [−87.5,−12.5]，p=.125，BH q=.25），不显著但方向与单证据饱和集不同：单证据 12 条 BM25/rerank 均 100%，多证据集 rerank 没有改善完整性。
- 定义限制：
  - 这是**并列双问**（conjunctive parallel），不是跨文档推理链，不能叫 multi-hop 已评；
  - “必须同时依赖 A/B”缺语义可操作判据：每条可拆成两个独立单源小问；去掉任一源则答案不完整，但不是推理依赖；
  - quote 循环风险（同一 LLM 出题/金标/证据）；n=8、CI 宽、p/q 不显著；不能声称 BM25/rerank 谁更优，也不能在 8 条上调参；
  - 无 generator：不知道覆盖双证据后回答是否正确；无 unanswerable/拒答集。

## 12. E0 + 受控扩样第一批（paraphrase12 / designed-negative9）

- 证据单元：`evidence_units.jsonl` 28 units（12 single + 16 multi AND）；char offsets 27 exact + 1 whitespace_stripped；`human_certified=false`；覆盖规则冻结为“top-k 某 chunk 完整包含 quote（去空白）”，跨 chunk 不拼合。
- 订正：multi8 top-50 候选覆盖 ≠ top-5：`all_required_units@50` BM25/RRF/rerank 均 62.5%，`all_required_units@5` 50/0/0%；dense 0/0%。因此 hybrid/rerank 的主要损失在 top-5 排序保留，dense 在候选召回；先前“top50 与 top5 相同”的陈述已撤回并改文档。
- paraphrase12：同 quote/answer 改写，query-源最大公共子串中位从 6→3；所有方法相对原 single12 都下降（dense −33.33pp、BM25 −41.67pp、RRF −25pp、rerank −25pp），无一条新增命中；n=12，p≥.0625，不显著。说明原 single12 的 100% 天花板受词面重合抬高。
- designed negatives：12 条中 3 条因 altered_detail 在 77 篇 chunk/源文档中出现而剔除（第七轮、v9、D7），9 条有效；`altered_detail_in_top5=0%` 是 lexical-absent 构造的直接结果，仅作污染诊断；无 generator，abstention 仍 unavailable；负例不进 hit@5 分母。
- 命名限制：negative = `designed_corpus_absent_negative`（相对固定 corpus snapshot），不能叫绝对不可答；cannot claim human blind/κ；不得跨层 pool 成总分。

## 13. Multi-evidence AND 扩到 21 条 + reranker 对照（2026-12-24）

- 扩样：在剩余 26 个未用文档中抽 13 对，顾问写自然双源 query（禁止段标签）；13/13 quote exact 通过；合并 multi8 得 **21 条 / 42 个必需 unit**；`evidence_units.jsonl` 更新为 54 units（12 single + 42 multi；53 exact + 1 whitespace_stripped）。全部 `human_certified=false`。
- 77 篇 v2 结果（mmarco）：`all_required_units@5` dense 0 / BM25 66.67 / RRF 19.05 / mmarco rerank 0%；`all_required_units@50` dense 14.29 / BM25 80.95 / RRF 80.95 / mmarco 80.95%；`required_unit_recall@5` 16.67 / 80.95 / 50.00 / 40.48%。⇒ mmarco 在候选池已含双侧证据（80.95%）时，top-5 仍几乎全部丢失，不能把失败归因于候选召回；BM25 的 top5 保留最好。
- **同 first-stage top-50 候选池换 reranker**：BGE-reranker-base all_required_units@5 71.43% vs mmarco 0%（+71.43pp，CI [+52.38,+90.48]，15 gains/0 losses，p=.0001）；required_unit_recall@5 83.33 vs 40.48（+42.86pp，CI [+35.71,+50.00]）；BGE vs BM25 71.43 vs 66.67（+4.76pp，CI [−9.52,+19.05]，p=1.0）。
- 限制：21 条为 advisor LLM synthetic、并列双问、非 multi-hop、非人类盲测；未扩 corpus；没有 generator/answer accuracy；不得把 AND 层 reranker 结论与单证据 orig28（mmarco 85.71 > BM25 75 点估计）合并成总体排名。多重比较未预注册，BH q 仅参考。

## 14. Distractor-only 77→154 文档臂（2026-12-24）

- 设计（顾问 `advisor_reply_rag_corpus154.md` 条件接受）：quote-free、≤50KB 顶层文档、doc-count 77→154 臂；**chunk 池仅 7317→8509（+16.3%）**，新 77 篇中位 15 chunks vs 旧 95 avg；不是 chunk-matched 臂，不是无偏全量代表；抽样脚本初版过滤 bug 已披露，最终名单 `validate_distractor_selection.py` 验证：与现有顶层 0 重叠、0 quote 命中、0 超 50KB；以冻结名单为准。
- 不变量：旧 7317 chunk 的 id/doc/heading/text 与 embedding 逐字节 7317/7317 一致；新 chunks quote 泄漏 0；qrels/query/指标代码未变；BM25 与 dense 基于完整 154 库重算；candidate depth=50 不变；orig28/advisor12 旧基线缺 top50_ids 故其 top50 overlap n/a，top5 overlap 0.82–0.91；paraphrase12/multi21 top50 overlap 0.65–0.82。
- 结果（154−77，paired）：orig28 rerank 82.14→82.14、BM25 −3.57、RRF −7.14；advisor12 四方法全 0 变化；paraphrase12 BM25 −8.33、RRF −16.67、dense/rerank 0；multi21 all_required_units@5 dense 0→0、BM25 66.67→57.14（−9.52）、RRF 19.05→9.52（−9.52）、rerank 0→0；multi21 rerank unit recall@5 40.48→38.10（−2.38pp CI[−7.14,0]）。所有 McNemar p≥0.5，BH q=1.0，CI 均含 0。
- 结论边界：这只是 quote-filtered、≤50KB、短文档、+16.3% chunks 的探索性负控制；不能写“语料翻倍稳健/无影响/等价”（无预注册 equivalence margin）；CI 宽判 inconclusive；不继续堆 154→308，若要继续须另立 chunk-matched 臂并预注册 δ。qrels 不变 ≠ candidate pool 不变；必须同时报 overlap/gold-in-candidate。

## 15. Chunk-targeted distractor 臂（77→467 docs / 14669 chunks；2026-12-24）

- 设计经 `advisor_reply_rag_chunkmatched.md` 条件接受：顶层候选 1024 → 排除现有顶层 60、quote-containing、<200 字符后 962 docs/41258 chunks；排除 >500 chunks/篇 11 篇/22253 chunks（作者限制）；951 docs/19005 chunks 中 seed 20261227 抽 390 篇/7352 chunks（target 7317，+0.48% overshoot）→ final 467 docs / 14669 chunks（+100.5% chunks）。旧 77 篇平均 95 chunks/篇、新选中中位 11 chunks/篇，非 doc-count/length matched，单 seed 条件结论。
- 不变量：旧 7317 chunks 的 id/doc/heading/text/embedding 逐字节 7317/7317 一致；新 7352 chunks quote 泄漏 0；ID 唯一 14669；qrels/query/代码不变；BM25/dense 在 14669 库重算；candidate depth/top5 一致。
- 结果：orig28 rerank 82.14→71.43（−10.71pp CI[−21.43,0]）、RRF −14.29 CI[−28.57,−3.57]（McNemar p=.125）；multi21 BM25 66.67→52.38（−14.29）、RRF 19.05→9.52（−9.52）；multi21 rerank all_required_units@5 0→0、unit recall 40.48→35.71（−4.76 CI[−11.9,0]）、all_units@50 80.95→71.43。top5 overlap 0.35–0.74（multi/paraphrase top50 overlap 0.32–0.36）；新增 distractor chunks 占 top5 槽位均值 1.0–2.67。所有 McNemar p≥0.125、BH q=1.0；仅 orig28 RRF bootstrap CI 不含 0 与 McNemar 离散不一致。co-primary 均未满足保守 ±10pp 等价判据 → **inconclusive**，不能称等价/稳健/显著退化。
- 定义限制：`chunk-count-matched` 只到 ±1% 总 chunks，不是 token/长度/文档分布匹配；distractor-only 只 exact quote 过滤（未做 MinHash/语义近重复）；单 seed CI 条件于该实现；仍无 generator/answer accuracy；停止继续堆 corpus。

## 16. AND 集扩到 39 + BGE vs mmarco；等价判据修复（2026-12-24）

- **统计判据修复**：`eval_distractor_chunkmatched.py` 原用 bootstrap CI [0,0] 对 discordant=0 判 equiv=True；该 CI 在零差下退化，已改为零 discordant 时用 exact 95% 上界 `1−0.05^(1/n)`（n=12≈22.1pp、n=21≈13.3pp、n=28≈10.1pp，均>10pp ⇒ 全 False）；`chunkmatched_report.md` 及 JSON 已更新。
- AND 扩样：18 对新增（36 个文档 slot 均为已用文档的不同 chunk；无 fresh 文档），18/18 quote exact；合并 multi21 得 **39 条 / 78 必需 unit**；`evidence_units.jsonl` 90 units（12 single +78 multi；89 exact+1 ws）。quote 长度 A 41–149、B 26–122（个别超提示 120，校验保留）；query-源最大公共子串 2–12。
- 77 篇 v2 结果（n=39）：all_required_units@5 dense 2.56 / BM25 64.10 / RRF 28.21 / mmarco 5.13 / BGE 71.79%；required_unit_recall@5 21.79 / 80.77 / 58.97 / 47.44 / 84.62%；all_required_units@50 BM25 84.62%、RRF/mmarco/BGE 82.05%（dense 17.95）。
- BGE vs mmarco（同 first-stage top50）：all +66.67pp CI[+51.28,+82.05]，26 gains/0 losses，McNemar p<1e-7；recall +37.18pp CI[+30.77,+43.59]。BGE vs BM25：all +7.69pp CI[−2.56,+20.51]，p=.375（不显著）。mmarco vs BM25 −58.97pp p<1e-4；mmarco vs RRF −23.08pp CI[−38.46,−7.69] p=.0117 q=.0117。
- 限制：39 条含旧 21 条+18 条复用文档不同 chunk，不是 39 个完全独立事实簇；仍 synthetic 并列双问/非 multi-hop/非人类盲测；无 generator/answer accuracy；不得称 BGE 全面最优或外推到真实 query。

## 17. Single24 / Paraphrase24 / Designed-negative19（2026-12-24）

- 新批 12 段 fresh chunk（复用文档的不同 chunk；不属于原 single12 文档）；一次顾问生成 query/answer/quote/paraphrase/negative；12/12 quote exact，quote 51–95 字符；negative 10/12 有效（T04 `判成失败` 出现 2 次、T10 `0.500` 出现 4 次，剔除）；合并后 single24 / paraphrase24 / neg19。
- Single24 hit@5：dense 54.17 / BM25 91.67 / RRF 87.50 / mmarco rerank 100.0%。
- Paraphrase24 vs Single24（paired）：dense −20.83pp CI[−37.50,−4.17] p=.0625；BM25 −20.83 [−41.67,0] p=.125；RRF −16.67 [−37.50,+4.17] p=.2188；rerank −20.83 [−37.50,−8.33] p=.0625；所有方法均下降；hit@50 也下降（dense 79.17→54.17、BM25 100→87.5、RRF 100→83.33、rerank 100→83.33）。paraphrase 与 single 共享事实、不是独立样本；CI 与 McNemar 离散不完全一致，只作探索性词面压力结果。
- Neg19（9+10 valid）：`altered_detail_in_top5=0%` 仅构造诊断；orig_doc_in_top5 dense 47.37 / BM25 84.21 / RRF 68.42 / rerank 84.21；无 generator，abstention unavailable。
- 受控 suite 约 106 条（24+24+19+39），不是独立样本池；停止扩同分布 synthetic；下一步需 answer rubric/gold + 独立 judge/人工校准或诊断分析。

## 18. Answer/citation pilot（8 multi ×2 arms；非人类 judge；2026-12-24）

- 固定 generator prompt，oracle contexts（2 required quote chunks）vs BGE-retrieved top5 contexts；generator 不泄漏 gold_answer/quote；仅机械评 citation/abstain。
- 结果：oracle `cites_all_units=100%`、abstain 0、gold citation precision 100%；retrieved `context_all_evidence=50%`（4/8）、abstain 25%（M04/M05）、cites_all_units 50%、unit_citation_recall 68.75%、gold citation precision 72.92%、invalid citations 0。
- 定义要点：citation ∈ context ≠ answer correct（M02 答“计算面/N3 b=0”而 gold 为 top-3 执行上限/by_gate 空；M03 答 12/12 而 gold 阈值 ≥11/12）；`gold_evidence_citation_precision` 不是通用 citation correctness；`abstain` 不是拒答准确率；answer accuracy/faithfulness 仍未测（无独立 judge/人工校准）。

## 19. 独立 judge 可用性与定义冻结复核（2026-12-24）

- 尝试独立 judge：Kimi 网页未登录；Qwen 网页实际跳登录页；Qwen API 401；Kimi API key_len=0 → 独立 LLM judge 不可用，未生成任何 judge 分数；answer accuracy/faithfulness/citation correctness 保持 not measured。
- 一致性清理：`evidence_unit_protocol.md` / `metric_registry.md` 从 multi8/28 units 更新为 multi39/90 units；`eval_evidence_units.py` 重算 `evidence_units_eval.md`（multi39 AND：dense 2.56 / BM25 64.10 / RRF 28.21 / mmarco 5.13 / BGE 71.79 all@5；all@50 BM25 84.62/RRF,mmarco,BGE 82.05/dense 17.95；candidate_any_unit@50 74.36–100%）。
- 结论：所有指标仍按 `metric_registry.md` 分层/分口径；不得把 citation/abstain 机械诊断写成 answer accuracy；不得用同一 LLM 自评替代独立 judge。

## 20. WorkBuddy（Hy4 flash）独立 LLM judge 盲评（2026-12-24）

- 用户指定用 WorkBuddy；经桌面 UI（`wb_send_prompt.py`）发送 16 条随机盲化（8 oracle +8 BGE-retrieved）给 WorkBuddy Hy4 flash，judge 不知 arm，只见 query/contexts/gold_answer/required_quotes/answer/cited ids。
- 结果：oracle vs retrieved：correctness 2.75 vs 2.38（0–3）；faithfulness 2.00 vs 1.88（0–2）；citation 2.00 vs 1.75（0–2）；contexts judged insufficient 0% vs 50%（与机械 context_all_evidence 50% 一致）。M02/M03 retrieved correctness=1（缺 A 侧证据）；M04 retrieved judged correctness=3 但该条 abstain A 侧，暴露 rubric 未定义“上下文不足时 correctness 按 gold 全量还是按可答部分”的歧义；M07 retrieved 3 vs oracle 2（oracle 少了限定）。
- 定义限制：WorkBuddy 是独立 provider 的 LLM judge（非 DeepSeek），但仍是 uncalibrated LLM judge，不是人类；无 human κ/人工校准，n=8 不报显著性；correctness/faithfulness/citation 只能叫 LLM-judge diagnostic；abstain_correct 定义是“contexts 是否不足”，不是拒答正确率。
- 需修订 rubric：明确 insufficient-context 情况下 correctness 评分基准（建议以 gold_answer 必需事实为准；若缺证据则按未覆盖扣分，不能按可答部分给 3）。

## 21. 双 LLM judge 一致性与 rubric 修订（2026-12-24）

- 同一 16 条盲评分别由 Hy4 flash 与 MiniMax-M4 评：correctness exact 12/16（75%，within-1 16/16，QWK .752）、faithfulness 16/16、citation 15/16（QWK .636）、abstain_correct 15/16。
- 均值：oracle correctness 2.75 两 judge 一致；retrieved 2.38 vs2.12；faithfulness 2/1.88 同；citation retrieved 1.75 vs1.88；contexts insufficient 0% vs 50%/37.5%。
- 分歧：J03(M04) correctness 3 vs2（上下文不足时 rubric 歧义）；J05(M03) abstain_correct 不一致；J07(M03) 3 vs2；J11(M02) citation 1 vs2；J13(M05) 3 vs2；J15(M07) 2 vs3。correctness QWK .752 <0.8 ⇒ 未达到人类校准目标，不能称 answer accuracy。
- 修订 `answer_eval_rubric.md` §6 已冻结：correctness 以 gold_answer 全部必需事实为准；上下文不足的部分回答不得给 3；abstain_correct 只表示 contexts 是否不足。下一步应固定修订版 rubric + 人工盲评 30–50 条校准。

## 22. Judge v2：human-perspective rubric + 双 LLM judge 固化（2026-12-24）

- 修订 rubric 后（correctness 按 gold 全量必需事实；context_sufficiency 与 abstain_appropriate 独立；人类评分约定：不看流畅/篇幅/语气、同义算覆盖、数字关系必须准确），对同一 16 条盲评重跑 MiniMax-M4 与 DeepSeek advisor：
  - MiniMax：oracle correctness 2.38 / retrieved 1.75；DeepSeek：oracle 2.75 / retrieved 1.75；faithfulness 2.00/1.88、citation 2.00/1.88（两 judge 同）；context insufficient 0/50%；abstain appropriate 100/75%。
  - 一致性：correctness 13/16=81.2%，QWK **0.895**；faithfulness/citation/context_sufficiency/abstain_appropriate 均 16/16。旧口径歧义 J03(M04)/J05(M03) 在 v2 消失；仅 J04/M02、J06/M06、J07/M03 三条 oracle 有“次要限定是否算必需”的严格度差异。
- 限制：LLM-only judge，无 human κ；DeepSeek 与生成器同 provider（self-family），MiniMax 独立；n=8/arm；只能说 LLM-judge diagnostic，不能写 human-calibrated answer accuracy。


## 23. 模型标注订正 + 三 judge v2 结果（2026-12-24）

- 用户指出 01:03–01:06 的 WorkBuddy 实际用 Hy4 flash（回复文本含 Hy4 flash；旧文件已改名 `answer_judge_hy4_v2_*`）；随后在 WorkBuddy 明确切换并核对菜单为 MiniMax-M4 后重跑 `answer_judge_minimax_v2_*`（文本含 MiniMax-M4），并保留 DeepSeek advisor v2。
- 三 judge v2 均值：Hy4 oracle 2.38 / retrieved 1.75；MiniMax 2.75 / 1.88；DeepSeek 2.75 / 1.75（correctness 0–3）；faithfulness oracle2/retrieved 1.88 或1.75；citation oracle2/retrieved1.88或1.75；context insufficient 0/50% 一致；abstain appropriate 100/75% 一致。
- 一致性：MiniMax vs DeepSeek correctness 15/16 (93.8%, QWK .967)；Hy4 vs DeepSeek 13/16 (.895)；Hy4 vs MiniMax 12/16 (.864)；faithfulness/citation 15–16/16；context/abstain 16/16。
- 结论：修订 human-perspective rubric 后三 judge correctness QWK 0.864–0.967；旧口径歧义消除；仍为 LLM-only（无 human κ；DeepSeek self-family 风险；n=8/arm），不称 human-calibrated answer accuracy。

## 24. Answer pilot 扩展 Q01–Q08（2026-12-24）

- Q 组：oracle vs BGE retrieved；机械 context_all 100/87.5%、abstain 0/12.5%、cites_all 100/62.5%、unit citation recall 100/81.25%、gold citation precision 100/83.33%、invalid 0。
- Judge v2：MiniMax-M4 oracle 2.75 / retrieved 2.50；DeepSeek oracle 2.62 / retrieved 2.25；faithfulness/citation 均 2.0/2.0；context_insufficient 0/12.5%（与机械一致）；abstain appropriate 100/100%。judge 一致性 correctness 13/16 (81.2%, QWK .755)；faithfulness/citation/context/abstain 16/16；3 条分歧均“次要限定是否算必需”。
- 对照 M 组：BGE context_all 50%→retrieved correctness 1.88/1.75；87.5%→2.50/2.25；oracle 约 2.6–2.75。检索覆盖先于生成/评分是主要瓶颈；仍 LLM-only、无 human κ（DeepSeek self-family 风险），不能写 human-calibrated accuracy。

## 25. Coverage-aware reranking 诊断（2026-12-24）

- qcover_0.5：top50 内贪心选 5 个，`0.5*rank归一化relevance +0.5*新覆盖 query token 比例`；token/jieba/α/分母都是选择，且 query token coverage 既非 required unit 覆盖必要也非充分条件。
- multi39 控制：BGE baseline all@5 71.79、qcover 74.36（+2.56，1/0，p=1，CI[0,7.69]）；oracle@5_from_top50 82.05、random5 0.69%；α=0/0.25/0.5/0.75/1 → 61.54/71.79/74.36/71.79/71.79。mmarco baseline5.13→qcover25.64（+20.51，8/0，p=.0078）但远低于 BGE baseline；BM25 64.1→71.79；RRF28.21→53.85。
- 单证据/改写（BGE）：single24 qcover 与 BGE rerank 均100%（dense 54.17→66.67、RRF87.5→91.67）；para24 BGE rerank 79.17=79.17（dense 33.33→37.5、RRF70.83→75.0）。无伤害但 BGE 上无显著增益。
- 结论：post-hoc 诊断，不是已验证创新；BGE reranker 仍最强实用 baseline；停止调 α/启发式，若继续须独立 held-out multi-evidence 集 + 预注册 α/对照。

## 26. Query decomposition 探索性实验（2026-12-24；primary 趋势、非确认性）

- 预注册 `decomp_preregistration.md` 冻结于子查询检索之前；WorkBuddy MiniMax-M4 对 multi39 分解：39/39、k 全为 2、缺 0/非法 0；人工通读多为原并列子问切分，无 formal human 忠实度标注。
- 定义：沿用 exact quote span 完整落单 chunk 的 `all_required_units@5`/`required_unit_recall@5`；补 `distinct_source_all@5`（两个 unit 须由不同 doc 覆盖）；union oracle 仅为候选/合并上界，不是方法结果。证据 unit 口径不是 answer accuracy。
- 结果（multi39, 77 docs, BGE-small+BGE-reranker-base）：baseline B=50 28/39=71.79（recall 66/78=84.62, distinct 71.79）；matched B=100 28/39=71.79（recall 84.62）；primary round-robin 合并 32/39=82.05（recall 69/78=88.46, distinct 82.05）；union top50 oracle 35/39=89.74（recall 74/78=94.87）；union rerank top5 oracle 35/39=89.74（recall 73/78=93.59）；子查询 unions 的 unit recall@5=92.31、@50=94.87。
- 配对：primary vs baseline +5/-1（净 4），diff +10.26pp，exact McNemar p=0.2188，bootstrap CI [0,23.08]pp；recall +3.85pp CI[-2.56,10.26]，5 改善/2 恶化；按预注册停止条件 #4（净 discordant<6）**不称显著**，仅探索性趋势。matched B=100 未解释增益；但缺 same-k paraphrase placebo，不能排除多查/改写语义效应。
- Merge loss 3 条（Q11/R03/R06）：unit 在子查询 top5 并集但 5-slot 合并未同时选入；slot 来源 S1=116/S2=78/重复 1/fallback 0。
- 二级 post-hoc（`decomp_secondary_plan.md`）：union top5/top50 → 原 query BGE rerank 均 29/39=74.36（+1/0 vs baseline, p=1；vs primary -3），提示 per-subquery query-conditioned rerank 是关键，候选池大小非瓶颈；⛔ post-hoc，不可确认性声称。
- Sanity single24/para24：48/48 分解、k {1:36,2:12}；k=1 回退原 query（构造性等价），k=2 子查询检索+round-robin；acceptable_chunk_hit@5 逐条无变化：single24 100=100、para24 79.17=79.17、合计 89.58=89.58；n=24 不能证明非劣，仅未见明显伤害。
- 结论：BGE baseline 仍是默认配置；停止在 multi39 调 prompt/merge；若要确认性创新需独立 held-out multi-evidence 集 + 预注册 merge + same-k placebo + 盲忠实度审计。

## 27. 定义一致性审计 v3（2026-12-24；A 阶段完成）

- 触发：用户指出 prompt 问题后，清查全部 RAG 定义充要条件。`audit_definitions_v3.py` / `audit_definitions_v3_results.json` 确认 7 类问题：definitions_spec 把三套 acceptable 规则混成一套；normalizer 未冻结且实现不一致；single24/para24 `gold_keywords.occurrences` 全空且 single24 12 条 `lexical_support_presence=present` 矛盾；`doc_first_occ_hit` 依赖候选深度 B 却同名（multi39 B50 hit@5=36/39=92.31 vs B100 35/39=89.74）；all_required_units 同 chunk/unit 原子性含糊；evidence_units stale 27/28（实际 89 exact+1 whitespace）；annotation_protocol duplicate answerability 且缺 required_quotes。
- 按顾问 `advisor_reply_rag_def_audit.md` 采纳 A 优先级：不原地改历史 JSONL；写 v3 规范（`definitions_spec.md` / `metric_registry.md` / `annotation_protocol.md` / `evidence_unit_protocol.md`，旧版备份 `*_v2.md`），冻结 v3 normalizer `N=remove_unicode_ws(NFKC(s).casefold())`（Unicode 16.0.0），明确 anchor_type、D_u、outside_occurrence、unit 原子性、m=0 NA/defect 分母、micro/macro recall、distinct_acceptable_source_all vs doc_represented、doc_first_occ_docrank@k;B。
- 全量 canonical 审计（`build_canonical_v3.py`/`canonical_v3_manifest.json`）：9 annotated 文件 520 records/588 units，v3 canonical sets vs legacy **0 mismatch**；schema validator `validate_schema_v3.py` 9 文件 0 errors（duplicate key 拒收）；`queries_annotated` 368 contexts 中 1 条 old77 x21 `A_u=∅`（旧 MIN_CHARS=80）ineligible/excluded、367 eligible；旧 keyword 200/368 contexts 存在 outside occurrence（最多 163 chunks），只作诊断不并入；single24 12 条 lexical-support 矛盾标 quarantine + 派生 sidecar；multi39 72 units 1 acceptable chunk、6 units 2 chunks、0 题同 chunk 覆盖两 unit。
- 重算（`recompute_canonical_v3.py`/`canonical_recompute_v3.json`）：multi39 BGE B50 all@5=71.79、recall micro/macro=84.62、distinct_acceptable=71.79、doc_represented=71.79；decomp primary=82.05、recall=88.46、distinct=82.05、doc_represented=89.74；union top50 oracle=89.74/94.87；secondary 74.36；single24 hit@5=100、para24=79.17（doc_represented=83.33）；B100 baseline all@5=71.79 但 doc_first_occ_docrank hit@5=89.74 vs B50 92.31（不同 B 配置，不比较优劣）。因 588/588 unit sets 相同，所有由 A_u 确定性派生的旧数保持不变；不能据此外推到新 normalizer/新语料。
- 代码：新增 `definitions_v3.py`；`run_eval.py` 输出加 `metric_definition_version`、B-tagged `doc_first_occ_docrank@k` 与动态 `doc_hit_definition`（旧字段留 legacy alias）；历史 results 不覆盖。
- 仍未满足（外部门）：独立 author/human 盲测、模型路由锁定、answer-level 人工校准、人类 κ、真 multi-hop/跨文档泛化；B（同 author n≈120 四臂）只在 A 通过后作为探索性复现，不能叫独立确认。

## 28. C 阶段：子查询分数感知合并单一诊断（2026-12-24，post-hoc）

- 经顾问 `advisor_reply_rag_b_replication.md` 审查 B 现有设计未满足 P0（独立 author/模型快照锁定、文档聚类 inference、盲语义审计、A3 回退等），未执行 B、未生成 B query/检索；仅冻结 `sealed_sources_b.json` 候选采样（140 对，未使用）。
- 按顾问 A 回复对 C 的预先许可，在 multi39 跑单一预写规则 `decomp_c_prereg.md`：对子查询 top5 重算 BGE rerank 分数（390 pairs、顺序 0 mismatch），每子查询 min-max 归一，必选 top1 each，余 3 slot 按 next z 最大贪心，不足 baseline 补。
- 结果（v3 canonical）：C all@5=33/39=84.62%（recall 89.74、distinct 84.62、doc_represented 89.74）；vs baseline 28/39 +5/-0，diff +12.82pp，bootstrap CI [2.56,23.08]，exact McNemar p=.0625；vs primary RR 32/39 +1/-0（补回 R03），p=1.0；剩余 merge loss 2 条（Q11/R06 深位 rank4/5）。
- 结论：post-hoc 单一诊断，不显著（p=.0625）、非确认性、不能称突破/SOTA；只说明置信度分配可避免 primary 丢失 R03，不能替代独立 item/author 复验；B/D 门槛未变。

## 29. 统计推断条款 v3.1：cluster-aware 审计（2026-12-24）

- 触发：顾问 `advisor_reply_rag_b_replication.md` 指出文档复用使 paired exact McNemar 独立性失效；本轮查资料（pigeonhole/dyadic clustering，Owen 2007、Davezies et al. 2021、Cameron-Miller）后按 `advisor_reply_rag_cluster_inference.md` 增补 v3.1 统计条款（`definitions_spec.md` §8、`metric_registry.md` §5），不覆盖历史值。
- 依赖审计（`cluster_aware_v3_1_results.json`）：multi39 39 queries / 52 unique docs / 26 docs reused（max 2）/ A端34 unique、B端33 unique、跨端重叠15；全部 advisor-authored、batch 元数据缺失 → `author_batch_dependence_unidentifiable`。discordant 独立 doc/fact 簇：C vs baseline 5、primary vs baseline 6、C vs primary 1，均 <10。
- 重算（5000 次，seed=20261224；pigeonhole 加权比率 + node single-weight 敏感性）：
  - C vs baseline：+12.82pp，b/c=5/0，exact p=.0625（descriptive_unclustered），query CI[2.56,23.08]（unclustered_display），pigeonhole CI[0.00,34.69]，node CI[0.00,33.33]，LODO 10.53–13.51pp。
  - primary vs baseline：+10.26pp，5/1，p=.2188 描述，query CI[0,23.08]，pigeonhole CI[−8.57,34.00]，node CI[−8.57,32.26]，LODO 7.89–13.51pp。
  - C vs primary：+2.56pp，1/0（仅 R03），p=1.0 描述，pigeonhole CI[0.00,15.15]，LODO 0–2.7pp；单例机制线索，不能证明机制。
- 结论订正：撤回 primary RR“探索性趋势”措辞；C vs baseline 为方向为正但不确定（兼容零效应和大效应），不能称显著/趋势/稳健/确认；query bootstrap 只作未聚类展示；B 仍因 P0 不启动；不覆盖历史结果，新增 sidecar。

## 30. Dependency registry & Claims Ledger v3.1（2026-12-24；冻结）

- 按顾问 `advisor_reply_rag_claims_ledger.md` 完成 v3.1 依赖登记与总 claim 表：`dependency_registry_v3_1.py`/`update_dependency_registry_v3_1.py` → `dependency_registry_v3_1.json`；`claims_ledger_v3_1.md`。
- 依赖：orig28/para28 共享28 facts+22 docs(max reuse3)禁止合并 n=56；single24/para24 共享24 facts+24 docs 禁止 n=48；multi39 派生父集含 multi21=21/multi_synth8=8/新10（52 docs,26 reused,max2，禁同池）；new22/expanded22 各22q/22facts/22docs且 fact/doc overlap=0；author batch unidentifiable。
- 410 统计字段逐项入 `p_fields_flat`，全部 `inference_tag=descriptive_unclustered`、`confirmatory_supported=false`；无 confirmatory 字段。
- 措辞订正：BGE vs mmarco 仅描述性差异（removed “large effect/superiority”）；qcover 显著/创新 retract；decomp 趋势 retract（inconclusive，非无效应/等效）；C “正向”改“方向不可判/不确定”；single24/para24 NI、distractor 无效应/稳健、LLM-LLM 质量/人类真值、multi39 独立 n、multi21/synth 独立重复 -> invalid+retract；缺失 raw ranking/checkpoint/batch/fact_id -> unrecoverable。
- 补 `definitions_spec.md` §9 RAG 操作定义/no-retrieval+oracle-retrieval 消融/统计依赖要求；当前无完整同生成器消融链，不称完整 RAG 确认。
- 冻结状态：`confirmatory_supported=0`，`frozen_no_confirmatory`；不再以同数据等待 D gate 升级；新实验须新建 v4 预注册与独立 author/盲审/聚类/raw artifact。

## 31. No-retrieval ablation（2026-12-24；diagnostic only）
- 按 v3.1 §9 的缺口（此前 answer pilot 只有 oracle vs retrieved）：新增 N1 no-retrieval parametric（无 contexts，可凭自身知识/可 abstain）与 N2 strict-empty（旧 RAG prompt 仅 contexts=[]）各 16 条（M01–M08,Q01–Q08; idle anonymized NR01–NR16；DeepSeek deepseek-v4-flash API）；统一 v2 rubric 盲评 64 条（DeepSeek self-family LLM judge，空 contexts 的 faithfulness/citation=N/A）。
- 结果：N1/N2 均 16/16 abstain、invalid citations 0；correctness N1 mean .25（4 条给1，其余0）、N2 0；oracle 2.562、retrieved 2.125；N1−oracle −2.312（16 worse/0 better; CI[-2.562,-2.0]）、N1−retrieved −1.875（14 worse/2 tie; CI[-2.375,-1.375]）、retrieved−oracle −0.438（6 worse/2 better/8 tie; CI[-0.938,0]）；16 条32 unique docs/doc reuse0。
- 限制：n=16、同 family generator/judge（self-preference 风险）、无 human κ、无显著性/确认；N1 允许参数化不是纯 context 消融，N2 才严格空上下文；full RAG 确认仍需独立 judge/聚类-aware/完整链；旧 oracle/retrieved 新统一重评与旧值略有差异，以新统一表为准不混用。

## 32. No-retrieval 独立-family judge 复核（2026-12-24）
- 为缓释 DeepSeek generator/judge self-family，使用 WorkBuddy MiniMax-M4（8/8 批 output 含 MiniMax-M4；64/64 JID 完整）重评同一 `answer_judge_nr_prompt_1..8`（盲化 JID/同 rubric/空 contexts N/A）；`eval_noretrieval_minimax.py` → `answer_nr_judge_minimax_results.json`。
- 均值：oracle2.688、retrieved2.188、N1 .25、N2 0；与 DeepSeek judge correctness exact 61/64、within1 64/64、QWK .986；faith 31/32、context 64/64、abstain 62/64。两 judge 方向一致：无检索 16/16 abstain、远低于 oracle/retrieved。
- 限制：LLM-LLM consensus（同 rubric/同输入、arm-label 盲但 contexts 可见）、无 human κ、n=16、无显著/确认；GLM-5.4 误选单批隔离未入统计。`frozen_no_confirmatory` 不变。

## 33. No-retrieval 第三 judge Hy4.1 flash（用户指定 WorkBuddy 模型，2026-12-24）
- 按用户要求 WorkBuddy 模型用 Hy4.1 flash；8/8 批输出含 Hy4.1 flash 标签，64/64 JID 无缺失；同 `answer_judge_nr_prompt_1..8`/v2 rubric/空 contexts N/A；`eval_noretrieval_hy41.py` → `answer_nr_judge_hy41_results.json`。
- 均值：oracle2.562、retrieved2.000、N1 .25、N2 0；vs DeepSeek correctness exact62/64、within1 64/64、QWK .9901；vs MiniMax exact59/64、within1 64/64、QWK .9762；faith 31/32 vs DeepSeek、citation 31/32、context 63/64、abstain 62/64。
- 三 judge 方向一致；仍 LLM-LLM consensus（同 rubric/输入、无 human κ、n=16），非显著/非确认；`frozen_no_confirmatory` 不变；顾问 `advisor_reply_rag_hy41_judge.md` 指出第三 judge 边际价值低、下一步优先人工校准，停止追加 judge。

## 34. Generator-family sensitivity：Hy4.1 flash（用户指定 WorkBuddy 模型，2026-12-24）
- 按用户指定 WorkBuddy 模型用 Hy4.1 flash；8/8 输出含 Hy4.1 flash 标签（q_oracle 首次抓取异常重试后 64/64 JID 完整）；同 16 queries/4 arms：oracle/retrieved/N1 parametric/N2 strict；生成机械 oracle abstain0 invalid0、retrieved 3 abstain invalid0、N1/N2 16 abstain invalid0。
- DeepSeek API judge（独立于 Hy4.1 generator；同 v2 rubric；无 human κ；--allow-peak）：oracle 2.625、retrieved2.188、N1 .375、N2 0；N1−oracle −2.25（0/16/0）、N1−retrieved −1.812（0/14/2）、retrieved−oracle −.438（2/6/8）；vs DeepSeek-generator same judge 逐query差异 +.062/+0.062/+.125/0（13–16 ties）。
- 结论：方向在 generator-family 替换下描述性保持；n=16、共享 rubric/无 human、跨 generator judge 有 DeepSeek-family 偏置风险，不能报 accuracy/显著/确认；`frozen_no_confirmatory` 不变。

## 35. Gate D v3.2 human-perspective rubric paired audit（2026-12-24）
- 用户指示转达顾问“人工比不过 LLM”；`advisor_reply_rag_human_weak.md` 接受 human 不再唯一前置，要求 prompt 把人类视角操作化、禁 severity 词、paired 旧/新 rubric、限 claim ceiling。
- 新建 `answer_eval_rubric_v3_2.md` + 8 prompts；Hy4.1 flash（WorkBuddy，用户指定；batch1 retry 成功，8/8 标签核验，64/64 JID）与 DeepSeek secondary API（64/64）paired 重评同 64 条：
  - Hy4.1 flash old vs v3.2：mean 1.203→1.203，QWK .9898，exact62/64，within1 64/64，better/worse/tie 1/1/62；
  - DeepSeek old vs v3.2：1.234→1.281，QWK .9860，exact61/64，within1 64/64，3/0/61；
  - v3.2 arm means Hy4.1：oracle2.500/retrieved2.062/N1.250/N2 0；DeepSeek secondary：oracle2.688/retrieved2.188/N1.25/N2 0；rank orders 全一致 oracle>retrieved>N1>N2。
- 状态：v3.2 新 rubric 仅 1 个独立 family primary（Hy4.1；DeepSeek same generator family secondary），旧 rubric 独立 family 2（MiniMax/Hy4.1）→ limited/not full Gate D pass；无 human κ/锚点；`frozen_no_confirmatory`、`confirmatory_supported=0` 不变；不得写 human-calibrated/accuracy/显著/确认。

## 36. P1 新 item 检索测试（2026-12-24；探索性）
- 预注册 `sealed_b_p1_prereg.md` 在检索/分解前冻结；140 fresh sources → 120 valid（DeepSeek service-level author prompt v2；20 invalid 记录）；Hy4.1 flash（WorkBuddy，用户指定）分解 120/120（missing0/invalid0；k {1:18,2:102}）；GPU B50 检索；A0 baseline/A2 RR/A3 score_minmax；1020 score pairs 0 order mismatch。
- 结果：A0 70.83%、A2 83.33%、A3 85.83% = union top5 oracle 85.83%（union50 90.83%）；primary A3 vs A2 +2.50pp b3/c0 exact p=.25 描述、doc-cluster CI[0,8.33]、LODO 1.75–2.65pp、独立簇3<10；A3 vs A0 +15pp b19/c1 p=4e-5 描述 cluster CI[4.90,27.91]；A2 vs A0 +12.5pp b17/c2 p=.000729 cluster CI[3.01,24.55]。
- 依赖/audit：55 docs/43 reused/max7；semantic audit 15/24（both_required false 1/15 B029；9 missing）未剔除；同 author 服务级、Hy4.1 flash 分解、无 human κ；结论 exploratory/conditional，不称显著/趋势/确认；`confirmatory_supported=0`/`frozen_no_confirmatory` 不变。

## 37. P1 收尾与定义审计（2026-12-24）
- 按顾问 `advisor_reply_rag_after_p1.md` 冻结 P1：primary A3 vs A2 +2.5pp b3/c0 p=.25 descriptive，doc-cluster CI[0,8.33]，LODO 1.75–2.65pp，3 簇<10 → 不显著/不确定；不能写趋势/泛化/确认；secondary vs A0 仅观察。
- 定义/必要充分条件限制：author attrition 20/140=14.3% 准入拒绝；k=1 fallback 18/120；k=2 子集 102：A2 85.29/A3 88.24（+2.95pp/3 仍不确定）；semantic audit 仅 15/24（both_required true14/15、false B029；9 未完成），不得称 both_required 已证充要/语义有效；excl B029 不变；union subquery top5 85.83/top10 90.00/top20-50 90.83 仅 post-hoc oracle 假设（未在 P1 跑 C_top10）。
- P1 不再调参；P2 草案要 fresh sources/new author/new decomp/n≈240/C_top10 vs RR_top10 或 C_top5 vs RR_top5 二选一；`frozen_no_confirmatory` 不变。

## 38. P2 Go/No-Go 与 corpus 剩余池审计（2026-12-24）
- 按 `advisor_reply_rag_p1_exhaust.md`：P1 冻结；剩余 77 docs 排除旧 annotated/heldout/sealed_b 源后 eligible 5464 chunks 但仅 38 docs，cap4 63 pairs/cap6 90 pairs < n≈240 → P2 No-Go；同 corpus 高复用不得称 fresh/doc-disjoint；跨 P1+P2 pooling 不可作确认。
- 可用新文档只读审计：finagent/docs+factor-falsification 5472 非空 md，5398 个不在 v2_77（76.86MB；含 _tmp/归档/大文件需 eligibility 过滤）；P2 若启动须新 docs≥120缓冲/doc-disjoint/新 core hash/新 author+decomp/唯一 primary/semantic audit/stat gate；当前仅审计未执行。
- P1 frozen/null 保持；`confirmatory_supported=0`/`status=frozen_no_confirmatory` 不变。

## 39. P2 fresh corpus 选样/构建/审计（2026-12-24）
- 扫描 finagent/docs+factor-falsification 非 v2_77 md 5398 → clean 4529/74 dirs（过滤 _tmp/archive/size/hash/alnum/旧 quote）；随机180 发现 108 anchor/handoff 集中 → 改 parent dir cap3 → 162 docs；近重审计发现 9 fresh 近重对 +1 对旧近重（cos>.95）→ 剔除10 docs → **152 docs/3817 chunks**，doc_id∩v2_77=0，old quote leak0；cross-old max .891，within-fresh max .9395（>0.95=0，>0.90 18 chunks 待 family）；token max496 >512=0，heading-only0。
- 仅 corpus 构建完成；未 author/P2；尚缺旧结论可答性审计、doc family/version 隔离、role-swapped 模型预注册（Hy4.1 author+DeepSeek decomp 两 family 已在 P1，非全新）与 pilot；`frozen_no_confirmatory` 不变。

## 40. P2 fresh corpus 语义可答性审计（2026-12-24）
- 旧 P1+multi39 159 queries retrieval fresh corpus B50→top10；65 sample（29 13gram阳性+36 random阴性）DeepSeek same-family LLM screening audit：Full 0/65、Partial 25/65=38.5%、Not40；阳性层 Partial14/29=48.3%、阴性11/36=30.6%；P1 21/54、multi39 4/11。
- 按 `advisor_reply_rag_fresh_audit2.md` 阈值（Full≤2%、Full+Partial≤5%、阳性层>10%停）失败 → **P2 当前 No-Go**；不能剔97 docs（余52不足）；不能改阈值/judge/事后排除；需外部/新领域 corpus；P1 frozen，`frozen_no_confirmatory`。

## 41. P2 external corpus 审计（2026-12-24）
- 按 `advisor_reply_rag_ext_corpus.md`：本地非FinAgent 148 docs/84 dirs/1897 chunks；old quote leak0、旧答案13gram1/159、cross-old .8785；semantic 65: Full0/Partial2(3.1%≤5%)/阳性0% 通过语义阈值。
- 但 >.95 family graph 仅63 families（max comp30）/rep chunks1022，cap4 max≈126 pairs<n≈240 → 确认性 P2 No-Go；family 不能以目录代替；降 n 只能 underpowered pilot；下一步 C 停 P2/负结果/可行性或 A 外部公开 corpus≥120 families；P1 frozen/`frozen_no_confirmatory` 不变。

## 42. P2 最终 No-Go 与 power/定义冻结（2026-12-24）
- 外部本地 corpus semantic 通过（Full0/65,Partial2=3.1%）但 family 去重63/1022 chunks、cap4 max126 pairs；power sim p10=.025 p01=0：n240 .559/n360 .884/n480 .983（p01=.005: .283/.499/.666）→ n=240 不足，需 n≥360 无loss（有loss>480或更大MDE）；当前 corpus 不可行 → confirmatory P2 最终 No-Go。
- 定义条款：n=独立配对单位；family=embedding>.95连通分量非目录；13gram仅启发式；semantic judge需独立/校准；power/阈值预注册；role-swapped非全新；C收尾Go，GateD/answer-level仅探索性Go；`frozen_no_confirmatory`。

## 43. 全量外部corpus family阈值敏感性与最终冻结（2026-12-24）
- 全量480 external docs → 5120 chunks, old quote leak0；threshold .90/.93/.95/.97/.98/.99 families 57/79/95/128/149/172，cap4 max pairs 114/158/190/256/298/344；largest component 361→228 docs；均 < n≥360 (power≥.80 无loss) 且有 giant near-dup component → confirmatory P2 最终 No-Go 确认；无需再 semantic/author。
- Power/定义条款：n=独立paired units；family=embedding>.95连通分量（敏感性.90–.99）；13gram仅启发式；power table pre-reg；外部公开corpus≥180 families prerequisite；GateD/answer-level only exploratory；`frozen_no_confirmatory`。

## 44. 最终综合与本地 confirmatory 关闭（2026-12-24）
- `rag_final_synthesis.md` 汇总 definitions v3/v3.1、GateD v3.2、P1 null/uncertain、P2 No-Go（FinAgent semantic失败；本地外部480 docs family 57–172/cap4 114–344 pairs< n≥360；power sim n240 .559/n360 .884/n480 .983）；`confirmatory_supported=0`；不把No-Go写RAG无效/等价/confirmatory阴性。
- 外部公开 corpus restart 5闸门（独立公开许可+泄漏/family冻结；dry-run pairs≥n_req、重算power；新预注册锁版；held-out锁定盲法；不达不restart）；本地 confirmatory 停止。

## 45. 公开 arXiv corpus restart 审计（2026-12-24）
- 342 docs/1583 chunks/333 families(cap4 max666 pairs; dry-run 676≥360); old quote leak0; old query13gram0/159; old answer13gram3/159; cross-old max .8732; semantic 65: Full0/Partial0/Not64 (missing B088 worst-case1/65=1.54%≤阈值).
- ICC .0/.05/.10/.20 → power .89/.857/.823/.738 (n360; m2.16); ICC.20 不足；license 未逐篇审计/B088 missing/3 positive & >.8 620 chunks待审/pair跨family未冻结；同P1模型family仅新外部预注册复现非新模型family确认；当前 authoring No-Go，先冻结 corpus/audits/P2 prereg。

## 46. arXiv public corpus 去重修复与 P2 新外部预注册（2026-12-25）
- 发现原 URL 带 version/fragment/query 造成 doc 重复；按 base arXiv ID 去重 → 330 docs/1524 chunks/330 families(.95,edges0)；cap4 dry-run 652 pairs≥n480；560 pair manifest冻结 hash4a00c6；old answer13gram3/159、old query0、cross-old .8732；dedup changed11+B088重审；65/65 Full0/Partial0/Not65（DeepSeek同family screening）；license 记录 arXiv API ToU metadata CC0（仅title+abstract，非法律意见）；power ICC.20 n480=.868≥.80（n360=.738）。
- 冻结 `p2_arxiv_prereg.md`（n480 target、unique primary C_top10 vs RR_top10、actor/decomp/hash/stop）；Conditional Go authoring；confirmatory 仍待独立 semantic judge/人工审；同P1 model family仅新外部预注册复现；未 author/未 P2 运行。

## 47. P2 arXiv attrition 停止与 No-Go（2026-12-25）
- 560 pairs author 完成，严格验证 valid470、invalid90（unusable77/label5/no_match4/len2/len1/lcs1）→ invalid90/560=16.07% > 80绝对门槛、valid470<480 → 协议停止，confirmatory P2 No-Go；不可补样/改pair/改阈值/用470替代480/称powered。
- 独立语义judge Hy4.1 flash 65/65 Not（含3旧13gram阳性+B088）只screening；定义订正分母560/绝对门槛/valid目标/ICC power近似；pair chunk_id 1-based与模板pid示例错配按quote重映射；停止P2主实验，470仅可post-No-Go exploratory。

## 48. P2R pilot（2026-12-25）→ Stop
- 修正版（same-topic/full abstract/prompt v3）：valid23/24、invalid4.2%；natural23/23、one_question23/23；both_required 21/23 true（PP18,PP24 false）、leakage1/23（PP18）；Hy4.1 partial4/23（PP18 false一致，其余超时）。
- Gate Stop（both_required<22/24、leakage>0）；不扩560；含内容词“摘要”误杀validator bug已修正；下一步需更强pair relation筛选（summary→QA→connection）与反泄漏prompt，新pilot；不称成功。

## 49. P2R-2 定义/验证器审计与订正（2026-12-25）
- **量纲/边界矛盾（实伤）**：quote 规范 N(去空白)20–120，而 chunk=500/overlap=100（步长400）；任何 raw 长度 >100 的逐字 quote 可能跨两个 chunk（无任一 chunk 包含全 quote）。实测 PP07 quote2 N=118（chunk855 prefix100 / chunk856 suffix107）、PP23 quote2 N=114（chunk710/711）→ 2/24 invalid。这是单元定义与切分参数矛盾，不是 author 语义错误。修正候选（新预注册）：quote raw≤100（或 N≤80）可保证落入单 chunk；或 chunk-aware 允许多 chunk 覆盖并同步改 acceptable 定义；不得事后改本 pilot。
- **LCS 未遮蔽专名（实伤）**：raw LCS≤15 命中 PP20 的 16 字符方法名 `ThinkWhenYouNeed`（原文 "Think When You Need"）→ 1/24 invalid 假阳性。修正候选：先遮蔽题名/方法名实体或只对 CJK/复制片段判 LCS；full quote containment 与语义 judge 保留。
- **usable vs invalid 分栏**：`unusable_by_author` 3/24（PP02/PP06/PP17，合法弃题）与确定性 invalid 3/24 分列；两者共同决定 Gate（valid=18<22、invalid=3>2），不可把 usable=false 混入 schema invalid 或静默补样。
- **relation prefilter 主次**：BGE/标题/实体/length 单独不分离旧 PP18/PP24（Worker2）；LLM relation judge 亦只是辅助；本轮 relation=yes 137 中 author 仍弃题3/24，证明 relation≠authorable；下一步需 authorability prefilter + 保持独立 Compare 硬 veto。
- **judge 口径分歧**：Hy4.1 判 leakage0/18，DeepSeek triage 判3/18（高层主题短语 compaction/translation）；预注册规定分歧需第三独立裁决或按 fail；本 pilot 已 Stop，不靠此翻案，但下轮须在 rubric 中明确“主题短语复述 vs 泄漏”边界或做回译/语义遮蔽。
- 操作修正：WorkBuddy `wb_send_prompt.py` 模型菜单坐标/`已完成`稳定检测曾 bug（会错选模型或早存），已修复并以 T1 selftest 验证 Hy4.1 flash；**T1/“selftest”是合成哨兵，不入任何语料/指标**。独立审计因脚本/中断曾 partial，最终 18/18 完整，不把 partial 当通过。

## 50. P2R-3 定义修正与验证（2026-12-25）
- quote 单元：raw≤100/N 20–80 与 chunk 500/overlap 100 对齐（行步长400；raw≤100必落单chunk）；保留 chunk binding 校验；P2R-3 0 invalid。worker3 实测旧 P2R-2 21 usable 中 15 侧 raw>100，跨块概率≈(L-100)/400；raw>100非必然失败但属风险；不得设 label_defect_excluded 稀释 invalid。
- LCS v4.1：遮蔽 title-head 专名 + identifier tokens 后再判 masked LCS≤15（正文与 quote）；≥4 连续 Latin token 串命中源文/quote HARD；raw LCS仅报告。旧首版 mask_alnum 删全部 Latin → LCS 近乎恒0且 5-token 抄写漏检；已改并自测（5-token copy 红、GODE copy 红、PP20 专名不误伤；PP20 整体仍因旧 quote 长度 N96/raw108 不符合 v4.1，不可写“整体pass”）。
- 语义泄漏：LEAK-DEF-v1（答案性命题泄漏）——结论/机制谓词/结果数字/翻译改写压缩足以还原答案/答案方向；仅点主题/对象/比较维度不算；对称 mechanical_parallel；双向 other_text_role；正反例含 translation/numeric/answer_leak/共同推断。P2R-2 DS/Hy 分歧为旧 rubric 字面歧义，P2R-3 未跑 DS triage，独立 Hy4.1 gate。
- 两分母：attempt N=36（unusable 7、invalid 0、valid 29）→ clean 24 → final24。final-24 natural/one_question/hard-clean 由 clean 定义恒真，唯一非平凡门 clean≥24/36 + audit100%；yield 24/36=66.7%（Wilson 50.3–79.8），未跨 560 外推；confirmatory 仍 0。
- 局限：LEAK-DEF-v1 负例沿用 P2R-2 争议项 PP08、正例旧 PP18，属旧数据校准非人工金标；未跑 worker3 建议的旧正/负控独立校准门（T11）；author prompt 正文未逐字写 masked LCS/token-run，validator 实际执行；最终24由clean定义构造性成立。

## 51. P2R-4 检索 pilot 定义/数据审计（2026-12-25）
- Gold-unit：definitions_v3 canonical N 对 48 units 重算 A_u 与 acc1/acc2 0 mismatch；48/48 units 非空、m=2；48 unique docs；outside occurrence 0；title-only 0；2 units 多 acceptable chunks（RP19/q2 [640,641], RP27/q1 [1143,1144]）按任一命中计 unit hit，不重复计；worker6 独立复核 24/24、48/48 通过；5 个非阻断（masked_spans 顺序、RP05 title-embedded chunk、多 chunk overlap、3 非final24 corpus header、注释 cap 不一致）。
- 定义语义：all_required_units@5 是 quote-anchor 覆盖的精确布尔（不是 answer correctness/semantic sufficiency 的充要条件）；doc_represented 必要非充分；any_unit 必要非充分；distinct_acceptable_source 本数据=all；m=2 时 micro=macro；candidate@50 与 all@5 差只描述候选覆盖 vs 排序/截断，不作因果归因；n=24 只描述，不 CI 推断/显著性。
- 配置缺陷（重要）：中文 query vs 英文摘要 + BGE-small-zh-v1.5（Chinese model）+ query instruction；BM25 jieba 对 17/24 纯中文 query 返回空（0 CJK in corpus），RRF 在 17/24 退化为 dense；definitions_spec §2 写 BM25 含 heading，但 P1 run_eval 与本脚本用 text-only（已标为 P1-faithful frozen legacy，不能称符合 spec）；本轮按 p2r4_prereg 不调参/不换模型/不翻译，结果是该冻结配置在 post-filter bank 上的描述性表现，不外推/不称 RAG 无效。
- 结果：all@5 dense 1/24、BM25 1/24、RRF 2/24、rerank 1/24；candidate all@50 4/24/2/24/4/24/4/24；candidate miss 29-41/48 units 主导，排名损失较少（rerank 6 units candidate-covered but rank>5）。worker5 审计赛后返回（未重跑）；后续须新 prereg 解决跨语言配置并重评。`confirmatory_supported=0`。

## 52. P2R-5 跨语言配置诊断定义审计（2026-12-25）
- gold-unit 复核保持 48/48、0 mismatch、m=2；candidate_all@50 必要非充分、all@5 quote-anchor 覆盖代理非答案正确性；m=2 micro=macro；n=24 描述性不显著性；candidate vs rank>5 仅描述。
- 翻译协议：只传 pid+query 不传 gold/quotes/corpus/检索结果；固定 prompt/模型；确定性实体/数字保留检查 + Hy4.1 独立审计；ITT 全 24；但单次 LLM 翻译同 author family 无人工/回译，非 human gold。
- MiniLM 配置：模型默认 max_seq=128；实测 675/1524=44.3% chunks >128 tokens、会截断；本轮冻结 max_seq=256（max chunk 189 tokens，>256=0）并记录；若用 128 只能标 trunc 诊断。
- BM25：本轮按 definitions_spec §2 用 heading+text，jieba/stopword 原样冻结；P1/P2R-4 text-only 记为历史 deviation；C 同时改 heading+query 语言，不能作单因素归因。BM25 nonempty 24/24（翻译后），候选覆盖显著改善。
- 结果：A/C/D/E all@5 0/2/4/3 of24；all@10 4/8/9/10；candidate@50 14/18/19/19；主瓶颈由 candidate miss 转为 top5 rank>5（21–27 units）。仅为配置诊断，非 confirmatory/无 pass 阈值/不能选 best；P2R-2 Stop 不翻案。
- 赛后 Worker7 审计发现翻译 prompt 示例实体表误含 `Think-Bench`（不在 24 输入 query，仅在 RP19 gold answer）；输出审计 0/24 含该词、实体保留 11/11、Hy4.1 24/24 no_added_answer/no_expansion，未观察到输出泄漏，但 prompt 构造有 gold-邻近代词暴露偏差；已披露不重跑/不择优，后续 prompt 禁止列输入外实体。Worker8 完整翻译 QA 协议运行后才返回，本轮为简化确定性检查+Hy4.1 审计。

## 53. P2R-6 held-out bank 定义/数据审计（2026-12-25）
- 预注册与抽样：剩余 77 relation-yes，seed20261234 doc cap≤2 N=40（65 docs，22/65 与 final24 docs 重叠；pair overlap 0；doc use max2 披露）；author v4.1；validator 添加 final24 duplicate query/quote 检查。
- 结果：valid 27/invalid 12/unusable 1；invalid 12/12 `duplicate_final24_quote`（同 doc 复用导致 quote 重选；按预注册计 invalid）；Hy4.1 27/27 审计 complete → clean 22（clean<24 target；unclean 5：4 not_natural 因“这两种”指代不自包含、1 mechanical；generic 指代是真实 query 质量问题，非 validator 误伤）。按预注册不补样/不替换；actual N=22，不能称 24 bank 或强结论；未做检索。
- 定义教训：held-out 的“quote 独立性”与“doc reuse”冲突——同 doc 复用会带来 exact gold-quote 重叠；若要求 fresh quote，必须避开 final24 docs/相关 relation 对，不能仅排除 pair overlap；当前剩余 relation-yes 77 中仅 26 对双方 docs 均在 final24 外（不足以 40 attempt），下一步需扩 relation 候选池（548 未判）或扩 corpus，新 prereg。

## 54. P2R-6B held-out bank 定义审计（2026-12-25）
- 关系预筛 394 全判/直接抽样（不再 240 扩展）；relation-yes 93；新率 23.6% vs 旧 both-outside 16.0% p=.015，提示 relation judge 批次顺序/漂移，不作可交换率；relation 预筛非前瞻披露。
- 抽样：seed20261237 cap≤2→40/70 docs/final24 doc overlap0；仅 final24 doc/pair-disjoint，doc overlap with prior 33/70、topic batch与final24 32/40、近邻 cos≥.85 35/70 已披露；cap≤3 未触发。
- Author v4.2 自我包含规则 + validator generic deictic regex HARD + intra-bank duplicate guard（worker10 后加，HP05/HP24 invalid）+ final24 duplicate check；验证前修 standalone A/B label regex 误伤 “A Survey” HP07；披露。
- 结果：valid33/invalid2/unusable5；Hy4.1 33/33 complete → clean24/33（24/40 attempt）；unclean9（HP01 leakage_translation；8 mechanical）。clean 24 达成 target；bank `p2r6b_bank.json`，未触碰检索；non-confirmatory；Hy4.1 对部分含“分别”query 口径敏感（clean 内亦有“分别”判 false）已披露。

## 55. P2R-7 分解诊断定义/审计（2026-12-26）
- 指标：primary A2 all_required_units@5（固定 A2 top5 序列；候选池 per-subquery top50）vs D_B100 all_required_units@5;B=100（匹配 200 raw candidates；D_B100 100 dense+100 BM25）；A2 vs D_B50 仅 operational ;B=50；不外推/不 p 值；A2 2× query-side 成本披露。0-based cid=DB id−1 + 1-based 负控 0/24。
- 审计：translation bank Hy4.1 bad1/24 HP03；subq bad0/48；decomp fidelity DeepSeek bad2/24 HP07/HP17（complementary_cover 遗漏）；leakage 0/24；均 <3/24,<3/48 阈值，保留 ITT，无剔除；交叉 guardrail（DeepSeek translator+auditor；Hy4.1 generator+auditor）非独立/非 human。fidelity order_matches_mention 全 true；no added_entities/generic。
- 结果：D_B50/D_B100 all@5 11/24；A2 12/24（primary +1；3 gain/2 loss/19 tie）；A2_swap 14/24（仅敏感性，提示槽位顺序交互）；A2 all@10 17 vs D_B100 18；candidate@50 A2 21 vs 23；doc_rep A2 21 vs 17；union oracle 24/24。非 confirmatory；不能选 best/改 primary；下一步需扩 bank+更强审计+修互补维度遗漏。

## 56. P2R-8 审计与停止（2026-12-26）
- 关系保留 prompt v2 使子查询语义失败由 v1 的 2/24 增至 11/24：同时要求“拆两侧”与“每子查询保留比较/互补关系”导致单侧子查询保留关系词却缺对照对象（HP18/20/21/25/26/28/31/32），或两子查询反向重复（HP17）；auditor relation_preserved/faithful_split/complementary_cover 判 false。阈值 ≥3/24 → 检索前 Stop，未跑检索；不得把 audit stop 当“未通过=可调 prompt 继续”；不再同 bank 调参。
- v2 子查询翻译 Hy4.1 bad 2/48；leakage 0/24；v1 P2R-7 结果不追溯修改；`confirmatory_supported=0`。

### 55-订正 E1（2026-12-26）
- `eval_p2r7_decomp.py` 把不同深度 merge 列表拼接导致 A2 secondary 错误；以冻结 slot_audit top5/top10/top50 分深度独立评估（不能拼成一个列表），A2 all@10=20/24、candidate@50=24/24、candidate recall@50=100%、doc_coverage=24/24；primary all@5=12/24 不变；swap all@5=14/24 不变，swap other secondary 不可从损坏 details 独立恢复，Worker12 重建值标待复算。教训：不同深度定义必须分别评估，禁止把不保证前缀关系的深度列表拼接；D_dup 要检查最终组装列表。

## 57. P2R-9 Phase A 语料审计（2026-12-26）
- 语料 364 docs/1724 chunks ext-only；确定性泄漏/重复/family 审计通过（0 hits；family95 363/largest2；cross-old max .9233）；但语义 screening 48 old queries：Full 0、Partial 10（20.83%）>5% 保守阈值 → Audit Stop；Partial 多源于新主题与旧 query 主题重叠；不静默删命中 docs 翻案，不以 13gram 零命中代替语义审查。
- 结论：Phase A ext corpus 不可称 fresh-for-P2R-9/不可作 confirmatory；未进入 author；下一步换更远主题或剔除后新预注册重筛。

### 57-订正（2026-12-26）
- 审计脚本 `audit_p2r9_ext.py` 的 8-token/13-token 分支因 N() 去空白后按空格 tokenize + 中文无 alnum 而结构性失明，零命中撤回；旧 quote 仅 129/204。语义 screening 20.8% 因 rubric drift 不可与旧 0/65 比较；Stop 由程序阈值成立但理由应写“审计协议未对齐/主题邻接”，不是“旧答案泄漏率20.8%”。下一步 P2R-9B 修正协议/换主题/正控。

## 58. P2R-9B 语料审计（2026-12-26）
- 255 docs/1241 chunks ext-only；ID/title overlap old+prev0；full 546 quotes exact0（old330正控204/204）、8-token new1通用短语（正控183）；full314 QA ascii/CJK13 0；旧 QA semantic screening strict gold-answer BGE hybrid+rerank top10 Full0/314、Partial1/314=0.32%（judge行异常待复核）≤5%；old330正控48/48 Full6/Partial32/Not10。
- Caveats：255 docs仅略高250；12/20 topics<12 underpowered；category any-match；top10 400 chars截断/prompt180 chars→只少报；DeepSeek同family judge；1 Partial row不一致；chunk-level/first-author family未做；不称 confirmatory/480 ready。

## 59. P2R-10 中途状态（2026-12-26）
- 390 pool/yes178；40 attempt valid34/invalid5/unusable1；validator pre-audit v1 DB路径错→修→mask修订（valid0→32→34；HQ13/14/23进、HQ28出）已披露；Hy4.1 prompts34/9batch，仅4/34返回，WorkBuddy Hy4.1额度超限至2026-12-27 12:57:04 → 无 clean/bank/gate，暂停；未检索。
- Worker15披露：partial doc 2503.11127/2601.23149需bank排他；relation率45.6%不可外推；doc/topic邻接非独立；duplicate only final24/overlap hardcode/boilerplate漏4 docs/generic表面；cap2 shared docs及HQ10/HQ21 near-dup LCS30；全部记录。

## 60. P2R-10 语义审计完成与 bank 冻结（2026-12-27）
- 定义/口径未变：clean 仍为 natural/one_question/both_required true、mechanical false、text1/2_only false、role=required_fact、leakage false；final = 固定 attempt 顺序前 24 clean；Partial docs 排除为冻结前硬断言。
- 新增审计机制（防错模型污染）：只读 `p2r10_semantic_reply_<数字>.md`；逐文件解析“已消耗|成本|模型”页脚并断言 Hy4.1 flash（含 hy4.1-flash-paid），拒绝 MiniMax/均衡；错模型回复改名 `*_INVALID*.md` 不参与 gate。该断言在已知错样本（含 `MiniMax-M4`、`均衡 (hy4)` 页脚）上验证会红（此前错模型文件确实被 glob 纳入并造成 clean 33→32 差异）。
- 结果：34/34 complete；clean 32/34（HQ23 leakage_compression、HQ29 mechanical）；bank 24；`check_p2r10_bank.py` 断言 Partial docs 交集空、old doc ID 交集空、quote exact dup 0、near-dup 仅 HQ10/HQ21 LCS30（同 doc）；bank 依赖/簇披露写入 `p2r10_bank_checks.json`。
- 仍非 confirmatory：n=24 描述性；bank 43 docs/13 topics、18/24 pairs 触 nearest-old cos≥.85；未检索/decomp；`confirmatory_supported=0`。

## 61. P2R-11 检索/统计定义与边界审计（2026-12-27）
- 定义遵循 v3/v3.1：all_required_units@k 以 unit 为原子（48 units 非独立 n；m=2 全 24，micro=macro）；A_u 用 DB body text + Python3.14 Unicode16 N()；0-based cid=id−1；1-based 负控 0/48；heading 不并入 A_u（否则 HQ09-B 多 chunk 903）。
- 合并异质性处理：A2_standard 为 P2R-7 冻结 per-depth 规则（top5 S1r3 后停、top10 10 槽、top50 r1..25，D_B50[:k] 单层 fill；top5≠top10[:5] 已知非 prefix）；A2_interleave_P50/A2_div 共用同一 P=r1..25 去重池（<50 时 D_B50[:50] fill），前缀一致；D_dup 用 D_B50 自身；合成 fixture 证明 diversity 路径非空操作；关闭 novelty 退化为 interleave 24/24。
- 预算披露：名义 raw 200=200，但 per-list 50 vs 100、query-side 2×、A2 fill 来自 D_B50 额外 100 raw（P_len 27–42 ⇒ fill50 24/24）；fill-free 子集单列。
- 统计：无 p/McNemar（mcnemar_p=null）；query bootstrap 标 unclustered_display；pigeonhole 用随机加权分母 ΣW_A W_B d/ΣW_A W_B（support union 43 docs；zero_weight=0；denom 5–56）、node single-weight、topic cluster 均 post-hoc；LODO doc 43/topic 13 范围与变号；discordant components；effective_clusters<10 → exploratory_only（P1 eff=4）。
- 角色：DeepSeek/Hy4.1 cross-family guardrail，非第三独立家族/非 human；`confirmatory_supported=0`。

## 62. P2R-12 定义/口径审计（2026-12-27）
- 唯一 primary `EN_RRF_B100 − ZH_RRF_B100` on `all_required_units@5;B=100`；固定同一 P2R-10 bank/gold（Python3.14 Unicode16 body text 48/48）、同一 MiniLM snapshot/256、同一 chunk 索引/heading+text、同一 BM25 列表（text_en）、同一 RRF k=60/预算 200；仅 dense query text 中文→已审计英文翻译。可解释边界限“该固定翻译文本下的 dense 表征对比”，非纯语言因果。
- 臂/池标签：RRF B100 `;B=100`、RRF B50 `;B=50`（独立 dense50+BM25 50，不用 B100 前缀）、dense B50 `;denseB=50`、BM25-only `;BM25B=100`；`unit_first_rank@top50` 与 `@top100` 分列；`doc_coverage@pool` 定义随池；m=2 micro=macro 且 48 units 非独立 n。
- 统计同 v3.1：无 p/McNemar（null）；query bootstrap unclustered_display；doc two-way 随机分母 ΣW_A W_B d/ΣW_A W_B（43 docs）与 zero_weight/denom 统计；node single-weight；topic cluster bootstrap（13）；LODO doc 43/topic 13（n_rem、sign_flip/hit_zero）；effective clusters<10 → exploratory_only；全部 shared/near-dup/nearest-old 分层与排除、逐 topic 敏感性报出；same-bank/researcher df 标签；`confirmatory_supported=0`。
- 预检负控：ZH_RRF 全 100 位重算匹配；BM25 中文 query vs 英文 query 24/24 不同；RRF k=61 14/24 改变；EN_dense≠ZH_dense 24/24；B100[:50]≠B50 24/24；受保护文件 sha 前后不变；报告扫描自测（注入坏词变红）通过。

## 63. P2R-13 定义/口径审计（2026-12-27）
- 固定候选池仅重排：primary `EN_RRF_rerank_B100 − EN_RRF_B100` on `all_required_units@5;B=100`（canonical metric id；臂名区分 rerank/base；原 prereg 标签 rerankB=100 运行后重标，无数据改动）；candidate_all@100/candidate recall/doc_coverage@100 为 permutation 不变量护栏，不作增益。
- 模型/截断：bge-reranker-base 本地、离线、CUDA、Sigmoid activation、max_seq_length 512、batch32、输入 (query_en, body text)、tie (-score,chunk_id)；实际 2400 pairs token min/med/p95/max 32/144/166/206、n_gt512=0、unique chunks 935 (>512 0)、合成 >512 负控 933；重复换序 max|Δ|=1.55e-6、top5 24/24 稳定；常数 tie 负控（逆序+错 key）通过。
- 统计：n=24/48 units/43 docs/13 topics/19 components/5 shared docs/10 queries/4 shared chunks/8 queries；无 p/null；query bootstrap unclustered_display；pigeonhole 随机分母/zero_weight；node/topic post-hoc；LODO doc 43/topic 13 范围与变号；discordant/effective clusters=6<10 → exploratory_only；全部 shared/near-dup/nearest-old 分层排除与逐 topic 敏感性报出；same-bank index=3、blind=false、researcher_df 未受控；`confirmatory_supported=0`。
- 偏离记录见 ledger §37 与 `p2r13_selfcheck.json`；受保护文件 hash 与 P2R-12 manifest 一致。

## 64. P2R-14 外部 bank 定义/口径审计（2026-12-27）
- 外部旧 bank：P2R-6B 24 HP queries/48 units/46 docs（2 shared docs、2 shared acceptable chunks 630/590、2 multi-acceptable HP13-A/HP31-B、near-dup HP03-B/HP12-A LCS51、HP08-A/HP32-A LCS24、22 query components；无 topic 映射）。Gold 用 Python3.14 definitions_v3.N + old DB body text 重算 48/48 集合；0-based；1-based 负控 0/48；P2R-10 doc-ID overlap 0；旧 DB 1524 chunks。
- Primary 固定 EN_RRF_B100 top100 池 only rerank（bge-reranker-base，英文 query+body text，max_len512，batch32，tie (-score,chunk_id)，Sigmoid）；candidate 恒等护栏。ZH_RRF 仅 P2R-7 D_B100 复现质控；BM25 描述负控；无 EN-ZH 语言推断；无 topic bootstrap；LODO doc 46 成组；effective clusters=doc components=9 <10 → exploratory_only。
- 统计/标签：无 p/null、query bootstrap unclustered_display、doc two-way 随机分母（46 docs）、node single-weight、LODO；全部 shared/near-dup/multi/HP03 敏感性；external_bank_exploratory_validation、blind=false、researcher_df、confirmatory_supported=0；两 bank 不 pool。
- 预检/自检：ZH_RRF top5/10/50 复现 24/24；EN≠ZH；token 2400 max196 n_gt512=0（unique 1037/0）；permutation/candidate 恒等；换序 max|Δ|1.5e-6；negative k61 17/24、BM25 zh 24/24；protected sha 一致；报告扫描负控通过。

## 65. P2R-15 融合定义/统计审计（2026-12-27）
- 定义：FUSE_RRF_B100 = RRF(k=60, tie=(-score,chunk_id), depth=100)(BASE_top100, RERANK_top100)；top5/10/50 同一列表前缀；候选集为原 top100 permutation；F1 primary FUSE−BASE all@5;B=100 两 bank 分别；F2 FUSE−RERANK all@5/all@10；F3 FUSE−BASE all@10 回退护栏（descriptive，非 NI/安全）；F4 描述。无模型/检索调用；两 bank 复用、blind=false、不 pool、无 p、confirmatory_supported=0。
- 自证/负控：hand-computed fixture [1,2,3,4]+[2,1,4,3]→[1,2,3,4]；1-based 分数 (1,1)=2/61；真实 RRF 平局组 P2R10 23 组/15q、P2R6B 21 组/14q 均为 chunk_id 升序；k=61 与 k=60 差异 13/18 query（仅描述）；self-fusion 恒等仅 sanity；常数 tie 逆序+错 key 负控；base 回归 P2R13/P2R14；protected hashes 与两 manifest 一致；报告实际扫描（禁词 0 命中，注入必红）；独立 selfcheck 重算一致。
- 统计：P2R10 support 43 docs/topic 13；P2R6B support 46 docs/无 topic（topic_cluster_unavailable）；query bootstrap 标 unclustered_display；doc pigeonhole 随机分母/zero_weight/denom；node；LODO doc 43/46（n_rem 分布 38×23+5×22、44×23+2×22）；effective clusters 5/9 <10 → exploratory_only；全部敏感性报出（P2R10 exclude touch080 n=0 `evaluable=false`）。
- 边界：post-hoc、两 bank 复用、无 p/CI 宽/单 k/单 reranker/单翻译；不得称修复成功/reranker有效/跨bank一致/泛化/确认；F2 只可写相对 RERANK 缓解/未回退或改善（探索性）。

## 66. P2R-16 held-out 查询检查点审计（2026-12-28）
- 查询层 held-out：HQ32,33,34,35,36,38,39,40 = clean32−bank24；16 units/16 docs；multi-acceptable HQ35-A/HQ40-A；与 P2R-10 bank 1 doc（2509.14297）且 1 chunk（632=HQ10-B acc2/HILL）重叠；5/8 topic 共享；7/8 author batch 5；18/18 chunks 曾入旧候选；同 corpus/author、非盲；不是独立验证。
- 固定流程 BASE EN_RRF_B100 / RERANK bge-reranker-base / FUSE RRF k60(BASE,RERANK)；gold 16/16（Python3.14 body text）、1-based 0/16；MiniLM 256；rerank token 800 pairs max196 n>512=0 unique532；permutation/candidate 恒等；重复 maxdiff 2e-6；ties 5 组 sorted；hand fixture；protected hash；报告实际扫描。
- 统计：n=8 exact counts only；无 p/McNemar/bootstrap/CI/LODO/topic 推断；F1/F2/F3 全报不择优；与 P2R-13/14/15 并列不 pool；`heldout_query_checkpoint_n8`、blind=false、confirmatory_supported=0。

## 67. P2R-17 answer-layer Stop 审计（2026-12-28）
- 定义检查：all_required_units@5 仅为 quote-anchor context coverage；这不是 answer correctness/语义充分的充要条件；本轮未能在 answer 层检验此点（Stop）。ORACLE2 2 chunks vs top5 5 chunks 长度不匹配仅上界参照；NO_CONTEXT 控先验；LLM judge（Hy4.1 单一、非 human）≠ answer accuracy/gold；Gold answer 为 DeepSeek 作者 LLM 答案、generator 同模型家族。
- Stop 触发：预注册要求 120 unique jid/10 batches 完整；实际 batch2 复制 batch1（J001–J012），J013–J024 缺失；按 prereg Stop、不补判、不分析部分结果。
- 附加协议缺陷（Worker28/29）：文本盲化被 NO_CONTEXT“无材料”破坏；judge 批次同题多臂/重复 pid/臂不均；生成 batch 内跨条目共享 doc/quote；prereg 字面 quote Stop 不可实现；提案/预注册臂数不一致；审计运行后返回；缺运行前 manifest/QA/自检。需 P2R-17B 新预注册修复后再检验 answer 层；`confirmatory_supported=0`。

## 68. P2R-17B Stop / P2R-17C answer-layer 审计（2026-12-28）
- P2R-17B：协议违规（manifest_pre/preflight 未先落盘即生成；prompt 指令含禁词；实际 passages 共享 doc/chunk；审计后到）→ Stop；生成 replies 隔离 pre_protocol_invalid；无分析。
- P2R-17C：运行前预检/ manifest_pre；实际 passage 冲突分批；prompt 指令头禁词 0、item keys 仅 pid/question/ref；答案暴露词扫描 0/24 per arm；judge 10×12 平衡设计（12 unique pid、每臂2–3、每 pid 遍历5臂、120对）、随机 jid seed 20261251、10/10 页脚 Hy4.1、120 unique jids；selfcheck 独立复算 counts/transitions/coverage 2×2；报告扫描通过。
- 定义检查：all_required_units@5 是 context coverage 非 answer correctness 必要/充分（本样本 cov1 仍有 score<2，cov0 仍有 score2；ORACLE2 cov1 仍 5/24 score<2）；ORACLE2 2 chunks vs top5 5 chunks 不等量；LLM judge 单一、非 human；gold_answer LLM 作者；仅描述性 exact counts，无 p/CI/bootstrap；`confirmatory_supported=0`。

## 69. P2R-18 Stop 审计（2026-12-28）
- ORACLE_DOCS（gold docs 全 chunks）用于检验 ORACLE2 5/24 score<2 是否来自 quote-only 上下文不足；预检/manifest/生成 24 answers/生成批次冲突检查通过；judge 设计 4×12 同批盲评 ORACLE2+ORACLE_DOCS 通过静态断言。
- 触发 Stop：judge batch2 WorkBuddy Hy4.1 超时/空回复（25 字符无 jids），pre-reg 规定任一 batch 缺失/parse fail → Stop 不补判；未分析 batch1/3/4。无结果/无结论；`confirmatory_supported=0`。

## 70. P2R-18B 审计与定义边界（2026-12-28）
- ORACLE_DOCS vs ORACLE2 同 run 8×6 盲评（reuse frozen answers；preflight+manifest_pre；8/8 batches valid；retries 0；48 jids/8 batches selfcheck 一致）。
- ORACLE2 新 16/5/3 vs ORACLE_DOCS 19/3/2；配对 +3 score2（6 improved/2 worse/same16）；旧 ORACLE2 19 vs 新16：exact 20/24、方向21/24（HQ13/18/19/24 变化）⇒ judge 重测不一致与 DOCS 差值同量级；仅描述性，不能称提升/因果/解决/长上下文更好；ORACLE_DOCS 2 vs 8–11 chunks 不等量；n=24、单 LLM judge、非 human；`confirmatory_supported=0`。


## 71. P2R-19 第二 judge 家族审计与定义边界（2026-12-28）
- 设计：同 48 P2R-18B items/同批同 jid/同 rubric 换 DeepSeek v4 flash API judge；8/8 replies parse 48 jids；protected hashes 一致；selfcheck 复算 agreement/matrix/marginals/DeepSeek summaries/paired；report scan 通过。
- 定义检查：rubric score 的「额外 gold 未支持细节」在两个 judge 家族判法不同（Hy4.1 多容忍为细节；DeepSeek 按 hallucinated_or_unsupported 判 0），故 judge-family agreement 不是 answer correctness 的独立证据；QWK 0.4079 低一致；DeepSeek 与 generator/bank author 同模型，存在家族/自偏好混淆；n=48 非独立；无 human anchor。
- 结论边界：仅描述性 exact counts/agreement；ORACLE_DOCS vs ORACLE2 方向在 judge 家族间翻转（Hy4.1 +3 vs DeepSeek −1）；不得称 answer accuracy/提升/因果/必要充分/确认；`confirmatory_supported=0`。


## 72. P2R-20 context-aware judge 审计与定义边界（2026-12-28）
- 定义缺陷（P2R-19 原 rubric）：`hallucinated_or_unsupported` 按“gold 与 question 不支持”判定，但 judge 输入未给生成 context ⇒ 将 context 支持的细节误归为 gold 外编造；该操作化把“gold 未提及”与“context 不支持/矛盾”混为一个集合。P2R-20 给出 context 后才可区分。
- 结果：C2（context+旧 rubric 字面）=C3（context+明确化 rubric）48/48 score 相同 ⇒ 在 context 已可见时 rubric 措辞明确化未再改变分数；D0→C2 18 升/0 降；D0→C1 重测 17/48 变动 ⇒ 单次 judge 抖动大；H0→H3 8 升/0 降。
- 度量边界：H3_vs_C3 exact 43/48 升但 QWK 0.2727 降（marginals 42/48 与 45/48 为 2，kappa 悖论）⇒ 必须同时报 exact/adjacent/margins/QWK；不得单称一致性改善。
- 统计：exact counts；无 p/CI/bootstrap；n=48=24题×2臂非独立；ORACLE2/DOCS 不等量；DeepSeek=generator 家族；LLM gold/LLM judge；`confirmatory_supported=0`。


## 73. P2R-21 context-aware 五臂重评审计与定义边界（2026-12-28/29）
- 定义：answer score=2 是 context-aware rubric 下与 LLM gold 核心等价且允许 context 支持细节的 LLM-judge 分数，不是 answer accuracy/fact correctness；`hallucinated_or_unsupported` 操作化为 relative to given context+gold（RAGAS 2309.15217 区分 faithfulness to retrieved context 与 answer relevance）；空 context 的 NO_CONTEXT 由空列表+句说明披露；gold–context 冲突不记 hallucination、score 以 gold 核心为准（HQ20 ORACLE2 H1=2/D1=0 显示 judge 对冲突解释仍分歧）。
- 结果：H1_vs_D1 exact 109/120（QWK .875）vs H0_vs_D0 91/120（.6357）；旧 ref-only D0 非 oracle 臂多 0（BASE 8/RERANK 5/FUSE 4），context 后 D2 0 消失、score2 上调 7/12/14→15/18/18；H1 相对 H0 15 升/4 降；NO_CONTEXT 在 H1/D1 为 0/3 score2。
- rubric 措辞：P2R-20 C2=C3 48/48 在此不复现为 120/120——D2_vs_D1 111/120（4 升/5 降，NO_CONTEXT 4 升/1 降；context 臂 0 升/4 降）⇒ “措辞完全无效”不成立；仅能说效应小且臂异质。
- coverage：H1/D1 下 ORACLE2 cov1 仍 3/24、4/24 score<2；BASE/RERANK/FUSE cov0 仍可 score2（H1 7/5/8；D1 8/6/8）⇒ all@5 非 score2 必要/充分（仅本样本；ORACLE2 无 cov0）。
- 统计边界：exact counts；无 p/CI/bootstrap；n=120=24pid×5臂非独立；context 长度/空/块数暴露臂；无重测（抖动参照 P2R-20 C1 17/48）；DeepSeek=generator、Hy4.1=clean gate、LLM gold、非 human；`confirmatory_supported=0`。


## 74. P2R-22 重测变异审计与定义边界（2026-12-29）
- 定义：同一 prompt/items 的 run 间变化只度量调用/通道观测变异，不是 accuracy/error；QWK 与 exact 并列（D1 114–119/QWK .945–.991；H1 106–108/QWK .855–.897）；marginals 并列，不平均/pool。
- 结果：Hy4.1×3 变 12–14/120，DeepSeek×3 变 1–6/120；跨 harness H1_vs_D1 102–112 与 H1 重测 106–108 同量级；D2_vs_D1 111–115 中 7/9 低于重测下界 114、2/9 重叠 → 三组 `mixed`（预写规则），不能称不可区分或超出。
- 臂级：BASE−NO_CONTEXT 9/9 run 正（+10~+13）；RERANK−BASE D1/D2 正、H1 出现 0；FUSE−RERANK D1/D2 出现 0；ORACLE−FUSE 正但 1–5；均同 judge 同 24 题描述性。
- 词法锚：gold ASCII token recall 在 score1>score2（三 judge），非单调 ⇒ 不能替代 judge score 或当效度；只是探索性负面结果。
- 统计：exact counts；无 p/CI/bootstrap；n=120=24pid×5臂非独立；无 human/第三家族；DeepSeek=generator、Hy4.1=clean gate、LLM gold；`confirmatory_supported=0`。


## 75. P2R-23C 操作检查点审计与定义边界（2026-12-29）
- 定义：score=2 是 context-aware rubric 下与 LLM gold 核心等价且允许 context 支持细节的 LLM-judge 分数，不是 accuracy；ORACLE2(first) 每 unit 首个 acceptable chunk，非上界；coverage all@5 为任一 acceptable chunk 的 quote-anchor 覆盖，非 score2 必要/充分（本 8 条：H1a cov1 仍 HQ36 三臂 score<2、ORACLE2 HQ38 score<2；cov0 仍 BASE/RERANK/FUSE 各 2/1/2 score2）。
- 结果：n=8 操作样本上臂序 NO<BASE<RERANK≈FUSE<ORACLE2 与 P2R-21 bank24 同向；RERANK=FUSE score2 全部 5 run 相同（无 FUSE 优势）；BASE→RERANK/FUSE 3 升/4 同/1 降；D1 三次 exact 92.5–95.0%、H1 两次 90.0%、H1 vs D1 85–90%；n=8 单条=12.5pp。
- 边界：同 author/corpus/重叠（1 doc/2 chunk、5/8 topic、7/8 同批、18/18 chunks 旧候选）；非盲；D1 同 generator/gold；Hy4.1 同 clean gate；LLM gold；无 human/第三家族；ORACLE2 不等量；生成方差未测；无 p/CI/bootstrap；`confirmatory_supported=0`；P2R-23/23B Stop 不翻案。


## 76. P2R-24 新 doc mini-bank 审计与定义边界（2026-12-29）
- 修正硬伤：旧 pairs16 用 body-chunks join 非真全文（重叠/断词），已改用 p2r9b_ext_docs 原始全文并锁 hash；quote 匹配用 N=NFKC→casefold→去空白，在 doc chunk body 中恰 1 chunk（20/20）；acceptable 以 v3 unit 原子；all@5/10、micro=2n、any、docrep、candidate_all 分母/定义按 definitions_v3。
- 结果：BASE 1/10、RERANK 3/10、FUSE 4/10 all@5；BASE→RERANK +2、BASE→FUSE +3、RERANK→FUSE +1，均无 worse；all@10 5/5/6；micro 45/60/60%；docrep 5/8/9。
- 边界：非随机 cos≥.875 配对（185 pool 中 16 对，32 docs 未入旧 bank/pairs40）；同 corpus；Hy4.1 作者；DeepSeek audit/译；无 human/回译；n=10；无 p/CI/bootstrap；不称验证/独立/复现/泛化/accuracy/因果；`confirmatory_supported=0`。


## 77. P2R-25 新 bank answer-layer 操作检查点审计与边界（2026-12-30）
- 定义：score=2 为 context-aware rubric 下与 Hy4.1 作者 gold 核心等价且允许 context 支持细节的 LLM-judge 分数；非 accuracy。crossed family：gold=Hy4.1、generator/D 判=DeepSeek、H 判=Hy4.1，三方不可分离；无 human/第三独立 judge。
- 结果：D1 三次臂 score2 几乎不变（0/1/1, 2,7,9,8）；H1 两次 1/2/5/7/8 与 0/2/6/7/7；D1 exact 49/47/48、H1 41/50、H1 vs D1 42–45/50。FUSE≥ORACLE2 在 D1a（9 vs 8，FUSE→ORACLE 1/7/2 mean 0）与旧 bank 不同向，仅描述。
- coverage：ORACLE2 cov1 8/10（C010,C011<2）；cov0 score2 BASE 1/RERANK 4/FUSE 5（D1a）与 1/2/3（H1a）⇒ all@5 非必要/充分（本 10 条）；同 top5 集合 C003/C009/C013 标注。
- 归档事故：P2R-25 runner 覆盖 P2R-23C 4 个 run-log 文件（已改名 p2r25_*；P2R-23C 数据/report 未动；原 log 字节不可恢复、旧 manifest 对应 sha 不匹配；incident 记录）；P2R-25 生成最终化脚本 bug 由 reply 重建并校验。
- 统计：exact counts；无 p/CI/bootstrap；n=50=10pid×5臂非独立；单条 10pp；生成方差未测；ORACLE2 不等量；`confirmatory_supported=0`。


## 78. P2R-26 聚合重分析审计与边界（2026-12-30）
- 定义：聚合只改变三次重复的逐项汇总方式，不是真值/准确率；median=排序中项，majority=≥2 相同，全异 {0,1,2} 时两者不同（median=1、majority=NA；本四集仅 1 项）；全异不自动回退/补 0；NA 项在配对差中排除并报 n（DS2 ORACLE 两对 n=23）。
- 结果：median/majority 在 3-run 集 score2 计数相同；相对 run1 的改变项数 D1 1–5、H1 6–7；median 与 run1 exact 94.17–98.0%；H1 run 间仍低（DS2 106–108/120、DS6 41/50）；post-hoc、无新调用。
- 统计边界：item=pid×arm 非独立；无 p/CI/bootstrap；n=120/40/50；不跨数据集合并；2-run 不聚合；语义上不称更优/稳定/可靠/确认/泛化；`confirmatory_supported=0`。


## 79. P2R-27 扩样审计与定义边界（2026-12-30）
- 池核对：255−70−32=153；20 对 40 docs 零重叠、零旧/pairs40/P2R-24 重叠；cos .854–.874；与 P2R-24 非复现/非同质，仅并列。
- 损耗 20→usable 16→det 12→audit PASS 12→eligible 12（multi 4 units；quote 单 chunk 20/24）；检索栈冻结，maxdiff 9.24e-7；v3 定义 all@5/10、micro 2n、any、docrep、cand_all。
- 结果：BASE 3/RERANK 4/FUSE 3 all@5；BASE→RERANK +1（C004）、BASE→FUSE 0、RERANK→FUSE −1（C004）；all@10 7/8/7；micro 均 58.33%；docrep 9/11/11；与 P2R-24 数值方向不同（P2R-24 FUSE 4>RERANK 3>BASE 1），仅描述。
- 边界：DeepSeek 作者=审计=翻译同族；无 human/第三家族；翻译无回译；cos 低/异质；n=12；无 p/CI/bootstrap；不称验证/独立/复现/泛化/accuracy/因果；`confirmatory_supported=0`。


## 80. P2R-28 新语料审计与定义边界（2026-12-30）
- 语料：200 原始（5 类×40，2026-12-24…28 提交）→去重 33、旧池（949 ids/951 titles/949 fps）匹配 0→167→冻盐截 150 docs→760 chunks 新 DB；旧 DB 哈希未变；与旧池 id/title/fp 零交；新语料单快照/固定类目/非随机。
- 损耗/结果：20 对→usable 13→det 13→audit PASS 13→eligible 13（multi 4 units）；all@5 BASE 3/RERANK 2/FUSE 3；all@10 11/6/10；micro 53.85/50/53.85%；docrep 11/13/13；cand_all 13/13/13（B/N=100/760）；配对 BASE→RERANK +1/2；BASE→FUSE 2/2；RERANK→FUSE 1/0。
- 边界：RERANK all@10 低于 BASE/FUSE 仅描述（新 DB/新语料/翻译/同族等混淆不可归因）；DeepSeek 作者=审计=翻译同族；无 human/第三家族；n=13；无 p/CI/bootstrap；与旧 bank 不同库不同 n 仅并列不 pool/比差值；不称独立/外部验证/复现/泛化/accuracy/因果；`confirmatory_supported=0`。


## 81. P2R-29 reranker 输入格式审计与定义边界（2026-12-30）
- 定义不一致（已核 eval_p2r16_heldout.py:82）：dense/BM25 文档输入含 heading，reranker 输入仅 body；bge-reranker README 说 question+document。该不一致是既往检索栈（P2R-16/24/27/28）的固定实现；同一轮内 RERANK/FUSE 臂均用 body-only，故轮内臂间对照不受此单因素影响，但 reranker 输入与 dense/BM25 输入语义不一致。
- 结果：注入 heading 后 RERANK_H all@5：P2R24 3→3、P2R27 4→8、P2R28 2→4；all@10 5→7、8→10、6→9；title-only top5/10 下降；P2R28 all@10 仍 9<BASE 11；FUSE_H 未在 all@5 覆盖 FUSE。三 bank n=10/12/13，post-hoc，无 p/CI/bootstrap。
- 边界：不称修复/提升/因果/泛化/验证/accuracy；不把 P2R-28 下滑归因单一因素；不并池；`confirmatory_supported=0`。


## 82. P2R-30 扩展审计与定义边界（2026-12-30）
- 扩展两 bank 后 RERANK_H vs RERANK：all@5 P2R13 11→11（3升3降）、P2R16 5→6；all@10 18→21、7→7；五 bank all@5 差 0,+1,0,+4,+2；all@10 +3,0,+2,+2,+3。正控 maxdiff_frozen=0.0、RRF 重建 8/8、token>512=0。
- 定义边界：冻结 acceptable 原样使用（不用 heading-included 版）；P2R13 FUSE 重建（非冻结）；两 bank 同旧 DB 共享 chunk 632；候选对非独立；不并池；post-hoc；不称验证/泛化/accuracy/因果/修复；`confirmatory_supported=0`。


## 83. P2R-31 新快照检验审计与定义边界（2026-12-30）
- 预注册先行；抓取 10 页每页40、同类页间无重复；400→49 dup→29 old_id→322→截150；旧池零 title/fp 匹配；新 DB 744 chunks；eligible 9。
- 结果：primary all@10 RERANK_H vs RERANK 9→9（0/9/0）；secondary all@5 5→6（2升1降）；BASE 5/7、FUSE 5/8；六 bank all@10 差 +3,0,+2,+2,+3,0。
- 含义边界：新快照上未观察到前五 bank 的 all@10 方向；n=9、单快照、同族作者/审计/译、非随机；不称确认/验证/复现/泛化/accuracy/因果/修复；`confirmatory_supported=0`。


## 84. P2R-32 定义审计与边界（2026-12-30）
- 仅 3/6 检索 bank 可映射答案层（21↔13、23C↔16、25↔24；42 pid 非独立；27/28/31 无 judge）；NO_CONTEXT N/A，ORACLE2 构造 cov=1 单列。
- 三条定义蕴含在 228 行冻结 BASE/RERANK/FUSE 无反例（80/80/27 支持）；all@5 vs H1 score2：cov1<2 3/94（HQ36 三臂）、cov0 score2 31/79（P2R-21/23C/25）→ neither sufficient nor necessary；ORACLE2 cov1 36/42 score2、6/42<2。
- docrep 被 title-only chunk 单独满足：BASE 2/76、RERANK 5/76、FUSE 3/76；剔除 title-only 后 docrep 下降；title-only 非 acceptable。
- 方向：六 bank RERANK−BASE 4/1/1、FUSE−BASE 3/3/0、FUSE−RERANK 2/1/3；顺序 post-hoc、非独立、重叠、小 n；不称稳健/一致/确认/验证/复现/泛化/accuracy/因果；`confirmatory_supported=0`。


## 85. P2R-33 第三家族探针审计与定义边界（2026-12-30）
- 模型：Qwen2.5-3B-Instruct 本地 fp16（6.17GB 加载成功、非量化、贪心、单数字 prompt）；210/210 可解析；token max 1016 <32768；无重测。
- 结果：Qwen vs D1/H1 exact 50–60%、QWK 0.41–0.54；D1 vs H1 exact 88–91%、QWK .875–.904；Qwen 边际高度压缩至 score1（P2R21 16/84/20）；Qwen ORACLE2 score2 P2R21 3/24 与 D1/H1 21/24、20/24 不同向。
- 定义边界：单数字粗分与 8 字段强 judge（含子字段/理由）格式不同；3B 规模弱；非 human；单次；与 P2R-32 同 42 pid/210 项不 pool；不称替代 human/共识/一致/验证/确认/复现/泛化/accuracy/因果；`confirmatory_supported=0`。


## 86. P2R-34 审计与定义边界（2026-12-30）
- 预注册先行；五 bank（n=67）都有 full-100 raw；正控全通过（BASE ID 全等、RERANK 排序全等+分数 maxdiff 0.0、FUSE 全等/top5-10、乱序 ≤2.68e-6、token≤255）；金标 acceptable∩title=0。
- 结果：body-only 索引（剔 title-only，BM25 IDF 重算）后 BASE all@5 4升/1平/0降、RERANK 3/2/0、FUSE 2/2/1（P2R24C004 降）；all@10 BASE 3/2/0、RERANK 0/5/0、FUSE 1/4/0；nf title_top5=0。
- 订正：P2R-32 RERANK title-only-only docrep 3/76→5/76。
- 边界：post-hoc、五 bank 旧4同库+新1库、n=8–24、无 p/CI/bootstrap；不称修复/提升/验证/确认/泛化/accuracy/因果/稳健；`confirmatory_supported=0`。


## 87. P2R-35 Stop 审计与边界（2026-12-30）
- 抓取 10 页 200OK、每页 40、同类页间无重复；去重 333→截150；DB 767；20 对 cos .840–.896；作者 5/5 首过；gate usable 3/20（17 unusable），<8 预注册 Stop；未 audit/翻译/检索，无 two-index 结果。
- 诊断：bge-small-zh-v1.5 余弦配对在深层页精确率低（17/20 对无真实关系），是配对构建缺陷的证据；不得据此对 P2R-34 方向下结论；`confirmatory_supported=0`。


## 88. P2R-36 Stop 审计与边界（2026-12-30）
- 抓取 fresh pages 200/240、去重 337→150、DB 765；40 对关系预筛（9 yes；controls 正/负符合）→9 作者→gate 8→audit 8 PASS→eligible 8→译 8/8。
- Stop：检索前 MiniLM token max 262（2/765 chunks 超 256）；预注册不变量失败，停止，无检索结果；不静默截断。
- 诊断：切块 500 字符与 MiniLM 256 token 的换算不是恒成立（前两新库 760/744 未越界，本库 765 有 2 条越界）；需在语料构建阶段加 token gate 或明确截断规则；`confirmatory_supported=0`。


## 89. P2R-37 审计与定义边界（2026-12-30）
- P2R-31 n=9：full 三臂 top5/10 逐条等于冻结 rows（有限正控；非等价/复现）；token 230/237；乱序 1.61e-6；title@5/10 nf=0；gold acceptable∩title=0（18 units）。
- 结果：BASE 5→6、RERANK 5→4（C005 降）、FUSE 5→6 all@5；all@10 全平；六 bank 并列 BASE 5/1/0、RERANK 3/2/1、FUSE 3/2/1。
- 边界：post-hoc；preflight/manifest 后补录（源未变）；六 bank 不独立不 pool；无 p/CI/bootstrap；不称修复/提升/验证/确认/泛化/复现/等价；`confirmatory_supported=0`。


## 90. P2R-38 收束审计边界（2026-12-30）
- 96 claims vs 结果 summary 字段 0 mismatch；仅内部自洽（非行级全重算/非报告正文核对/非效果阴性）；审计指出漏 P2R24 已补、需冻结快照/逐行真值表/独立签核/ mismatch 分级。
- 定义边界：all@5/score2 双向反例；docrep title-only 污染；body-only 六 bank 混合（BASE 5/1/0、RERANK 3/2/1、FUSE 3/2/1）；不得称修复/提升/验证/确认/泛化/复现/等价/负结果；`confirmatory_supported=0`。
