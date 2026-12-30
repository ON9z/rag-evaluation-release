# 新增独立查询集（new22）结果

日期：2026-12-23。语料仍是 55 篇 / `rag_500_bge.db`，查询换成 22 条新写的问题（不同事实，不是原 28 条的改写）。配置：500 字 chunk + BGE-small-zh-v1.5 + BM25 top50 + RRF(k=60) top50 + rerank top50。

| 方法/配置 | doc_hit@5 | keyword_in_top5@5 | chunk_hit@5 | MRR@10 | CPU rerank |
|---|---:|---:|---:|---:|---:|
| dense | 86.36 | 40.91 | — | 0.693 | — |
| BM25 | 90.91 | 81.82 | — | 0.787 | — |
| hybrid RRF | 95.45 | 68.18 | — | 0.712 | — |
| hybrid + mmarco | 100.0 | 95.45 | 86.36 | 0.725 | ~1.38 s |
| hybrid + BGE-reranker-base | 95.45 | 95.45 | **95.45** | **0.817** | ~4.51 s |

注：
- `keyword_in_top5@5` 是关键词包含代理，不是标准 evidence recall/accuracy；`doc_hit@5` 是对完整 top-50 chunk 列表按 doc_id 首次出现去重后的文档排名命中（不是 top-10 chunks，也不是标准 recall）；`chunk_hit@5` 为旧 gold_doc+keyword chunk hit，v2 已改以 `evidence_span_hit@5` 为主。口径见 `definitions_spec.md`。
- 22 条也是手写，不是盲测；只能当额外 pilot。
- mmarco 的 ev miss 是 n12；BGE 的 ev miss 是 n20；两者在 doc_hit 上各有得失（BGE doc_hit@5 反而 95.45 vs 100）。

## 读法

- 新 query 上 dense 仍弱（40.91 keyword_in_top5），hybrid+rerank 明显好（95.45）。
- BGE reranker 的 chunk_hit 更高（95.45 vs 86.36），但 doc_hit@5 略低（95.45 vs 100），latency 约 3.3×；仍不能下“BGE 更好”的结论。
- 下一步仍应扩到 100–300 条真正盲测 + 300–500 篇文档，并加 LLM generator/answer accuracy；不要在这 22 条上继续调参。
