# 受控 synthetic suite v2：把 single/paraphrase/negative 层补齐（24/24/19，加 AND 39）

日期：2026-12-24。依据 `advisor_reply_rag_expand_next.md` 的 B 路线（控 query 扩到约 96：24 low-lexical + 40 AND + 24 negatives）与用户“继续下一步”。全部 advisor LLM synthetic、`human_certified=false`，非人类盲测。

## 1. 本轮过程

- **一次思考**：现有 paraphrase12/negative9 样本仍小；single12 已饱和；AND 已到 39。缺口是再补一批 single + paraphrase + paired negative，形成可分层报告的一套受控集。
- **查资料**：检索 paraphrase retrieval instability（Uncertain NLP 2026）：paraphrase 改变 32–50% top-20 retrieval set，且 lexical change 只部分解释；记录 `research_notes.md`。故 paraphrase 只能作词面压力层，不能当独立分布。
- **二次思考**：从 77 篇里选 12 个**尚未用过的 fresh chunk**（来自 12 个不同文档，且不属于原始 single12 文档；注：这些文档大多在 multi 集用过，仍是复用文档的不同 chunk，非新文档），由顾问在一次回答中同时生成 `query / answer / quote / paraphrase_query / negative_query / altered_detail`，以节省往返并强制同源。
- **问顾问**：`advisor_prompt_rag_single2_expand.md` / `advisor_reply_rag_single2_expand.md`；顾问给出风险审阅 + 12 组 JSON。
- **三次思考**：`parse_single2_expand.py` 校验：
  - 12/12 quote exact；quote 长度 51–95；acceptable chunks 11 条=1、1 条=2；
  - query/paraphrase 与源最大公共连续子串分别 2–8 / 1–10；
  - paired negative 中 **10/12 有效**（`altered_detail` 在 77 篇 chunk+源文档全量 lexical absent）；**2 条剔除**：T04 `判成失败`（出现 2 次）、T10 `0.500`（出现 4 次）。
- 合并旧批得：**single24 / paraphrase24 / designed-negative19**（`queries_*_annotated.jsonl` 已保存）；再加 multi39（39 条）形成约 106 条受控 synthetic 集（注：single 与 paraphrase 共享事实；negative 与 single 配对；不是 106 个独立样本）。

## 2. 结果（77 篇 v2，mmarco pipeline）

### Single24（12 旧 +12 新；单证据 hit@5）

| method | n | hit@5 | hit@50 | top5 unique_docs | gold_slots |
|---|---:|---:|---:|---:|---:|
| dense | 24 | 54.17% | 79.17% | 2.83 | 0.67 |
| BM25 | 24 | 91.67% | 100.0% | 3.04 | 1.08 |
| hybrid_rrf | 24 | 87.50% | 100.0% | 2.71 | 1.00 |
| hybrid_rerank(mmarco) | 24 | 100.0% | 100.0% | 2.83 | 1.12 |

### Paraphrase24 vs Single24（paired；同 quote/answer）

| method | para@5 | single@5 | diff pp | 95% CI | para_only/single_only | McNemar p |
|---|---:|---:|---:|---|---|---:|
| dense | 33.33% | 54.17% | −20.83 | [−37.50,−4.17] | 0/5 | .0625 |
| BM25 | 70.83% | 91.67% | −20.83 | [−41.67,+0.00] | 1/6 | .125 |
| hybrid_rrf | 70.83% | 87.50% | −16.67 | [−37.50,+4.17] | 1/5 | .2188 |
| hybrid_rerank(mmarco) | 79.17% | 100.0% | −20.83 | [−37.50,−8.33] | 0/5 | .0625 |

- 改写后 rerank 点估计最高 79.17%，dense 最低 33.33%；所有方法下降 16.7–20.8pp；dense/rerank 的 bootstrap CI 不含 0 但 exact McNemar p=.0625，样本 n=24，只能记为词面压力层的探索性下降，不宣称显著/真实分布。
- hit@50 也下降：dense 79.17→54.17、BM25 100→87.5、RRF 100→83.33、rerank 100→83.33。

### Designed-negative19（9 旧 +10 新有效；2 条新污染剔除）

| method | n | orig_doc_in_top5 | altered_detail_in_top5 | top5 unique_docs |
|---|---:|---:|---:|---:|
| dense | 19 | 47.37% | 0.00% | 3.05 |
| BM25 | 19 | 84.21% | 0.00% | 3.05 |
| hybrid_rrf | 19 | 68.42% | 0.00% | 3.42 |
| hybrid_rerank(mmarco) | 19 | 84.21% | 0.00% | 2.89 |

- `altered_detail_in_top5=0%` 是 lexicon-absent 构造的直接结果，仅污染诊断；无 generator，abstention/拒答正确率仍 unavailable。负例不进 hit@5 分母。

## 3. 定义与限制

- 单证据/paraphrase/negative/AND 是不同层，**不能 pool 成总分或合并 n**；single24 与 paraphrase24 共享事实；negative 与 single 配对；AND 39 含 21 旧+18 复用文档 chunk。
- 所有 query 仍为 advisor LLM synthetic；`human_certified=false`；无人类 κ/独立盲测。
- paraphrase 下降与文献一致（改写会显著改变 top-k 集合），也说明原 single 的 100% 不能当语义检索能力；但这不是真实用户分布。
- 没有 generator/answer judge：answer correctness / citation / faithfulness / abstention 仍未评测。
- 受控集到此约 106 条（single24 + paraphrase24 + neg19 + AND39），已接近顾问 B 路线目标；**停止继续扩同分布 synthetic query**；下一步优先级是 answer rubric/gold + generator/judge 校准（需独立 judge/人工）或只做诊断分析，不再靠堆 synthetic 刷新指标。

## 4. 产物

- `advisor_prompt_rag_single2_expand.md` / `advisor_reply_rag_single2_expand.md` / `advisor_single2_sources.json`
- `queries_single2*.jsonl` / `queries_para2*.jsonl` / `queries_neg2.jsonl` / `single2_validation.json`
- `queries_single24*.jsonl` / `queries_para24*.jsonl` / `queries_neg19.jsonl`
- `results_single24_mmarco.json` / `results_para24_mmarco.json` / `results_neg19_mmarco.json`
- `single24_para24_neg19_results.md/json`
- `sample_for_advisor_single2.py` / `parse_single2_expand.py` / `eval_single24_para_neg.py`
