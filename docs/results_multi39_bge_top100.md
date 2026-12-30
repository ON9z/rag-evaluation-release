# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 25.64% | 58.97% | 69.23% | 0.4068 | 17.95% | 38.46% | 0.7 |
| bm25 | 51.28% | 82.05% | 87.18% | 0.6389 | 43.59% | 79.49% | 23.0 |
| hybrid_rrf | 43.59% | 76.92% | 89.74% | 0.5804 | 41.03% | 66.67% | 23.7 |
| hybrid_rerank | 33.33% | 89.74% | 94.87% | 0.6007 | 28.21% | 84.62% | 15982.9 |
