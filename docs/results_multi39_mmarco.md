# RAG small experiment results

| method | doc_first_occ_hit@1 | doc_first_occ_hit@5 | doc_first_occ_hit@10 | doc_first_occ_MRR@10 | keyword_in_top1 | keyword_in_top5 | latency_ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| dense | 25.64% | 58.97% | 66.67% | 0.4043 | 17.95% | 38.46% | 0.6 |
| bm25 | 51.28% | 82.05% | 87.18% | 0.6389 | 43.59% | 79.49% | 17.5 |
| hybrid_rrf | 43.59% | 76.92% | 92.31% | 0.5996 | 41.03% | 64.1% | 18.2 |
| hybrid_rerank | 89.74% | 94.87% | 94.87% | 0.9188 | 84.62% | 89.74% | 1628.0 |
