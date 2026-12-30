# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 33.33% | 44.44% | 55.56% | 0.4048 | 11.11% | 33.33% | 0.8 |
| bm25 | 33.33% | 77.78% | 77.78% | 0.5093 | 22.22% | 44.44% | 13.2 |
| hybrid_rrf | 44.44% | 55.56% | 77.78% | 0.4975 | 33.33% | 33.33% | 14.0 |
| hybrid_rerank | 55.56% | 66.67% | 66.67% | 0.5833 | 44.44% | 66.67% | 1512.5 |
