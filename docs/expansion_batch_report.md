# E0 + 受控扩样第一批（paraphrase12 + designed-negative9）

日期：2026-12-24。依据用户“继续下一步（随时可以扩）”与 `advisor_reply_rag_expand_next.md` 的排序：**E0 证据单元/负例协议 > B 受控 synthetic 扩 query > A 扩 corpus > D reranker > C generator**。本轮先执行 E0（并订正上一轮 top50 误读），再做 B 的第一批：12 条 low-lexical paraphrase + 12 条 paired designed negatives（其中 9 条通过 corpus 全量 lexical-absence 校验，3 条剔除）。全部标 `synthetic_llm`、`human_certified=false`，非人类盲测/非人类 κ。

## 1. 查资料（已记 `research_notes.md`）

- *Beyond Benchmark Scores: How Synthetic and Authentic Query Distributions Diverge in RAG Evaluation* (arXiv 2609.14579)：扩 synthetic 数量不能修复与真实 query 的分布错配。
- *Bridging the Gap between Subsampled and Full-Corpus Evaluation* (2026)：子语料/curated distractors 会改变排序，未观测非相关文档影响需建模；55/77/更大 corpus 用原始指标横比不成立。
- *Recall Is Not Completeness* (NLLP 2026)：recall 高 ≠ 所有必需证据被覆盖；必须分开 any/recall/all-complete。
- 结论：本轮不先扩 corpus；先把证据单元/负例/分母协议固定，并做受控 query 扩样。

## 2. E0：evidence_units.jsonl 与口径订正

- `evidence_units.jsonl`：28 units（advisor12_single 12 units + multi8_AND 16 units）；字段 `query_id, stratum, unit_id, doc_id, char_start, char_end, quote, required, logic, author, human_certified, match_mode`。
  - 27/28 exact char span，1/28 whitespace_stripped（A05 S05）；`author=synthetic_llm`、`human_certified=false`；`required=true` 只是模板声明，未做 answer rubric remove-one 人工认证。
  - 覆盖规则冻结：unit 被 top-k 覆盖 ⇔ top-k 某 chunk text 包含完整 quote（去空白后）；不跨 chunk 拼合（跨 chunk 切割记假阴性）。
- **订正上一轮错误**：`results_multi8_mmarco.json` 在加入 top50 字段后已重算；先前“top50 覆盖与 top5 相同”的读数是旧文件/时机错位造成，已替换：
  - `all_required_units@5`（=旧 all_evidence_completeness@5）：dense 0 / BM25 50 / RRF 0 / rerank 0%；
  - `all_required_units@50`：dense 0 / BM25 62.5 / RRF 62.5 / rerank 62.5%；
  - `required_unit_recall@5`：12.5 / 68.75 / 37.5 / 31.25%；`required_unit_recall@50`：25 / 81.25 / 81.25 / 81.25%。
  - ⇒ 对 hybrid/rerank，失败主要在 **top-5 排序/截断保留**（候选池已有双侧证据，但 top5 未同时保留）；对 dense 才是候选召回弱（top50 recall 25%）。n=8，仍不能定优。
  - 统计口径：`candidate_any_unit@50` / `candidate_all_units@50` / `doc_coverage@50` 均已单列（`evidence_units_eval.md`）；不得把 top50 与 top5 混同名。

## 3. Paraphrase12（同 quote/answer，改写问法）

- 顾问改写 12 条单证据问题，保持原 quote/answer 不变、避免连续 ≥5 字符照抄（实体/数字保留）；12/12 可解析。
- 查询-源最大连续公共子串：改写后 2–9（中位 3），原问 3–11（中位 6）；说明词面压力有降低，但不是“完全无重叠改写”。
- 77 篇 v2、mmarco pipeline 的 `gold_doc_quote_chunk_hit@5`：

| method | orig12 | paraphrase12 | para−orig (95% CI) | para_only/orig_only | McNemar p |
|---|---:|---:|---|---|---:|
| dense | 75.00% | 41.67% | −33.33 [−58.33,−8.33] | 0/4 | .125 |
| BM25 | 100.0% | 58.33% | −41.67 [−66.67,−16.67] | 0/5 | .0625 |
| hybrid_rrf | 91.67% | 66.67% | −25.00 [−50.00,+0.00] | 0/3 | .25 |
| hybrid_rerank(mmarco) | 100.0% | 75.00% | −25.00 [−50.00,+0.00] | 0/3 | .25 |

