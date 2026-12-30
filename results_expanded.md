# 扩样结果：77 篇文档（+22 新文档）与 22 条新查询

日期：2026-12-23。**注：本节为旧 DB（MIN_CHARS=80）结果，22 条新查询中 x21 的 acceptable chunk 被短节过滤丢弃；v2 重建结果见 `p0_chunk_fix_report.md` / `annotation_eval.md`。** 配置仍是 500 字 chunk + BGE-small-zh-v1.5 + BM25 top50 + RRF(k=60) top50 + mmarco rerank top50；这是扩样 pilot，不是确认性实验。

## 语料变化
- 原 55 篇 → **77 篇**（增加 22 篇新文档，来自 `finagent/docs`）；
- 原 5775 chunks → **7251 chunks**；
- 新文档清单见 `extra_docs.txt`；新查询见 `queries_expanded22.jsonl`（22 条，来自新文档的事实）。

## A. 旧 28 条查询在 77 篇语料上

| 方法 | doc_hit@5 | keyword_in_top5@5 | chunk_hit@5 | MRR@10 |
|---|---:|---:|---:|---:|
| dense | 67.86 | 67.86 | 53.57 | 0.594 |
| BM25 | 85.71 | 75.0 | 71.43 | 0.683 |
| hybrid RRF | 89.29 | 71.43 | 60.71 | 0.676 |
| hybrid+rerank | 92.86 | 89.29 | 82.14 | 0.801 |

对比旧 55 篇同 28 条（hybrid+rerank）：doc_hit@5 96.43→92.86、keyword_in_top5 89.29→89.29、chunk_hit 85.71→82.14、MRR 0.820→0.801。增加 22 篇 distractors 后略降，但同量级；这是本轮扩样最直接的 sanity check。

## B. 22 条新文档查询（22 条全新事实）

| 方法 | doc_hit@5 | keyword_in_top5@5 | chunk_hit@5 | MRR@10 |
|---|---:|---:|---:|---:|
| dense | 90.91 | 54.55 | 50.0 | 0.724 |
| BM25 | 95.45 | 68.18 | 63.64 | 0.736 |
| hybrid RRF | 90.91 | 72.73 | 68.18 | 0.810 |
| hybrid+rerank | 95.45 | 86.36 | 77.27 | 0.749 |

## 读法（严格限制）

- 22 条新查询不是盲测；它们由同一作者从新文档写成，仍可能带词面提示；单 gold doc/keyword 的标签限制仍在（`definitions_spec.md`）。
- `keyword_in_top5` 是关键词包含代理，不是 answer accuracy；`doc_hit` 是实现口径：对完整 top-50 chunk 列表按 doc_id 首次出现去重后的文档排名命中（不是 top-10 chunk，也不是标准 recall；见 `definitions_spec.md`）。
- 本轮没有做 LLM generator、answer accuracy、citation/faithfulness；也没有把 77 篇视作完整语料（全量 docs 远大于此）。
- 扩样后旧 28 条略降，说明增加 distractors 有影响；不能把 55 篇上的数字当稳定值。
- 新 22 条上 hybrid+rerank 的 keyword_in_top5 更高（86.36），但 doc_hit@1 等并非处处最高；仍只是 pilot。
- 下一步：继续扩到 100–300 条独立查询、300–500 篇文档，并加 LLM generator / 答案评测；不要在这 22 条上调参。
