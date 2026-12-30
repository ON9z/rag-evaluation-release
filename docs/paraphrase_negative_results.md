# Paraphrase12 / Designed-negative9 结果（synthetic LLM, human_certified=false）

## Paraphrase12（与原 single12 同 quote；77 篇 v2 mmarco）

| method | n | quote_chunk_hit@5 | doc_first_occ_hit@5 | unique_docs | gold_slots |
|---|---:|---:|---:|---:|---:|
| dense | 12 | 41.67% | 58.33% | 2.5 | 0.5 |
| bm25 | 12 | 58.33% | 75.0% | 2.75 | 0.67 |
| hybrid_rrf | 12 | 66.67% | 83.33% | 2.92 | 0.75 |
| hybrid_rerank | 12 | 75.0% | 83.33% | 2.58 | 0.83 |

### Para − Original（paired, quote_chunk_hit@5）

| method | para% | orig% | diff pp | 95% CI | para_only/orig_only | McNemar p |
|---|---:|---:|---:|---|---|---:|
| dense | 41.67% | 75.0% | -33.33 | [-58.33,-8.33] | 0/4 | 0.125 |
| bm25 | 58.33% | 100.0% | -41.67 | [-66.67,-16.67] | 0/5 | 0.0625 |
| hybrid_rrf | 66.67% | 91.67% | -25.0 | [-50.0,+0.0] | 0/3 | 0.25 |
| hybrid_rerank | 75.0% | 100.0% | -25.0 | [-50.0,+0.0] | 0/3 | 0.25 |

## Designed negatives（9 条有效；3 条因 altered_detail 在语料出现被剔除）

| method | n | orig_doc_in_top5 | orig_doc_top1 | altered_detail_in_top5 | unique_docs |
|---|---:|---:|---:|---:|---:|
| dense | 9 | 44.44% | 33.33% | 0.0% | 3.0 |
| bm25 | 9 | 66.67% | 33.33% | 0.0% | 2.78 |
| hybrid_rrf | 9 | 44.44% | 44.44% | 0.0% | 3.0 |
| hybrid_rerank | 9 | 66.67% | 55.56% | 0.0% | 3.11 |