- 同表法间比较（paraphrase12）：rerank vs BM25 +16.67pp（CI [0,+41.67]，p=.5）；rerank vs RRF +8.33pp（CI [0,+25.0]，p=1.0）；RRF vs dense +25pp（CI [0,+50.0]，p=.25）；BM25 vs dense +16.67pp（p=.625）。**n=12、CI 宽，全部不显著，不能写谁显著更优。**
- 读数：原 single12 的 100% 天花板明显受词面重合抬高；改写后全线下降，且所有变化都是丢失（无一条新增命中）；rerank 点估计最高但仍只 75%（9/12）。这支持“词面锚点代理会高估实际检索能力”，不据此说真实用户性能。

## 4. Designed negatives（paired, corpus-absent slot）

- 构造：以 12 条 single 为 twin，只改一个必需事实槽位（`altered_detail`）；要求 `altered_detail` 在 **77 篇全量 chunk + 全量源文档** lexical 均不出现（程序 `strip` 归一后全量查）。
- 校验结果：12 条中 **9 条有效**（`altered_detail` 0 命中）；**3 条剔除**——A03 `第七轮`（8 chunks/1 doc 出现）、A09 `v9`（25 chunks/8 docs）、A12 `D7`（3 chunks/2 docs）。这不是“负例失败”，是负例污染，未进入分母。
- 9 条有效负例的检索诊断（77 篇 v2，mmarco）：

| method | n | orig_doc_in_top5 | orig_doc_top1 | altered_detail_in_top5 | top5_unique_docs |
|---|---:|---:|---:|---:|---:|
| dense | 9 | 44.44% | 33.33% | 0.00% | 3.00 |
| BM25 | 9 | 66.67% | 33.33% | 0.00% | 2.78 |
| hybrid_rrf | 9 | 44.44% | 44.44% | 0.00% | 3.00 |
| hybrid_rerank(mmarco) | 9 | 66.67% | 55.56% | 0.00% | 3.11 |

- `altered_detail_in_top5 = 0%` 是全库 lexical-absent 构造的直接后果，只作污染诊断，不是模型“会拒答”；`orig_doc_in_top5` 只说明检索仍找到 twin 文档，不代表回答错误。**没有 generator，abstention/拒答正确率仍 unavailable**；负例未进 hit@5 分母。

## 5. 定义审查 & 禁止说法

- 本轮新增 canonical：`required_unit_recall@k`、`all_required_units@k`、`candidate_any_unit@50`、`candidate_all_units@50`、`doc_coverage@50`、`negative_lexical_hit@5`、`negative_origin_doc_hit@5`（`metric_registry.md`）。
- 负例命名固定为 `designed_corpus_absent_negative`（相对固定 corpus snapshot），不能叫绝对不可答；其语义 absent 仅由 LLM 模板/复核，`human_certified=false`。
- 不能把 paraphrase12 叫独立人类分布查询；不能把 negative9 的 0% altered hit 说成“拒答成功”；不能因 rerank 75 vs BM25 58.33 就说显著更优（n=12、p=.5）；不能把 top-50 候选覆盖写成 top-5 覆盖。
- 下一步若扩 corpus，按顾问需 paired 77 vs 154、distractor-only、固定 query/qrels 且只报 paired Δ；且先确认本批受控 query 的主层（AND）有足够 discordant pairs；当前 AND 仍只有 8 条，需继续扩到 40 条 AND（或至少先扩 AND 层）再说 corpus。

## 6. 产物

- `evidence_units.jsonl` / `evidence_unit_protocol.md` / `evidence_units_eval.md/json`
- `advisor_prompt_rag_paraphrase_negative.md` / `advisor_reply_rag_paraphrase_negative.md`
- `queries_paraphrase12.jsonl` / `queries_negative12.jsonl` / `paraphrase_negative_validation.json`
- `results_para12_mmarco.json` / `results_neg9_mmarco.json`
- `paraphrase_negative_results.md/json`
- `parse_paraphrase_negative.py` / `eval_paraphrase_negative.py`
- 订正后的 `multi_synth_report.md` / `multi_synth_results.md` / `evidence_units_eval.md`
